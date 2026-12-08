"""Kasus-Training: Regeln, Grundlagen (Tabellen & Tricks) und die Liste aller Stufen."""

TITEL = "Kasus-Training"
ES = "Nominativ, Akkusativ y Dativ, paso a paso"
SCHWELLE = 0.8   # Anteil richtig in einer Runde, um die nächste Stufe zu öffnen
RUNDE = 10       # Aufgaben pro Runde

# Alle Stufen; "bereit" setzt gen_kasus.py, sobald es tools/kasus/stufeNN.py gibt.
STUFEN = [
    dict(nr=1, emoji="👤", titel="Nominativ oder Akkusativ?", es="Nominativ o Akkusativ: der/den, ein/einen"),
    dict(nr=2, emoji="🎁", titel="Dativ: wer etwas bekommt", es="Dativ: la persona que recibe y los verbos con Dativ"),
    dict(nr=3, emoji="🧭", titel="Präpositionen: immer Akkusativ, immer Dativ", es="Preposiciones fijas con Akkusativ o Dativ"),
    dict(nr=4, emoji="📦", titel="Wechselpräpositionen: wo? oder wohin?", es="wo → Dativ, wohin → Akkusativ; liegen/legen, stehen/stellen, hängen"),
    dict(nr=5, emoji="🔑", titel="mein, dein, kein …", es="Posesivos y kein"),
    dict(nr=6, emoji="🗣️", titel="Pronomen: ihn oder ihm?", es="Pronombres personales: ihn/ihm, sie/ihr …"),
    dict(nr=7, emoji="✉️", titel="Alles zusammen: kurze Texte", es="Todo mezclado: emails y conversaciones con huecos"),
]

ENTSCHEIDET = [
    dict(h="a) Die Funktion im Satz", farbe="N",
         p="Pregunta al verbo. ¿Quién hace algo? → Wer? → Nominativ (sujeto). ¿A quién o qué? → Wen? / Was? → Akkusativ "
           "(objeto directo). ¿A quién se le da algo? → Wem? → Dativ (quien recibe).",
         liste=["Der Chef (Wer?) ruft den Kunden (Wen?) an.", "Ich gebe dem Prüfer (Wem?) den Schlüssel (Was?)."]),
    dict(h="b) Das Verb", farbe="D",
         p="Algunos verbos piden Dativ: helfen, danken, antworten, gratulieren, glauben, gefallen, gehören, passen, schmecken, "
           "fehlen, wehtun. Los verbos de dar y enviar (geben, zeigen, schicken, erklären, bringen, schreiben, sagen) llevan "
           "dos objetos: la persona en Dativ y la cosa en Akkusativ. Y fragen, anrufen, besuchen y bitten llevan Akkusativ, "
           "aunque en español digas «le».",
         liste=["Ich helfe dir.", "Das gefällt mir.", "Ich frage den Chef."]),
    dict(h="c) Die Präposition", farbe="A",
         p="Siempre Akkusativ: durch, für, gegen, ohne, um. Siempre Dativ: aus, bei, mit, nach, seit, von, zu. "
           "Wechselpräpositionen (an, auf, hinter, in, neben, über, unter, vor, zwischen): wo? → Dativ, wohin? → Akkusativ.",
         liste=["für den Kunden · mit dem Kollegen", "Das Messgerät liegt auf dem Tisch. (wo?)",
                "Ich lege das Messgerät auf den Tisch. (wohin?)"]),
]

TRICKS = [
    "En Akkusativ solo cambia el masculino: der → den, ein → einen, kein → keinen, mein → meinen. "
    "Femenino, neutro y plural se quedan igual.",
    "Dativ: dem (masculino y neutro), der (femenino), den (plural). En Dativ plural el sustantivo añade -n: "
    "die Kinder → den Kindern, die Elektriker → den Elektrikern (si ya termina en -n o en -s, nada: den Kollegen, den Fans).",
    "Contracciones con Dativ: im = in dem, am = an dem, zum = zu dem, zur = zu der, vom = von dem, beim = bei dem. "
    "Con Akkusativ: ins = in das.",
    "Algunos masculinos añaden -n fuera del Nominativ (n-Deklination): der Kollege → den / dem Kollegen, "
    "der Kunde → den / dem Kunden, der Herr → den / dem Herrn.",
    "El orden de la frase no decide el caso: en «Den Elfmeter hält der Torwart» el artículo te dice quién para el penalti.",
    "«Me gusta / me duele / me falta» → mir gefällt / mir tut … weh / mir fehlt: la persona va en Dativ.",
]

