"""Kapitel 7 – Neue Kollegen. Neu: Relativsätze im Dativ, Verben mit Dativ, N-Deklination.
Wiederholung: Deklination (Nom/Akk/Dat), Komparativ."""
from bausteine import S, L, K, P, W

RD = ["k-relativ-dativ"]
VD = ["k-verben-dativ"]
ND = ["k-n-dekl"]
KAS = ["k-kasus"]
KOMP = ["k-komparativ"]

KAPITEL = dict(
    id="kap07", nr=7, titel="Neue Kollegen", es="Compañeros nuevos", zeit="Februar", emoji="👋",
    wiederholung=["k-kasus", "k-komparativ"],
    regeln=[
        dict(
            id="k-relativ-dativ",
            titel="Relativsätze im Dativ: dem, der, dem, denen",
            muster=("             mask.   fem.   neutro   plural\n"
                    "Nominativ    der     die    das      die\n"
                    "Dativ        DEM     DER    DEM      DENEN\n"
                    "Er ist der Kollege, DEM ich am meisten VERTRAUE.        (vertrauen + Dativ)\n"
                    "Die Kollegin, DER du das System erklärt HAST, …        (jemandem etwas erklären)\n"
                    "Con preposición:  die Kollegen, MIT DENEN er jeden Tag arbeitet\n"
                    "El verbo conjugado va al final de la relativa."),
            erklaerung_es=(
                "El pronombre relativo toma el género y el número del sustantivo al que se refiere, pero el caso lo decide "
                "el verbo (o la preposición) de la propia relativa. Si el verbo pide Dativ (vertrauen, helfen, gefallen…) "
                "o la persona recibe algo (erklären, zeigen, geben), el relativo va en Dativ: dem (masculino y neutro), "
                "der (femenino), denen (plural). "
                "Con preposiciones de Dativ (mit, bei, von, zu…) la preposición va delante: «der Kollege, von dem …». "
                "En español: «el compañero en quien más confío», «la compañera a la que le explicaste el sistema». "
                "Ojo: el plural es denen, no den."),
            beispiele=[
                "die Kollegen vor, mit denen er jeden Tag arbeitet",
                "eine Ingenieurin, der KIRA sehr gut gefällt",
                "Die Kollegin, der du das System erklärt hast",
                "Er ist der Kollege, dem ich am meisten vertraue.",
                "Ich bin der Kollege, von dem du alles über Fußball gelernt hast!",
            ],
            fehler=[
                dict(falsch="Er ist der Kollege, den ich am meisten vertraue.", richtig="Er ist der Kollege, dem ich am meisten vertraue.",
                     warum="vertrauen pide Dativ → dem."),
                dict(falsch="die Kollegen, mit den er arbeitet", richtig="die Kollegen, mit denen er arbeitet",
                     warum="El relativo en Dativ plural es denen."),
                dict(falsch="der Kollege, dem ich vertraue am meisten", richtig="der Kollege, dem ich am meisten vertraue",
                     warum="En la relativa, el verbo conjugado va al final."),
            ],
        ),
        dict(
            id="k-verben-dativ",
            titel="Verben mit Dativ: helfen, gefallen, vertrauen …",
            muster=("jemandem: helfen · danken · antworten · gefallen · gehören · glauben · vertrauen · widersprechen · zuhören · fehlen\n"
                    "Carlos hilft DEM Praktikanten.          Wem hilft Carlos? – Dem Praktikanten.\n"
                    "Die Taschenlampe gehört IHM.            KIRA gefällt IHR.\n"
                    "mir · dir · ihm · ihr · uns · euch · ihnen / Ihnen"),
            erklaerung_es=(
                "Algunos verbos llevan el complemento en Dativ aunque en español parezca un complemento directo: "
                "«Jetzt helfe ich dir» (te ayudo), «Ich danke Ihnen» (le doy las gracias). Se pregunta con wem. "
                "Con gefallen, gehören y fehlen, la cosa es el sujeto y la persona va en Dativ: «KIRA gefällt ihr» (a ella le gusta KIRA), "
                "«Die Taschenlampe gehört ihm» (la linterna es suya), «Dem Lager fehlt Fett» (al rodamiento le falta grasa). "
                "glauben lleva Dativ con personas o fuentes («Ich glaube dem Tablet nicht»), pero Akkusativ con lo que se dice "
                "(«Das glaube ich nicht»). Apréndelos siempre con «jemandem»: jemandem helfen, jemandem vertrauen."),
            beispiele=[
                "Jetzt helfe ich dir.",
                "Die gehört Mehmet.",
                "Ich glaube dem Tablet nicht",
                "Ich vertraue den Daten.",
                "Entschuldigung, aber ich muss Ihnen widersprechen.",
                "Ich danke Ihnen.",
            ],
            fehler=[
                dict(falsch="Ich danke dich.", richtig="Ich danke dir.",
                     warum="danken pide Dativ: dir."),
                dict(falsch="Die Kontrollrunde gefällt sie nicht.", richtig="Die Kontrollrunde gefällt ihr nicht.",
                     warum="Con gefallen, la persona va en Dativ: ihr."),
                dict(falsch="Wen hilfst du?", richtig="Wem hilfst du?",
                     warum="helfen pide Dativ, así que la pregunta es wem."),
            ],
        ),
        dict(
            id="k-n-dekl",
            titel="N-Deklination: der Praktikant → dem Praktikanten",
            muster=("            Nom.              Akk.                Dat.                Gen.\n"
                    "singular    der Praktikant    den PraktikantEN    dem PraktikantEN    des PraktikantEN\n"
                    "            der Kollege       den KollegeN        dem KollegeN        des KollegeN\n"
                    "            der Herr          den HerrN           dem HerrN           des HerrN\n"
                    "¿Cuáles? masculinos de persona en -e (Kollege, Kunde, Junge) y en -ant, -ent, -ist\n"
                    "(Praktikant, Student, Polizist); además Mensch, Herr, Nachbar."),
            erklaerung_es=(
                "Un grupo de sustantivos masculinos añade -n o -en en todos los casos menos en el Nominativ singular: "
                "«Carlos zeigt dem Praktikanten die Halle», «Ich muss zu Herrn Brenner». "
                "Son sobre todo nombres de persona que acaban en -e (der Kollege, der Kunde, der Junge) o en -ant, -ent, -ist "
                "(der Praktikant, der Student, der Polizist), y unos pocos más: der Mensch, der Herr, der Nachbar. "
                "Herr añade solo -n en singular (Herrn) y -en en plural (Herren). Por eso en una carta se escribe "
                "«Sehr geehrter Herr Brenner», pero el sobre va «an Herrn Brenner». "
                "Truco: si el artículo ya no es der (den, dem, des), el sustantivo lleva -(e)n."),
            beispiele=[
                "können Sie dem Praktikanten heute die Halle zeigen?",
                "Ich muss gleich zu Herrn Brenner.",
                "Wir haben einen Termin mit einem wichtigen Kunden.",
                "In der Pause stellt Carlos dem Studenten die Kollegen vor",
                "Heute erklärt er einem Praktikanten die Halle",
            ],
            fehler=[
                dict(falsch="Carlos zeigt dem Praktikant die Halle.", richtig="Carlos zeigt dem Praktikanten die Halle.",
                     warum="Praktikant es de la N-Deklination: dem Praktikanten."),
                dict(falsch="Ich gehe zu Herr Brenner.", richtig="Ich gehe zu Herrn Brenner.",
                     warum="zu + Dativ; Herr → Herrn."),
                dict(falsch="Kennst du den neuen Kollege?", richtig="Kennst du den neuen Kollegen?",
                     warum="Kollege en Akkusativ → Kollegen."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Der Praktikant",
            absaetze=[
                P("Anfang Februar ist es in Stuttgart grau und kalt. An einem Montagmorgen steht ein junger Mann vor der Werkstatt. "
                  "Er ist sehr groß, trägt eine Brille und hält einen Helm in der Hand. „Hallo, ich bin Tim. Ich bin der neue Praktikant.“",
                  "A principios de febrero, en Stuttgart está gris y hace frío. Un lunes por la mañana hay un joven delante del taller. "
                  "Es muy alto, lleva gafas y tiene un casco en la mano. —Hola, soy Tim. Soy el nuevo becario."),
                P("Frau Krüger begrüßt ihn und dreht sich dann zu Carlos. „Herr García, können Sie dem Praktikanten heute die Halle zeigen? "
                  "Ich muss gleich zu Herrn Brenner. Wir haben einen Termin mit einem wichtigen Kunden.“ Carlos nickt.",
                  "La señora Krüger lo saluda y luego se vuelve hacia Carlos. —Señor García, ¿puede enseñarle hoy la nave al becario? "
                  "Ahora mismo tengo que ir a ver al señor Brenner. Tenemos una cita con un cliente importante. Carlos asiente."),
                P("Tim studiert Elektrotechnik an der Hochschule in Esslingen. Er ist neugierig, hört Carlos genau zu. Carlos antwortet ihm geduldig. Er erinnert sich gut an seinen eigenen ersten Tag.",
                  "Tim estudia Ingeniería Eléctrica en la universidad de ciencias aplicadas de Esslingen. Es curioso, escucha a Carlos "
                  "con atención. Carlos le contesta con paciencia. Se acuerda bien de su propio primer día."),
                P("In der Pause stellt Carlos dem Studenten die Kollegen vor, mit denen er jeden Tag arbeitet. Mehmet gibt dem jungen Mann "
                  "die Hand. „Willkommen. Frag ruhig, wenn du etwas nicht weißt.“ Jonas will sofort wissen: „Für welchen Verein bist du?“ – "
                  "„Für den VfB.“ Jonas stöhnt. „Noch einer!“",
                  "En la pausa, Carlos le presenta al estudiante los compañeros con los que trabaja cada día. Mehmet le da la mano "
                  "al joven. —Bienvenido. Pregunta tranquilo si no sabes algo. Jonas quiere saber enseguida: —¿De qué equipo eres? "
                  "—Del VfB. Jonas resopla. —¡Otro más!"),
                P("Am Nachmittag erklärt Carlos dem Praktikanten den großen Schaltschrank der Linie 3. Tim ist begeistert. "
                  "„Danke, dass du mir so viel zeigst.“ Carlos lacht. „Mir haben am Anfang auch alle geholfen. Jetzt helfe ich dir.“",
                  "Por la tarde, Carlos le explica al becario el gran armario eléctrico de la línea 3. Tim está entusiasmado. "
                  "—Gracias por enseñarme tanto. Carlos se ríe. —Al principio a mí también me ayudaron todos. Ahora te ayudo yo."),
            ],
            saetze=[
                L("Können Sie dem [Praktikanten] die Halle zeigen?", falsch=["Praktikant", "Praktikante", "Praktikants"],
                  hinweis="der Praktikant es de la N-Deklination: en Dativ → dem Praktikanten.",
                  es="¿Puede enseñarle la nave al becario?", gram=ND, neu=True),
                L("Ich muss gleich zu [Herrn] Brenner.", falsch=["Herr", "Herren", "Herrem"],
                  hinweis="zu + Dativ; Herr → Herrn (N-Deklination, en singular solo -n).",
                  es="Ahora mismo tengo que ir a ver al señor Brenner.", gram=ND, neu=True),
                S("Carlos | stellt | dem Studenten | die Kollegen | vor.",
                  es="Carlos le presenta los compañeros al estudiante.", gram=ND, neu=True),
                L("Jetzt helfe ich [dir].", falsch=["dich", "du", "dein"],
                  hinweis="helfen pide Dativ → dir.",
                  es="Ahora te ayudo yo.", gram=VD, neu=True),
                L("Tim hält einen Helm in [der] Hand.", falsch=["die", "den", "dem"],
                  hinweis="in + Dativ (¿dónde?); die Hand (femenino) → der Hand.",
                  es="Tim tiene un casco en la mano.", gram=KAS, neu=False),
                S("Mehmet | gibt | dem jungen Mann | die Hand.",
                  es="Mehmet le da la mano al joven.", gram=KAS, neu=False),
            ],
        ),
        dict(
            titel="Die neue Ingenieurin",
            absaetze=[
                P("Am Mittwoch gibt es eine kurze Besprechung in Frau Krügers Büro. Neben Lena sitzt eine Frau, die Carlos noch nicht kennt. "
                  "Sie ist etwa dreißig, hat rote Locken und spricht sehr schnell. „Das ist Frau Berger“, sagt Frau Krüger. "
                  "„Sie kommt aus Hamburg und ist unsere neue Ingenieurin für die Produktion.“",
                  "El miércoles hay una reunión corta en el despacho de la señora Krüger. Al lado de Lena hay una mujer a la que Carlos "
                  "todavía no conoce. Tiene unos treinta años, el pelo rojo y rizado y habla muy deprisa. —Esta es la señora Berger "
                  "—dice la señora Krüger—. Viene de Hamburgo y es nuestra nueva ingeniera de producción."),
                P("Lena erklärt die Neuigkeiten. Seit letzter Woche laufen die neuen Sensoren aus München, und die Software ist angepasst. "
                  "KIRA merkt jetzt auch, wenn ein Wert zu lange gleich bleibt.",
                  "Lena explica las novedades. Desde la semana pasada funcionan los sensores nuevos de Múnich, y el software está adaptado. "
                  "Ahora KIRA también se da cuenta cuando un valor se queda igual demasiado tiempo."),
                P("Schon nach zehn Minuten ist klar: Frau Berger ist eine Ingenieurin, der KIRA sehr gut gefällt. „Ein tolles System“, "
                  "sagt sie. „Die neuen Sensoren sind viel genauer als die alten. Mit diesen Daten brauchen wir die Kontrollrunde "
                  "am Freitag nicht mehr. Das spart jede Woche vier Stunden.“",
                  "A los diez minutos ya está claro: la señora Berger es una ingeniera a la que le gusta mucho KIRA. —Un sistema "
                  "estupendo —dice—. Los sensores nuevos son mucho más precisos que los antiguos. Con estos datos ya no necesitamos "
                  "la ronda de control de los viernes. Eso ahorra cuatro horas cada semana."),
                P("Carlos schaut zu Lena, aber Lena sagt nichts. Carlos möchte etwas sagen. Er sucht die richtigen Wörter, "
                  "doch dann ist die Besprechung schon vorbei.",
                  "Carlos mira a Lena, pero Lena no dice nada. Carlos quiere decir algo. Busca las palabras adecuadas, "
                  "pero entonces la reunión ya ha terminado."),
                P("Auf dem Flur sagt er zu Lena: „Die Kollegin, der du das System erklärt hast, will die Kontrollrunde abschaffen. "
                  "Gefällt dir das?“ Lena seufzt. „Nein. Aber sie ist neu und voller Ideen. Gib ihr ein bisschen Zeit.“",
                  "En el pasillo, le dice a Lena: —La compañera a la que le explicaste el sistema quiere suprimir la ronda de control. "
                  "¿Te parece bien? Lena suspira. —No. Pero es nueva y está llena de ideas. Dale un poco de tiempo."),
            ],
            saetze=[
                L("Frau Berger ist eine Ingenieurin, [der] KIRA sehr gut gefällt.", falsch=["die", "den", "dem"],
                  hinweis="gefallen pide Dativ; die Ingenieurin (femenino) → der.",
                  es="La señora Berger es una ingeniera a la que le gusta mucho KIRA.", gram=RD + VD, neu=True),
                L("Die Kollegin, [der] du das System erklärt hast, ist neu.", falsch=["die", "den", "denen"],
                  hinweis="jemandem etwas erklären: la persona va en Dativ; die Kollegin → der.",
                  es="La compañera a la que le explicaste el sistema es nueva.", gram=RD, neu=True),
                S("das ist | die Kollegin, | der | Lena | das System | erklärt hat.",
                  es="Esa es la compañera a la que Lena le ha explicado el sistema.", gram=RD, neu=True),
                L("KIRA gefällt [ihr] sehr gut.", falsch=["sie", "ihn", "ihre"],
                  hinweis="gefallen: la persona a la que le gusta algo va en Dativ → ihr.",
                  es="A ella le gusta mucho KIRA.", gram=VD, neu=True),
                L("Die neuen Sensoren sind [genauer] als die alten.", falsch=["genau", "genauere", "genauen"],
                  hinweis="Tras sein, el comparativo va sin terminación: genauer (als …).",
                  es="Los sensores nuevos son más precisos que los antiguos.", gram=KOMP, neu=False),
                L("Gib [ihr] ein bisschen Zeit.", falsch=["sie", "ihre", "ihn"],
                  hinweis="geben: la persona que recibe algo va en Dativ → ihr.",
                  es="Dale un poco de tiempo.", gram=KAS, neu=False),
            ],
        ),
        dict(
            titel="Streit an der Linie 3",
            absaetze=[
                P("Am Freitag ist die Kontrollrunde. Carlos, Mehmet und Tim gehen mit Taschenlampen von Maschine zu Maschine. "
                  "Tim findet eine alte Lampe auf einem Regal. „Wem gehört die?“ – „Die gehört Mehmet“, sagt Carlos. "
                  "„Er benutzt sie seit fünfzehn Jahren.“",
                  "El viernes toca la ronda de control. Carlos, Mehmet y Tim van con linternas de máquina en máquina. "
                  "Tim encuentra una linterna vieja en una estantería. —¿De quién es? —Es de Mehmet —dice Carlos—. "
                  "La usa desde hace quince años."),
                P("Da kommt Frau Berger mit ihrem Tablet. „Sehen Sie? Alles grün. Die Runde können Sie sich sparen.“ "
                  "Mehmet bleibt bei Motor 2 stehen und hört genau hin. „Ich glaube dem Tablet nicht“, sagt er ruhig. "
                  "„Der Motor klingt nicht gut.“ Frau Berger lächelt. „Ich vertraue den Daten. Daten lügen nicht.“",
                  "En ese momento llega la señora Berger con su tableta. —¿Lo ven? Todo en verde. Pueden ahorrarse la ronda. "
                  "Mehmet se para junto al motor 2 y escucha con atención. —No me creo lo que dice la tableta —dice tranquilo—. "
                  "El motor no suena bien. La señora Berger sonríe. —Yo me fío de los datos. Los datos no mienten."),
                P("Jetzt kann Carlos nicht mehr schweigen. „Entschuldigung, aber ich muss Ihnen widersprechen. Im Dezember hat KIRA "
                  "uns auch nicht gewarnt. Die Daten waren falsch, aber Mehmet hat den Fehler gehört.“",
                  "Ahora Carlos ya no puede quedarse callado. —Perdone, pero tengo que llevarle la contraria. En diciembre KIRA "
                  "tampoco nos avisó. Los datos estaban mal, pero Mehmet oyó el fallo."),
                P("Frau Berger sieht ihn überrascht an. Tim öffnet das Gehäuse, und Carlos leuchtet mit der Lampe hinein. "
                  "Ein Lager ist fast trocken: Ihm fehlt Fett. Das kann KIRA noch nicht messen.",
                  "La señora Berger lo mira sorprendida. Tim abre la carcasa y Carlos alumbra dentro con la linterna. "
                  "Un rodamiento está casi seco: le falta grasa. Eso KIRA todavía no lo puede medir."),
                P("Frau Berger ist eine Weile still. Dann sagt sie: „Okay. Da haben Sie recht. Ich danke Ihnen.“ Am Nachmittag entscheidet "
                  "Frau Krüger: Die Kontrollrunde bleibt. „Mehmets Ohren sind manchmal besser als jeder Sensor“, sagt sie. "
                  "Mehmet sagt nichts, aber er klopft Carlos auf die Schulter.",
                  "La señora Berger se queda un rato callada. Luego dice: —Vale. En eso tiene razón. Se lo agradezco. Por la tarde decide "
                  "la señora Krüger: la ronda de control se queda. —Los oídos de Mehmet a veces son mejores que cualquier sensor —dice. "
                  "Mehmet no dice nada, pero le da una palmada en el hombro a Carlos."),
            ],
            saetze=[
                L("Ich glaube [dem] Tablet nicht.", falsch=["das", "den", "der"],
                  hinweis="glauben + Dativ (a una persona o una fuente); das Tablet → dem Tablet.",
                  es="No me creo lo que dice la tableta.", gram=VD, neu=True),
                L("Ich muss [Ihnen] widersprechen.", falsch=["Sie", "Ihr", "Ihre"],
                  hinweis="widersprechen pide Dativ → Ihnen.",
                  es="Tengo que llevarle la contraria.", gram=VD, neu=True),
                L("Die Taschenlampe gehört [ihm].", falsch=["ihn", "er", "sein"],
                  hinweis="gehören: la persona (el dueño) va en Dativ → ihm.",
                  es="La linterna es suya.", gram=VD, neu=True),
                S("ich | danke | Ihnen | für Ihre Hilfe.",
                  "Für Ihre Hilfe danke ich Ihnen.",
                  es="Le agradezco su ayuda.", gram=VD, neu=True),
                L("Mehmets Ohren sind [besser] als jeder Sensor.", falsch=["gut", "bessere", "guter"],
                  hinweis="gut → besser; tras sein, sin terminación.",
                  es="Los oídos de Mehmet son mejores que cualquier sensor.", gram=KOMP, neu=False),
                S("Mehmet | klopft | Carlos | auf die Schulter.",
                  es="Mehmet le da una palmada en el hombro a Carlos.", gram=KAS, neu=False),
            ],
        ),
        dict(
            titel="Feierabend",
            absaetze=[
                P("Nach der Arbeit gehen Carlos, Jonas und Tim noch in die Kneipe neben der Firma. Tim bestellt eine Apfelschorle, "
                  "die anderen ein Bier. Draußen regnet es, aber drinnen ist es warm und laut.",
                  "Después del trabajo, Carlos, Jonas y Tim van todavía al bar de al lado de la empresa. Tim pide un mosto con gas; "
                  "los otros, una cerveza. Fuera llueve, pero dentro hace calor y hay ruido."),
                P("„Darf ich dich etwas fragen?“, sagt Tim zu Carlos. „Wem vertraust du hier am meisten?“ Carlos überlegt nicht lange. "
                  "„Mehmet. Er ist der Kollege, dem ich am meisten vertraue. Am Anfang hat er kaum mit mir gesprochen. "
                  "Heute ist er mein bester Lehrer.“",
                  "—¿Puedo preguntarte algo? —le dice Tim a Carlos—. ¿En quién confías más aquí? Carlos no se lo piensa mucho. "
                  "—En Mehmet. Es el compañero en quien más confío. Al principio casi no hablaba conmigo. "
                  "Hoy es mi mejor profesor."),
                P("Jonas tut beleidigt. „Und ich? Ich bin der Kollege, von dem du alles über Fußball gelernt hast!“ Alle lachen.",
                  "Jonas se hace el ofendido. —¿Y yo qué? ¡Soy el compañero del que lo has aprendido todo sobre fútbol! Todos se ríen."),
                P("Dann erzählt Tim von seinem Studium. Er ist oft unsicher. „Manchmal glaube ich, Ingenieure wie Frau Berger sind klüger "
                  "als wir alle.“ Carlos schüttelt den Kopf. „Sie weiß mehr über Software. Mehmet weiß mehr über Motoren. "
                  "Und du stellst bessere Fragen als wir. Wir brauchen alle.“",
                  "Luego Tim habla de sus estudios. A menudo se siente inseguro. —A veces creo que los ingenieros como la señora Berger "
                  "son más listos que todos nosotros. Carlos niega con la cabeza. —Ella sabe más de software. Mehmet sabe más de motores. "
                  "Y tú haces mejores preguntas que nosotros. Los necesitamos a todos."),
                P("Auf dem Heimweg denkt Carlos an den September. Damals hat er niemanden gekannt, und in Besprechungen hat er geschwiegen. "
                  "Heute erklärt er einem Praktikanten die Halle und widerspricht sogar einer Ingenieurin. Er lächelt im Regen.",
                  "De camino a casa, Carlos piensa en septiembre. Entonces no conocía a nadie y en las reuniones se quedaba callado. "
                  "Hoy le explica la nave a un becario e incluso le lleva la contraria a una ingeniera. Sonríe bajo la lluvia."),
            ],
            saetze=[
                L("Er ist der Kollege, [dem] ich am meisten vertraue.", falsch=["den", "der", "denen"],
                  hinweis="vertrauen pide Dativ; der Kollege (masculino) → dem.",
                  es="Es el compañero en quien más confío.", gram=RD + VD, neu=True),
                L("Ich bin der Kollege, von [dem] du alles über Fußball gelernt hast.", falsch=["den", "der", "denen"],
                  hinweis="von + Dativ; der Kollege → von dem.",
                  es="Soy el compañero del que lo has aprendido todo sobre fútbol.", gram=RD, neu=True),
                S("heute | erklärt | er | einem Praktikanten | die Halle.",
                  "Er erklärt heute einem Praktikanten die Halle.",
                  es="Hoy le explica la nave a un becario.", gram=ND, neu=True),
                L("[wem] vertraust du hier am meisten?", falsch=["wen", "wer", "wessen"],
                  hinweis="vertrauen pide Dativ, así que se pregunta con wem.",
                  es="¿En quién confías más aquí?", gram=VD, neu=True),
                L("Du stellst [bessere] Fragen als wir.", falsch=["besser", "besseren", "gute"],
                  hinweis="Delante del sustantivo, el comparativo lleva terminación: bessere Fragen (plural sin artículo → -e).",
                  es="Haces mejores preguntas que nosotros.", gram=KOMP, neu=False),
                L("Frau Berger weiß [mehr] über Software.", falsch=["mehre", "mehrere", "meiste"],
                  hinweis="viel → mehr; mehr no se declina nunca.",
                  es="La señora Berger sabe más de software.", gram=KOMP, neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Die Kollegen, mit [denen] Carlos arbeitet, sind nett.", falsch=["den", "dem", "die"],
          hinweis="mit + Dativ plural → denen (no den).",
          es="Los compañeros con los que trabaja Carlos son simpáticos.", gram=RD, neu=True),
        L("Wir haben einen Termin mit einem wichtigen [Kunden].", falsch=["Kunde", "Kunds", "Kundem"],
          hinweis="der Kunde es de la N-Deklination: mit einem Kunden.",
          es="Tenemos una cita con un cliente importante.", gram=ND, neu=True),
        S("Tim | hört | Carlos | genau | zu.",
          es="Tim escucha con atención a Carlos.", gram=VD, neu=True),
        L("Carlos antwortet [dem] Praktikanten geduldig.", falsch=["den", "der", "das"],
          hinweis="antworten pide Dativ: dem Praktikanten (con -en por la N-Deklination).",
          es="Carlos le contesta al becario con paciencia.", gram=VD + ND, neu=True),
        L("Carlos zeigt Tim [den] Schaltschrank.", falsch=["dem", "der", "des"],
          hinweis="zeigen: la cosa que se enseña va en Akkusativ → den Schaltschrank.",
          es="Carlos le enseña a Tim el armario eléctrico.", gram=KAS, neu=False),
        L("Jonas trinkt mit [seinen] Kollegen ein Bier.", falsch=["seine", "seiner", "sein"],
          hinweis="mit + Dativ plural → seinen Kollegen.",
          es="Jonas se toma una cerveza con sus compañeros.", gram=KAS, neu=False),
        L("Tim ist [größer] als Carlos.", falsch=["großer", "größere", "groß"],
          hinweis="groß → größer (con Umlaut), sin terminación tras sein.",
          es="Tim es más alto que Carlos.", gram=KOMP, neu=False),
        S("Frau Berger | hat | mehr Erfahrung | mit KI | als Tim.",
          es="La señora Berger tiene más experiencia con IA que Tim.", gram=KOMP, neu=False),
    ],
    wortschatz=[
        W("der", "Praktikant", "Praktikanten", "becario, persona en prácticas", "Ich bin der neue Praktikant."),
        W("die", "Hochschule", "Hochschulen", "universidad (de ciencias aplicadas)", "Tim studiert an der Hochschule in Esslingen."),
        W("", "neugierig", "", "curioso", "Er ist neugierig und hört Carlos genau zu."),
        W("", "geduldig", "", "paciente; con paciencia", "Carlos antwortet ihm geduldig."),
        W("", "sich erinnern an (+ Akk.)", "", "acordarse de", "Er erinnert sich gut an seinen eigenen ersten Tag."),
        W("die", "Ingenieurin", "Ingenieurinnen", "ingeniera", "Sie ist unsere neue Ingenieurin für die Produktion."),
        W("die", "Kontrollrunde", "Kontrollrunden", "ronda de control", "Die Kontrollrunde bleibt."),
        W("", "abschaffen", "", "suprimir, eliminar", "Sie will die Kontrollrunde abschaffen."),
        W("die", "Taschenlampe", "Taschenlampen", "linterna", "Sie gehen mit Taschenlampen von Maschine zu Maschine."),
        W("", "vertrauen (+ Dat.)", "", "confiar en", "Er ist der Kollege, dem ich am meisten vertraue."),
        W("", "widersprechen (+ Dat.)", "", "llevar la contraria, contradecir", "Ich muss Ihnen widersprechen."),
        W("das", "Lager", "Lager", "1. almacén · 2. rodamiento (= Kugellager, en una máquina)", "Die Teile liegen im Lager. – Ein Lager ist fast trocken: Ihm fehlt Fett."),
        W("das", "Fett", "Fette", "grasa", "Ihm fehlt Fett."),
        W("die", "Kneipe", "Kneipen", "bar, taberna", "Sie gehen noch in die Kneipe neben der Firma."),
        W("", "beleidigt", "", "ofendido", "Jonas tut beleidigt."),
    ],
)
