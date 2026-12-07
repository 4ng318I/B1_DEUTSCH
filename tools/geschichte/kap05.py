"""Kapitel 5 – Die Maschine steht. Neu: Passiv Präsens, wegen / trotz + Genitiv. Wiederholung: Genitiv, Perfekt."""
from bausteine import S, L, K, P, W

PAS = ["k-passiv"]
WT = ["k-wegen-trotz"]
GEN = ["k-genitiv"]
PERF = ["k-perfekt"]

KAPITEL = dict(
    id="kap05", nr=5, titel="Die Maschine steht", es="La máquina se para", zeit="Dezember", emoji="🛑",
    wiederholung=["k-genitiv", "k-perfekt"],
    regeln=[
        dict(
            id="k-passiv",
            titel="Passiv Präsens: werden + Partizip II",
            muster=("Activo:   Frau Krüger STOPPT die Produktion.\n"
                    "Pasivo:   Die Produktion WIRD GESTOPPT.         (lo importante es la acción)\n"
                    "werden conjugado en posición 2 · Partizip II al final\n"
                    "singular: … wird geprüft · plural: … werden geprüft\n"
                    "Con quién lo hace: von + Dativ   Der Sensor wird von Carlos geprüft.\n"
                    "Compara:  werden + INFINITIVO = Futur (Kap. 3) · werden + PARTIZIP II = Passiv"),
            erklaerung_es=(
                "El pasivo pone en primer plano lo que se hace, no quién lo hace. Es muy normal en la fábrica, "
                "en instrucciones y en noticias: «Der Sensor wird ausgetauscht» (se cambia el sensor). "
                "Se forma con werden conjugado en posición 2 y el Partizip II al final (el mismo del Perfekt). "
                "El objeto en Akkusativ de la frase activa pasa a ser el sujeto en Nominativ: "
                "«Carlos prüft den Motor» → «Der Motor wird geprüft». "
                "Si hace falta decir quién lo hace, se añade von + Dativ, pero casi siempre se omite. "
                "En español suele traducirse con «se»: «Die Produktion wird gestoppt» = «se detiene la producción». "
                "Ojo con werden: con infinitivo es futuro (Kap. 3), con Partizip II es pasivo."),
            beispiele=[
                "Die Produktion wird gestoppt.",
                "Die Maschinen werden ausgeschaltet und gesichert.",
                "Zuerst wird die Stromversorgung geprüft.",
                "Der Sensor wird ausgetauscht",
                "Um elf Uhr wird die Linie wieder gestartet.",
            ],
            fehler=[
                dict(falsch="Die Produktion wird stoppen.", richtig="Die Produktion wird gestoppt.",
                     warum="werden + infinitivo es futuro; el pasivo necesita el Partizip II."),
                dict(falsch="Die Kabel wird geprüft.", richtig="Die Kabel werden geprüft.",
                     warum="El sujeto está en plural (die Kabel) → werden."),
                dict(falsch="Den Sensor wird ausgetauscht.", richtig="Der Sensor wird ausgetauscht.",
                     warum="El sujeto del pasivo va en Nominativ: der Sensor."),
            ],
        ),
        dict(
            id="k-wegen-trotz",
            titel="wegen und trotz + Genitiv",
            muster=("WEGEN + Genitiv = por, a causa de   Wegen DES Ausfalls arbeiten wir am Samstag.\n"
                    "TROTZ + Genitiv = a pesar de        Trotz DES Stresses bleibt sie ruhig.\n"
                    "                                    Trotz DER vielen Tests … (plural)\n"
                    "Con una frase completa (verbo al final): weil / obwohl\n"
                    "   Weil die Linie STEHT, …   ·   Obwohl sie viel Stress HAT, …"),
            erklaerung_es=(
                "wegen (por, a causa de) y trotz (a pesar de) son preposiciones con Genitiv: van con un sustantivo, "
                "no con una frase. Dicen lo mismo que weil y obwohl: «Wegen des Ausfalls …» = «Weil die Linie steht …»; "
                "«Trotz des Stresses …» = «Obwohl sie viel Stress hat …». "
                "Si la frase empieza por wegen/trotz + sustantivo, todo ese grupo ocupa la posición 1 y después viene el verbo: "
                "«Wegen des Ausfalls arbeiten wir alle am Samstag». "
                "Al hablar, mucha gente usa el Dativ (wegen dem Ausfall); por escrito y en el examen, usa el Genitiv."),
            beispiele=[
                "Wegen des Ausfalls arbeiten wir alle am Samstag.",
                "Trotz des teuren Systems steht die Linie",
                "Trotz der vielen Tests wissen sie am Abend immer noch nicht",
                "Trotz des Stresses bleibt Frau Krüger ruhig.",
                "Wegen des Fehlers will Herr Brenner mit dem Hersteller von KIRA sprechen.",
            ],
            fehler=[
                dict(falsch="Wegen der Ausfall arbeiten wir am Samstag.", richtig="Wegen des Ausfalls arbeiten wir am Samstag.",
                     warum="wegen + Genitiv: der Ausfall → des Ausfalls."),
                dict(falsch="Trotz sie viel Stress hat, bleibt sie ruhig.", richtig="Obwohl sie viel Stress hat, bleibt sie ruhig.",
                     warum="trotz solo va con un sustantivo; con una frase completa se usa obwohl."),
                dict(falsch="Wegen des Ausfalls wir arbeiten am Samstag.", richtig="Wegen des Ausfalls arbeiten wir am Samstag.",
                     warum="«Wegen des Ausfalls» ocupa la posición 1; el verbo va justo detrás."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Stillstand",
            absaetze=[
                P("Anfang Dezember, kurz vor dem Ende des Jahres, hat Brenner Technik so viele Aufträge wie nie. "
                  "Vor Weihnachten wollen alle Kunden ihre Teile haben. Die Linie 3 läuft von morgens bis abends, "
                  "und in der Halle werden jeden Tag Hunderte Kisten verpackt.",
                  "A principios de diciembre, poco antes de que acabe el año, Brenner Technik tiene más pedidos que nunca. "
                  "Antes de Navidad todos los clientes quieren sus piezas. La línea 3 funciona de la mañana a la noche, "
                  "y en la nave se embalan cada día cientos de cajas."),
                P("Am Dienstag um zehn Uhr wird es plötzlich still. Ein Motor brummt noch kurz, dann steht die ganze Linie. "
                  "Über der Anlage blinkt eine rote Lampe. Lena schaut auf ihr Tablet: Alles ist grün. "
                  "KIRA hat keine Warnung geschickt.",
                  "El martes a las diez, de repente se hace el silencio. Un motor zumba un momento más y luego toda la línea se para. "
                  "Sobre la instalación parpadea una luz roja. Lena mira su tableta: todo está en verde. "
                  "KIRA no ha enviado ningún aviso."),
                P("Frau Krüger ist sofort da. Sie bleibt ruhig und gibt klare Anweisungen. „Die Produktion wird gestoppt. "
                  "Die Maschinen werden ausgeschaltet und gesichert. Und bitte fassen Sie nichts an.“",
                  "La señora Krüger llega enseguida. Mantiene la calma y da instrucciones claras. —Se detiene la producción. "
                  "Las máquinas se apagan y se bloquean. Y, por favor, no toquen nada."),
                P("Eine Stunde später kommt Herr Brenner in die Halle. Er sieht müde aus. „Es tut mir leid. "
                  "Wegen des Ausfalls arbeiten wir alle am Samstag. Die Kunden warten auf ihre Teile.“",
                  "Una hora después, el señor Brenner entra en la nave. Parece cansado. —Lo siento. "
                  "Por la avería, el sábado trabajamos todos. Los clientes esperan sus piezas."),
                P("Mehmet steht neben Carlos und schaut auf Lenas grünes Tablet. „Trotz des teuren Systems steht die Linie“, "
                  "sagt er leise. „Und niemand weiß, warum.“",
                  "Mehmet está al lado de Carlos y mira la tableta en verde de Lena. —Con un sistema tan caro, y la línea parada "
                  "—dice en voz baja—. Y nadie sabe por qué."),
            ],
            saetze=[
                L("Die Produktion [wird] gestoppt.", falsch=["werden", "ist", "hat"],
                  hinweis="die Produktion = singular → wird; el Partizip II (gestoppt) va al final.",
                  es="Se detiene la producción.", gram=PAS, neu=True),
                S("jeden Tag | werden | Hunderte Kisten | verpackt.",
                  "Hunderte Kisten werden jeden Tag verpackt.",
                  es="Cada día se embalan cientos de cajas.", gram=PAS, neu=True),
                L("[wegen] des Ausfalls arbeiten alle am Samstag.", falsch=["trotz", "weil", "obwohl"],
                  hinweis="Causa + sustantivo en Genitiv (des Ausfalls) → wegen. weil y obwohl necesitan una frase con verbo.",
                  es="Por la avería, todos trabajan el sábado.", gram=WT, neu=True),
                L("Trotz [des] teuren Systems steht die Linie.", falsch=["dem", "der", "das"],
                  hinweis="trotz + Genitiv; das System (neutro) → des teuren Systems.",
                  es="A pesar del sistema tan caro, la línea está parada.", gram=WT, neu=True),
                S("KIRA | hat | keine Warnung | geschickt.",
                  es="KIRA no ha enviado ningún aviso.", gram=PERF, neu=False),
                L("Kurz vor dem Ende [des] Jahres gibt es viele Aufträge.", falsch=["der", "dem", "den"],
                  hinweis="das Jahr (neutro) en Genitiv → des Jahres.",
                  es="Poco antes de final de año hay muchos pedidos.", gram=GEN, neu=False),
            ],
        ),
        dict(
            titel="Die Fehlersuche",
            absaetze=[
                P("Am Nachmittag beginnt die Fehlersuche. Frau Krüger verteilt die Aufgaben. „Zuerst wird die Stromversorgung "
                  "geprüft. Das machen Sie, Herr García. Dann werden die Motoren kontrolliert. Das machen Jonas und Mehmet.“",
                  "Por la tarde empieza la búsqueda de la avería. La señora Krüger reparte las tareas. —Primero se revisa la "
                  "alimentación eléctrica. Eso lo hace usted, señor García. Después se controlan los motores. Eso lo hacen Jonas y Mehmet."),
                P("Carlos misst die Spannung in jedem Schaltschrank. Alles ist in Ordnung. Jonas und Mehmet kontrollieren die Motoren, "
                  "einen nach dem anderen. Auch dort finden sie nichts. Trotz der vielen Tests wissen sie am Abend immer noch nicht, "
                  "warum die Linie steht.",
                  "Carlos mide la tensión en cada armario eléctrico. Todo está en orden. Jonas y Mehmet controlan los motores, "
                  "uno tras otro. Tampoco ahí encuentran nada. A pesar de tantas pruebas, por la noche siguen sin saber "
                  "por qué está parada la línea."),
                P("Lena sitzt mit ihrem Laptop in der Werkstatt. Auf dem Bildschirm werden die Daten der letzten Wochen angezeigt. "
                  "„Das verstehe ich nicht“, sagt sie. „Alle Werte sind normal. Deshalb hat KIRA keinen Alarm gegeben.“",
                  "Lena está sentada con su portátil en el taller. En la pantalla aparecen los datos de las últimas semanas. "
                  "—No lo entiendo —dice—. Todos los valores son normales. Por eso KIRA no ha dado la alarma."),
                P("Mehmet trinkt einen Schluck aus seiner gelben Tasse. „Letzte Woche hat Motor 4 anders geklungen“, sagt er. "
                  "„Ich habe es gehört. Aber das steht ja nicht in Ihren Daten.“",
                  "Mehmet bebe un sorbo de su taza amarilla. —La semana pasada el motor 4 sonaba distinto —dice—. "
                  "Lo oí. Pero eso no sale en sus datos, claro."),
                P("Lena sieht ihn lange an. Carlos denkt an ihre Worte vom Oktober: Eine Maschine merkt nicht, wenn ein Motor "
                  "anders klingt. „Morgen früh prüfe ich den Sensor an Motor 4“, sagt er. Mehmet nickt nur.",
                  "Lena lo mira largo rato. Carlos piensa en lo que ella dijo en octubre: una máquina no se da cuenta de que un motor "
                  "suena distinto. —Mañana temprano reviso el sensor del motor 4 —dice. Mehmet solo asiente."),
            ],
            saetze=[
                S("zuerst | wird | die Stromversorgung | geprüft.",
                  "Die Stromversorgung wird zuerst geprüft.",
                  es="Primero se revisa la alimentación eléctrica.", gram=PAS, neu=True),
                L("Dann [werden] die Motoren kontrolliert.", falsch=["wird", "werdet", "sind"],
                  hinweis="die Motoren = plural → werden + Partizip II.",
                  es="Después se controlan los motores.", gram=PAS, neu=True),
                L("Auf dem Bildschirm werden die Daten [angezeigt].", falsch=["anzeigen", "anzeigt", "angezeigen"],
                  hinweis="Pasivo: werden + Partizip II. Verbo separable: an- + ge- + zeigt → angezeigt.",
                  es="En la pantalla aparecen los datos.", gram=PAS, neu=True),
                L("Trotz [der] vielen Tests wissen sie nichts.", falsch=["den", "dem", "des"],
                  hinweis="trotz + Genitiv plural → der vielen Tests.",
                  es="A pesar de tantas pruebas, no saben nada.", gram=WT, neu=True),
                L("Letzte Woche hat Motor 4 anders [geklungen].", falsch=["klingt", "geklingt", "klang"],
                  hinweis="klingen es irregular: hat geklungen.",
                  es="La semana pasada el motor 4 sonaba distinto.", gram=PERF, neu=False),
                S("Lena | zeigt | die Daten | der letzten Wochen.",
                  es="Lena enseña los datos de las últimas semanas.", gram=GEN, neu=False),
            ],
        ),
        dict(
            titel="Motor 4",
            absaetze=[
                P("Am Mittwoch ist Carlos schon um sechs Uhr in der Halle. Draußen ist es noch dunkel und kalt. "
                  "Er öffnet das kleine Gehäuse an Motor 4 und sieht sich den Sensor genau an. "
                  "Im Oktober hat er ihn selbst eingebaut. Hat er einen Fehler gemacht?",
                  "El miércoles, Carlos ya está en la nave a las seis. Fuera todavía está oscuro y hace frío. "
                  "Abre la pequeña carcasa del motor 4 y examina el sensor con atención. "
                  "En octubre lo instaló él mismo. ¿Se equivocó?"),
                P("Dann sieht er es: Im Stecker des Sensors sind zwei Kabel vertauscht. Der Stecker kommt so vom Hersteller, "
                  "Carlos hat ihn nur eingesteckt. Deshalb misst der Sensor gar nicht die Temperatur des Motors. "
                  "Er schickt seit Wochen immer denselben Wert: 40 Grad.",
                  "Entonces lo ve: en el conector del sensor hay dos cables intercambiados. El conector viene así del fabricante; "
                  "Carlos solo lo enchufó. Por eso el sensor no mide en absoluto la temperatura del motor. "
                  "Desde hace semanas envía siempre el mismo valor: 40 grados."),
                P("Aber der Motor ist immer heißer geworden. Am Dienstag war er zu heiß, und er hat sich automatisch abgeschaltet. "
                  "KIRA hat davon nichts gemerkt.",
                  "Pero el motor se ha ido calentando cada vez más. El martes estaba demasiado caliente y se apagó automáticamente. "
                  "KIRA no se enteró de nada."),
                P("Carlos ruft Frau Krüger und Lena. Lena wird blass. „KIRA ist nur so gut wie ihre Daten“, sagt sie leise.",
                  "Carlos llama a la señora Krüger y a Lena. Lena se pone pálida. —KIRA solo es tan buena como sus datos "
                  "—dice en voz baja."),
                P("Jetzt geht alles schnell. Der Sensor wird ausgetauscht, und die Kabel werden richtig angeschlossen. "
                  "Der Motor wird gereinigt und getestet. Um elf Uhr wird die Linie wieder gestartet.",
                  "Ahora todo va rápido. Se cambia el sensor y los cables se conectan bien. "
                  "Se limpia y se prueba el motor. A las once se vuelve a poner en marcha la línea."),
                P("Mehmet steht neben Motor 4 und hört eine Minute lang zu. Dann nickt er. „Jetzt klingt er wieder richtig.“ "
                  "Carlos lächelt. Er weiß: Den Fehler haben sie zusammen gefunden.",
                  "Mehmet está junto al motor 4 y escucha durante un minuto. Luego asiente. —Ahora vuelve a sonar bien. "
                  "Carlos sonríe. Sabe que el fallo lo han encontrado entre los dos."),
            ],
            saetze=[
                L("Der Sensor [wird] ausgetauscht.", falsch=["werden", "ist", "hat"],
                  hinweis="der Sensor = singular → wird + Partizip II al final.",
                  es="Se cambia el sensor.", gram=PAS, neu=True),
                S("die Kabel | werden | richtig | angeschlossen.",
                  es="Los cables se conectan bien.", gram=PAS, neu=True),
                S("um elf Uhr | wird | die Linie | wieder | gestartet.",
                  "Die Linie wird um elf Uhr wieder gestartet.",
                  es="A las once se vuelve a poner en marcha la línea.", gram=PAS, neu=True),
                L("Der Motor wird gereinigt und [getestet].", falsch=["testen", "testet", "getesten"],
                  hinweis="Pasivo: el Partizip II de testen es getestet.",
                  es="Se limpia y se prueba el motor.", gram=PAS, neu=True),
                L("Im Stecker [des] Sensors sind zwei Kabel vertauscht.", falsch=["der", "dem", "den"],
                  hinweis="der Sensor (masculino) en Genitiv → des Sensors.",
                  es="En el conector del sensor hay dos cables intercambiados.", gram=GEN, neu=False),
                L("Der Motor [ist] immer heißer geworden.", falsch=["hat", "wird", "haben"],
                  hinweis="werden forma el Perfekt con sein: ist … geworden.",
                  es="El motor se ha ido calentando cada vez más.", gram=PERF, neu=False),
            ],
        ),
        dict(
            titel="Samstagsschicht",
            absaetze=[
                P("Am Samstag ist die Halle trotz des Wochenendes voll. Die Teile vom Dienstag werden jetzt produziert und verpackt. "
                  "Trotz des Stresses bleibt Frau Krüger ruhig. Sie hat sogar zwei Bleche Apfelkuchen für alle mitgebracht.",
                  "El sábado, aunque es fin de semana, la nave está llena. Ahora se fabrican y se embalan las piezas del martes. "
                  "A pesar del estrés, la señora Krüger sigue tranquila. Hasta ha traído dos bandejas de tarta de manzana para todos."),
                P("Am Mittag kommt Herr Brenner vorbei. Er gibt jedem die Hand und bleibt bei Carlos stehen. "
                  "„Ich habe gehört, wer den Fehler gefunden hat. Danke.“ – „Das war Teamarbeit“, sagt Carlos. "
                  "„Mehmet hat den Motor gehört.“",
                  "A mediodía pasa el señor Brenner. Da la mano a todos y se para junto a Carlos. "
                  "—Me he enterado de quién encontró el fallo. Gracias. —Ha sido trabajo en equipo —dice Carlos—. "
                  "Mehmet oyó el motor."),
                P("Am Abend ruft Carlos seine Schwester an. „Was für eine Woche!“, erzählt er. „Am Dienstag ist die Linie "
                  "stehen geblieben. Wir haben einen ganzen Tag gesucht. Am Mittwoch habe ich dann den Fehler gefunden: "
                  "Im Stecker eines Sensors waren zwei Kabel vertauscht.“",
                  "Por la noche, Carlos llama a su hermana. —¡Vaya semana! —le cuenta—. El martes se paró la línea. "
                  "Estuvimos buscando un día entero. Y el miércoles encontré el fallo: "
                  "en el conector de un sensor había dos cables intercambiados."),
                P("„Und eure KI hat nichts gemerkt?“, fragt Lucía. „Nein. Aber Mehmet hat mir den richtigen Tipp gegeben. "
                  "Diesmal nicht für das Tippspiel.“ Lucía lacht.",
                  "—¿Y vuestra IA no se dio cuenta de nada? —pregunta Lucía. —No. Pero Mehmet me dio la pista buena. "
                  "Esta vez no para la porra. Lucía se ríe."),
                P("Zum Schluss erzählt Carlos noch eine Neuigkeit. Wegen des Fehlers will Herr Brenner mit dem Hersteller von KIRA "
                  "sprechen. Im Januar fährt Carlos deshalb mit Lena nach München.",
                  "Al final, Carlos le cuenta una novedad. Por el fallo, el señor Brenner quiere hablar con el fabricante de KIRA. "
                  "Por eso, en enero Carlos va a Múnich con Lena."),
            ],
            saetze=[
                L("[trotz] des Stresses bleibt Frau Krüger ruhig.", falsch=["wegen", "obwohl", "weil"],
                  hinweis="Algo en contra (el estrés) + Genitiv → trotz. obwohl y weil necesitan una frase con verbo.",
                  es="A pesar del estrés, la señora Krüger sigue tranquila.", gram=WT, neu=True),
                K("Frau Krüger bleibt ruhig, [obwohl] sie viel Stress hat.", falsch=["trotz", "wegen", "weil"],
                  warum="Detrás viene una frase con el verbo al final (hat) → obwohl. trotz solo va con un sustantivo: trotz des Stresses.",
                  es="La señora Krüger sigue tranquila, aunque tiene mucho estrés.", gram=WT + ["k-obwohl"], neu=True),
                S("die Teile | werden | jetzt | produziert und verpackt.",
                  "Jetzt werden die Teile produziert und verpackt.",
                  es="Ahora se fabrican y se embalan las piezas.", gram=PAS, neu=True),
                L("[wegen] des Fehlers will Herr Brenner mit dem Hersteller sprechen.", falsch=["trotz", "weil", "obwohl"],
                  hinweis="Causa + Genitiv (des Fehlers) → wegen.",
                  es="Por el fallo, el señor Brenner quiere hablar con el fabricante.", gram=WT, neu=True),
                S("am Dienstag | ist | die Linie | stehen geblieben.",
                  "Die Linie ist am Dienstag stehen geblieben.",
                  es="El martes se paró la línea.", gram=PERF, neu=False),
                L("Mehmet hat mir den richtigen Tipp [gegeben].", falsch=["gegebt", "geben", "gibt"],
                  hinweis="geben es irregular: hat gegeben.",
                  es="Mehmet me ha dado la pista buena.", gram=PERF, neu=False),
            ],
        ),
    ],
    abschluss=[
        L("Die Maschinen [werden] ausgeschaltet.", falsch=["wird", "sind", "haben"],
          hinweis="die Maschinen = plural → werden + Partizip II.",
          es="Las máquinas se apagan.", gram=PAS, neu=True),
        S("jeden Morgen | wird | die Linie | kontrolliert.",
          "Die Linie wird jeden Morgen kontrolliert.",
          es="Cada mañana se controla la línea.", gram=PAS, neu=True),
        L("Der Sensor wird von Carlos [geprüft].", falsch=["prüfen", "geprüfen", "prüft"],
          hinweis="Pasivo con la persona que lo hace: von + Dativ; el Partizip II (geprüft) al final.",
          es="El sensor es revisado por Carlos.", gram=PAS, neu=True),
        L("Trotz [des] Schnees fährt Carlos mit dem Fahrrad zur Arbeit.", falsch=["dem", "der", "den"],
          hinweis="trotz + Genitiv; der Schnee (masculino) → des Schnees.",
          es="A pesar de la nieve, Carlos va en bici al trabajo.", gram=WT, neu=True),
        L("Lena kennt die Daten [der] Maschinen.", falsch=["den", "des", "die"],
          hinweis="die Maschinen (plural) en Genitiv → der Maschinen.",
          es="Lena conoce los datos de las máquinas.", gram=GEN, neu=False),
        S("das | ist | der Schaltschrank | der Linie 3.",
          es="Ese es el armario eléctrico de la línea 3.", gram=GEN, neu=False),
        L("Carlos [hat] den Fehler gefunden.", falsch=["ist", "wird", "haben"],
          hinweis="finden forma el Perfekt con haben: hat gefunden.",
          es="Carlos ha encontrado el fallo.", gram=PERF, neu=False),
        L("Frau Krüger hat Apfelkuchen [mitgebracht].", falsch=["mitbringt", "mitgebringt", "gebracht mit"],
          hinweis="Verbo separable: mit- + ge- + bracht → mitgebracht.",
          es="La señora Krüger ha traído tarta de manzana.", gram=PERF, neu=False),
    ],
    wortschatz=[
        W("der", "Auftrag", "Aufträge", "pedido, encargo", "Brenner Technik hat so viele Aufträge wie nie."),
        W("der", "Ausfall", "Ausfälle", "avería, parada", "Wegen des Ausfalls arbeiten wir alle am Samstag."),
        W("die", "Anweisung", "Anweisungen", "instrucción, orden", "Sie bleibt ruhig und gibt klare Anweisungen."),
        W("", "ausschalten", "", "apagar", "Die Maschinen werden ausgeschaltet und gesichert."),
        W("die", "Fehlersuche", "", "búsqueda de averías", "Am Nachmittag beginnt die Fehlersuche."),
        W("die", "Stromversorgung", "", "alimentación eléctrica", "Zuerst wird die Stromversorgung geprüft."),
        W("die", "Spannung", "Spannungen", "tensión (eléctrica)", "Carlos misst die Spannung in jedem Schaltschrank."),
        W("der", "Wert", "Werte", "valor", "Alle Werte sind normal."),
        W("", "klingen", "", "sonar", "Letzte Woche hat Motor 4 anders geklungen."),
        W("der", "Stecker", "Stecker", "conector, enchufe", "Der Stecker kommt so vom Hersteller."),
        W("", "vertauschen", "", "intercambiar (por error)", "Im Stecker des Sensors sind zwei Kabel vertauscht."),
        W("", "austauschen", "", "cambiar, sustituir (una pieza)", "Der Sensor wird ausgetauscht."),
        W("", "anschließen", "", "conectar", "Die Kabel werden richtig angeschlossen."),
        W("der", "Hersteller", "Hersteller", "fabricante", "Wegen des Fehlers will Herr Brenner mit dem Hersteller sprechen."),
        W("der", "Stress", "", "estrés", "Trotz des Stresses bleibt Frau Krüger ruhig."),
    ],
)
