"""Kapitel 13 – Ordnung im Lager. Zweites Jahr, Oktober. Neu: Präteritum (Bericht, Erzählung; Perfekt beim
Sprechen), Wechselpräpositionen (wo? Dativ / wohin? Akkusativ; stellen/stehen, legen/liegen, hängen, setzen/sitzen).
Wiederholung: Kasus, Perfekt, Adjektive, deshalb, Futur, Genitiv, Passiv, wegen, Plusquamperfekt, nachdem,
Relativsatz im Dativ, Konjunktiv II der Modalverben, temporale Konnektoren, werden, je … desto."""
from bausteine import S, L, K, P, W

PR = ["k-praeteritum", "g-praeteritum"]
WE = ["k-wechsel", "g-wechsel"]

KAPITEL = dict(
    id="kap13", nr=13, titel="Ordnung im Lager", es="Orden en el almacén", zeit="Oktober", emoji="📦",
    wiederholung=["k-kasus", "k-perfekt", "k-adjektiv", "k-deshalb-da", "k-futur", "k-genitiv", "k-passiv",
                  "k-wegen-trotz", "k-plusquam", "k-bevor-nachdem", "k-relativ-dativ", "k-konj2-modal",
                  "k-temporal", "k-werden", "k-je-desto"],
    regeln=[
        dict(
            id="k-praeteritum",
            titel="Präteritum: erzählen und berichten",
            muster=("regular:    prüfen → ich prüfte · wir prüften        (raíz + -te)\n"
                    "irregular:  bleiben → blieb · gehen → ging · finden → fand · helfen → half\n"
                    "sein → war · haben → hatte · können → konnte · müssen → musste\n"
                    "hablando:            Ich habe die Sicherungen geprüft.   (Perfekt)\n"
                    "escrito / narrado:   Zuerst prüfte ich die Sicherungen.  (Präteritum)"),
            erklaerung_es=(
                "El Präteritum es el pasado de los textos escritos: informes, noticias, cuentos y novelas. "
                "Al hablar se usa casi siempre el Perfekt («Ich bin zum Schaltschrank gegangen»), pero en un informe se "
                "escribe en Präteritum («Ich ging sofort zum Schaltschrank»). Los dos cuentan lo mismo. "
                "Verbos regulares: raíz + -te (ich prüfte, wir räumten auf). Los irregulares cambian la vocal y hay que "
                "aprenderlos: blieb, ging, fand, half, roch. En ich y er/sie/es no llevan terminación: ich ging, er ging. "
                "Ojo: sein, haben y los modales se usan en Präteritum también al hablar: «Ich war allein», «Ich hatte keine "
                "Hilfe», «Ich konnte nichts machen». No confundas konnte (pude) con könnte (podría). "
                "El prefijo separable va al final, como en presente: «Ich schaltete die Linie aus». "
                "En una carta o un mensaje personal se cuenta en Perfekt, como al hablar: «Am Mittwoch haben wir alles aufgeräumt». "
                "Regla general en Nachschlagen: «Präteritum: war, hatte und die Modalverben»."),
            beispiele=[
                "Am Freitag um zwanzig vor zehn blieb die Linie 2 plötzlich stehen.",
                "Zuerst prüfte ich die Sicherungen.",
                "Leider konnte ich kein Ersatzteil finden.",
                "Wenn wir sprechen, benutzen wir meistens das Perfekt.",
                "Ich ging sofort zum Schaltschrank.",
            ],
            fehler=[
                dict(falsch="Die Linie bleibte plötzlich stehen.", richtig="Die Linie blieb plötzlich stehen.",
                     warum="bleiben es irregular: el Präteritum es blieb, no bleibte."),
                dict(falsch="Leider könnte ich kein Ersatzteil finden. (= no pude)", richtig="Leider konnte ich kein Ersatzteil finden.",
                     warum="könnte (con Umlaut) es Konjunktiv II = podría. El pasado de können es konnte."),
                dict(falsch="Dann ausschaltete ich die Linie.", richtig="Dann schaltete ich die Linie aus.",
                     warum="También en Präteritum el verbo va en posición 2 y el prefijo separable al final."),
            ],
        ),
        dict(
            id="k-wechsel",
            titel="Wechselpräpositionen: stellen/stehen, legen/liegen, hängen, setzen/sitzen",
            muster=("in · an · auf · unter · über · vor · hinter · neben · zwischen\n"
                    "WOHIN? (movimiento, acción) → Akkusativ:  Ana legt die Sicherungen in die graue Schublade.\n"
                    "WO?    (lugar, estado)      → Dativ:      Kartons stehen auf dem Boden.\n"
                    "acción (+ Akk):  stellen · legen · hängen · (sich) setzen\n"
                    "estado (+ Dat):  stehen  · liegen · hängen · sitzen"),
            erklaerung_es=(
                "Estas nueve preposiciones van con Akkusativ o con Dativ según la pregunta. "
                "¿Adónde? (wohin?, hay movimiento o se coloca algo) → Akkusativ: «Ana legt die Sicherungen in die graue Schublade». "
                "¿Dónde? (wo?, algo está en un sitio) → Dativ: «Kartons stehen auf dem Boden». "
                "Los verbos van por parejas: stellen (poner de pie) → stehen (estar de pie); legen (poner tumbado) → liegen "
                "(estar tumbado); hängen (colgar) → hängen (estar colgado); sich setzen (sentarse) → sitzen (estar sentado). "
                "Los de acción son regulares y llevan objeto: «Er stellt eine Leiter an das Regal». Los de estado son "
                "irregulares (gestanden, gelegen, gehangen, gesessen). Truco: el español «poner» y «estar» casi siempre "
                "te dicen si toca Akkusativ o Dativ. Regla general en Nachschlagen: «Wechselpräpositionen»."),
            beispiele=[
                "Kartons stehen auf dem Boden",
                "Ana legt die Sicherungen in die graue Schublade.",
                "Er stellt eine Leiter an das Regal",
                "Setzen Sie sich an den Tisch",
                "die Kabel hängen ordentlich an der Wand",
            ],
            fehler=[
                dict(falsch="Ana legt die Sicherungen in der Schublade.", richtig="Ana legt die Sicherungen in die Schublade.",
                     warum="legen es una acción (¿adónde?) → Akkusativ: in die Schublade."),
                dict(falsch="Die Kartons stellen auf dem Boden.", richtig="Die Kartons stehen auf dem Boden.",
                     warum="Aquí no hay acción, solo un estado: stehen (no stellen)."),
                dict(falsch="Setzen Sie sich an dem Tisch.", richtig="Setzen Sie sich an den Tisch.",
                     warum="sich setzen es movimiento (¿adónde?) → Akkusativ: an den Tisch."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Wo ist der Schütz?",
            absaetze=[
                P("Es ist Oktober, ein grauer Montagmorgen. Draußen regnet es, und in der Halle ist es laut. Ana arbeitet jetzt seit vier Wochen bei Brenner Technik. "
                  "Sie versteht schon viel mehr, und dienstags geht sie in den Deutschkurs an der Volkshochschule.",
                  "Es octubre, un lunes gris por la mañana. Fuera llueve y en la nave hay mucho ruido. Ana trabaja ya desde hace cuatro semanas en Brenner Technik. "
                  "Entiende ya mucho más, y los martes va al curso de alemán de la escuela de adultos."),
                P("Um sieben Uhr ruft die Frühschicht an: An der Linie 2 ist ein Schütz kaputt. Ariel und Ana gehen sofort ins "
                  "Ersatzteillager. Dort sieht es schlimm aus. Kartons stehen auf dem Boden, Kabel liegen auf dem Tisch, und an "
                  "der Tür hängt eine alte Liste.",
                  "A las siete llama el turno de mañana: en la línea 2 se ha estropeado un contactor. Ariel y Ana van enseguida "
                  "al almacén de repuestos. Allí la cosa pinta mal. Hay cajas en el suelo, cables encima de la mesa y en la puerta "
                  "cuelga una lista vieja."),
                P("„Wo liegen denn die Schütze?“, fragt Ana. „Normalerweise liegen sie in der grauen Schublade“, sagt Ariel. "
                  "Aber die Schublade ist leer. Ana sucht im Regal, Ariel schaut unter den Tisch. Nach zwanzig Minuten findet Ana "
                  "den Schütz in einem Karton neben der Tür.",
                  "—¿Dónde están los contactores? —pregunta Ana. —Normalmente están en el cajón gris —dice Ariel. "
                  "Pero el cajón está vacío. Ana busca en la estantería; Ariel mira debajo de la mesa. Después de veinte minutos, "
                  "Ana encuentra el contactor en una caja junto a la puerta."),
                P("„Wer hat ihn in den Karton gelegt?“, fragt Ariel. Niemand weiß es. Vielleicht war es die Nachtschicht, vielleicht ein Kollege aus der Wartung. Später kommt Frau Krüger in die Werkstatt. "
                  "„Herr Martínez, das Lager ist ein Chaos. Könnten Sie bitte zusammen mit Frau Ferreira einen Plan machen? "
                  "Sie haben bis Freitag Zeit.“",
                  "—¿Quién lo ha metido en la caja? —pregunta Ariel. Nadie lo sabe. Quizá fue el turno de noche, quizá un compañero de mantenimiento. Más tarde, la señora Krüger entra en el taller. "
                  "—Señor Martínez, el almacén es un caos. ¿Podría hacer un plan junto con la señora Ferreira, por favor? "
                  "Tienen tiempo hasta el viernes."),
            ],
            saetze=[
                L("Kabel liegen auf [dem] Tisch.", falsch=["den", "der", "die"],
                  hinweis="liegen = estar (¿dónde?) → Dativ; der Tisch → auf dem Tisch.",
                  es="Hay cables encima de la mesa.", gram=WE, neu=True),
                L("Normalerweise liegen die Schütze in [der] grauen Schublade.", falsch=["die", "den", "dem"],
                  hinweis="liegen → ¿dónde? → Dativ; die Schublade → in der Schublade.",
                  es="Normalmente los contactores están en el cajón gris.", gram=WE, neu=True),
                L("Ariel schaut unter [den] Tisch.", falsch=["dem", "der", "das"],
                  hinweis="La mirada va hacia debajo de la mesa (¿adónde?) → Akkusativ; der Tisch → unter den Tisch.",
                  es="Ariel mira debajo de la mesa.", gram=WE, neu=True),
                L("Wer hat den Schütz in den Karton [gelegt]?", falsch=["gelegen", "gestanden", "geliegt"],
                  hinweis="legen (meter, poner tumbado) es una acción con objeto → gelegt. liegen → gelegen (estado).",
                  es="¿Quién ha metido el contactor en la caja?", gram=WE, neu=True),
                L("Ana findet [den] Schütz in einem Karton neben der Tür.", falsch=["der", "dem", "des"],
                  hinweis="finden + Akkusativ (¿qué encuentra?); der Schütz → den Schütz.",
                  es="Ana encuentra el contactor en una caja junto a la puerta.", gram=["k-kasus"], neu=False),
                L("[Könnten] Sie bitte zusammen mit Frau Ferreira einen Plan machen?", falsch=["Konnten", "Könntest", "Könntet"],
                  hinweis="Petición amable → Konjunktiv II: Könnten Sie …? (Konnten = pudieron; con Sie nunca -st ni -t).",
                  es="¿Podría hacer un plan junto con la señora Ferreira, por favor?", gram=["k-konj2-modal"], neu=False),
            ],
        ),
        dict(
            titel="Der Störungsbericht",
            absaetze=[
                P("Am Nachmittag sitzt Ana am Computer und schreibt einen Störungsbericht. Am Freitag hatte sie zum ersten Mal "
                  "allein Spätschicht, und genau an diesem Abend blieb die Linie 2 stehen.",
                  "Por la tarde, Ana está sentada delante del ordenador y escribe un informe de avería. El viernes tuvo por primera "
                  "vez el turno de tarde sola, y justo esa noche se paró la línea 2."),
                P("„Am Freitag um zwanzig vor zehn blieb die Linie 2 plötzlich stehen. Ich ging sofort zum Schaltschrank. Der Motor "
                  "war sehr heiß, und es roch nach Kabel. Zuerst prüfte ich die Sicherungen. Sie waren in Ordnung. Dann fand ich den "
                  "Fehler: Ein Schütz war kaputt. Leider konnte ich kein Ersatzteil finden. Deshalb musste ich die Linie ausschalten.“",
                  "«El viernes a las diez menos veinte, la línea 2 se paró de repente. Fui enseguida al armario eléctrico. El motor "
                  "estaba muy caliente y olía a cable. Primero revisé los fusibles. Estaban bien. Luego encontré el fallo: un "
                  "contactor estaba estropeado. Por desgracia, no pude encontrar ningún repuesto. Por eso tuve que apagar la línea»."),
                P("Ariel liest den Bericht. „Sehr gut. Kurz und klar.“ Ana ist überrascht. „Aber am Telefon habe ich es anders "
                  "erzählt: Ich bin zum Schaltschrank gegangen, ich habe die Sicherungen geprüft …“ – „Das ist richtig so“, sagt "
                  "Ariel. „Wenn wir sprechen, benutzen wir meistens das Perfekt. In einem Bericht schreiben wir im Präteritum.“",
                  "Ariel lee el informe. —Muy bien. Breve y claro. Ana se sorprende. —Pero por teléfono lo conté de otra manera: "
                  "he ido al armario, he revisado los fusibles… —Así está bien —dice Ariel—. Cuando hablamos, casi siempre usamos "
                  "el Perfekt. En un informe escribimos en Präteritum."),
                P("„Und bei sein, haben und den Modalverben?“ – „Die benutzen wir auch beim Sprechen im Präteritum: Ich war allein, "
                  "ich hatte keine Hilfe, ich konnte nichts machen.“ Ana lacht. „Genau so war mein Freitag.“",
                  "—¿Y con sein, haben y los verbos modales? —Esos los usamos en Präteritum también al hablar: estaba solo, no tenía "
                  "ayuda, no podía hacer nada. Ana se ríe. —Exactamente así fue mi viernes."),
            ],
            saetze=[
                L("Am Freitag [blieb] die Linie 2 plötzlich stehen.", falsch=["bleibte", "blieben", "geblieben"],
                  hinweis="bleiben es irregular: Präteritum blieb (ich/er blieb, sin terminación).",
                  es="El viernes la línea 2 se paró de repente.", gram=PR, neu=True),
                L("Zuerst [prüfte] ich die Sicherungen.", falsch=["prüft", "prüften", "geprüft"],
                  hinweis="Verbo regular: raíz + -te → ich prüfte.",
                  es="Primero revisé los fusibles.", gram=PR, neu=True),
                L("Leider [konnte] ich kein Ersatzteil finden.", falsch=["könnte", "konntest", "konnten"],
                  hinweis="Präteritum de können: konnte (sin Umlaut). könnte = podría (Konjunktiv II).",
                  es="Por desgracia, no pude encontrar ningún repuesto.", gram=PR, neu=True),
                S("ich | ging | sofort | zum Schaltschrank.", "Sofort ging ich zum Schaltschrank.",
                  es="Fui enseguida al armario eléctrico.", gram=PR, neu=True),
                K("Ein Schütz war kaputt, [deshalb] musste Ana die Linie ausschalten.", falsch=["weil", "obwohl", "denn"],
                  warum="deshalb (por eso) ocupa la posición 1: el verbo va justo detrás (musste).",
                  es="Un contactor estaba estropeado; por eso Ana tuvo que apagar la línea.", gram=["k-deshalb-da"], neu=False),
                L("Am Telefon erzählt Ana im Perfekt: Ich bin zum Schaltschrank [gegangen].", falsch=["gegeht", "gingen", "geht"],
                  hinweis="Al hablar se usa el Perfekt: sein + Partizip II; gehen → gegangen.",
                  es="Por teléfono, Ana lo cuenta en Perfekt: he ido al armario eléctrico.", gram=["k-perfekt"], neu=False),
            ],
        ),
        dict(
            titel="Ein Plan für das Lager",
            absaetze=[
                P("Am Mittwoch beginnen Ariel und Ana mit dem Lager. Zuerst stellen sie alle Kartons auf den Boden und schreiben "
                  "eine Liste. Neo kommt vorbei und schaut skeptisch. „Das Lager war zwanzig Jahre so. Ich wusste immer, wo alles "
                  "war.“ – „Du schon“, sagt Ana. „Aber wir nicht.“",
                  "El miércoles, Ariel y Ana empiezan con el almacén. Primero ponen todas las cajas en el suelo y escriben una "
                  "lista. Neo pasa por allí y mira con escepticismo. —El almacén estuvo así veinte años. Yo siempre sabía dónde "
                  "estaba todo. —Tú sí —dice Ana—. Pero nosotros no."),
                P("Ariel hat eine Idee: Die schweren Motoren stellen sie ganz nach unten, die kleinen Teile kommen in Kisten mit "
                  "Etiketten. Auf jede Kiste schreibt Ana mit einem dicken Stift den Namen der Teile. Ana legt die Sicherungen in die graue Schublade. Die langen Kabel hängt sie an die Wand neben der Tür.",
                  "Ariel tiene una idea: los motores pesados los ponen abajo del todo, y las piezas pequeñas van en cajas con "
                  "etiquetas. En cada caja, Ana escribe con un rotulador grueso el nombre de las piezas. Ana mete los fusibles en el cajón gris. Los cables largos los cuelga en la pared, al lado de la puerta."),
                P("Am Nachmittag hilft auch Neo. Er stellt eine Leiter an das Regal und steigt hinauf. „Und wohin kommt meine alte "
                  "Taschenlampe?“, fragt er. Alle lachen. „Die bekommt einen Ehrenplatz“, sagt Ariel und legt sie auf das oberste "
                  "Regal. „KIRA kann viel, aber aufräumen kann sie nicht“, sagt Neo.",
                  "Por la tarde ayuda también Neo. Apoya una escalera en la estantería y se sube. —¿Y dónde va mi vieja linterna? "
                  "—pregunta. Todos se ríen. —Esa tiene un lugar de honor —dice Ariel, y la pone en la balda de arriba del todo. "
                  "—KIRA sabe hacer muchas cosas, pero ordenar no —dice Neo."),
                P("Am Donnerstagabend ist das Lager fertig. Die Motoren stehen unten im Regal, die Sicherungen liegen in der "
                  "Schublade, und die Kabel hängen ordentlich an der Wand. Auf dem Tisch steht nur noch ein Computer mit der neuen Liste.",
                  "El jueves por la tarde el almacén está terminado. Los motores están abajo en la estantería, los fusibles en el "
                  "cajón y los cables cuelgan ordenados en la pared. Encima de la mesa ya solo hay un ordenador con la lista nueva."),
            ],
            saetze=[
                L("Ana legt die Sicherungen in [die] graue Schublade.", falsch=["der", "den", "dem"],
                  hinweis="legen → ¿adónde? → Akkusativ; die Schublade → in die Schublade.",
                  es="Ana mete los fusibles en el cajón gris.", gram=WE, neu=True),
                L("Die Kabel hängen ordentlich an [der] Wand.", falsch=["die", "den", "dem"],
                  hinweis="hängen sin objeto = estar colgado (¿dónde?) → Dativ; die Wand → an der Wand.",
                  es="Los cables cuelgan ordenados en la pared.", gram=WE, neu=True),
                L("Neo [stellt] eine Leiter an das Regal.", falsch=["steht", "liegt", "stehen"],
                  hinweis="Aquí hay una acción con objeto (eine Leiter): stellen. stehen = estar de pie (sin objeto).",
                  es="Neo apoya una escalera en la estantería.", gram=WE, neu=True),
                S("die Sicherungen | liegen | jetzt | in der Schublade.", "Jetzt liegen die Sicherungen in der Schublade.",
                  es="Ahora los fusibles están en el cajón.", gram=WE, neu=True),
                L("Neo, [dem] die alte Taschenlampe gehört, steigt auf die Leiter.", falsch=["den", "der", "dessen"],
                  hinweis="gehören + Dativ → pronombre relativo en Dativ, masculino: dem.",
                  es="Neo, el dueño de la vieja linterna, se sube a la escalera.", gram=["k-relativ-dativ"], neu=False),
                L("Die [schweren] Motoren stellen sie ganz nach unten.", falsch=["schwere", "schwerer", "schweres"],
                  hinweis="die + plural → el adjetivo termina en -en.",
                  es="Los motores pesados los ponen abajo del todo.", gram=["k-adjektiv"], neu=False),
            ],
        ),
        dict(
            titel="Ein guter Bericht",
            absaetze=[
                P("Am Freitag kommt Frau Krüger ins Lager. Sie schaut lange in die Regale und öffnet die Schubladen. Dann lächelt "
                  "sie. „Ausgezeichnet. Ihren Bericht habe ich auch gelesen, Frau Ferreira. Er wird nächste Woche an alle "
                  "Schichtleiter geschickt.“",
                  "El viernes, la señora Krüger entra en el almacén. Mira largo rato las estanterías y abre los cajones. Luego "
                  "sonríe. —Excelente. También he leído su informe, señora Ferreira. La semana que viene se envía a todos los "
                  "jefes de turno."),
                P("Am Abend sitzt Ana bei Frau Haas in der Küche. „Setzen Sie sich an den Tisch, das Essen ist gleich fertig“, "
                  "sagt Frau Haas. Ana setzt sich und erzählt von ihrer Woche, während Frau Haas die Suppe auf den Tisch stellt.",
                  "Por la noche, Ana está sentada en la cocina de la señora Haas. —Siéntese a la mesa, la comida está casi lista "
                  "—dice la señora Haas. Ana se sienta y cuenta cómo ha ido su semana mientras la señora Haas pone la sopa en la mesa."),
                P("Später schreibt sie ihrem Bruder in Lissabon: „Am Montag haben wir nichts im Lager gefunden. Am Mittwoch haben "
                  "wir alles aufgeräumt, und am Donnerstag war alles fertig. Ein Kollege hat uns geholfen, obwohl er zuerst keine "
                  "Lust hatte. Heute hat die Chefin meinen Bericht gelobt.“",
                  "Más tarde le escribe a su hermano en Lisboa: «El lunes no encontramos nada en el almacén. El miércoles lo "
                  "ordenamos todo y el jueves ya estaba todo listo. Un compañero nos ha ayudado, aunque al principio no tenía ganas. "
                  "Hoy la jefa ha elogiado mi informe»."),
                P("Dann geht sie auf den Balkon. Vor einem Jahr saß Ariel hier und schaute auf die Lichter der Stadt. Jetzt sitzt "
                  "Ana auf demselben Stuhl. Unten im Park geht ein Mann mit seinem Hund spazieren. Ana denkt an ihre Familie "
                  "und an das Meer. Sie ist müde, aber zufrieden. Morgen ist Samstag, und sie wird lange schlafen.",
                  "Luego sale al balcón. Hace un año, Ariel estaba sentado aquí y miraba las luces de la ciudad. Ahora Ana está "
                  "sentada en la misma silla. Abajo, en el parque, un hombre pasea con su perro. Ana piensa en su familia y en el "
                  "mar. Está cansada, pero contenta. Mañana es sábado y dormirá mucho tiempo."),
            ],
            saetze=[
                L("„Setzen Sie sich an [den] Tisch“, sagt Frau Haas.", falsch=["dem", "der", "das"],
                  hinweis="sich setzen es movimiento (¿adónde?) → Akkusativ; der Tisch → an den Tisch.",
                  es="—Siéntese a la mesa —dice la señora Haas.", gram=WE, neu=True),
                L("Am Abend [sitzt] Ana bei Frau Haas in der Küche.", falsch=["setzt", "sitzen", "gesessen"],
                  hinweis="sitzen = estar sentado (estado, ¿dónde?). setzen = sentar(se) (acción).",
                  es="Por la noche, Ana está sentada en la cocina de la señora Haas.", gram=WE, neu=True),
                L("In ihrem Brief schreibt Ana im Perfekt: Am Mittwoch haben wir alles [aufgeräumt].", falsch=["aufräumten", "geaufräumt", "aufgeräumen"],
                  hinweis="En una carta personal se cuenta en Perfekt, como al hablar: haben + Partizip II; separable → auf-ge-räumt.",
                  es="En su carta, Ana escribe en Perfekt: el miércoles lo hemos ordenado todo.", gram=PR + ["k-perfekt"], neu=True),
                L("Ein Kollege hat uns [geholfen], obwohl er zuerst keine Lust hatte.", falsch=["gehelft", "geholft", "half"],
                  hinweis="helfen es irregular: Präteritum half, Partizip II geholfen. En la carta, Perfekt: hat … geholfen.",
                  es="Un compañero nos ha ayudado, aunque al principio no tenía ganas.", gram=PR + ["k-perfekt"], neu=True),
                L("Der Bericht [wird] nächste Woche an alle Schichtleiter geschickt.", falsch=["werden", "wurde", "worden"],
                  hinweis="Passiv Präsens: wird + Partizip II (geschickt) al final; der Bericht → wird.",
                  es="La semana que viene el informe se envía a todos los jefes de turno.", gram=["k-passiv", "k-werden"], neu=False),
                K("Ana erzählt von ihrer Woche, [während] Frau Haas die Suppe auf den Tisch stellt.", falsch=["wegen", "dank", "trotz"],
                  warum="während + frase con el verbo al final = mientras. wegen, dank y trotz son preposiciones.",
                  es="Ana cuenta cómo ha ido su semana mientras la señora Haas pone la sopa en la mesa.", gram=["k-temporal"], neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Der Motor [war] sehr heiß, und es roch nach Kabel.", falsch=["waren", "wart", "hatte"],
          hinweis="sein en Präteritum: war (en un informe o al contar el pasado).",
          es="El motor estaba muy caliente y olía a cable.", gram=PR, neu=True),
        L("Am Freitag [hatte] Ana zum ersten Mal allein Spätschicht.", falsch=["hattet", "hätte", "habte"],
          hinweis="haben en Präteritum: hatte. hätte (con Umlaut) es Konjunktiv II.",
          es="El viernes Ana tuvo por primera vez el turno de tarde sola.", gram=PR, neu=True),
        S("am Donnerstag | war | das Lager | fertig.", "Das Lager war am Donnerstag fertig.",
          es="El jueves el almacén estaba listo.", gram=PR, neu=True),
        L("Ariel stellt den Computer auf [den] Tisch.", falsch=["dem", "der", "das"],
          hinweis="stellen → ¿adónde? → Akkusativ; der Tisch → auf den Tisch.",
          es="Ariel pone el ordenador encima de la mesa.", gram=WE, neu=True),
        L("Jetzt steht der Computer auf [dem] Tisch.", falsch=["den", "der", "das"],
          hinweis="stehen → ¿dónde? → Dativ; der Tisch → auf dem Tisch.",
          es="Ahora el ordenador está encima de la mesa.", gram=WE, neu=True),
        L("Nachdem Ana die Sicherungen geprüft [hatte], fand sie den Fehler.", falsch=["hat", "war", "wurde"],
          hinweis="nachdem + Plusquamperfekt (hatte + Partizip II): primero revisó, luego encontró.",
          es="Después de revisar los fusibles, Ana encontró el fallo.", gram=["k-bevor-nachdem", "k-plusquam"], neu=False),
        L("Wegen [des] kaputten Schützes stand die Linie die ganze Nacht.", falsch=["dem", "der", "den"],
          hinweis="wegen + Genitiv; der Schütz → des (kaputten) Schützes.",
          es="Por el contactor estropeado, la línea estuvo parada toda la noche.", gram=["k-wegen-trotz"], neu=False),
        L("Frau Krüger liest den Bericht [der] neuen Kollegin.", falsch=["die", "den", "dem"],
          hinweis="Genitiv femenino: die Kollegin → der neuen Kollegin.",
          es="La señora Krüger lee el informe de la compañera nueva.", gram=["k-genitiv"], neu=False),
        L("Frau Krüger [wird] den Bericht an alle Schichtleiter schicken.", falsch=["werden", "wurde", "worden"],
          hinweis="Futur I: werden + infinitivo (schicken) al final; Frau Krüger → wird.",
          es="La señora Krüger enviará el informe a todos los jefes de turno.", gram=["k-futur", "k-werden"], neu=False),
        K("Je ordentlicher das Lager ist, [desto] schneller finden wir die Teile.", falsch=["als", "dann", "wie"],
          warum="je …, desto …: cuanto más …, más …; detrás de desto + comparativo va el verbo.",
          es="Cuanto más ordenado está el almacén, más rápido encontramos las piezas.", gram=["k-je-desto"], neu=False),
    ],
    wortschatz=[
        W("das", "Ersatzteillager", "Ersatzteillager", "almacén de repuestos", "Ariel und Ana gehen sofort ins Ersatzteillager."),
        W("der", "Schütz", "Schütze", "contactor", "An der Linie 2 ist ein Schütz kaputt."),
        W("die", "Schublade", "Schubladen", "cajón", "Ana legt die Sicherungen in die graue Schublade."),
        W("der", "Karton", "Kartons", "caja de cartón", "Kartons stehen auf dem Boden."),
        W("die", "Frühschicht / Spätschicht", "Frühschichten / Spätschichten", "turno de mañana / de tarde",
          "Am Freitag hatte sie zum ersten Mal allein Spätschicht."),
        W("der", "Störungsbericht", "Störungsberichte", "informe de avería", "Ana schreibt einen Störungsbericht."),
        W("", "plötzlich", "", "de repente", "Die Linie 2 blieb plötzlich stehen."),
        W("", "riechen nach (roch, hat gerochen)", "", "oler a", "Es roch nach Kabel."),
        W("", "ausschalten", "", "apagar, desconectar", "Deshalb musste ich die Linie ausschalten."),
        W("", "aufräumen", "", "ordenar, recoger", "Am Mittwoch haben wir alles aufgeräumt."),
        W("das", "Etikett", "Etiketten", "etiqueta", "Die kleinen Teile kommen in Kisten mit Etiketten."),
        W("die", "Leiter", "Leitern", "escalera (de mano)", "Er stellt eine Leiter an das Regal."),
        W("", "ordentlich", "", "ordenado", "Die Kabel hängen ordentlich an der Wand."),
        W("", "loben", "", "elogiar", "Heute hat die Chefin meinen Bericht gelobt."),
        W("der", "Schichtleiter", "Schichtleiter", "jefe de turno", "Er wird an alle Schichtleiter geschickt."),
    ],
)
