"""Quelle der Themen-Pakete (Staatsbürgerschaft, Politik, Aktuelles) -> data/themen.json.

Aufruf:  python tools/themen.py
Alle Personen und Firmen sind erfunden. Keine Rechtsauskünfte: nur Wortschatz und Grammatik.
IDs entstehen aus der Reihenfolge: nie umsortieren, nur am Ende anhängen.
"""
import json, pathlib, sys

# (de, es, Beispielsatz, Beispiel es)
THEMEN = [
 {"id": "staat", "emoji": "🛂", "titel": "Staatsbürgerschaft", "es": "Nacionalidad y trámites",
  "grammatik": {"titel": "Passiv Präsens: werden + Partizip II",
   "es": "Cuando importa qué se hace y no quién lo hace (trámites). El agente, si se nombra, va con «von + Dativ».",
   "regel": "Subjekt + werden (wird / werden) + … + Partizip II am Ende. Mit Modalverb: muss … eingereicht werden.",
   "beispiele": ["Der Antrag wird geprüft.", "Die Unterlagen werden per Post geschickt.", "Der Antrag wird von der Sachbearbeiterin bearbeitet.", "Alle Dokumente müssen beglaubigt werden."],
   "fehler": ["❌ Der Antrag wird geprüfen. → ✅ Der Antrag wird geprüft.", "❌ Die Unterlagen wird geschickt. → ✅ Die Unterlagen werden geschickt."]},
  "woerter": [
   ("die Staatsangehörigkeit", "la nacionalidad", "Herr Brandt hat die deutsche Staatsangehörigkeit.", "El Sr. Brandt tiene la nacionalidad alemana."),
   ("die Einbürgerung", "la naturalización", "Frau Lorenz wartet auf ihre Einbürgerung.", "La Sra. Lorenz espera su naturalización."),
   ("der Antrag", "la solicitud", "Der Antrag liegt bei der Behörde.", "La solicitud está en la administración."),
   ("die Behörde", "la autoridad / el organismo", "Die Behörde hat montags geschlossen.", "El organismo cierra los lunes."),
   ("der Nachweis", "el justificante / la prueba", "Bitte bringen Sie einen Nachweis mit.", "Traiga un justificante, por favor."),
   ("die Urkunde", "el certificado / el acta", "Die Urkunde ist nicht beglaubigt.", "El certificado no está legalizado."),
   ("beglaubigt", "compulsado / legalizado", "Wir brauchen eine beglaubigte Kopie.", "Necesitamos una copia compulsada."),
   ("die Frist", "el plazo", "Die Frist endet am Freitag.", "El plazo termina el viernes."),
   ("einreichen", "presentar (un documento)", "Ich reiche den Antrag online ein.", "Presento la solicitud en línea."),
   ("ausfüllen", "rellenar", "Sie müssen das Formular ausfüllen.", "Tiene que rellenar el formulario."),
   ("die Gebühr", "la tasa", "Die Gebühr wird am Schalter bezahlt.", "La tasa se paga en la ventanilla."),
   ("die doppelte Staatsbürgerschaft", "la doble nacionalidad", "Frau Keller fragt nach der doppelten Staatsbürgerschaft.", "La Sra. Keller pregunta por la doble nacionalidad."),
  ],
  "luecken": [
   ("Der Antrag ___ von der Behörde geprüft.", ["wird", "werden", "wirst"], 0, "La solicitud es examinada por la administración."),
   ("Die Unterlagen ___ per Post geschickt.", ["werden", "wird", "wirst"], 0, "Los documentos se envían por correo."),
   ("Alle Dokumente müssen beglaubigt ___.", ["werden", "wird", "worden"], 0, "Todos los documentos tienen que estar compulsados."),
   ("Die Gebühr ___ am Schalter bezahlt.", ["wird", "werden", "wurdest"], 0, "La tasa se paga en la ventanilla."),
   ("Der Antrag wird ___ Sachbearbeiterin bearbeitet.", ["von der", "von die", "von dem"], 0, "La solicitud la tramita la funcionaria."),
   ("Der Antrag ___ gestern eingereicht.", ["wurde", "wurden", "wirst"], 0, "La solicitud se presentó ayer."),
   ("Man muss den Antrag online ___.", ["ausfüllen", "ausgefüllt", "ausfüllt"], 0, "Hay que rellenar la solicitud en línea."),
   ("Der Antrag muss bis Freitag eingereicht ___.", ["werden", "wird", "worden"], 0, "La solicitud debe presentarse el viernes como muy tarde."),
  ]},
 {"id": "politik", "emoji": "🏛️", "titel": "Politik in Deutschland", "es": "Política alemana",
  "grammatik": {"titel": "Nebensätze: weil, dass, obwohl, wenn",
   "es": "En la frase subordinada el verbo conjugado va al final. Si la subordinada va primero, el verbo de la principal va justo después (inversión).",
   "regel": "Hauptsatz, weil/dass/obwohl/wenn + … + Verb. Nebensatz zuerst: Wenn …, gilt das Gesetz. «denn» und «deshalb» sind keine Nebensatz-Wörter.",
   "beispiele": ["Die Abgeordneten stimmen ab, weil das Gesetz eine Mehrheit braucht.", "Frau Keller sagt, dass die Regierung zu wenig tut.", "Obwohl die Opposition dagegen ist, wird das Gesetz beschlossen.", "Wenn die Mehrheit zustimmt, gilt das Gesetz."],
   "fehler": ["❌ …, weil das Gesetz braucht eine Mehrheit. → ✅ …, weil das Gesetz eine Mehrheit braucht.", "❌ Wenn die Mehrheit zustimmt, das Gesetz gilt. → ✅ Wenn die Mehrheit zustimmt, gilt das Gesetz."]},
  "woerter": [
   ("die Wahl", "la elección", "Die Wahl findet am Sonntag statt.", "Las elecciones se celebran el domingo."),
   ("die Partei", "el partido", "Herr Weber ist in keiner Partei.", "El Sr. Weber no está en ningún partido."),
   ("die Regierung", "el gobierno", "Die Regierung plant ein neues Gesetz.", "El gobierno planea una nueva ley."),
   ("die Koalition", "la coalición", "Die Koalition besteht aus zwei Parteien.", "La coalición está formada por dos partidos."),
   ("der Bundestag", "el Parlamento federal", "Der Bundestag sitzt in Berlin.", "El Bundestag tiene su sede en Berlín."),
   ("der Abgeordnete", "el diputado", "Der Abgeordnete spricht im Bundestag.", "El diputado habla en el Bundestag."),
   ("das Gesetz", "la ley", "Das Gesetz gilt ab Januar.", "La ley rige desde enero."),
   ("die Mehrheit", "la mayoría", "Die Mehrheit hat zugestimmt.", "La mayoría ha votado a favor."),
   ("die Opposition", "la oposición", "Die Opposition kritisiert den Plan.", "La oposición critica el plan."),
   ("die Stimme", "el voto / la voz", "Jede Stimme zählt.", "Cada voto cuenta."),
   ("abstimmen", "votar (una propuesta)", "Heute stimmen wir über den Vorschlag ab.", "Hoy votamos la propuesta."),
   ("das Wahlrecht", "el derecho de voto", "Das Wahlrecht ist ein wichtiges Recht.", "El derecho de voto es un derecho importante."),
  ],
  "luecken": [
   ("Die Abgeordneten stimmen ab, ___ das Gesetz eine Mehrheit braucht.", ["weil", "denn", "deshalb"], 0, "Los diputados votan porque la ley necesita mayoría."),
   ("Frau Keller sagt, ___ die Regierung zu wenig tut.", ["dass", "das", "denn"], 0, "La Sra. Keller dice que el gobierno hace muy poco."),
   ("___ die Opposition dagegen ist, wird das Gesetz beschlossen.", ["Obwohl", "Aber", "Deshalb"], 0, "Aunque la oposición está en contra, se aprueba la ley."),
   ("Wenn die Mehrheit zustimmt, ___.", ["gilt das Gesetz", "das Gesetz gilt", "gelten das Gesetz"], 0, "Si la mayoría vota a favor, la ley entra en vigor."),
   ("Viele Menschen gehen wählen, ___ sie die Politik mitbestimmen.", ["damit", "um", "so"], 0, "Mucha gente va a votar para influir en la política."),
   ("Jede Bürgerin hat ___ Wahlrecht.", ["das", "die", "den"], 0, "Cada ciudadana tiene derecho de voto."),
   ("Der Bundestag ___ alle vier Jahre gewählt.", ["wird", "werden", "wirst"], 0, "El Bundestag se elige cada cuatro años."),
   ("Die Koalition besteht ___ zwei Parteien.", ["aus", "von", "für"], 0, "La coalición está formada por dos partidos."),
  ]},
 {"id": "aktuell", "emoji": "📰", "titel": "Aktuelles & Nachrichten", "es": "Noticias y actualidad",
  "grammatik": {"titel": "Relativsätze und Perfekt in Nachrichten",
   "es": "El pronombre relativo concuerda en género y número con su antecedente; el caso lo decide su función en la subordinada. Las noticias usan Perfekt: haben/sein + Partizip II.",
   "regel": "…, der/die/das/den/dem … + Verb am Ende. Mit Präposition: …, über die alle sprechen. Perfekt: hat beschlossen, ist gestiegen.",
   "beispiele": ["Die Zeitung berichtet über den Streik, der gestern begonnen hat.", "Das ist die Umfrage, über die alle sprechen.", "Die Stadt, in der Herr Brandt wohnt, ist teuer.", "Die Preise sind gestiegen."],
   "fehler": ["❌ Der Mann, der ich gehört habe … → ✅ Der Mann, den ich gehört habe …", "❌ Die Preise haben gestiegen. → ✅ Die Preise sind gestiegen."]},
  "woerter": [
   ("die Nachrichten", "las noticias", "Ich schaue abends die Nachrichten.", "Por la noche veo las noticias."),
   ("die Inflation", "la inflación", "Die Inflation macht vielen Familien Sorgen.", "La inflación preocupa a muchas familias."),
   ("die Energiepreise", "los precios de la energía", "Die Energiepreise sind ein großes Thema.", "Los precios de la energía son un tema importante."),
   ("der Streik", "la huelga", "Der Streik der Firma Nordwerk dauert zwei Tage.", "La huelga de la empresa Nordwerk dura dos días."),
   ("die Miete", "el alquiler", "Die Miete steigt jedes Jahr.", "El alquiler sube cada año."),
   ("der Wohnungsmarkt", "el mercado de la vivienda", "Der Wohnungsmarkt ist in Großstädten angespannt.", "El mercado de la vivienda está tensionado en las grandes ciudades."),
   ("die Umfrage", "la encuesta", "Laut einer Umfrage sind viele unzufrieden.", "Según una encuesta, muchos están descontentos."),
   ("der Klimawandel", "el cambio climático", "Der Klimawandel betrifft uns alle.", "El cambio climático nos afecta a todos."),
   ("berichten", "informar / contar", "Das Radio berichtet über den Unfall.", "La radio informa del accidente."),
   ("steigen", "subir", "Die Preise steigen schon wieder.", "Los precios vuelven a subir."),
   ("sinken", "bajar", "Die Zahl der Arbeitslosen sinkt.", "El número de parados baja."),
   ("beschließen", "decidir / aprobar", "Der Stadtrat beschließt ein neues Konzept.", "El ayuntamiento aprueba un nuevo plan."),
  ],
  "luecken": [
   ("Die Zeitung berichtet über den Streik, ___ gestern begonnen hat.", ["der", "den", "dem"], 0, "El periódico informa de la huelga que empezó ayer."),
   ("Das ist die Umfrage, ___ alle sprechen.", ["über die", "die", "über der"], 0, "Esta es la encuesta de la que habla todo el mundo."),
   ("Die Preise ___ seit Monaten.", ["steigen", "steigt", "steige"], 0, "Los precios suben desde hace meses."),
   ("Die Preise sind im letzten Jahr stark ___.", ["gestiegen", "gesteigt", "gestieg"], 0, "El año pasado los precios subieron mucho."),
   ("Die Regierung hat neue Regeln ___.", ["beschlossen", "beschlosst", "beschließt"], 0, "El gobierno ha aprobado nuevas normas."),
   ("Die Stadt, in ___ Herr Brandt wohnt, ist teuer.", ["der", "die", "den"], 0, "La ciudad en la que vive el Sr. Brandt es cara."),
   ("Ich habe gelesen, ___ die Inflation gesunken ist.", ["dass", "das", "denn"], 0, "He leído que la inflación ha bajado."),
   ("Der Mann, ___ ich gestern im Radio gehört habe, ist Ökonom.", ["den", "der", "dem"], 0, "El hombre al que escuché ayer en la radio es economista."),
  ]},
]

