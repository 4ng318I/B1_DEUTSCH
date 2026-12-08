"""Kapitel 1 – Ankunft. Neu: Deklination (Nom/Akk/Dat), Perfekt. Wiederholung: Grundlagen des Satzbaus."""
from bausteine import S, L, K, P, W

KAS = ["k-kasus"]
PERF = ["k-perfekt"]

KAPITEL = dict(
    id="kap01", nr=1, titel="Ankunft", es="Llegada", zeit="September", emoji="🧳",
    wiederholung=["g-verb2", "g-klammer", "g-konn0"],
    regeln=[
        dict(
            id="k-kasus",
            titel="Nominativ, Akkusativ, Dativ: die Artikel",
            muster=("            mask.          fem.           neutro         plural\n"
                    "Nom. wer?   der / ein      die / eine     das / ein      die\n"
                    "Akk. wen?   den / einen    die / eine     das / ein      die\n"
                    "Dat. wem?   dem / einem    der / einer    dem / einem    den (+n)\n"
                    "Pronombres: er → ihn → ihm · sie → sie → ihr · Sie → Sie → Ihnen"),
            erklaerung_es=(
                "El alemán marca la función de cada sustantivo en el artículo. "
                "Nominativ = sujeto (¿quién?): «Die Vermieterin wartet». "
                "Akkusativ = complemento directo (¿qué?, ¿a quién?): «Ariel trägt den Koffer». "
                "En Akkusativ solo cambia el masculino: der → den, ein → einen. "
                "Dativ = la persona que recibe algo (¿a quién?): con geben, zeigen, schreiben, schicken o leihen "
                "la persona va en Dativ y la cosa en Akkusativ: «Sie gibt ihm den Schlüssel». "
                "Además, mit, bei, nach, von, zu, aus y seit siempre llevan Dativ: mit dem Zug, von meinem Sohn. "
                "Los posesivos (mein, sein, ihr…) llevan las mismas terminaciones que ein: seiner Schwester, seinen Rucksack."),
            beispiele=[
                "Sie nimmt die Sporttasche, und Ariel trägt den Koffer zum Auto.",
                "Frau Haas zeigt ihm die Küche und das Bad.",
                "Im Keller steht das Fahrrad von meinem Sohn.",
                "Ariel bezahlt mit der Karte und packt alles in seinen Rucksack.",
                "Zu Hause schreibt Ariel seiner neuen Chefin eine kurze Nachricht.",
            ],
            fehler=[
                dict(falsch="Ariel trägt der Koffer zum Auto.", richtig="Ariel trägt den Koffer zum Auto.",
                     warum="El maletín es el complemento directo y es masculino: der → den."),
                dict(falsch="Er fährt mit das Fahrrad.", richtig="Er fährt mit dem Fahrrad.",
                     warum="mit siempre lleva Dativ: das Fahrrad → dem Fahrrad."),
                dict(falsch="Frau Haas zeigt ihn die Küche.", richtig="Frau Haas zeigt ihm die Küche.",
                     warum="A quien se le enseña algo va en Dativ: ihm, no ihn."),
            ],
        ),
        dict(
            id="k-perfekt",
            titel="Perfekt: haben oder sein + Partizip II",
            muster=("Posición 2: haben / sein … final: Partizip II\n"
                    "Ich BIN heute Morgen um fünf Uhr AUFGESTANDEN.\n"
                    "regular:     ge- … -t     warten → gewartet, kochen → gekocht\n"
                    "irregular:   ge- … -en    finden → gefunden, fliegen → geflogen\n"
                    "separable:   an-ge-kommen, ein-ge-kauft\n"
                    "sin ge-:     be-/ver-/er-… (bekommen, vergessen) y -ieren (telefoniert, ausprobiert)"),
            erklaerung_es=(
                "El Perfekt es el pasado normal cuando hablamos o escribimos mensajes y correos. "
                "Se forma con haben o sein en posición 2 y el Partizip II al final de la frase. "
                "La mayoría de los verbos usan haben. Usan sein los verbos de movimiento de un lugar a otro "
                "(fahren, fliegen, gehen, kommen) y de cambio de estado (aufstehen, ankommen), además de sein y bleiben. "
                "En los verbos separables el ge- va en medio: ein-ge-kauft. "
                "Los verbos con prefijo no separable (be-, ver-, er-, ent-…) y los terminados en -ieren no llevan ge-."),
            beispiele=[
                "Ich bin heute Morgen um fünf Uhr aufgestanden.",
                "Dann bin ich von Valencia nach Stuttgart geflogen.",
                "Am Hauptbahnhof habe ich fast eine Stunde gewartet.",
                "Ich habe den richtigen Bahnsteig nicht gefunden.",
                "Gestern habe ich im Supermarkt eingekauft.",
            ],
            fehler=[
                dict(falsch="Ich habe nach Stuttgart geflogen.", richtig="Ich bin nach Stuttgart geflogen.",
                     warum="fliegen es un desplazamiento de un lugar a otro: Perfekt con sein."),
                dict(falsch="Ich habe im Supermarkt geeinkauft.", richtig="Ich habe im Supermarkt eingekauft.",
                     warum="Verbo separable: el ge- va entre el prefijo y la raíz."),
                dict(falsch="Ich habe gefunden den Bahnsteig nicht.", richtig="Ich habe den Bahnsteig nicht gefunden.",
                     warum="En la oración principal el participio va al final. (En una subordinada, detrás aún va el auxiliar: …, weil ich ihn nicht gefunden habe.)"),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Am Bahnhof",
            absaetze=[
                P("Es ist Freitagabend, kurz nach acht. Der Regionalzug hält in einer kleinen Stadt bei Stuttgart. "
                  "Ariel Martínez steigt mit einem großen Koffer und einer Sporttasche aus. Auf dem Bahnsteig ist es schon kühl.",
                  "Es viernes por la noche, poco después de las ocho. El tren regional para en una pequeña ciudad cerca de Stuttgart. "
                  "Ariel Martínez se baja con una maleta grande y una bolsa de deporte. En el andén ya hace fresco."),
                P("Vor dem Bahnhof wartet eine ältere Frau mit Brille. Sie hält ein Schild in der Hand: „Herr Martínez“. "
                  "Das ist Frau Haas, die Vermieterin.",
                  "Delante de la estación espera una señora mayor con gafas. Lleva un cartel en la mano: «Sr. Martínez». "
                  "Es la señora Haas, la casera."),
                P("„Guten Abend, Herr Martínez! Willkommen in Deutschland. Wie war die Reise?“",
                  "—¡Buenas noches, señor Martínez! Bienvenido a Alemania. ¿Qué tal el viaje?"),
                P("„Lang, aber gut. Ich bin heute Morgen um fünf Uhr aufgestanden. Dann bin ich von Valencia nach Stuttgart geflogen.“",
                  "—Largo, pero bien. Esta mañana me he levantado a las cinco. Luego he volado de Valencia a Stuttgart."),
                P("„Und vom Flughafen sind Sie mit dem Zug gekommen?“",
                  "—¿Y desde el aeropuerto ha venido en tren?"),
                P("„Ja, zuerst mit der S-Bahn, dann mit dem Regionalzug. Am Hauptbahnhof habe ich fast eine Stunde gewartet. "
                  "Ich habe den richtigen Bahnsteig nicht gefunden.“",
                  "—Sí, primero en el tren de cercanías y después en el regional. En la estación central he esperado casi una hora. "
                  "No he encontrado el andén correcto."),
                P("Frau Haas lacht. „Das passiert vielen Leuten. Der Bahnhof in Stuttgart ist sehr groß.“",
                  "La señora Haas se ríe. —Eso le pasa a mucha gente. La estación de Stuttgart es muy grande."),
                P("Sie nimmt die Sporttasche, und Ariel trägt den Koffer zum Auto. Die Fahrt dauert nur fünf Minuten.",
                  "Ella coge la bolsa de deporte y Ariel lleva la maleta al coche. El trayecto dura solo cinco minutos."),
                P("Im Auto fragt Frau Haas: „Haben Sie heute schon etwas gegessen?“ – „Ja, ich habe am Flughafen ein Sandwich "
                  "gekauft. Aber jetzt habe ich wieder Hunger.“ – „Kein Problem. Ich habe Ihnen Brot und Käse in den Kühlschrank gestellt.“",
                  "En el coche, la señora Haas pregunta: —¿Ha comido algo hoy? —Sí, me he comprado un sándwich en el aeropuerto. "
                  "Pero ahora vuelvo a tener hambre. —No pasa nada. Le he dejado pan y queso en la nevera."),
            ],
            saetze=[
                L("Ariel [ist] um fünf Uhr aufgestanden.", falsch=["hat", "sind", "habe"],
                  hinweis="aufstehen es un cambio de estado → Perfekt con sein: ist aufgestanden.",
                  es="Ariel se ha levantado a las cinco.", gram=PERF, neu=True),
                L("Er ist von Valencia nach Stuttgart [geflogen].", falsch=["gefliegt", "geflogt", "fliegen"],
                  hinweis="fliegen es irregular: geflogen. Va con sein porque es un desplazamiento.",
                  es="Ha volado de Valencia a Stuttgart.", gram=PERF, neu=True),
                S("am Hauptbahnhof | hat | Ariel | fast eine Stunde | gewartet.",
                  "Ariel hat am Hauptbahnhof fast eine Stunde gewartet.",
                  es="En la estación central, Ariel ha esperado casi una hora.", gram=PERF, neu=True),
                L("Ariel trägt [den] Koffer zum Auto.", falsch=["der", "dem", "des"],
                  hinweis="der Koffer es lo que lleva (complemento directo) → Akkusativ masculino: den Koffer.",
                  es="Ariel lleva la maleta al coche.", gram=KAS, neu=True),
                S("vor dem Bahnhof | wartet | Frau Haas.", "Frau Haas wartet vor dem Bahnhof.",
                  es="Delante de la estación espera la señora Haas.", gram=["g-verb2"], neu=False),
                K("Die Reise war lang, [aber] gut.", falsch=["denn", "oder", "sondern"],
                  warum="Dos ideas que contrastan → aber. sondern solo va después de una negación.",
                  es="El viaje ha sido largo, pero bien.", gram=["g-konn0"], neu=False),
            ],
        ),
        dict(
            titel="Das Zimmer",
            absaetze=[
                P("Das Haus von Frau Haas ist alt, aber sehr gepflegt. Das Zimmer von Ariel liegt im ersten Stock. "
                  "Es ist klein, aber hell, und es hat einen Balkon. Frau Haas zeigt ihm die Küche und das Bad.",
                  "La casa de la señora Haas es antigua, pero está muy cuidada. La habitación de Ariel está en el primer piso. "
                  "Es pequeña pero luminosa, y tiene balcón. La señora Haas le enseña la cocina y el baño."),
                P("„Die Küche teilen Sie mit Herrn Novak. Er ist Student und wohnt im Zimmer nebenan. "
                  "Und hier hinten stehen die Mülltonnen: Papier, Plastik, Bio und Restmüll.“",
                  "—La cocina la comparte con el señor Novak. Es estudiante y vive en la habitación de al lado. "
                  "Y aquí detrás están los cubos de basura: papel, plástico, orgánico y resto."),
                P("„Vier Tonnen? Das muss ich erst lernen“, sagt Ariel.",
                  "—¿Cuatro cubos? Eso tengo que aprenderlo primero —dice Ariel."),
                P("„Das lernen Sie schnell.“ Dann gibt sie ihm zwei Schlüssel. "
                  "„Der große Schlüssel ist für die Haustür, der kleine für Ihr Zimmer.“",
                  "—Lo aprenderá rápido. —Luego le da dos llaves—. La grande es para la puerta de la calle; la pequeña, para su habitación."),
                P("„Danke. Und wie komme ich am Montag zur Firma? Ich habe noch kein Auto.“",
                  "—Gracias. ¿Y cómo llego el lunes a la empresa? Todavía no tengo coche."),
                P("„Zu Brenner Technik? Das ist nicht weit. Im Keller steht das Fahrrad von meinem Sohn. "
                  "Er wohnt jetzt in Hamburg. Ich leihe es Ihnen gern.“",
                  "—¿A Brenner Technik? No está lejos. En el sótano está la bicicleta de mi hijo. "
                  "Ahora vive en Hamburgo. Se la presto con mucho gusto."),
                P("„Vielen Dank! Das ist sehr nett von Ihnen.“",
                  "—¡Muchas gracias! Es usted muy amable."),
                P("Am Abend ruft Ariel seine Schwester Lucía an. „Ich bin gut angekommen. Das Zimmer ist schön, "
                  "und die Vermieterin hat mir sogar ein Fahrrad geliehen.“",
                  "Por la noche, Ariel llama a su hermana Lucía. —He llegado bien. La habitación es bonita, "
                  "y la casera hasta me ha prestado una bicicleta."),
            ],
            saetze=[
                L("Frau Haas zeigt [ihm] die Küche.", falsch=["ihn", "er", "sein"],
                  hinweis="zeigen: a quién (Dativ) + qué (Akkusativ). er → ihm en Dativ.",
                  es="La señora Haas le enseña la cocina.", gram=KAS, neu=True),
                L("Im Keller steht das Fahrrad von [ihrem] Sohn.", falsch=["ihren", "ihr", "ihre"],
                  hinweis="von siempre lleva Dativ; der Sohn → von ihrem Sohn.",
                  es="En el sótano está la bicicleta de su hijo.", gram=KAS, neu=True),
                L("Der kleine Schlüssel ist für [das] Zimmer.", falsch=["dem", "der", "den"],
                  hinweis="für siempre lleva Akkusativ; das Zimmer es neutro y no cambia: für das Zimmer.",
                  es="La llave pequeña es para la habitación.", gram=KAS, neu=True),
                L("Die Vermieterin hat ihm ein Fahrrad [geliehen].", falsch=["geleiht", "geliehet", "leiht"],
                  hinweis="leihen es irregular: geliehen.",
                  es="La casera le ha prestado una bicicleta.", gram=PERF, neu=True),
                S("am Abend | ruft | Ariel | seine Schwester | an.",
                  "Ariel ruft am Abend seine Schwester an.", "Ariel ruft seine Schwester am Abend an.",
                  es="Por la noche, Ariel llama a su hermana.", gram=["g-klammer"], neu=False),
                S("das | muss | Ariel | erst | lernen.", "Ariel muss das erst lernen.",
                  es="Eso Ariel tiene que aprenderlo primero.", gram=["g-klammer"], neu=False),
            ],
        ),
        dict(
            titel="Im Supermarkt",
            absaetze=[
                P("Am Samstagmorgen fährt Ariel mit dem Fahrrad in die Stadt. Er braucht Brot, Milch, Käse und Kaffee. "
                  "Der Supermarkt ist groß und voll. Ariel sucht lange den Kaffee, aber er findet ihn nicht. "
                  "Am Ende fragt er einen jungen Mann im roten Fußballtrikot.",
                  "El sábado por la mañana, Ariel va en bici al centro. Necesita pan, leche, queso y café. "
                  "El supermercado es grande y está lleno. Ariel busca el café mucho rato, pero no lo encuentra. "
                  "Al final le pregunta a un chico con una camiseta de fútbol roja."),
                P("„Entschuldigung, wo finde ich den Kaffee?“",
                  "—Perdona, ¿dónde encuentro el café?"),
                P("„Gang sieben, ganz hinten links“, sagt der junge Mann. „Bist du neu hier?“",
                  "—Pasillo siete, al fondo a la izquierda —dice el chico—. ¿Eres nuevo por aquí?"),
                P("„Ja, ich bin gestern angekommen. Ich komme aus Spanien.“",
                  "—Sí, llegué ayer. Soy de España."),
                P("„Cool! Dann viel Glück hier!“ Er lächelt und geht weiter.",
                  "—¡Genial! ¡Pues mucha suerte! —Sonríe y sigue su camino."),
                P("An der Kasse sagt die Kassiererin etwas. Ariel versteht es nicht. „Wie bitte?“ – "
                  "„Haben Sie eine Kundenkarte?“, wiederholt sie langsam. „Nein, leider nicht.“ "
                  "Ariel bezahlt mit der Karte und packt alles in seinen Rucksack.",
                  "En la caja, la cajera dice algo. Ariel no lo entiende. —¿Perdón? —¿Tiene tarjeta de cliente? "
                  "—repite ella despacio. —No, lo siento. Ariel paga con tarjeta y lo mete todo en la mochila."),
                P("Am Ausgang steht ein Automat für leere Flaschen. Eine Frau steckt eine Flasche nach der anderen hinein. "
                  "Ariel schaut neugierig zu. „Das ist Pfand“, erklärt sie ihm freundlich. "
                  "„Für diese Flaschen bekommen Sie Geld zurück.“",
                  "En la salida hay una máquina para botellas vacías. Una mujer mete una botella tras otra. "
                  "Ariel mira con curiosidad. —Es el depósito —le explica ella amablemente—. "
                  "Por estas botellas le devuelven dinero."),
                P("Danach geht er durch die Altstadt. Die Häuser sind alt und bunt. Auf dem Marktplatz sitzen viele Leute "
                  "in der Sonne und trinken Kaffee. Ariel kauft sich ein Eis und schickt Lucía ein Foto vom Marktplatz.",
                  "Después pasea por el casco antiguo. Las casas son antiguas y de colores. En la plaza del mercado hay mucha gente "
                  "sentada al sol tomando café. Ariel se compra un helado y le manda a Lucía una foto de la plaza."),
            ],
            saetze=[
                L("Ariel fragt einen jungen Mann nach [dem] Kaffee.", falsch=["den", "der", "das"],
                  hinweis="fragen nach siempre con Dativ; der Kaffee → nach dem Kaffee.",
                  es="Ariel le pregunta a un chico por el café.", gram=KAS, neu=True),
                L("Er sucht den Kaffee, aber er findet [ihn] nicht.", falsch=["ihm", "er", "sein"],
                  hinweis="der Kaffee como complemento directo → pronombre en Akkusativ: ihn.",
                  es="Busca el café, pero no lo encuentra.", gram=KAS, neu=True),
                L("Er packt alles in [den] Rucksack.", falsch=["dem", "der", "des"],
                  hinweis="¿Adónde? → in + Akkusativ; der Rucksack → in den Rucksack.",
                  es="Lo mete todo en la mochila.", gram=KAS, neu=True),
                L("Ich bin gestern [angekommen].", falsch=["angekommt", "geankommen", "ankommen"],
                  hinweis="ankommen es separable e irregular: an-ge-kommen.",
                  es="Llegué ayer.", gram=PERF, neu=True),
                S("am Samstagmorgen | fährt | Ariel | in die Stadt.", "Ariel fährt am Samstagmorgen in die Stadt.",
                  es="El sábado por la mañana, Ariel va al centro.", gram=["g-verb2"], neu=False),
                K("Ariel bezahlt nicht bar, [sondern] mit der Karte.", falsch=["aber", "denn", "oder"],
                  warum="Después de una negación (nicht bar) se corrige con sondern.",
                  es="Ariel no paga en efectivo, sino con tarjeta.", gram=["g-konn0"], neu=False),
            ],
        ),
        dict(
            titel="Der Weg zur Firma",
            absaetze=[
                P("Am Sonntag will Ariel den Weg zur Firma ausprobieren. Er fährt mit dem Fahrrad durch den Park und dann "
                  "eine lange Straße entlang. Nach zehn Minuten sieht er das Schild: Brenner Technik. Die Firma liegt im "
                  "Gewerbegebiet am Stadtrand. Das Bürogebäude ist modern, und dahinter steht eine große Halle. Heute ist alles ruhig.",
                  "El domingo, Ariel quiere probar el camino a la empresa. Va en bici por el parque y luego a lo largo de una "
                  "calle larga. A los diez minutos ve el letrero: Brenner Technik. La empresa está en el polígono industrial, "
                  "a las afueras. El edificio de oficinas es moderno y detrás hay una nave grande. Hoy está todo tranquilo."),
                P("Zu Hause schreibt Ariel seiner neuen Chefin eine kurze Nachricht: „Guten Tag, Frau Krüger, ich bin gut "
                  "angekommen und freue mich auf Montag. Viele Grüße, Ariel Martínez.“ Schon nach zehn Minuten antwortet sie: "
                  "„Herzlich willkommen! Wir sehen uns um sieben Uhr am Empfang.“",
                  "En casa, Ariel le escribe un mensaje corto a su nueva jefa: «Buenos días, señora Krüger: he llegado bien "
                  "y tengo ganas de que llegue el lunes. Saludos, Ariel Martínez». A los diez minutos ella contesta: "
                  "«¡Bienvenido! Nos vemos a las siete en la recepción»."),
                P("Am Abend schreibt er Lucía eine E-Mail:",
                  "Por la noche le escribe a Lucía un correo:"),
                P("„Liebe Lucía, die ersten Tage sind vorbei! Gestern habe ich im Supermarkt eingekauft. Dort habe ich auch "
                  "einen netten jungen Mann im Fußballtrikot getroffen. Heute bin ich zur Firma gefahren. Sie ist nicht sehr groß, "
                  "aber modern. Und Frau Haas hat mir heute Mittag eine Suppe gekocht! Morgen beginnt die Arbeit. "
                  "Ich bin ein bisschen nervös, aber ich freue mich auch. Liebe Grüße, dein Ariel“",
                  "«Querida Lucía: ¡ya han pasado los primeros días! Ayer hice la compra en el supermercado. Allí también conocí "
                  "a un chico muy majo con una camiseta de fútbol. Hoy he ido a la empresa. No es muy grande, pero es moderna. "
                  "¡Y la señora Haas me ha hecho una sopa al mediodía! Mañana empieza el trabajo. Estoy un poco nervioso, "
                  "pero también tengo ganas. Un abrazo, Ariel»"),
            ],
            saetze=[
                L("Ariel schreibt [seiner] Chefin eine Nachricht.", falsch=["seine", "seinen", "seinem"],
                  hinweis="A quien se le escribe va en Dativ; die Chefin (fem.) → seiner Chefin.",
                  es="Ariel le escribe un mensaje a su jefa.", gram=KAS, neu=True),
                L("Frau Haas hat ihm eine Suppe [gekocht].", falsch=["gekochen", "gekochtet", "kocht"],
                  hinweis="kochen es regular: ge- + koch + -t → gekocht.",
                  es="La señora Haas le ha hecho una sopa.", gram=PERF, neu=True),
                L("Heute [bin] ich zur Firma gefahren.", falsch=["habe", "hat", "ist"],
                  hinweis="fahren (de un lugar a otro) → sein; con ich: bin.",
                  es="Hoy he ido a la empresa.", gram=PERF, neu=True),
                S("dort | habe | ich | einen netten Mann | getroffen.", "Ich habe dort einen netten Mann getroffen.",
                  es="Allí he conocido a un chico majo.", gram=PERF, neu=True),
                S("nach zehn Minuten | sieht | Ariel | das Schild.", "Ariel sieht nach zehn Minuten das Schild.",
                  es="A los diez minutos, Ariel ve el letrero.", gram=["g-verb2"], neu=False),
                K("Ariel geht früh ins Bett, [denn] morgen beginnt die Arbeit.", falsch=["weil", "deshalb", "oder"],
                  warum="denn da la causa y no cambia el orden: detrás viene sujeto + verbo o, como aquí, morgen + verbo. "
                        "Con weil el verbo iría al final; con deshalb, justo detrás.",
                  es="Ariel se acuesta pronto, porque mañana empieza el trabajo.", gram=["g-konn0"], neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Er dankt [der] Vermieterin für das Fahrrad.", falsch=["die", "den", "dem"],
          hinweis="danken lleva Dativ; die Vermieterin → der Vermieterin.",
          es="Le da las gracias a la casera por la bicicleta.", gram=KAS, neu=True),
        L("Ariel schickt seiner Schwester [ein] Foto.", falsch=["einen", "einem", "eine"],
          hinweis="das Foto (neutro) es el complemento directo → Akkusativ: ein Foto.",
          es="Ariel le manda una foto a su hermana.", gram=KAS, neu=True),
        L("Ariel hat den richtigen Bahnsteig nicht [gefunden].", falsch=["gefindet", "gefandt", "findet"],
          hinweis="finden es irregular: gefunden.",
          es="Ariel no ha encontrado el andén correcto.", gram=PERF, neu=True),
        S("am Sonntag | ist | Ariel | zur Firma | gefahren.", "Ariel ist am Sonntag zur Firma gefahren.",
          es="El domingo, Ariel ha ido en bici a la empresa.", gram=PERF, neu=True),
        S("morgen | fängt | die Arbeit | an.", "Die Arbeit fängt morgen an.",
          es="Mañana empieza el trabajo.", gram=["g-klammer"], neu=False),
        S("wie | komme | ich | am Montag | zur Firma?",
          es="¿Cómo llego el lunes a la empresa?", gram=["g-verb2"], neu=False),
        K("Das Zimmer ist klein, [aber] hell.", falsch=["denn", "oder", "sondern"],
          warum="Dos ideas que contrastan (pequeña ↔ luminosa) → aber.",
          es="La habitación es pequeña, pero luminosa.", gram=["g-konn0"], neu=False),
        S("am Montag | möchte | Ariel | pünktlich | sein.", "Ariel möchte am Montag pünktlich sein.",
          es="El lunes, Ariel quiere ser puntual.", gram=["g-klammer"], neu=False),
    ],
    wortschatz=[
        W("der", "Bahnsteig", "Bahnsteige", "andén", "Ich habe den richtigen Bahnsteig nicht gefunden."),
        W("die", "Vermieterin", "Vermieterinnen", "casera, arrendadora", "Das ist Frau Haas, die Vermieterin."),
        W("der", "Koffer", "Koffer", "maleta", "Ariel trägt den Koffer zum Auto."),
        W("die", "Reise", "Reisen", "viaje", "Wie war die Reise?"),
        W("", "aufstehen", "", "levantarse", "Ich bin heute Morgen um fünf Uhr aufgestanden."),
        W("", "ankommen", "", "llegar", "Ich bin gut angekommen."),
        W("der", "Schlüssel", "Schlüssel", "llave", "Dann gibt sie ihm zwei Schlüssel."),
        W("die", "Mülltonne", "Mülltonnen", "cubo de basura", "Hier hinten stehen die Mülltonnen."),
        W("der", "Keller", "Keller", "sótano", "Im Keller steht das Fahrrad von meinem Sohn."),
        W("", "leihen", "", "prestar", "Ich leihe es Ihnen gern."),
        W("die", "Kasse", "Kassen", "caja (de la tienda)", "An der Kasse sagt die Kassiererin etwas."),
        W("", "bezahlen", "", "pagar", "Ariel bezahlt mit der Karte."),
        W("das", "Gewerbegebiet", "Gewerbegebiete", "polígono industrial", "Die Firma liegt im Gewerbegebiet am Stadtrand."),
        W("der", "Empfang", "", "recepción", "Wir sehen uns um sieben Uhr am Empfang."),
        W("", "sich freuen auf + Akk.", "", "tener ganas de, alegrarse por (algo futuro)", "Ich freue mich auf Montag."),
    ],
)
