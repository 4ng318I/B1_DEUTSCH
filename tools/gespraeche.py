"""Quelle der Gespräche (gesprochene Situationen zum Auswendiglernen) -> data/gespraeche.json.

Aufruf:  python tools/gespraeche.py
Alle Personen, Firmen und Orte sind erfunden. Keine echten Parteien, Politiker oder Nachrichten,
keine Rechtsauskünfte (keine Fristen, Beträge oder Voraussetzungen): nur gesprochene Sprache.
IDs entstehen aus der Reihenfolge (staat-g1-t01 …): nie umsortieren, nur am Ende anhängen.

Aufbau je Thema: fünf Gespräche mit 4, 5, 6, 8 und 10 eigenen Zügen; die Sätze werden länger
(erst einfach, dann weil/dass/wenn, zuletzt Relativsätze, Passiv und Konjunktiv II).
Ein eigener Zug: es (was ich sagen will), modell, ok (weitere akzeptierte Antworten),
luecken (Wörter aus dem Modell, die in Phase 2 verdeckt werden) und hinweis.
"""
import json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from uebnorm import norm  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Die Themen staat, politik und aktuell greifen Wörter aus data/themen.json auf;
# alltag und kollegen wiederholen Ausdrücke aus früheren Gesprächen desselben Themas.
THEMEN_QUELLE = {"staat": "staat", "politik": "politik", "aktuell": "aktuell"}

