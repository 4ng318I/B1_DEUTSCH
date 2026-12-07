"""Kapitel 4 – Das Tippspiel. Neu: Genitiv (Wessen …?), Komparativ vor dem Nomen. Wiederholung: Futur I, obwohl."""
from bausteine import S, L, K, P, W

GEN = ["k-genitiv"]
KOMP = ["k-komparativ"]
FUT = ["k-futur"]
OBW = ["k-obwohl"]

KAPITEL = dict(
    id="kap04", nr=4, titel="Das Tippspiel", es="La porra de fútbol", zeit="November", emoji="⚽",
    wiederholung=["k-futur", "k-obwohl"],
    regeln=[
        dict(
            id="k-genitiv",
            titel="Genitiv: Wessen …? – des Chefs, der Saison",
            muster=("Wessen Name steht oben? – Der Name DES CHEFS.\n"
                    "             mask. / neutro                 fem. / plural\n"
                    "artículo     des Chefs, des Spiels          der Saison, der Spiele\n"
                    "ein / mein   eines Elektrikers, unseres Chefs   einer Mannschaft, unserer Firma\n"
                    "adjetivo     des letzten Spieltags (-en)    der letzten Spiele (-en)\n"
                    "nombres      Mehmets Tipps · Carlos' Tipp (acaba en -s → apóstrofo)"),
            erklaerung_es=(
                "El Genitiv expresa de quién es algo o a qué pertenece: «der Name des Chefs» (el nombre del jefe). "
                "Se pregunta con wessen + sustantivo: «Wessen Name steht oben?». "
                "Masculino y neutro: des / eines y el sustantivo añade -s (des Chefs) o -es si es corto (des Spiels o des Spieles). "
                "Femenino y plural: der / einer y el sustantivo no cambia (der Saison, der Spiele). "
                "El adjetivo siempre termina en -en. "
                "Con nombres de persona basta una -s sin apóstrofo (Mehmets Tipps); si el nombre acaba en -s, -x o -z, "
                "solo se pone un apóstrofo (Carlos' Tipp). "
                "Al hablar se usa mucho von + Dativ (der Tipp von Carlos), pero el Genitiv es normal por escrito y en expresiones fijas."),
            beispiele=[
                "Der Sieger der Saison bekommt einen Pokal.",
                "Wessen Name steht ganz oben?",
                "Das ist der Name unseres Chefs.",
                "Das sind Mehmets Tipps.",
                "Genau Carlos' Tipp!",
                "Das war der beste Tipp des Wochenendes.",
            ],
            fehler=[
                dict(falsch="Das ist der Name unser Chef.", richtig="Das ist der Name unseres Chefs.",
                     warum="Genitiv masculino: unseres + -s en el sustantivo."),
                dict(falsch="Das sind Mehmet's Tipps.", richtig="Das sind Mehmets Tipps.",
                     warum="En alemán el Genitiv de un nombre va sin apóstrofo (salvo si acaba en -s: Carlos')."),
                dict(falsch="Wer Name steht oben?", richtig="Wessen Name steht oben?",
                     warum="Para preguntar por el poseedor se usa wessen."),
            ],
        ),
        dict(
            id="k-komparativ",
            titel="Komparativ vor dem Nomen: die bessere Mannschaft",
            muster=("Komparativ = adjetivo + -er (muchos monosílabos llevan Umlaut)\n"
                    "gut → besser · viel → mehr · groß → größer · klug → klüger · laut → lauter · teuer → teurer\n"
                    "Predicativo (sin terminación):   Unsere Fans sind treuer (als eure).\n"
                    "Delante del sustantivo: -er + la terminación normal del adjetivo\n"
                    "   die bessere Mannschaft · das größere Stadion · die teureren Spieler · eine klügere Antwort\n"
                    "mehr y weniger no se declinan nunca:   die Mannschaft mit mehr Punkten"),
            erklaerung_es=(
                "El comparativo se forma con -er: laut → lauter. Muchos adjetivos cortos llevan Umlaut (groß → größer, "
                "klug → klüger) y algunos son irregulares (gut → besser, viel → mehr). Los que acaban en -er o -el pierden "
                "la e: teuer → teurer. "
                "Detrás de sein o finden no lleva terminación: «Unsere Fans sind treuer». "
                "Pero delante de un sustantivo el comparativo es un adjetivo más y lleva la terminación de siempre "
                "(Kap. 2): «die bessere Mannschaft», «die teureren Spieler». "
                "La comparación se hace con als: «keine bessere Methode als Würfeln». "
                "mehr y weniger son la excepción: nunca llevan terminación."),
            beispiele=[
                "Bayern hat einfach die bessere Mannschaft",
                "Wir haben die teureren Spieler und mehr Titel.",
                "Dortmund hat das größere Stadion und die lautere Südtribüne.",
                "Eine klügere Antwort habe ich heute noch nicht gehört",
                "Er tippt einfach immer auf die Mannschaft mit mehr Punkten.",
            ],
            fehler=[
                dict(falsch="Bayern hat die besser Mannschaft.", richtig="Bayern hat die bessere Mannschaft.",
                     warum="Delante del sustantivo el comparativo lleva terminación: die bessere."),
                dict(falsch="Dortmund hat das großere Stadion.", richtig="Dortmund hat das größere Stadion.",
                     warum="groß lleva Umlaut en el comparativo: größer."),
                dict(falsch="die Mannschaft mit mehren Punkten", richtig="die Mannschaft mit mehr Punkten",
                     warum="mehr no se declina nunca."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Die Tabelle",
            absaetze=[
                P("Anfang November hängt in der Werkstatt ein großes Whiteboard mit einer langen Tabelle. Oben steht in roter Schrift: "
                  "„Tippspiel Brenner Technik“. Daneben hängt ein Foto vom letzten Sommer: Kollegen mit Würstchen am Grill. "
                  "Carlos bleibt davor stehen. „Das ist also ein Tippspiel!“",
                  "A principios de noviembre, en el taller hay colgada una pizarra blanca grande con una tabla larga. Arriba pone en letras rojas: "
                  "«Porra Brenner Technik». Al lado hay una foto del verano pasado: compañeros con salchichas junto a la barbacoa. "
                  "Carlos se para delante. —¡Así que esto es una porra!"),
                P("Jonas erklärt ihm die Regeln. Vor jedem Spieltag tippt jeder die Ergebnisse der neun Bundesligaspiele. "
                  "Für ein genaues Ergebnis gibt es drei Punkte, für den richtigen Sieger einen Punkt.",
                  "Jonas le explica las reglas. Antes de cada jornada, cada uno pronostica los resultados de los nueve partidos de la Bundesliga. "
                  "Por un resultado exacto hay tres puntos; por acertar el ganador, un punto."),
                P("„Und was gewinnt man?“ – „Der Sieger der Saison bekommt einen Pokal. Und der Letzte der Tabelle muss im Sommer "
                  "für alle grillen.“ Jonas lacht. „Zehn Spieltage sind schon vorbei. Du startest also ganz unten.“",
                  "—¿Y qué se gana? —El ganador de la temporada se lleva una copa. Y el último de la tabla tiene que hacer "
                  "una barbacoa para todos en verano. —Jonas se ríe—. Ya han pasado diez jornadas. Así que empiezas desde abajo del todo."),
                P("Carlos schaut auf die Tabelle. „Wessen Name steht ganz oben?“ – „Das ist der Name unseres Chefs. "
                  "Herr Brenner spielt auch mit, und er tippt leider sehr gut.“",
                  "Carlos mira la tabla. —¿De quién es el nombre que está arriba del todo? —Es el nombre de nuestro jefe. "
                  "El señor Brenner también juega, y por desgracia acierta mucho."),
                P("„Und wessen Tipps sind das hier, mit dem grünen Stift?“ – „Das sind Mehmets Tipps. Er ist Zweiter.“ "
                  "Carlos ist überrascht. Der ruhige Mehmet, ein Fußballfan? „Mehmet ist seit dreißig Jahren Dortmund-Fan“, "
                  "sagt Jonas leise. „Sprich nie schlecht über den BVB, wenn er in der Nähe ist.“",
                  "—¿Y de quién son estos pronósticos, los del rotulador verde? —Son los de Mehmet. Va segundo. "
                  "Carlos se sorprende. ¿El tranquilo de Mehmet, aficionado al fútbol? —Mehmet es del Dortmund desde hace treinta años "
                  "—dice Jonas en voz baja—. Nunca hables mal del BVB si él está cerca."),
            ],
            saetze=[
                L("Der Sieger [der] Saison bekommt einen Pokal.", falsch=["des", "die", "dem"],
                  hinweis="die Saison (femenino) en Genitiv → der Saison.",
                  es="El ganador de la temporada se lleva una copa.", gram=GEN, neu=True),
                L("Das ist der Name [unseres] Chefs.", falsch=["unserem", "unser", "unseren"],
                  hinweis="der Chef (masculino) en Genitiv → unseres Chefs (con -s).",
                  es="Es el nombre de nuestro jefe.", gram=GEN, neu=True),
                L("[wessen] Name steht ganz oben?", falsch=["wer", "wen", "wem"],
                  hinweis="Para preguntar por el poseedor: wessen + sustantivo.",
                  es="¿De quién es el nombre que está arriba del todo?", gram=GEN, neu=True),
                S("Jonas | erklärt | Carlos | die Regeln | des Tippspiels.",
                  es="Jonas le explica a Carlos las reglas de la porra.", gram=GEN, neu=True),
                S("Carlos | wird | ganz unten | starten.",
                  es="Carlos empezará desde abajo del todo.", gram=FUT, neu=False),
                K("[Obwohl] Carlos nichts von Fußball versteht, macht er mit.", falsch=["weil", "deshalb", "trotzdem"],
                  warum="Contra lo esperado y verbo al final (versteht) → obwohl.",
                  es="Aunque Carlos no entiende nada de fútbol, participa.", gram=OBW, neu=False),
            ],
        ),
        dict(
            titel="Bayern oder Dortmund?",
            absaetze=[
                P("In der Mittagspause beginnt die Diskussion. Jonas trägt seine rote Mütze, und Mehmet hat eine gelbe Tasse "
                  "mit dem Logo des BVB in der Hand.",
                  "En la pausa del mediodía empieza la discusión. Jonas lleva su gorra roja y Mehmet tiene en la mano una taza amarilla "
                  "con el escudo del BVB."),
                P("„Bayern hat einfach die bessere Mannschaft“, sagt Jonas. „Wir haben die teureren Spieler und mehr Titel. "
                  "Am Ende wird Bayern wieder Meister werden, wie immer.“",
                  "—El Bayern tiene sencillamente el mejor equipo —dice Jonas—. Tenemos los jugadores más caros y más títulos. "
                  "Al final el Bayern volverá a ser campeón, como siempre."),
                P("„Teurer heißt nicht besser“, antwortet Mehmet ruhig. „Dortmund hat das größere Stadion und die lautere Südtribüne. "
                  "Und unsere Fans sind treuer.“",
                  "—Más caro no quiere decir mejor —contesta Mehmet con calma—. El Dortmund tiene el estadio más grande y la grada sur "
                  "más ruidosa. Y nuestros aficionados son más fieles."),
                P("„Treuer?“ Jonas lacht. „Wir haben die treueren Fans! Und das werden wir dir im Rückspiel zeigen.“",
                  "—¿Más fieles? —Jonas se ríe—. ¡Los más fieles son los nuestros! Y te lo vamos a demostrar en el partido de vuelta."),
                P("Carlos hört zu und versteht nur die Hälfte. Plötzlich fragt Mehmet ihn: „Und du, Carlos? Für welchen Verein bist du?“ "
                  "Carlos denkt an Valencia. „In Spanien bin ich für den FC Valencia. In Deutschland weiß ich es noch nicht.“",
                  "Carlos escucha y solo entiende la mitad. De repente Mehmet le pregunta: —¿Y tú, Carlos? ¿De qué equipo eres? "
                  "Carlos piensa en Valencia. —En España soy del Valencia. En Alemania todavía no lo sé."),
                P("„Eine klügere Antwort habe ich heute noch nicht gehört“, sagt Frau Krüger, die gerade vorbeikommt. "
                  "Alle lachen, sogar Mehmet.",
                  "—Hoy no he oído una respuesta más inteligente —dice la señora Krüger, que justo pasa por allí. "
                  "Todos se ríen, incluso Mehmet."),
                P("„Und Sie, Frau Krüger?“, fragt Jonas. „Ich bin für den VfB Stuttgart“, sagt sie. „Der VfB hat zwar nicht "
                  "die teureren Spieler, aber die schönere Stadt.“ Da sind Jonas und Mehmet zum ersten Mal einer Meinung: „Nein!“",
                  "—¿Y usted, señora Krüger? —pregunta Jonas. —Yo soy del VfB Stuttgart —dice ella—. Es verdad que el VfB no tiene "
                  "los jugadores más caros, pero sí la ciudad más bonita. Y ahí Jonas y Mehmet están de acuerdo por primera vez: —¡No!"),
            ],
            saetze=[
                L("Bayern hat die [bessere] Mannschaft.", falsch=["besser", "besseren", "besserer"],
                  hinweis="Comparativo delante del sustantivo: besser + la terminación de siempre (die … -e).",
                  es="El Bayern tiene el mejor equipo.", gram=KOMP, neu=True),
                L("Dortmund hat das [größere] Stadion.", falsch=["großere", "größer", "größeren"],
                  hinweis="groß → größer (con Umlaut); das + neutro en Akkusativ → -e: das größere Stadion.",
                  es="El Dortmund tiene el estadio más grande.", gram=KOMP, neu=True),
                L("Wir haben die [teureren] Spieler.", falsch=["teuereren", "teurere", "teureres"],
                  hinweis="teuer pierde la e: teurer. Plural con die → -en: die teureren Spieler.",
                  es="Tenemos los jugadores más caros.", gram=KOMP, neu=True),
                L("Eine [klügere] Antwort habe ich noch nicht gehört.", falsch=["klugere", "klüger", "klügeren"],
                  hinweis="klug → klüger; eine + femenino en Akkusativ → -e.",
                  es="No he oído una respuesta más inteligente.", gram=KOMP, neu=True),
                S("das | werden | wir | sehen.", "Wir werden das sehen.",
                  es="Eso ya lo veremos.", gram=FUT, neu=False),
                L("Jonas glaubt, dass Bayern gewinnen [wird].", falsch=["werden", "wirst", "wurde"],
                  hinweis="Futur I en una subordinada: el infinitivo y después wird, al final.",
                  es="Jonas cree que el Bayern ganará.", gram=FUT, neu=False),
            ],
        ),
        dict(
            titel="Carlos tippt",
            absaetze=[
                P("Am Donnerstagabend sitzt Carlos vor dem Laptop. Bis Freitag muss er seine Tipps für den elften Spieltag abgeben. "
                  "Er kennt nur wenige Mannschaften: Bayern, Dortmund … und dann wird es schwierig.",
                  "El jueves por la noche, Carlos está sentado delante del portátil. Tiene que entregar sus pronósticos de la jornada once "
                  "antes del viernes. Solo conoce unos pocos equipos: el Bayern, el Dortmund… y a partir de ahí se complica."),
                P("Er ruft Lucía an. „Tipp doch nach den Farben der Trikots“, schlägt sie vor. „Oder nach den Namen der Städte.“ "
                  "Carlos lacht. „Das ist keine bessere Methode als Würfeln.“",
                  "Llama a Lucía. —Pues elige por los colores de las camisetas —le propone ella—. O por los nombres de las ciudades. "
                  "Carlos se ríe. —Eso no es mejor método que tirar un dado."),
                P("Dann hat er eine Idee. Er liest im Internet die Tabelle der Bundesliga und die Ergebnisse der letzten Spiele. "
                  "Er tippt einfach immer auf die Mannschaft mit mehr Punkten. Wenn zwei Mannschaften fast gleich stark sind, "
                  "tippt er ein Unentschieden. Das dauert eine Stunde, aber am Ende ist er zufrieden. "
                  "Seine Tipps sehen logischer aus als die von Jonas.",
                  "Entonces se le ocurre una idea. Mira en internet la clasificación de la Bundesliga y los resultados de los últimos partidos. "
                  "Siempre apuesta por el equipo con más puntos. Si dos equipos están casi igualados, pone empate. "
                  "Tarda una hora, pero al final está satisfecho. Sus pronósticos parecen más lógicos que los de Jonas."),
                P("Nur bei einem Spiel macht er eine Ausnahme: Dortmund gegen Leverkusen. Obwohl Leverkusen in der Tabelle vorne steht, "
                  "tippt er einen Sieg des BVB, 2:1. „Für Mehmet“, denkt er.",
                  "Solo en un partido hace una excepción: Dortmund contra Leverkusen. Aunque el Leverkusen va por delante en la tabla, "
                  "pone una victoria del BVB, 2-1. «Por Mehmet», piensa."),
                P("Am Freitagmorgen gibt er Jonas den Zettel. Jonas liest ihn und hebt die Augenbrauen. „Interessant. "
                  "Wessen Methode ist das? Die eines Fußballprofis?“ – „Nein“, sagt Carlos. „Die eines Elektrikers: ganz logisch.“",
                  "El viernes por la mañana le da a Jonas el papel. Jonas lo lee y levanta las cejas. —Interesante. "
                  "¿De quién es este método? ¿De un futbolista profesional? —No —dice Carlos—. De un electricista: pura lógica."),
            ],
            saetze=[
                L("Carlos tippt auf die Mannschaft mit [mehr] Punkten.", falsch=["mehren", "mehrer", "meisten"],
                  hinweis="mehr no se declina nunca: mit mehr Punkten.",
                  es="Carlos apuesta por el equipo con más puntos.", gram=KOMP, neu=True),
                S("Carlos | tippt | einen Sieg | des BVB.",
                  es="Carlos pronostica una victoria del BVB.", gram=GEN, neu=True),
                S("Carlos | liest | die Ergebnisse | der letzten Spiele.",
                  es="Carlos lee los resultados de los últimos partidos.", gram=GEN, neu=True),
                L("Das ist keine [bessere] Methode als Würfeln.", falsch=["besser", "besseren", "beste"],
                  hinweis="keine + femenino en Nominativ → comparativo con -e: keine bessere Methode.",
                  es="Eso no es mejor método que tirar un dado.", gram=KOMP, neu=True),
                K("Carlos tippt auf Dortmund, [obwohl] Leverkusen vorne steht.", falsch=["weil", "denn", "deshalb"],
                  warum="Contra lo esperado, con el verbo al final (steht) → obwohl.",
                  es="Carlos apuesta por el Dortmund, aunque el Leverkusen va por delante.", gram=OBW, neu=False),
                S("bis Freitag | wird | Carlos | seine Tipps | abgeben.",
                  "Carlos wird bis Freitag seine Tipps abgeben.",
                  es="Antes del viernes, Carlos entregará sus pronósticos.", gram=FUT, neu=False),
            ],
        ),
        dict(
            titel="Der Spieltag",
            absaetze=[
                P("Am Montag stehen alle vor dem Whiteboard. Jonas trägt die Punkte des Wochenendes ein. Bayern hat gewonnen, "
                  "Dortmund auch: 2:1 gegen Leverkusen. Genau Carlos' Tipp!",
                  "El lunes, todos están delante de la pizarra. Jonas apunta los puntos del fin de semana. El Bayern ha ganado, "
                  "el Dortmund también: 2-1 contra el Leverkusen. ¡Justo el pronóstico de Carlos!"),
                P("„Drei Punkte für Carlos!“, ruft Jonas. „Und noch vier richtige Sieger.“ Mit sieben Punkten hat Carlos an diesem "
                  "Spieltag mehr Punkte als alle anderen. Er ist nicht mehr Letzter, sondern Fünfzehnter.",
                  "—¡Tres puntos para Carlos! —exclama Jonas—. Y otros cuatro ganadores acertados. Con siete puntos, Carlos ha sacado en esta "
                  "jornada más puntos que nadie. Ya no es el último, sino el decimoquinto."),
                P("Kurz darauf kommt Herr Brenner in die Werkstatt und schaut auf die Tabelle. „Wessen Tipp war das 2:1?“ – "
                  "„Meiner“, sagt Carlos. „Respekt“, sagt der Chef. „Dann muss ich nächste Woche besser aufpassen.“",
                  "Poco después, el señor Brenner entra en el taller y mira la tabla. —¿De quién era el 2-1? "
                  "—Mío —dice Carlos. —Enhorabuena —dice el jefe—. Entonces la semana que viene tendré que andarme con más cuidado."),
                P("Mehmet steht mit seiner gelben Tasse daneben. „Anfängerglück“, sagt er. Aber dann lächelt er ein bisschen. "
                  "„Wer hat dir den Tipp für das Dortmund-Spiel gegeben?“",
                  "Mehmet está al lado con su taza amarilla. —Suerte del principiante —dice. Pero luego sonríe un poco. "
                  "—¿Quién te ha dado el pronóstico del partido del Dortmund?"),
                P("„Niemand“, sagt Carlos. „Ich habe an dich gedacht.“",
                  "—Nadie —dice Carlos—. He pensado en ti."),
                P("Mehmet schweigt einen Moment. Dann klopft er Carlos auf die Schulter. „Das war der beste Tipp des Wochenendes.“ "
                  "Carlos grinst. „Am Ende der Saison werde ich vor dir stehen.“ – „Das werden wir sehen“, sagt Mehmet.",
                  "Mehmet se queda callado un momento. Luego le da una palmada en el hombro a Carlos. —Ha sido el mejor pronóstico del fin de semana. "
                  "Carlos sonríe. —Al final de la temporada estaré por delante de ti. —Eso ya lo veremos —dice Mehmet."),
                P("Am Nachmittag bringt Mehmet zwei Kaffee in die Werkstatt, einen für sich und einen für Carlos. Jonas sieht es und "
                  "flüstert: „Wow. Das hat er noch nie für einen Kollegen gemacht.“",
                  "Por la tarde, Mehmet trae dos cafés al taller, uno para él y otro para Carlos. Jonas lo ve y "
                  "susurra: —Vaya. Eso nunca lo había hecho por ningún compañero."),
            ],
            saetze=[
                L("Jonas trägt die Punkte [des] Wochenendes ein.", falsch=["der", "dem", "den"],
                  hinweis="das Wochenende (neutro) en Genitiv → des Wochenendes.",
                  es="Jonas apunta los puntos del fin de semana.", gram=GEN, neu=True),
                L("Das sind [Mehmets] Tipps.", falsch=["Mehmet's", "Mehmet", "Mehmetes"],
                  hinweis="Nombres de persona en Genitiv: -s sin apóstrofo.",
                  es="Son los pronósticos de Mehmet.", gram=GEN, neu=True),
                S("an diesem Spieltag | hat | Carlos | mehr Punkte | als alle anderen.",
                  "Carlos hat an diesem Spieltag mehr Punkte als alle anderen.",
                  es="En esta jornada Carlos ha sacado más puntos que nadie.", gram=KOMP, neu=True),
                S("das | war | der beste Tipp | des Wochenendes.", "Der beste Tipp des Wochenendes war das.",
                  es="Ha sido el mejor pronóstico del fin de semana.", gram=GEN, neu=True),
                L("Am Ende der Saison [werde] ich vor dir stehen.", falsch=["wird", "werden", "wirst"],
                  hinweis="ich → werde; el infinitivo (stehen) al final.",
                  es="Al final de la temporada estaré por delante de ti.", gram=FUT, neu=False),
                K("[Obwohl] Mehmet wenig spricht, bringt er Carlos einen Kaffee.", falsch=["weil", "deshalb", "trotzdem"],
                  warum="Contra lo esperado y verbo al final (spricht) → obwohl.",
                  es="Aunque Mehmet habla poco, le trae un café a Carlos.", gram=OBW, neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Auf der Tasse ist das Logo [des] BVB.", falsch=["der", "dem", "den"],
          hinweis="der BVB (el club, masculino) en Genitiv → des BVB (las siglas no añaden -s).",
          es="En la taza está el escudo del BVB.", gram=GEN, neu=True),
        L("[wessen] Tipps sind das?", falsch=["wer", "wem", "wen"],
          hinweis="Para preguntar de quién es algo: wessen.",
          es="¿De quién son estos pronósticos?", gram=GEN, neu=True),
        L("Dortmund hat die [lautere] Südtribüne.", falsch=["lauter", "lauteren", "lauteres"],
          hinweis="die + femenino en Akkusativ → comparativo con -e: die lautere Südtribüne.",
          es="El Dortmund tiene la grada sur más ruidosa.", gram=KOMP, neu=True),
        S("Mehmet | findet | die Dortmunder Fans | treuer.",
          es="A Mehmet le parecen más fieles los aficionados del Dortmund.", gram=KOMP, neu=True),
        L("Jonas [wird] die Tabelle am Montag aktualisieren.", falsch=["werden", "wirst", "hat"],
          hinweis="Jonas = er → wird + infinitivo al final.",
          es="Jonas actualizará la tabla el lunes.", gram=FUT, neu=False),
        S("nächste Woche | wird | Carlos | wieder | tippen.", "Carlos wird nächste Woche wieder tippen.",
          es="La semana que viene Carlos volverá a pronosticar.", gram=FUT, neu=False),
        K("Carlos lacht, [obwohl] er Letzter ist.", falsch=["weil", "denn", "deshalb"],
          warum="Contra lo esperado, con el verbo al final (ist) → obwohl.",
          es="Carlos se ríe, aunque va el último.", gram=OBW, neu=False),
        L("Wir [werden] sehen, wer gewinnt.", falsch=["wird", "werdet", "wurden"],
          hinweis="wir → werden; el infinitivo (sehen) al final de la oración principal.",
          es="Ya veremos quién gana.", gram=FUT, neu=False),
    ],
    wortschatz=[
        W("das", "Tippspiel", "Tippspiele", "porra (de apuestas entre amigos)", "Das ist also ein Tippspiel!"),
        W("", "tippen", "", "pronosticar, apostar por", "Er tippt einfach immer auf die Mannschaft mit mehr Punkten."),
        W("der", "Spieltag", "Spieltage", "jornada", "Zehn Spieltage sind schon vorbei."),
        W("das", "Ergebnis", "Ergebnisse", "resultado", "Für ein genaues Ergebnis gibt es drei Punkte."),
        W("der", "Sieger", "Sieger", "ganador", "Der Sieger der Saison bekommt einen Pokal."),
        W("der", "Pokal", "Pokale", "copa, trofeo", "Der Sieger der Saison bekommt einen Pokal."),
        W("die", "Tabelle", "Tabellen", "tabla, clasificación", "Der Letzte der Tabelle muss im Sommer für alle grillen."),
        W("die", "Saison", "Saisons", "temporada", "Am Ende der Saison werde ich vor dir stehen."),
        W("die", "Mannschaft", "Mannschaften", "equipo", "Bayern hat einfach die bessere Mannschaft."),
        W("der", "Verein", "Vereine", "club", "Für welchen Verein bist du?"),
        W("", "treu", "", "fiel", "Unsere Fans sind treuer."),
        W("das", "Unentschieden", "Unentschieden", "empate", "Wenn zwei Mannschaften fast gleich stark sind, tippt er ein Unentschieden."),
        W("die", "Ausnahme", "Ausnahmen", "excepción", "Nur bei einem Spiel macht er eine Ausnahme."),
        W("das", "Anfängerglück", "", "suerte del principiante", "„Anfängerglück“, sagt Mehmet."),
        W("", "auf die Schulter klopfen", "", "dar una palmada en el hombro", "Dann klopft er Carlos auf die Schulter."),
    ],
)
