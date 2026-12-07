"""Kapitel 6 – Die Dienstreise. Neu: Plusquamperfekt, bevor / nachdem. Wiederholung: Passiv, Adjektivdeklination."""
from bausteine import S, L, K, P, W

PQP = ["k-plusquam"]
BN = ["k-bevor-nachdem"]
PAS = ["k-passiv"]
ADJ = ["k-adjektiv"]

KAPITEL = dict(
    id="kap06", nr=6, titel="Die Dienstreise", es="El viaje de trabajo", zeit="Januar", emoji="🚄",
    wiederholung=["k-passiv", "k-adjektiv"],
    regeln=[
        dict(
            id="k-plusquam",
            titel="Plusquamperfekt: hatte / war + Partizip II",
            muster=("Lo que pasó ANTES de otro momento del pasado:\n"
                    "   Herr Brenner HATTE einen Vortrag GEHÖRT. Am nächsten Tag RIEF er Lena.\n"
                    "hatte / war en posición 2 · Partizip II al final\n"
                    "ich hatte · du hattest · er/sie hatte · wir hatten · ihr hattet · sie/Sie hatten\n"
                    "ich war · du warst · er/sie war · wir waren · ihr wart · sie/Sie waren\n"
                    "haben o sein: igual que en el Perfekt   gehört → hatte gehört · angekommen → war angekommen"),
            erklaerung_es=(
                "El Plusquamperfekt cuenta algo que pasó antes de otro momento del pasado, como el pluscuamperfecto español "
                "(«había oído»). Se forma igual que el Perfekt, pero con haben o sein en pasado: hatte gehört, war angekommen. "
                "Los verbos que hacen el Perfekt con sein (kommen, fahren, gehen, bleiben…) llevan war. "
                "Se usa sobre todo al contar una historia en pasado: lo que ocurrió primero va en Plusquamperfekt y lo de después, "
                "en Präteritum («Herr Brenner hatte einen Vortrag gehört. Am nächsten Tag rief er Lena»). "
                "Hablado y escrito: en la narración y por escrito, la otra parte va en Präteritum («…, rief er Lena», «…, gingen wir essen»); "
                "al hablar, mucha gente usa el Perfekt («Am nächsten Tag hat er mich in sein Büro gerufen»), y también es correcto. "
                "Präteritum de los verbos de este capítulo: rufen → rief, gehen → ging, geben → gab; los regulares con -te: testen → testete. "
                "Si cuentas en presente, no hace falta el Plusquamperfekt: basta el Perfekt."),
            beispiele=[
                "Herr Brenner hatte auf einer Messe einen Vortrag über KI gehört.",
                "Er hatte uns versprochen",
                "Niemand hatte die Stecker vor dem Einbau geprüft.",
                "Man hatte ihm leider eine alte Anleitung gegeben.",
                "Nachdem wir in München angekommen waren, gingen wir direkt zum Hersteller.",
            ],
            fehler=[
                dict(falsch="Er hatte einen Vortrag hören.", richtig="Er hatte einen Vortrag gehört.",
                     warum="Con hatte/war, el segundo verbo va en Partizip II."),
                dict(falsch="Wir hatten in München angekommen.", richtig="Wir waren in München angekommen.",
                     warum="ankommen hace el Perfekt con sein (ist angekommen) → Plusquamperfekt con war."),
                dict(falsch="Niemand hat die Stecker geprüft hatte.", richtig="Niemand hatte die Stecker geprüft.",
                     warum="Solo un verbo auxiliar: hatte en posición 2 y el Partizip II al final."),
            ],
        ),
        dict(
            id="k-bevor-nachdem",
            titel="bevor und nachdem: zuerst, dann",
            muster=("NACHDEM = después de (que): lo de la subordinada pasa PRIMERO\n"
                    "   Nachdem Carlos den Fehler erklärt HAT, IST es still.          Perfekt → principal en presente\n"
                    "   Nachdem ich den Fehler erklärt HATTE, WAR es ganz still.       Plusquamperfekt → principal en Präteritum\n"
                    "BEVOR = antes de (que): lo de la subordinada pasa DESPUÉS\n"
                    "   Bevor sie zurückFAHREN, ESSEN sie zusammen.                    mismo tiempo en las dos partes\n"
                    "Verbo al final; si la subordinada va primero, la principal empieza por el verbo."),
            erklaerung_es=(
                "bevor y nachdem son conjunciones subordinantes, como weil: el verbo conjugado va al final. "
                "bevor = antes de (que); nachdem = después de (que). "
                "Con nachdem, la subordinada va un paso atrás en el tiempo: si la principal está en presente, nachdem va con Perfekt "
                "(«Nachdem Carlos den Fehler erklärt hat, ist es still»); si la principal está en pasado, nachdem va con "
                "Plusquamperfekt y la principal, en Präteritum («Nachdem ich den Fehler erklärt hatte, war es ganz still», "
                "«Nachdem wir angekommen waren, gingen wir essen»). Al hablar también se oye la principal en Perfekt "
                "(«…, sind wir essen gegangen»); por escrito, mejor Präteritum. "
                "Con bevor no hace falta cambiar de tiempo: las dos partes van en el mismo. "
                "Ojo: «antes de comer» no se dice con bevor + infinitivo, sino «bevor wir essen» o «vor dem Essen»; "
                "y «después de comer», «nachdem wir gegessen haben» o «nach dem Essen»."),
            beispiele=[
                "Nachdem Carlos den Fehler erklärt hat, ist es ganz still im Raum.",
                "Nachdem Herr Wagner ihnen die Halle gezeigt hat, sitzen sie noch eine Stunde zusammen.",
                "Bevor sie zurückfahren, essen sie zusammen",
                "Nachdem ich den Fehler erklärt hatte, war es ganz still.",
            ],
            fehler=[
                dict(falsch="Nachdem er den Vortrag gehört hat, rief er Lena an.", richtig="Nachdem er den Vortrag gehört hatte, rief er Lena an.",
                     warum="La principal está en pasado (rief an) → nachdem + Plusquamperfekt."),
                dict(falsch="Bevor sie fahren zurück, essen sie zusammen.", richtig="Bevor sie zurückfahren, essen sie zusammen.",
                     warum="En la subordinada el verbo va al final, y el separable va junto: zurückfahren."),
                dict(falsch="Nachdem dem Essen gehen sie zum Bahnhof.", richtig="Nach dem Essen gehen sie zum Bahnhof.",
                     warum="Con un sustantivo se usa la preposición nach (+ Dativ); nachdem necesita una frase con verbo."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Im Zug nach München",
            absaetze=[
                P("Mitte Januar liegt in Stuttgart viel Schnee. Um sieben Uhr morgens sitzen Carlos und Lena im ICE nach München. "
                  "Frau Krüger schickt sie zum Hersteller von KIRA. Dort sollen sie den Fehler vom Dezember erklären.",
                  "A mediados de enero hay mucha nieve en Stuttgart. A las siete de la mañana, Carlos y Lena van sentados en el ICE "
                  "a Múnich. La señora Krüger los envía al fabricante de KIRA. Allí tienen que explicar el fallo de diciembre."),
                P("Kurz hinter Ulm bleibt der Zug stehen. „Wegen des Schnees haben wir eine Verspätung von etwa zwanzig Minuten“, "
                  "sagt eine Stimme durch den Lautsprecher. Lena seufzt und holt für beide einen heißen Tee aus dem Bordrestaurant.",
                  "Poco después de Ulm, el tren se para. —Por la nieve llevamos un retraso de unos veinte minutos —dice una voz "
                  "por megafonía. Lena suspira y va a buscar un té caliente para cada uno al vagón restaurante."),
                P("„Wie hat das mit KIRA eigentlich angefangen?“, fragt Carlos. „Letzten Sommer“, erzählt Lena. "
                  "„Herr Brenner hatte auf einer Messe einen Vortrag über KI gehört. Am nächsten Tag hat er mich in sein Büro gerufen. "
                  "Er war ganz begeistert.“",
                  "—¿Y cómo empezó lo de KIRA? —pregunta Carlos. —El verano pasado —cuenta Lena—. "
                  "El señor Brenner había oído una charla sobre IA en una feria. Al día siguiente me llamó a su despacho. "
                  "Estaba entusiasmado."),
                P("„Und die Sensoren?“ – „Die hat der Hersteller geliefert. Er hatte uns versprochen: Alles wird vorher getestet.“ "
                  "Lena schaut aus dem Fenster. „Das war unser Fehler. Niemand hatte die Stecker vor dem Einbau geprüft. "
                  "Auch ich nicht.“ – „Ich auch nicht“, sagt Carlos leise.",
                  "—¿Y los sensores? —Los suministró el fabricante. Nos había prometido que todo se probaba antes. "
                  "Lena mira por la ventana—. Ese fue nuestro error. Nadie había revisado los conectores antes de la instalación. "
                  "Yo tampoco. —Ni yo —dice Carlos en voz baja."),
                P("Draußen ist alles weiß. Carlos übt im Kopf seine Sätze für die Besprechung. Lena merkt, dass er nervös ist. "
                  "„Keine Sorge“, sagt sie. „Sie erklären die Technik, und ich mache den Rest.“",
                  "Fuera todo está blanco. Carlos repasa mentalmente sus frases para la reunión. Lena nota que está nervioso. "
                  "—No se preocupe —dice—. Usted explica la parte técnica y yo me encargo del resto."),
            ],
            saetze=[
                L("Herr Brenner [hatte] einen Vortrag über KI gehört.", falsch=["war", "ist", "wird"],
                  hinweis="hören hace el Perfekt con haben → Plusquamperfekt: hatte + gehört.",
                  es="El señor Brenner había oído una charla sobre IA.", gram=PQP, neu=True),
                S("niemand | hatte | die Stecker | vor dem Einbau | geprüft.",
                  "Vor dem Einbau hatte niemand die Stecker geprüft.",
                  es="Nadie había revisado los conectores antes de la instalación.", gram=PQP, neu=True),
                L("Der Hersteller hatte uns alles [versprochen].", falsch=["versprechen", "versprach", "verspricht"],
                  hinweis="Plusquamperfekt: hatte + Partizip II (versprochen).",
                  es="El fabricante nos lo había prometido todo.", gram=PQP, neu=True),
                K("[Nachdem] Herr Brenner den Vortrag gehört hatte, rief er Lena in sein Büro.", falsch=["bevor", "obwohl", "trotzdem"],
                  warum="Primero oyó la charla y después llamó a Lena → nachdem (+ Plusquamperfekt). bevor diría lo contrario.",
                  es="Después de oír la charla, el señor Brenner llamó a Lena.", gram=BN + PQP, neu=True),
                L("Alles [wird] vorher getestet.", falsch=["werden", "hat", "wirst"],
                  hinweis="alles = singular → wird + Partizip II.",
                  es="Todo se prueba antes.", gram=PAS, neu=False),
                L("Lena holt für beide einen [heißen] Tee.", falsch=["heiße", "heißer", "heißes"],
                  hinweis="einen + masculino en Akkusativ → -en.",
                  es="Lena trae un té caliente para cada uno.", gram=ADJ, neu=False),
            ],
        ),
        dict(
            titel="Beim Hersteller",
            absaetze=[
                P("Mit einer Stunde Verspätung kommen sie in München an. Die Firma liegt in einem modernen Gebäude mit großen Fenstern. "
                  "Ein junger Mann mit grauem Pullover begrüßt sie: Herr Wagner, der Projektleiter. Er ist freundlich, "
                  "aber ein bisschen nervös.",
                  "Llegan a Múnich con una hora de retraso. La empresa está en un edificio moderno con grandes ventanales. "
                  "Un hombre joven con un jersey gris los recibe: el señor Wagner, el jefe de proyecto. Es amable, "
                  "pero está algo nervioso."),
                P("Im Besprechungsraum zeigt Carlos Fotos vom Stecker. Er spricht langsam, aber sicher. „Zwei Kabel waren vertauscht. "
                  "Deshalb hat der Sensor immer denselben Wert geschickt, und KIRA hat nichts gemerkt.“",
                  "En la sala de reuniones, Carlos enseña fotos del conector. Habla despacio, pero con seguridad. —Había dos cables "
                  "intercambiados. Por eso el sensor enviaba siempre el mismo valor, y KIRA no se dio cuenta de nada."),
                P("Nachdem Carlos den Fehler erklärt hat, ist es ganz still im Raum. Herr Wagner sieht sich die Fotos lange an. "
                  "Dann telefoniert er mit einer Kollegin aus der Produktion. Carlos und Lena warten.",
                  "Cuando Carlos termina de explicar el fallo, en la sala se hace un silencio total. El señor Wagner mira las fotos "
                  "largo rato. Luego llama por teléfono a una compañera de producción. Carlos y Lena esperan."),
                P("Nach einer halben Stunde ist alles klar. Herr Wagner erklärt: „Im September hat ein neuer Kollege Ihre Sensoren "
                  "montiert. Man hatte ihm leider eine alte Anleitung gegeben. Und danach hat niemand die Stecker getestet.“",
                  "Al cabo de media hora todo está claro. El señor Wagner explica: —En septiembre, un compañero nuevo montó sus "
                  "sensores. Por desgracia, le habían dado unas instrucciones antiguas. Y después nadie probó los conectores."),
                P("Herr Wagner ist ehrlich. „Das ist unser Fehler, und es tut mir leid. Wir übernehmen die Kosten für den Ausfall.“ "
                  "Lena schaut zu Carlos. Unter dem Tisch hebt sie kurz den Daumen.",
                  "El señor Wagner es sincero. —La culpa es nuestra y lo siento. Nos hacemos cargo de los costes de la avería. "
                  "Lena mira a Carlos. Debajo de la mesa levanta un momento el pulgar."),
            ],
            saetze=[
                K("[Nachdem] Carlos den Fehler erklärt hat, ist es ganz still.", falsch=["bevor", "obwohl", "trotzdem"],
                  warum="Primero explica y después se hace el silencio → nachdem. La principal está en presente, "
                        "así que nachdem va con Perfekt (erklärt hat).",
                  es="Cuando Carlos termina de explicar el fallo, se hace un silencio total.", gram=BN, neu=True),
                L("Man [hatte] ihm eine alte Anleitung gegeben.", falsch=["war", "ist", "wird"],
                  hinweis="geben hace el Perfekt con haben → hatte gegeben.",
                  es="Le habían dado unas instrucciones antiguas.", gram=PQP, neu=True),
                S("nachdem | Herr Wagner | die Fotos | gesehen hat, | telefoniert er.",
                  es="Después de ver las fotos, el señor Wagner llama por teléfono.", gram=BN, neu=True),
                L("Nachdem der Kollege die Sensoren montiert [hatte], testete sie niemand.", falsch=["hat", "ist", "war"],
                  hinweis="La principal está en Präteritum (testete) → nachdem + Plusquamperfekt: hatte montiert.",
                  es="Después de que el compañero montara los sensores, nadie los probó.", gram=BN + PQP, neu=True),
                L("Herr Wagner trägt einen [grauen] Pullover.", falsch=["graue", "grauer", "graues"],
                  hinweis="einen + masculino en Akkusativ → -en.",
                  es="El señor Wagner lleva un jersey gris.", gram=ADJ, neu=False),
                L("Die Kosten [werden] vom Hersteller übernommen.", falsch=["wird", "sind", "haben"],
                  hinweis="die Kosten = plural → werden + Partizip II.",
                  es="Los costes los asume el fabricante.", gram=PAS, neu=False),
            ],
        ),
        dict(
            titel="Die Lösung",
            absaetze=[
                P("Nach dem Mittagessen zeigt Herr Wagner ihnen die Produktion. In einer hellen, ruhigen Halle werden kleine Sensoren "
                  "montiert und getestet. „Ab jetzt wird jeder Stecker zweimal geprüft, bevor er unsere Firma verlässt“, erklärt er. "
                  "„Zuerst von einem Mitarbeiter, dann von einer Maschine.“",
                  "Después de comer, el señor Wagner les enseña la producción. En una nave luminosa y tranquila se montan y se prueban "
                  "pequeños sensores. —A partir de ahora, cada conector se revisa dos veces antes de salir de nuestra empresa —explica—. "
                  "Primero lo revisa un empleado y después una máquina."),
                P("„Und die anderen Sensoren in Stuttgart?“, fragt Carlos. „Die werden alle ausgetauscht. Nächste Woche schicken wir "
                  "Ihnen neue. Ein Techniker kommt mit und hilft Ihnen beim Einbau.“",
                  "—¿Y los demás sensores de Stuttgart? —pregunta Carlos. —Se cambian todos. La semana que viene les enviamos unos "
                  "nuevos. Irá un técnico y les ayudará con la instalación."),
                P("Nachdem Herr Wagner ihnen die Halle gezeigt hat, sitzen sie noch eine Stunde zusammen. Lena hat eine Idee. "
                  "„KIRA soll auch merken, wenn ein Wert zu lange gleich bleibt. Kein Motor hat wochenlang genau 40 Grad.“ "
                  "Herr Wagner nickt. „Gute Idee. Die Software wird bis Februar angepasst.“",
                  "Después de que el señor Wagner les enseñe la nave, se quedan una hora más reunidos. Lena tiene una idea. "
                  "—KIRA también debería darse cuenta cuando un valor se queda igual demasiado tiempo. Ningún motor está semanas "
                  "a exactamente 40 grados. El señor Wagner asiente. —Buena idea. Adaptaremos el software para febrero."),
                P("Am Ende gibt Herr Wagner Carlos die Hand. „Sie haben uns sehr geholfen. Und Ihr Deutsch ist wirklich gut.“ "
                  "Carlos wird rot. „Danke. Bevor ich nach Stuttgart gekommen bin, habe ich nur ein paar Monate Deutsch gelernt. "
                  "Den Rest lerne ich hier: im Kurs, bei meinen Kollegen und im Tippspiel.“",
                  "Al final, el señor Wagner le da la mano a Carlos. —Nos ha ayudado mucho. Y su alemán es muy bueno de verdad. "
                  "Carlos se pone rojo. —Gracias. Antes de venir a Stuttgart solo estudié alemán unos meses. "
                  "El resto lo aprendo aquí: en el curso, con mis compañeros y en la porra."),
            ],
            saetze=[
                L("Ab jetzt wird jeder Stecker zweimal [geprüft].", falsch=["prüfen", "geprüfen", "prüft"],
                  hinweis="Pasivo: wird + Partizip II (geprüft) al final.",
                  es="A partir de ahora, cada conector se revisa dos veces.", gram=PAS, neu=False),
                S("die anderen Sensoren | werden | alle | ausgetauscht.",
                  es="Todos los demás sensores se cambian.", gram=PAS, neu=False),
                L("In einer [hellen] Halle werden Sensoren montiert.", falsch=["helle", "heller", "hellem"],
                  hinweis="in + Dativ (¿dónde?); einer + femenino → -en.",
                  es="En una nave luminosa se montan sensores.", gram=ADJ, neu=False),
                K("Jeder Stecker wird geprüft, [bevor] er die Firma verlässt.", falsch=["nachdem", "obwohl", "trotzdem"],
                  warum="Primero se revisa y después sale de la empresa: lo de la subordinada pasa después → bevor.",
                  es="Cada conector se revisa antes de salir de la empresa.", gram=BN, neu=True),
                S("nachdem | Herr Wagner | die Halle | gezeigt hat, | sitzen sie zusammen.",
                  es="Después de enseñarles la nave, el señor Wagner se sienta con ellos.", gram=BN, neu=True),
                L("Bevor ich nach Stuttgart gekommen [bin], habe ich wenig Deutsch gelernt.", falsch=["habe", "war", "hatte"],
                  hinweis="kommen hace el Perfekt con sein (bin gekommen). Con bevor, las dos partes van en el mismo tiempo.",
                  es="Antes de venir a Stuttgart, aprendí poco alemán.", gram=BN, neu=True),
            ],
        ),
        dict(
            titel="Ein Abend in München",
            absaetze=[
                P("Ihr Zug fährt erst um neun Uhr abends. Bevor sie zurückfahren, essen sie zusammen in einem kleinen, gemütlichen "
                  "Restaurant in der Altstadt. Lena bestellt Käsespätzle, Carlos probiert einen bayerischen Schweinsbraten mit Knödeln.",
                  "Su tren no sale hasta las nueve de la noche. Antes de volver, cenan juntos en un restaurante pequeño y acogedor "
                  "del casco antiguo. Lena pide Käsespätzle; Carlos prueba un asado de cerdo bávaro con Knödel."),
                P("Lena erzählt von ihrem Studium in Berlin, von ihrer Familie und von ihrem alten Hund. Carlos hört zu und merkt "
                  "plötzlich etwas: Er versteht fast alles. Er übersetzt nicht mehr im Kopf. Er antwortet einfach.",
                  "Lena habla de sus estudios en Berlín, de su familia y de su perro, que ya es mayor. Carlos escucha y de repente "
                  "se da cuenta de algo: lo entiende casi todo. Ya no traduce mentalmente. Simplemente contesta."),
                P("Beim Nachtisch hebt Lena ihr Glas. „Nach so einem Tag … wollen wir uns duzen? Ich bin Lena.“ "
                  "Carlos lacht. „Gern. Ich bin Carlos.“",
                  "Con el postre, Lena levanta su copa. —Después de un día así… ¿nos tuteamos? Yo soy Lena. "
                  "Carlos se ríe. —Encantado. Yo soy Carlos."),
                P("Im Zug schreibt Carlos eine Nachricht an Lucía: „Heute war ein guter Tag! Nachdem wir in München angekommen waren, "
                  "gingen wir direkt zum Hersteller. Nachdem ich den Fehler erklärt hatte, war es ganz still. "
                  "Aber dann gab der Hersteller alles zu. Lena und ich duzen uns jetzt. Und weißt du was? "
                  "Ich habe den ganzen Tag fast alles verstanden!“",
                  "En el tren, Carlos le escribe un mensaje a Lucía: «¡Hoy ha sido un buen día! Después de llegar a Múnich, "
                  "fuimos directamente al fabricante. Cuando terminé de explicar el fallo, se hizo un silencio total. "
                  "Pero luego el fabricante lo reconoció todo. Lena y yo ya nos tuteamos. ¿Y sabes qué? "
                  "¡Me he enterado de casi todo durante todo el día!»"),
                P("Lucía antwortet sofort: „Siehst du? Dein Deutsch ist besser, als du denkst.“ Carlos lächelt und schaut aus dem "
                  "Fenster. Draußen fällt wieder Schnee.",
                  "Lucía contesta enseguida: «¿Lo ves? Tu alemán es mejor de lo que crees». Carlos sonríe y mira por la "
                  "ventana. Fuera vuelve a nevar."),
            ],
            saetze=[
                K("[Bevor] sie zurückfahren, essen sie zusammen.", falsch=["nachdem", "obwohl", "weil"],
                  warum="Primero cenan y después vuelven: lo de la subordinada pasa después → bevor.",
                  es="Antes de volver, cenan juntos.", gram=BN, neu=True),
                L("Nachdem ich den Fehler erklärt [hatte], war es ganz still.", falsch=["habe", "hat", "war"],
                  hinweis="La principal está en pasado (war) → nachdem + Plusquamperfekt: hatte erklärt.",
                  es="Cuando terminé de explicar el fallo, se hizo un silencio total.", gram=BN + PQP, neu=True),
                S("nachdem | wir | in München | angekommen waren, | gingen wir zum Hersteller.",
                  es="Después de llegar a Múnich, fuimos al fabricante.", gram=BN + PQP, neu=True),
                L("Wir [waren] in München angekommen.", falsch=["hatten", "haben", "wurden"],
                  hinweis="ankommen hace el Perfekt con sein → Plusquamperfekt con war/waren.",
                  es="Habíamos llegado a Múnich.", gram=PQP, neu=True),
                L("Sie essen in einem [kleinen] Restaurant.", falsch=["kleines", "kleiner", "kleine"],
                  hinweis="in + Dativ; einem + neutro → -en.",
                  es="Cenan en un restaurante pequeño.", gram=ADJ, neu=False),
                L("Carlos probiert einen [bayerischen] Schweinsbraten.", falsch=["bayerische", "bayerischer", "bayerisches"],
                  hinweis="einen + masculino en Akkusativ → -en.",
                  es="Carlos prueba un asado de cerdo bávaro.", gram=ADJ, neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Lena [hatte] die Stecker nicht geprüft.", falsch=["war", "ist", "wird"],
          hinweis="prüfen hace el Perfekt con haben → hatte geprüft.",
          es="Lena no había revisado los conectores.", gram=PQP, neu=True),
        S("Carlos | war | um sieben Uhr | in den Zug | gestiegen.",
          "Um sieben Uhr war Carlos in den Zug gestiegen.",
          es="Carlos había subido al tren a las siete.", gram=PQP, neu=True),
        L("Der Zug [war] wegen des Schnees stehen geblieben.", falsch=["hatte", "hat", "wurde"],
          hinweis="stehen bleiben hace el Perfekt con sein → war … stehen geblieben.",
          es="El tren se había quedado parado por la nieve.", gram=PQP, neu=True),
        K("[Bevor] Carlos nach München fährt, übt er seine Sätze.", falsch=["nachdem", "obwohl", "trotzdem"],
          warum="Primero practica y después viaja: lo de la subordinada pasa después → bevor.",
          es="Antes de ir a Múnich, Carlos practica sus frases.", gram=BN, neu=True),
        L("Nachdem sie gegessen [haben], gehen sie zum Bahnhof.", falsch=["hatten", "sind", "waren"],
          hinweis="La principal está en presente (gehen) → nachdem + Perfekt: gegessen haben.",
          es="Después de cenar, van a la estación.", gram=BN, neu=True),
        L("Die Software [wird] bis Februar angepasst.", falsch=["werden", "ist", "hat"],
          hinweis="die Software = singular → wird + Partizip II.",
          es="El software se adapta para febrero.", gram=PAS, neu=False),
        S("in München | werden | kleine Sensoren | montiert.",
          es="En Múnich se montan sensores pequeños.", gram=PAS, neu=False),
        L("Lena hat einen [alten] Hund.", falsch=["alte", "alter", "altes"],
          hinweis="einen + masculino en Akkusativ → -en.",
          es="Lena tiene un perro mayor.", gram=ADJ, neu=False),
    ],
    wortschatz=[
        W("die", "Verspätung", "Verspätungen", "retraso", "Wegen des Schnees haben wir eine Verspätung von etwa zwanzig Minuten."),
        W("der", "Lautsprecher", "Lautsprecher", "altavoz, megafonía", "Eine Stimme sagt etwas durch den Lautsprecher."),
        W("die", "Messe", "Messen", "feria (comercial)", "Herr Brenner hatte auf einer Messe einen Vortrag über KI gehört."),
        W("der", "Vortrag", "Vorträge", "charla, conferencia", "Herr Brenner hatte einen Vortrag über KI gehört."),
        W("", "liefern", "", "suministrar, entregar", "Die Sensoren hat der Hersteller geliefert."),
        W("", "versprechen", "", "prometer", "Er hatte uns versprochen: Alles wird vorher getestet."),
        W("der", "Einbau", "", "instalación, montaje", "Niemand hatte die Stecker vor dem Einbau geprüft."),
        W("das", "Bordrestaurant", "Bordrestaurants", "vagón restaurante", "Lena holt für beide einen heißen Tee aus dem Bordrestaurant."),
        W("der", "Projektleiter", "Projektleiter", "jefe de proyecto", "Herr Wagner ist der Projektleiter."),
        W("", "zugeben", "", "admitir, reconocer", "Aber dann gab der Hersteller alles zu."),
        W("die", "Kosten (Pl.)", "", "costes, gastos", "Wir übernehmen die Kosten für den Ausfall."),
        W("", "übernehmen", "", "asumir, hacerse cargo de", "Wir übernehmen die Kosten für den Ausfall."),
        W("", "anpassen", "", "adaptar", "Die Software wird bis Februar angepasst."),
        W("der", "Nachtisch", "Nachtische", "postre", "Beim Nachtisch hebt Lena ihr Glas."),
        W("", "sich duzen", "", "tutearse", "Wollen wir uns duzen?"),
    ],
)