THEMEN = [
 {"id": "staat", "emoji": "🛂", "titel": "Beim Amt", "es": "Trámites de nacionalidad",
  "hinweis": "Pedir cita, preguntar por los papeles, entregar la solicitud y preguntar cómo va.",
  "gespraeche": [
   {"titel": "Einen Termin machen", "es": "Llamas al ayuntamiento para pedir cita.",
    "partner": "Frau Teicher, Bürgerbüro",
    "ausdruecke": [
     ("Ich hätte gern", "Querría / Quisiera"),
     ("wegen der Einbürgerung", "por el tema de la naturalización"),
     ("zum ersten Mal", "por primera vez"),
     ("passt mir gut", "me viene bien"),
     ("Welche Unterlagen soll ich mitbringen", "¿Qué documentos tengo que traer?"),
     ("Vielen Dank", "Muchas gracias"),
    ],
    "turns": [
     ("p", "Stadtverwaltung Lindhausen, Bürgerbüro, Teicher. Guten Tag!"),
     {"es": "Saluda y di que querrías una cita por el tema de la naturalización.",
      "modell": "Guten Tag, ich hätte gern einen Termin wegen der Einbürgerung.",
      "ok": ["Guten Tag, ich möchte einen Termin wegen der Einbürgerung.",
             "Guten Tag, ich brauche einen Termin wegen der Einbürgerung."],
      "luecken": ["hätte", "Einbürgerung"],
      "hinweis": "«Ich hätte gern» suena más amable que «ich will»."},
     ("p", "Das mache ich gern. Waren Sie bei uns schon einmal da?"),
     {"es": "Di que es la primera vez y que todavía no has presentado la solicitud.",
      "modell": "Nein, zum ersten Mal. Den Antrag habe ich noch nicht eingereicht.",
      "ok": ["Nein, das ist das erste Mal. Ich habe den Antrag noch nicht eingereicht.",
             "Nein, ich war noch nie hier. Den Antrag habe ich noch nicht eingereicht."],
      "luecken": ["ersten", "eingereicht"],
      "hinweis": "Perfecto de «einreichen»: habe … eingereicht, con el prefijo pegado."},
     ("p", "Kein Problem. Passt Ihnen Dienstagvormittag oder lieber Donnerstagnachmittag?"),
     {"es": "Di que el martes por la mañana te viene bien, porque por la tarde trabajas.",
      "modell": "Dienstagvormittag passt mir gut, nachmittags arbeite ich.",
      "ok": ["Dienstagvormittag passt mir besser, denn nachmittags arbeite ich.",
             "Der Dienstagvormittag passt mir gut, nachmittags arbeite ich."],
      "luecken": ["passt", "arbeite"],
      "hinweis": "Detrás de «nachmittags» el verbo va en segundo lugar: nachmittags arbeite ich."},
     ("p", "Dann trage ich Sie für Dienstag um neun ein. Die Bestätigung kommt per E-Mail."),
     {"es": "Da las gracias y pregunta qué documentos tienes que llevar.",
      "modell": "Vielen Dank. Welche Unterlagen soll ich mitbringen?",
      "ok": ["Danke schön. Welche Unterlagen soll ich mitbringen?",
             "Vielen Dank. Welche Unterlagen muss ich mitbringen?"],
      "luecken": ["Unterlagen", "mitbringen"],
      "hinweis": "Con verbo modal, el infinitivo va al final: soll ich mitbringen?"},
     ("p", "Den Pass, Ihre Urkunden und einen Nachweis über Ihre Arbeit. Bis Dienstag!"),
    ]},
   {"titel": "Nach den Unterlagen fragen", "es": "Preguntas qué papeles hacen falta.",
    "partner": "Herr Sowada, Sachbearbeiter",
    "ausdruecke": [
     ("Könnten Sie mir sagen", "¿Me podría decir…?"),
     ("Ich bin mir nicht sicher, ob", "No estoy seguro de si"),
     ("Das heißt also, dass", "O sea, que"),
     ("Könnten Sie das bitte wiederholen", "¿Me lo puede repetir, por favor?"),
     ("Dann mache ich das so", "Entonces lo hago así"),
     ("Ich habe noch eine Frage", "Tengo otra pregunta"),
    ],
    "turns": [
     ("p", "So, Sie haben einen Termin wegen der Einbürgerung. Was kann ich für Sie tun?"),
     {"es": "Pregunta si te podría decir qué documentos hacen falta.",
      "modell": "Könnten Sie mir sagen, welche Unterlagen ich brauche?",
      "ok": ["Könnten Sie mir bitte sagen, welche Unterlagen ich brauche?",
             "Könnten Sie mir sagen, welche Unterlagen nötig sind?"],
      "luecken": ["Könnten", "brauche"],
      "hinweis": "En la subordinada con «welche» el verbo va al final: welche Unterlagen ich brauche."},
     ("p", "Sie brauchen den Pass, die Geburtsurkunde und einen Nachweis über Ihr Einkommen."),
     {"es": "Di que no estás seguro de si el certificado tiene que estar compulsado.",
      "modell": "Ich bin mir nicht sicher, ob die Urkunde beglaubigt sein muss.",
      "ok": ["Ich bin mir nicht sicher, ob die Urkunde beglaubigt werden muss.",
             "Ich weiß nicht genau, ob die Urkunde beglaubigt sein muss."],
      "luecken": ["sicher", "beglaubigt"],
      "hinweis": "Con «ob» el verbo conjugado va al final: ob die Urkunde beglaubigt sein muss."},
     ("p", "Eine beglaubigte Kopie reicht. Die bekommen Sie bei uns im Haus."),
     {"es": "Resume: o sea, que no tienes que traer el original.",
      "modell": "Das heißt also, dass ich das Original nicht mitbringen muss.",
      "ok": ["Das heißt also, dass ich das Original nicht brauche.",
             "Das heißt also, dass ich das Original nicht mitzubringen brauche."],
      "luecken": ["heißt", "mitbringen"],
      "hinweis": "Con «dass» todo el verbo va al final: dass ich das Original nicht mitbringen muss."},
     ("p", "Genau. Und das Formular füllen Sie am besten zu Hause in Ruhe aus."),
     {"es": "Di que no has entendido bien la última frase y pide que la repita.",
      "modell": "Entschuldigung, das habe ich nicht ganz verstanden. Könnten Sie das bitte wiederholen?",
      "ok": ["Entschuldigung, das habe ich nicht verstanden. Könnten Sie das bitte wiederholen?",
             "Tut mir leid, ich habe das nicht ganz verstanden. Könnten Sie das bitte wiederholen?"],
      "luecken": ["verstanden", "wiederholen"],
      "hinweis": "Pedir repetición es normal y educado: no te disculpes de más."},
     ("p", "Natürlich. Füllen Sie das Formular zu Hause aus und bringen Sie es zum nächsten Termin mit."),
     {"es": "Di que entonces lo harás así y que tienes otra pregunta: dónde se paga la tasa.",
      "modell": "Dann mache ich das so. Ich habe noch eine Frage: Wo wird die Gebühr bezahlt?",
      "ok": ["Dann mache ich das so. Ich habe noch eine Frage: Wo bezahle ich die Gebühr?",
             "Gut, dann mache ich das so. Ich habe noch eine Frage: Wo wird die Gebühr bezahlt?"],
      "luecken": ["Frage", "Gebühr"],
      "hinweis": "Pasiva en pregunta: Wo wird … bezahlt? Suena a lenguaje de oficina."},
     ("p", "Unten am Schalter 3. Bringen Sie den Beleg dann einfach mit."),
    ]},
   {"titel": "Den Antrag abgeben", "es": "Entregas la solicitud en la ventanilla.",
    "partner": "Frau Ohlert, Schalter 2",
    "ausdruecke": [
     ("Ich möchte den Antrag abgeben", "Quiero entregar la solicitud"),
     ("Ich glaube, dass", "Creo que"),
     ("bin ich mir nicht ganz sicher", "no estoy del todo seguro"),
     ("Wenn ich das richtig verstanden habe", "Si lo he entendido bien"),
     ("Was passiert, wenn", "¿Qué pasa si…?"),
     ("Vielen Dank für Ihre Hilfe", "Muchas gracias por su ayuda"),
    ],
    "turns": [
     ("p", "Guten Tag, Schalter 2, Ohlert. Was kann ich für Sie tun?"),
     {"es": "Saluda y di que quieres entregar la solicitud.",
      "modell": "Guten Tag, ich möchte den Antrag abgeben.",
      "ok": ["Guten Tag, ich möchte gern den Antrag abgeben.",
             "Guten Tag, ich will den Antrag abgeben."],
      "luecken": ["möchte", "abgeben"],
      "hinweis": "«abgeben» = entregar en mano; «einreichen» suena más formal."},
     ("p", "Sehr gern. Ist das Formular vollständig ausgefüllt?"),
     {"es": "Di que crees que está todo relleno, aunque de una pregunta no estás seguro del todo.",
      "modell": "Ich glaube, dass alles ausgefüllt ist. Bei einer Frage bin ich mir nicht ganz sicher.",
      "ok": ["Ich glaube, dass ich alles ausgefüllt habe. Bei einer Frage bin ich mir nicht ganz sicher.",
             "Ich glaube, dass alles vollständig ist. Bei einer Frage bin ich mir nicht ganz sicher."],
      "luecken": ["glaube", "sicher"],
      "hinweis": "«Ich glaube, dass …» con el verbo al final."},
     ("p", "Zeigen Sie mal. Ah, hier bei der Arbeitsstelle fehlt noch das Datum."),
     {"es": "Pregunta si lo puedes escribir ahora mismo a mano.",
      "modell": "Kann ich das gleich mit der Hand eintragen?",
      "ok": ["Darf ich das gleich mit der Hand eintragen?",
             "Kann ich das jetzt mit der Hand eintragen?"],
      "luecken": ["gleich", "eintragen"],
      "hinweis": "«eintragen» = anotar en un impreso."},
     ("p", "Ja, mit Kugelschreiber ist das kein Problem. Die Kopien sind beglaubigt, oder?"),
     {"es": "Confirma que sí y di que las compulsaron la semana pasada.",
      "modell": "Ja, die sind beglaubigt. Das wurde letzte Woche hier im Haus gemacht.",
      "ok": ["Ja, die sind beglaubigt. Das ist letzte Woche hier im Haus gemacht worden.",
             "Ja, die Kopien sind beglaubigt. Das wurde letzte Woche hier im Haus gemacht."],
      "luecken": ["beglaubigt", "wurde"],
      "hinweis": "Pasado de la pasiva: wurde … gemacht."},
     ("p", "Dann nehme ich den Antrag so an. Sie hören von uns, sobald er geprüft ist."),
     {"es": "Di que, si lo has entendido bien, ahora solo tienes que esperar.",
      "modell": "Wenn ich das richtig verstanden habe, muss ich jetzt nur noch warten.",
      "ok": ["Wenn ich das richtig verstanden habe, muss ich jetzt einfach warten.",
             "Wenn ich Sie richtig verstanden habe, muss ich jetzt nur noch warten."],
      "luecken": ["richtig", "warten"],
      "hinweis": "Subordinada primero, luego el verbo de la principal: Wenn …, muss ich …"},
     ("p", "Richtig. Falls etwas fehlt, melden wir uns bei Ihnen."),
     {"es": "Pregunta qué pasa si falta un papel, y dale las gracias por su ayuda.",
      "modell": "Was passiert, wenn ein Papier fehlt? Vielen Dank für Ihre Hilfe.",
      "ok": ["Und was passiert, wenn ein Papier fehlt? Vielen Dank für Ihre Hilfe.",
             "Was passiert, wenn ein Dokument fehlt? Vielen Dank für Ihre Hilfe."],
      "luecken": ["passiert", "Hilfe"],
      "hinweis": "«Was passiert, wenn …?» es la forma normal de preguntar por consecuencias."},
     ("p", "Dann schreiben wir Ihnen, und Sie reichen es einfach nach. Die Gebühr haben Sie ja schon bezahlt. Auf Wiedersehen!"),
    ]},
   {"titel": "Ein Papier fehlt", "es": "Te llega una carta: falta un documento.",
    "partner": "Frau Ohlert, Schalter 2",
    "ausdruecke": [
     ("Ich habe einen Brief bekommen", "He recibido una carta"),
     ("in dem steht, dass", "en la que dice que"),
     ("Darüber habe ich mich geärgert", "Me ha fastidiado"),
     ("Ich hätte nicht gedacht, dass", "No habría pensado que"),
     ("auch per E-Mail schicken", "mandarlo también por correo electrónico"),
     ("Das wäre mir lieber", "Lo preferiría"),
     ("Ich kümmere mich", "Me ocupo / Yo me encargo"),
     ("Dann sind wir uns einig", "Entonces estamos de acuerdo"),
    ],
    "turns": [
     ("p", "Guten Tag! Sie kommen wegen des Schreibens, nehme ich an."),
     {"es": "Di que has recibido una carta en la que dice que falta un justificante.",
      "modell": "Ja, ich habe einen Brief bekommen, in dem steht, dass ein Nachweis fehlt.",
      "ok": ["Ja, ich habe einen Brief bekommen, in dem steht, dass noch ein Nachweis fehlt.",
             "Ja, ich habe ein Schreiben bekommen, in dem steht, dass ein Nachweis fehlt."],
      "luecken": ["bekommen", "steht"],
      "hinweis": "Relativo con preposición: der Brief, in dem steht … (Dativ tras «in»)."},
     ("p", "Das stimmt. Die Urkunden sind in Ordnung, es geht nur um den Nachweis über Ihre Arbeitsstelle."),
     {"es": "Di que te ha fastidiado, porque creías que habías entregado todo.",
      "modell": "Darüber habe ich mich geärgert, weil ich dachte, dass ich alles eingereicht hätte.",
      "ok": ["Darüber habe ich mich geärgert, weil ich dachte, ich hätte alles eingereicht.",
             "Darüber habe ich mich geärgert, denn ich dachte, dass ich alles eingereicht hätte."],
      "luecken": ["geärgert", "eingereicht"],
      "hinweis": "«sich über etwas ärgern»; «Darüber» recoge el tema de la frase anterior."},
     ("p", "Das kann passieren. Manchmal geht ein Blatt bei der Post verloren."),
     {"es": "Di que no habrías pensado que se puede perder algo por correo.",
      "modell": "Ich hätte nicht gedacht, dass bei der Post etwas verloren gehen kann.",
      "ok": ["Ich hätte nicht gedacht, dass auf dem Postweg etwas verloren gehen kann.",
             "Ich hätte nicht gedacht, dass bei der Post ein Blatt verloren gehen kann."],
      "luecken": ["hätte", "verloren"],
      "hinweis": "Konjunktiv II del pasado: ich hätte nicht gedacht."},
     ("p", "Bringen Sie den Nachweis einfach noch einmal vorbei."),
     {"es": "Pregunta si lo podrías mandar también por correo electrónico.",
      "modell": "Könnte ich den Nachweis auch per E-Mail schicken?",
      "ok": ["Könnte ich ihn auch per E-Mail schicken?",
             "Könnte ich den Nachweis auch per E-Mail schicken oder muss ich kommen?"],
      "luecken": ["Könnte", "E-Mail"],
      "hinweis": "«Könnte ich …?» es la pregunta amable por excelencia."},
     ("p", "Das geht, wenn die Datei gut lesbar ist. Als PDF, bitte."),
     {"es": "Di que lo prefieres, porque desde el trabajo no te es fácil venir.",
      "modell": "Das wäre mir lieber, weil ich von der Arbeit aus schlecht wegkomme.",
      "ok": ["Das wäre mir lieber, weil ich von der Arbeit schlecht wegkomme.",
             "Das wäre mir lieber, denn ich komme von der Arbeit aus schlecht weg."],
      "luecken": ["wäre", "wegkomme"],
      "hinweis": "«Das wäre mir lieber» = lo preferiría. «wegkommen» = poder escaparse."},
     ("p", "Verstehe. Schicken Sie es an die Adresse im Briefkopf."),
     {"es": "Di que te ocupas de ello esta misma semana.",
      "modell": "Ich kümmere mich noch diese Woche darum.",
      "ok": ["Ich kümmere mich diese Woche darum.",
             "Darum kümmere ich mich noch diese Woche."],
      "luecken": ["kümmere", "Woche"],
      "hinweis": "«sich um etwas kümmern» con «darum» cuando ya se sabe de qué se habla."},
     ("p", "Sehr gut. Dann warten wir auf die Datei und prüfen den Antrag weiter."),
     {"es": "Pregunta si te avisan en cuanto esté revisada la solicitud.",
      "modell": "Bekomme ich eine Nachricht, sobald der Antrag geprüft ist?",
      "ok": ["Bekomme ich Bescheid, sobald der Antrag geprüft ist?",
             "Bekomme ich eine Nachricht, sobald der Antrag geprüft wurde?"],
      "luecken": ["Nachricht", "geprüft"],
      "hinweis": "«sobald» = en cuanto, con el verbo al final."},
     ("p", "Ja, per Post. Das dauert aber eine Weile, dafür bitte ich um Geduld."),
     {"es": "Di que estáis de acuerdo y despídete amablemente.",
      "modell": "Dann sind wir uns einig. Vielen Dank und einen schönen Tag noch!",
      "ok": ["Dann sind wir uns einig. Vielen Dank und noch einen schönen Tag!",
             "Gut, dann sind wir uns einig. Vielen Dank und einen schönen Tag noch!"],
      "luecken": ["einig", "schönen"],
      "hinweis": "«einen schönen Tag noch» es la despedida habitual en ventanilla."},
    ]},
   {"titel": "Nachfragen, wie es steht", "es": "Preguntas cómo va tu expediente.",
    "partner": "Herr Sowada, Sachbearbeiter",
    "ausdruecke": [
     ("Ich wollte nachfragen, wie es", "Quería preguntar cómo va"),
     ("Es geht um den Antrag, den ich", "Se trata de la solicitud que"),
     ("Haben Sie eine Ahnung, wie lange", "¿Tiene idea de cuánto…?"),
     ("Ich würde gern wissen, ob", "Me gustaría saber si"),
     ("An wen kann ich mich wenden", "¿A quién me puedo dirigir?"),
     ("Das beruhigt mich", "Eso me tranquiliza"),
     ("Ich melde mich wieder", "Vuelvo a dar señales"),
     ("Danke, dass Sie sich Zeit genommen haben", "Gracias por dedicarme su tiempo"),
    ],
    "turns": [
     ("p", "Sowada, guten Tag. Sie hatten angerufen?"),
     {"es": "Saluda y di que querías preguntar cómo va tu expediente.",
      "modell": "Guten Tag, ich wollte nachfragen, wie es bei mir weitergeht.",
      "ok": ["Guten Tag, ich wollte nachfragen, wie es bei mir aussieht.",
             "Guten Tag, ich wollte nachfragen, wie es mit meiner Sache weitergeht."],
      "luecken": ["nachfragen", "weitergeht"],
      "hinweis": "«nachfragen» = preguntar por algo que ya está en marcha."},
     ("p", "Gern. Sagen Sie mir kurz, worum es geht?"),
     {"es": "Di que se trata de la solicitud que entregaste en primavera.",
      "modell": "Es geht um den Antrag, den ich im Frühjahr eingereicht habe.",
      "ok": ["Es geht um den Antrag, den ich im Frühjahr abgegeben habe.",
             "Es geht um den Antrag, den ich im Frühjahr hier eingereicht habe."],
      "luecken": ["den", "eingereicht"],
      "hinweis": "Relativo en acusativo: der Antrag, den ich … habe."},
     ("p", "Ich schaue nach. Der Antrag ist bei der Kollegin, die die Urkunden prüft."),
     {"es": "Pregunta si tiene idea de cuánto puede durar eso.",
      "modell": "Haben Sie eine Ahnung, wie lange das dauern kann?",
      "ok": ["Haben Sie eine Ahnung, wie lange das noch dauern kann?",
             "Haben Sie eine Ahnung, wie lange das ungefähr dauert?"],
      "luecken": ["Ahnung", "dauern"],
      "hinweis": "«Haben Sie eine Ahnung …?» suena más suave que «Wie lange dauert das?»."},
     ("p", "Genau sagen kann ich das leider nicht. Im Moment haben wir viel zu tun."),
     {"es": "Di que lo entiendes, pero que te gustaría saber si falta algo por tu parte.",
      "modell": "Das verstehe ich. Ich würde gern wissen, ob von mir noch etwas fehlt.",
      "ok": ["Das verstehe ich gut. Ich würde gern wissen, ob von mir noch etwas fehlt.",
             "Das verstehe ich. Ich würde aber gern wissen, ob von mir noch etwas fehlt."],
      "luecken": ["würde", "fehlt"],
      "hinweis": "«Ich würde gern wissen, ob …» para pedir información sin presionar."},
     ("p", "Von Ihnen fehlt nichts. Alle Unterlagen sind da und sind auch schon erfasst."),
     {"es": "Di que eso te tranquiliza, porque ya te habían pedido un papel una vez.",
      "modell": "Das beruhigt mich, weil schon einmal ein Papier nachgefordert wurde.",
      "ok": ["Das beruhigt mich, weil ich schon einmal ein Papier nachreichen musste.",
             "Das beruhigt mich, denn einmal wurde schon ein Papier nachgefordert."],
      "luecken": ["beruhigt", "wurde"],
      "hinweis": "Pasiva impersonal: … wurde nachgefordert, sin decir quién."},
     ("p", "Das war damals die Sache mit dem Nachweis. Die ist erledigt."),
     {"es": "Pregunta a quién te puedes dirigir si después de las vacaciones sigues sin saber nada.",
      "modell": "An wen kann ich mich wenden, wenn ich nach dem Urlaub nichts gehört habe?",
      "ok": ["An wen kann ich mich wenden, wenn ich nach dem Urlaub noch nichts gehört habe?",
             "An wen kann ich mich dann wenden, wenn ich nach dem Urlaub nichts gehört habe?"],
      "luecken": ["wenden", "gehört"],
      "hinweis": "«sich an jemanden wenden» = dirigirse a alguien."},
     ("p", "Rufen Sie einfach wieder hier an. Meine Durchwahl steht auf dem Schreiben."),
     {"es": "Pregunta si sería mejor llamar por la mañana.",
      "modell": "Wäre es besser, wenn ich vormittags anrufe?",
      "ok": ["Wäre es besser, wenn ich am Vormittag anrufe?",
             "Wäre es besser, vormittags anzurufen?"],
      "luecken": ["Wäre", "anrufe"],
      "hinweis": "«Wäre es besser, wenn …?» (Konjunktiv II) para pedir consejo."},
     ("p", "Ja, vormittags erreichen Sie mich fast immer. Nachmittags bin ich oft in Terminen."),
     {"es": "Di que entonces llamarás por la mañana y que te acuerdas del número.",
      "modell": "Dann rufe ich vormittags an. Die Nummer habe ich mir notiert.",
      "ok": ["Dann rufe ich am Vormittag an. Die Nummer habe ich mir notiert.",
             "Dann rufe ich vormittags an. Ich habe mir die Nummer notiert."],
      "luecken": ["rufe", "notiert"],
      "hinweis": "«sich etwas notieren» = apuntarse algo."},
     ("p", "Prima. Und wenn sich etwas tut, melden wir uns natürlich von selbst."),
     {"es": "Di que vuelves a dar señales en unas semanas si no sabes nada.",
      "modell": "Ich melde mich wieder, falls ich in ein paar Wochen nichts höre.",
      "ok": ["Ich melde mich wieder, wenn ich in ein paar Wochen nichts höre.",
             "Dann melde ich mich wieder, falls ich in ein paar Wochen nichts höre."],
      "luecken": ["melde", "falls"],
      "hinweis": "«falls» = en caso de que; se usa como «wenn» pero más condicional."},
     ("p", "Machen Sie das. Ich notiere mir, dass Sie heute angerufen haben."),
     {"es": "Dale las gracias por el tiempo que te ha dedicado y despídete.",
      "modell": "Danke, dass Sie sich Zeit genommen haben. Auf Wiederhören!",
      "ok": ["Vielen Dank, dass Sie sich Zeit genommen haben. Auf Wiederhören!",
             "Danke, dass Sie sich die Zeit genommen haben. Auf Wiederhören!"],
      "luecken": ["Zeit", "genommen"],
      "hinweis": "Al teléfono se dice «Auf Wiederhören», no «Auf Wiedersehen»."},
    ]},
  ]},
# <<<WEITERE-THEMEN>>>
]


