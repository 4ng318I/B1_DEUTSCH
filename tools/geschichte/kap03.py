"""Kapitel 3 – Die KI kommt. Neu: Futur I, obwohl. Wiederholung: Adjektivdeklination, deshalb / da."""
from bausteine import S, L, K, P, W

FUT = ["k-futur"]
OBW = ["k-obwohl"]
ADJ = ["k-adjektiv"]
DD = ["k-deshalb-da"]

KAPITEL = dict(
    id="kap03", nr=3, titel="Die KI kommt", es="Llega la IA", zeit="Oktober", emoji="🤖",
    wiederholung=["k-adjektiv", "k-deshalb-da"],
    regeln=[
        dict(
            id="k-futur",
            titel="Futur I: werden + Infinitiv",
            muster=("Posición 2: werden … final: infinitivo\n"
                    "Das System WIRD uns HELFEN.\n"
                    "ich werde · du wirst · er/sie/es wird · wir werden · ihr werdet · sie/Sie werden\n"
                    "Pregunta:     WERDEN Sie in fünf Jahren hier ARBEITEN?\n"
                    "Subordinada:  …, dass niemand seinen Arbeitsplatz VERLIEREN WIRD.\n"
                    "Hablado, con expresión de tiempo:  Nächste Woche SCHREIBEN wir einen Test.   (Präsens)\n"
                    "Predicción / promesa / suposición: Sie WERDEN ihn bestimmt SCHAFFEN.        (Futur I)"),
            erklaerung_es=(
                "El Futur I se forma con werden conjugado en posición 2 y el infinitivo al final, igual que un verbo modal. "
                "Importante: en el alemán hablado, el futuro se dice casi siempre en presente + una expresión de tiempo "
                "(morgen, nächste Woche, ab November): «Nächste Woche schreiben wir einen Test». "
                "El Futur I se usa sobre todo para predicciones («In zehn Jahren wird sie uns ganz ersetzen»), "
                "promesas («Niemand wird seinen Arbeitsplatz verlieren») y suposiciones, a menudo con bestimmt o wohl "
                "(«Sie werden ihn bestimmt schaffen»). Por eso suena más seguro, más serio u oficial, como en el discurso de Herr Brenner. "
                "En una subordinada, werden va al final, detrás del infinitivo. "
                "No lo confundas con werden + sustantivo/adjetivo, que significa «hacerse, ponerse»: «Er wird rot» (se pone rojo)."),
            beispiele=[
                "Ab November wird ein neues System in der Produktion arbeiten.",
                "Niemand wird seinen Arbeitsplatz verlieren.",
                "Sie wird das Projekt leiten.",
                "Wir werden Probleme früher erkennen.",
                "Aber Herr Brenner hat gesagt, dass niemand seinen Arbeitsplatz verlieren wird.",
                "In fünf Jahren werde ich besser Deutsch sprechen.",
                "Nächste Woche schreiben wir einen Test.",
                "Sie werden ihn bestimmt schaffen.",
            ],
            fehler=[
                dict(falsch="KIRA wird überwacht die Maschinen.", richtig="KIRA wird die Maschinen überwachen.",
                     warum="Con werden, el segundo verbo va en infinitivo y al final."),
                dict(falsch="Du wirdst das sehen.", richtig="Du wirst das sehen.",
                     warum="werden es irregular: du wirst, er wird."),
                dict(falsch="…, dass niemand wird seinen Arbeitsplatz verlieren.", richtig="…, dass niemand seinen Arbeitsplatz verlieren wird.",
                     warum="En la subordinada, el verbo conjugado (wird) va al final."),
            ],
        ),
        dict(
            id="k-obwohl",
            titel="obwohl: Gegensatz mit Verb am Ende",
            muster=("OBWOHL + … + VERBO AL FINAL\n"
                    "Obwohl er müde IST, FÄHRT er zum Kurs.        (subordinada delante → la principal empieza por el verbo)\n"
                    "Er fährt zum Kurs, obwohl er müde IST.\n"
                    "Compara: Er ist müde. TROTZDEM fährt er zum Kurs.   (trotzdem + verbo)"),
            erklaerung_es=(
                "obwohl significa «aunque» y presenta algo que normalmente impediría lo que pasa en la oración principal. "
                "Es una conjunción subordinante, como weil: el verbo conjugado va al final de su frase. "
                "Si la frase con obwohl va primero, ocupa la posición 1 y la principal empieza por el verbo: "
                "«Obwohl er müde ist, fährt er zum Kurs». "
                "La misma idea se puede decir con trotzdem en la oración principal («Er ist müde. Trotzdem fährt er zum Kurs»); "
                "trotzdem no manda el verbo al final, sino que va seguido de él. "
                "No confundas obwohl con weil: weil da la causa, obwohl da lo contrario de lo esperado."),
            beispiele=[
                "Obwohl sie erst um neun beginnt, ist die Kantine schon um Viertel vor voll.",
                "Obwohl er sonst kaum mit Carlos spricht, sagt er heute plötzlich",
                "Obwohl ich jede Maschine kenne, hat mich niemand nach meiner Meinung gefragt.",
                "Obwohl er lieber auf dem Sofa liegen möchte, fährt er mit dem Fahrrad zur Volkshochschule.",
            ],
            fehler=[
                dict(falsch="Obwohl er ist müde, fährt er zum Kurs.", richtig="Obwohl er müde ist, fährt er zum Kurs.",
                     warum="obwohl manda el verbo conjugado al final."),
                dict(falsch="Obwohl er müde ist, er fährt zum Kurs.", richtig="Obwohl er müde ist, fährt er zum Kurs.",
                     warum="Tras la subordinada viene directamente el verbo de la principal."),
                dict(falsch="Er ist müde, obwohl fährt er zum Kurs.", richtig="Er ist müde. Trotzdem fährt er zum Kurs.",
                     warum="Con el verbo justo detrás se necesita trotzdem, no obwohl."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Die Betriebsversammlung",
            absaetze=[
                P("Es ist Mitte Oktober. Die Blätter im Park sind schon gelb und rot, und morgens ist es neblig. "
                  "An diesem Montag gibt es um neun Uhr eine Betriebsversammlung in der Kantine. Obwohl sie erst um neun beginnt, "
                  "ist die Kantine schon um Viertel vor voll. Alle wollen wissen: Was ist so wichtig?",
                  "Es mediados de octubre. Las hojas del parque ya están amarillas y rojas, y por las mañanas hay niebla. "
                  "Este lunes, a las nueve, hay una asamblea de personal en el comedor. Aunque no empieza hasta las nueve, "
                  "a las nueve menos cuarto el comedor ya está lleno. Todos quieren saber qué es tan importante."),
                P("Herr Brenner, der Geschäftsführer, ist ein großer Mann mit grauem Bart. Er spricht langsam und deutlich. "
                  "„Liebe Kolleginnen und Kollegen, die Firma wird in diesem Winter einen großen Schritt machen. "
                  "Ab November wird ein neues System in der Produktion arbeiten: eine künstliche Intelligenz.“",
                  "El señor Brenner, el director, es un hombre alto con barba gris. Habla despacio y claro. "
                  "—Queridas compañeras y compañeros: este invierno la empresa va a dar un gran paso. "
                  "A partir de noviembre trabajará en la producción un sistema nuevo: una inteligencia artificial."),
                P("Im Raum beginnen leise Gespräche. Herr Brenner hebt die Hand. „Keine Sorge. Niemand wird seinen Arbeitsplatz verlieren. "
                  "Das System wird uns helfen. Es wird uns nicht ersetzen.“",
                  "En la sala empiezan conversaciones en voz baja. El señor Brenner levanta la mano. —No se preocupen. "
                  "Nadie va a perder su puesto de trabajo. El sistema nos ayudará. No nos sustituirá."),
                P("Dann stellt er eine junge Frau mit kurzen schwarzen Haaren vor. „Das ist Frau Vogt aus der IT. "
                  "Sie wird das Projekt leiten.“ Lena Vogt lächelt. „Das System heißt KIRA. "
                  "Ich werde es Ihnen in den nächsten Tagen an den Maschinen zeigen.“",
                  "Luego presenta a una mujer joven con el pelo corto y negro. —Esta es la señora Vogt, de informática. "
                  "Ella dirigirá el proyecto. Lena Vogt sonríe. —El sistema se llama KIRA. "
                  "En los próximos días se lo enseñaré junto a las máquinas."),
                P("Carlos schaut zu Mehmet. Er sitzt mit verschränkten Armen in der letzten Reihe und sagt kein Wort.",
                  "Carlos mira a Mehmet. Está sentado con los brazos cruzados en la última fila y no dice ni una palabra."),
            ],
            saetze=[
                L("Die Firma [wird] einen großen Schritt machen.", falsch=["werden", "wirst", "werde"],
                  hinweis="die Firma = sie (3.ª persona singular) → wird; el infinitivo (machen) va al final.",
                  es="La empresa va a dar un gran paso.", gram=FUT, neu=True),
                S("ab November | wird | ein neues System | in der Produktion | arbeiten.",
                  "Ein neues System wird ab November in der Produktion arbeiten.",
                  es="A partir de noviembre trabajará un sistema nuevo en la producción.", gram=FUT, neu=True),
                L("Niemand wird seinen Arbeitsplatz [verlieren].", falsch=["verliert", "verloren", "verlierst"],
                  hinweis="Futur I: werden + infinitivo al final → verlieren.",
                  es="Nadie va a perder su puesto de trabajo.", gram=FUT, neu=True),
                K("[Obwohl] die Versammlung erst um neun beginnt, ist die Kantine schon voll.", falsch=["weil", "trotzdem", "deshalb"],
                  warum="Algo inesperado y verbo al final (beginnt) → obwohl. trotzdem y deshalb no mandan el verbo al final; "
                        "weil no tiene sentido aquí.",
                  es="Aunque la asamblea no empieza hasta las nueve, el comedor ya está lleno.", gram=OBW, neu=True),
                L("Herr Brenner ist ein [großer] Mann.", falsch=["große", "großen", "großes"],
                  hinweis="ein + masculino en Nominativ → el adjetivo muestra el género: -er.",
                  es="El señor Brenner es un hombre alto.", gram=ADJ, neu=False),
                K("Herr Brenner spricht langsam, [deshalb] versteht Carlos alles.", falsch=["weil", "obwohl", "denn"],
                  warum="Consecuencia → deshalb, y justo detrás el verbo (versteht).",
                  es="El señor Brenner habla despacio, por eso Carlos lo entiende todo.", gram=DD, neu=False),
            ],
        ),
        dict(
            titel="KIRA an der Linie 3",
            absaetze=[
                P("Am Mittwoch steht Lena mit einem Tablet an der Linie 3. Carlos, Jonas und Mehmet stehen um sie herum. "
                  "„An jeder Maschine werden wir kleine Sensoren anbringen“, erklärt sie. „Sie messen die Temperatur, den Strom "
                  "und die Vibrationen. KIRA wird diese Daten Tag und Nacht analysieren.“",
                  "El miércoles, Lena está junto a la línea 3 con una tableta. Carlos, Jonas y Mehmet la rodean. "
                  "—En cada máquina colocaremos pequeños sensores —explica—. Miden la temperatura, la corriente "
                  "y las vibraciones. KIRA analizará esos datos día y noche."),
                P("„Und was passiert dann?“, fragt Jonas.",
                  "—¿Y qué pasa entonces? —pregunta Jonas."),
                P("„Wenn ein Wert ungewöhnlich ist, wird KIRA uns sofort warnen. Wir werden Probleme früher erkennen. "
                  "Deshalb wird die Linie seltener stehen.“",
                  "—Si un valor es raro, KIRA nos avisará enseguida. Detectaremos los problemas antes. "
                  "Por eso la línea se parará menos."),
                P("„Und wer bringt die Sensoren an?“, fragt Carlos. „Sie, Herr García. Sie sind Elektriker, "
                  "deshalb brauche ich Sie für die Installation. Jonas wird Ihnen helfen.“",
                  "—¿Y quién coloca los sensores? —pregunta Carlos. —Usted, señor García. Usted es electricista, "
                  "por eso le necesito para la instalación. Jonas le ayudará."),
                P("Jonas grinst. „Super. Dann werden wir bald berühmt.“ Mehmet schüttelt den Kopf. "
                  "„Eine Maschine, die auf Maschinen aufpasst“, murmelt er. „Was für eine Idee.“",
                  "Jonas sonríe de oreja a oreja. —Genial. Entonces pronto seremos famosos. Mehmet niega con la cabeza. "
                  "—Una máquina que vigila máquinas —murmura—. Vaya idea."),
                P("Lena hat ihn gehört. „Sie sind skeptisch? Das verstehe ich. Aber KIRA wird nie so gut zuhören wie Sie. "
                  "Eine Maschine merkt nicht, wenn ein Motor plötzlich anders klingt.“ Mehmet sagt nichts, aber er schaut sie überrascht an.",
                  "Lena lo ha oído. —¿Es usted escéptico? Lo entiendo. Pero KIRA nunca escuchará tan bien como usted. "
                  "Una máquina no se da cuenta de que un motor de repente suena distinto. Mehmet no dice nada, pero la mira sorprendido."),
                P("Carlos findet die Idee spannend. Da er die Sensoren selbst einbauen wird, will er alles genau verstehen. "
                  "Am Abend liest er noch lange die technische Anleitung, mit einem dicken Wörterbuch neben sich.",
                  "A Carlos la idea le parece emocionante. Como va a instalar él mismo los sensores, quiere entenderlo todo bien. "
                  "Por la noche se queda mucho rato leyendo las instrucciones técnicas, con un diccionario gordo al lado."),
            ],
            saetze=[
                L("KIRA [wird] die Daten Tag und Nacht analysieren.", falsch=["werden", "wirst", "ist"],
                  hinweis="KIRA = sie (singular) → wird + infinitivo al final.",
                  es="KIRA analizará los datos día y noche.", gram=FUT, neu=True),
                S("wir | werden | Probleme | früher | erkennen.",
                  es="Detectaremos los problemas antes.", gram=FUT, neu=True),
                S("an jeder Maschine | werden | wir | kleine Sensoren | anbringen.",
                  "Wir werden an jeder Maschine kleine Sensoren anbringen.",
                  es="En cada máquina colocaremos pequeños sensores.", gram=FUT, neu=True),
                L("Jonas wird Carlos [helfen].", falsch=["hilft", "geholfen", "hilfst"],
                  hinweis="Con werden, el otro verbo va en infinitivo: helfen.",
                  es="Jonas ayudará a Carlos.", gram=FUT, neu=True),
                S("da | er | die Sensoren | selbst einbauen wird, | will er alles verstehen.",
                  es="Como va a instalar él mismo los sensores, quiere entenderlo todo.", gram=DD, neu=False),
                L("Carlos liest die [technische] Anleitung.", falsch=["technischen", "technischer", "technisches"],
                  hinweis="die + femenino en Akkusativ → -e.",
                  es="Carlos lee las instrucciones técnicas.", gram=ADJ, neu=False),
            ],
        ),
        dict(
            titel="In der Pause",
            absaetze=[
                P("In der Mittagspause sitzt Carlos neben Mehmet in der Kantine. Mehmet isst schweigend seine Suppe. "
                  "Obwohl er sonst kaum mit Carlos spricht, sagt er heute plötzlich: „Und? Was denkst du über diese KI?“",
                  "En la pausa del mediodía, Carlos se sienta al lado de Mehmet en el comedor. Mehmet se toma la sopa en silencio. "
                  "Aunque normalmente casi no habla con Carlos, hoy de repente le dice: —¿Y? ¿Qué piensas de esa IA?"),
                P("Carlos überlegt. „Ich finde sie interessant. Sie wird uns viel Arbeit abnehmen.“",
                  "Carlos lo piensa. —Me parece interesante. Nos va a quitar mucho trabajo."),
                P("„Genau das ist das Problem“, sagt Mehmet. „Heute nimmt sie uns die Arbeit ab. "
                  "Und in zehn Jahren wird sie uns ganz ersetzen.“",
                  "—Ese es justo el problema —dice Mehmet—. Hoy nos quita el trabajo. "
                  "Y dentro de diez años nos sustituirá del todo."),
                P("„Aber Herr Brenner hat gesagt, dass niemand seinen Arbeitsplatz verlieren wird.“",
                  "—Pero el señor Brenner ha dicho que nadie va a perder su puesto de trabajo."),
                P("Mehmet lacht kurz. „Das sagen Chefs immer. Ich arbeite seit zwanzig Jahren hier. "
                  "Obwohl ich jede Maschine kenne, hat mich niemand nach meiner Meinung gefragt.“",
                  "Mehmet suelta una risa breve. —Eso lo dicen siempre los jefes. Llevo veinte años trabajando aquí. "
                  "Aunque conozco cada máquina, nadie me ha pedido mi opinión."),
                P("Jetzt versteht Carlos ihn besser. Mehmet hat keine Angst vor der Technik. Er ist enttäuscht, "
                  "weil ihn niemand gefragt hat. „Sprich doch mit Lena“, sagt Carlos vorsichtig. „Sie wird dir bestimmt zuhören.“",
                  "Ahora Carlos lo entiende mejor. Mehmet no tiene miedo a la tecnología. Está decepcionado "
                  "porque nadie le ha preguntado. —Habla con Lena —dice Carlos con cuidado—. Seguro que te escuchará."),
                P("Mehmet steht auf und bringt sein Tablett weg. „Mal sehen“, sagt er nur.",
                  "Mehmet se levanta y lleva su bandeja. —Ya veremos —dice solamente."),
                P("Am Nachmittag sieht Carlos, wie Mehmet vor Lenas Büro steht. Er hebt die Hand, aber er klopft nicht an. "
                  "Nach einer Minute geht er zurück in die Halle.",
                  "Por la tarde, Carlos ve a Mehmet delante del despacho de Lena. Levanta la mano, pero no llama a la puerta. "
                  "Al cabo de un minuto vuelve a la nave."),
            ],
            saetze=[
                K("Mehmet traut KIRA nicht, [obwohl] sie nützlich ist.", falsch=["weil", "deshalb", "denn"],
                  warum="Lo contrario de lo esperado, con el verbo al final (ist) → obwohl. Con denn y deshalb el orden sería otro.",
                  es="Mehmet no se fía de KIRA, aunque es útil.", gram=OBW, neu=True),
                S("obwohl | Mehmet | jede Maschine | kennt, | hat ihn niemand gefragt.",
                  es="Aunque Mehmet conoce cada máquina, nadie le ha preguntado.", gram=OBW, neu=True),
                L("Herr Brenner hat gesagt, dass niemand seinen Arbeitsplatz verlieren [wird].", falsch=["werden", "wurde", "wirst"],
                  hinweis="En la subordinada con dass, werden conjugado va al final, detrás del infinitivo: verlieren wird.",
                  es="El señor Brenner ha dicho que nadie va a perder su puesto de trabajo.", gram=FUT, neu=True),
                L("In zehn Jahren wird die KI uns [ersetzen].", falsch=["ersetzt", "ersetzte", "ersetzend"],
                  hinweis="Futur I: el segundo verbo va en infinitivo y al final.",
                  es="Dentro de diez años la IA nos sustituirá.", gram=FUT, neu=True),
                K("[Da] Mehmet schon lange hier arbeitet, kennt er alle Probleme.", falsch=["deshalb", "denn", "obwohl"],
                  warum="Causa al principio y verbo al final (arbeitet) → da. obwohl expresaría lo contrario de lo esperado.",
                  es="Como Mehmet lleva mucho tiempo trabajando aquí, conoce todos los problemas.", gram=DD, neu=False),
                L("Mehmet isst eine [warme] Suppe.", falsch=["warmen", "warmer", "warmes"],
                  hinweis="eine + femenino en Akkusativ → -e.",
                  es="Mehmet se toma una sopa caliente.", gram=ADJ, neu=False),
            ],
        ),
        dict(
            titel="Im Deutschkurs",
            absaetze=[
                P("Am Donnerstagabend ist Carlos sehr müde. Er hat den ganzen Tag Kabel verlegt. Obwohl er lieber auf dem Sofa "
                  "liegen möchte, fährt er mit dem Fahrrad zur Volkshochschule.",
                  "El jueves por la noche, Carlos está muy cansado. Se ha pasado el día tendiendo cables. Aunque preferiría "
                  "quedarse tumbado en el sofá, va en bici a la escuela de adultos."),
                P("Im Kurs sind zwölf Leute aus acht Ländern. Neben Carlos sitzt Olena, eine Krankenschwester aus der Ukraine. "
                  "Die Lehrerin, Frau Petersen, schreibt das Thema an die Tafel: „Pläne für die Zukunft“.",
                  "En el curso hay doce personas de ocho países. Al lado de Carlos se sienta Olena, una enfermera de Ucrania. "
                  "La profesora, la señora Petersen, escribe el tema en la pizarra: «Planes para el futuro»."),
                P("„Was werden Sie in fünf Jahren machen?“, fragt sie. Olena antwortet zuerst: „Ich werde in einem großen "
                  "Krankenhaus arbeiten. Und ich werde endlich den Führerschein machen.“",
                  "—¿Qué harán ustedes dentro de cinco años? —pregunta. Olena contesta la primera: —Trabajaré en un hospital "
                  "grande. Y por fin me sacaré el carné de conducir."),
                P("Dann ist Carlos dran. Er wird ein bisschen rot. „In fünf Jahren werde ich besser Deutsch sprechen. "
                  "Ich werde in Besprechungen nicht mehr schweigen. Und vielleicht werde ich ein Projekt leiten, wie Lena.“",
                  "Luego le toca a Carlos. Se pone un poco rojo. —Dentro de cinco años hablaré mejor alemán. "
                  "Ya no me quedaré callado en las reuniones. Y a lo mejor dirigiré un proyecto, como Lena."),
                P("In der Pause fragt Olena: „Wer ist Lena?“ Carlos erzählt ihr von KIRA. „Eine künstliche Intelligenz in der Fabrik? "
                  "So etwas wird es bei uns im Krankenhaus bestimmt auch bald geben“, sagt sie. „Ich weiß noch nicht, ob ich mich freuen soll.“",
                  "En la pausa, Olena pregunta: —¿Quién es Lena? Carlos le habla de KIRA. —¿Una inteligencia artificial en la fábrica? "
                  "Seguro que pronto también habrá algo así en nuestro hospital —dice ella—. Todavía no sé si alegrarme."),
                P("Frau Petersen nickt zufrieden. „Sehr gut, Herr García. Das sind große Pläne.“ Am Ende der Stunde sagt sie: "
                  "„Nächste Woche schreiben wir einen Test. Keine Angst, Sie werden ihn bestimmt schaffen.“ Auf dem Heimweg denkt Carlos "
                  "an Mehmet. Obwohl Mehmet so viel Erfahrung hat, spricht er nie über seine Pläne. Vielleicht hat er keine mehr.",
                  "La señora Petersen asiente satisfecha. —Muy bien, señor García. Son grandes planes. Al final de la clase dice: "
                  "—La semana que viene hacemos un examen. No se preocupen, seguro que lo aprobarán. De camino a casa, Carlos piensa "
                  "en Mehmet. Aunque Mehmet tiene tanta experiencia, nunca habla de sus planes. Quizá ya no tiene ninguno."),
            ],
            saetze=[
                K("[Obwohl] Carlos müde ist, fährt er zum Kurs.", falsch=["weil", "deshalb", "trotzdem"],
                  warum="Contra lo esperado y verbo al final (ist) → obwohl.",
                  es="Aunque Carlos está cansado, va al curso.", gram=OBW, neu=True),
                S("in fünf Jahren | werde | ich | besser Deutsch | sprechen.",
                  "Ich werde in fünf Jahren besser Deutsch sprechen.",
                  es="Dentro de cinco años hablaré mejor alemán.", gram=FUT, neu=True),
                L("Was [werden] Sie in fünf Jahren machen?", falsch=["wird", "wirst", "werdet"],
                  hinweis="Sie (usted/ustedes) → werden.",
                  es="¿Qué hará usted dentro de cinco años?", gram=FUT, neu=True),
                S("Olena | wird | in einem großen Krankenhaus | arbeiten.",
                  "In einem großen Krankenhaus wird Olena arbeiten.",
                  es="Olena trabajará en un hospital grande.", gram=FUT, neu=True),
                L("Im Kurs sind Leute aus [vielen] Ländern.", falsch=["viele", "vieler", "vieles"],
                  hinweis="aus + Dativ plural sin artículo → -en.",
                  es="En el curso hay gente de muchos países.", gram=ADJ, neu=False),
                S("deshalb | lernt | Carlos | jeden Abend | neue Wörter.",
                  "Carlos lernt deshalb jeden Abend neue Wörter.", "Jeden Abend lernt Carlos deshalb neue Wörter.",
                  es="Por eso Carlos aprende palabras nuevas cada noche.", gram=DD, neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Lena [wird] das Projekt leiten.", falsch=["werden", "wirst", "hat"],
          hinweis="Lena = sie → wird + infinitivo al final.",
          es="Lena dirigirá el proyecto.", gram=FUT, neu=True),
        K("Carlos geht zum Kurs, [obwohl] er lieber auf dem Sofa liegen möchte.", falsch=["weil", "deshalb", "denn"],
          warum="Lo contrario de lo esperado, con el verbo al final (möchte) → obwohl.",
          es="Carlos va al curso, aunque preferiría quedarse en el sofá.", gram=OBW, neu=True),
        S("KIRA | wird | uns | sofort | warnen.",
          es="KIRA nos avisará enseguida.", gram=FUT, neu=True),
        S("obwohl | Carlos | müde | ist, | lernt er | noch neue Wörter.",
          es="Aunque Carlos está cansado, todavía aprende palabras nuevas.", gram=OBW, neu=True),
        L("Lena ist eine [junge] Frau mit kurzen Haaren.", falsch=["jungen", "junger", "junges"],
          hinweis="eine + femenino en Nominativ → -e.",
          es="Lena es una mujer joven con el pelo corto.", gram=ADJ, neu=False),
        L("Die Blätter sind schon [gelb].", falsch=["gelbe", "gelben", "gelbes"],
          hinweis="Detrás de sein el adjetivo no lleva terminación.",
          es="Las hojas ya están amarillas.", gram=ADJ, neu=False),
        K("Carlos ist Elektriker, [deshalb] braucht Lena ihn.", falsch=["weil", "obwohl", "denn"],
          warum="Consecuencia → deshalb + verbo (braucht).",
          es="Carlos es electricista, por eso Lena lo necesita.", gram=DD, neu=False),
        S("da | die Kantine | voll | ist, | stehen | viele Kollegen.",
          es="Como el comedor está lleno, muchos compañeros están de pie.", gram=DD, neu=False),
        # Präsens + Zeitangabe gegenüber Futur I (nachträglich angehängt, IDs nicht verschieben)
        L("Nächste Woche [schreiben] wir einen Test.", falsch=["werden", "schreibt", "geschrieben"],
          hinweis="Plan con fecha (nächste Woche) → al hablar basta el presente. «Nächste Woche werden wir einen Test» "
                  "no está completo: al Futur le faltaría el infinitivo al final.",
          es="La semana que viene hacemos un examen.", gram=FUT, neu=True),
        L("Keine Angst, Sie [werden] den Test bestimmt schaffen.", falsch=["wird", "haben", "sind"],
          hinweis="Ánimo y suposición sobre el futuro → Futur I (Sie werden … schaffen); bestimmt lo refuerza. "
                  "Compara: un plan con fecha va en presente (Nächste Woche schreiben wir einen Test).",
          es="No se preocupen, seguro que aprobarán el examen.", gram=FUT, neu=True),
    ],
    wortschatz=[
        W("die", "Betriebsversammlung", "Betriebsversammlungen", "asamblea de personal", "An diesem Montag gibt es eine Betriebsversammlung."),
        W("die", "Kantine", "Kantinen", "comedor de empresa", "Die Kantine ist schon um Viertel vor voll."),
        W("der", "Geschäftsführer", "Geschäftsführer", "director gerente", "Herr Brenner, der Geschäftsführer, spricht langsam und deutlich."),
        W("die", "künstliche Intelligenz (KI)", "", "inteligencia artificial (IA)", "Ein neues System wird in der Produktion arbeiten: eine künstliche Intelligenz."),
        W("der", "Arbeitsplatz", "Arbeitsplätze", "puesto de trabajo", "Niemand wird seinen Arbeitsplatz verlieren."),
        W("", "ersetzen", "", "sustituir", "Das System wird uns helfen. Es wird uns nicht ersetzen."),
        W("der", "Sensor", "Sensoren", "sensor", "An jeder Maschine werden wir kleine Sensoren anbringen."),
        W("", "anbringen", "", "colocar, montar", "Wer bringt die Sensoren an?"),
        W("", "messen", "", "medir", "Sie messen die Temperatur, den Strom und die Vibrationen."),
        W("", "warnen", "", "avisar, advertir", "KIRA wird uns sofort warnen."),
        W("die", "Anleitung", "Anleitungen", "instrucciones", "Am Abend liest er die technische Anleitung."),
        W("", "jemandem Arbeit abnehmen", "", "quitarle trabajo a alguien", "Sie wird uns viel Arbeit abnehmen."),
        W("", "enttäuscht", "", "decepcionado", "Er ist enttäuscht, weil ihn niemand gefragt hat."),
        W("die", "Erfahrung", "Erfahrungen", "experiencia", "Mehmet hat so viel Erfahrung."),
        W("die", "Zukunft", "", "futuro", "Das Thema heißt „Pläne für die Zukunft“."),
    ],
)
