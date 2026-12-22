"""Kapitel 14 – Warten auf den Umrichter. Zweites Jahr, November. Neu: Verben mit Präposition (warten auf,
sich freuen auf/über, denken an, sprechen über, Angst haben vor, sich kümmern um; darauf/worauf …) und
zu + Infinitiv (Ich habe keine Lust, … zu …; trennbar: aufzuhören). Wiederholung: Präteritum, Wechselpräpositionen,
Komparativ, N-Deklination, obwohl, weder … noch, Partizip als Adjektiv, Konjunktiv II der Modalverben,
dank + Genitiv, Verben mit Dativ, Passiv, Relativsatz im Dativ."""
from bausteine import S, L, K, P, W

RE = ["k-rektion", "g-rektion"]
ZU = ["k-zuinf", "g-zuinf"]

KAPITEL = dict(
    id="kap14", nr=14, titel="Warten auf den Umrichter", es="Esperando el variador", zeit="November", emoji="⏳",
    wiederholung=["k-praeteritum", "k-wechsel", "k-komparativ", "k-n-dekl", "k-obwohl", "k-doppelkonj",
                  "k-partizip-adj", "k-konj2-modal", "k-waehrend-dank", "k-verben-dativ", "k-passiv",
                  "k-relativ-dativ"],
    regeln=[
        dict(
            id="k-rektion",
            titel="Verben mit Präposition: warten auf, denken an … – darauf, worauf",
            muster=("warten auf + Akk · sich freuen auf + Akk (lo que viene) · sich freuen über + Akk (lo que ya hay)\n"
                    "denken an + Akk · sprechen über + Akk · sich kümmern um + Akk · sich ärgern über + Akk\n"
                    "Angst haben vor + Dat · sprechen mit + Dat\n"
                    "cosas:    darauf · daran · darüber · darum · davor   (da + r + preposición que empieza por vocal)\n"
                    "pregunta: Worauf? · Woran? · Worüber? · Wovor?       (personas: Auf wen? An wen? Mit wem?)"),
            erklaerung_es=(
                "Muchos verbos van siempre con la misma preposición, y a menudo no es la del español: esperar algo → "
                "warten auf («Wir warten seit drei Wochen auf den neuen Umrichter»), pensar en → denken an, hablar de → "
                "sprechen über, tener miedo de → Angst haben vor. Apréndelos con la preposición y el caso, como una sola palabra. "
                "Ojo con sich freuen: auf = algo que va a llegar («Ich freue mich schon auf den Lauf im April»); über = algo "
                "que ya ha pasado o que ya tienes. "
                "Si hablas de una cosa ya mencionada, no digas «auf es» ni «um es»: usa da- + preposición: «Ich kümmere mich "
                "sofort darum». Si la preposición empieza por vocal, se añade una r: darauf, daran, darüber. "
                "Para preguntar por una cosa, wo- + preposición: «Worauf warten wir noch?». Para personas se usa la "
                "preposición con el pronombre: «Auf wen wartest du? – Auf Jonas»."),
            beispiele=[
                "Wir warten seit drei Wochen auf den neuen Umrichter",
                "Worauf warten wir noch, Herr Martínez?",
                "Ich kümmere mich sofort darum.",
                "Ich freue mich schon auf den Lauf im April.",
                "Ich habe ein bisschen Angst vor dem Wochenende.",
            ],
            fehler=[
                dict(falsch="Wir warten seit drei Wochen für den Umrichter.", richtig="Wir warten seit drei Wochen auf den Umrichter.",
                     warum="esperar algo = warten auf + Akkusativ (no für)."),
                dict(falsch="Ich kümmere mich sofort um es.", richtig="Ich kümmere mich sofort darum.",
                     warum="Para una cosa no se dice preposición + es: da- + preposición → darum."),
                dict(falsch="Was warten wir noch?", richtig="Worauf warten wir noch?",
                     warum="La pregunta lleva la preposición del verbo: wo- + r + auf → worauf."),
            ],
        ),
        dict(
            id="k-zuinf",
            titel="zu + Infinitiv: Ich habe keine Lust, … zu …",
            muster=("Ich habe keine Lust,          | den Monatsbericht zu schreiben.\n"
                    "Es ist nicht leicht,          | nach zehn Jahren aufzuhören.     (separable: auf-zu-hören)\n"
                    "Vergessen Sie nicht,          | den Bericht bis Freitag zu schicken.\n"
                    "tras: Lust / Zeit / Angst haben · versuchen · vergessen · beschließen · anfangen · aufhören ·\n"
                    "      es ist wichtig / leicht / schwer\n"
                    "SIN zu: modales y werden →   Ariel muss den Bericht schicken."),
            erklaerung_es=(
                "Donde el español pone «de / para + infinitivo» («no tengo ganas de escribir el informe»), el alemán "
                "pone coma, el resto de la frase y zu + infinitivo al final: «Ich habe keine Lust, den Monatsbericht zu "
                "schreiben». En los verbos separables, zu va en medio y se escribe junto: aufhören → aufzuhören, anrufen → "
                "anzurufen («Ich habe beschlossen, mit dem Rauchen aufzuhören»). "
                "Aparece después de expresiones como keine Lust / keine Zeit haben, versuchen, vergessen, beschließen y "
                "es ist wichtig / leicht / schwer. El infinitivo con zu no tiene sujeto propio: es el mismo de la frase principal. "
                "Con los modales (müssen, können, wollen…) y con werden NO hay zu: «Ariel muss den Bericht schicken». "
                "Consejo: en vez de encadenar modales («Ich muss versuchen können…»), usa una frase con zu, corta y clara."),
            beispiele=[
                "Ich habe beschlossen, mit dem Rauchen aufzuhören",
                "Es ist nicht leicht, nach zehn Jahren aufzuhören.",
                "Ich habe keine Lust, den Monatsbericht zu schreiben",
                "vergessen Sie nicht, den Bericht bis Freitag zu schicken.",
            ],
            fehler=[
                dict(falsch="Ich habe keine Lust, zu schreiben den Bericht.", richtig="Ich habe keine Lust, den Bericht zu schreiben.",
                     warum="zu + infinitivo va siempre al final de la frase."),
                dict(falsch="Ich habe beschlossen, mit dem Rauchen zu aufhören.", richtig="Ich habe beschlossen, mit dem Rauchen aufzuhören.",
                     warum="En los verbos separables, zu va entre el prefijo y el verbo, todo junto: aufzuhören."),
                dict(falsch="Ariel muss den Bericht bis Freitag zu schicken.", richtig="Ariel muss den Bericht bis Freitag schicken.",
                     warum="Después de un modal (müssen, können …) el infinitivo va sin zu."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Worauf warten wir?",
            absaetze=[
                P("Anfang November liegt jeden Morgen Nebel über der Stadt. In der Halle läuft die Linie 3 seit zwei Wochen "
                  "langsamer als normal. KIRA hatte den Fehler früh gemeldet: Der Umrichter einer Pumpe wird zu heiß. Die Linie schafft nur noch achtzig Prozent.",
                  "A principios de noviembre, cada mañana hay niebla sobre la ciudad. En la nave, la línea 3 funciona desde hace "
                  "dos semanas más despacio de lo normal. KIRA había avisado pronto del fallo: el variador de una bomba se "
                  "calienta demasiado. La línea solo llega ya al ochenta por ciento."),
                P("Am Montag kommt Frau Krüger in die Werkstatt. „Worauf warten wir noch, Herr Martínez?“ – „Auf das Ersatzteil. "
                  "Ich habe es schon im Oktober bestellt, aber der Lieferant schickt es nicht.“ Frau Krüger seufzt. „Bitte rufen Sie heute noch einmal dort an.“",
                  "El lunes, la señora Krüger entra en el taller. —¿A qué estamos esperando todavía, señor Martínez? —Al repuesto. "
                  "Lo pedí ya en octubre, pero el proveedor no lo envía. La señora Krüger suspira. —Por favor, llame hoy otra vez."),
                P("Ariel ruft sofort beim Lieferanten an. „Wir warten seit drei Wochen auf den neuen Umrichter“, sagt er. "
                  "Herr Wolf ist freundlich. „Das tut mir leid. Ich kümmere mich sofort darum. Sie bekommen ihn bis Freitag.“ "
                  "Das hat er schon zweimal gesagt.",
                  "Ariel llama enseguida al proveedor. —Llevamos tres semanas esperando el variador nuevo —dice. "
                  "El señor Wolf es amable. —Lo siento. Me ocupo de ello ahora mismo. Lo recibirán antes del viernes. "
                  "Eso ya lo ha dicho dos veces."),
                P("Ana sieht, dass Ariel wütend ist. „Ärgerst du dich über Herrn Wolf?“ – „Nein, er kann nichts dafür. Ich ärgere "
                  "mich über die lange Lieferzeit. Ohne das Teil kann die Linie nicht schneller laufen.“ – „Und wenn KIRA wieder "
                  "warnt?“ – „Dann müssen wir die Linie stoppen. Daran denke ich jeden Tag.“",
                  "Ana ve que Ariel está enfadado. —¿Te enfadas con el señor Wolf? —No, él no tiene la culpa. Me enfado por el "
                  "largo plazo de entrega. Sin la pieza, la línea no puede ir más rápido. —¿Y si KIRA vuelve a avisar? "
                  "—Entonces tenemos que parar la línea. Pienso en eso todos los días."),
            ],
            saetze=[
                L("Wir warten seit drei Wochen [auf] den neuen Umrichter.", falsch=["für", "an", "um"],
                  hinweis="esperar algo = warten auf + Akkusativ.",
                  es="Llevamos tres semanas esperando el variador nuevo.", gram=RE, neu=True),
                L("[Worauf] warten wir noch, Herr Martínez?", falsch=["Was", "Wofür", "Woran"],
                  hinweis="warten auf → la pregunta por una cosa es wo + r + auf: Worauf?",
                  es="¿A qué estamos esperando todavía, señor Martínez?", gram=RE, neu=True),
                L("Ich kümmere mich sofort [darum].", falsch=["um es", "dafür", "darauf"],
                  hinweis="sich kümmern um + cosa ya mencionada → da + r + um: darum (nunca «um es»).",
                  es="Me ocupo de ello ahora mismo.", gram=RE, neu=True),
                S("daran | denke | ich | jeden Tag.", "Ich denke jeden Tag daran.",
                  es="Pienso en eso todos los días.", gram=RE, neu=True),
                K("Die Linie 3 läuft seit zwei Wochen langsamer [als] normal.", falsch=["wie", "dann", "so"],
                  warum="Después de un comparativo (langsamer) se compara con als.",
                  es="Desde hace dos semanas, la línea 3 funciona más despacio de lo normal.", gram=["k-komparativ"], neu=False),
                L("Ariel ärgert sich nicht über [Herrn] Wolf.", falsch=["Herr", "Herren", "Herrns"],
                  hinweis="Herr es de la N-Deklination: en Akkusativ (über + Akk) → Herrn.",
                  es="Ariel no se enfada con el señor Wolf.", gram=["k-n-dekl"], neu=False),
            ],
        ),
        dict(
            titel="Jonas hört auf",
            absaetze=[
                P("In der Mittagspause sitzt Jonas nicht draußen auf seiner Bank, sondern in der Kantine. Seit Montag hat er keine einzige Zigarette geraucht. Er kaut Kaugummi und "
                  "sieht nervös aus. „Ich habe beschlossen, mit dem Rauchen aufzuhören“, erklärt er. Neo lacht. „Das hast du "
                  "schon dreimal versucht.“",
                  "En la pausa del mediodía, Jonas no está sentado fuera en su banco, sino en la cantina. Desde el lunes no ha fumado ni un solo cigarrillo. Masca chicle y parece "
                  "nervioso. —He decidido dejar de fumar —explica. Neo se ríe. —Eso ya lo has intentado tres veces."),
                P("„Diesmal ist es anders“, sagt Jonas. „Im April laufe ich beim Halbmarathon in Stuttgart mit. Ich freue mich "
                  "schon auf den Lauf im April. Aber mit Zigaretten bin ich langsamer als meine Freundin.“ Alle lachen.",
                  "—Esta vez es distinto —dice Jonas—. En abril corro la media maratón de Stuttgart. Ya tengo ganas de que llegue "
                  "la carrera de abril. Pero con los cigarrillos soy más lento que mi novia. Todos se ríen."),
                P("Ana ist neugierig. „Woran denkst du, wenn du eine Zigarette willst?“ – „An den Lauf. Und an das Geld: Ich spare "
                  "jeden Monat fast zweihundert Euro.“ Neo wird ernst. „Mein Vater hat auch geraucht. Es ist nicht leicht, nach "
                  "zehn Jahren aufzuhören. Aber du schaffst das.“",
                  "Ana tiene curiosidad. —¿En qué piensas cuando te apetece un cigarrillo? —En la carrera. Y en el dinero: ahorro "
                  "casi doscientos euros al mes. Neo se pone serio. —Mi padre también fumaba. No es fácil dejarlo después de diez "
                  "años. Pero tú lo vas a conseguir."),
                P("Nach der Pause geht Jonas direkt zurück in die Halle. „Weder Kaffee noch Kaugummi helfen wirklich“, sagt er zu "
                  "Ariel. „Ich habe ein bisschen Angst vor dem Wochenende. Am Samstag gehe ich mit Freunden zum Fußball.“ Ariel klopft ihm auf die Schulter. „Dann trinkst du eben Apfelschorle.“",
                  "Después de la pausa, Jonas vuelve directamente a la nave. —Ni el café ni el chicle ayudan de verdad —le dice a "
                  "Ariel—. Tengo un poco de miedo al fin de semana. El sábado voy al fútbol con unos amigos. Ariel le da una palmada en el hombro. —Pues entonces bebes zumo de manzana con gas."),
            ],
            saetze=[
                L("Ich habe beschlossen, mit dem Rauchen [aufzuhören].", falsch=["zu aufhören", "aufhören", "aufzuhört"],
                  hinweis="Verbo separable: zu va en medio y todo junto → aufzuhören.",
                  es="He decidido dejar de fumar.", gram=ZU, neu=True),
                L("Ich freue mich schon [auf] den Lauf im April.", falsch=["über", "an", "für"],
                  hinweis="sich freuen auf = alegrarse por algo que va a llegar (la carrera es en abril).",
                  es="Ya tengo ganas de que llegue la carrera de abril.", gram=RE, neu=True),
                S("es ist nicht leicht, | nach zehn Jahren | aufzuhören.",
                  es="No es fácil dejarlo después de diez años.", gram=ZU, neu=True),
                L("Ich habe ein bisschen Angst [vor] dem Wochenende.", falsch=["für", "von", "über"],
                  hinweis="tener miedo de = Angst haben vor + Dativ.",
                  es="Tengo un poco de miedo al fin de semana.", gram=RE, neu=True),
                K("Jonas raucht nicht mehr, [obwohl] er noch oft Lust auf eine Zigarette hat.", falsch=["trotz", "deshalb", "denn"],
                  warum="Contraste (aunque) con el verbo al final → obwohl. trotz es preposición; deshalb y denn no llevan el verbo al final.",
                  es="Jonas ya no fuma, aunque todavía le apetece a menudo un cigarrillo.", gram=["k-obwohl"], neu=False),
                K("[Weder] Kaffee noch Kaugummi helfen wirklich.", falsch=["Nicht", "Entweder", "Sowohl"],
                  warum="weder … noch = ni … ni. Entweder va con oder, sowohl con als auch.",
                  es="Ni el café ni el chicle ayudan de verdad.", gram=["k-doppelkonj"], neu=False),
            ],
        ),
        dict(
            titel="Keine Lust",
            absaetze=[
                P("Auf Ariels Schreibtisch liegt ein hoher Stapel Papier: Prüfprotokolle, Rechnungen und der Monatsbericht für "
                  "Herrn Brenner. Seit Montag schiebt Ariel die Arbeit vor sich her. Er sortiert lieber Kabel oder repariert eine Lampe. „Ich habe keine Lust, den Monatsbericht zu "
                  "schreiben“, sagt er zu Ana.",
                  "Encima del escritorio de Ariel hay una pila alta de papeles: protocolos de prueba, facturas y el informe mensual "
                  "para el señor Brenner. Desde el lunes, Ariel va dejando el trabajo para más tarde. Prefiere ordenar cables o arreglar una lámpara. —No tengo ganas de escribir "
                  "el informe mensual —le dice a Ana."),
                P("Ana schaut ihn an. „Gestern hattest du keine Zeit, die Protokolle zu prüfen. Aber du hattest Zeit, mit Jonas "
                  "über Fußball zu sprechen.“ Ariel lacht. „Erwischt.“",
                  "Ana lo mira. —Ayer no tenías tiempo para revisar los protocolos. Pero sí tenías tiempo para hablar de fútbol con "
                  "Jonas. Ariel se ríe. —Me has pillado."),
                P("Lena kommt mit zwei Tassen Kaffee vorbei. „Kennst du den Trick mit dem Wecker? Du stellst ihn auf fünfundzwanzig "
                  "Minuten und arbeitest nur an einer Sache. Danach machst du fünf Minuten Pause.“ – „Und das funktioniert?“ – "
                  "„Bei mir schon. Du solltest es einfach versuchen.“ Ariel ist skeptisch, aber er probiert es.",
                  "Lena pasa con dos tazas de café. —¿Conoces el truco del despertador? Lo pones a veinticinco minutos y trabajas "
                  "solo en una cosa. Después haces cinco minutos de pausa. —¿Y eso funciona? —A mí sí. Deberías probarlo, sin más. Ariel no está convencido, pero lo prueba."),
                P("Am Nachmittag ruft Frau Krüger an. „Herr Martínez, vergessen Sie nicht, den Bericht bis Freitag zu schicken. "
                  "Herr Brenner möchte über die Linie 3 sprechen.“ Ariel stellt den Wecker. Nach drei Runden liegen die geprüften "
                  "Protokolle im Ordner, und der Bericht hat schon zwei Seiten.",
                  "Por la tarde llama la señora Krüger. —Señor Martínez, no olvide enviar el informe antes del viernes. El señor "
                  "Brenner quiere hablar de la línea 3. Ariel pone el despertador. Después de tres rondas, los protocolos revisados "
                  "están en la carpeta y el informe ya tiene dos páginas."),
            ],
            saetze=[
                L("Ich habe keine Lust, den Monatsbericht zu [schreiben].", falsch=["schreibe", "geschrieben", "schreibt"],
                  hinweis="Después de zu va siempre el infinitivo: zu schreiben.",
                  es="No tengo ganas de escribir el informe mensual.", gram=ZU, neu=True),
                S("du | hattest | keine Zeit, | die Protokolle | zu prüfen.",
                  es="No tenías tiempo para revisar los protocolos.", gram=ZU, neu=True),
                L("Vergessen Sie nicht, den Bericht bis Freitag [zuzuschicken].", falsch=["zu zuschicken", "zuschicken", "zugeschickt"],
                  hinweis="zuschicken es separable (zu-schicken): el zu del infinitivo va en medio → zuzuschicken.",
                  es="No olvide enviar el informe antes del viernes.", gram=ZU, neu=True),
                L("Herr Brenner möchte [über] die Linie 3 sprechen.", falsch=["von", "für", "an"],
                  hinweis="hablar de un tema = sprechen über + Akkusativ (die Linie).",
                  es="El señor Brenner quiere hablar de la línea 3.", gram=RE, neu=True),
                L("Die [geprüften] Protokolle liegen im Ordner.", falsch=["geprüfte", "geprüft", "geprüftes"],
                  hinweis="Participio como adjetivo: die + plural → -en (die geprüften Protokolle).",
                  es="Los protocolos revisados están en la carpeta.", gram=["k-partizip-adj"], neu=False),
                L("Du [solltest] es einfach versuchen.", falsch=["solltet", "sollten", "sollte"],
                  hinweis="Consejo → Konjunktiv II de sollen; con du: solltest.",
                  es="Deberías probarlo, sin más.", gram=["k-konj2-modal"], neu=False),
            ],
        ),
        dict(
            titel="Endlich da",
            absaetze=[
                P("Am Freitag um acht Uhr steht ein kleiner Lieferwagen vor dem Tor. Endlich! Ana unterschreibt den Lieferschein, "
                  "und Ariel öffnet den Karton. „Darauf haben wir drei Wochen gewartet“, sagt er.",
                  "El viernes a las ocho hay una furgoneta pequeña delante de la puerta. ¡Por fin! Ana firma el albarán y Ariel abre "
                  "la caja. —Hemos esperado esto tres semanas —dice."),
                P("Die beiden schalten die Pumpe aus. Während Ana die Kabel markiert, liest Ariel die Anleitung. Dann legt er den "
                  "alten Umrichter in den Karton. Um zehn Uhr hängt der neue im Schaltschrank, und die Linie 3 läuft wieder normal. "
                  "Ana prüft noch einmal alle Werte. Dank des neuen Teils ist der Motor nicht mehr heiß.",
                  "Los dos apagan la bomba. Mientras Ana marca los cables, Ariel lee las instrucciones. Luego mete el variador viejo "
                  "en la caja. A las diez, el nuevo ya está colgado en el armario eléctrico y la línea 3 vuelve a funcionar normal. "
                  "Ana revisa otra vez todos los valores. Gracias a la pieza nueva, el motor ya no se calienta."),
                P("Am Mittag kommt Herr Brenner in die Halle. Er dankt dem ganzen Team. „Worüber haben Sie mit dem Lieferanten "
                  "gesprochen, Herr Martínez?“ – „Über die Lieferzeit. In Zukunft bestellen wir wichtige Teile früher.“ Herr Brenner "
                  "nickt. „Gute Idee.“",
                  "A mediodía, el señor Brenner entra en la nave. Da las gracias a todo el equipo. —¿De qué ha hablado con el "
                  "proveedor, señor Martínez? —Del plazo de entrega. En el futuro pediremos antes las piezas importantes. El señor "
                  "Brenner asiente. —Buena idea."),
                P("Am Abend schreibt Ana den Störungsbericht: „Im Oktober meldete KIRA einen heißen Umrichter. Wir bestellten das "
                  "Teil und warteten drei Wochen. Am Freitag kam es endlich.“ Jonas kommt vorbei und ist stolz: „Fünf Tage ohne "
                  "Zigarette!“ Ana lacht. „Und Ariel hat den ganzen Bericht geschrieben. Heute ist ein guter Tag.“ Draußen ist es schon dunkel, aber in der Werkstatt ist die Stimmung gut.",
                  "Por la tarde, Ana escribe el informe de avería: «En octubre, KIRA avisó de un variador caliente. Pedimos la pieza "
                  "y esperamos tres semanas. El viernes llegó por fin». Jonas pasa por allí, orgulloso: —¡Cinco días sin un "
                  "cigarrillo! Ana se ríe. —Y Ariel ha escrito el informe entero. Hoy es un buen día. Fuera ya es de noche, pero en el taller hay muy buen ambiente."),
            ],
            saetze=[
                L("[Darauf] haben wir drei Wochen gewartet.", falsch=["Auf es", "Dafür", "Worauf"],
                  hinweis="warten auf + cosa ya mencionada → darauf (nunca «auf es»).",
                  es="Hemos esperado esto tres semanas.", gram=RE, neu=True),
                L("[Worüber] haben Sie mit dem Lieferanten gesprochen?", falsch=["Was", "Woran", "Wofür"],
                  hinweis="sprechen über → la pregunta por el tema es wo + r + über: Worüber?",
                  es="¿De qué ha hablado con el proveedor?", gram=RE, neu=True),
                S("es ist wichtig, | wichtige Teile | früher | zu bestellen.",
                  es="Es importante pedir antes las piezas importantes.", gram=ZU, neu=True),
                L("Ariel legt den alten Umrichter in [den] Karton.", falsch=["dem", "der", "das"],
                  hinweis="legen → ¿adónde? → Akkusativ; der Karton → in den Karton.",
                  es="Ariel mete el variador viejo en la caja.", gram=["k-wechsel"], neu=False),
                L("Dank [des] neuen Teils ist der Motor nicht mehr heiß.", falsch=["die", "der", "den"],
                  hinweis="dank + Genitiv; das Teil → des neuen Teils.",
                  es="Gracias a la pieza nueva, el motor ya no se calienta.", gram=["k-waehrend-dank"], neu=False),
                L("Herr Brenner dankt [dem] ganzen Team.", falsch=["das", "den", "des"],
                  hinweis="danken + Dativ; das Team → dem Team.",
                  es="El señor Brenner da las gracias a todo el equipo.", gram=["k-verben-dativ"], neu=False),
            ],
        ),
    ],
    abschluss=[
        L("[Woran] denkst du, wenn du eine Zigarette willst?", falsch=["Was", "Wovon", "Worauf"],
          hinweis="denken an → la pregunta por una cosa es wo + r + an: Woran?",
          es="¿En qué piensas cuando te apetece un cigarrillo?", gram=RE, neu=True),
        L("Jetzt ist er da: Wir freuen uns sehr [über] den neuen Umrichter.", falsch=["auf", "an", "für"],
          hinweis="sich freuen über = alegrarse por algo que ya ha llegado. auf = algo que todavía va a llegar.",
          es="Ya está aquí: estamos muy contentos con el variador nuevo.", gram=RE, neu=True),
        S("Jonas | spricht | mit Neo | über den Lauf.", "Jonas spricht über den Lauf mit Neo.",
          es="Jonas habla con Neo de la carrera.", gram=RE, neu=True),
        L("Jonas versucht, keine Zigarette mehr zu [rauchen].", falsch=["raucht", "geraucht", "rauchte"],
          hinweis="versuchen + zu + infinitivo (sin terminación) al final: zu rauchen.",
          es="Jonas intenta no fumar ni un cigarrillo más.", gram=ZU, neu=True),
        L("Hast du Zeit, mich morgen [anzurufen]?", falsch=["zu anrufen", "anrufen", "anzuruft"],
          hinweis="anrufen es separable: zu va en medio → anzurufen.",
          es="¿Tienes tiempo de llamarme mañana?", gram=ZU, neu=True),
        L("Ariel muss den Bericht bis Freitag [schicken].", falsch=["zu schicken", "geschickt", "schickt"],
          hinweis="Después de un modal (muss) el infinitivo va sin zu.",
          es="Ariel tiene que enviar el informe antes del viernes.", gram=ZU, neu=True),
        L("Im Oktober [meldete] KIRA einen heißen Umrichter.", falsch=["meldeten", "meldetet", "gemeldet"],
          hinweis="Informe → Präteritum regular: meld + -ete (la raíz acaba en -d) → meldete.",
          es="En octubre, KIRA avisó de un variador caliente.", gram=["k-praeteritum"], neu=False),
        L("Am Freitag [kam] das Teil endlich.", falsch=["kommte", "kamen", "gekommen"],
          hinweis="kommen es irregular: Präteritum kam.",
          es="El viernes llegó por fin la pieza.", gram=["k-praeteritum"], neu=False),
        L("Der alte Umrichter [wird] in den Karton gelegt.", falsch=["werden", "wirst", "worden"],
          hinweis="Passiv Präsens: wird + Partizip II; der Umrichter (él) → wird.",
          es="El variador viejo se mete en la caja.", gram=["k-passiv"], neu=False),
        L("Neo ist der Kollege, [dem] Jonas alles erzählt.", falsch=["den", "der", "dessen"],
          hinweis="erzählen: a quién → Dativ; der Kollege → pronombre relativo dem.",
          es="Neo es el compañero al que Jonas le cuenta todo.", gram=["k-relativ-dativ"], neu=False),
    ],
    wortschatz=[
        W("der", "Nebel", "", "niebla", "Anfang November liegt jeden Morgen Nebel über der Stadt."),
        W("der", "Umrichter", "Umrichter", "variador (de frecuencia)", "Der Umrichter einer Pumpe wird zu heiß."),
        W("der", "Lieferant", "Lieferanten", "proveedor", "Ariel ruft sofort beim Lieferanten an."),
        W("die", "Lieferzeit", "Lieferzeiten", "plazo de entrega", "Ich ärgere mich über die lange Lieferzeit."),
        W("", "warten auf + Akk", "", "esperar (algo, a alguien)", "Wir warten seit drei Wochen auf den neuen Umrichter."),
        W("", "sich kümmern um + Akk", "", "ocuparse de", "Ich kümmere mich sofort darum."),
        W("", "sich ärgern über + Akk", "", "enfadarse por", "Ärgerst du dich über Herrn Wolf?"),
        W("", "sich freuen auf / über + Akk", "", "tener ganas de / alegrarse de", "Ich freue mich schon auf den Lauf im April."),
        W("", "Angst haben vor + Dat", "", "tener miedo de", "Ich habe ein bisschen Angst vor dem Wochenende."),
        W("", "aufhören mit + Dat", "", "dejar (de hacer algo)", "Ich habe beschlossen, mit dem Rauchen aufzuhören."),
        W("", "beschließen (hat beschlossen)", "", "decidir", "Ich habe beschlossen, mit dem Rauchen aufzuhören."),
        W("der", "Stapel", "Stapel", "pila, montón", "Auf Ariels Schreibtisch liegt ein hoher Stapel Papier."),
        W("", "vor sich her schieben", "", "ir dejando para más tarde", "Seit Montag schiebt Ariel die Arbeit vor sich her."),
        W("der", "Wecker", "Wecker", "despertador", "Kennst du den Trick mit dem Wecker?"),
        W("der", "Lieferschein", "Lieferscheine", "albarán", "Ana unterschreibt den Lieferschein."),
    ],
)
