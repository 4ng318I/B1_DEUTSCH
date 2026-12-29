"""Quelle der Themen-Pakete (Staat, Politik, Aktuelles, Golf, Fußball) -> data/themen.json.

Aufruf:  python tools/themen.py
Alle Personen und Firmen sind erfunden. Keine Rechtsauskünfte: nur Wortschatz und Grammatik.
IDs entstehen aus der Reihenfolge: nie umsortieren, nur am Ende anhängen.
"""
import json, pathlib, sys

# Wörter: (de, es, Beispielsatz, Beispiel es) und bei den neueren Themen zusätzlich die Gruppe,
# die in der Ansicht als Zwischenüberschrift steht. Themen mit Gruppen brauchen mindestens
# 4 Gruppen, 40 Wörter und 16 Lücken (siehe pruefen); die alten Themen bleiben ohne Gruppen.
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
 {"id": "golf", "emoji": "⛳", "titel": "Golf", "es": "Golf: campo, reglas y swing",
  "grammatik": {"titel": "Irreale Bedingung in der Vergangenheit: hätte/wäre + Partizip II",
   "es": "Para hablar de lo que habría pasado si hubieras jugado de otra manera. En la frase con «wenn» va al final «hätte»/«wäre» + participio; sin «wenn» empieza por «Hätte ich …».",
   "regel": "Wenn ich das Eisen 7 genommen hätte, wäre der Ball auf dem Grün gewesen. Ohne „wenn“: Hätte ich das Eisen 7 genommen, wäre der Ball auf dem Grün. Mit Modalverb: Ich hätte früher droppen müssen.",
   "beispiele": ["Hätte ich das Eisen 7 genommen, wäre der Ball auf dem Grün.", "Wenn ich den Putt richtig gelesen hätte, wäre er gefallen.", "Mit mehr Loft wäre der Ball weicher gelandet.", "Ich hätte den provisorischen Ball ansagen müssen."],
   "fehler": ["❌ Wenn ich das Eisen genommen hätte, der Ball wäre auf dem Grün. → ✅ …, wäre der Ball auf dem Grün.", "❌ Ich hätte früher droppen gemusst. → ✅ Ich hätte früher droppen müssen."]},
  "woerter": [
   ("die Startzeit, die Startzeiten", "la hora de salida", "Unsere Startzeit ist um 9.40 Uhr am ersten Tee.", "Nuestra hora de salida es a las 9:40 en el tee del uno.", "Der Platz"),
   ("der Abschlag, die Abschläge", "el golpe de salida / el tee de salida", "Mein Abschlag am ersten Loch war viel zu kurz.", "Mi salida en el hoyo uno fue demasiado corta.", "Der Platz"),
   ("das Fairway, die Fairways", "la calle", "Der Ball liegt mitten auf dem Fairway.", "La bola está en medio de la calle.", "Der Platz"),
   ("das Rough", "el rough / la hierba alta", "Aus dem tiefen Rough komme ich kaum heraus.", "Del rough alto casi no consigo salir.", "Der Platz"),
   ("das Semirough", "el semirough", "Im Semirough liegt der Ball noch ganz gut.", "En el semirough la bola todavía está bastante bien.", "Der Platz"),
   ("das Vorgrün, die Vorgrüns", "el antegreen", "Vom Vorgrün putte ich lieber, als zu chippen.", "Desde el antegreen prefiero patear a hacer un chip.", "Der Platz"),
   ("das Grün, die Grüns", "el green", "Das Grün ist heute sehr schnell.", "El green está hoy muy rápido.", "Der Platz"),
   ("der Bunker, die Bunker", "el búnker", "Der Sand im Bunker ist nass und schwer.", "La arena del búnker está mojada y pesada.", "Der Platz"),
   ("die Penalty Area", "la zona de penalización", "Rechts vom Fairway liegt eine rote Penalty Area.", "A la derecha de la calle hay una zona de penalización roja.", "Der Platz"),
   ("das Aus", "el fuera de límites", "Hinter den weißen Pfählen ist Aus.", "Detrás de las estacas blancas es fuera de límites.", "Der Platz"),
   ("das Dogleg, die Doglegs", "el dogleg / la curva de la calle", "Das Dogleg nach links kann man nicht abkürzen.", "El dogleg a la izquierda no se puede recortar.", "Der Platz"),
   ("die Fahnenposition, die Fahnenpositionen", "la posición de la bandera", "Die Fahnenposition ist heute ganz hinten.", "Hoy la bandera está muy atrás.", "Der Platz"),
   ("die Drivingrange, die Drivingranges", "el campo de prácticas", "Vor der Runde schlage ich auf der Drivingrange ein paar Bälle.", "Antes de la vuelta pego unas bolas en el campo de prácticas.", "Der Platz"),
   ("das Übungsgrün, die Übungsgrüns", "el green de prácticas", "Auf dem Übungsgrün teste ich das Tempo.", "En el green de prácticas pruebo la velocidad.", "Der Platz"),
   ("der Flight, die Flights", "el grupo de juego", "Wir sind ein Flight zu dritt.", "Somos un grupo de tres.", "Regeln und Zählen"),
   ("der Zähler, die Zähler", "el marcador (la persona)", "Mein Zähler schreibt meine Schläge auf.", "Mi marcador apunta mis golpes.", "Regeln und Zählen"),
   ("die Scorekarte, die Scorekarten", "la tarjeta de resultados", "Nach der Runde prüfe ich die Scorekarte und unterschreibe sie.", "Después de la vuelta reviso la tarjeta y la firmo.", "Regeln und Zählen"),
   ("das Zählspiel", "el stroke play / juego por golpes", "Im Zählspiel zählt jeder Schlag.", "En el juego por golpes cuenta cada golpe.", "Regeln und Zählen"),
   ("das Lochspiel", "el match play / juego por hoyos", "Im Lochspiel gewinnt man Loch für Loch.", "En el match play se gana hoyo a hoyo.", "Regeln und Zählen"),
   ("Stableford", "stableford (puntos)", "Nach Stableford bekomme ich für ein Par zwei Punkte.", "En stableford consigo dos puntos por un par.", "Regeln und Zählen"),
   ("der Vierer, die Vierer", "el foursome (juego alterno)", "Im Vierer schlagen wir abwechselnd denselben Ball.", "En el foursome golpeamos la misma bola alternándonos.", "Regeln und Zählen"),
   ("brutto und netto", "bruto y neto", "Brutto war ich Vierter, netto Zweiter.", "En bruto fui cuarto; en neto, segundo.", "Regeln und Zählen"),
   ("der Handicap-Index", "el hándicap (índice)", "Mein Handicap-Index ist in diesem Jahr gesunken.", "Mi hándicap ha bajado este año.", "Regeln und Zählen"),
   ("das Playing Handicap", "el hándicap de juego", "Auf diesem Platz habe ich ein Playing Handicap von 21.", "En este campo tengo un hándicap de juego de 21.", "Regeln und Zählen"),
   ("Course Rating und Slope", "course rating y slope", "Course Rating und Slope sagen, wie schwer der Platz ist.", "El course rating y el slope dicen lo difícil que es el campo.", "Regeln und Zählen"),
   ("der Strafschlag, die Strafschläge", "el golpe de penalización", "Wenn ich aus der Penalty Area droppe, bekomme ich einen Strafschlag.", "Si dropo fuera de la zona de penalización, tengo un golpe de penalización.", "Regeln und Zählen"),
   ("die straflose Erleichterung", "el alivio sin penalización", "Vom Sprinklerdeckel gibt es straflose Erleichterung.", "Del aspersor hay alivio sin penalización.", "Regeln und Zählen"),
   ("der provisorische Ball", "la bola provisional", "Ich spiele einen provisorischen Ball, bevor ich suche.", "Juego una bola provisional antes de buscar.", "Regeln und Zählen"),
   ("droppen", "dropar", "Ich droppe aus Kniehöhe in der Erleichterungszone.", "Dropo desde la altura de la rodilla en la zona de alivio.", "Regeln und Zählen"),
   ("unspielbar", "injugable", "Der Ball liegt unspielbar an der Wurzel.", "La bola está injugable junto a la raíz.", "Regeln und Zählen"),
   ("das Besserlegen", "mejorar la bola (regla local)", "Im Winter gilt auf dem Fairway Besserlegen.", "En invierno se aplica mejorar la bola en calle.", "Regeln und Zählen"),
   ("durchspielen lassen", "dejar pasar", "Wir lassen den schnelleren Flight durchspielen.", "Dejamos pasar al grupo más rápido.", "Regeln und Zählen"),
   ("die Pitchmarke, die Pitchmarken", "el pique", "Jeder bessert seine Pitchmarke auf dem Grün aus.", "Cada uno arregla su pique en el green.", "Regeln und Zählen"),
   ("das Divot, die Divots", "la chuleta (de césped)", "Das Divot lege ich zurück und trete es fest.", "Vuelvo a poner la chuleta y la piso.", "Regeln und Zählen"),
   ("die Platzreife", "la habilitación para jugar en campo", "Ohne Platzreife darf man hier nicht auf den Platz.", "Sin la habilitación no se puede salir al campo aquí.", "Regeln und Zählen"),
   ("der Driver, die Driver", "el driver", "Mit dem Driver treffe ich heute kein Fairway.", "Con el driver hoy no encuentro ninguna calle.", "Schläger und Schwung"),
   ("das Hybrid, die Hybride", "el híbrido", "Aus dem Semirough nehme ich lieber das Hybrid.", "Desde el semirough prefiero el híbrido.", "Schläger und Schwung"),
   ("das Eisen, die Eisen", "el hierro", "Das Eisen 7 ist mein sicherster Schläger.", "El hierro 7 es mi palo más seguro.", "Schläger und Schwung"),
   ("das Wedge, die Wedges", "el wedge", "Mit dem Wedge spiele ich die kurzen Schläge ans Grün.", "Con el wedge juego los golpes cortos al green.", "Schläger und Schwung"),
   ("der Putter, die Putter", "el putter", "Mein Putter liegt heute richtig gut in der Hand.", "Hoy el putter me va muy bien en la mano.", "Schläger und Schwung"),
   ("der Schaft, die Schäfte", "la varilla", "Der Schaft ist mir zu weich.", "La varilla me resulta demasiado blanda.", "Schläger und Schwung"),
   ("der Loft", "el loft (inclinación de la cara)", "Mehr Loft heißt: der Ball fliegt höher.", "Más loft significa que la bola vuela más alto.", "Schläger und Schwung"),
   ("der Griff, die Griffe", "el grip / la empuñadura", "Mein Griff ist zu stark, sagt der Trainer.", "Mi grip es demasiado fuerte, dice el entrenador.", "Schläger und Schwung"),
   ("die Ansprechposition", "la posición de dirección (address)", "In der Ansprechposition stehe ich zu weit vom Ball weg.", "En la posición de dirección estoy demasiado lejos de la bola.", "Schläger und Schwung"),
   ("der Ausholschwung", "el backswing", "Mein Ausholschwung ist zu schnell.", "Mi backswing es demasiado rápido.", "Schläger und Schwung"),
   ("der Durchschwung", "el follow-through", "Nach dem Treffmoment fehlt mir der Durchschwung.", "Después del impacto me falta el acompañamiento.", "Schläger und Schwung"),
   ("die Schwungebene", "el plano de swing", "Die Schwungebene ist zu flach.", "El plano de swing es demasiado plano.", "Schläger und Schwung"),
   ("der Treffmoment", "el impacto", "Im Treffmoment ist die Schlagfläche offen.", "En el impacto la cara del palo está abierta.", "Schläger und Schwung"),
   ("die Gewichtsverlagerung", "el traspaso de peso", "Ohne Gewichtsverlagerung fehlt die Länge.", "Sin traspaso de peso falta distancia.", "Schläger und Schwung"),
   ("der Slice", "el slice", "Mein Slice fliegt immer nach rechts weg.", "Mi slice se va siempre a la derecha.", "Schläger und Schwung"),
   ("der Hook", "el hook", "Nach der Umstellung schlage ich eher einen Hook.", "Después del cambio pego más bien un hook.", "Schläger und Schwung"),
   ("der Draw", "el draw", "Ein kleiner Draw läuft auf dem Fairway weiter.", "Un draw suave corre más en la calle.", "Schläger und Schwung"),
   ("der Fade", "el fade", "Bei dieser Fahnenposition spiele ich einen Fade.", "Con esta bandera juego un fade.", "Schläger und Schwung"),
   ("toppen", "golpear la bola por arriba", "Wenn ich den Kopf hebe, toppe ich den Ball.", "Si levanto la cabeza, le doy por arriba a la bola.", "Schläger und Schwung"),
   ("den Ball fett treffen", "golpear gordo (tocar tierra antes)", "Ich habe den Ball fett getroffen, er blieb kurz.", "Le di gordo y la bola se quedó corta.", "Schläger und Schwung"),
   ("den Ball dünn treffen", "golpear fino (a media bola)", "Dünn getroffen fliegt der Ball flach über das Grün.", "Golpeada fina, la bola vuela baja y pasa el green.", "Schläger und Schwung"),
   ("der Socket", "el socketazo (golpe con el cuello)", "Ein Socket geht fast rechtwinklig nach rechts.", "Un socketazo sale casi en ángulo recto a la derecha.", "Schläger und Schwung"),
   ("der Chip, die Chips", "el chip", "Den Chip spiele ich flach und lasse ihn lang ausrollen.", "El chip lo juego bajo y lo dejo rodar mucho.", "Schläger und Schwung"),
   ("der Pitch, die Pitches", "el pitch", "Der Pitch über den Bunker ist riskant.", "El pitch por encima del búnker es arriesgado.", "Schläger und Schwung"),
   ("das Grün lesen", "leer el green", "Vor dem Putt lese ich das Grün von unten.", "Antes del putt leo el green desde abajo.", "Schläger und Schwung"),
   ("der Break", "la caída (del putt)", "Der Break ist größer, als er aussieht.", "La caída es mayor de lo que parece.", "Schläger und Schwung"),
   ("der Spin", "el efecto (spin)", "Mit frischen Rillen bekommt man mehr Spin.", "Con las ranuras nuevas se consigue más efecto.", "Schläger und Schwung"),
   ("der Carry", "el vuelo (carry)", "Mein Carry mit dem Eisen 7 liegt bei etwa 140 Metern.", "Mi vuelo con el hierro 7 son unos 140 metros.", "Schläger und Schwung"),
   ("die Schlägerkopfgeschwindigkeit", "la velocidad de la cabeza del palo", "Mehr Schlägerkopfgeschwindigkeit bringt mehr Länge.", "Más velocidad de palo da más distancia.", "Schläger und Schwung"),
   ("der Cut", "el corte", "Zwei Schläge haben ihm für den Cut gefehlt.", "Le faltaron dos golpes para pasar el corte.", "Turnier und Medien"),
   ("das Stechen", "el desempate (playoff)", "Nach dem Stechen am 18. stand der Sieger fest.", "Tras el desempate en el 18 se decidió el ganador.", "Turnier und Medien"),
   ("der Titelverteidiger, die Titelverteidiger", "el defensor del título", "Der Titelverteidiger spielt eine schwache Runde.", "El defensor del título hace una vuelta floja.", "Turnier und Medien"),
   ("die Führung", "el liderato", "Nach neun Löchern hat sie die Führung übernommen.", "Tras nueve hoyos se ha puesto líder.", "Turnier und Medien"),
   ("unter Par", "bajo par", "Er liegt vier unter Par.", "Está cuatro bajo par.", "Turnier und Medien"),
   ("über Par", "sobre par", "Nach dem Bunker war ich zwei über Par.", "Después del búnker iba dos sobre par.", "Turnier und Medien"),
   ("die Runde, die Runden", "la vuelta", "Meine beste Runde waren 82 Schläge.", "Mi mejor vuelta fueron 82 golpes.", "Turnier und Medien"),
   ("das Preisgeld", "el premio en metálico", "Das Preisgeld teilen sich die ersten zehn.", "El premio se lo reparten los diez primeros.", "Turnier und Medien"),
   ("der Caddie, die Caddies", "el caddie", "Der Caddie hat ihm zum Eisen 6 geraten.", "El caddie le recomendó el hierro 6.", "Turnier und Medien"),
   ("das Birdie, die Birdies", "el birdie", "Am letzten Loch hat sie noch ein Birdie gemacht.", "En el último hoyo hizo un birdie.", "Turnier und Medien"),
   ("das Bogey, die Bogeys", "el bogey", "Drei Bogeys in Folge haben mir die Runde kaputt gemacht.", "Tres bogeys seguidos me estropearon la vuelta.", "Turnier und Medien"),
   ("das Eagle, die Eagles", "el eagle", "Ein Eagle am Par 5 bringt im Stableford viele Punkte.", "Un eagle en el par 5 da muchos puntos en stableford.", "Turnier und Medien"),
  ],
  "luecken": [
   ("Hätte ich das Eisen 7 genommen, ___ der Ball auf dem Grün.", ["wäre", "würde", "hätte"], 0, "Si hubiera cogido el hierro 7, la bola estaría en el green."),
   ("Wenn ich den Putt richtig gelesen hätte, ___ er gefallen.", ["wäre", "hätte", "würde"], 0, "Si hubiera leído el putt, habría entrado."),
   ("Ich ___ den provisorischen Ball ansagen müssen.", ["hätte", "wäre", "würde"], 0, "Tendría que haber anunciado la bola provisional."),
   ("Mit mehr Loft ___ der Ball weicher gelandet.", ["wäre", "hätte", "würde"], 0, "Con más loft la bola habría aterrizado más blanda."),
   ("Wenn der Sand trocken gewesen ___, wäre der Schlag leichter gewesen.", ["wäre", "hätte", "würde"], 0, "Si la arena hubiera estado seca, el golpe habría sido más fácil."),
   ("Ohne den Strafschlag ___ ich zwei Punkte mehr gehabt.", ["hätte", "wäre", "würde"], 0, "Sin el golpe de penalización habría tenido dos puntos más."),
   ("Aus dem Rough ___ ich besser das Hybrid genommen.", ["hätte", "wäre", "würde"], 0, "Desde el rough habría hecho mejor en coger el híbrido."),
   ("Wenn wir den Flight hinter uns hätten ___, wäre es ruhiger gewesen.", ["durchspielen lassen", "durchspielen gelassen", "durchgespielt lassen"], 0, "Si hubiéramos dejado pasar al grupo de detrás, habría sido más tranquilo."),
   ("Der Ball liegt ___ an der Wurzel.", ["unspielbar", "unspielbare", "unspielbaren"], 0, "La bola está injugable junto a la raíz."),
   ("Vom Sprinklerdeckel gibt es ___ Erleichterung.", ["straflose", "strafloser", "straflosen"], 0, "Del aspersor hay alivio sin penalización."),
   ("Ich droppe ___ Kniehöhe.", ["aus", "für", "gegen"], 0, "Dropo desde la altura de la rodilla."),
   ("Nach der Runde unterschreibe ich ___ Scorekarte.", ["die", "der", "den"], 0, "Después de la vuelta firmo la tarjeta."),
   ("Im Zählspiel zählt ___ Schlag.", ["jeder", "jedes", "jeden"], 0, "En el juego por golpes cuenta cada golpe."),
   ("Mein Zähler schreibt ___ Schläge auf.", ["meine", "meinen", "mein"], 0, "Mi marcador apunta mis golpes."),
   ("Für ein Par bekomme ich nach Stableford zwei ___.", ["Punkte", "Punkten", "Punkt"], 0, "Por un par consigo dos puntos en stableford."),
   ("Zwei Schläge haben ihm ___ den Cut gefehlt.", ["für", "zu", "an"], 0, "Le faltaron dos golpes para el corte."),
  ]},
 {"id": "fussball", "emoji": "⚽", "titel": "Fußball", "es": "Fútbol: táctica, lesiones y fichajes",
  "grammatik": {"titel": "Passiv in Präteritum und Perfekt",
   "es": "Así habla la prensa deportiva: lo importante es lo que pasó, no quién lo hizo. Pretérito: wurde + participio. Perfecto: ist + participio + worden (nunca «geworden»).",
   "regel": "Präteritum: Der Trainer wurde entlassen. Perfekt: Er ist ausgewechselt worden. Plural: Die Verträge wurden aufgelöst. Mit Modalverb: Der Elfmeter musste wiederholt werden.",
   "beispiele": ["Der Trainer wurde nach dem Spiel entlassen.", "Er ist in der 70. Minute ausgewechselt worden.", "Die Partie wurde durch einen Elfmeter entschieden.", "Der Vertrag ist bis 2029 verlängert worden."],
   "fehler": ["❌ Er ist ausgewechselt geworden. → ✅ Er ist ausgewechselt worden.", "❌ Der Trainer wurde entlassen worden. → ✅ Der Trainer wurde entlassen."]},
  "woerter": [
   ("die Viererkette, die Viererketten", "la línea de cuatro", "Gegen tief stehende Gegner spielt er lieber mit Viererkette.", "Contra rivales replegados prefiere jugar con línea de cuatro.", "Taktik und Positionen"),
   ("die Dreierkette, die Dreierketten", "la línea de tres (defensa de tres)", "Mit Dreierkette stehen wir hinten sicherer.", "Con línea de tres estamos más seguros atrás.", "Taktik und Positionen"),
   ("die Doppelsechs", "el doble pivote", "Die Doppelsechs macht den Raum vor der Abwehr dicht.", "El doble pivote tapa el espacio delante de la defensa.", "Taktik und Positionen"),
   ("die Raute", "el rombo (en el medio campo)", "In der Raute spielt der Zehner ganz vorn.", "En el rombo el mediapunta juega arriba del todo.", "Taktik und Positionen"),
   ("die falsche Neun", "el falso nueve", "Ohne Mittelstürmer spielt er mit einer falschen Neun.", "Sin delantero centro juega con un falso nueve.", "Taktik und Positionen"),
   ("der Schienenspieler, die Schienenspieler", "el carrilero", "Der Schienenspieler rennt die ganze Seite rauf und runter.", "El carrilero sube y baja toda la banda.", "Taktik und Positionen"),
   ("der Sechser, die Sechser", "el pivote (mediocentro defensivo)", "Unser Sechser räumt vor der Abwehr auf.", "Nuestro pivote limpia delante de la defensa.", "Taktik und Positionen"),
   ("der Achter, die Achter", "el interior (mediocentro)", "Als Achter muss er nach vorn und nach hinten arbeiten.", "Como interior tiene que trabajar para arriba y para atrás.", "Taktik und Positionen"),
   ("der Zehner, die Zehner", "el mediapunta", "Der Zehner sucht die Lücke zwischen den Linien.", "El mediapunta busca el hueco entre líneas.", "Taktik und Positionen"),
   ("der Innenverteidiger, die Innenverteidiger", "el central", "Der junge Innenverteidiger hat gut geklärt.", "El central joven despejó bien.", "Taktik und Positionen"),
   ("der Außenverteidiger, die Außenverteidiger", "el lateral", "Unser Außenverteidiger schaltet sich oft in den Angriff ein.", "Nuestro lateral se suma muchas veces al ataque.", "Taktik und Positionen"),
   ("das Pressing", "la presión", "Ihr Pressing beginnt schon beim Torwart.", "Su presión empieza ya en el portero.", "Taktik und Positionen"),
   ("das Gegenpressing", "la contrapresión", "Nach dem Ballverlust funktioniert das Gegenpressing nicht.", "Tras perder el balón no funciona la contrapresión.", "Taktik und Positionen"),
   ("das Umschaltspiel", "la transición", "Im Umschaltspiel sind sie richtig gefährlich.", "En transición son realmente peligrosos.", "Taktik und Positionen"),
   ("der Spielaufbau", "la salida de balón", "Der Spielaufbau von hinten ist noch zu langsam.", "La salida de balón desde atrás todavía es muy lenta.", "Taktik und Positionen"),
   ("der Konter, die Konter", "el contragolpe", "Der Siegtreffer fiel nach einem schnellen Konter.", "El gol de la victoria llegó tras un contragolpe rápido.", "Taktik und Positionen"),
   ("tief stehen", "replegarse / estar replegado", "Wenn wir tief stehen, fehlt vorn die Anspielstation.", "Si nos replegamos, arriba falta a quién pasarle.", "Taktik und Positionen"),
   ("die Restverteidigung", "las vigilancias (defensa preparada mientras se ataca)", "Bei Ecken muss die Restverteidigung wach sein.", "En los córners las vigilancias tienen que estar atentas.", "Taktik und Positionen"),
   ("der Halbraum, die Halbräume", "el pasillo interior", "Im linken Halbraum hat er viel Platz.", "En el pasillo interior izquierdo tiene mucho espacio.", "Taktik und Positionen"),
   ("die Raumdeckung", "la defensa en zona", "Bei Standards spielen wir Raumdeckung.", "En las acciones a balón parado defendemos en zona.", "Taktik und Positionen"),
   ("die Manndeckung", "el marcaje al hombre", "Gegen den Zehner hilft nur Manndeckung.", "Contra el mediapunta solo sirve el marcaje al hombre.", "Taktik und Positionen"),
   ("die Abseitsfalle", "la trampa del fuera de juego", "Die Abseitsfalle hat zweimal funktioniert.", "La trampa del fuera de juego funcionó dos veces.", "Taktik und Positionen"),
   ("die Standardsituation, die Standardsituationen", "la acción a balón parado", "Aus Standardsituationen machen sie die meisten Tore.", "La mayoría de sus goles vienen a balón parado.", "Taktik und Positionen"),
   ("der Kreuzbandriss, die Kreuzbandrisse", "la rotura de ligamento cruzado", "Nach dem Kreuzbandriss fehlt er ein halbes Jahr.", "Tras la rotura de cruzado estará medio año fuera.", "Verletzungen"),
   ("der Muskelfaserriss, die Muskelfaserrisse", "la rotura de fibras", "Den Muskelfaserriss hat er sich im Training zugezogen.", "La rotura de fibras se la hizo entrenando.", "Verletzungen"),
   ("die Zerrung, die Zerrungen", "la distensión / el tirón", "Eine Zerrung ist zum Glück nicht so schlimm.", "Una distensión por suerte no es tan grave.", "Verletzungen"),
   ("die Adduktorenprobleme", "las molestias en los aductores", "Er hat seit Wochen Adduktorenprobleme.", "Lleva semanas con molestias en los aductores.", "Verletzungen"),
   ("der Syndesmosebandriss", "la rotura del ligamento sindesmal", "Beim Syndesmosebandriss dauert es besonders lange.", "Con la rotura del ligamento sindesmal se tarda especialmente.", "Verletzungen"),
   ("der Meniskusschaden", "la lesión de menisco", "Der Meniskusschaden wurde erst im MRT entdeckt.", "La lesión de menisco se vio solo en la resonancia.", "Verletzungen"),
   ("die Gehirnerschütterung", "la conmoción cerebral", "Nach der Gehirnerschütterung musste er raus.", "Tras la conmoción cerebral tuvo que salir.", "Verletzungen"),
   ("das Sprunggelenk, die Sprunggelenke", "el tobillo", "Das Sprunggelenk ist noch dick.", "El tobillo todavía está hinchado.", "Verletzungen"),
   ("ausfallen", "causar baja / no poder jugar", "Er fällt für die englische Woche aus.", "Causa baja para la semana inglesa.", "Verletzungen"),
   ("die Reha", "la rehabilitación", "Die Reha läuft nach Plan.", "La rehabilitación va según lo previsto.", "Verletzungen"),
   ("das Aufbautraining", "el entrenamiento de readaptación", "Im Aufbautraining läuft er erst mal allein.", "En la readaptación corre primero solo.", "Verletzungen"),
   ("angeschlagen", "tocado (físicamente)", "Der Kapitän ist angeschlagen, spielt aber.", "El capitán está tocado, pero juega.", "Verletzungen"),
   ("ins Mannschaftstraining zurückkehren", "volver al entrenamiento con el grupo", "Nächste Woche kehrt er ins Mannschaftstraining zurück.", "La semana que viene vuelve al entrenamiento con el grupo.", "Verletzungen"),
   ("den Trainer entlassen", "destituir al entrenador", "Nach dem dritten Spiel ohne Sieg wurde der Trainer entlassen.", "Tras el tercer partido sin ganar destituyeron al entrenador.", "Trainer, Vertrag, Transfer"),
   ("beurlauben", "apartar del cargo", "Der Verein hat ihn erst einmal beurlaubt.", "El club lo ha apartado del cargo de momento.", "Trainer, Vertrag, Transfer"),
   ("der Interimstrainer, die Interimstrainer", "el entrenador interino", "Der Interimstrainer kommt aus der eigenen Jugend.", "El interino viene de la cantera.", "Trainer, Vertrag, Transfer"),
   ("der Nachfolger, die Nachfolger", "el sucesor", "Als Nachfolger wird ein Zweitligatrainer gehandelt.", "Como sucesor suena un entrenador de segunda.", "Trainer, Vertrag, Transfer"),
   ("der Sportdirektor, die Sportdirektoren", "el director deportivo", "Der Sportdirektor spricht von einem Neuanfang.", "El director deportivo habla de empezar de nuevo.", "Trainer, Vertrag, Transfer"),
   ("einen neuen Vertrag unterschreiben", "firmar un contrato nuevo", "Der Torwart hat einen neuen Vertrag unterschrieben.", "El portero ha firmado un contrato nuevo.", "Trainer, Vertrag, Transfer"),
   ("den Vertrag verlängern", "renovar el contrato", "Sie wollen den Vertrag um zwei Jahre verlängern.", "Quieren renovar el contrato dos años.", "Trainer, Vertrag, Transfer"),
   ("den Vertrag auflösen", "rescindir el contrato", "Beide Seiten haben den Vertrag aufgelöst.", "Ambas partes han rescindido el contrato.", "Trainer, Vertrag, Transfer"),
   ("die Vertragslaufzeit", "la duración del contrato", "Über die Vertragslaufzeit sagt der Verein nichts.", "Sobre la duración del contrato el club no dice nada.", "Trainer, Vertrag, Transfer"),
   ("die Ablösesumme, die Ablösesummen", "el traspaso (importe)", "Die Ablösesumme soll bei acht Millionen Euro liegen.", "El traspaso rondaría los ocho millones de euros.", "Trainer, Vertrag, Transfer"),
   ("ablösefrei", "libre (sin coste de traspaso)", "Im Sommer kann er ablösefrei wechseln.", "En verano puede cambiar de club gratis.", "Trainer, Vertrag, Transfer"),
   ("die Leihe, die Leihen", "la cesión", "Er wechselt für ein Jahr auf Leihbasis in die zweite Liga.", "Se va cedido un año a segunda.", "Trainer, Vertrag, Transfer"),
   ("die Kaufoption, die Kaufoptionen", "la opción de compra", "Die Leihe enthält eine Kaufoption.", "La cesión incluye una opción de compra.", "Trainer, Vertrag, Transfer"),
   ("die Ausstiegsklausel, die Ausstiegsklauseln", "la cláusula de salida", "Seine Ausstiegsklausel gilt nur bis Ende Juni.", "Su cláusula de salida vale solo hasta finales de junio.", "Trainer, Vertrag, Transfer"),
   ("der Medizincheck", "el reconocimiento médico", "Der Medizincheck ist für Donnerstag geplant.", "El reconocimiento médico está previsto para el jueves.", "Trainer, Vertrag, Transfer"),
   ("der Berater, die Berater", "el agente / representante", "Sein Berater hat mit drei Vereinen gesprochen.", "Su agente ha hablado con tres clubes.", "Trainer, Vertrag, Transfer"),
   ("der Kader", "la plantilla", "Der Kader ist zu dünn für drei Spiele pro Woche.", "La plantilla es demasiado corta para tres partidos por semana.", "Trainer, Vertrag, Transfer"),
   ("das Transferfenster", "el mercado de fichajes", "Vor Schluss des Transferfensters wird es immer hektisch.", "Antes de cerrar el mercado siempre hay nervios.", "Trainer, Vertrag, Transfer"),
   ("die Startelf", "el once inicial", "In der Startelf stehen zwei Neue.", "En el once inicial hay dos nuevos.", "Spiel, Presse und Radio"),
   ("der Joker, die Joker", "el revulsivo (suplente que entra)", "Der Joker hat nach zehn Minuten getroffen.", "El revulsivo marcó a los diez minutos.", "Spiel, Presse und Radio"),
   ("die Nachspielzeit", "el tiempo añadido", "In der Nachspielzeit fiel noch der Ausgleich.", "En el añadido llegó el empate.", "Spiel, Presse und Radio"),
   ("der Videobeweis", "el VAR", "Nach dem Videobeweis wurde das Tor zurückgenommen.", "Tras la revisión del VAR anularon el gol.", "Spiel, Presse und Radio"),
   ("das Handspiel", "las manos (infracción)", "Ob das Handspiel war, sieht man erst in der Zeitlupe.", "Si fueron manos solo se ve en la repetición.", "Spiel, Presse und Radio"),
   ("der Elfmeter, die Elfmeter", "el penalti", "Den Elfmeter hat der Torwart gehalten.", "El portero paró el penalti.", "Spiel, Presse und Radio"),
   ("die Gelb-Rote Karte", "la segunda amarilla (roja)", "Kurz vor der Pause gab es die Gelb-Rote Karte.", "Justo antes del descanso vino la segunda amarilla.", "Spiel, Presse und Radio"),
   ("die Rotsperre", "la sanción por roja", "Wegen der Rotsperre fehlt er zwei Spiele.", "Por la sanción se pierde dos partidos.", "Spiel, Presse und Radio"),
   ("der Abstiegskampf", "la lucha por la permanencia", "Im Abstiegskampf zählt jeder Punkt.", "En la lucha por la permanencia cuenta cada punto.", "Spiel, Presse und Radio"),
   ("die Relegation", "la promoción", "Platz 16 bedeutet Relegation.", "El puesto 16 significa promoción.", "Spiel, Presse und Radio"),
   ("der Tabellenführer", "el líder de la tabla", "Der Tabellenführer kommt am Samstag zu uns.", "El líder viene el sábado a nuestro campo.", "Spiel, Presse und Radio"),
   ("der Aufsteiger, die Aufsteiger", "el recién ascendido", "Der Aufsteiger spielt besser als erwartet.", "El recién ascendido juega mejor de lo esperado.", "Spiel, Presse und Radio"),
   ("die englische Woche, die englischen Wochen", "la semana inglesa", "In der englischen Woche rotiert er auf fünf Positionen.", "En la semana inglesa rota cinco posiciones.", "Spiel, Presse und Radio"),
   ("der Anschlusstreffer", "el gol que acorta distancias", "Der Anschlusstreffer fiel zu spät.", "El gol que acortaba llegó demasiado tarde.", "Spiel, Presse und Radio"),
   ("der Ausgleich", "el empate (gol)", "Der Ausgleich fiel nach einer Ecke.", "El empate llegó tras un córner.", "Spiel, Presse und Radio"),
   ("unter Druck stehen", "estar bajo presión", "Der Sportdirektor steht selbst unter Druck.", "El propio director deportivo está bajo presión.", "Spiel, Presse und Radio"),
   ("die Pressekonferenz, die Pressekonferenzen", "la rueda de prensa", "Auf der Pressekonferenz blieb er ruhig.", "En la rueda de prensa se mantuvo tranquilo.", "Spiel, Presse und Radio"),
  ],
  "schlagzeilen": [
   ("Nordstern Lindhausen trennt sich vom Trainer", "El Nordstern Lindhausen se separa de su entrenador"),
   ("Kapitän fällt nach Kreuzbandriss monatelang aus", "El capitán causa baja meses tras romperse el cruzado"),
   ("Interimstrainer soll die Wende im Abstiegskampf schaffen", "El interino debe dar la vuelta a la lucha por la permanencia"),
   ("Vertrag verlängert: Torwart bleibt bis 2030", "Contrato renovado: el portero se queda hasta 2030"),
   ("Ablösefrei zum Rivalen – Berater bestätigt Gespräche", "Libre al rival: el agente confirma las conversaciones"),
   ("Nach Videobeweis: Ausgleich in der Nachspielzeit zählt nicht", "Tras el VAR: el empate del añadido no cuenta"),
   ("Nach Roter Karte: Sperre für zwei Spiele", "Tras la roja directa: dos partidos de sanción"),
   ("Medizincheck bestanden – Leihe mit Kaufoption perfekt", "Reconocimiento médico superado: cesión con opción de compra cerrada"),
   ("Sportdirektor unter Druck: „Der Kader ist zu dünn“", "El director deportivo, bajo presión: «La plantilla es demasiado corta»"),
   ("Aufsteiger schlägt Tabellenführer durch späten Konter", "El recién ascendido gana al líder con un contragolpe tardío"),
  ],
  "luecken": [
   ("Der Trainer ___ nach dem Spiel entlassen.", ["wurde", "wurden", "worden"], 0, "El entrenador fue destituido tras el partido."),
   ("Er ist in der 70. Minute ausgewechselt ___.", ["worden", "geworden", "werden"], 0, "Fue sustituido en el minuto 70."),
   ("Die Verträge ___ im Sommer aufgelöst.", ["wurden", "wurde", "worden"], 0, "Los contratos se rescindieron en verano."),
   ("Der Elfmeter musste ___ werden.", ["wiederholt", "wiederholen", "wiederholte"], 0, "El penalti tuvo que repetirse."),
   ("Das Tor ist nach dem Videobeweis ___ worden.", ["zurückgenommen", "zurückgenommt", "zurücknehmen"], 0, "El gol fue anulado por el VAR."),
   ("Der Vertrag ___ bis 2029 verlängert worden.", ["ist", "hat", "wird"], 0, "El contrato ha sido renovado hasta 2029."),
   ("Von wem ___ der Ausgleich geschossen?", ["wurde", "ist", "hat"], 0, "¿Quién marcó el empate?"),
   ("Nach der Gehirnerschütterung ___ er sofort ausgewechselt.", ["wurde", "wurden", "worden"], 0, "Tras la conmoción cerebral lo sustituyeron enseguida."),
   ("Der Medizincheck ___ gestern gemacht worden.", ["ist", "hat", "wurde"], 0, "El reconocimiento médico se hizo ayer."),
   ("Zwei Spieler ___ für das Pokalspiel gesperrt.", ["sind", "ist", "hat"], 0, "Dos jugadores están sancionados para el partido de copa."),
   ("Im Abstiegskampf zählt ___ Punkt.", ["jeder", "jedes", "jeden"], 0, "En la lucha por la permanencia cuenta cada punto."),
   ("Wir spielen bei Standards ___ Raumdeckung.", ["mit", "auf", "an"], 0, "A balón parado defendemos en zona."),
   ("Er fällt ___ die englische Woche aus.", ["für", "auf", "zu"], 0, "Causa baja para la semana inglesa."),
   ("Nächste Woche kehrt er ___ Mannschaftstraining zurück.", ["ins", "im", "in dem"], 0, "La semana que viene vuelve al entrenamiento con el grupo."),
   ("Sein Berater hat ___ drei Vereinen gesprochen.", ["mit", "für", "über"], 0, "Su agente ha hablado con tres clubes."),
   ("Die Leihe enthält ___ Kaufoption.", ["eine", "einen", "ein"], 0, "La cesión incluye una opción de compra."),
  ]},
]

