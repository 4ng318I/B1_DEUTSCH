"""Kapitel 11 – Das Finale im Tippspiel. Keine neue Grammatik: gemischte Wiederholung aller Kapitel.
Schließt den Faden Tippspiel (Kap. 4, 9) und Neos Geschichte (Kap. 8) ab."""
from bausteine import S, L, K, P, W

KAPITEL = dict(
    id="kap11", nr=11, titel="Das Finale im Tippspiel", es="La final de la porra", zeit="Mai", emoji="🏆",
    wiederholung=["k-kasus", "k-adjektiv", "k-deshalb-da", "k-futur", "k-obwohl", "k-genitiv", "g-komparativ",
                  "k-passiv", "k-wegen-trotz", "k-plusquam", "k-bevor-nachdem", "k-relativ-dativ", "k-verben-dativ",
                  "k-konj2-modal", "k-temporal", "k-werden", "k-doppelkonj", "k-je-desto", "k-partizip-adj",
                  "g-relativ", "g-konj2", "g-nebensatz", "g-wennals", "g-konn0", "g-ob", "g-verb2"],
    regeln=[],
    szenen=[
        dict(
            titel="Vor dem letzten Spieltag",
            absaetze=[
                P("Am Montag nach dem Gewitter steht die halbe Werkstatt vor dem Whiteboard. Am Samstag ist der letzte Spieltag "
                  "der Saison, das Finale im Tippspiel. Jonas hat die Tabelle neu geschrieben, mit roten und grünen Pfeilen.",
                  "El lunes después de la tormenta, medio taller está delante de la pizarra. El sábado es la última jornada "
                  "de la temporada: la final de la porra. Jonas ha vuelto a escribir la clasificación, con flechas rojas y verdes."),
                P("Ganz oben steht Herr Brenner, nur einen Punkt vor Neo. Dahinter folgt Ariel, der im November ganz "
                  "unten angefangen hat. Seitdem er nach der Tabelle der Bundesliga tippt, ist er immer weiter nach oben "
                  "gekommen. Aber ohne die drei Sonderpunkte von Jonas wäre er nur Vierter.",
                  "Arriba del todo está el señor Brenner, solo un punto por delante de Neo. Detrás viene Ariel, que en noviembre "
                  "empezó el último. Desde que apuesta según la clasificación de la Bundesliga, ha ido subiendo cada vez más. "
                  "Pero sin los tres puntos extra de Jonas solo sería cuarto."),
                P("Ganz unten steht ein Name, den niemand erwartet hatte: Jonas. Er hat die ganze Saison auf Bayern getippt, "
                  "und Bayern hat seit dem Winter oft verloren. Neo grinst. „Am Ende wird Bayern wieder Meister werden, wie immer – "
                  "das hast du im November gesagt.“ Ein Punkt vor Jonas steht Ole. „Dann solltest du schon mal Würstchen kaufen“, "
                  "sagt er.",
                  "Abajo del todo hay un nombre que nadie esperaba: Jonas. Toda la temporada ha apostado por el Bayern, "
                  "y el Bayern ha perdido a menudo desde el invierno. Neo sonríe. —Al final el Bayern volverá a ser campeón, "
                  "como siempre: eso dijiste en noviembre. Un punto por delante de Jonas está Ole. —Pues ya puedes ir comprando "
                  "salchichas —dice."),
                P("Da nimmt Ariel den roten Stift. „Bitte streich meine Sonderpunkte. Ich habe sie für die Präsentation bekommen, "
                  "nicht für meine Tipps.“ Jonas sieht ihn ungläubig an. „Bist du sicher? Dann wird es sehr schwer, Neo noch "
                  "zu überholen.“ – „Ich weiß.“ Neo sagt nichts. Aber er nickt langsam.",
                  "Entonces Ariel coge el rotulador rojo. —Por favor, tacha mis puntos extra. Me los dieron por la presentación, "
                  "no por mis pronósticos. Jonas lo mira sin creérselo. —¿Estás seguro? Entonces va a ser muy difícil adelantar "
                  "todavía a Neo. —Lo sé. Neo no dice nada. Pero asiente despacio."),
            ],
            saetze=[
                S("am Samstag | ist | der letzte Spieltag | der Saison.", "Der letzte Spieltag der Saison ist am Samstag.",
                  es="El sábado es la última jornada de la temporada.", gram=["g-verb2", "k-genitiv"], neu=False),
                L("Ganz unten steht ein Name, [den] niemand erwartet hatte.", falsch=["der", "dem", "dessen"],
                  hinweis="Relativo en Akkusativ (jemanden erwarten): der Name → den. Y erwartet hatte = Plusquamperfekt.",
                  es="Abajo del todo hay un nombre que nadie esperaba.", gram=["g-relativ", "k-plusquam"], neu=False),
                K("[seitdem] er nach der Tabelle tippt, ist er immer weiter nach oben gekommen.", falsch=["bis", "bevor", "während"],
                  warum="seitdem: desde que empezó algo que sigue hasta hoy.",
                  es="Desde que apuesta según la clasificación, ha ido subiendo cada vez más.", gram=["k-temporal"], neu=False),
                L("Ohne die Sonderpunkte [wäre] Ariel nur Vierter.", falsch=["ist", "war", "würde"],
                  hinweis="Algo que no es real (los puntos sí están) → Konjunktiv II de sein: wäre.",
                  es="Sin los puntos extra, Ariel solo sería cuarto.", gram=["g-konj2"], neu=False),
                L("Jonas hat gesagt: Am Ende wird Bayern wieder Meister [werden].", falsch=["wird", "geworden", "worden"],
                  hinweis="Futur I: wird … + infinitivo al final. Aquí el infinitivo es el verbo principal werden (= llegar a ser).",
                  es="Jonas dijo: al final el Bayern volverá a ser campeón.", gram=["k-futur", "k-werden"], neu=False),
                L("Dann [solltest] du schon mal Würstchen kaufen.", falsch=["solltet", "sollten", "gesollt"],
                  hinweis="Consejo → Konjunktiv II: du solltest.",
                  es="Pues ya puedes ir comprando salchichas.", gram=["k-konj2-modal"], neu=False),
                L("Ich habe die Punkte für die Präsentation bekommen, nicht für [meine] Tipps.", falsch=["meinen", "meiner", "mein"],
                  hinweis="für + Akkusativ; die Tipps (plural) → meine.",
                  es="Los puntos me los dieron por la presentación, no por mis pronósticos.", gram=["k-kasus"], neu=False),
            ],
        ),
        dict(
            titel="Die letzten Tipps",
            absaetze=[
                P("Am Donnerstagabend sitzt Ariel wieder vor dem Laptop, wie im November. Damals hatte er nur zwei Mannschaften "
                  "gekannt. Heute kennt er fast alle Spieler, und jeden Montag liest er nicht nur die Ergebnisse, sondern auch "
                  "die Berichte über die Spiele.",
                  "El jueves por la noche, Ariel vuelve a estar delante del portátil, como en noviembre. Entonces solo conocía "
                  "dos equipos. Hoy conoce a casi todos los jugadores, y cada lunes no solo lee los resultados, sino también "
                  "las crónicas de los partidos."),
                P("Diesmal ist es schwierig. Am letzten Spieltag spielen viele Mannschaften um alles: um Europa oder gegen den "
                  "Abstieg. Leverkusen ist schon Meister. Dortmund spielt zu Hause gegen Bremen. Wenn der BVB gewinnt, spielt er "
                  "nächstes Jahr in der Champions League.",
                  "Esta vez es difícil. En la última jornada muchos equipos se lo juegan todo: Europa o el descenso. "
                  "El Leverkusen ya es campeón. El Dortmund juega en casa contra el Bremen. Si el BVB gana, el año que viene "
                  "juega la Champions League."),
                P("Dann ruft Ole an. „Hilfst du mir? Ich will auf keinen Fall Letzter werden.“ Ariel erklärt dem Praktikanten "
                  "seine Methode: die Tabelle lesen, die letzten Spiele vergleichen, logisch bleiben. „Und bei Dortmund?“, fragt Ole. "
                  "Ariel lacht. „Bei Dortmund bin ich nicht logisch. Ich tippe 2:1, wie im November.“",
                  "Entonces llama Ole. —¿Me ayudas? No quiero quedar último de ninguna manera. Ariel le explica al becario "
                  "su método: leer la clasificación, comparar los últimos partidos, ser lógico. —¿Y con el Dortmund? —pregunta Ole. "
                  "Ariel se ríe. —Con el Dortmund no soy lógico. Pongo 2:1, como en noviembre."),
                P("Am Freitag gibt jeder seinen Zettel ab. Jonas hat wie immer auf Bayern getippt, diesmal 4:0 in Mainz. "
                  "Neo hat seine Tipps mit dem grünen Stift geschrieben. Herr Brenner hat seinen Zettel schon am Mittwoch "
                  "abgegeben, weil er am Wochenende auf einer Messe ist.",
                  "El viernes cada uno entrega su papel. Jonas ha apostado por el Bayern como siempre, esta vez 4:0 en Maguncia. "
                  "Neo ha escrito sus pronósticos con el rotulador verde. El señor Brenner entregó su papel ya el miércoles, "
                  "porque el fin de semana está en una feria."),
            ],
            saetze=[
                L("Im November [hatte] Ariel nur zwei Mannschaften gekannt.", falsch=["hat", "war", "ist"],
                  hinweis="Plusquamperfekt: hatte + Partizip II (algo anterior a otro momento del pasado).",
                  es="En noviembre Ariel solo conocía dos equipos.", gram=["k-plusquam"], neu=False),
                K("Ariel liest nicht nur die Ergebnisse, [sondern] auch die Berichte.", falsch=["aber", "oder", "denn"],
                  warum="nicht nur …, sondern auch: no solo …, sino también.",
                  es="Ariel no solo lee los resultados, sino también las crónicas.", gram=["k-doppelkonj"], neu=False),
                K("[wenn] der BVB gewinnt, spielt er nächstes Jahr in der Champions League.", falsch=["als", "ob", "obwohl"],
                  warum="Condición (si …): wenn. als es solo para el pasado, ob para preguntas.",
                  es="Si el BVB gana, el año que viene juega la Champions League.", gram=["g-wennals"], neu=False),
                S("Ariel | erklärt | dem Praktikanten | seine Methode.", "Seine Methode erklärt Ariel dem Praktikanten.",
                  "Dem Praktikanten erklärt Ariel seine Methode.",
                  es="Ariel le explica su método al becario.", gram=["k-n-dekl", "k-kasus"], neu=False),
                L("Ich will auf keinen Fall Letzter [werden].", falsch=["wird", "worden", "geworden"],
                  hinweis="Modalverb + infinitivo al final; werden es aquí el verbo principal (= quedar, llegar a ser).",
                  es="No quiero quedar último de ninguna manera.", gram=["k-werden"], neu=False),
                K("Herr Brenner gibt seinen Zettel früher ab, [weil] er am Wochenende auf einer Messe ist.",
                  falsch=["denn", "deshalb", "obwohl"],
                  warum="weil + verbo al final (ist). Con denn el verbo iría en segunda posición.",
                  es="El señor Brenner entrega antes su papel porque el fin de semana está en una feria.",
                  gram=["g-nebensatz"], neu=False),
            ],
        ),
        dict(
            titel="Samstag, halb vier",
            absaetze=[
                P("Am Samstag treffen sich die Kollegen in der Kneipe neben der Firma. Über der Theke hängt ein großer Fernseher. "
                  "Alle Spiele beginnen gleichzeitig um halb vier.",
                  "El sábado los compañeros quedan en el bar que hay al lado de la empresa. Encima de la barra hay una tele grande. "
                  "Todos los partidos empiezan a la vez, a las tres y media."),
                P("Kurz vor dem Anpfiff geht die Tür auf. Neo kommt herein, aber nicht allein: Neben ihm stehen seine Frau und "
                  "Elif in ihrem gelben Trikot. Elif läuft sofort zu Ariel, denn er war am Sonntag nach dem Gewitter bei ihnen "
                  "zum Essen. „Sie wollte endlich sehen, mit wem ich arbeite“, sagt Neo. Jonas ist zum ersten Mal sprachlos.",
                  "Poco antes del pitido inicial se abre la puerta. Neo entra, pero no solo: a su lado están su mujer y "
                  "Elif con su camiseta amarilla. Elif corre enseguida hacia Ariel, porque el domingo después de la tormenta "
                  "él comió en su casa. —Quería ver por fin con quién trabajo —dice Neo. Jonas se queda sin palabras por primera vez."),
                P("Nach zwanzig Minuten führt Dortmund 1:0, und Elif jubelt am lautesten. Aber kurz nach der Pause schießt Bremen "
                  "den Ausgleich. Je länger das Spiel dauert, desto stiller wird Neo. Auch Bayern verliert, und Jonas legt den "
                  "Kopf auf den Tisch.",
                  "A los veinte minutos el Dortmund gana 1:0, y Elif es la que más lo celebra. Pero poco después del descanso "
                  "el Bremen marca el empate. Cuanto más dura el partido, más callado se queda Neo. El Bayern también pierde, "
                  "y Jonas apoya la cabeza en la mesa."),
                P("In der Nachspielzeit bekommt Dortmund einen Freistoß. Der Ball fliegt über die Mauer – Tor! 2:1! Die ganze "
                  "Kneipe springt auf. Neo hebt Elif hoch und lacht lauter als alle anderen.",
                  "En el tiempo de descuento, el Dortmund tiene un tiro libre. El balón pasa por encima de la barrera… ¡gol! ¡2:1! (die Mauer = la barrera de jugadores en un tiro libre; normalmente, «muro») "
                  "Todo el bar se levanta de un salto. Neo levanta a Elif en brazos y se ríe más fuerte que nadie."),
                P("Später schläft Elif auf seinem Schoß. Da erzählt Neo den anderen leise von ihrem Herzen und von den vielen "
                  "Wochen im Krankenhaus. Niemand sagt etwas. Dann legt Jonas ihm die Hand auf die Schulter.",
                  "Más tarde, Elif se duerme en su regazo. Entonces Neo les cuenta a los demás en voz baja lo de su corazón "
                  "y las muchas semanas en el hospital. Nadie dice nada. Luego Jonas le pone la mano en el hombro."),
            ],
            saetze=[
                L("Über der Theke hängt ein [großer] Fernseher.", falsch=["große", "großen", "großes"],
                  hinweis="ein + masculino en Nominativ → -er.",
                  es="Encima de la barra hay una tele grande.", gram=["k-adjektiv"], neu=False),
                K("Elif läuft zu Ariel, [denn] er war am Sonntag bei ihnen zum Essen.", falsch=["weil", "dass", "ob"],
                  warum="denn + verbo en segunda posición (er war …). weil llevaría el verbo al final.",
                  es="Elif corre hacia Ariel, porque el domingo estuvo comiendo en su casa.", gram=["g-konn0"], neu=False),
                L("Sie wollte endlich sehen, mit [wem] ich arbeite.", falsch=["wer", "wen", "wessen"],
                  hinweis="Pregunta indirecta; mit + Dativ → wem.",
                  es="Quería ver por fin con quién trabajo.", gram=["g-ob", "k-kasus"], neu=False),
                S("je länger | das Spiel | dauert, | desto stiller | wird | Neo.",
                  es="Cuanto más dura el partido, más callado se queda Neo.", gram=["k-je-desto"], neu=False),
                L("Trotz [des] Ausgleichs glaubt Elif an den Sieg.", falsch=["dem", "den", "der"],
                  hinweis="trotz + Genitiv; der Ausgleich → des Ausgleichs.",
                  es="A pesar del empate, Elif cree en la victoria.", gram=["k-wegen-trotz"], neu=False),
                L("Neo lacht lauter [als] alle anderen.", falsch=["wie", "so", "dann"],
                  hinweis="Comparativo + als.",
                  es="Neo se ríe más fuerte que todos los demás.", gram=["g-komparativ"], neu=False),
                L("Dann legt Jonas [ihm] die Hand auf die Schulter.", falsch=["ihn", "er", "sein"],
                  hinweis="A quién se la pone: Dativ → ihm (a él).",
                  es="Luego Jonas le pone la mano en el hombro.", gram=["k-kasus"], neu=False),
            ],
        ),
        dict(
            titel="Die Siegerehrung",
            absaetze=[
                P("Am Montag trägt Jonas die letzten Punkte ein. Herr Brenner hatte das Dortmund-Spiel 1:1 getippt. Neo und "
                  "Ariel haben beide genau 2:1 getippt. Damit ist Neo Erster, zwei Punkte vor dem Chef. Ariel wird Dritter, "
                  "ganz ohne Sonderpunkte. Und ganz unten? Ole hat mit Ariels Methode sechs Punkte geholt, Jonas nur zwei. "
                  "Er muss im Juni für alle grillen.",
                  "El lunes Jonas apunta los últimos puntos. El señor Brenner había puesto 1:1 en el partido del Dortmund. Neo y "
                  "Ariel pusieron los dos exactamente 2:1. Así, Neo queda primero, dos puntos por delante del jefe. Ariel queda tercero, "
                  "sin ningún punto extra. ¿Y abajo del todo? Ole ha sacado seis puntos con el método de Ariel; Jonas, solo dos. "
                  "En junio le toca hacer la barbacoa para todos."),
                P("In der Mittagspause kommt Herr Brenner mit dem Pokal in die Werkstatt. „Der Sieger ist ein Kollege, dem wir alle "
                  "vertrauen – sogar beim Tippen“, sagt er und gibt Neo den Pokal. Alle gratulieren dem Sieger.",
                  "En la pausa del mediodía, el señor Brenner llega al taller con la copa. —El ganador es un compañero en el que "
                  "todos confiamos, incluso cuando apuesta —dice, y le da la copa a Neo. Todos felicitan al ganador."),
                P("Neo muss eine kleine Rede halten. „Danke. Und ich habe noch eine Neuigkeit: Im August fahren wir in Urlaub, "
                  "zum ersten Mal seit sieben Jahren. Nur an den Bodensee, nicht weit. Elifs Ärztin sagt, sie ist jetzt stark genug.“ "
                  "Am lautesten klatscht Ariel.",
                  "Neo tiene que dar un pequeño discurso. —Gracias. Y tengo otra noticia: en agosto nos vamos de vacaciones, "
                  "por primera vez en siete años. Solo al lago de Constanza, no muy lejos. La médica de Elif dice que ahora está "
                  "lo bastante fuerte. Ariel es el que más aplaude."),
                P("Dann macht Ariel ein Foto für das Whiteboard. Er stellt sich mit dem Handy direkt vor Neo. Neo grinst. "
                  "„Im November hast du gesagt: Am Ende der Saison werde ich vor dir stehen.“ – „Siehst du?“, sagt Ariel. "
                  "„Jetzt stehe ich vor dir.“ – „Das zählt nicht. Nächste Saison.“ – „Nächste Saison.“",
                  "Luego Ariel hace una foto para la pizarra. Se pone con el móvil justo delante de Neo. Neo sonríe. "
                  "—En noviembre dijiste: al final de la temporada estaré por delante de ti. —¿Lo ves? —dice Ariel—. "
                  "Ahora estoy delante de ti. —Eso no cuenta. La próxima temporada. —La próxima temporada."),
            ],
            saetze=[
                L("Am Montag [werden] die letzten Punkte eingetragen.", falsch=["wird", "werdet", "geworden"],
                  hinweis="Passiv: werden + Partizip II al final; die Punkte (plural) → werden.",
                  es="El lunes se apuntan los últimos puntos.", gram=["k-passiv", "k-werden"], neu=False),
                L("Der Sieger ist ein Kollege, [dem] wir alle vertrauen.", falsch=["den", "der", "dessen"],
                  hinweis="vertrauen + Dativ → relativo en Dativ: dem.",
                  es="El ganador es un compañero en el que todos confiamos.", gram=["k-relativ-dativ", "k-verben-dativ"], neu=False),
                L("Alle gratulieren [dem] Sieger.", falsch=["den", "der", "des"],
                  hinweis="gratulieren + Dativ → dem Sieger.",
                  es="Todos felicitan al ganador.", gram=["k-verben-dativ"], neu=False),
                K("[nachdem] Jonas die Punkte eingetragen hatte, kam Herr Brenner mit dem Pokal.",
                  falsch=["bevor", "während", "seitdem"],
                  warum="nachdem + Plusquamperfekt (eingetragen hatte); al narrar, la principal va en Präteritum (kam).",
                  es="Después de que Jonas apuntara los puntos, llegó el señor Brenner con la copa.",
                  gram=["k-bevor-nachdem", "k-plusquam"], neu=False),
                S("im August | fahren | wir | an den Bodensee.", "Wir fahren im August an den Bodensee.",
                  es="En agosto nos vamos al lago de Constanza.", gram=["g-verb2", "g-tekamolo"], neu=False),
                L("Am Ende der Saison [werde] ich vor dir stehen.", falsch=["wird", "werdet", "worden"],
                  hinweis="Futur I: werden + infinitivo; ich → werde. Es la promesa de Ariel en el Kap. 4.",
                  es="Al acabar la temporada estaré por delante de ti.", gram=["k-futur"], neu=False),
            ],
        ),
    ],
    abschluss=[
        S("Jonas | muss | im Juni | für alle | grillen.", "Im Juni muss Jonas für alle grillen.",
          es="En junio Jonas tiene que hacer la barbacoa para todos.", gram=["g-klammer", "g-verb2"], neu=False),
        K("Ariel streicht seine Sonderpunkte, [obwohl] er dann nicht mehr gewinnen kann.", falsch=["weil", "damit", "denn"],
          warum="obwohl: aunque (algo que va en contra). weil daría una causa que no tiene sentido.",
          es="Ariel tacha sus puntos extra, aunque así ya no puede ganar.", gram=["k-obwohl"], neu=False),
        K("Ole hat mit Ariels Methode getippt, [deshalb] ist er nicht Letzter.", falsch=["weil", "obwohl", "denn"],
          warum="deshalb (consecuencia) ocupa la posición 1: el verbo va justo detrás (ist er).",
          es="Ole apostó con el método de Ariel; por eso no es el último.", gram=["k-deshalb-da"], neu=False),
        L("Ole tippt [besser] als Jonas.", falsch=["gut", "guter", "bester"],
          hinweis="gut → besser (irregular), y después als.",
          es="Ole acierta más que Jonas.", gram=["g-komparativ"], neu=False),
        L("Wegen [der] Messe gibt Herr Brenner seinen Zettel früher ab.", falsch=["die", "dem", "den"],
          hinweis="wegen + Genitiv; die Messe → der Messe.",
          es="Por la feria, el señor Brenner entrega su papel antes.", gram=["k-wegen-trotz"], neu=False),
        L("Mit mehr Glück [könnte] Ariel nächste Saison gewinnen.", falsch=["kann", "konnte", "könnten"],
          hinweis="Posibilidad → Konjunktiv II: könnte (con Umlaut).",
          es="Con más suerte, Ariel podría ganar la próxima temporada.", gram=["k-konj2-modal"], neu=False),
        L("Nachdem Dortmund das zweite Tor geschossen [hatte], sprang die ganze Kneipe auf.", falsch=["hat", "ist", "war"],
          hinweis="nachdem + Plusquamperfekt (hatte + Partizip II); la principal, al narrar, en Präteritum (sprang).",
          es="Después de que el Dortmund marcara el segundo gol, todo el bar se levantó de un salto.",
          gram=["k-bevor-nachdem", "k-plusquam"], neu=False),
        L("Elif [wird] jedes Jahr stärker.", falsch=["werdet", "worden", "würde"],
          hinweis="werden como verbo principal (= hacerse, ponerse): no hay otro verbo al final.",
          es="Elif se hace más fuerte cada año.", gram=["k-werden"], neu=False),
        K("Der Pokal ist nicht nur ein Preis, [sondern] auch eine schöne Erinnerung.", falsch=["aber", "oder", "und"],
          warum="nicht nur …, sondern auch.",
          es="La copa no es solo un premio, sino también un bonito recuerdo.", gram=["k-doppelkonj"], neu=False),
        L("Die [jubelnden] Kollegen springen auf.", falsch=["gejubelten", "jubelnde", "jubelnd"],
          hinweis="Partizip I (jubelnd = que gritan de alegría); die + plural → -en.",
          es="Los compañeros, gritando de alegría, se ponen de pie de un salto.", gram=["k-partizip-adj"], neu=False),
        # Nachträglich angehängt (IDs nicht verschieben): mehr Wiederholung für während, bis, bevor, weder, wegen
        L("Während [des] Spiels ist Neo sehr nervös.", falsch=["dem", "den", "der"],
          hinweis="während + Genitiv; das Spiel → des Spiels.",
          es="Durante el partido, Neo está muy nervioso.", gram=["k-waehrend-dank"], neu=False),
        K("Niemand geht nach Hause, [bis] das Spiel vorbei ist.", falsch=["seitdem", "während", "als"],
          warum="bis: hasta que (hasta el final de algo); el verbo va al final.",
          es="Nadie se va a casa hasta que se acaba el partido.", gram=["k-temporal"], neu=False),
        S("Neo | glaubt | nicht an den Sieg, | bis | der Ball | ins Tor | fliegt.",
          es="Neo no cree en la victoria hasta que el balón entra en la portería.", gram=["k-temporal"], neu=False),
        K("Herr Brenner gibt seinen Zettel ab, [bevor] er zur Messe fährt.", falsch=["nachdem", "seitdem", "bis"],
          warum="bevor: primero entrega el papel y después se va. Con nachdem haría falta un tiempo anterior (gefahren ist).",
          es="El señor Brenner entrega su papel antes de irse a la feria.", gram=["k-bevor-nachdem"], neu=False),
        K("Am Ende gewinnt [weder] Jonas noch Ole den Pokal.", falsch=["nicht", "kein", "entweder"],
          warum="weder … noch: ni … ni.",
          es="Al final, ni Jonas ni Ole ganan la copa.", gram=["k-doppelkonj"], neu=False),
        L("Wegen [des] Ausgleichs wird Neo ganz still.", falsch=["dem", "den", "der"],
          hinweis="wegen + Genitiv; der Ausgleich → des Ausgleichs.",
          es="Por el empate, Neo se queda muy callado.", gram=["k-wegen-trotz"], neu=False),
    ],
    wortschatz=[
        W("das", "Finale", "Finale", "final (de una competición)", "Am Samstag ist das Finale im Tippspiel."),
        W("der", "Pfeil", "Pfeile", "flecha", "Jonas hat die Tabelle mit roten und grünen Pfeilen geschrieben."),
        W("", "streichen", "", "tachar; (también) pintar", "Bitte streich meine Sonderpunkte."),
        W("", "überholen", "", "adelantar (a alguien)", "Dann wird es sehr schwer, Neo noch zu überholen."),
        W("der", "Abstieg", "Abstiege", "descenso (de categoría)", "Viele Mannschaften spielen gegen den Abstieg."),
        W("die", "Theke", "Theken", "barra (de un bar)", "Über der Theke hängt ein großer Fernseher."),
        W("der", "Anpfiff", "Anpfiffe", "pitido inicial", "Kurz vor dem Anpfiff geht die Tür auf."),
        W("", "sprachlos", "", "sin palabras", "Jonas ist zum ersten Mal sprachlos."),
        W("der", "Ausgleich", "", "(gol del) empate", "Kurz nach der Pause schießt Bremen den Ausgleich."),
        W("die", "Nachspielzeit", "Nachspielzeiten", "tiempo de descuento", "In der Nachspielzeit bekommt Dortmund einen Freistoß."),
        W("das", "Tor", "Tore", "1. gol · 2. portería · 3. portón", "Der Ball fliegt über die Mauer – Tor!"),
        W("der", "Schoß", "Schöße", "regazo", "Später schläft Elif auf seinem Schoß."),
        W("die", "Siegerehrung", "Siegerehrungen", "entrega de premios", "Nach der Siegerehrung hängt ein neues Foto am Whiteboard."),
        W("", "gratulieren (+ Dat.)", "", "felicitar", "Alle gratulieren dem Sieger."),
        W("", "eine Rede halten", "", "dar un discurso", "Neo muss eine kleine Rede halten."),
    ],
)
