"""Kapitel 15 – Kurz vor Weihnachten. Zweites Jahr, Dezember. Neu: reflexive Verben (sich erkälten, sich freuen,
sich ausruhen …; Akkusativ mich/dich – Dativ mir/dir: sich die Hände waschen, sich etwas anziehen; uns = einander)
und lassen (etwas machen lassen, sich etwas machen lassen, jemanden etwas machen lassen, das lässt sich machen).
Wiederholung: Verben mit Präposition, zu + Infinitiv, Präteritum, Wechselpräpositionen, Perfekt, Adjektive,
deshalb/da, Verben mit Dativ, während, Futur, Komparativ, Plusquamperfekt + nachdem, Genitiv, Relativsatz im Dativ."""
from bausteine import S, L, K, P, W

RF = ["k-reflexiv"]
LA = ["k-lassen"]

KAPITEL = dict(
    id="kap15", nr=15, titel="Kurz vor Weihnachten", es="Justo antes de Navidad", zeit="Dezember", emoji="🎄",
    wiederholung=["k-rektion", "k-perfekt", "k-wechsel", "k-adjektiv", "k-deshalb-da", "k-zuinf", "k-verben-dativ",
                  "k-temporal", "k-praeteritum", "k-futur", "g-komparativ", "k-plusquam", "k-bevor-nachdem",
                  "k-genitiv", "k-relativ-dativ"],
    regeln=[
        dict(
            id="k-reflexiv",
            titel="Reflexive Verben: mich oder mir?",
            muster=("Akkusativ: ich → mich · du → dich · er/sie/es → sich · wir → uns · ihr → euch · sie/Sie → sich\n"
                    "Dativ:     ich → mir  · du → dir  · (el resto igual: sich, uns, euch, sich)\n"
                    "Ich habe mich erkältet.                 (no hay otro objeto → Akkusativ)\n"
                    "Ich ziehe mir einen Pullover an.        (ya hay Akkusativ: einen Pullover → Dativ)\n"
                    "Wir haben uns kennengelernt.            (el uno al otro)\n"
                    "Posición: detrás del verbo conjugado: Ruh dich aus! · Hast du dich gut erholt?"),
            erklaerung_es=(
                "Como en español (me resfrío, te pones la chaqueta), muchos verbos alemanes llevan un pronombre reflexivo: "
                "sich erkälten, sich ausruhen, sich freuen, sich fühlen, sich setzen, sich verabschieden. Con ich, du, wir e "
                "ihr el reflexivo es el pronombre normal (mich, dich, uns, euch); con er, sie, es, sie (ellos) y Sie es "
                "siempre sich, sin mayúscula: «Bitte ziehen Sie sich die Sicherheitsschuhe an». "
                "¿mich o mir? Si en la frase ya hay otro objeto en Akkusativ (la ropa, las manos, el pelo), el reflexivo "
                "va en Dativ: «Ich habe mich erkältet», pero «Dann ziehe ich mir einfach einen warmen Pullover an». Para "
                "partes del cuerpo el alemán usa este Dativ donde el español dice «me lavo las manos»: Ich wasche mir die "
                "Hände. Con wir, uns también significa «el uno al otro»: «Wir haben uns kennengelernt». "
                "Ojo: algunos verbos son reflexivos en alemán y no en español (sich erholen = recuperarse sí, pero "
                "sich beeilen = darse prisa, sich bedanken = dar las gracias)."),
            beispiele=[
                "Ich habe mich erkältet",
                "Ruh dich aus und trink viel Tee",
                "zieht sich sofort die Arbeitsjacke an",
                "Dann ziehe ich mir einfach einen warmen Pullover an",
                "Meine Frau und ich haben uns vor fünfzehn Jahren auf einer Weihnachtsfeier kennengelernt",
            ],
            fehler=[
                dict(falsch="Ich habe mir erkältet.", richtig="Ich habe mich erkältet.",
                     warum="No hay otro objeto en la frase → el reflexivo va en Akkusativ: mich."),
                dict(falsch="Ich ziehe mich die Jacke an.", richtig="Ich ziehe mir die Jacke an.",
                     warum="Ya hay un Akkusativ (die Jacke) → el reflexivo va en Dativ: mir."),
                dict(falsch="Wir setzen sich an den Tisch.", richtig="Wir setzen uns an den Tisch.",
                     warum="sich solo es para er, sie, es, sie (ellos) y Sie. Con wir → uns."),
            ],
        ),
        dict(
            id="k-lassen",
            titel="lassen: etwas machen lassen",
            muster=("ich lasse · du lässt · er/sie lässt · wir lassen · ihr lasst · sie/Sie lassen\n"
                    "Wir lassen die Notbeleuchtung prüfen.          encargar: otro lo hace por nosotros\n"
                    "Ich lasse mir die Haare schneiden.             encargar algo para uno mismo (mir = Dativ)\n"
                    "Neo lässt Ana den Schaltschrank anschließen.   permitir, dejar que alguien haga algo\n"
                    "Das lässt sich leicht reparieren.              se puede hacer (= kann repariert werden)\n"
                    "lassen + INFINITIVO al final, SIN zu · Perfekt: hat … schneiden lassen (no «gelassen»)"),
            erklaerung_es=(
                "lassen + infinitivo tiene dos usos principales. (1) Encargar algo: no lo haces tú, lo hace otra persona. "
                "Donde el español dice «me corto el pelo» o «llevo el coche a arreglar», el alemán dice «Ich lasse mir die "
                "Haare schneiden», «Ich lasse mein Auto reparieren». En la empresa: «Dieses Jahr lassen wir die "
                "Notbeleuchtung von einer Fachfirma prüfen». (2) Permitir: «Neo lässt Ana den Schaltschrank anschließen» "
                "(deja que ella lo haga). En imperativo: «Lassen Sie mich …» = déjeme … "
                "El infinitivo va al final y sin zu. En presente, du y er/sie llevan Umlaut: du lässt, er lässt. En Perfekt "
                "se usan dos infinitivos: «Jonas hat sich die Haare schneiden lassen» (no «gelassen»). "
                "«Das lässt sich reparieren» significa «se puede reparar»: es una forma corta de decir «kann repariert "
                "werden»."),
            beispiele=[
                "Dieses Jahr lassen wir die Notbeleuchtung von einer Fachfirma prüfen",
                "Heute Mittag lasse ich mir noch die Haare schneiden",
                "Das lässt sich leicht reparieren",
                "Neo lässt Ana zum ersten Mal allein den großen Schaltschrank anschließen",
                "Jonas hat sich die Haare wirklich schneiden lassen",
            ],
            fehler=[
                dict(falsch="Wir lassen die Notbeleuchtung zu prüfen.", richtig="Wir lassen die Notbeleuchtung prüfen.",
                     warum="Después de lassen el infinitivo va sin zu."),
                dict(falsch="Jonas hat sich die Haare schneiden gelassen.", richtig="Jonas hat sich die Haare schneiden lassen.",
                     warum="En Perfekt con otro infinitivo, lassen queda en infinitivo: hat … schneiden lassen."),
                dict(falsch="Du lasst dein Auto reparieren.", richtig="Du lässt dein Auto reparieren.",
                     warum="lassen lleva Umlaut con du y er/sie/es: du lässt, er lässt."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Ana hat sich erkältet",
            absaetze=[
                P("Anfang Dezember liegt zum ersten Mal Schnee auf dem Parkplatz von Brenner Technik. Ariel kommt um halb "
                  "sieben in die Werkstatt und zieht sich sofort die Arbeitsjacke an. Ana ist noch nicht da. Das ist "
                  "seltsam, denn sie ist sonst immer pünktlich.",
                  "A principios de diciembre hay nieve por primera vez en el aparcamiento de Brenner Technik. Ariel llega "
                  "al taller a las seis y media y se pone enseguida la chaqueta de trabajo. Ana todavía no está. Es raro, "
                  "porque normalmente siempre es puntual."),
                P("Um sieben Uhr klingelt sein Handy. Ana hat eine ganz heisere Stimme. „Ich habe mich erkältet. Ich habe "
                  "Fieber und kann heute nicht kommen.“ – „Ruh dich aus und trink viel Tee“, sagt Ariel. „Wir schaffen "
                  "das schon.“ – „Danke. Ich melde mich morgen wieder.“",
                  "A las siete suena su móvil. Ana tiene la voz muy ronca. —Me he resfriado. Tengo fiebre y hoy no puedo "
                  "ir. —Descansa y bebe mucho té —dice Ariel—. Ya nos las arreglaremos. —Gracias. Mañana te digo algo."),
                P("Leider ist diese Woche besonders voll. Vor den Weihnachtsferien steht die jährliche Prüfung der "
                  "Notbeleuchtung auf dem Plan. Frau Krüger kommt mit einer Mappe in die Werkstatt. „Dieses Jahr lassen "
                  "wir die Notbeleuchtung von einer Fachfirma prüfen“, sagt sie. „Der Techniker kommt am Mittwoch. "
                  "Kümmern Sie sich bitte um ihn?“",
                  "Por desgracia, esta semana hay mucho trabajo. Antes de las vacaciones de Navidad toca la revisión anual "
                  "del alumbrado de emergencia. La señora Krüger entra en el taller con una carpeta. —Este año encargamos "
                  "la revisión del alumbrado de emergencia a una empresa especializada —dice—. El técnico viene el "
                  "miércoles. ¿Se ocupa usted de él?"),
                P("Ariel nickt. Neo sitzt am Tisch und wärmt sich die Hände an seiner Kaffeetasse. „Früher haben wir das "
                  "selbst gemacht“, brummt er. „Heute lässt man alles machen.“ Ariel lacht. „Dann hast du mehr Zeit für "
                  "deinen Kaffee.“",
                  "Ariel asiente. Neo está sentado a la mesa y se calienta las manos con su taza de café. —Antes lo "
                  "hacíamos nosotros mismos —gruñe—. Hoy se encarga todo fuera. Ariel se ríe. —Así tienes más tiempo "
                  "para tu café."),
            ],
            saetze=[
                L("Ich habe [mich] erkältet.", falsch=["mir", "sich", "ich"],
                  hinweis="sich erkälten: no hay otro objeto → Akkusativ; con ich → mich.",
                  es="Me he resfriado.", gram=RF, neu=True),
                L("Ruh [dich] aus und trink viel Tee.", falsch=["dir", "sich", "du"],
                  hinweis="sich ausruhen; imperativo con du → dich (Akkusativ: no hay otro objeto).",
                  es="Descansa y bebe mucho té.", gram=RF, neu=True),
                L("Dieses Jahr [lassen] wir die Notbeleuchtung von einer Fachfirma prüfen.", falsch=["lässt", "machen", "werden"],
                  hinweis="Encargar que otro haga algo = lassen + infinitivo al final; con wir → lassen.",
                  es="Este año encargamos la revisión del alumbrado de emergencia a una empresa especializada.", gram=LA, neu=True),
                S("Neo | wärmt | sich | die Hände | an seiner Kaffeetasse.",
                  "An seiner Kaffeetasse wärmt sich Neo die Hände.", "Neo wärmt sich an seiner Kaffeetasse die Hände.",
                  es="Neo se calienta las manos con su taza de café.", gram=RF, neu=True),
                L("Kümmern Sie sich bitte [um] ihn?", falsch=["für", "an", "über"],
                  hinweis="sich kümmern um + Akkusativ.",
                  es="¿Se ocupa usted de él, por favor?", gram=["k-rektion"], neu=False),
                L("Früher [haben] wir das selbst gemacht.", falsch=["sind", "habt", "hat"],
                  hinweis="machen forma el Perfekt con haben; wir → haben.",
                  es="Antes lo hacíamos nosotros mismos.", gram=["k-perfekt"], neu=False),
            ],
        ),
        dict(
            titel="Der Techniker kommt",
            absaetze=[
                P("Am Mittwoch um acht Uhr steht Herr Yilmaz von der Firma Lichttechnik Süd am Empfang. Er ist groß, "
                  "freundlich und hat einen schweren Koffer voller Messgeräte. Ariel begrüßt ihn und erklärt die Regeln in "
                  "der Halle: „Bitte ziehen Sie sich die Sicherheitsschuhe und die Warnweste an.“",
                  "El miércoles a las ocho, el señor Yilmaz, de la empresa Lichttechnik Süd, está en la recepción. Es alto, "
                  "amable y lleva una maleta pesada llena de aparatos de medida. Ariel lo saluda y le explica las normas de "
                  "la nave: —Por favor, póngase el calzado de seguridad y el chaleco reflectante."),
                P("Dann gehen die beiden zusammen durch die Halle. Herr Yilmaz prüft jede Notleuchte über den Türen und an "
                  "den Fluchtwegen. Bei zwei Leuchten sind die Akkus zu schwach. „Das lässt sich leicht reparieren“, sagt "
                  "er. „Ich habe neue Akkus im Auto.“",
                  "Luego los dos recorren juntos la nave. El señor Yilmaz revisa cada luz de emergencia encima de las puertas "
                  "y en las vías de evacuación. En dos lámparas las baterías están demasiado débiles. —Eso se arregla "
                  "fácilmente —dice—. Tengo baterías nuevas en el coche."),
                P("Am Mittag sitzen sie zusammen in der Kantine. Herr Yilmaz erzählt: „Meine Eltern kommen aus Izmir. Ich "
                  "bin hier geboren, aber im Sommer fahren wir immer in die Türkei.“ Ariel versteht ihn gut. „Ich fliege an "
                  "Weihnachten nach Valencia. Ich freue mich sehr auf meine Familie.“",
                  "A mediodía están sentados juntos en la cantina. El señor Yilmaz cuenta: —Mis padres son de Esmirna. Yo "
                  "nací aquí, pero en verano siempre vamos a Turquía. Ariel lo entiende bien. —Yo vuelo a Valencia en "
                  "Navidad. Tengo muchas ganas de ver a mi familia."),
                P("Am Nachmittag ist alles fertig. Herr Yilmaz unterschreibt das Prüfprotokoll und gibt es Ariel. „Lassen "
                  "Sie mich noch die Rechnung schreiben, dann bin ich weg.“ Ariel bringt ihn zum Parkplatz. Es schneit "
                  "wieder, und Herr Yilmaz fährt ganz langsam vom Hof.",
                  "Por la tarde todo está terminado. El señor Yilmaz firma el protocolo de revisión y se lo da a Ariel. "
                  "—Déjeme escribir todavía la factura y me voy. Ariel lo acompaña al aparcamiento. Vuelve a nevar, y el "
                  "señor Yilmaz sale del patio muy despacio."),
            ],
            saetze=[
                L("Bitte ziehen Sie [sich] die Sicherheitsschuhe an.", falsch=["Ihnen", "Sie", "euch"],
                  hinweis="Con Sie, el reflexivo es sich (sin mayúscula), en Akkusativ y en Dativ.",
                  es="Por favor, póngase el calzado de seguridad.", gram=RF, neu=True),
                L("Ich freue [mich] sehr auf meine Familie.", falsch=["mir", "sich", "ich"],
                  hinweis="sich freuen auf: no hay otro Akkusativ → mich.",
                  es="Tengo muchas ganas de ver a mi familia.", gram=RF, neu=True),
                L("Das [lässt] sich leicht reparieren.", falsch=["lasst", "lassen", "lasse"],
                  hinweis="sich lassen + infinitivo = se puede hacer; das → lässt (con Umlaut).",
                  es="Eso se arregla fácilmente.", gram=LA, neu=True),
                S("lassen | Sie | mich | noch | die Rechnung | schreiben.",
                  es="Déjeme escribir todavía la factura.", gram=LA, neu=True),
                L("Herr Yilmaz prüft jede Notleuchte über [den] Türen.", falsch=["die", "der", "dem"],
                  hinweis="¿dónde? → Dativ; en plural: die Türen → über den Türen.",
                  es="El señor Yilmaz revisa cada luz de emergencia encima de las puertas.", gram=["k-wechsel"], neu=False),
                L("Er hat einen [schweren] Koffer voller Messgeräte.", falsch=["schwere", "schwerer", "schweres"],
                  hinweis="einen + masculino (der Koffer) en Akkusativ → -en: einen schweren Koffer.",
                  es="Lleva una maleta pesada llena de aparatos de medida.", gram=["k-adjektiv"], neu=False),
            ],
        ),
        dict(
            titel="Vor der Feier",
            absaetze=[
                P("Am Donnerstag ist Ana wieder da. Sie ist noch ein bisschen blass, aber sie fühlt sich schon viel besser. "
                  "„Hast du dich gut erholt?“, fragt Ariel. – „Ja, Frau Haas hat jeden Tag Hühnersuppe gekocht. Das hilft "
                  "immer.“",
                  "El jueves Ana vuelve a estar. Todavía está un poco pálida, pero ya se encuentra mucho mejor. —¿Te has "
                  "recuperado bien? —pregunta Ariel. —Sí, la señora Haas ha hecho caldo de pollo todos los días. Eso "
                  "siempre ayuda."),
                P("Am Freitagabend ist die Weihnachtsfeier in der Kantine, und in der Werkstatt spricht man über nichts "
                  "anderes. Jonas zeigt allen sein neues Hemd. „Heute Mittag lasse ich mir noch die Haare schneiden“, sagt "
                  "er. Neo grinst. „Für wen machst du dich denn so schön?“ – „Für meine Freundin natürlich. Sie kommt "
                  "auch.“ Dann wird Jonas blass: Er hat vergessen, ein Geschenk für das Wichteln zu kaufen.",
                  "El viernes por la noche es la fiesta de Navidad en la cantina, y en el taller no se habla de otra cosa. "
                  "Jonas enseña a todos su camisa nueva. —Hoy a mediodía todavía voy a que me corten el pelo —dice. Neo "
                  "sonríe. —¿Para quién te pones tan guapo? —Para mi novia, claro. Ella también viene. Entonces Jonas se "
                  "pone pálido: se ha olvidado de comprar un regalo para el amigo invisible."),
                P("Ana ist unsicher. „Da ich noch nie bei einer deutschen Weihnachtsfeier war, weiß ich nicht, was man "
                  "anzieht.“ – „Nichts Besonderes“, sagt Ariel. „Letztes Jahr bin ich im Anzug gekommen, und alle anderen "
                  "hatten Jeans an.“ Ana lacht. „Dann ziehe ich mir einfach einen warmen Pullover an.“",
                  "Ana no está segura. —Como nunca he estado en una fiesta de Navidad alemana, no sé qué se pone uno. "
                  "—Nada especial —dice Ariel—. El año pasado vine de traje, y todos los demás llevaban vaqueros. Ana se "
                  "ríe. —Entonces me pongo simplemente un jersey calentito."),
                P("Am Nachmittag gibt es noch viel Arbeit. Neo lässt Ana zum ersten Mal allein den großen Schaltschrank "
                  "anschließen. Er steht nur daneben und schaut zu. Ana arbeitet ruhig und sehr genau. „Gut gemacht“, sagt "
                  "Neo am Ende. Ana strahlt. Von Neo ist das ein großes Lob.",
                  "Por la tarde todavía hay mucho trabajo. Neo deja por primera vez que Ana conecte sola el armario "
                  "eléctrico grande. Él solo está al lado mirando. Ana trabaja tranquila y con mucha precisión. —Bien "
                  "hecho —dice Neo al final. Ana está radiante. Viniendo de Neo, es un gran elogio."),
            ],
            saetze=[
                L("Sie fühlt [sich] schon viel besser.", falsch=["ihr", "sie", "ihn"],
                  hinweis="sich fühlen; con sie (ella) el reflexivo es sich.",
                  es="Ya se encuentra mucho mejor.", gram=RF, neu=True),
                L("Hast du [dich] gut erholt?", falsch=["dir", "du", "sich"],
                  hinweis="sich erholen: no hay otro objeto → Akkusativ; con du → dich.",
                  es="¿Te has recuperado bien?", gram=RF, neu=True),
                L("Heute Mittag lasse ich mir noch die Haare [schneiden].", falsch=["zu schneiden", "geschnitten", "schneide"],
                  hinweis="lassen + infinitivo sin zu, al final de la frase.",
                  es="Hoy a mediodía todavía voy a que me corten el pelo.", gram=LA, neu=True),
                L("Dann ziehe ich [mir] einfach einen warmen Pullover an.", falsch=["mich", "sich", "ich"],
                  hinweis="Ya hay un Akkusativ (einen Pullover) → el reflexivo va en Dativ: mir.",
                  es="Entonces me pongo simplemente un jersey calentito.", gram=RF, neu=True),
                K("[Da] ich noch nie bei einer deutschen Weihnachtsfeier war, weiß ich nicht, was man anzieht.",
                  falsch=["Deshalb", "Denn", "Trotzdem"],
                  warum="Razón al principio y con el verbo al final → da. deshalb y trotzdem van en la principal; denn no puede ir delante.",
                  es="Como nunca he estado en una fiesta de Navidad alemana, no sé qué se pone uno.", gram=["k-deshalb-da"], neu=False),
                L("Jonas hat vergessen, ein Geschenk für das Wichteln zu [kaufen].", falsch=["kauft", "gekauft", "kaufte"],
                  hinweis="vergessen + zu + infinitivo (sin terminación) al final.",
                  es="Jonas se ha olvidado de comprar un regalo para el amigo invisible.", gram=["k-zuinf"], neu=False),
            ],
        ),
        dict(
            titel="Die Weihnachtsfeier",
            absaetze=[
                P("Am Freitagabend sieht die Kantine ganz anders aus. Auf den Tischen stehen Kerzen, und es riecht nach "
                  "Glühwein und Plätzchen. Herr Brenner hält eine kurze Rede: „Es war ein schweres Jahr, aber Sie haben "
                  "alle sehr gut gearbeitet. Dafür danke ich Ihnen.“",
                  "El viernes por la noche, la cantina tiene un aspecto muy distinto. En las mesas hay velas y huele a vino "
                  "caliente y a galletas. El señor Brenner da un breve discurso: —Ha sido un año difícil, pero todos ustedes "
                  "han trabajado muy bien. Se lo agradezco."),
                P("Dann setzen sich alle an die langen Tische. Ana sitzt zwischen Ariel und Neo, der heute mit seiner Frau da "
                  "ist. Neo erzählt: „Meine Frau und ich haben uns vor fünfzehn Jahren auf einer Weihnachtsfeier "
                  "kennengelernt. Hier in dieser Kantine.“ Seine Frau lacht. „Und ich musste ihn zum Tanzen auffordern.“",
                  "Luego todos se sientan a las mesas largas. Ana está sentada entre Ariel y Neo, que hoy ha venido con su "
                  "mujer. Neo cuenta: —Mi mujer y yo nos conocimos hace quince años en una fiesta de Navidad. Aquí, en esta "
                  "cantina. Su mujer se ríe. —Y tuve que sacarlo yo a bailar."),
                P("Später macht Jonas Musik. Während Neo und seine Frau tanzen, sitzt Ana mit Lena am Tisch. Jonas hat sich "
                  "die Haare wirklich schneiden lassen. Er sieht ganz anders aus, und Lena erkennt ihn zuerst nicht. Beim "
                  "Wichteln bekommt Neo eine kleine Taschenlampe. Alle lachen.",
                  "Más tarde, Jonas pone música. Mientras Neo y su mujer bailan, Ana está sentada a la mesa con Lena. Jonas "
                  "se ha cortado el pelo de verdad. Está muy cambiado, y al principio Lena no lo reconoce. En el amigo "
                  "invisible, a Neo le toca una linterna pequeña. Todos se ríen."),
                P("Um elf Uhr verabschiedet sich Ariel, denn morgen früh fliegt er nach Valencia. „Frohe Weihnachten!“, ruft "
                  "Ana. „Und lass dich von deiner Mutter verwöhnen!“ Draußen schneit es leise. Ariel freut sich auf das "
                  "Meer, auf seine Familie und ein bisschen auch schon auf den Januar.",
                  "A las once, Ariel se despide, porque mañana temprano vuela a Valencia. —¡Feliz Navidad! —le grita Ana—. "
                  "¡Y déjate mimar por tu madre! Fuera nieva en silencio. Ariel tiene ganas de ver el mar y a su familia y, "
                  "un poco, también de que llegue enero."),
            ],
            saetze=[
                L("Dann setzen [sich] alle an die langen Tische.", falsch=["ihnen", "sie", "uns"],
                  hinweis="sich setzen; alle (ellos) → sich.",
                  es="Luego todos se sientan a las mesas largas.", gram=RF, neu=True),
                L("Meine Frau und ich haben [uns] vor fünfzehn Jahren kennengelernt.", falsch=["sich", "euch", "wir"],
                  hinweis="sich kennenlernen = conocerse el uno al otro; con wir → uns.",
                  es="Mi mujer y yo nos conocimos hace quince años.", gram=RF, neu=True),
                L("Jonas hat sich die Haare wirklich schneiden [lassen].", falsch=["gelassen", "zu lassen", "lässt"],
                  hinweis="Perfekt de lassen con otro infinitivo: hat … schneiden lassen (no «gelassen»).",
                  es="Jonas se ha cortado el pelo de verdad.", gram=LA, neu=True),
                S("lass | dich | von deiner Mutter | verwöhnen!",
                  es="¡Déjate mimar por tu madre!", gram=LA + RF, neu=True),
                L("Dafür danke ich [Ihnen].", falsch=["Sie", "Ihr", "Ihren"],
                  hinweis="danken + Dativ; Sie → Ihnen.",
                  es="Se lo agradezco.", gram=["k-verben-dativ"], neu=False),
                K("[Während] Neo und seine Frau tanzen, sitzt Ana mit Lena am Tisch.", falsch=["Trotz", "Damit", "Denn"],
                  warum="Dos cosas al mismo tiempo → während, con el verbo al final. trotz es preposición; denn no va delante.",
                  es="Mientras Neo y su mujer bailan, Ana está sentada a la mesa con Lena.", gram=["k-temporal"], neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Ariel zieht [sich] sofort die Arbeitsjacke an.", falsch=["ihn", "dich", "er"],
          hinweis="Con er/sie/es el reflexivo es siempre sich, también en Dativ.",
          es="Ariel se pone enseguida la chaqueta de trabajo.", gram=RF, neu=True),
        L("Ich wasche [mir] vor dem Essen die Hände.", falsch=["mich", "mein", "sich"],
          hinweis="Ya hay Akkusativ (die Hände) → el reflexivo va en Dativ: mir.",
          es="Me lavo las manos antes de comer.", gram=RF, neu=True),
        L("Wo [lässt] du dein Auto reparieren?", falsch=["lasst", "lasse", "lassen"],
          hinweis="lassen lleva Umlaut con du y er/sie/es: du lässt.",
          es="¿Dónde llevas a arreglar tu coche?", gram=LA, neu=True),
        S("Neo | lässt | Ana | den großen Schaltschrank | allein | anschließen.",
          "Neo lässt Ana allein den großen Schaltschrank anschließen.",
          es="Neo deja que Ana conecte sola el armario eléctrico grande.", gram=LA, neu=True),
        L("Im Protokoll steht: Bei zwei Leuchten [waren] die Akkus zu schwach.", falsch=["war", "wart", "waret"],
          hinweis="Präteritum de sein; die Akkus (ellos) → waren.",
          es="En el protocolo pone: en dos lámparas las baterías estaban demasiado débiles.", gram=["k-praeteritum"], neu=False),
        L("Im Januar [wird] Ana schon mehr Erfahrung haben.", falsch=["werden", "wirst", "ist"],
          hinweis="Futur I: werden + infinitivo al final; Ana → wird.",
          es="En enero Ana ya tendrá más experiencia.", gram=["k-futur"], neu=False),
        L("Heute geht es Ana [besser] als gestern.", falsch=["gut", "guter", "am besten"],
          hinweis="gut → besser (irregular); comparación con als.",
          es="Hoy Ana está mejor que ayer.", gram=["g-komparativ"], neu=False),
        L("Nachdem Herr Yilmaz alles geprüft [hatte], schrieb er die Rechnung.", falsch=["hat", "habe", "wurde"],
          hinweis="nachdem + Plusquamperfekt cuando la principal está en Präteritum: hatte … geprüft.",
          es="Después de revisarlo todo, el señor Yilmaz escribió la factura.", gram=["k-plusquam", "k-bevor-nachdem"], neu=False),
        L("Das ist das Prüfprotokoll [der] Notbeleuchtung.", falsch=["die", "den", "dem"],
          hinweis="Genitiv femenino: die Notbeleuchtung → der Notbeleuchtung.",
          es="Este es el protocolo de revisión del alumbrado de emergencia.", gram=["k-genitiv"], neu=False),
        L("Herr Yilmaz ist der Techniker, [dem] Ariel die Halle zeigt.", falsch=["den", "der", "dessen"],
          hinweis="zeigen: a quién → Dativ; der Techniker → pronombre relativo dem.",
          es="El señor Yilmaz es el técnico al que Ariel le enseña la nave.", gram=["k-relativ-dativ"], neu=False),
    ],
    wortschatz=[
        W("der", "Schnee", "", "nieve", "Anfang Dezember liegt zum ersten Mal Schnee auf dem Parkplatz."),
        W("", "sich erkälten", "", "resfriarse", "Ich habe mich erkältet."),
        W("", "sich ausruhen", "", "descansar", "Ruh dich aus und trink viel Tee."),
        W("", "sich erholen", "", "recuperarse", "Hast du dich gut erholt?"),
        W("", "sich (D) etwas anziehen", "", "ponerse (ropa)", "Dann ziehe ich mir einfach einen warmen Pullover an."),
        W("die", "Notbeleuchtung", "", "alumbrado de emergencia", "Dieses Jahr lassen wir die Notbeleuchtung von einer Fachfirma prüfen."),
        W("die", "Fachfirma", "Fachfirmen", "empresa especializada", "Dieses Jahr lassen wir die Notbeleuchtung von einer Fachfirma prüfen."),
        W("der", "Fluchtweg", "Fluchtwege", "vía de evacuación", "Herr Yilmaz prüft jede Notleuchte über den Türen und an den Fluchtwegen."),
        W("der", "Akku", "Akkus", "batería (recargable)", "Bei zwei Leuchten sind die Akkus zu schwach."),
        W("die", "Warnweste", "Warnwesten", "chaleco reflectante", "Bitte ziehen Sie sich die Sicherheitsschuhe und die Warnweste an."),
        W("", "etwas machen lassen", "", "encargar algo, mandar hacer", "Heute Mittag lasse ich mir noch die Haare schneiden."),
        W("die", "Weihnachtsfeier", "Weihnachtsfeiern", "fiesta de Navidad (de la empresa)", "Am Freitagabend ist die Weihnachtsfeier in der Kantine."),
        W("das", "Wichteln", "", "amigo invisible", "Er hat vergessen, ein Geschenk für das Wichteln zu kaufen."),
        W("", "sich verabschieden", "", "despedirse", "Um elf Uhr verabschiedet sich Ariel."),
        W("", "verwöhnen", "", "mimar", "Lass dich von deiner Mutter verwöhnen!"),
    ],
)
