"""Kapitel 10 – Der Ausfall. Neu: je … desto, Partizip als Adjektiv.
Wiederholung: wegen / trotz, N-Deklination, Konjunktiv II der Modalverben."""
from bausteine import S, L, K, P, W

JD = ["k-je-desto"]
PA = ["k-partizip-adj"]
WT = ["k-wegen-trotz"]
ND = ["k-n-dekl"]
K2 = ["k-konj2-modal"]

KAPITEL = dict(
    id="kap10", nr=10, titel="Der Ausfall", es="El apagón", zeit="Mai", emoji="⚡",
    wiederholung=["k-wegen-trotz", "k-n-dekl", "k-konj2-modal"],
    regeln=[
        dict(
            id="k-je-desto",
            titel="je … desto + Komparativ",
            muster=("JE + comparativo … VERBO AL FINAL,   DESTO + comparativo + VERBO + resto\n"
                    "Je länger der Strom weg IST,          desto nervöser WERDEN alle.\n"
                    "Je mehr Zeit VERGEHT,                 desto lauter WIRD seine Stimme.\n"
                    "= cuanto más …, más …   (en vez de desto también se oye umso)"),
            erklaerung_es=(
                "je … desto une dos cosas que cambian juntas: «cuanto más …, más …». "
                "La primera parte (je + comparativo) es una subordinada: el verbo conjugado va al final. "
                "La segunda empieza por desto + comparativo; ese grupo ocupa la posición 1, así que el verbo va justo detrás: "
                "«Je länger der Strom weg ist, desto nervöser werden alle». "
                "El comparativo va siempre pegado a je y a desto, aunque haya un sustantivo: «je mehr Motoren …», «desto mehr Strom …». "
                "En lugar de desto se oye también umso, con el mismo orden."),
            beispiele=[
                "Je länger das dauert, desto teurer wird es für die Firma.",
                "Je länger der Strom weg ist, desto nervöser werden alle.",
                "Je mehr Zeit vergeht, desto lauter wird seine Stimme.",
                "Je mehr Motoren laufen, desto lauter wird es in der Halle.",
                "Je besser ich dich kenne, desto mehr vertraue ich dir.",
            ],
            fehler=[
                dict(falsch="Je länger der Strom ist weg, desto nervöser werden alle.", richtig="Je länger der Strom weg ist, desto nervöser werden alle.",
                     warum="La parte con je es subordinada: el verbo va al final."),
                dict(falsch="Je länger der Strom weg ist, desto alle werden nervöser.", richtig="Je länger der Strom weg ist, desto nervöser werden alle.",
                     warum="desto va pegado al comparativo y justo detrás viene el verbo."),
                dict(falsch="Je lang der Strom weg ist, desto nervös werden alle.", richtig="Je länger der Strom weg ist, desto nervöser werden alle.",
                     warum="Con je y desto hacen falta comparativos: länger, nervöser."),
            ],
        ),
        dict(
            id="k-partizip-adj",
            titel="Partizip als Adjektiv: die laufenden Maschinen, das reparierte Kabel",
            muster=("PARTIZIP I = infinitivo + d → algo que está pasando ahora (activo)\n"
                    "   laufen → laufend: die laufenden Maschinen · warten → wartend: ein wartender Lkw\n"
                    "PARTIZIP II → algo que ya ha pasado o que se ha hecho\n"
                    "   reparieren → repariert: das reparierte Kabel · ausfallen → ausgefallen: die ausgefallene Anlage\n"
                    "Delante del sustantivo llevan la terminación normal del adjetivo (Kap. 2)."),
            erklaerung_es=(
                "Los dos participios pueden ir delante de un sustantivo como un adjetivo más, con las terminaciones de siempre: "
                "«die laufenden Maschinen», «das reparierte Kabel». "
                "El Partizip I se forma con el infinitivo + d (laufend, wartend, blinkend) y describe algo que está ocurriendo en ese momento: "
                "«ein wartender Lkw» = un camión que está esperando. "
                "El Partizip II (repariert, verbrannt, ausgefallen) describe algo que ya ha pasado o que alguien ha hecho: "
                "«das reparierte Kabel» = el cable que ha sido reparado; «die ausgefallene Anlage» = la instalación que se ha averiado. "
                "En español a menudo se traduce con una relativa: «las máquinas que estaban funcionando»."),
            beispiele=[
                "Die laufenden Maschinen bleiben mit einem langen Brummen stehen.",
                "Die ausgefallene Anlage wird gesichert.",
                "Vor dem Tor steht ein wartender Lkw.",
                "Carlos findet ein verbranntes Kabel",
                "Dann prüft er das reparierte Kabel noch einmal.",
                "Um neun Uhr fährt der beladene Lkw vom Hof.",
            ],
            fehler=[
                dict(falsch="die laufende Maschinen", richtig="die laufenden Maschinen",
                     warum="Como cualquier adjetivo: die + plural → -en."),
                dict(falsch="das reparierende Kabel (= ya arreglado)", richtig="das reparierte Kabel",
                     warum="Algo ya hecho → Partizip II. El Partizip I diría que el cable «está reparando»."),
                dict(falsch="ein wartend Lkw", richtig="ein wartender Lkw",
                     warum="Delante del sustantivo el participio lleva terminación: ein + masculino → -er."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Das Gewitter",
            absaetze=[
                P("Mitte Mai ist es plötzlich heiß wie im Sommer. An einem Mittwochnachmittag werden die Wolken über Stuttgart "
                  "immer dunkler. Um drei Uhr beginnt ein heftiges Gewitter. Der Regen schlägt laut gegen die Fenster der Halle.",
                  "A mediados de mayo, de repente hace un calor de verano. Un miércoles por la tarde, las nubes sobre Stuttgart "
                  "se van poniendo cada vez más oscuras. A las tres empieza una tormenta fuerte. La lluvia golpea con ruido contra las ventanas de la nave."),
                P("Dann schlägt ganz in der Nähe ein Blitz ein. Ein lauter Knall – und es ist dunkel. Die laufenden Maschinen "
                  "bleiben mit einem langen Brummen stehen. Nur die grünen Notlampen über den Türen leuchten noch.",
                  "Entonces cae un rayo muy cerca. Un estallido fuerte… y todo queda a oscuras. Las máquinas que estaban en marcha "
                  "se paran con un zumbido largo. Solo siguen encendidas las luces verdes de emergencia sobre las puertas."),
                P("Lena kommt mit ihrem Laptop in die Halle gerannt. „Wegen des Gewitters ist der Strom im ganzen Gewerbegebiet weg“, "
                  "ruft sie. „Und KIRA ist komplett ausgefallen. Der Server hat keinen Strom mehr.“",
                  "Lena entra corriendo en la nave con su portátil. —Por la tormenta no hay luz en todo el polígono —grita—. "
                  "Y KIRA se ha caído por completo. El servidor se ha quedado sin corriente."),
                P("Trotz des Gewitters bleibt Frau Krüger ruhig, wie immer. „Die ausgefallene Anlage wird gesichert. Niemand arbeitet "
                  "an den Maschinen, bis der Strom zurück ist.“ Mehmet und Carlos gehen mit ihren Taschenlampen durch die dunkle Halle.",
                  "A pesar de la tormenta, la señora Krüger mantiene la calma, como siempre. —Se asegura la instalación averiada. Nadie trabaja "
                  "en las máquinas hasta que vuelva la corriente. Mehmet y Carlos recorren la nave a oscuras con sus linternas."),
                P("Tim steht neben einer blinkenden Lampe und liest auf seinem Handy: Ein Blitz hat das Umspannwerk getroffen. "
                  "„Das kann Stunden dauern“, sagt er. „Je länger das dauert, desto teurer wird es für die Firma.“",
                  "Tim está al lado de una lámpara que parpadea y lee en el móvil que un rayo ha alcanzado la subestación eléctrica. "
                  "—Esto puede durar horas —dice—. Cuanto más dure, más caro le saldrá a la empresa."),
            ],
            saetze=[
                L("Die [laufenden] Maschinen bleiben stehen.", falsch=["laufende", "gelaufenen", "laufend"],
                  hinweis="Partizip I (laufend = que están funcionando) como adjetivo; die + plural → -en.",
                  es="Las máquinas que estaban en marcha se paran.", gram=PA, neu=True),
                L("Die [ausgefallene] Anlage wird gesichert.", falsch=["ausfallende", "ausgefallen", "ausgefallenen"],
                  hinweis="Partizip II (ausgefallen = ya averiada); die + femenino en Nominativ → -e.",
                  es="Se asegura la instalación averiada.", gram=PA, neu=True),
                L("Tim steht neben einer [blinkenden] Lampe.", falsch=["blinkende", "geblinkten", "blinkender"],
                  hinweis="neben + Dativ (¿dónde?); einer + femenino → -en. Partizip I: blinkend (que parpadea).",
                  es="Tim está al lado de una lámpara que parpadea.", gram=PA, neu=True),
                K("[Je] länger das dauert, desto teurer wird es.", falsch=["so", "wie", "als"],
                  warum="cuanto más …, más … → je … desto.",
                  es="Cuanto más dure, más caro saldrá.", gram=JD, neu=True),
                L("[wegen] des Gewitters ist der Strom weg.", falsch=["trotz", "dank", "während"],
                  hinweis="Causa negativa + Genitiv (des Gewitters) → wegen.",
                  es="Por la tormenta no hay corriente.", gram=WT, neu=False),
                L("Trotz [des] Gewitters bleibt Frau Krüger ruhig.", falsch=["dem", "der", "den"],
                  hinweis="trotz + Genitiv; das Gewitter (neutro) → des Gewitters.",
                  es="A pesar de la tormenta, la señora Krüger mantiene la calma.", gram=WT, neu=False),
            ],
        ),
        dict(
            titel="Warten",
            absaetze=[
                P("Eine Stunde vergeht, dann noch eine. Je länger der Strom weg ist, desto nervöser werden alle. Vor dem Tor steht "
                  "ein wartender Lkw. Er soll heute noch zweihundert Teile zu einem wichtigen Kunden bringen.",
                  "Pasa una hora, luego otra. Cuanto más tiempo está cortada la luz, más nerviosos se ponen todos. Delante de la puerta "
                  "hay un camión esperando. Hoy mismo tiene que llevar doscientas piezas a un cliente importante."),
                P("Herr Brenner telefoniert mit dem Kunden. Je mehr Zeit vergeht, desto lauter wird seine Stimme. „Wir könnten "
                  "Ihnen die Teile morgen früh schicken“, sagt er. „Nein? Dann müssten wir über einen Rabatt sprechen …“",
                  "El señor Brenner habla por teléfono con el cliente. Cuanto más tiempo pasa, más alta se le pone la voz. —Podríamos "
                  "enviarle las piezas mañana temprano —dice—. ¿No? Entonces tendríamos que hablar de un descuento…"),
                P("Frau Berger sitzt mit ihrem Laptop auf einer Kiste. Sie versucht immer wieder, KIRA zu starten. "
                  "„Ohne Netz geht gar nichts“, sagt sie müde. „Wir sollten für KIRA einen eigenen Notstrom haben.“",
                  "La señora Berger está sentada en una caja con su portátil. Intenta una y otra vez arrancar KIRA. "
                  "—Sin red no funciona nada —dice cansada—. Deberíamos tener un sistema de emergencia propio para KIRA."),
                P("Um halb sechs geht das Licht wieder an. Alle jubeln. Aber die Freude ist kurz: Der Server von KIRA startet nicht. "
                  "Und die digitale Checkliste für den Start der Linie 3 ist nur im System.",
                  "A las cinco y media vuelve la luz. Todos lo celebran. Pero la alegría dura poco: el servidor de KIRA no arranca. "
                  "Y la lista de comprobación digital para arrancar la línea 3 solo está en el sistema."),
                P("Frau Berger schaut auf die Uhr. „Wir müssten bis morgen warten. Der Techniker aus München kommt erst um acht.“ "
                  "Herr Brenner schließt die Augen. Jonas läuft nervös hin und her. „Je länger wir warten, desto mehr Arbeit haben wir morgen.“",
                  "La señora Berger mira el reloj. —Tendríamos que esperar hasta mañana. El técnico de Múnich no llega hasta las ocho. "
                  "El señor Brenner cierra los ojos. Jonas va y viene nervioso. —Cuanto más esperemos, más trabajo tendremos mañana."),
            ],
            saetze=[
                K("Je länger der Strom weg ist, [desto] nervöser werden alle.", falsch=["als", "so", "dann"],
                  warum="La segunda parte de je … empieza por desto + comparativo, y después el verbo.",
                  es="Cuanto más tiempo está cortada la luz, más nerviosos se ponen todos.", gram=JD, neu=True),
                S("je mehr Zeit | vergeht, | desto lauter | wird | seine Stimme.",
                  es="Cuanto más tiempo pasa, más alta se le pone la voz.", gram=JD, neu=True),
                L("Vor dem Tor steht ein [wartender] Lkw.", falsch=["wartende", "gewarteter", "wartenden"],
                  hinweis="Partizip I (wartend = que está esperando); ein + masculino en Nominativ → -er.",
                  es="Delante de la puerta hay un camión esperando.", gram=PA, neu=True),
                L("Je mehr Zeit vergeht, desto [teurer] wird der Ausfall.", falsch=["teuer", "teuerer", "teurere"],
                  hinweis="desto + comparativo: teuer → teurer (pierde la e).",
                  es="Cuanto más tiempo pasa, más cara sale la avería.", gram=JD, neu=True),
                L("Wir [könnten] Ihnen die Teile morgen früh schicken.", falsch=["konnten", "könnt", "könnte"],
                  hinweis="Propuesta amable → Konjunktiv II: wir könnten.",
                  es="Podríamos enviarle las piezas mañana temprano.", gram=K2, neu=False),
                L("Herr Brenner telefoniert mit dem [Kunden].", falsch=["Kunde", "Kunds", "Kundem"],
                  hinweis="der Kunde es de la N-Deklination: mit dem Kunden.",
                  es="El señor Brenner habla por teléfono con el cliente.", gram=ND, neu=False),
            ],
        ),
        dict(
            titel="Von Hand",
            absaetze=[
                P("Da steht Mehmet auf. „Ich kenne die Reihenfolge“, sagt er ruhig. „Bevor es KIRA gab, habe ich die Linie jeden Morgen "
                  "von Hand gestartet. Aber ich brauche einen Elektriker.“ Er schaut Carlos an. „Du solltest zuerst die Schaltschränke prüfen.“",
                  "Entonces Mehmet se levanta. —Yo conozco el orden —dice tranquilo—. Antes de que existiera KIRA, arrancaba la línea "
                  "a mano todas las mañanas. Pero necesito un electricista. —Mira a Carlos—. Deberías revisar primero los armarios eléctricos."),
                P("Im dritten Schrank riecht es verbrannt. Wegen der Überspannung ist ein Kabel kaputt. Carlos findet ein verbranntes Kabel "
                  "und tauscht es aus. Mehmet hält die Lampe. Frau Krüger steht daneben und sagt nichts: Sie vertraut den beiden. Trotz der Hitze in der Halle arbeiten die beiden ruhig und konzentriert.",
                  "En el tercer armario huele a quemado. Por la sobretensión se ha estropeado un cable. Carlos encuentra un cable quemado "
                  "y lo cambia. Mehmet sujeta la linterna. La señora Krüger está al lado y no dice nada: confía en los dos. A pesar del calor que hace en la nave, los dos trabajan tranquilos y concentrados."),
                P("Dann prüft er das reparierte Kabel noch einmal. Alles in Ordnung. Jetzt sagt Mehmet die Schritte an, und Carlos "
                  "schaltet: zuerst die Pumpe, dann die Kühlung, dann die Motoren, einen nach dem anderen.",
                  "Luego revisa otra vez el cable reparado. Todo en orden. Ahora Mehmet va diciendo los pasos y Carlos "
                  "conecta: primero la bomba, después la refrigeración, después los motores, uno tras otro."),
                P("Je mehr Motoren laufen, desto lauter wird es in der Halle. Mehmet hört genau hin. Bei Motor 2 hebt er die Hand. "
                  "„Warte … Jetzt.“ Um halb acht läuft die ganze Linie wieder.",
                  "Cuantos más motores funcionan, más ruido hay en la nave. Mehmet escucha con atención. En el motor 2 levanta la mano. "
                  "—Espera… Ahora. A las siete y media vuelve a funcionar toda la línea."),
                P("Die Kollegen klatschen. Frau Berger hat jeden Schritt aufgeschrieben. „Das kommt in eine Anleitung auf Papier“, "
                  "sagt sie. „Für den nächsten Ausfall.“",
                  "Los compañeros aplauden. La señora Berger ha apuntado cada paso. —Esto va a unas instrucciones en papel "
                  "—dice—. Para la próxima avería."),
            ],
            saetze=[
                L("Carlos findet ein [verbranntes] Kabel.", falsch=["verbrennendes", "verbrannt", "verbrannte"],
                  hinweis="Partizip II (verbrannt = ya quemado); ein + neutro en Akkusativ → -es.",
                  es="Carlos encuentra un cable quemado.", gram=PA, neu=True),
                L("Er prüft das [reparierte] Kabel noch einmal.", falsch=["reparierende", "repariert", "reparierten"],
                  hinweis="Partizip II: el cable ya ha sido reparado; das + neutro en Akkusativ → -e.",
                  es="Revisa otra vez el cable reparado.", gram=PA, neu=True),
                S("je mehr Motoren | laufen, | desto lauter | wird es | in der Halle.",
                  es="Cuantos más motores funcionan, más ruido hay en la nave.", gram=JD, neu=True),
                S("Carlos | tauscht | das verbrannte Kabel | aus.",
                  es="Carlos cambia el cable quemado.", gram=PA, neu=True),
                L("Trotz [der] Hitze arbeiten die beiden ruhig.", falsch=["die", "den", "dem"],
                  hinweis="trotz + Genitiv; die Hitze (femenino) → der Hitze.",
                  es="A pesar del calor, los dos trabajan con calma.", gram=WT, neu=False),
                L("Du [solltest] zuerst die Schaltschränke prüfen.", falsch=["solltet", "sollte", "sollten"],
                  hinweis="Consejo a du → Konjunktiv II: solltest.",
                  es="Deberías revisar primero los armarios eléctricos.", gram=K2, neu=False),
            ],
        ),
        dict(
            titel="Nach dem Sturm",
            absaetze=[
                P("Um neun Uhr fährt der beladene Lkw vom Hof. Der Kunde bekommt seine Teile doch noch pünktlich. "
                  "Herr Brenner bedankt sich bei den erschöpften Kollegen, bei jedem Einzelnen.",
                  "A las nueve, el camión cargado sale del patio. El cliente recibe sus piezas a tiempo, al final. "
                  "El señor Brenner da las gracias a los compañeros agotados, uno por uno."),
                P("Carlos und Mehmet sitzen draußen auf einer Bank. Die Luft ist frisch, und es riecht nach Regen. "
                  "Eine Weile sagen sie nichts.",
                  "Carlos y Mehmet están sentados fuera, en un banco. El aire es fresco y huele a lluvia. "
                  "Durante un rato no dicen nada."),
                P("Dann sagt Mehmet: „Weißt du, was ich im September gedacht habe? Noch ein junger Mann, der nur an Computer glaubt. "
                  "Ich habe mich geirrt.“ Er lacht leise. „Je besser ich dich kenne, desto mehr vertraue ich dir.“",
                  "Luego dice Mehmet: —¿Sabes qué pensé en septiembre? Otro joven que solo cree en los ordenadores. "
                  "Me equivoqué. —Se ríe bajito—. Cuanto mejor te conozco, más confío en ti."),
                P("„Und ich habe gedacht, du magst mich nicht“, sagt Carlos. „Am Anfang stimmte das auch“, antwortet Mehmet, "
                  "und beide lachen.",
                  "—Y yo pensaba que no te caía bien —dice Carlos. —Al principio era verdad —contesta Mehmet, "
                  "y los dos se ríen."),
                P("Mehmet steht auf. „Am Sonntag könntest du zu uns zum Essen kommen. Meine Frau kocht, und Elif möchte endlich "
                  "den Kollegen kennenlernen, von dem ich so viel erzähle. Du solltest Hunger mitbringen.“ Er zeigt ihm ein Foto auf dem Handy: "
                  "ein kleines Mädchen mit großen braunen Augen in einem gelben Dortmund-Trikot.",
                  "Mehmet se levanta. —El domingo podrías venir a comer a casa. Mi mujer cocina, y Elif por fin quiere "
                  "conocer al compañero del que tanto hablo. Más te vale venir con hambre. Le enseña una foto en el móvil: "
                  "una niña pequeña de ojos grandes y marrones con una camiseta amarilla del Dortmund."),
                P("Auf dem Heimweg denkt Carlos: Heute ist nicht nur die Linie wieder angelaufen, sondern auch eine Freundschaft entstanden. "
                  "Am nächsten Morgen kommt der Techniker aus München, und um zehn läuft auch KIRA wieder. Sie bekommt eine eigene USV.",
                  "De camino a casa, Carlos piensa: hoy no solo ha vuelto a arrancar la línea, sino que también ha nacido una amistad. "
                  "A la mañana siguiente llega el técnico de Múnich y a las diez KIRA también vuelve a funcionar. Le ponen un SAI propio."),
            ],
            saetze=[
                L("Der [beladene] Lkw fährt vom Hof.", falsch=["beladende", "beladen", "beladenen"],
                  hinweis="Partizip II (beladen = ya cargado); der + masculino en Nominativ → -e.",
                  es="El camión cargado sale del patio.", gram=PA, neu=True),
                K("Je besser ich dich kenne, [desto] mehr vertraue ich dir.", falsch=["als", "so", "dann"],
                  warum="je … desto: la segunda parte empieza por desto + comparativo, y después el verbo.",
                  es="Cuanto mejor te conozco, más confío en ti.", gram=JD, neu=True),
                L("Herr Brenner bedankt sich bei den [erschöpften] Kollegen.", falsch=["erschöpfenden", "erschöpfte", "erschöpft"],
                  hinweis="Partizip II (erschöpft = agotado); bei + Dativ plural → -en.",
                  es="El señor Brenner da las gracias a los compañeros agotados.", gram=PA, neu=True),
                S("je länger | Carlos | hier arbeitet, | desto besser | versteht er | Mehmet.",
                  es="Cuanto más tiempo trabaja Carlos aquí, mejor entiende a Mehmet.", gram=JD, neu=True),
                L("Elif möchte den [Kollegen] kennenlernen.", falsch=["Kollege", "Kollegem", "Kolleges"],
                  hinweis="der Kollege es de la N-Deklination: en Akkusativ → den Kollegen.",
                  es="Elif quiere conocer al compañero.", gram=ND, neu=False),
                L("Am Sonntag [könntest] du zu uns kommen.", falsch=["konntest", "könntet", "könnten"],
                  hinweis="Invitación amable → Konjunktiv II; du → könntest.",
                  es="El domingo podrías venir a casa.", gram=K2, neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Je [mehr] Daten KIRA hat, desto besser arbeitet sie.", falsch=["viel", "mehrere", "meisten"],
          hinweis="je + comparativo: viel → mehr.",
          es="Cuantos más datos tiene KIRA, mejor trabaja.", gram=JD, neu=True),
        K("Je wärmer es ist, [desto] mehr Strom brauchen die Motoren.", falsch=["als", "so", "dann"],
          warum="je … desto + comparativo, y el verbo justo detrás.",
          es="Cuanto más calor hace, más corriente necesitan los motores.", gram=JD, neu=True),
        L("Die [reparierte] Linie läuft wieder.", falsch=["reparierende", "repariert", "reparierten"],
          hinweis="Partizip II (ya reparada); die + femenino en Nominativ → -e.",
          es="La línea reparada vuelve a funcionar.", gram=PA, neu=True),
        L("Die [wartenden] Kollegen jubeln.", falsch=["gewarteten", "wartende", "wartend"],
          hinweis="Partizip I (wartend = que esperan); die + plural → -en.",
          es="Los compañeros que esperaban lo celebran.", gram=PA, neu=True),
        L("[wegen] der Überspannung ist ein Kabel kaputt.", falsch=["trotz", "dank", "während"],
          hinweis="Causa negativa + Genitiv (der Überspannung) → wegen.",
          es="Por la sobretensión se ha estropeado un cable.", gram=WT, neu=False),
        L("Carlos erklärt [dem] Praktikanten die Reihenfolge.", falsch=["den", "der", "das"],
          hinweis="erklären: la persona va en Dativ → dem Praktikanten (con -en por la N-Deklination).",
          es="Carlos le explica el orden al becario.", gram=ND, neu=False),
        L("Wir [müssten] bis morgen warten.", falsch=["mussten", "müsste", "müsstet"],
          hinweis="Algo necesario «en teoría» → Konjunktiv II: wir müssten.",
          es="Tendríamos que esperar hasta mañana.", gram=K2, neu=False),
        L("Trotz [des] Stromausfalls bekommt der Kunde seine Teile.", falsch=["dem", "der", "den"],
          hinweis="trotz + Genitiv; der Stromausfall → des Stromausfalls.",
          es="A pesar del apagón, el cliente recibe sus piezas.", gram=WT, neu=False),
    ],
    wortschatz=[
        W("das", "Gewitter", "Gewitter", "tormenta (con rayos)", "Um drei Uhr beginnt ein heftiges Gewitter."),
        W("der", "Blitz", "Blitze", "rayo", "Ganz in der Nähe schlägt ein Blitz ein."),
        W("der", "Knall", "Knalle", "estallido, estruendo", "Ein lauter Knall – und es ist dunkel."),
        W("der", "Stromausfall", "Stromausfälle", "apagón", "Trotz des Stromausfalls bekommt der Kunde seine Teile."),
        W("die", "Notlampe", "Notlampen", "luz de emergencia", "Nur die grünen Notlampen leuchten noch."),
        W("das", "Umspannwerk", "Umspannwerke", "subestación eléctrica", "Ein Blitz hat das Umspannwerk getroffen."),
        W("der", "Lkw", "Lkw / Lkws", "camión", "Vor dem Tor steht ein wartender Lkw."),
        W("der", "Rabatt", "Rabatte", "descuento", "Dann müssten wir über einen Rabatt sprechen."),
        W("der", "Notstrom", "", "suministro eléctrico de emergencia", "Wir sollten für KIRA einen eigenen Notstrom haben."),
        W("die", "Reihenfolge", "Reihenfolgen", "orden (secuencia)", "Ich kenne die Reihenfolge."),
        W("die", "Überspannung", "Überspannungen", "sobretensión", "Wegen der Überspannung ist ein Kabel kaputt."),
        W("", "verbrannt", "", "quemado", "Carlos findet ein verbranntes Kabel."),
        W("", "erschöpft", "", "agotado", "Herr Brenner bedankt sich bei den erschöpften Kollegen."),
        W("", "sich irren", "", "equivocarse", "Ich habe mich geirrt."),
        W("die", "USV (unterbrechungsfreie Stromversorgung)", "USVs", "SAI (sistema de alimentación ininterrumpida)",
          "Sie bekommt eine eigene USV."),
    ],
)
