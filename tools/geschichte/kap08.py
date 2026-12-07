"""Kapitel 8 – Urlaubspläne und Wetter. Neu: Konjunktiv II der Modalverben, seitdem / während / bis, die drei Bedeutungen von werden.
Wiederholung: Futur I, Plusquamperfekt."""
from bausteine import S, L, K, P, W

K2 = ["k-konj2-modal"]
TMP = ["k-temporal"]
FUT = ["k-futur"]
PQP = ["k-plusquam"]
WER = ["k-werden"]

KAPITEL = dict(
    id="kap08", nr=8, titel="Urlaubspläne und Wetter", es="Planes de vacaciones y el tiempo", zeit="März", emoji="🌦️",
    wiederholung=["k-futur", "k-plusquam"],
    regeln=[
        dict(
            id="k-konj2-modal",
            titel="Konjunktiv II der Modalverben: könnte, sollte, müsste",
            muster=("können → KÖNNTE   posibilidad, propuesta       Wir könnten nach Norwegen fahren.\n"
                    "sollen → SOLLTE   consejo                      Sie sollten lieber im Juni fliegen.\n"
                    "müssen → MÜSSTE   obligación «en teoría»       Ich müsste eigentlich sparen.\n"
                    "ich könnte · du könntest · er/sie könnte · wir könnten · ihr könntet · sie/Sie könnten\n"
                    "Präteritum + Umlaut: konnte → könnte · musste → müsste · sollte = sollte\n"
                    "El otro verbo va en infinitivo al final, como siempre con los modales."),
            erklaerung_es=(
                "El Konjunktiv II de los modales sirve para hablar de lo posible o lo aconsejable, no de lo real, y para sonar más amable. "
                "könnte = podría: posibilidades y propuestas («Wir könnten mit dem Auto nach Norwegen fahren»). "
                "sollte = debería: consejos («Sie sollten lieber im Juni fliegen»). "
                "müsste = tendría que: algo necesario que quizá no se hace («Ich müsste eigentlich auch sparen»). "
                "Se forma desde el Präteritum (konnte, musste, sollte) y lleva Umlaut si el infinitivo lo tiene: könnte, müsste; "
                "sollte no cambia. Cuidado con la diferencia: «Wir konnten fahren» = pudimos (pasado); "
                "«Wir könnten fahren» = podríamos. Con eigentlich o lieber suena todavía más natural."),
            beispiele=[
                "Meine Freundin und ich könnten mit dem Auto nach Norwegen fahren",
                "Sie sollten lieber im Juni fliegen.",
                "Du müsstest jetzt buchen.",
                "Ich müsste eigentlich auch sparen.",
                "Wir könnten schon fahren, aber wir haben Angst.",
                "Das solltest du dir noch überlegen.",
            ],
            fehler=[
                dict(falsch="Wir konnten im Sommer nach Norwegen fahren. (= podríamos)", richtig="Wir könnten im Sommer nach Norwegen fahren.",
                     warum="Sin Umlaut es pasado (pudimos); para «podríamos» hace falta könnten."),
                dict(falsch="Du solltest im Juni fliegst.", richtig="Du solltest im Juni fliegen.",
                     warum="Con un modal, el otro verbo va en infinitivo al final."),
                dict(falsch="Sie sollen lieber im Juni fliegen. (consejo propio)", richtig="Sie sollten lieber im Juni fliegen.",
                     warum="Para un consejo amable se usa sollte(n); sollen transmite una orden o el deseo de otra persona."),
            ],
        ),
        dict(
            id="k-temporal",
            titel="seitdem, während, bis: Nebensätze der Zeit",
            muster=("SEITDEM = desde que (empezó y sigue)    Seitdem es regnet, FÄHRT Carlos mit der Straßenbahn.\n"
                    "WÄHREND = mientras (a la vez)          Während Carlos die Werte KONTROLLIERT, prüft Mehmet die Kabel.\n"
                    "BIS     = hasta que                    Bis der Urlaub KOMMT, sind es noch fünf Monate.\n"
                    "Verbo al final; si la subordinada va primero, la principal empieza por el verbo."),
            erklaerung_es=(
                "Las tres son conjunciones subordinantes: el verbo conjugado va al final. "
                "seitdem (también seit) dice desde cuándo pasa algo que todavía sigue; por eso se usa normalmente el presente, "
                "aunque empezara en el pasado: «Seitdem es regnet, fährt er mit der Straßenbahn» (desde que llueve va en tranvía). "
                "während une dos acciones que pasan al mismo tiempo. bis marca el final de un periodo: «Bis der Urlaub kommt, …». "
                "Ojo: en español «hasta que» pide subjuntivo («hasta que lleguen»); en alemán va en indicativo. "
                "seit, bis y während también son preposiciones (seit drei Wochen, bis Ende März, während der Pause); "
                "während + Genitiv lo verás en el capítulo 9."),
            beispiele=[
                "Seitdem es so viel regnet, fährt Carlos nicht mehr mit dem Fahrrad",
                "Während die anderen Leute auf ihre Handys schauen, liest Carlos die Nachrichten von Lucía.",
                "Während Carlos die Werte am Tablet kontrolliert, prüft Mehmet die Kabel.",
                "Seitdem Elif da ist, fahren wir nicht mehr in Urlaub.",
                "Bis der Urlaub kommt, sind es noch fünf Monate.",
            ],
            fehler=[
                dict(falsch="Seitdem es regnet, Carlos fährt mit der Straßenbahn.", richtig="Seitdem es regnet, fährt Carlos mit der Straßenbahn.",
                     warum="Tras la subordinada viene directamente el verbo de la principal."),
                dict(falsch="Während Mehmet prüft die Kabel, …", richtig="Während Mehmet die Kabel prüft, …",
                     warum="während manda el verbo conjugado al final."),
                dict(falsch="Seitdem es geregnet hat, fährt er mit der Straßenbahn.", richtig="Seitdem es regnet, fährt er mit der Straßenbahn.",
                     warum="Si la situación sigue (todavía llueve), seitdem va en presente."),
            ],
        ),
        dict(
            id="k-werden",
            titel="Los tres usos de werden",
            muster=("1. VERBO PRINCIPAL (= hacerse, ponerse, cumplir)   werden + sustantivo / adjetivo / número\n"
                    "      Meine Mutter WIRD sechzig. · Bayern WIRD Meister. · Elif WIRD größer.\n"
                    "2. FUTUR I                                          werden + INFINITIVO\n"
                    "      Im April WIRD die Sonne wieder SCHEINEN.\n"
                    "3. PASSIV                                           werden + PARTIZIP II\n"
                    "      Die neuen Sensoren WERDEN KALIBRIERT.\n"
                    "Mira siempre el final de la frase: ¿infinitivo, Partizip II o ninguno de los dos?"),
            erklaerung_es=(
                "werden aparece en tres construcciones distintas, y lo que decide el significado es lo que hay al final de la frase. "
                "Si no hay otro verbo, werden es el verbo principal y significa hacerse, ponerse o, con una edad, cumplir: "
                "«Sie wird sechzig» (cumple sesenta), «Lena wird blass» (se pone pálida). "
                "Si al final hay un infinitivo, es Futur I: «Im April wird die Sonne bestimmt wieder scheinen». "
                "Si al final hay un Partizip II, es Passiv: «Die neuen Sensoren werden kalibriert». "
                "Ojo: una expresión de tiempo no convierte un pasivo en futuro: «Die Software wird bis Februar angepasst» "
                "sigue siendo Passiv (Partizip II al final). Y las dos cosas pueden ir juntas: "
                "«Bayern wird wieder Meister werden» = Futur I del verbo principal werden."),
            beispiele=[
                "Sie wird sechzig.",
                "Im April wird die Sonne bestimmt wieder scheinen.",
                "Am Nachmittag werden die neuen Sensoren an der Linie 3 kalibriert.",
                "Aber Elif wird größer",
            ],
            fehler=[
                dict(falsch="Meine Mutter wird sechzig werden. (= cumple este mes)", richtig="Meine Mutter wird sechzig.",
                     warum="Para algo que pasa ya (este mes) basta werden como verbo principal; con «werden» al final sería una predicción."),
                dict(falsch="Die Sensoren werden kalibrieren. (= se calibran)", richtig="Die Sensoren werden kalibriert.",
                     warum="Con infinitivo sería futuro activo («los sensores calibrarán»); el pasivo necesita el Partizip II."),
                dict(falsch="Die Sonne wird wieder geschienen.", richtig="Die Sonne wird wieder scheinen.",
                     warum="Para el futuro, werden + infinitivo, no Partizip II."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Regen",
            absaetze=[
                P("Seit drei Wochen regnet es in Stuttgart fast jeden Tag. Der Himmel ist grau, die Straßen sind nass. "
                  "Seitdem es so viel regnet, fährt Carlos nicht mehr mit dem Fahrrad, sondern mit der Straßenbahn.",
                  "Desde hace tres semanas llueve casi todos los días en Stuttgart. El cielo está gris y las calles, mojadas. "
                  "Desde que llueve tanto, Carlos ya no va en bici, sino en tranvía."),
                P("In der Straßenbahn ist es voll und warm. Während die anderen Leute auf ihre Handys schauen, liest Carlos die Nachrichten "
                  "von Lucía. Sie hat ein Foto vom Strand geschickt. In Valencia sind es heute zweiundzwanzig Grad.",
                  "En el tranvía va lleno y hace calor. Mientras los demás miran el móvil, Carlos lee los mensajes de Lucía. "
                  "Le ha mandado una foto de la playa. Hoy en Valencia hay veintidós grados."),
                P("In der Werkstatt ist die Stimmung schlecht. Jonas schaut aus dem Fenster und seufzt. „Seitdem es so viel regnet, "
                  "habe ich auf gar nichts mehr Lust.“ Frau Krüger, die sonst immer gute Laune hat, versucht es optimistisch: "
                  "„Im April wird die Sonne bestimmt wieder scheinen.“ Mehmet lacht. „Das sagen Sie jedes Jahr. "
                  "Es wird noch drei Wochen regnen, Sie werden sehen.“",
                  "En el taller el ambiente está decaído. Jonas mira por la ventana y suspira. —Desde que llueve tanto, "
                  "no tengo ganas de nada. La señora Krüger, que normalmente siempre está de buen humor, intenta ser optimista: "
                  "—Seguro que en abril vuelve a salir el sol. Mehmet se ríe. —Eso lo dice todos los años. "
                  "Seguirá lloviendo tres semanas más, ya lo verá."),
                P("Mittags hängt Jonas einen großen Kalender an das Whiteboard, direkt neben die Tabelle des Tippspiels. "
                  "„Urlaubsplanung!“, ruft er. „Bis Ende März muss jeder seine Wünsche eintragen. Bis der Sommer kommt, "
                  "dauert es noch lange. Aber träumen darf man schon jetzt.“",
                  "A mediodía, Jonas cuelga un calendario grande en la pizarra blanca, justo al lado de la tabla de la porra. "
                  "—¡Planificación de vacaciones! —exclama—. Antes de que acabe marzo, cada uno tiene que apuntar sus deseos. "
                  "Todavía falta mucho para el verano. Pero soñar ya se puede."),
            ],
            saetze=[
                K("[Seitdem] es so viel regnet, fährt Carlos mit der Straßenbahn.", falsch=["während", "bis", "obwohl"],
                  warum="Algo que empezó en el pasado y sigue → seitdem (con presente).",
                  es="Desde que llueve tanto, Carlos va en tranvía.", gram=TMP, neu=True),
                K("[Während] die Leute auf ihre Handys schauen, liest Carlos Nachrichten.", falsch=["seitdem", "bis", "nachdem"],
                  warum="Dos acciones al mismo tiempo → während.",
                  es="Mientras la gente mira el móvil, Carlos lee mensajes.", gram=TMP, neu=True),
                S("bis | der Sommer | kommt, | dauert es noch lange.",
                  es="Todavía falta mucho para que llegue el verano.", gram=TMP, neu=True),
                L("Seitdem es so viel [regnet], habe ich auf nichts Lust.", falsch=["regnen", "regnete", "geregnet"],
                  hinweis="seitdem + algo que sigue → presente, con el verbo al final: regnet.",
                  es="Desde que llueve tanto, no tengo ganas de nada.", gram=TMP, neu=True),
                L("Im April wird die Sonne bestimmt wieder [scheinen].", falsch=["scheint", "geschienen", "schien"],
                  hinweis="Futur I (predicción): werden + infinitivo al final.",
                  es="Seguro que en abril vuelve a salir el sol.", gram=FUT, neu=False),
                S("es | wird | noch drei Wochen | regnen.",
                  es="Seguirá lloviendo tres semanas más.", gram=FUT, neu=False),
            ],
        ),
        dict(
            titel="Pläne in der Pause",
            absaetze=[
                P("In der Pause stehen alle vor dem Kalender. Jonas will im Juli nach Norwegen. Er zeigt allen Fotos von Fjorden und Bergen. "
                  "„Meine Freundin und ich könnten mit dem Auto nach Norwegen fahren und dort in kleinen Hütten schlafen. "
                  "Oder wir könnten fliegen und ein Auto mieten.“",
                  "En la pausa, todos están delante del calendario. Jonas quiere ir a Noruega en julio. Les enseña a todos fotos de fiordos y montañas. "
                  "—Mi novia y yo podríamos ir en coche a Noruega y dormir allí en cabañas pequeñas. "
                  "O podríamos volar y alquilar un coche."),
                P("Carlos trägt den August ein. „Im August ist es in Spanien aber sehr heiß“, sagt Frau Krüger. „Sie sollten lieber im Juni "
                  "fliegen.“ – „Das geht nicht. Meine Mutter hat im August Geburtstag. Sie wird sechzig.“ "
                  "Und er erzählt: Letzten Sommer hatte er schon alles für eine Reise nach Portugal geplant. Dann kam das Angebot "
                  "aus Stuttgart, und er sagte die Reise ab.",
                  "Carlos apunta agosto. —Pero en agosto en España hace mucho calor —dice la señora Krüger—. Debería volar mejor en junio. "
                  "—No puede ser. Mi madre cumple años en agosto. Cumple sesenta. "
                  "Y cuenta que el verano pasado ya lo tenía todo planeado para un viaje a Portugal. Entonces llegó la oferta "
                  "de Stuttgart y canceló el viaje."),
                P("Tim schaut im Handy nach. „Ein Flug im August kostet jetzt etwa dreihundert Euro. Du müsstest jetzt buchen. "
                  "Später werden die Preise noch steigen.“ Carlos nickt. „Ich müsste eigentlich auch sparen. "
                  "Das Fahrrad von Frau Haas braucht neue Bremsen.“",
                  "Tim lo mira en el móvil. —Un vuelo en agosto cuesta ahora unos trescientos euros. Tendrías que reservar ya. "
                  "Más adelante los precios subirán todavía más. Carlos asiente. —En realidad yo también tendría que ahorrar. "
                  "La bici de la señora Haas necesita frenos nuevos."),
                P("Nur Mehmet sitzt still daneben und trinkt seinen Kaffee. „Und du, Mehmet?“, fragt Jonas. „Wohin fährst du?“ – "
                  "„Nirgendwohin“, sagt Mehmet. „Wie jedes Jahr.“ Jonas will noch etwas fragen, aber Frau Krüger schüttelt leicht den Kopf.",
                  "Solo Mehmet está sentado al lado, callado, tomándose el café. —¿Y tú, Mehmet? —pregunta Jonas—. ¿Adónde vas? "
                  "—A ninguna parte —dice Mehmet—. Como todos los años. Jonas quiere preguntar algo más, pero la señora Krüger "
                  "niega levemente con la cabeza."),
            ],
            saetze=[
                L("Wir [könnten] mit dem Auto nach Norwegen fahren.", falsch=["konnten", "könnt", "könntet"],
                  hinweis="Propuesta → Konjunktiv II: wir könnten (con Umlaut). konnten, sin Umlaut, es pasado.",
                  es="Podríamos ir en coche a Noruega.", gram=K2, neu=True),
                L("Sie [sollten] lieber im Juni fliegen.", falsch=["sollte", "solltest", "solltet"],
                  hinweis="Consejo amable → Konjunktiv II; Sie → sollten.",
                  es="Debería volar mejor en junio.", gram=K2, neu=True),
                S("ich | müsste | eigentlich | auch | sparen.",
                  "Eigentlich müsste ich auch sparen.",
                  es="En realidad yo también tendría que ahorrar.", gram=K2, neu=True),
                L("Du [müsstest] jetzt buchen.", falsch=["musstest", "müsste", "müssen"],
                  hinweis="du → müsstest: Konjunktiv II con Umlaut y la terminación -st.",
                  es="Tendrías que reservar ya.", gram=K2, neu=True),
                L("Später werden die Preise noch [steigen].", falsch=["steigt", "gestiegen", "stieg"],
                  hinweis="Futur I (predicción): werden + infinitivo al final.",
                  es="Más adelante los precios subirán todavía más.", gram=FUT, neu=False),
                L("Letzten Sommer [hatte] Carlos schon alles geplant.", falsch=["war", "ist", "wird"],
                  hinweis="planen hace el Perfekt con haben → Plusquamperfekt: hatte geplant.",
                  es="El verano pasado Carlos ya lo tenía todo planeado.", gram=PQP, neu=False),
            ],
        ),
        dict(
            titel="Mehmets Geschichte",
            absaetze=[
                P("Am Nachmittag werden die neuen Sensoren an der Linie 3 kalibriert. Carlos und Mehmet machen das zusammen. Während Carlos die Werte am Tablet "
                  "kontrolliert, prüft Mehmet die Kabel. Lange sprechen sie nicht.",
                  "Por la tarde se calibran los sensores nuevos de la línea 3. Carlos y Mehmet lo hacen juntos. Mientras Carlos controla los valores "
                  "en la tableta, Mehmet revisa los cables. Durante un buen rato no hablan."),
                P("Dann sagt Mehmet leise: „Ich habe eine Tochter. Sie heißt Elif und ist sieben. Sie ist zu früh auf die Welt gekommen, "
                  "und ihr Herz ist nicht stark. Sie muss oft ins Krankenhaus.“",
                  "Luego Mehmet dice en voz baja: —Tengo una hija. Se llama Elif y tiene siete años. Nació antes de tiempo "
                  "y su corazón no es fuerte. Tiene que ir al hospital a menudo."),
                P("Er macht eine Pause. „Vor sieben Jahren hatten wir eine Reise in die Türkei geplant. Wir hatten schon alles gebucht. "
                  "Dann ist Elif gekommen, zwei Monate zu früh. Seitdem Elif da ist, fahren wir nicht mehr in Urlaub. "
                  "Wir könnten schon fahren, aber wir haben Angst. Wir bleiben lieber in der Nähe ihrer Ärzte.“",
                  "Hace una pausa. —Hace siete años habíamos planeado un viaje a Turquía. Ya lo habíamos reservado todo. "
                  "Entonces llegó Elif, dos meses antes de tiempo. Desde que nació Elif, ya no nos vamos de vacaciones. "
                  "Podríamos ir, pero tenemos miedo. Preferimos quedarnos cerca de sus médicos."),
                P("Carlos weiß nicht, was er sagen soll. Jetzt versteht er vieles: Mehmets Schweigen, seine Ruhe, seine Sorgen. "
                  "„Das tut mir leid“, sagt er. „Du solltest das den anderen erzählen. Alle mögen dich.“ Mehmet schüttelt den Kopf. "
                  "„Noch nicht.“",
                  "Carlos no sabe qué decir. Ahora entiende muchas cosas: los silencios de Mehmet, su calma, sus preocupaciones. "
                  "—Lo siento —dice—. Deberías contárselo a los demás. Todos te aprecian. Mehmet niega con la cabeza. "
                  "—Todavía no."),
                P("Bis die Schicht zu Ende ist, sprechen die beiden nicht mehr viel. Aber es ist ein gutes Schweigen. "
                  "Auf dem Parkplatz sagt Mehmet nur: „Danke fürs Zuhören.“",
                  "Hasta que termina el turno, los dos ya no hablan mucho. Pero es un silencio bueno. "
                  "En el aparcamiento, Mehmet solo dice: —Gracias por escucharme."),
            ],
            saetze=[
                K("[Während] Carlos die Werte kontrolliert, prüft Mehmet die Kabel.", falsch=["seitdem", "bis", "bevor"],
                  warum="Las dos cosas pasan al mismo tiempo → während.",
                  es="Mientras Carlos controla los valores, Mehmet revisa los cables.", gram=TMP, neu=True),
                S("seitdem | Elif | da ist, | fährt Mehmet | nicht mehr weg.",
                  es="Desde que nació Elif, Mehmet ya no se va de viaje.", gram=TMP, neu=True),
                L("Wir [könnten] schon fahren, aber wir haben Angst.", falsch=["konnten", "könntet", "könnte"],
                  hinweis="Posibilidad que no se realiza → Konjunktiv II: wir könnten.",
                  es="Podríamos ir, pero tenemos miedo.", gram=K2, neu=True),
                L("Du [solltest] das den anderen erzählen.", falsch=["solltet", "sollten", "sollte"],
                  hinweis="Consejo → Konjunktiv II: du solltest.",
                  es="Deberías contárselo a los demás.", gram=K2, neu=True),
                L("Wir hatten schon alles [gebucht].", falsch=["buchen", "gebuchen", "buchten"],
                  hinweis="Plusquamperfekt: hatte + Partizip II (gebucht).",
                  es="Ya lo habíamos reservado todo.", gram=PQP, neu=False),
                S("Mehmet | hatte | eine Reise | in die Türkei | geplant.",
                  es="Mehmet había planeado un viaje a Turquía.", gram=PQP, neu=False),
            ],
        ),
        dict(
            titel="Ein Plan für August",
            absaetze=[
                P("Am Abend sitzt Carlos in seinem Zimmer bei Frau Haas. Draußen regnet es immer noch. Er öffnet den Laptop "
                  "und sucht Flüge nach Valencia. Während er sucht, ruft Lucía an.",
                  "Por la noche, Carlos está sentado en su habitación en casa de la señora Haas. Fuera sigue lloviendo. Abre el portátil "
                  "y busca vuelos a Valencia. Mientras busca, llama Lucía."),
                P("„Mama fragt jeden Tag, wann du kommst“, sagt sie. Carlos denkt an den September zurück. Als er nach Stuttgart ging, "
                  "hatte er seiner Mutter versprochen: Im Sommer komme ich nach Hause. „Am zehnten August“, sagt er. "
                  "„Versprochen: Ich werde da sein.“",
                  "—Mamá pregunta todos los días cuándo vienes —dice ella. Carlos recuerda septiembre. Cuando se fue a Stuttgart, "
                  "le había prometido a su madre: en verano vuelvo a casa. —El diez de agosto —dice—. "
                  "Prometido: estaré allí."),
                P("„Wir könnten zusammen ans Meer fahren, wie früher“, schlägt Lucía vor. „Und ich bringe Mama einen Kuchen aus Stuttgart mit“, "
                  "sagt Carlos. Lucía lacht. „Einen Kuchen im Flugzeug? Das solltest du dir noch überlegen.“",
                  "—Podríamos ir juntos a la playa, como antes —propone Lucía. —Y yo le llevo a mamá una tarta de Stuttgart "
                  "—dice Carlos. Lucía se ríe. —¿Una tarta en el avión? Eso deberías pensártelo."),
                P("Dann fragt sie nach Mehmet. Carlos hat ihr schon viel von ihm erzählt. „Er kann nicht weg“, sagt Carlos nur. "
                  "„Aber Elif wird größer, und irgendwann wird sie stärker sein. Dann werden sie bestimmt wieder fahren.“",
                  "Luego ella le pregunta por Mehmet. Carlos ya le ha contado mucho de él. —No puede irse —dice Carlos simplemente—. "
                  "Pero Elif se hace mayor y algún día será más fuerte. Entonces seguro que volverán a viajar."),
                P("Bis der Urlaub kommt, sind es noch fünf Monate. Carlos bucht den Flug, klappt den Laptop zu und hört dem Regen zu. "
                  "Zum ersten Mal stört er ihn nicht.",
                  "Para las vacaciones faltan todavía cinco meses. Carlos reserva el vuelo, cierra el portátil y escucha la lluvia. "
                  "Por primera vez no le molesta."),
            ],
            saetze=[
                K("[Bis] der Urlaub kommt, sind es noch fünf Monate.", falsch=["seitdem", "während", "nachdem"],
                  warum="Marca el final de un periodo → bis (hasta que), con indicativo.",
                  es="Faltan cinco meses para las vacaciones.", gram=TMP, neu=True),
                L("Während Carlos Flüge [sucht], ruft Lucía an.", falsch=["suchen", "suchte", "gesucht"],
                  hinweis="während manda el verbo al final; las dos cosas pasan ahora → sucht.",
                  es="Mientras Carlos busca vuelos, llama Lucía.", gram=TMP, neu=True),
                L("Das [solltest] du dir noch überlegen.", falsch=["solltet", "sollte", "sollten"],
                  hinweis="Consejo a du → solltest.",
                  es="Eso deberías pensártelo.", gram=K2, neu=True),
                S("im Sommer | könnte | Carlos | mit Lucía | ans Meer fahren.",
                  "Carlos könnte im Sommer mit Lucía ans Meer fahren.",
                  es="En verano Carlos podría ir a la playa con Lucía.", gram=K2, neu=True),
                L("Carlos [hatte] seiner Mutter etwas versprochen.", falsch=["war", "ist", "wird"],
                  hinweis="versprechen hace el Perfekt con haben → hatte versprochen.",
                  es="Carlos le había prometido algo a su madre.", gram=PQP, neu=False),
                L("Versprochen: Ich [werde] da sein.", falsch=["wird", "werden", "bin"],
                  hinweis="Promesa → Futur I: ich werde + infinitivo al final.",
                  es="Prometido: estaré allí.", gram=FUT, neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Wir [könnten] am Wochenende ins Kino gehen.", falsch=["konnten", "könnt", "könnte"],
          hinweis="Propuesta → wir könnten (Konjunktiv II con Umlaut).",
          es="Podríamos ir al cine el fin de semana.", gram=K2, neu=True),
        K("Carlos liest, [bis] der Regen aufhört.", falsch=["seitdem", "während", "nachdem"],
          warum="Lee hasta el momento en que deja de llover → bis.",
          es="Carlos lee hasta que deja de llover.", gram=TMP, neu=True),
        S("seitdem | Carlos | in Stuttgart wohnt, | lernt er | jeden Tag Deutsch.",
          es="Desde que vive en Stuttgart, Carlos aprende alemán cada día.", gram=TMP, neu=True),
        L("Ihr [solltet] eine Regenjacke mitnehmen.", falsch=["solltest", "sollten", "sollte"],
          hinweis="Consejo a ihr → solltet.",
          es="Deberíais llevaros un chubasquero.", gram=K2, neu=True),
        L("Jonas [wird] im Juli bestimmt nach Norwegen fahren.", falsch=["werden", "wirst", "ist"],
          hinweis="Predicción → Futur I; Jonas = er → wird.",
          es="Seguro que Jonas irá a Noruega en julio.", gram=FUT, neu=False),
        S("im Sommer | wird | Carlos | seine Familie | besuchen.",
          "Carlos wird im Sommer seine Familie besuchen.",
          es="En verano Carlos visitará a su familia.", gram=FUT, neu=False),
        L("Nachdem Carlos den Flug gebucht [hatte], klappte er den Laptop zu.", falsch=["hat", "habe", "war"],
          hinweis="La principal está en Präteritum (klappte zu) → nachdem + Plusquamperfekt: hatte gebucht.",
          es="Después de reservar el vuelo, Carlos cerró el portátil.", gram=PQP, neu=False),
        L("Der Zug [war] schon abgefahren.", falsch=["hatte", "hat", "wurde"],
          hinweis="abfahren hace el Perfekt con sein → Plusquamperfekt con war.",
          es="El tren ya había salido.", gram=PQP, neu=False),
        # Drei Bedeutungen von werden (nachträglich angehängt, IDs nicht verschieben)
        L("„Meine Mutter wird sechzig.“ – Typ: [Vollverb].", falsch=["Futur", "Passiv", "Perfekt"],
          hinweis="Al final no hay otro verbo, solo un número → werden es el verbo principal (aquí: cumplir años).",
          es="«Mi madre cumple sesenta»: ¿qué werden es?", gram=WER, neu=True),
        L("„Niemand wird seinen Arbeitsplatz verlieren.“ – Typ: [Futur].", falsch=["Vollverb", "Passiv", "Perfekt"],
          hinweis="Al final hay un infinitivo (verlieren) → Futur I. Es una promesa de Herr Brenner (Kap. 3).",
          es="«Nadie va a perder su puesto de trabajo»: ¿qué werden es?", gram=WER, neu=True),
        L("„Der Sensor wird ausgetauscht.“ – Typ: [Passiv].", falsch=["Vollverb", "Futur", "Perfekt"],
          hinweis="Al final hay un Partizip II (ausgetauscht) → Passiv (Kap. 5).",
          es="«Se cambia el sensor»: ¿qué werden es?", gram=WER, neu=True),
        L("„Die Software wird bis Februar angepasst.“ – Typ: [Passiv].", falsch=["Vollverb", "Futur", "Perfekt"],
          hinweis="Aunque habla del futuro (bis Februar), al final hay un Partizip II (angepasst) → Passiv (Kap. 6).",
          es="«El software se adaptará para febrero»: ¿qué werden es?", gram=WER, neu=True),
    ],
    wortschatz=[
        W("der", "Regen", "", "lluvia", "Draußen regnet es immer noch. Carlos hört dem Regen zu."),
        W("die", "Straßenbahn", "Straßenbahnen", "tranvía", "Carlos fährt mit der Straßenbahn."),
        W("die", "Stimmung", "Stimmungen", "ambiente, estado de ánimo", "In der Werkstatt ist die Stimmung schlecht."),
        W("die", "Laune", "Launen", "humor (gute/schlechte Laune)", "Frau Krüger hat sonst immer gute Laune."),
        W("", "Lust haben auf (+ Akk.)", "", "tener ganas de", "Ich habe auf gar nichts mehr Lust."),
        W("", "eintragen", "", "apuntar, inscribir", "Bis Ende März muss jeder seine Wünsche eintragen."),
        W("die", "Hütte", "Hütten", "cabaña", "Wir könnten dort in kleinen Hütten schlafen."),
        W("", "mieten", "", "alquilar", "Wir könnten fliegen und ein Auto mieten."),
        W("", "buchen", "", "reservar", "Du müsstest jetzt buchen."),
        W("", "sparen", "", "ahorrar", "Ich müsste eigentlich auch sparen."),
        W("die", "Bremse", "Bremsen", "freno", "Das Fahrrad von Frau Haas braucht neue Bremsen."),
        W("", "nirgendwohin", "", "a ninguna parte", "„Nirgendwohin“, sagt Mehmet."),
        W("", "auf die Welt kommen", "", "nacer", "Sie ist zu früh auf die Welt gekommen."),
        W("die", "Sorge", "Sorgen", "preocupación", "Jetzt versteht er Mehmets Sorgen."),
        W("", "sich etwas überlegen", "", "pensarse algo", "Das solltest du dir noch überlegen."),
    ],
)