# Suchstamm eines Themen-Wortes: ohne Artikel, klein, Verb-Endung weg und ohne trennbare Vorsilbe,
# damit auch „eingereicht“ und „ausgefüllt“ als Treffer gelten ("einreichen" -> "reich").
VORSILBEN = ("ein", "aus", "ab", "an", "auf", "mit", "vor", "zu", "nach", "bei")


def stamm(de):
    w = de.split()[-1].lower()
    if w.endswith("en"):
        w = w[:-2]
        for v in VORSILBEN:
            if w.startswith(v) and len(w) - len(v) >= 4:
                return w[len(v):]
    return w


def themen_staemme():
    d = json.loads((ROOT / "data" / "themen.json").read_text(encoding="utf-8"))
    return {t["id"]: sorted({stamm(i["de"]) for i in t["items"] if i["typ"] == "wort"}) for t in d["themen"]}


def bauen():
    out = []
    for t in THEMEN:
        gespraeche = []
        for nr, g in enumerate(t["gespraeche"], 1):
            gid = f"{t['id']}-g{nr}"
            turns = []
            for i, x in enumerate(g["turns"], 1):
                tid = f"{gid}-t{i:02d}"
                if isinstance(x, tuple):
                    turns.append({"id": tid, "wer": "p", "de": x[1]})
                else:
                    turns.append({"id": tid, "wer": "ich", "es": x["es"], "modell": x["modell"],
                                  "akzeptiert": [x["modell"], *x["ok"]],
                                  "luecken": x["luecken"], "hinweis": x["hinweis"]})
            gespraeche.append({"id": gid, "nr": nr, "titel": g["titel"], "es": g["es"], "partner": g["partner"],
                               "ausdruecke": [{"de": a, "es": b} for a, b in g["ausdruecke"]], "turns": turns})
        out.append({"id": t["id"], "emoji": t["emoji"], "titel": t["titel"], "es": t["es"],
                    "hinweis": t["hinweis"], "gespraeche": gespraeche})
    return {"titel": "Gespräche", "zuege": [4, 5, 6, 8, 10], "themen": out}


