"""Kapitel 12 – Ein Jahr später. Keine neue Grammatik. Ende der Geschichte (Spiegel von Kap. 1 und 2)
und Abschlussprüfung über alle Regeln der Geschichte, mit den drei Bedeutungen von werden und
nachdem + Plusquamperfekt (Hauptsatz im Präteritum)."""
from bausteine import S, L, K, P, W

KAPITEL = dict(
    id="kap12", nr=12, titel="Ein Jahr später", es="Un año después", zeit="September", emoji="🎓",
    pruefung=True,
    wiederholung=["k-kasus", "k-perfekt", "k-adjektiv", "k-deshalb-da", "k-futur", "k-obwohl", "k-genitiv",
                  "k-komparativ", "k-passiv", "k-wegen-trotz", "k-plusquam", "k-bevor-nachdem", "k-relativ-dativ",
                  "k-verben-dativ", "k-n-dekl", "k-konj2-modal", "k-temporal", "k-werden", "k-doppelkonj",
                  "k-waehrend-dank", "k-je-desto", "k-partizip-adj"],
    regeln=[],
    szenen=[
        dict(
            titel="Wieder am Bahnhof",
            absaetze=[
                P("Es ist wieder September, ein Freitagabend, kurz nach acht. Der Regionalzug hält in der kleinen Stadt bei Stuttgart. "
                  "Auf dem Bahnsteig steht Ariel mit einem Schild in der Hand: „Frau Ferreira“.",
                  "Vuelve a ser septiembre, un viernes por la noche, poco después de las ocho. El tren regional para en la pequeña "
                  "ciudad cerca de Stuttgart. En el andén está Ariel con un cartel en la mano: «Señora Ferreira»."),
                P("Eine junge Frau mit einem großen Koffer steigt aus und schaut sich unsicher um. Dann sieht sie das Schild und "
                  "lächelt erleichtert. Ana Ferreira kommt aus Lissabon. Am Montag beginnt sie als Elektrikerin bei Brenner Technik.",
                  "Una mujer joven con una maleta grande baja del tren y mira a su alrededor, insegura. Entonces ve el cartel y "
                  "sonríe aliviada. Ana Ferreira viene de Lisboa. El lunes empieza como electricista en Brenner Technik."),
                P("„Guten Abend, Frau Ferreira! Willkommen in Deutschland. Wie war die Reise?“ – „Lang. Am Hauptbahnhof habe ich "
                  "fast eine Stunde gewartet. Ich habe den richtigen Bahnsteig nicht gefunden.“ Ariel lacht. „Das passiert vielen "
                  "Leuten. Mir auch, genau vor einem Jahr.“",
                  "—¡Buenas noches, señora Ferreira! Bienvenida a Alemania. ¿Qué tal el viaje? —Largo. En la estación central he "
                  "esperado casi una hora. No encontraba el andén correcto. Ariel se ríe. —Eso le pasa a mucha gente. "
                  "A mí también, justo hace un año."),
                P("Vor dem Bahnhof wartet Frau Haas im Auto. Ana wird bei ihr wohnen, im Zimmer mit dem Balkon. Ariel hat dort "
                  "zehn Monate gewohnt. Im Juli ist er in seine eigene Wohnung am Park gezogen.",
                  "Delante de la estación espera la señora Haas en el coche. Ana va a vivir en su casa, en la habitación del balcón. "
                  "Ariel vivió allí diez meses. En julio se mudó a su propio piso, junto al parque."),
                P("Im Auto fragt Frau Haas: „Haben Sie heute schon etwas gegessen?“ Ariel und Frau Haas sehen sich an und lachen. "
                  "Ana versteht nicht, warum die beiden lachen. „Das erkläre ich Ihnen später“, sagt Ariel.",
                  "En el coche, la señora Haas pregunta: —¿Ha comido ya algo hoy? Ariel y la señora Haas se miran y se ríen. "
                  "Ana no entiende por qué se ríen los dos. —Ya se lo explicaré luego —dice Ariel."),
            ],
            saetze=[
                L("Auf dem Bahnsteig steht Ariel mit [einem] Schild in der Hand.", falsch=["ein", "einen", "einer"],
                  hinweis="mit + Dativ; das Schild (neutro) → einem.",
                  es="En el andén está Ariel con un cartel en la mano.", gram=["k-kasus"], neu=False),
                S("eine junge Frau | steigt | mit einem großen Koffer | aus.", "Mit einem großen Koffer steigt eine junge Frau aus.",
                  es="Una mujer joven con una maleta grande baja del tren.", gram=["g-klammer", "k-adjektiv"], neu=False),
                L("Am Hauptbahnhof [habe] ich fast eine Stunde gewartet.", falsch=["bin", "hatte", "wurde"],
                  hinweis="warten → Perfekt con haben: habe … gewartet.",
                  es="En la estación central he esperado casi una hora.", gram=["k-perfekt"], neu=False),
                L("Ana [wird] bei Frau Haas wohnen.", falsch=["werden", "wurde", "worden"],
                  hinweis="Futur I: werden + infinitivo (wohnen) al final; Ana → wird.",
                  es="Ana va a vivir en casa de la señora Haas.", gram=["k-futur", "k-werden"], neu=False),
                L("Ana versteht nicht, [warum] die beiden lachen.", falsch=["wer", "was", "wen"],
                  hinweis="Pregunta indirecta con palabra W (¿por qué? → warum); el verbo va al final.",
                  es="Ana no entiende por qué se ríen los dos.", gram=["g-ob"], neu=False),
            ],
        ),
        dict(
            titel="Ein Sommer",
            absaetze=[
                P("Auf der Fahrt erzählt Ariel von seinem Sommer. Ende Juni musste Jonas für alle grillen. Leider verbrannten "
                  "die ersten Würstchen, aber Neo rettete den Rest. Im Juli machte Ariel die B1-Prüfung an der Volkshochschule. "
                  "Nachdem er die Prüfung bestanden hatte, suchte er sofort eine eigene Wohnung. Auch Olena bestand. Sie arbeitet "
                  "jetzt in einem großen Krankenhaus, genau wie sie es geplant hatte.",
                  "Durante el trayecto, Ariel cuenta cómo ha sido su verano. A finales de junio, Jonas tuvo que hacer la barbacoa "
                  "para todos. Por desgracia, las primeras salchichas se quemaron, pero Neo salvó el resto. En julio, Ariel hizo "
                  "el examen B1 en la escuela de adultos. Después de aprobarlo, buscó enseguida un piso propio. Olena también aprobó. "
                  "Ahora trabaja en un hospital grande, tal como lo había planeado."),
                P("Im August flog Ariel nach Valencia. Er hatte seiner Mutter versprochen: Im Sommer komme ich nach Hause. "
                  "Am zehnten August war er da, pünktlich zu ihrem sechzigsten Geburtstag. Den Kuchen aus Stuttgart hatte er "
                  "dann doch nicht mitgenommen.",
                  "En agosto, Ariel voló a Valencia. Le había prometido a su madre: en verano vuelvo a casa. "
                  "El diez de agosto estaba allí, justo a tiempo para su sesenta cumpleaños. Al final no se había llevado el pastel de Stuttgart."),
                P("Auch Neo war im Urlaub, zum ersten Mal seit sieben Jahren. Am Whiteboard hängt jetzt eine Postkarte vom "
                  "Bodensee. Elif hat sie geschrieben: „Das Wasser ist kalt, aber Papa schwimmt trotzdem.“",
                  "Neo también estuvo de vacaciones, por primera vez en siete años. En la pizarra hay ahora una postal del "
                  "lago de Constanza. La ha escrito Elif: «El agua está fría, pero papá nada igualmente»."),
                P("„Und die Arbeit? Ist sie schwer?“, fragt Ana. „Am Anfang ja“, sagt Ariel. „Aber hier hilft dir jeder. Du wirst "
                  "sehen.“ Dann merkt er es: Er hat sie geduzt. „Entschuldigung, ich meine: Sie werden sehen.“ Ana lacht. "
                  "„Gern, wir können uns duzen. Ich bin Ana.“",
                  "—¿Y el trabajo? ¿Es difícil? —pregunta Ana. —Al principio, sí —dice Ariel—. Pero aquí todo el mundo te ayuda. "
                  "Ya verás. Entonces se da cuenta: la ha tuteado. —Perdón, quiero decir: ya verá usted. Ana se ríe. "
                  "—Claro, podemos tutearnos. Soy Ana."),
            ],
            saetze=[
                K("[nachdem] Ariel die Prüfung bestanden hatte, suchte er eine eigene Wohnung.", falsch=["bevor", "während", "seitdem"],
                  warum="nachdem + Plusquamperfekt (bestanden hatte); al narrar, la principal va en Präteritum (suchte).",
                  es="Después de aprobar el examen, Ariel buscó un piso propio.", gram=["k-bevor-nachdem", "k-plusquam"], neu=False),
                L("Olena arbeitet in einem großen Krankenhaus, genau wie sie es geplant [hatte].", falsch=["hat", "war", "wurde"],
                  hinweis="Plusquamperfekt (hatte + Partizip II): lo había planeado antes.",
                  es="Olena trabaja en un hospital grande, tal como lo había planeado.", gram=["k-plusquam"], neu=False),
                L("Leider [verbrannten] die ersten Würstchen.", falsch=["verbrennen", "verbrannt", "verbrannte"],
                  hinweis="Präteritum en plural: verbrennen → verbrannten.",
                  es="Por desgracia, las primeras salchichas se quemaron.", gram=["g-praeteritum"], neu=False),
                L("Er hatte [seiner] Mutter versprochen: Im Sommer komme ich nach Hause.", falsch=["seine", "seinen", "sein"],
                  hinweis="versprechen + Dativ (a quién): die Mutter → seiner Mutter.",
                  es="Le había prometido a su madre: en verano vuelvo a casa.", gram=["k-kasus", "k-plusquam"], neu=False),
                L("Das Wasser ist kalt, aber Papa schwimmt [trotzdem].", falsch=["obwohl", "deshalb", "weil"],
                  hinweis="trotzdem = aun así: es un adverbio y no cambia el orden (va detrás del verbo).",
                  es="El agua está fría, pero papá nada igualmente.", gram=["g-konn1"], neu=False),
                L("Hier hilft [dir] jeder.", falsch=["dich", "du", "dein"],
                  hinweis="helfen + Dativ → dir.",
                  es="Aquí todo el mundo te ayuda.", gram=["k-verben-dativ"], neu=False),
            ],
        ),
        dict(
            titel="Wieder ein erster Tag",
            absaetze=[
                P("Am Montag steht Ana schon um Viertel vor sieben am Empfang. Frau Krüger gibt ihr die Arbeitskleidung, "
                  "dann bekommt Ana einen kleinen Schlüssel für ihren Spind. „Schon wieder ein kleiner Schlüssel!“, sagt sie. "
                  "Ariel muss lachen.",
                  "El lunes, Ana ya está en la recepción a las siete menos cuarto. La señora Krüger le da la ropa de trabajo "
                  "y luego Ana recibe una llave pequeña para su taquilla. —¡Otra llave pequeña! —dice. Ariel no puede evitar reírse."),
                P("Danach zeigt Ariel ihr die Halle. Sie ist so laut wie vor einem Jahr, aber an den Linien 1 und 2 werden gerade "
                  "neue Sensoren angebracht. Seit der Präsentation ist Ariel der Ansprechpartner für KIRA. Am Schaltschrank der "
                  "Linie 3 hängt eine Anleitung, die Frau Berger nach dem Stromausfall geschrieben hat.",
                  "Después Ariel le enseña la nave. Hay tanto ruido como hace un año, pero en las líneas 1 y 2 están instalando "
                  "sensores nuevos. Desde la presentación, Ariel es la persona de contacto para KIRA. En el armario eléctrico de la "
                  "línea 3 cuelga unas instrucciones que la señora Berger escribió después del apagón."),
                P("In der Werkstatt sitzen Jonas und Neo am langen Tisch und trinken Kaffee. Auf dem Regal steht der Pokal "
                  "des Tippspiels. „Für welchen Verein bist du?“, fragt Jonas sofort. „Benfica.“ – „Super! Dann musst du bei "
                  "unserem Tippspiel mitmachen!“",
                  "En el taller, Jonas y Neo están sentados a la mesa larga tomando café. En la estantería está la copa "
                  "de la porra. —¿De qué equipo eres? —pregunta Jonas enseguida. —Del Benfica. —¡Genial! ¡Entonces tienes que "
                  "apuntarte a nuestra porra!"),
                P("Neo steht auf und gibt Ana die Hand. „Neo“, sagt er nur. Dann lächelt er. „Frag ruhig, wenn du etwas "
                  "nicht weißt.“ Auch Ole ist wieder da. Er schreibt jetzt seine Bachelorarbeit bei Brenner Technik, natürlich "
                  "über KIRA.",
                  "Neo se levanta y le da la mano a Ana. —Neo —dice solo. Luego sonríe. —Pregunta sin problema si no sabes "
                  "algo. Ole también ha vuelto. Ahora está haciendo su trabajo de fin de grado en Brenner Technik; sobre KIRA, claro."),
            ],
            saetze=[
                L("Dann bekommt Ana einen [kleinen] Schlüssel für ihren Spind.", falsch=["kleine", "kleiner", "kleines"],
                  hinweis="einen + masculino en Akkusativ → -en.",
                  es="Luego Ana recibe una llave pequeña para su taquilla.", gram=["k-adjektiv"], neu=False),
                L("An den Linien 1 und 2 [werden] gerade neue Sensoren angebracht.", falsch=["wird", "worden", "wurde"],
                  hinweis="Passiv: werden + Partizip II (angebracht) al final; die Sensoren (plural) → werden.",
                  es="En las líneas 1 y 2 están instalando sensores nuevos.", gram=["k-passiv", "k-werden"], neu=False),
                K("[seit] der Präsentation ist Ariel der Ansprechpartner für KIRA.", falsch=["seitdem", "bis", "nachdem"],
                  warum="seit es preposición (+ Dativ: der Präsentation). seitdem y nachdem necesitan una frase con verbo.",
                  es="Desde la presentación, Ariel es la persona de contacto para KIRA.", gram=["k-temporal"], neu=False),
                L("Am Schaltschrank hängt eine Anleitung, [die] Frau Berger geschrieben hat.", falsch=["der", "den", "dem"],
                  hinweis="Relativo en Akkusativ (Frau Berger la ha escrito); die Anleitung → die.",
                  es="En el armario eléctrico cuelgan unas instrucciones que ha escrito la señora Berger.", gram=["g-relativ"], neu=False),
                L("Auf dem Regal steht der Pokal [des] Tippspiels.", falsch=["dem", "der", "den"],
                  hinweis="Genitiv neutro: das Tippspiel → des Tippspiels.",
                  es="En la estantería está la copa de la porra.", gram=["k-genitiv"], neu=False),
                K("Frag ruhig, [wenn] du etwas nicht weißt.", falsch=["als", "ob", "dass"],
                  warum="wenn: si / cuando (condición, presente). als solo para una vez en el pasado.",
                  es="Pregunta sin problema si no sabes algo.", gram=["g-wennals"], neu=False),
            ],
        ),
        dict(
            titel="Die Besprechung",
            absaetze=[
                P("Um neun Uhr gibt es die Besprechung im Büro neben der Halle. Frau Krüger spricht über die Pläne für die Woche, "
                  "Lena zeigt die neuen Daten. Alle sprechen schnell und benutzen viele technische Wörter. Ana schreibt drei Wörter "
                  "auf einen Zettel: Wartung, Stillstand, Schicht.",
                  "A las nueve hay reunión en la oficina al lado de la nave. La señora Krüger habla de los planes de la semana; "
                  "Lena enseña los datos nuevos. Todos hablan rápido y usan muchas palabras técnicas. Ana apunta tres palabras "
                  "en un papel: mantenimiento, parada, turno."),
                P("„Frau Ferreira, haben Sie noch Fragen?“, fragt Frau Krüger am Ende. „Nein, danke. Alles klar“, sagt Ana. "
                  "Ariel sieht sie an. Genau diese Worte hat er vor einem Jahr auch gesagt.",
                  "—Señora Ferreira, ¿tiene alguna pregunta? —pregunta la señora Krüger al final. —No, gracias. Todo claro —dice Ana. "
                  "Ariel la mira. Hace un año él dijo exactamente esas mismas palabras."),
                P("Nach der Besprechung geht er zu ihr. „Alles klar? Wirklich?“ Ana seufzt. „Nicht ganz. Ihr sprecht sehr schnell.“ "
                  "– „Kein Problem. Frag mich einfach. Und an der Volkshochschule gibt es einen sehr guten Deutschkurs.“",
                  "Después de la reunión, va a hablar con ella. —¿Todo claro? ¿De verdad? Ana suspira. —No del todo. Habláis muy rápido. "
                  "—No pasa nada. Pregúntame a mí. Y en la escuela de adultos hay un curso de alemán muy bueno."),
                P("Am Abend schreibt Ariel seiner Schwester eine E-Mail: „Liebe Lucía, vor einem Jahr hatte ich meinen ersten "
                  "Arbeitstag. Damals habe ich fast nichts verstanden. Heute habe ich einer neuen Kollegin die Halle gezeigt. "
                  "Ich habe eine Wohnung, gute Freunde und eine Arbeit, die mir gefällt. Und in dieser Saison werde ich im Tippspiel "
                  "vor Neo stehen. Liebe Grüße, dein Ariel“",
                  "Por la noche, Ariel le escribe un correo a su hermana: «Querida Lucía: hace un año tuve mi primer día de trabajo. "
                  "Entonces no entendía casi nada. Hoy le he enseñado la nave a una compañera nueva. Tengo un piso, buenos amigos "
                  "y un trabajo que me gusta. Y esta temporada voy a quedar por delante de Neo en la porra. Un abrazo, tu Ariel»."),
                P("Dann geht er auf seinen Balkon. Unten im Park spielen Kinder Fußball. Ein Jahr bei Brenner Technik. "
                  "Ariel fühlt sich hier zu Hause.",
                  "Luego sale a su balcón. Abajo, en el parque, unos niños juegan al fútbol. Un año en Brenner Technik. "
                  "Ariel se siente aquí como en casa."),
            ],
            saetze=[
                L("Am Abend schreibt Ariel [seiner] Schwester eine E-Mail.", falsch=["seine", "seinen", "sein"],
                  hinweis="A quién se escribe → Dativ; die Schwester → seiner Schwester.",
                  es="Por la noche, Ariel le escribe un correo a su hermana.", gram=["k-kasus"], neu=False),
                K("Ana sagt „Alles klar“, [obwohl] sie nicht alles verstanden hat.", falsch=["weil", "damit", "dass"],
                  warum="obwohl: aunque (contraste); el verbo va al final.",
                  es="Ana dice «todo claro», aunque no lo ha entendido todo.", gram=["k-obwohl"], neu=False),
                L("Damals habe ich fast nichts [verstanden].", falsch=["versteht", "verstehen", "verstand"],
                  hinweis="Perfekt: habe + Partizip II (verstehen → verstanden, sin ge-).",
                  es="Entonces no entendía casi nada.", gram=["k-perfekt"], neu=False),
                L("Ich habe eine Arbeit, [die] mir gefällt.", falsch=["der", "den", "dem"],
                  hinweis="Relativo en Nominativ (es la que me gusta), femenino → die. gefallen + Dativ (mir).",
                  es="Tengo un trabajo que me gusta.", gram=["g-relativ", "k-verben-dativ"], neu=False),
                L("In dieser Saison [werde] ich vor Neo stehen.", falsch=["wird", "werdet", "worden"],
                  hinweis="Futur I (una promesa): werden + infinitivo; ich → werde.",
                  es="Esta temporada voy a quedar por delante de Neo.", gram=["k-futur"], neu=False),
            ],
        ),
    ],
    # Abschlussprüfung: jede Regel der Geschichte mindestens einmal, dazu die drei Bedeutungen von werden
    # und nachdem + Plusquamperfekt mit Hauptsatz im Präteritum.
    abschluss=[
        L("Am ersten Abend hat Frau Haas [ihm] ein Fahrrad geliehen.", falsch=["ihn", "er", "sein"],
          hinweis="leihen + Dativ (a quién) → ihm.",
          es="La primera noche, la señora Haas le prestó una bici.", gram=["k-kasus", "k-perfekt"], neu=False),
        L("Ariel [ist] im September in Stuttgart angekommen.", falsch=["hat", "wird", "hatte"],
          hinweis="ankommen (movimiento, cambio de lugar) → Perfekt con sein.",
          es="Ariel llegó a Stuttgart en septiembre.", gram=["k-perfekt"], neu=False),
        S("Ariel | hat | im Juli | die B1-Prüfung | bestanden.", "Im Juli hat Ariel die B1-Prüfung bestanden.",
          es="En julio Ariel aprobó el examen B1.", gram=["k-perfekt", "g-klammer"], neu=False),
        L("In der Halle steht eine [neue] Anlage aus Italien.", falsch=["neuen", "neuer", "neues"],
          hinweis="eine + femenino en Nominativ → -e.",
          es="En la nave hay una instalación nueva de Italia.", gram=["k-adjektiv"], neu=False),
        K("[da] es in der Halle sehr laut ist, tragen alle einen Gehörschutz.", falsch=["deshalb", "denn", "trotzdem"],
          warum="da (causa ya conocida) introduce una subordinada: el verbo va al final (ist).",
          es="Como en la nave hay mucho ruido, todos llevan protección auditiva.", gram=["k-deshalb-da"], neu=False),
        L("„Lena wird blass.“ – Typ: [Vollverb].", falsch=["Futur", "Passiv", "Perfekt"],
          hinweis="No hay otro verbo al final, solo un adjetivo → werden es el verbo principal (ponerse).",
          es="«Lena se pone pálida»: ¿qué werden es?", gram=["k-werden"], neu=False),
        L("„KIRA wird uns sofort warnen.“ – Typ: [Futur].", falsch=["Vollverb", "Passiv", "Perfekt"],
          hinweis="Al final hay un infinitivo (warnen) → Futur I.",
          es="«KIRA nos avisará enseguida»: ¿qué werden es?", gram=["k-werden", "k-futur"], neu=False),
        L("„An den Linien 1 und 2 werden Sensoren angebracht.“ – Typ: [Passiv].", falsch=["Vollverb", "Futur", "Perfekt"],
          hinweis="Al final hay un Partizip II (angebracht) → Passiv.",
          es="«En las líneas 1 y 2 se instalan sensores»: ¿qué werden es?", gram=["k-werden", "k-passiv"], neu=False),
        K("[obwohl] Neo jede Maschine kennt, hat ihn niemand gefragt.", falsch=["weil", "wenn", "damit"],
          warum="obwohl: aunque (algo inesperado); el verbo va al final.",
          es="Aunque Neo conoce cada máquina, nadie le preguntó.", gram=["k-obwohl"], neu=False),
        L("Herr Brenner war lange der Erste [der] Tabelle.", falsch=["die", "den", "dem"],
          hinweis="Genitiv femenino: die Tabelle → der Tabelle.",
          es="El señor Brenner fue durante mucho tiempo el primero de la clasificación.", gram=["k-genitiv"], neu=False),
        L("Dortmund hat das [größere] Stadion.", falsch=["große", "größte", "größeren"],
          hinweis="Comparativo delante del sustantivo: größer + terminación (das + neutro → -e).",
          es="El Dortmund tiene el estadio más grande (de los dos).", gram=["k-komparativ"], neu=False),
        S("der Sensor | wird | sofort | ausgetauscht.", "Sofort wird der Sensor ausgetauscht.",
          es="El sensor se cambia enseguida.", gram=["k-passiv"], neu=False),
        L("Wegen [des] Schnees hatte der Zug Verspätung.", falsch=["dem", "der", "den"],
          hinweis="wegen + Genitiv; der Schnee → des Schnees.",
          es="Por la nieve, el tren llevaba retraso.", gram=["k-wegen-trotz"], neu=False),
        L("Niemand [hatte] die Stecker vor dem Einbau geprüft.", falsch=["hat", "war", "wurde"],
          hinweis="Plusquamperfekt: hatte + Partizip II (antes de otro momento del pasado).",
          es="Nadie había revisado los conectores antes del montaje.", gram=["k-plusquam"], neu=False),
        K("[nachdem] Ariel den Fehler erklärt hatte, gab der Hersteller alles zu.", falsch=["bevor", "während", "seitdem"],
          warum="nachdem + Plusquamperfekt (erklärt hatte); al narrar, la principal va en Präteritum (gab … zu).",
          es="Después de que Ariel explicara el fallo, el fabricante lo admitió todo.",
          gram=["k-bevor-nachdem", "k-plusquam"], neu=False),
        L("Nachdem der Strom zurückgekommen war, [starteten] Neo und Ariel die Linie von Hand.", falsch=["starten", "haben", "gestartet"],
          hinweis="Tras nachdem + Plusquamperfekt, al narrar la principal va en Präteritum (plural): starteten.",
          es="Después de que volviera la corriente, Neo y Ariel arrancaron la línea a mano.",
          gram=["k-bevor-nachdem", "g-praeteritum"], neu=False),
        K("Lies die Anleitung, [bevor] du die Maschine startest.", falsch=["nachdem", "seitdem", "während"],
          warum="bevor: antes de (primero se leen las instrucciones).",
          es="Lee las instrucciones antes de arrancar la máquina.", gram=["k-bevor-nachdem"], neu=False),
        L("Neo ist der Kollege, [dem] Ariel am meisten vertraut.", falsch=["den", "der", "dessen"],
          hinweis="vertrauen + Dativ → relativo en Dativ: dem.",
          es="Neo es el compañero en el que Ariel más confía.", gram=["k-relativ-dativ"], neu=False),
        L("Die Arbeit gefällt [ihr].", falsch=["sie", "ihn", "ihre"],
          hinweis="gefallen + Dativ: a ella → ihr.",
          es="A ella le gusta el trabajo.", gram=["k-verben-dativ"], neu=False),
        L("Ariel zeigt dem [Praktikanten] die Halle.", falsch=["Praktikant", "Praktikanter", "Praktikants"],
          hinweis="N-Deklination: der Praktikant → dem Praktikanten.",
          es="Ariel le enseña la nave al becario.", gram=["k-n-dekl"], neu=False),
        L("Du [solltest] einen Deutschkurs machen.", falsch=["solltet", "sollten", "soll"],
          hinweis="Consejo → Konjunktiv II: du solltest.",
          es="Deberías hacer un curso de alemán.", gram=["k-konj2-modal"], neu=False),
        K("[seitdem] Ariel in Stuttgart wohnt, spricht er jeden Tag Deutsch.", falsch=["bis", "bevor", "als"],
          warum="seitdem: desde que (algo que empezó y sigue hasta hoy).",
          es="Desde que vive en Stuttgart, Ariel habla alemán todos los días.", gram=["k-temporal"], neu=False),
        K("KIRA kann [weder] ein Kabel prüfen noch einen Sensor tauschen.", falsch=["nicht", "kein", "entweder"],
          warum="weder … noch: ni … ni.",
          es="KIRA no puede revisar un cable, ni tampoco cambiar un sensor.", gram=["k-doppelkonj"], neu=False),
        L("[dank] der Hilfe von Lena war die Präsentation schnell fertig.", falsch=["trotz", "ohne", "bis"],
          hinweis="dank + Genitiv: gracias a.",
          es="Gracias a la ayuda de Lena, la presentación estuvo lista enseguida.", gram=["k-waehrend-dank"], neu=False),
        S("je besser | Ariel | Deutsch spricht, | desto mehr | versteht | er.",
          es="Cuanto mejor habla alemán Ariel, más entiende.", gram=["k-je-desto"], neu=False),
        L("Ariel tauscht das [verbrannte] Kabel aus.", falsch=["verbrennende", "verbrannt", "verbrannten"],
          hinweis="Partizip II (ya quemado); das + neutro en Akkusativ → -e.",
          es="Ariel sustituye el cable quemado.", gram=["k-partizip-adj"], neu=False),
        # Nachträglich angehängt (IDs nicht verschieben): trotz, nicht nur … sondern auch, während, bis, dank
        L("Trotz [der] vielen Tests fanden sie den Fehler erst am Mittwoch.", falsch=["den", "die", "dem"],
          hinweis="trotz + Genitiv; en plural: die Tests → der (vielen) Tests.",
          es="A pesar de las muchas pruebas, no encontraron el fallo hasta el miércoles.", gram=["k-wegen-trotz"], neu=False),
        K("Ariel hat nicht nur Deutsch gelernt, [sondern] auch gute Freunde gefunden.", falsch=["aber", "oder", "denn"],
          warum="nicht nur …, sondern auch: no solo …, sino también.",
          es="Ariel no solo ha aprendido alemán, sino que también ha hecho buenos amigos.", gram=["k-doppelkonj"], neu=False),
        L("Während [der] Präsentation zitterte Ariels Stimme nur am Anfang.", falsch=["die", "dem", "den"],
          hinweis="während + Genitiv; die Präsentation → der Präsentation.",
          es="Durante la presentación, a Ariel solo le temblaba la voz al principio.", gram=["k-waehrend-dank"], neu=False),
        K("[während] Ariel spricht, macht sich Herr Brenner Notizen.", falsch=["wegen", "dank", "trotz"],
          warum="Aquí während es conjunción (mientras): sigue una frase con el verbo al final. wegen, dank y trotz son preposiciones.",
          es="Mientras Ariel habla, el señor Brenner toma notas.", gram=["k-temporal", "k-waehrend-dank"], neu=False),
        K("Ana wohnt bei Frau Haas, [bis] sie eine eigene Wohnung findet.", falsch=["seitdem", "nachdem", "als"],
          warum="bis: hasta que; el verbo va al final.",
          es="Ana vive en casa de la señora Haas hasta que encuentre un piso propio.", gram=["k-temporal"], neu=False),
        L("Dank [der] neuen USV läuft KIRA beim nächsten Stromausfall weiter.", falsch=["die", "den", "dem"],
          hinweis="dank + Genitiv; die USV → der neuen USV.",
          es="Gracias al nuevo SAI, KIRA sigue funcionando en el próximo apagón.", gram=["k-waehrend-dank"], neu=False),
    ],
    wortschatz=[
        W("das", "Schild", "Schilder", "cartel, letrero", "Ariel steht mit einem Schild in der Hand."),
        W("", "erleichtert", "", "aliviado", "Sie sieht das Schild und lächelt erleichtert."),
        W("", "ziehen (in + Akk.)", "", "mudarse (a)", "Im Juli ist er in seine eigene Wohnung gezogen."),
        W("die", "Prüfung", "Prüfungen", "examen", "Im Juli machte er die B1-Prüfung."),
        W("", "bestehen", "", "aprobar (un examen)", "Nachdem er die Prüfung bestanden hatte, suchte er eine Wohnung."),
        W("", "retten", "", "salvar", "Neo rettete den Rest."),
        W("die", "Postkarte", "Postkarten", "postal", "Am Whiteboard hängt eine Postkarte vom Bodensee."),
        W("", "jemanden duzen / siezen", "", "tutear / tratar de usted a alguien", "Er hat sie geduzt."),
        W("das", "Regal", "Regale", "estantería", "Auf dem Regal steht der Pokal des Tippspiels."),
        W("die", "Bachelorarbeit", "Bachelorarbeiten", "trabajo de fin de grado", "Er schreibt seine Bachelorarbeit über KIRA."),
        W("die", "Wartung", "Wartungen", "mantenimiento", "Ana schreibt drei Wörter auf: Wartung, Stillstand, Schicht."),
        W("die", "Schicht", "Schichten", "turno", "Ana schreibt drei Wörter auf: Wartung, Stillstand, Schicht."),
        W("", "seufzen", "", "suspirar", "Ana seufzt."),
        W("", "sich zu Hause fühlen", "", "sentirse como en casa", "Ariel fühlt sich hier zu Hause."),
    ],
)