FEHLER = [
    dict(falsch="Ich helfe dich.", richtig="Ich helfe dir.", warum="helfen lleva Dativ."),
    dict(falsch="Ich frage ihm.", richtig="Ich frage ihn.", warum="fragen lleva Akkusativ, aunque en español sea «le pregunto»."),
    dict(falsch="Ich besuche zu meiner Oma.", richtig="Ich besuche meine Oma.",
         warum="La «a personal» del español («visito a mi abuela») no se traduce."),
    dict(falsch="Es gibt ein Fehler.", richtig="Es gibt einen Fehler.", warum="«es gibt» lleva Akkusativ."),
    dict(falsch="Das gefällt mich.", richtig="Das gefällt mir.", warum="Como «me gusta»: la persona va en Dativ."),
    dict(falsch="Ich gebe den Chef den Bericht.", richtig="Ich gebe dem Chef den Bericht.",
         warum="Quien recibe va en Dativ: dem Chef."),
    dict(falsch="Ich fahre mit den Bus.", richtig="Ich fahre mit dem Bus.", warum="mit siempre lleva Dativ."),
]

REGELN = [
    dict(id="kas-wer-wen", stufe=1,
         titel="Nominativ oder Akkusativ: Wer? – Wen?",
         muster="Wer / Was macht etwas? → Nominativ: der · ein\nWen / Was? → Akkusativ: den · einen\n"
                "Nur das Maskulinum ändert sich: der → den, ein → einen",
         erklaerung_es="El sujeto (quien hace la acción) va en Nominativ; el objeto directo, en Akkusativ. Pregunta al verbo: "
                       "«¿Quién llama?» → Wer? → Nominativ; «¿A quién o qué busco?» → Wen? / Was? → Akkusativ. En Akkusativ "
                       "solo cambia el masculino (der → den, ein → einen); die, das y el plural se quedan igual. El orden de "
                       "la frase no decide: en «Den Elfmeter hält der Torwart» el sujeto es der Torwart, aunque vaya detrás.",
         beispiele=["Der Chef ruft gleich zurück.", "Ich brauche einen Schraubendreher.", "Den Elfmeter hält der Torwart."],
         fehler=[dict(falsch="Ich brauche ein Schraubendreher.", richtig="Ich brauche einen Schraubendreher.",
                      warum="der Schraubendreher es masculino y objeto directo: ein → einen."),
                 dict(falsch="Den Prüfer kommt morgen.", richtig="Der Prüfer kommt morgen.",
                      warum="¿Quién viene? Es el sujeto: Nominativ.")]),
    dict(id="kas-sein-gibt", stufe=1,
         titel="sein → Nominativ · es gibt → Akkusativ",
         muster="Das ist der Prüfer. (sein, werden, heißen, bleiben + Nominativ)\nEs gibt einen Fehler. (es gibt + Akkusativ)",
         erklaerung_es="Con sein (y werden, heißen, bleiben) no hay objeto: lo que va detrás es la misma persona o cosa que el "
                       "sujeto y va en Nominativ. «Es gibt» (hay) funciona distinto que en español: lo que hay es el objeto "
                       "directo y va en Akkusativ: es gibt einen Fehler, es gibt keinen Kaffee mehr.",
         beispiele=["Ist das der Prüfer für die DGUV-Prüfung?", "Es gibt einen Fehler im Schaltplan."],
         fehler=[dict(falsch="Das ist den Chef.", richtig="Das ist der Chef.", warum="Con sein va Nominativ."),
                 dict(falsch="Es gibt ein Kurzschluss.", richtig="Es gibt einen Kurzschluss.",
                      warum="«es gibt» lleva Akkusativ: der Kurzschluss → einen Kurzschluss.")]),
    dict(id="kas-akk-verben", stufe=1,
         titel="fragen, anrufen, besuchen, bitten + Akkusativ",
         muster="Ich frage den Chef. · Ich rufe den Kunden an.\nIch besuche meine Eltern. · Ich bitte den Techniker um Hilfe.",
         erklaerung_es="En español decimos «le pregunto», «le llamo» o «le pido»; en alemán estos verbos llevan Akkusativ: "
                       "fragen, anrufen, besuchen, bitten (um + Akkusativ), kennen, sehen, treffen. Y la «a personal» del "
                       "español («visito a mis padres») no se traduce: Ich besuche meine Eltern, sin preposición.",
         beispiele=["Morgen frage ich den Chef.", "Ich rufe den Kunden morgen an."],
         fehler=[dict(falsch="Ich frage ihm.", richtig="Ich frage ihn.",
                      warum="fragen lleva Akkusativ, aunque en español sea «le pregunto»."),
                 dict(falsch="Ich rufe dem Kunden an.", richtig="Ich rufe den Kunden an.", warum="anrufen lleva Akkusativ."),
                 dict(falsch="Ich besuche zu meinen Eltern.", richtig="Ich besuche meine Eltern.",
                      warum="La «a personal» del español no existe en alemán.")]),
    dict(id="kas-empfaenger", stufe=2,
         titel="Dativ: wer etwas bekommt (Wem?)",
         muster="geben, zeigen, schicken, erklären, bringen, schreiben, sagen:\n"
                "jemandem (Dativ: Person) + etwas (Akkusativ: Sache)\nIch gebe dem Prüfer den Schlüssel.",
         erklaerung_es="Con los verbos de dar, enseñar, enviar o explicar hay dos objetos: la persona que recibe va en Dativ "
                       "(Wem?) y la cosa en Akkusativ (Was?). Es como el «le» y el «lo» del español: le doy (Dativ) la llave "
                       "(Akkusativ). Formas del Dativ: dem (masculino y neutro), der (femenino), den + -n (plural). Si los "
                       "dos objetos son sustantivos, primero va el Dativ; un pronombre de cosa (es, ihn, sie) va delante: "
                       "Ich zeige es Ihnen.",
         beispiele=["Ich gebe dem Prüfer den Schlüssel für den Keller.", "Der Arzt gibt mir eine Krankmeldung."],
         fehler=[dict(falsch="Ich gebe den Chef den Bericht.", richtig="Ich gebe dem Chef den Bericht.",
                      warum="El jefe recibe el informe: Dativ, dem Chef."),
                 dict(falsch="Ich schicke die Firma den Bericht.", richtig="Ich schicke der Firma den Bericht.",
                      warum="La empresa recibe algo: Dativ femenino → der Firma.")]),
    dict(id="kas-dativ-verben", stufe=2,
         titel="helfen, danken, gefallen … + Dativ",
         muster="helfen, danken, antworten, gratulieren, glauben,\ngehören, gefallen, schmecken, passen, fehlen, wehtun + Dativ\n"
                "Ich helfe dir. · Das gefällt mir. · Der Hammer gehört dem Kollegen.",
         erklaerung_es="Algunos verbos llevan Dativ aunque en español la persona parezca objeto directo: helfen (ayudar), "
                       "danken (dar las gracias), antworten (contestar), gratulieren (felicitar), glauben (creer a alguien). "
                       "Con gefallen, schmecken, passen, fehlen, gehören y wehtun pasa como con «me gusta»: la persona va en "
                       "Dativ (mir) y la cosa es el sujeto: Das Werkzeug gefällt mir. Truco: si en español dices «me gusta, "
                       "me duele, me falta, me viene bien», en alemán es mir.",
         beispiele=["Kannst du mir kurz helfen?", "Der Termin passt mir nicht.", "Mir tut der Rücken weh."],
         fehler=[dict(falsch="Ich helfe dich.", richtig="Ich helfe dir.", warum="helfen lleva Dativ: dir, no dich."),
                 dict(falsch="Das gefällt mich.", richtig="Das gefällt mir.", warum="Como «me gusta»: la persona va en Dativ."),
                 dict(falsch="Ich danke dich.", richtig="Ich danke dir.", warum="danken lleva Dativ.")]),
]
