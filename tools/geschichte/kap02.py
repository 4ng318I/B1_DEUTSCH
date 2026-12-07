"""Kapitel 2 – Erster Arbeitstag. Neu: Adjektivdeklination, deshalb / da. Wiederholung: Deklination, Perfekt."""
from bausteine import S, L, K, P, W

ADJ = ["k-adjektiv"]
DD = ["k-deshalb-da"]
KAS = ["k-kasus"]
PERF = ["k-perfekt"]

KAPITEL = dict(
    id="kap02", nr=2, titel="Erster Arbeitstag", es="Primer día de trabajo", zeit="September", emoji="🦺",
    wiederholung=["k-kasus", "k-perfekt"],
    regeln=[
        dict(
            id="k-adjektiv",
            titel="Adjektivdeklination: die Endungen",
            muster=("Tras der / die / das (y dieser, jeder):\n"
                    "  Nom. singular y Akk. fem./neutro: -e   der erste Tag, die neue Anlage\n"
                    "  todo lo demás: -en                    den großen Schaltschrank, an der neuen Maschine\n"
                    "Tras ein / kein / mein …:\n"
                    "  mask. Nom.: -er          ein ruhiger Mann\n"
                    "  neutro Nom./Akk.: -es    ein großes Lager\n"
                    "  fem. Nom./Akk.: -e       eine blaue Jacke\n"
                    "  todo lo demás: -en       einen weißen Helm, von seinem alten Auto\n"
                    "Sin artículo: la terminación del artículo   große Maschinen, mit kurzen Haaren\n"
                    "Tras sein: sin terminación                  Die Halle ist laut."),
            erklaerung_es=(
                "Cuando el adjetivo va delante del sustantivo, lleva terminación; cuando va detrás de sein, no "
                "(«Die Halle ist laut», pero «eine laute Halle»). "
                "Truco para B1: con der/die/das, la terminación es -e en las cinco formas «fáciles» "
                "(Nominativ singular y Akkusativ femenino y neutro) y -en en todas las demás. "
                "Con ein/kein/mein, el adjetivo «enseña» el género que el artículo no muestra: "
                "ein ruhiger Mann (der), ein großes Lager (das). "
                "En Dativ y en plural con artículo, casi siempre -en: mit der neuen Maschine, die neuen Kollegen. "
                "Varios adjetivos seguidos llevan la misma terminación: mit kurzen grauen Haaren."),
            beispiele=[
                "Sie ist eine große, schlanke Frau mit kurzen grauen Haaren.",
                "Im Lager gibt sie ihm eine dunkelblaue Hose, eine warme Jacke, feste Sicherheitsschuhe und einen weißen Helm.",
                "Überall stehen große Maschinen, und zwischen den Maschinen fahren kleine gelbe Gabelstapler.",
                "Er ist ein ruhiger Mann und redet nicht viel.",
                "Er erzählt von seinem alten Auto, von seiner neuen Freundin und vom letzten Spiel.",
                "Die Halle ist hell, hoch und sehr laut.",
            ],
            fehler=[
                dict(falsch="Mehmet ist ein ruhige Mann.", richtig="Mehmet ist ein ruhiger Mann.",
                     warum="ein no muestra el masculino; lo muestra el adjetivo: -er."),
                dict(falsch="Carlos arbeitet an der neue Maschine.", richtig="Carlos arbeitet an der neuen Maschine.",
                     warum="Dativ con artículo determinado → -en."),
                dict(falsch="Die Halle ist laute.", richtig="Die Halle ist laut.",
                     warum="Detrás de sein el adjetivo no lleva terminación."),
            ],
        ),
        dict(
            id="k-deshalb-da",
            titel="deshalb (Folge) und da (Grund)",
            muster=("Consecuencia con deshalb (= por eso), oración principal:\n"
                    "  Die Maschine war teuer. DESHALB PASSEN wir gut auf.     deshalb + VERBO + sujeto\n"
                    "  Wir PASSEN DESHALB gut auf.                             o detrás del verbo\n"
                    "Causa con da (= como, ya que), subordinada:\n"
                    "  DA es hier so laut IST, GIBT Frau Krüger ihm einen Gehörschutz.\n"
                    "  da … VERBO AL FINAL, + VERBO de la principal"),
            erklaerung_es=(
                "deshalb y da son las dos caras de la misma relación. "
                "deshalb introduce la consecuencia y es un adverbio: ocupa la posición 1, así que el verbo va justo detrás "
                "y el sujeto después («Deshalb passen wir gut auf»). También puede ir detrás del verbo («Wir passen deshalb gut auf»). "
                "da introduce la causa, como weil, y es una conjunción subordinante: el verbo conjugado va al final. "
                "da suele ir al principio de la frase con una causa que ya se conoce o es evidente; "
                "entonces la oración principal empieza directamente por su verbo: «Da Carlos nicht alles versteht, nickt er nur». "
                "Error típico: poner el sujeto delante del verbo después de deshalb, como en español «por eso nosotros…»."),
            beispiele=[
                "Deshalb passen wir hier besonders gut auf.",
                "Deshalb haben Sie immer ein Telefon dabei.",
                "Da es hier so laut ist, gibt Frau Krüger Carlos einen Gehörschutz.",
                "Da Carlos nicht alles versteht, nickt er nur und lächelt.",
                "Deshalb sucht er am Abend im Internet einen Deutschkurs.",
            ],
            fehler=[
                dict(falsch="Deshalb wir passen gut auf.", richtig="Deshalb passen wir gut auf.",
                     warum="deshalb ocupa la posición 1: el verbo va justo detrás."),
                dict(falsch="Da er will keinen Fehler machen, sagt er nichts.", richtig="Da er keinen Fehler machen will, sagt er nichts.",
                     warum="da es subordinante: el verbo conjugado (will) va al final."),
                dict(falsch="Da es laut ist, Carlos trägt einen Gehörschutz.", richtig="Da es laut ist, trägt Carlos einen Gehörschutz.",
                     warum="La subordinada ocupa la posición 1; la principal empieza por el verbo."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Am Empfang",
            absaetze=[
                P("Am Montag steht Carlos schon um Viertel vor sieben am Empfang. Er hat schlecht geschlafen, aber er ist hellwach. "
                  "In der Hand hält er eine kleine Tasche. Sein Mittagessen: zwei Brötchen und ein grüner Apfel. "
                  "Pünktlich um sieben kommt Frau Krüger. Sie ist eine große, schlanke Frau mit kurzen grauen Haaren. "
                  "Sie trägt eine blaue Arbeitsjacke und hat eine ruhige, freundliche Stimme.",
                  "El lunes, Carlos ya está en la recepción a las siete menos cuarto. Ha dormido mal, pero está totalmente despierto. "
                  "En la mano lleva una bolsa pequeña. Su comida: dos panecillos y una manzana verde. "
                  "A las siete en punto llega la señora Krüger. Es una mujer alta y delgada, con el pelo corto y gris. "
                  "Lleva una chaqueta de trabajo azul y tiene una voz tranquila y amable."),
                P("„Guten Morgen, Herr García! Schön, dass Sie da sind. Haben Sie gut hergefunden?“",
                  "—¡Buenos días, señor García! Me alegro de que esté aquí. ¿Ha encontrado bien el camino?"),
                P("„Ja, ich habe den Weg gestern schon mit dem Fahrrad ausprobiert.“",
                  "—Sí, ayer ya probé el camino en bici."),
                P("„Sehr gut. Dann bekommen Sie zuerst Ihre Arbeitskleidung.“ Im Lager gibt sie ihm eine dunkelblaue Hose, "
                  "eine warme Jacke, feste Sicherheitsschuhe und einen weißen Helm. „In der Halle tragen alle Sicherheitsschuhe. "
                  "Da wir dort mit schweren Teilen arbeiten, ist das Pflicht.“",
                  "—Muy bien. Entonces primero recibe su ropa de trabajo. —En el almacén le da un pantalón azul oscuro, "
                  "una chaqueta de abrigo, unas botas de seguridad resistentes y un casco blanco—. En la nave todos llevan calzado de seguridad. "
                  "Como allí trabajamos con piezas pesadas, es obligatorio."),
                P("Dann zeigt sie ihm den Umkleideraum. „Das ist Ihr Spind. Den kleinen Schlüssel dürfen Sie nicht verlieren. "
                  "Wir haben keinen zweiten.“",
                  "Luego le enseña el vestuario. —Esta es su taquilla. No pierda la llave pequeña. No tenemos otra."),
                P("Carlos lacht. „Schon wieder ein kleiner Schlüssel! Seit Freitag sammle ich Schlüssel.“",
                  "Carlos se ríe. —¡Otra llave pequeña! Desde el viernes colecciono llaves."),
                P("Frau Krüger lächelt. „Dann passen Sie gut auf Ihre Schlüssel auf. Kommen Sie, jetzt zeige ich Ihnen die Halle.“",
                  "La señora Krüger sonríe. —Entonces cuide bien sus llaves. Venga, ahora le enseño la nave."),
            ],
            saetze=[
                L("Frau Krüger trägt eine [blaue] Jacke.", falsch=["blauen", "blauer", "blaues"],
                  hinweis="eine + femenino en Akkusativ → -e: eine blaue Jacke.",
                  es="La señora Krüger lleva una chaqueta azul.", gram=ADJ, neu=True),
                L("Carlos bekommt einen [weißen] Helm.", falsch=["weiße", "weißer", "weißes"],
                  hinweis="einen (masculino, Akkusativ) → el adjetivo termina en -en.",
                  es="Carlos recibe un casco blanco.", gram=ADJ, neu=True),
                L("In der Halle tragen alle [feste] Schuhe.", falsch=["festen", "fester", "festes"],
                  hinweis="Plural sin artículo, Akkusativ → -e (como die).",
                  es="En la nave todos llevan calzado resistente.", gram=ADJ, neu=True),
                K("[Da] wir mit schweren Teilen arbeiten, sind Sicherheitsschuhe Pflicht.", falsch=["deshalb", "denn", "trotzdem"],
                  warum="Causa en una subordinada → da, con el verbo al final (arbeiten). deshalb, denn y trotzdem no mandan el verbo al final.",
                  es="Como trabajamos con piezas pesadas, el calzado de seguridad es obligatorio.", gram=DD, neu=True),
                L("Carlos hat schlecht [geschlafen].", falsch=["geschlaft", "geschlafet", "schlief"],
                  hinweis="schlafen es irregular: geschlafen.",
                  es="Carlos ha dormido mal.", gram=PERF, neu=False),
                L("Frau Krüger zeigt ihm [den] Umkleideraum.", falsch=["dem", "der", "des"],
                  hinweis="der Umkleideraum es lo que se enseña (complemento directo) → Akkusativ: den.",
                  es="La señora Krüger le enseña el vestuario.", gram=KAS, neu=False),
            ],
        ),
        dict(
            titel="Die Halle",
            absaetze=[
                P("Die Halle ist hell, hoch und sehr laut. Überall stehen große Maschinen, und zwischen den Maschinen fahren "
                  "kleine gelbe Gabelstapler. Es riecht nach Öl und Metall. An den Wänden hängen große Schilder "
                  "mit roten Buchstaben: „Gehörschutz tragen!“ Da es hier so laut ist, gibt Frau Krüger Carlos einen Gehörschutz.",
                  "La nave es luminosa, alta y muy ruidosa. Por todas partes hay máquinas grandes, y entre ellas circulan "
                  "pequeñas carretillas elevadoras amarillas. Huele a aceite y a metal. En las paredes hay grandes carteles "
                  "con letras rojas: «¡Usar protección auditiva!». Como aquí hay tanto ruido, la señora Krüger le da a Carlos unos protectores auditivos."),
                P("In der Mitte steht eine neue, glänzende Anlage. „Das ist die Linie 3“, erklärt Frau Krüger. "
                  "„Die Maschine kommt aus Italien und war sehr teuer. Deshalb passen wir hier besonders gut auf. "
                  "Nur erfahrene Kollegen dürfen sie bedienen.“",
                  "En el centro hay una instalación nueva y reluciente. —Esta es la línea 3 —explica la señora Krüger—. "
                  "La máquina viene de Italia y fue muy cara. Por eso aquí tenemos especial cuidado. "
                  "Solo los compañeros con experiencia pueden manejarla."),
                P("Ein älterer Kollege kommt vorbei und ruft etwas. Carlos versteht kein Wort. „Das ist Schwäbisch“, sagt Frau Krüger "
                  "und lacht. „Keine Angst, das verstehen auch viele Deutsche nicht.“",
                  "Un compañero mayor pasa por allí y grita algo. Carlos no entiende ni una palabra. —Es suabo —dice la señora Krüger "
                  "riéndose—. No se preocupe, eso tampoco lo entienden muchos alemanes."),
                P("„Und was mache ich hier?“, fragt Carlos.",
                  "—¿Y qué hago yo aquí? —pregunta Carlos."),
                P("„Sie kümmern sich mit Ihren Kollegen um die elektrischen Anlagen. Wenn eine Maschine steht, rufen wir Sie. "
                  "Deshalb haben Sie immer ein Telefon dabei.“",
                  "—Usted se encarga, con sus compañeros, de las instalaciones eléctricas. Cuando una máquina se para, le llamamos. "
                  "Por eso siempre lleva un teléfono encima."),
                P("Am Ende zeigt sie ihm den großen Schaltschrank an der Wand. Carlos öffnet die Tür und schaut hinein: "
                  "Kabel, Sicherungen, Schalter. Hier fühlt er sich sofort wohl. Das ist seine Welt.",
                  "Al final le enseña el gran armario eléctrico de la pared. Carlos abre la puerta y mira dentro: "
                  "cables, fusibles, interruptores. Aquí se siente a gusto enseguida. Este es su mundo."),
            ],
            saetze=[
                L("Zwischen den Maschinen fahren [kleine] Gabelstapler.", falsch=["kleinen", "kleiner", "kleines"],
                  hinweis="Plural sin artículo, Nominativ → -e (como die).",
                  es="Entre las máquinas circulan pequeñas carretillas elevadoras.", gram=ADJ, neu=True),
                K("Die Maschine war sehr teuer, [deshalb] passen alle gut auf.", falsch=["weil", "denn", "obwohl"],
                  warum="Consecuencia → deshalb, y justo detrás el verbo (passen). weil y obwohl mandarían el verbo al final; "
                        "denn necesita sujeto + verbo.",
                  es="La máquina fue muy cara, por eso todos tienen cuidado.", gram=DD, neu=True),
                S("deshalb | hat | Carlos | immer | ein Telefon | dabei.", "Carlos hat deshalb immer ein Telefon dabei.",
                  es="Por eso Carlos siempre lleva un teléfono encima.", gram=DD, neu=True),
                S("da | es | so laut | ist, | trägt | Carlos | einen Gehörschutz.",
                  es="Como hay tanto ruido, Carlos lleva protectores auditivos.", gram=DD, neu=True),
                L("Carlos hat die Tür vom Schaltschrank [geöffnet].", falsch=["geöffnen", "geöffnetet", "öffnete"],
                  hinweis="öffnen es regular: ge- + öffn + -et → geöffnet (con -et porque la raíz termina en -n tras consonante).",
                  es="Carlos ha abierto la puerta del armario eléctrico.", gram=PERF, neu=False),
                S("Frau Krüger | hat | ihm | die Linie 3 | gezeigt.",
                  es="La señora Krüger le ha enseñado la línea 3.", gram=PERF, neu=False),
            ],
        ),
        dict(
            titel="Die Werkstatt",
            absaetze=[
                P("Danach gehen sie in die Werkstatt. An einem langen Tisch sitzen zwei Männer und trinken Kaffee. "
                  "Der eine ist jung und trägt eine rote Mütze vom FC Bayern. Carlos kennt ihn: Das ist der junge Mann aus dem Supermarkt!",
                  "Después van al taller. En una mesa larga hay dos hombres sentados tomando café. "
                  "Uno es joven y lleva una gorra roja del Bayern. Carlos lo conoce: ¡es el chico del supermercado!"),
                P("„Gang sieben, ganz hinten links!“, ruft der junge Mann und lacht. „Ich bin Jonas, Mechatroniker. Willkommen im Team!“",
                  "—¡Pasillo siete, al fondo a la izquierda! —exclama el chico, riéndose—. Soy Jonas, mecatrónico. ¡Bienvenido al equipo!"),
                P("„Ihr kennt euch schon?“, fragt Frau Krüger überrascht.",
                  "—¿Ya os conocéis? —pregunta la señora Krüger, sorprendida."),
                P("„Ja, vom Supermarkt“, sagt Carlos. „Jonas hat mir gezeigt, wo es Kaffee gibt.“",
                  "—Sí, del supermercado —dice Carlos—. Jonas me enseñó dónde había café."),
                P("Der zweite Mann ist älter und hat einen dunklen Schnurrbart. Er steht auf und gibt Carlos die Hand. "
                  "„Mehmet“, sagt er nur. Er arbeitet schon seit zwanzig Jahren bei Brenner Technik und kennt jede Maschine. "
                  "Er ist ein ruhiger Mann und redet nicht viel.",
                  "El segundo hombre es mayor y tiene un bigote oscuro. Se levanta y le da la mano a Carlos. "
                  "—Mehmet —dice solamente. Lleva veinte años trabajando en Brenner Technik y conoce cada máquina. "
                  "Es un hombre tranquilo y no habla mucho."),
                P("„Spielst du eigentlich Fußball?“, fragt Jonas. „Nein, aber ich schaue gern zu.“ – „Super! Dann musst du "
                  "bei unserem Tippspiel mitmachen!“ Carlos weiß nicht, was ein Tippspiel ist. Aber Jonas erzählt schon von etwas anderem.",
                  "—¿Tú juegas al fútbol? —pregunta Jonas. —No, pero me gusta verlo. —¡Genial! ¡Entonces tienes que apuntarte "
                  "a nuestra porra! Carlos no sabe qué es una «porra». Pero Jonas ya está hablando de otra cosa."),
                P("Jonas dagegen redet ohne Pause. Er erzählt von seinem alten Auto, von seiner neuen Freundin und vom letzten Spiel. "
                  "Da Carlos nicht alles versteht, nickt er nur und lächelt.",
                  "Jonas, en cambio, habla sin parar. Le cuenta cosas de su coche viejo, de su nueva novia y del último partido. "
                  "Como Carlos no lo entiende todo, solo asiente y sonríe."),
            ],
            saetze=[
                L("Jonas ist ein [junger] Mechatroniker.", falsch=["junge", "jungen", "junges"],
                  hinweis="ein + masculino en Nominativ: el adjetivo muestra el género → -er.",
                  es="Jonas es un mecatrónico joven.", gram=ADJ, neu=True),
                L("Mehmet hat einen [dunklen] Schnurrbart.", falsch=["dunkle", "dunkler", "dunkles"],
                  hinweis="einen (masculino, Akkusativ) → -en. Ojo: dunkel pierde la e: dunklen.",
                  es="Mehmet tiene un bigote oscuro.", gram=ADJ, neu=True),
                L("Jonas erzählt von seinem [alten] Auto.", falsch=["alte", "alter", "altes"],
                  hinweis="von + Dativ; detrás de seinem el adjetivo termina en -en.",
                  es="Jonas habla de su coche viejo.", gram=ADJ, neu=True),
                K("[Da] Carlos nicht alles versteht, nickt er nur.", falsch=["deshalb", "denn", "trotzdem"],
                  warum="Causa al principio de la frase y verbo al final (versteht) → da.",
                  es="Como Carlos no lo entiende todo, solo asiente.", gram=DD, neu=True),
                S("im Supermarkt | hat | Jonas | ihm | geholfen.",
                  "Jonas hat ihm im Supermarkt geholfen.", "Im Supermarkt hat ihm Jonas geholfen.",
                  es="En el supermercado, Jonas le ha ayudado.", gram=PERF, neu=False),
                L("Mehmet gibt [dem] Elektriker die Hand.", falsch=["den", "der", "des"],
                  hinweis="A quien se le da algo va en Dativ; der Elektriker → dem Elektriker.",
                  es="Mehmet le da la mano al electricista.", gram=KAS, neu=False),
            ],
        ),
        dict(
            titel="Die Besprechung",
            absaetze=[
                P("Um neun Uhr gibt es eine kurze Besprechung im Büro neben der Halle. Zehn Kollegen stehen um einen großen Tisch. "
                  "Frau Krüger spricht über die Pläne für die Woche. Auf einem großen Bildschirm zeigt sie eine Liste mit allen Aufträgen. Alle sprechen schnell und benutzen viele technische Wörter. "
                  "Carlos versteht nur die Hälfte. Er schreibt drei unbekannte Wörter auf einen kleinen Zettel: Wartung, Stillstand, Schicht.",
                  "A las nueve hay una reunión corta en la oficina que está junto a la nave. Diez compañeros están de pie alrededor de una mesa grande. "
                  "La señora Krüger habla de los planes de la semana. En una pantalla grande enseña una lista con todos los pedidos. Todos hablan rápido y usan muchas palabras técnicas. "
                  "Carlos solo entiende la mitad. Apunta tres palabras desconocidas en un papelito: mantenimiento, parada, turno."),
                P("„Herr García, haben Sie noch Fragen?“, fragt Frau Krüger am Ende.",
                  "—Señor García, ¿tiene alguna pregunta? —pregunta la señora Krüger al final."),
                P("Carlos hat viele Fragen. Da er aber keinen Fehler machen will, sagt er nur: „Nein, danke. Alles klar.“ "
                  "Mehmet schaut ihn kurz an und sagt nichts.",
                  "Carlos tiene muchas preguntas. Pero como no quiere equivocarse, solo dice: —No, gracias. Todo claro. "
                  "Mehmet lo mira un momento y no dice nada."),
                P("Nach der Besprechung kommt Jonas zu ihm. „Alles klar? Wirklich?“ Carlos lächelt. „Nicht ganz. Ihr sprecht sehr schnell.“ "
                  "„Kein Problem. Frag mich einfach!“",
                  "Después de la reunión, Jonas se le acerca. —¿Todo claro? ¿De verdad? Carlos sonríe. —No del todo. Habláis muy rápido. "
                  "—No pasa nada. ¡Pregúntame a mí!"),
                P("Der erste Arbeitstag ist lang. Am Abend ist Carlos müde, aber glücklich. Die Arbeit gefällt ihm, und die Kollegen sind nett. "
                  "Nur die Sprache ist noch ein großes Problem. Deshalb sucht er am Abend im Internet einen Deutschkurs. "
                  "An der Volkshochschule gibt es einen passenden Kurs: dienstags und donnerstags von 18 bis 20 Uhr. "
                  "Carlos meldet sich sofort an.",
                  "El primer día de trabajo es largo. Por la noche, Carlos está cansado, pero contento. Le gusta el trabajo y los compañeros son majos. "
                  "Solo el idioma sigue siendo un gran problema. Por eso, por la noche busca en internet un curso de alemán. "
                  "En la escuela de adultos hay un curso que le viene bien: martes y jueves de 18 a 20 h. "
                  "Carlos se apunta enseguida."),
            ],
            saetze=[
                L("Zehn Kollegen stehen um einen [großen] Tisch.", falsch=["große", "großer", "großes"],
                  hinweis="um + Akkusativ; einen (masculino) → -en.",
                  es="Diez compañeros están alrededor de una mesa grande.", gram=ADJ, neu=True),
                L("Die Kollegen sind [nett].", falsch=["nette", "netten", "nettes"],
                  hinweis="Detrás de sein el adjetivo no lleva terminación.",
                  es="Los compañeros son majos.", gram=ADJ, neu=True),
                S("deshalb | sucht | Carlos | einen Deutschkurs.", "Carlos sucht deshalb einen Deutschkurs.",
                  es="Por eso Carlos busca un curso de alemán.", gram=DD, neu=True),
                S("da | er | keinen Fehler | machen will, | sagt er nichts.",
                  es="Como no quiere equivocarse, no dice nada.", gram=DD, neu=True),
                L("Carlos hat sich sofort [angemeldet].", falsch=["geanmeldet", "angemeldetet", "anmeldet"],
                  hinweis="anmelden es separable: an-ge-meldet.",
                  es="Carlos se ha apuntado enseguida.", gram=PERF, neu=False),
                S("nach der Besprechung | ist | Jonas | zu ihm | gekommen.", "Jonas ist nach der Besprechung zu ihm gekommen.",
                  es="Después de la reunión, Jonas se le ha acercado.", gram=PERF, neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Carlos arbeitet gern mit [erfahrenen] Kollegen.", falsch=["erfahrene", "erfahrener", "erfahrenes"],
          hinweis="mit + Dativ plural sin artículo → -en.",
          es="A Carlos le gusta trabajar con compañeros con experiencia.", gram=ADJ, neu=True),
        L("Der [erste] Arbeitstag ist lang.", falsch=["ersten", "erster", "erstes"],
          hinweis="der + masculino en Nominativ → -e.",
          es="El primer día de trabajo es largo.", gram=ADJ, neu=True),
        K("Die Halle ist sehr laut, [deshalb] tragen alle einen Gehörschutz.", falsch=["weil", "obwohl", "denn"],
          warum="Consecuencia → deshalb + verbo (tragen).",
          es="La nave es muy ruidosa, por eso todos llevan protectores auditivos.", gram=DD, neu=True),
        K("Mehmet kennt jede Maschine, [da] er schon zwanzig Jahre hier arbeitet.", falsch=["deshalb", "denn", "trotzdem"],
          warum="Causa con el verbo al final (arbeitet) → da. Con denn el verbo iría en segunda posición.",
          es="Mehmet conoce cada máquina, ya que lleva veinte años trabajando aquí.", gram=DD, neu=True),
        L("Carlos zeigt Jonas ein Foto von [seiner] Schwester.", falsch=["seine", "seinem", "seinen"],
          hinweis="von + Dativ; die Schwester → von seiner Schwester.",
          es="Carlos le enseña a Jonas una foto de su hermana.", gram=KAS, neu=False),
        L("Der Kurs findet an [der] Volkshochschule statt.", falsch=["die", "dem", "den"],
          hinweis="¿Dónde? → an + Dativ; die Volkshochschule → an der.",
          es="El curso es en la escuela de adultos.", gram=KAS, neu=False),
        S("am Sonntag | hat | Carlos | den Weg | ausprobiert.", "Carlos hat am Sonntag den Weg ausprobiert.",
          es="El domingo, Carlos ha probado el camino.", gram=PERF, neu=False),
        L("Frau Krüger [ist] pünktlich um sieben gekommen.", falsch=["hat", "sind", "habe"],
          hinweis="kommen (movimiento) → Perfekt con sein.",
          es="La señora Krüger ha llegado a las siete en punto.", gram=PERF, neu=False),
    ],
    wortschatz=[
        W("die", "Arbeitskleidung", "", "ropa de trabajo", "Dann bekommen Sie zuerst Ihre Arbeitskleidung."),
        W("die", "Sicherheitsschuhe", "(Pl.)", "calzado de seguridad", "In der Halle tragen alle Sicherheitsschuhe."),
        W("der", "Helm", "Helme", "casco", "Im Lager gibt sie ihm einen weißen Helm."),
        W("die", "Pflicht", "Pflichten", "obligación", "Da wir dort mit schweren Teilen arbeiten, ist das Pflicht."),
        W("der", "Spind", "Spinde", "taquilla", "Das ist Ihr Spind."),
        W("die", "Halle", "Hallen", "nave (industrial)", "Die Halle ist hell, hoch und sehr laut."),
        W("der", "Gabelstapler", "Gabelstapler", "carretilla elevadora", "Zwischen den Maschinen fahren kleine gelbe Gabelstapler."),
        W("der", "Gehörschutz", "", "protección auditiva", "Frau Krüger gibt Carlos einen Gehörschutz."),
        W("die", "Anlage", "Anlagen", "instalación, equipo", "In der Mitte steht eine neue, glänzende Anlage."),
        W("", "aufpassen", "", "tener cuidado, prestar atención", "Deshalb passen wir hier besonders gut auf."),
        W("", "sich kümmern um + Akk.", "", "ocuparse de", "Sie kümmern sich um die elektrischen Anlagen."),
        W("der", "Schaltschrank", "Schaltschränke", "armario eléctrico", "Sie zeigt ihm den großen Schaltschrank an der Wand."),
        W("die", "Sicherung", "Sicherungen", "fusible", "Kabel, Sicherungen, Schalter: Das ist seine Welt."),
        W("die", "Besprechung", "Besprechungen", "reunión", "Um neun Uhr gibt es eine kurze Besprechung."),
        W("", "sich anmelden für + Akk.", "", "inscribirse en", "Carlos meldet sich für einen Deutschkurs an."),
    ],
)