def bauen():
    out = []
    for t in THEMEN:
        tid = t["id"]
        items = []
        for i, (de, es, bsp, bes) in enumerate(t["woerter"], 1):
            items.append({"id": f"{tid}-w{i:02d}", "typ": "wort", "de": de, "es": es, "bsp": bsp, "bsp_es": bes})
        for i, (satz, opt, ok, es) in enumerate(t["luecken"], 1):
            items.append({"id": f"{tid}-l{i:02d}", "typ": "luecke", "satz": satz, "opt": opt, "ok": ok, "es": es})
        out.append({"id": tid, "emoji": t["emoji"], "titel": t["titel"], "es": t["es"], "grammatik": t["grammatik"], "items": items})
    return {"titel": "Themen", "themen": out}

def pruefen(d):
    fehler, es_alle, ids = [], set(), set()
    for t in d["themen"]:
        for it in t["items"]:
            if it["id"] in ids: fehler.append("doppelte ID " + it["id"])
            ids.add(it["id"])
            if it["typ"] == "luecke":
                if "___" not in it["satz"] or not (2 <= len(it["opt"]) <= 4) or not 0 <= it["ok"] < len(it["opt"]) or len(set(it["opt"])) != len(it["opt"]):
                    fehler.append("Lücke fehlerhaft " + it["id"])
                if it["es"] in es_alle: fehler.append("doppelte es " + it["id"])
                es_alle.add(it["es"])
            elif not it["bsp"] or not it["es"]:
                fehler.append("Wort unvollständig " + it["id"])
    return fehler

if __name__ == "__main__":
    d = bauen()
    f = pruefen(d)
    if f:
        print("\n".join(f)); sys.exit(1)
    p = pathlib.Path(__file__).resolve().parent.parent / "data" / "themen.json"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("data/themen.json:", sum(len(t["items"]) for t in d["themen"]), "Einträge")