def bauen():
    out = []
    for t in THEMEN:
        tid = t["id"]
        items = []
        gruppen = []
        for i, w in enumerate(t["woerter"], 1):
            de, es, bsp, bes = w[:4]
            gruppe = w[4] if len(w) > 4 else ""
            if gruppe and gruppe not in gruppen:
                gruppen.append(gruppe)
            it = {"id": f"{tid}-w{i:02d}", "typ": "wort", "de": de, "es": es, "bsp": bsp, "bsp_es": bes}
            if gruppe:
                it["gruppe"] = gruppe
            items.append(it)
        for i, (satz, opt, ok, es) in enumerate(t["luecken"], 1):
            items.append({"id": f"{tid}-l{i:02d}", "typ": "luecke", "satz": satz, "opt": opt, "ok": ok, "es": es})
        eintrag = {"id": tid, "emoji": t["emoji"], "titel": t["titel"], "es": t["es"], "grammatik": t["grammatik"], "items": items}
        if gruppen:
            eintrag["gruppen"] = gruppen
        if t.get("schlagzeilen"):
            eintrag["schlagzeilen"] = [{"de": a, "es": b} for a, b in t["schlagzeilen"]]
        out.append(eintrag)
    return {"titel": "Themen", "themen": out}

def pruefen(d):
    fehler, es_alle, ids, titel = [], set(), set(), set()
    for t in d["themen"]:
        woerter = [it for it in t["items"] if it["typ"] == "wort"]
        luecken = [it for it in t["items"] if it["typ"] == "luecke"]
        if t["grammatik"]["titel"] in titel:
            fehler.append(f"{t['id']}: die Grammatik-Notiz „{t['grammatik']['titel']}“ gibt es schon")
        titel.add(t["grammatik"]["titel"])
        # Themen mit Gruppen (die neueren): 4 Gruppen, 40 Wörter, 16 Lücken, jede Gruppe mit Substanz
        if t.get("gruppen"):
            if len(t["gruppen"]) < 4:
                fehler.append(f"{t['id']}: {len(t['gruppen'])} Gruppen, erwartet mindestens 4")
            if len(woerter) < 40:
                fehler.append(f"{t['id']}: {len(woerter)} Wörter, erwartet mindestens 40")
            if len(luecken) < 16:
                fehler.append(f"{t['id']}: {len(luecken)} Lücken, erwartet mindestens 16")
            for g in t["gruppen"]:
                n = sum(1 for it in woerter if it.get("gruppe") == g)
                if n < 5:
                    fehler.append(f"{t['id']}: Gruppe „{g}“ hat nur {n} Wörter")
            ohne = [it["id"] for it in woerter if not it.get("gruppe")]
            if ohne:
                fehler.append(f"{t['id']}: Wörter ohne Gruppe: {', '.join(ohne)}")
        elif len(woerter) < 12 or len(luecken) < 8:
            fehler.append(f"{t['id']}: zu wenig Wörter oder Lücken ({len(woerter)}/{len(luecken)})")
        for z in t.get("schlagzeilen", []):
            if not z["de"].strip() or not z["es"].strip():
                fehler.append(f"{t['id']}: Schlagzeile unvollständig")
        if "schlagzeilen" in t and len(t["schlagzeilen"]) != 10:
            fehler.append(f"{t['id']}: erwartet 10 Schlagzeilen, nicht {len(t['schlagzeilen'])}")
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
