"""Kapitel 16 – Der Prüfer kommt. Zweites Jahr, Januar; Ende des Romans. Neu: Passiv mit Modalverb (muss geprüft
werden, darf nicht blockiert werden, kann eingeschaltet werden; Präteritum konnte … werden; im Nebensatz … werden müssen)
und falls (Bedingung, „por si“; Abgrenzung zu ob). Lange Wiederholung (16 Übungen im Abschluss): zusammen mit Kapitel 15
kommt jede Regel der Kapitel 1–15 mindestens einmal vor."""
from bausteine import S, L, K, P, W

PM = ["k-passiv-modal", "g-passiv"]
KF = ["k-falls", "g-wennals"]

KAPITEL = dict(
    id="kap16", nr=16, titel="Der Prüfer kommt", es="Llega el inspector", zeit="Januar", emoji="🔦",
    wiederholung=["k-reflexiv", "k-perfekt", "k-wechsel", "k-je-desto", "k-obwohl", "k-doppelkonj", "k-wegen-trotz",
                  "k-kasus", "k-werden", "k-komparativ", "k-passiv", "k-n-dekl", "k-konj2-modal", "k-waehrend-dank",
                  "k-partizip-adj", "k-praeteritum", "k-rektion", "k-zuinf", "k-lassen"],
    regeln=[
        dict(
            id="k-passiv-modal",
            titel="Passiv mit Modalverb: muss geprüft werden",
            muster=("Aktiv:   Wir müssen alle Schaltschränke prüfen.\n"
                    "Passiv:  Alle Schaltschränke müssen geprüft werden.\n"
                    "         MODAL (conjugado) …………… PARTICIPIO II + werden (al final)\n"
                    "Präteritum:   Das Problem konnte schnell gelöst werden.\n"
                    "Subordinada:  …, dass alle Schaltschränke geprüft werden müssen.   (el modal, al final del todo)\n"
                    "müssen = hay que · können = se puede · dürfen nicht = no se puede, está prohibido"),
            erklaerung_es=(
                "Cuando lo importante es lo que hay que hacer y no quién lo hace, el alemán usa la pasiva con un verbo "
                "modal: «Bis dahin müssen alle Schaltschränke geprüft werden» (hasta entonces hay que revisar todos los "
                "armarios). El modal se conjuga y va en la posición 2; al final van el participio II y werden en "
                "infinitivo, en ese orden: geprüft werden, repariert werden. "
                "En español suele traducirse con «hay que …», «se puede …» o «no se puede …»: «Die Fluchtwege dürfen nicht "
                "blockiert werden» = no se pueden bloquear las vías de evacuación. "
                "En pasado se pone el modal en Präteritum: «Das Problem konnte schnell gelöst werden». En una subordinada, "
                "el modal conjugado va al final del todo: «…, dass alle Schaltschränke geprüft werden müssen». "
                "Ojo: es werden (infinitivo), no worden; worden solo aparece en el Perfekt de la pasiva."),
            beispiele=[
                "Bis dahin müssen alle Schaltschränke geprüft werden",
                "Die Fluchtwege dürfen nicht blockiert werden",
                "Die Protokolle können auch digital unterschrieben werden",
                "Jetzt kann der Strom wieder eingeschaltet werden",
                "Das Problem konnte schnell gelöst werden",
            ],
            fehler=[
                dict(falsch="Alle Schaltschränke müssen geprüft worden.", richtig="Alle Schaltschränke müssen geprüft werden.",
                     warum="Con modal, la pasiva termina en participio + werden (infinitivo), no worden."),
                dict(falsch="Alle Schaltschränke müssen werden geprüft.", richtig="Alle Schaltschränke müssen geprüft werden.",
                     warum="Orden al final: primero el participio, después werden."),
                dict(falsch="Sie schreibt, dass alle Schaltschränke müssen geprüft werden.",
                     richtig="Sie schreibt, dass alle Schaltschränke geprüft werden müssen.",
                     warum="En la subordinada, el verbo conjugado (müssen) va al final del todo."),
            ],
        ),
        dict(
            id="k-falls",
            titel="falls: por si, en caso de que",
            muster=("Falls du Hilfe brauchst, | sag Bescheid.            (falls … verbo al final)\n"
                    "Ruf mich an,             | falls der Prüfer früher kommt.\n"
                    "Falls ein Teil fehlt,    | bestellen wir es heute noch.   (después: verbo + sujeto)\n"
                    "falls = wenn como condición, con el matiz «por si acaso, en caso de que»\n"
                    "ob = si en preguntas indirectas: Ich weiß nicht, ob der Prüfer Fragen hat."),
            erklaerung_es=(
                "falls introduce una condición, como wenn, pero solo una condición: algo que puede pasar o no. Por eso suena "
                "a «por si» o «en caso de que»: «Falls du Hilfe brauchst, sag Bescheid». wenn sirve también para el tiempo "
                "(cuando, cada vez que); falls nunca. "
                "Es una subordinada: el verbo conjugado va al final («Falls das Wasser weiter steigt, …»). Si la frase "
                "empieza con falls, la principal empieza con el verbo: «Falls ein Teil fehlt, bestellen wir es heute noch». "
                "No lo confundas con ob: el «si» de las preguntas indirectas («No sé si viene») es siempre ob, nunca falls "
                "ni wenn."),
            beispiele=[
                "Falls du Hilfe brauchst, sag Bescheid",
                "Und falls wir etwas nicht schaffen?",
                "Falls ein Teil fehlt, bestellen wir es heute noch",
                "Falls das Wasser weiter steigt, rufen wir die Feuerwehr",
                "Falls Sie noch Fragen haben, rufen Sie Herrn Martínez an",
            ],
            fehler=[
                dict(falsch="Falls du brauchst Hilfe, sag Bescheid.", richtig="Falls du Hilfe brauchst, sag Bescheid.",
                     warum="falls es subordinada: el verbo conjugado va al final."),
                dict(falsch="Falls ein Teil fehlt, wir bestellen es heute noch.", richtig="Falls ein Teil fehlt, bestellen wir es heute noch.",
                     warum="Después de la subordinada, la principal empieza con el verbo."),
                dict(falsch="Ich weiß nicht, falls der Prüfer Fragen hat.", richtig="Ich weiß nicht, ob der Prüfer Fragen hat.",
                     warum="En una pregunta indirecta, «si» es ob."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Zurück im Schnee",
            absaetze=[
                P("Anfang Januar ist Ariel zurück aus Valencia. Er hat zwei Kilo zugenommen. „Meine Mutter hat jeden Tag für "
                  "zehn Personen gekocht“, erzählt er in der Werkstatt. Draußen liegt dicker Schnee, und das Thermometer zeigt "
                  "minus acht Grad. Auch Ana ist wieder da. „Ich habe mich in Lissabon gut erholt“, sagt sie. „Aber jetzt "
                  "friere ich.“",
                  "A principios de enero, Ariel ha vuelto de Valencia. Ha engordado dos kilos. —Mi madre ha cocinado cada día "
                  "para diez personas —cuenta en el taller. Fuera hay mucha nieve, y el termómetro marca ocho grados bajo "
                  "cero. Ana también ha vuelto. —En Lisboa he descansado bien —dice—. Pero ahora me congelo."),
                P("Jonas kommt mit einem breiten Lächeln herein. „Sieben Wochen ohne Zigarette!“ Neo klopft ihm auf die "
                  "Schulter und gibt ihm einen Apfel. „Für den Halbmarathon.“ Jonas hat sich sogar schon für den Lauf im "
                  "April angemeldet.",
                  "Jonas entra con una gran sonrisa. —¡Siete semanas sin un cigarrillo! Neo le da una palmada en el hombro y "
                  "le da una manzana. —Para la media maratón. Jonas incluso se ha inscrito ya en la carrera de abril."),
                P("Um neun Uhr kommt eine E-Mail von Frau Krüger: „Ende Januar kommt ein Prüfer von der Versicherung. Er prüft "
                  "die elektrischen Anlagen der ganzen Firma. Bis dahin müssen alle Schaltschränke geprüft werden. Die "
                  "Protokolle müssen bis Ende Januar unterschrieben werden.“",
                  "A las nueve llega un correo de la señora Krüger: «A finales de enero viene un inspector de la aseguradora. "
                  "Revisará las instalaciones eléctricas de toda la empresa. Hasta entonces hay que revisar todos los armarios "
                  "eléctricos. Los protocolos tienen que estar firmados antes de finales de enero»."),
                P("Ariel liest die E-Mail zweimal. Drei Wochen für alle Schaltschränke, das ist knapp. Neo sieht sein Gesicht. "
                  "„Falls du Hilfe brauchst, sag Bescheid.“ Ana ist nervös. „Und falls wir etwas nicht schaffen?“ – „Dann "
                  "arbeiten wir eben länger“, sagt Ariel. „Aber wir schaffen das.“",
                  "Ariel lee el correo dos veces. Tres semanas para todos los armarios: va muy justo. Neo le ve la cara. —Si "
                  "necesitas ayuda, avisa. Ana está nerviosa. —¿Y si no conseguimos hacerlo todo? —Pues entonces trabajamos "
                  "más horas —dice Ariel—. Pero lo vamos a conseguir."),
            ],
            saetze=[
                L("Bis dahin müssen alle Schaltschränke geprüft [werden].", falsch=["worden", "wird", "geworden"],
                  hinweis="Pasiva con modal: modal conjugado … participio II + werden (infinitivo) al final.",
                  es="Hasta entonces hay que revisar todos los armarios eléctricos.", gram=PM, neu=True),
                S("die Protokolle | müssen | bis Ende Januar | unterschrieben werden.",
                  "Bis Ende Januar müssen die Protokolle unterschrieben werden.",
                  es="Los protocolos tienen que estar firmados antes de finales de enero.", gram=PM, neu=True),
                K("[Falls] du Hilfe brauchst, sag Bescheid.", falsch=["Ob", "Als", "Wann"],
                  warum="Condición (por si) con el verbo al final → falls. ob es para preguntas indirectas, als para el pasado y wann para preguntar.",
                  es="Si necesitas ayuda, avísame.", gram=KF, neu=True),
                L("Und falls wir etwas nicht [schaffen]?", falsch=["schafft", "geschafft", "schaffe"],
                  hinweis="falls lleva el verbo conjugado al final; wir → schaffen.",
                  es="¿Y si no conseguimos hacerlo todo?", gram=KF, neu=True),
                L("Ich habe [mich] in Lissabon gut erholt.", falsch=["mir", "sich", "ich"],
                  hinweis="sich erholen: no hay otro objeto → Akkusativ; con ich → mich.",
                  es="En Lisboa he descansado bien.", gram=["k-reflexiv"], neu=False),
                L("Meine Mutter [hat] jeden Tag für zehn Personen gekocht.", falsch=["ist", "habe", "wird"],
                  hinweis="kochen forma el Perfekt con haben; meine Mutter → hat.",
                  es="Mi madre ha cocinado cada día para diez personas.", gram=["k-perfekt"], neu=False),
            ],
        ),
        dict(
            titel="Ein Plan für drei Wochen",
            absaetze=[
                P("Am Nachmittag setzen sich Ariel und Ana mit einem großen Plan an den Tisch. „Was muss alles gemacht "
                  "werden?“, fragt Ana. Ariel schreibt eine Liste. Zuerst kommen die Schaltschränke der Linien 1 bis 3, dann "
                  "die Halle 2, die Werkstatt und der Keller.",
                  "Por la tarde, Ariel y Ana se sientan a la mesa con un plan grande. —¿Qué hay que hacer? —pregunta Ana. "
                  "Ariel escribe una lista. Primero van los armarios eléctricos de las líneas 1 a 3; luego la nave 2, el "
                  "taller y el sótano."),
                P("An der Presse gibt es ein Problem: Der Notausschalter klemmt. „Der muss sofort repariert werden“, sagt "
                  "Ariel. „Falls ein Teil fehlt, bestellen wir es heute noch. Ich will nicht wieder drei Wochen warten.“ Ana "
                  "lacht. Sie denkt an den Umrichter im November.",
                  "En la prensa hay un problema: la seta de emergencia se atasca. —Hay que repararla enseguida —dice Ariel—. "
                  "Si falta una pieza, la pedimos hoy mismo. No quiero volver a esperar tres semanas. Ana se ríe. Piensa en "
                  "el variador de noviembre."),
                P("Dann gehen die beiden ins Lager. Vor der Tür stehen schon wieder drei Kartons. „Die Fluchtwege dürfen nicht "
                  "blockiert werden“, sagt Ana streng. Neo hebt die Hände. „Die sind nicht von mir!“ Zusammen stellen sie die "
                  "Kartons ins Regal.",
                  "Después, los dos van al almacén. Delante de la puerta vuelve a haber tres cajas. —Las vías de evacuación no "
                  "se pueden bloquear —dice Ana muy seria. Neo levanta las manos. —¡No son mías! Entre todos meten las cajas "
                  "en la estantería."),
                P("Später hat Ole eine gute Idee: „Die Protokolle können auch digital unterschrieben werden. Dann muss niemand "
                  "Papier suchen.“ Lena ist einverstanden. Auch die Daten von KIRA lassen sich direkt an den Prüfer schicken. "
                  "Ariel ist erleichtert. Je besser der Plan ist, desto ruhiger schläft er.",
                  "Más tarde, Ole tiene una buena idea: —Los protocolos también se pueden firmar en digital. Así nadie tiene "
                  "que buscar papeles. Lena está de acuerdo. También los datos de KIRA se pueden enviar directamente al "
                  "inspector. Ariel se siente aliviado. Cuanto mejor es el plan, más tranquilo duerme."),
            ],
            saetze=[
                L("Die Fluchtwege [dürfen] nicht blockiert werden.", falsch=["darf", "dürft", "darfst"],
                  hinweis="Prohibición en pasiva: dürfen + nicht … participio + werden; die Fluchtwege (ellos) → dürfen.",
                  es="Las vías de evacuación no se pueden bloquear.", gram=PM, neu=True),
                L("Die Protokolle können auch digital [unterschrieben] werden.", falsch=["unterschreiben", "unterschrieb", "unterschreibt"],
                  hinweis="Pasiva: participio II + werden → unterschrieben werden.",
                  es="Los protocolos también se pueden firmar en digital.", gram=PM, neu=True),
                S("falls ein Teil fehlt, | bestellen | wir | es | heute noch.",
                  es="Si falta una pieza, la pedimos hoy mismo.", gram=KF, neu=True),
                L("Der Notausschalter [muss] sofort repariert werden.", falsch=["müssen", "musst", "müsst"],
                  hinweis="El modal se conjuga con el sujeto (der Notausschalter → muss); al final, participio + werden.",
                  es="Hay que reparar la seta de emergencia enseguida.", gram=PM, neu=True),
                L("Zusammen stellen sie die Kartons [ins] Regal.", falsch=["im", "in dem", "in der"],
                  hinweis="stellen → ¿adónde? → Akkusativ: in das → ins Regal.",
                  es="Entre todos meten las cajas en la estantería.", gram=["k-wechsel"], neu=False),
                K("Je besser der Plan ist, [desto] ruhiger schläft er.", falsch=["als", "dann", "so"],
                  warum="je + comparativo (verbo al final), desto + comparativo + verbo.",
                  es="Cuanto mejor es el plan, más tranquilo duerme.", gram=["k-je-desto"], neu=False),
            ],
        ),
        dict(
            titel="Wasser im Keller",
            absaetze=[
                P("In der zweiten Woche wird es plötzlich warm. Der Schnee schmilzt, und am Montagmorgen meldet KIRA eine hohe "
                  "Luftfeuchtigkeit im Keller. Ariel schaltet sofort die Sicherung für den Keller aus. Dann gehen er und Neo "
                  "vorsichtig hinunter. Auf dem Boden steht fünf Zentimeter hoch Wasser, direkt neben dem alten Verteiler.",
                  "En la segunda semana, de repente hace calor. La nieve se derrite y el lunes por la mañana KIRA avisa de una "
                  "humedad alta en el sótano. Ariel desconecta enseguida el fusible del sótano. Luego bajan él y Neo con "
                  "cuidado. En el suelo hay cinco centímetros de agua, justo al lado del cuadro de distribución viejo."),
                P("„Der Strom im Keller darf nicht eingeschaltet werden, bevor alles trocken ist“, sagt Ariel. Neo nickt. „Falls das Wasser weiter steigt, rufen wir die Feuerwehr.“ Dann holt er eine "
                  "Taschenlampe aus der Jacke. Natürlich die alte.",
                  "—No se puede conectar la corriente del sótano antes de que todo esté seco —dice Ariel. Neo asiente. —Si el agua sigue subiendo, llamamos a los bomberos. Luego saca una linterna de la "
                  "chaqueta. La vieja, claro."),
                P("Neo kennt den Keller seit zwanzig Jahren. Er weiß, wo der alte Abfluss ist, und findet ihn unter einem Brett. "
                  "Der Abfluss ist verstopft. Mit einem Draht macht Neo ihn frei, und langsam läuft das Wasser ab. „Das steht in "
                  "keinem Plan“, sagt er stolz. „Und KIRA weiß es auch nicht.“",
                  "Neo conoce el sótano desde hace veinte años. Sabe dónde está el desagüe viejo y lo encuentra debajo de una "
                  "tabla. El desagüe está atascado. Con un alambre, Neo lo desatasca y el agua se va poco a poco. —Esto no "
                  "está en ningún plano —dice orgulloso—. Y KIRA tampoco lo sabe."),
                P("Am Nachmittag ist der Boden trocken. Ana misst die Isolation des Verteilers, und alle Werte sind gut. „Jetzt "
                  "kann der Strom wieder eingeschaltet werden“, sagt sie. Am Abend schreibt Ariel in seinen Bericht: „Das "
                  "Problem konnte schnell gelöst werden.“ Obwohl der Tag chaotisch war, sind alle zufrieden. Nicht nur die "
                  "Technik ist wichtig, sondern auch die Erfahrung.",
                  "Por la tarde, el suelo está seco. Ana mide el aislamiento del cuadro, y todos los valores están bien. "
                  "—Ahora se puede volver a conectar la corriente —dice. Por la noche, Ariel escribe en su informe: «El "
                  "problema se pudo resolver rápido». Aunque el día ha sido caótico, todos están contentos. No solo es "
                  "importante la técnica, sino también la experiencia."),
            ],
            saetze=[
                L("Der Strom im Keller darf nicht [eingeschaltet] werden.", falsch=["einschalten", "eingeschalten", "geeinschaltet"],
                  hinweis="Participio II de einschalten: el ge- va después del prefijo → eingeschaltet.",
                  es="No se puede conectar la corriente del sótano.", gram=PM, neu=True),
                L("Falls das Wasser weiter [steigt], rufen wir die Feuerwehr.", falsch=["steigen", "gestiegen", "stieg"],
                  hinweis="falls lleva el verbo conjugado al final de su frase; das Wasser → steigt.",
                  es="Si el agua sigue subiendo, llamamos a los bomberos.", gram=KF, neu=True),
                S("jetzt | kann | der Strom | wieder | eingeschaltet werden.",
                  "Der Strom kann jetzt wieder eingeschaltet werden.",
                  es="Ahora se puede volver a conectar la corriente.", gram=PM, neu=True),
                L("Das Problem [konnte] schnell gelöst werden.", falsch=["kannte", "konnten", "konntet"],
                  hinweis="Pasiva con modal en Präteritum: konnte + participio + werden; das Problem → konnte.",
                  es="El problema se pudo resolver rápido.", gram=PM, neu=True),
                K("[Obwohl] der Tag chaotisch war, sind alle zufrieden.", falsch=["Trotz", "Deshalb", "Weil"],
                  warum="Contraste (aunque) con el verbo al final → obwohl. trotz es preposición; deshalb no lleva el verbo al final.",
                  es="Aunque el día ha sido caótico, todos están contentos.", gram=["k-obwohl"], neu=False),
                K("Nicht nur die Technik ist wichtig, [sondern] auch die Erfahrung.", falsch=["aber", "oder", "denn"],
                  warum="nicht nur … sondern auch = no solo …, sino también.",
                  es="No solo es importante la técnica, sino también la experiencia.", gram=["k-doppelkonj"], neu=False),
            ],
        ),
        dict(
            titel="Der Prüfer",
            absaetze=[
                P("Am letzten Freitag im Januar kommt Herr Dr. Lang von der Versicherung. Er ist ein ruhiger Mann mit grauem "
                  "Bart und einem dicken Ordner. Er spricht wenig und schreibt viel. Frau Krüger ist nervös. „Was passiert, "
                  "falls er einen Fehler findet?“ Aber Ariel hat keine Angst: Alle Schaltschränke sind geprüft.",
                  "El último viernes de enero llega el doctor Lang, de la aseguradora. Es un hombre tranquilo, con barba gris "
                  "y una carpeta gruesa. Habla poco y escribe mucho. La señora Krüger está nerviosa. —¿Qué pasa si encuentra "
                  "un fallo? Pero Ariel no tiene miedo: todos los armarios están revisados."),
                P("Drei Stunden lang gehen sie durch die Firma. Herr Dr. Lang öffnet jeden Schaltschrank und prüft die "
                  "Beschriftung. Im Keller fragt er nach dem Wasser, und Ariel zeigt ihm den Bericht. Nur an einem Schrank "
                  "fehlt ein Schild. „Das muss noch ergänzt werden.“ Ana macht es in fünf Minuten.",
                  "Durante tres horas recorren la empresa. El doctor Lang abre cada armario eléctrico y revisa la rotulación. "
                  "En el sótano pregunta por el agua, y Ariel le enseña el informe. Solo en un armario falta una etiqueta. "
                  "—Eso hay que completarlo todavía. Ana lo hace en cinco minutos."),
                P("Am Ende sitzen alle im Büro. „Die Anlagen sind in einem sehr guten Zustand“, sagt Herr Dr. Lang. „Wegen der "
                  "guten Dokumentation bin ich heute früher fertig.“ Frau Krüger lächelt erleichtert. „Falls Sie noch Fragen "
                  "haben, rufen Sie Herrn Martínez an. Er kennt jede Schraube.“",
                  "Al final, todos están sentados en la oficina. —Las instalaciones están en muy buen estado —dice el doctor "
                  "Lang—. Por la buena documentación, hoy termino antes. La señora Krüger sonríe aliviada. —Si tiene más "
                  "preguntas, llame al señor Martínez. Conoce cada tornillo."),
                P("Am Abend steht Ariel auf seinem Balkon. Unten im Park liegt noch ein bisschen Schnee. Er denkt an seinen "
                  "ersten Tag: Damals hat er fast nichts verstanden und immer nur „Alles klar“ gesagt. Heute hat er einem "
                  "Prüfer die ganze Anlage erklärt. Aus dem einen Jahr bei Brenner Technik ist schon ein "
                  "zweites geworden. Und es werden noch mehr.",
                  "Por la noche, Ariel está en su balcón. Abajo, en el parque, todavía queda un poco de nieve. Piensa en su "
                  "primer día: entonces no entendió casi nada y solo decía «Alles klar». Hoy le ha explicado a un inspector "
                  "toda la instalación. De aquel año en Brenner Technik ya ha salido un segundo. Y vendrán más."),
            ],
            saetze=[
                L("Das muss noch [ergänzt] werden.", falsch=["ergänzen", "geergänzt", "ergänzte"],
                  hinweis="Pasiva con modal: muss + participio II + werden. ergänzen no lleva ge- (como los verbos con er-, be-, ver-).",
                  es="Eso hay que completarlo todavía.", gram=PM, neu=True),
                K("Was passiert, [falls] er einen Fehler findet?", falsch=["ob", "als", "dass"],
                  warum="Una condición posible → falls, con el verbo al final.",
                  es="¿Qué pasa si encuentra un fallo?", gram=KF, neu=True),
                L("Falls Sie noch Fragen [haben], rufen Sie Herrn Martínez an.", falsch=["hat", "habt", "gehabt"],
                  hinweis="falls lleva el verbo conjugado al final; Sie → haben.",
                  es="Si tiene más preguntas, llame al señor Martínez.", gram=KF, neu=True),
                L("[Wegen] der guten Dokumentation bin ich heute früher fertig.", falsch=["Trotz", "Obwohl", "Weil"],
                  hinweis="Causa con un sustantivo en Genitiv → wegen. weil necesita una frase con verbo; trotz significa lo contrario.",
                  es="Por la buena documentación, hoy termino antes.", gram=["k-wegen-trotz"], neu=False),
                L("Ariel zeigt [ihm] den Bericht.", falsch=["ihn", "er", "sein"],
                  hinweis="zeigen: a quién → Dativ; er → ihm.",
                  es="Ariel le enseña el informe.", gram=["k-kasus"], neu=False),
                L("Aus dem einen Jahr ist schon ein zweites [geworden].", falsch=["worden", "gewesen", "werden"],
                  hinweis="werden como verbo principal (convertirse) → Perfekt con sein: ist … geworden. «worden» solo se usa en la pasiva.",
                  es="De aquel año ya ha salido un segundo.", gram=["k-werden"], neu=False),
            ],
        ),
    ],
    abschluss=[
        S("Frau Krüger schreibt, | dass | alle Schaltschränke | geprüft werden | müssen.",
          es="La señora Krüger escribe que hay que revisar todos los armarios eléctricos.", gram=PM, neu=True),
        L("Der Bericht [kann] auch digital geschickt werden.", falsch=["können", "kannst", "könnt"],
          hinweis="El modal se conjuga con el sujeto: der Bericht → kann.",
          es="El informe también se puede enviar en digital.", gram=PM, neu=True),
        L("Hier [darf] nicht geraucht werden.", falsch=["dürfen", "darfst", "dürft"],
          hinweis="Prohibición en pasiva sin sujeto: darf + nicht … geraucht werden.",
          es="Aquí no se puede fumar.", gram=PM, neu=True),
        K("Nimm einen Schirm mit, [falls] es regnet.", falsch=["ob", "als", "dass"],
          warum="Por si (condición posible) → falls, con el verbo al final.",
          es="Llévate un paraguas por si llueve.", gram=KF, neu=True),
        L("Falls der Prüfer früher [kommt], ruf mich bitte an.", falsch=["kommen", "gekommen", "kam"],
          hinweis="falls lleva el verbo conjugado al final; der Prüfer → kommt.",
          es="Si el inspector viene antes, llámame, por favor.", gram=KF, neu=True),
        K("Ich weiß nicht, [ob] der Prüfer Fragen hat.", falsch=["falls", "wenn", "weil"],
          warum="Pregunta indirecta de sí o no → ob. falls y wenn introducen una condición, no una pregunta.",
          es="No sé si el inspector tiene preguntas.", gram=["k-falls", "g-ob"], neu=True),
        L("Diesmal haben wir einen [besseren] Plan als im November.", falsch=["bessere", "besser", "guten"],
          hinweis="Comparativo delante de un sustantivo: se declina; einen + masculino → besseren.",
          es="Esta vez tenemos un plan mejor que en noviembre.", gram=["k-komparativ"], neu=False),
        L("Jeder Schaltschrank [wird] vom Prüfer geöffnet.", falsch=["werden", "wirst", "hat"],
          hinweis="Passiv Präsens: wird + participio II; jeder Schaltschrank → wird.",
          es="Cada armario eléctrico lo abre el inspector.", gram=["k-passiv"], neu=False),
        L("Frau Krüger dankt [Herrn] Martínez für die gute Arbeit.", falsch=["Herr", "Herren", "Herrns"],
          hinweis="Herr es de la N-Deklination: en Dativ (danken) → Herrn.",
          es="La señora Krüger le da las gracias al señor Martínez por el buen trabajo.", gram=["k-n-dekl"], neu=False),
        L("Du [solltest] dich warm anziehen, es ist minus acht Grad.", falsch=["solltet", "sollten", "sollte"],
          hinweis="Consejo → Konjunktiv II de sollen; con du: solltest.",
          es="Deberías abrigarte, estamos a ocho bajo cero.", gram=["k-konj2-modal"], neu=False),
        L("[Dank] Neos Erfahrung war der Keller schnell trocken.", falsch=["Trotz", "Obwohl", "Während"],
          hinweis="dank + Genitiv = gracias a (algo positivo).",
          es="Gracias a la experiencia de Neo, el sótano se secó enseguida.", gram=["k-waehrend-dank"], neu=False),
        L("Neo macht den [verstopften] Abfluss frei.", falsch=["verstopfte", "verstopft", "verstopftes"],
          hinweis="Participio como adjetivo: den + masculino → -en (den verstopften Abfluss).",
          es="Neo desatasca el desagüe atascado.", gram=["k-partizip-adj"], neu=False),
        L("Im Bericht steht: Neo [fand] den alten Abfluss unter einem Brett.", falsch=["findete", "fund", "gefunden"],
          hinweis="finden es irregular: Präteritum fand.",
          es="En el informe pone: Neo encontró el desagüe viejo debajo de una tabla.", gram=["k-praeteritum"], neu=False),
        L("Herr Dr. Lang fragt [nach] dem Wasser im Keller.", falsch=["über", "für", "um"],
          hinweis="preguntar por algo = fragen nach + Dativ.",
          es="El doctor Lang pregunta por el agua del sótano.", gram=["k-rektion"], neu=False),
        L("Vergiss nicht, die Sicherung [auszuschalten].", falsch=["zu ausschalten", "ausschalten", "ausgeschaltet"],
          hinweis="ausschalten es separable: zu va en medio → auszuschalten.",
          es="No olvides desconectar el fusible.", gram=["k-zuinf"], neu=False),
        L("Die Daten von KIRA [lassen] sich direkt an den Prüfer schicken.", falsch=["lässt", "lasst", "werden"],
          hinweis="sich lassen + infinitivo = se pueden …; die Daten (ellos) → lassen.",
          es="Los datos de KIRA se pueden enviar directamente al inspector.", gram=["k-lassen"], neu=False),
    ],
    wortschatz=[
        W("der", "Prüfer", "Prüfer", "inspector", "Ende Januar kommt ein Prüfer von der Versicherung."),
        W("die", "Versicherung", "Versicherungen", "aseguradora, seguro", "Ende Januar kommt ein Prüfer von der Versicherung."),
        W("", "zunehmen (hat zugenommen)", "", "engordar", "Er hat zwei Kilo zugenommen."),
        W("", "Bescheid sagen", "", "avisar", "Falls du Hilfe brauchst, sag Bescheid."),
        W("", "knapp", "", "justo (de tiempo)", "Drei Wochen für alle Schaltschränke, das ist knapp."),
        W("der", "Notausschalter", "Notausschalter", "seta de emergencia", "Der Notausschalter klemmt."),
        W("", "klemmen", "", "atascarse", "Der Notausschalter klemmt."),
        W("", "blockieren", "", "bloquear", "Die Fluchtwege dürfen nicht blockiert werden."),
        W("", "schmelzen (schmilzt)", "", "derretirse", "Der Schnee schmilzt."),
        W("die", "Luftfeuchtigkeit", "", "humedad (del aire)", "KIRA meldet eine hohe Luftfeuchtigkeit im Keller."),
        W("der", "Verteiler", "Verteiler", "cuadro de distribución", "Auf dem Boden steht Wasser, direkt neben dem alten Verteiler."),
        W("der", "Abfluss", "Abflüsse", "desagüe", "Er weiß, wo der alte Abfluss ist."),
        W("", "verstopft", "", "atascado", "Der Abfluss ist verstopft."),
        W("die", "Feuerwehr", "", "bomberos", "Falls das Wasser weiter steigt, rufen wir die Feuerwehr."),
        W("der", "Zustand", "Zustände", "estado", "Die Anlagen sind in einem sehr guten Zustand."),
    ],
)