ZUEGE = [4, 5, 6, 8, 10]


def pruefen(d):
    fehler, es_alle, ids = [], {}, set()
    staemme = themen_staemme()
    if len(d["themen"]) != 5 and "--teil" not in sys.argv:
        fehler.append(f"erwartet 5 Themen, nicht {len(d['themen'])}")
    for t in d["themen"]:
        if len(t["gespraeche"]) != 5:
            fehler.append(f"{t['id']}: erwartet 5 Gespräche, nicht {len(t['gespraeche'])}")
        frueher = []  # Ausdrücke der früheren Gespräche desselben Themas
        for g in t["gespraeche"]:
            meine = [x for x in g["turns"] if x["wer"] == "ich"]
            soll = ZUEGE[g["nr"] - 1] if g["nr"] <= len(ZUEGE) else None
            if soll and len(meine) != soll:
                fehler.append(f"{g['id']}: erwartet {soll} eigene Züge, nicht {len(meine)}")
            if not g["turns"] or g["turns"][0]["wer"] != "p":
                fehler.append(f"{g['id']}: das Gespräch beginnt nicht beim Partner")
            text = " ".join(x.get("de") or x["modell"] for x in g["turns"]).lower()
            modelle = " ".join(x["modell"] for x in meine).lower()
            for x in g["turns"]:
                if x["id"] in ids:
                    fehler.append("doppelte ID " + x["id"])
                ids.add(x["id"])
            for x in meine:
                if not x["es"].strip() or not x["hinweis"].strip():
                    fehler.append(f"{x['id']}: es oder hinweis fehlt")
                if x["es"] in es_alle:
                    fehler.append(f"doppelte es {x['id']} (schon {es_alle[x['es']]})")
                es_alle[x["es"]] = x["id"]
                if len(x["akzeptiert"]) < 2:
                    fehler.append(f"{x['id']}: weniger als 2 akzeptierte Antworten")
                if x["modell"] not in x["akzeptiert"]:
                    fehler.append(f"{x['id']}: das Modell fehlt unter den akzeptierten Antworten")
                n = {norm(a) for a in x["akzeptiert"]}
                if len(n) != len(x["akzeptiert"]):
                    fehler.append(f"{x['id']}: akzeptierte Antworten sind nach norm() gleich")
                if not 1 <= len(x["luecken"]) <= 3:
                    fehler.append(f"{x['id']}: 1 bis 3 Lücken erwartet, nicht {len(x['luecken'])}")
                for w in x["luecken"]:
                    if w not in x["modell"]:
                        fehler.append(f"{x['id']}: Lückenwort „{w}“ steht nicht im Modell")
                if len(set(x["luecken"])) != len(x["luecken"]):
                    fehler.append(f"{x['id']}: doppeltes Lückenwort")
                stellen = [x["modell"].find(w) for w in x["luecken"]]
                if stellen != sorted(stellen):
                    fehler.append(f"{x['id']}: Lücken stehen nicht in der Reihenfolge des Modells")
            if not 5 <= len(g["ausdruecke"]) <= 8:
                fehler.append(f"{g['id']}: 5 bis 8 Ausdrücke erwartet, nicht {len(g['ausdruecke'])}")
            for a in g["ausdruecke"]:
                if a["de"].lower() not in modelle:
                    fehler.append(f"{g['id']}: Ausdruck „{a['de']}“ steht wörtlich in keinem Modell")
                if not a["es"].strip():
                    fehler.append(f"{g['id']}: Übersetzung fehlt bei „{a['de']}“")
            quelle = THEMEN_QUELLE.get(t["id"])
            if quelle:
                treffer = [s for s in staemme.get(quelle, []) if s in text]
                if len(treffer) < 4:
                    fehler.append(f"{g['id']}: nur {len(treffer)} Wörter aus dem Thema {quelle} ({', '.join(treffer)})")
            elif frueher:
                treffer = [a for a in frueher if a.lower() in modelle]
                if len(treffer) < 4:
                    fehler.append(f"{g['id']}: nur {len(treffer)} Ausdrücke aus früheren Gesprächen des Themas")
            frueher = sorted({*frueher, *(a["de"] for a in g["ausdruecke"])})
    return fehler


if __name__ == "__main__":
    d = bauen()
    f = pruefen(d)
    if f:
        print("\n".join(f)); sys.exit(1)
    p = ROOT / "data" / "gespraeche.json"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    ich = sum(1 for t in d["themen"] for g in t["gespraeche"] for x in g["turns"] if x["wer"] == "ich")
    print("data/gespraeche.json:", sum(len(t["gespraeche"]) for t in d["themen"]), "Gespräche,", ich, "eigene Züge")
