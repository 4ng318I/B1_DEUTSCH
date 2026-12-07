"""Kapitel 9 – Die Präsentation. Neu: nicht nur … sondern auch, weder … noch, während + Genitiv / Konjunktion, dank + Genitiv.
Wiederholung: Passiv, Relativsätze."""
from bausteine import S, L, K, P, W

DK = ["k-doppelkonj"]
WD = ["k-waehrend-dank"]
PAS = ["k-passiv"]
RD = ["k-relativ-dativ"]
REL = ["g-relativ"]

KAPITEL = dict(
    id="kap09", nr=9, titel="Die Präsentation", es="La presentación", zeit="April", emoji="📊",
    wiederholung=["k-passiv", "k-relativ-dativ", "g-relativ"],
    regeln=[
        dict(
            id="k-doppelkonj",
            titel="nicht nur … sondern auch · weder … noch",
            muster=("NICHT NUR … SONDERN AUCH = no solo … sino también   (suma dos cosas)\n"
                    "   KIRA spart nicht nur Zeit, sondern auch Energie.\n"
                    "WEDER … NOCH = ni … ni   (niega las dos cosas; sin nicht ni kein)\n"
                    "   KIRA kann weder ein Kabel prüfen noch einen Sensor tauschen.\n"
                    "El verbo sigue en posición 2; coma delante de sondern, sin coma delante de noch."),
            erklaerung_es=(
                "Son conectores dobles: cada parte va justo delante de lo que une. "
                "«nicht nur … sondern auch» suma dos cosas y subraya la segunda: «KIRA spart nicht nur Zeit, sondern auch Energie». "
                "Delante de sondern va coma. "
                "«weder … noch» niega dos cosas a la vez, como «ni … ni»: «KIRA kann weder ein Kabel prüfen noch einen Sensor tauschen». "
                "Como weder ya es negativo, no se añade nicht ni kein: se dice «weder ein Kabel», no «weder kein Kabel». "
                "Ninguno de los dos cambia el orden de la frase: el verbo sigue en posición 2."),
            beispiele=[
                "Sie kennen nicht nur die Technik, sondern auch die Probleme.",
                "Er denkt weder an das Tippspiel noch an seinen Urlaub.",
                "KIRA spart nicht nur Zeit, sondern auch Energie",
                "KIRA kann weder ein Kabel prüfen noch einen Sensor tauschen.",
                "Du hattest heute weder Zeit für das Tippspiel noch für einen Kaffee.",
            ],
            fehler=[
                dict(falsch="KIRA spart nicht nur Zeit, aber auch Energie.", richtig="KIRA spart nicht nur Zeit, sondern auch Energie.",
                     warum="Después de nicht nur va siempre sondern (auch)."),
                dict(falsch="KIRA kann weder kein Kabel prüfen noch …", richtig="KIRA kann weder ein Kabel prüfen noch …",
                     warum="weder ya niega: no se añade kein ni nicht."),
                dict(falsch="Er denkt weder an das Tippspiel oder an seinen Urlaub.", richtig="Er denkt weder an das Tippspiel noch an seinen Urlaub.",
                     warum="La pareja es fija: weder … noch."),
            ],
        ),
        dict(
            id="k-waehrend-dank",
            titel="während (+ Genitiv oder Nebensatz) und dank + Genitiv",
            muster=("WÄHREND + Genitiv  (preposición) = durante   Während DER Präsentation spricht Carlos langsam.\n"
                    "WÄHREND + frase    (conjunción)  = mientras  Während Carlos SPRICHT, hört Herr Brenner zu.\n"
                    "DANK + Genitiv = gracias a                   Dank DES neuen Systems … · Dank DER Hilfe von Lena …\n"
                    "Llevan Genitiv: wegen, trotz, während, dank."),
            erklaerung_es=(
                "während tiene dos caras. Con un sustantivo es una preposición con Genitiv y significa «durante»: "
                "«Während der Präsentation spricht Carlos langsam und klar». "
                "Con una frase que tiene verbo es una conjunción (Kap. 8) y significa «mientras»; el verbo va al final: "
                "«Während Carlos spricht, hört Herr Brenner genau zu». "
                "Truco: si detrás viene artículo + sustantivo y ningún verbo conjugado, es la preposición. "
                "dank + Genitiv significa «gracias a» y se usa para causas positivas (wegen es neutro o negativo): "
                "«Dank des neuen Systems gibt es weniger Stillstände». Con personas se dice «dank der Hilfe von Lena». "
                "Al hablar se oye también con Dativ (dank dem System), pero por escrito usa el Genitiv."),
            beispiele=[
                "Während des Abendessens ist er sehr still.",
                "Dank der Hilfe von Lena sind die Folien schnell fertig.",
                "Während der Präsentation spricht er langsam und klar.",
                "Während Carlos spricht, hört Herr Brenner genau zu",
                "Dank des neuen Systems gibt es weniger Stillstände.",
            ],
            fehler=[
                dict(falsch="Während die Präsentation spricht Carlos langsam.", richtig="Während der Präsentation spricht Carlos langsam.",
                     warum="Con un sustantivo, während es preposición con Genitiv: der Präsentation."),
                dict(falsch="Während Carlos spricht die Zahlen, …", richtig="Während Carlos die Zahlen erklärt, …",
                     warum="Como conjunción, während manda el verbo conjugado al final."),
                dict(falsch="Dank dem Stromausfall haben wir frei.", richtig="Wegen des Stromausfalls haben wir frei.",
                     warum="Para una causa negativa o neutra se usa wegen; dank es para algo positivo (y por escrito con Genitiv)."),
            ],
        ),
    ],
    szenen=[
        dict(
            titel="Der Auftrag",
            absaetze=[
                P("Mitte April scheint endlich wieder die Sonne. An einem Dienstagmorgen ruft Frau Krüger Carlos in ihr Büro. "
                  "„Herr Brenner möchte einen Bericht über KIRA“, sagt sie. „Der Bericht wird nächsten Donnerstag vor der "
                  "Geschäftsleitung vorgestellt. Ich möchte, dass Sie die Präsentation halten.“",
                  "A mediados de abril por fin vuelve a salir el sol. Un martes por la mañana, la señora Krüger llama a Carlos a su despacho. "
                  "—El señor Brenner quiere un informe sobre KIRA —dice—. El informe se presenta el jueves que viene ante la "
                  "dirección. Quiero que usted dé la presentación."),
                P("Carlos wird blass. „Ich? Aber mein Deutsch …“ – „Ihr Deutsch ist gut genug“, unterbricht ihn Frau Krüger. "
                  "„Sie kennen nicht nur die Technik, sondern auch die Probleme. Sie haben den Fehler im Dezember gefunden. "
                  "Und Sie haben Frau Berger widersprochen.“ Sie lächelt. „Davon hat sogar Herr Brenner gehört.“",
                  "Carlos se pone pálido. —¿Yo? Pero mi alemán… —Su alemán es suficientemente bueno —lo interrumpe la señora Krüger—. "
                  "Usted no solo conoce la técnica, sino también los problemas. Encontró el fallo en diciembre. "
                  "Y le llevó la contraria a la señora Berger. —Sonríe—. Hasta el señor Brenner se ha enterado."),
                P("„Warum nicht Lena? Sie leitet doch das Projekt.“ – „Frau Vogt kennt die Software“, sagt Frau Krüger. "
                  "„Aber Sie kennen die Maschinen. Die Geschäftsleitung soll beides hören.“",
                  "—¿Por qué no Lena? Ella es la que dirige el proyecto. —La señora Vogt conoce el software —dice la señora Krüger—. "
                  "Pero usted conoce las máquinas. La dirección tiene que oír las dos cosas."),
                P("Am Abend erzählt Carlos Frau Haas davon. Während des Abendessens ist er sehr still. „Ich habe Angst“, sagt er "
                  "schließlich. „In Besprechungen sage ich fast nie etwas.“ Frau Haas legt ihre Gabel auf den Teller. "
                  "„Mein Vater hat immer gesagt: Wer etwas weiß, sollte es auch sagen.“",
                  "Por la noche, Carlos se lo cuenta a la señora Haas. Durante la cena está muy callado. —Tengo miedo —dice "
                  "al final—. En las reuniones casi nunca digo nada. La señora Haas deja el tenedor en el plato. "
                  "—Mi padre siempre decía: quien sabe algo, debería decirlo. (wer = quien / el que: relativo general)"),
                P("In der Nacht schläft Carlos schlecht. Er denkt weder an das Tippspiel noch an seinen Urlaub. "
                  "Er denkt nur an Donnerstag.",
                  "Esa noche, Carlos duerme mal. No piensa ni en la porra ni en sus vacaciones. "
                  "Solo piensa en el jueves."),
            ],
            saetze=[
                K("Sie kennen nicht nur die Technik, [sondern] auch die Probleme.", falsch=["aber", "oder", "denn"],
                  warum="Después de nicht nur viene siempre sondern (auch).",
                  es="Usted no solo conoce la técnica, sino también los problemas.", gram=DK, neu=True),
                K("Er denkt [weder] an das Tippspiel noch an seinen Urlaub.", falsch=["nicht", "kein", "nur"],
                  warum="ni … ni → weder … noch. nicht y kein no se combinan con noch.",
                  es="No piensa ni en la porra ni en sus vacaciones.", gram=DK, neu=True),
                L("[während] des Abendessens ist Carlos sehr still.", falsch=["wegen", "trotz", "dank"],
                  hinweis="«durante» + sustantivo en Genitiv (des Abendessens) → während, aquí como preposición.",
                  es="Durante la cena, Carlos está muy callado.", gram=WD, neu=True),
                L("Während [des] Abendessens erzählt er von der Präsentation.", falsch=["dem", "das", "der"],
                  hinweis="während + Genitiv; das Abendessen (neutro) → des Abendessens.",
                  es="Durante la cena habla de la presentación.", gram=WD, neu=True),
                L("Das ist die Präsentation, [die] Carlos halten soll.", falsch=["der", "den", "dem"],
                  hinweis="die Präsentation (femenino) es el complemento de halten (Akkusativ) → die.",
                  es="Es la presentación que Carlos tiene que dar.", gram=REL, neu=False),
                S("der Bericht | wird | am Donnerstag | vorgestellt.",
                  "Am Donnerstag wird der Bericht vorgestellt.",
                  es="El informe se presenta el jueves.", gram=PAS, neu=False),
            ],
        ),
        dict(
            titel="Die Vorbereitung",
            absaetze=[
                P("Die ganze Woche sitzt Carlos nach der Arbeit mit Lena in ihrem Büro. Sie sammeln Zahlen und machen Folien. "
                  "Dank der Hilfe von Lena sind die Folien schnell fertig. Die Zahlen sind gut: Seit November ist die Linie 3 "
                  "nur zweimal ungeplant stehen geblieben.",
                  "Toda la semana, después del trabajo, Carlos se sienta con Lena en su despacho. Reúnen cifras y hacen diapositivas. "
                  "Gracias a la ayuda de Lena, las diapositivas están listas enseguida. Las cifras son buenas: desde noviembre, "
                  "la línea 3 solo se ha parado dos veces sin estar previsto."),
                P("„KIRA spart nicht nur Zeit, sondern auch Energie“, sagt Lena. „Die Motoren werden jetzt besser eingestellt und "
                  "brauchen weniger Strom.“ Carlos schreibt den Satz auf die erste Folie. "
                  "Lena zeigt ihm, wie eine gute Folie aussieht: wenig Text, große Bilder, eine klare Zahl.",
                  "—KIRA no solo ahorra tiempo, sino también energía —dice Lena—. Ahora los motores se ajustan mejor y "
                  "necesitan menos corriente. Carlos escribe la frase en la primera diapositiva. "
                  "Lena le enseña cómo es una buena diapositiva: poco texto, imágenes grandes, una cifra clara."),
                P("Dann zeigt er Lena seine letzte Folie. Darauf sind drei Fotos: der falsche Stecker vom Dezember, das trockene Lager "
                  "vom Februar und Mehmet, dem die alte Taschenlampe gehört. „Willst du wirklich über Fehler sprechen?“, fragt Lena.",
                  "Luego le enseña a Lena su última diapositiva. En ella hay tres fotos: el conector equivocado de diciembre, el rodamiento seco "
                  "de febrero y Mehmet, el dueño de la linterna vieja. —¿De verdad quieres hablar de errores? —pregunta Lena."),
                P("„Ja“, sagt Carlos. „Ich will nicht nur über Erfolge sprechen, sondern auch über Fehler. Die Geschäftsleitung soll "
                  "die ganze Wahrheit hören.“ Lena denkt kurz nach. Dann nickt sie. „Du hast recht. Das ist die Folie, die mir "
                  "am besten gefällt.“",
                  "—Sí —dice Carlos—. No quiero hablar solo de éxitos, sino también de errores. La dirección tiene que "
                  "oír toda la verdad. Lena se lo piensa un momento. Luego asiente. —Tienes razón. Es la diapositiva que más "
                  "me gusta."),
                P("Am Mittwochabend übt Carlos die Präsentation dreimal vor dem Spiegel. Frau Haas hört durch die Tür zu "
                  "und klatscht am Ende.",
                  "El miércoles por la noche, Carlos ensaya la presentación tres veces delante del espejo. La señora Haas escucha "
                  "a través de la puerta y al final aplaude."),
            ],
            saetze=[
                L("[dank] der Hilfe von Lena sind die Folien schnell fertig.", falsch=["wegen", "trotz", "während"],
                  hinweis="Causa positiva + Genitiv → dank (gracias a). wegen se usa para causas neutras o negativas.",
                  es="Gracias a la ayuda de Lena, las diapositivas están listas enseguida.", gram=WD, neu=True),
                S("KIRA | spart | nicht nur Zeit, | sondern auch | Energie.",
                  es="KIRA no solo ahorra tiempo, sino también energía.", gram=DK, neu=True),
                L("Ich will nicht nur über Erfolge sprechen, sondern [auch] über Fehler.", falsch=["noch", "nur", "aber"],
                  hinweis="La pareja completa es nicht nur … sondern auch.",
                  es="No quiero hablar solo de éxitos, sino también de errores.", gram=DK, neu=True),
                L("Dank [der] Hilfe von Lena geht alles schneller.", falsch=["die", "den", "dem"],
                  hinweis="dank + Genitiv; die Hilfe (femenino) → der Hilfe.",
                  es="Gracias a la ayuda de Lena, todo va más rápido.", gram=WD, neu=True),
                L("Die Motoren [werden] jetzt besser eingestellt.", falsch=["wird", "sind", "haben"],
                  hinweis="die Motoren = plural → werden + Partizip II.",
                  es="Ahora los motores se ajustan mejor.", gram=PAS, neu=False),
                L("Auf dem Foto ist Mehmet, [dem] die alte Taschenlampe gehört.", falsch=["den", "der", "die"],
                  hinweis="gehören pide Dativ; Mehmet (masculino) → dem.",
                  es="En la foto está Mehmet, el dueño de la linterna vieja.", gram=RD, neu=False),
            ],
        ),
        dict(
            titel="Vor der Geschäftsleitung",
            absaetze=[
                P("Am Donnerstag um zehn Uhr sitzen sie im großen Besprechungsraum: Herr Brenner, zwei Herren und eine Frau "
                  "von der Geschäftsleitung, Frau Krüger und Lena. Ganz hinten sitzt auch Frau Berger.",
                  "El jueves a las diez están sentados en la sala de reuniones grande: el señor Brenner, dos señores y una señora "
                  "de la dirección, la señora Krüger y Lena. Al fondo del todo también está la señora Berger."),
                P("Carlos' Hände sind kalt, und in der ersten Minute zittert seine Stimme. Dann sieht er Lena, die ihm zunickt. "
                  "Während der Präsentation spricht er langsam und klar. Während Carlos spricht, hört Herr Brenner genau zu "
                  "und macht sich Notizen.",
                  "Carlos tiene las manos frías y en el primer minuto le tiembla la voz. Entonces ve a Lena, que le hace un gesto con la cabeza. "
                  "Durante la presentación habla despacio y claro. Mientras Carlos habla, el señor Brenner escucha con atención "
                  "y toma notas."),
                P("Carlos zeigt die Zahlen. „Dank des neuen Systems gibt es weniger Stillstände.“ Dann kommt die letzte Folie. "
                  "„Aber KIRA ist nur ein Werkzeug. KIRA kann weder ein Kabel prüfen noch einen Sensor tauschen. Und sie hört "
                  "weder einen kranken Motor noch ein trockenes Lager. Dafür brauchen wir Menschen wie Mehmet.“",
                  "Carlos enseña las cifras. —Gracias al nuevo sistema hay menos paradas. Luego llega la última diapositiva. "
                  "—Pero KIRA es solo una herramienta. KIRA no puede ni revisar un cable ni cambiar un sensor. Y no oye "
                  "ni un motor enfermo ni un rodamiento seco. Para eso necesitamos personas como Mehmet."),
                P("Eine Frau von der Geschäftsleitung fragt: „Können wir dank KIRA in Zukunft Personal sparen?“ Carlos atmet tief ein. "
                  "„Nein. Eine KI braucht nicht nur gute Daten, sondern auch Menschen, die diese Daten kontrollieren.“",
                  "Una señora de la dirección pregunta: —¿Podremos ahorrar personal en el futuro gracias a KIRA? Carlos respira hondo. "
                  "—No. Una IA no solo necesita buenos datos, sino también personas que controlen esos datos."),
                P("Es ist still im Raum. Dann sagt Frau Berger von hinten: „Das kann ich bestätigen.“ Herr Brenner nickt langsam, "
                  "und auch die Frau von der Geschäftsleitung lächelt jetzt.",
                  "En la sala hay silencio. Entonces la señora Berger dice desde el fondo: —Eso lo puedo confirmar yo. El señor Brenner asiente "
                  "despacio, y la señora de la dirección también sonríe ahora."),
            ],
            saetze=[
                K("[Während] Carlos spricht, hört Herr Brenner genau zu.", falsch=["dank", "trotz", "wegen"],
                  warum="Detrás viene una frase con verbo (spricht) → während como conjunción (mientras). "
                        "dank, trotz y wegen solo van con un sustantivo.",
                  es="Mientras Carlos habla, el señor Brenner escucha con atención.", gram=WD, neu=True),
                L("Während [der] Präsentation spricht Carlos langsam und klar.", falsch=["die", "dem", "den"],
                  hinweis="während + Genitiv; die Präsentation (femenino) → der Präsentation.",
                  es="Durante la presentación, Carlos habla despacio y claro.", gram=WD, neu=True),
                S("KIRA | kann | weder ein Kabel prüfen | noch | einen Sensor tauschen.",
                  es="KIRA no puede ni revisar un cable ni cambiar un sensor.", gram=DK, neu=True),
                L("Dank [des] neuen Systems gibt es weniger Stillstände.", falsch=["dem", "der", "das"],
                  hinweis="dank + Genitiv; das System (neutro) → des neuen Systems.",
                  es="Gracias al nuevo sistema hay menos paradas.", gram=WD, neu=True),
                L("Eine KI braucht Menschen, [die] die Daten kontrollieren.", falsch=["denen", "den", "der"],
                  hinweis="Menschen (plural) es el sujeto de kontrollieren → die (Nominativ plural).",
                  es="Una IA necesita personas que controlen los datos.", gram=REL, neu=False),
                L("Lena, [der] Carlos vertraut, nickt ihm zu.", falsch=["die", "den", "dem"],
                  hinweis="vertrauen pide Dativ; Lena (femenino) → der.",
                  es="Lena, en quien Carlos confía, le hace un gesto con la cabeza.", gram=RD, neu=False),
            ],
        ),
        dict(
            titel="Nach der Präsentation",
            absaetze=[
                P("Herr Brenner steht auf und gibt Carlos die Hand. „Danke, Herr García. Das war die ehrlichste Präsentation, "
                  "die ich seit Langem gehört habe.“",
                  "El señor Brenner se levanta y le da la mano a Carlos. —Gracias, señor García. Ha sido la presentación más sincera "
                  "que he oído en mucho tiempo."),
                P("Die Geschäftsleitung entscheidet noch am selben Tag: Im Herbst werden auch die Linien 1 und 2 mit Sensoren "
                  "ausgestattet. Die Kontrollrunde am Freitag bleibt. Und Carlos wird in der Instandhaltung der Ansprechpartner für KIRA.",
                  "La dirección decide ese mismo día: en otoño también se equiparán con sensores las líneas 1 y 2. "
                  "La ronda de control de los viernes se queda. Y Carlos pasa a ser en mantenimiento la persona de contacto para KIRA."),
                P("In der Werkstatt warten Jonas, Tim und Mehmet. „Und?“, fragt Jonas. „Hast du geredet?“ – „Ja“, sagt Carlos. "
                  "„Ich habe geredet. Und alle haben zugehört.“ Während Carlos erzählt, hören alle gespannt zu. Tim jubelt.",
                  "En el taller esperan Jonas, Tim y Mehmet. —¿Y? —pregunta Jonas—. ¿Has hablado? —Sí —dice Carlos—. "
                  "He hablado. Y todos me han escuchado. Mientras Carlos lo cuenta, todos escuchan con interés. Tim lo celebra."),
                P("Mehmet sagt zuerst nichts. Dann zeigt er auf das Whiteboard, auf dem noch die Tabelle des Tippspiels hängt. "
                  "„Du hattest heute weder Zeit für das Tippspiel noch für einen Kaffee. Das ändern wir jetzt.“ "
                  "Er geht zur Kaffeemaschine. Jonas nimmt einen roten Stift und schreibt groß unter die Tabelle: "
                  "„Sonderpunkte für Carlos: 3“.",
                  "Mehmet al principio no dice nada. Luego señala la pizarra en la que sigue colgada la tabla de la porra. "
                  "—Hoy no has tenido tiempo ni para la porra ni para un café. Eso lo arreglamos ahora. "
                  "Se va hacia la cafetera. Jonas coge un rotulador rojo y escribe en grande debajo de la tabla: "
                  "«Puntos extra para Carlos: 3»."),
                P("Carlos setzt sich. Vor sieben Monaten hat er in seiner ersten Besprechung kein Wort gesagt. Heute hat er vor der "
                  "Geschäftsleitung gesprochen. Er schließt kurz die Augen und lächelt.",
                  "Carlos se sienta. Hace siete meses no dijo ni una palabra en su primera reunión. Hoy ha hablado delante de la "
                  "dirección. Cierra un momento los ojos y sonríe."),
            ],
            saetze=[
                L("Du hattest weder Zeit für das Tippspiel [noch] für einen Kaffee.", falsch=["oder", "und", "nicht"],
                  hinweis="La pareja es fija: weder … noch (ni … ni).",
                  es="No has tenido tiempo ni para la porra ni para un café.", gram=DK, neu=True),
                K("Carlos spricht nicht nur vor dem Team, [sondern] auch vor der Geschäftsleitung.", falsch=["aber", "oder", "denn"],
                  warum="nicht nur … sondern auch: suma dos cosas.",
                  es="Carlos no solo habla delante del equipo, sino también delante de la dirección.", gram=DK, neu=True),
                L("[dank] der Präsentation bekommen auch die Linien 1 und 2 Sensoren.", falsch=["trotz", "während", "wegen"],
                  hinweis="Una causa positiva → dank (gracias a) + Genitiv.",
                  es="Gracias a la presentación, las líneas 1 y 2 también tendrán sensores.", gram=WD, neu=True),
                S("während | Carlos | erzählt, | hören | alle | zu.",
                  es="Mientras Carlos lo cuenta, todos escuchan.", gram=WD, neu=True),
                S("im Herbst | werden | die Linien 1 und 2 | mit Sensoren | ausgestattet.",
                  "Die Linien 1 und 2 werden im Herbst mit Sensoren ausgestattet.",
                  es="En otoño se equiparán con sensores las líneas 1 y 2.", gram=PAS, neu=False),
                L("Mehmet zeigt auf das Whiteboard, auf [dem] die Tabelle hängt.", falsch=["das", "den", "der"],
                  hinweis="auf + Dativ (¿dónde? → hängt); das Whiteboard → auf dem.",
                  es="Mehmet señala la pizarra en la que está colgada la tabla.", gram=RD, neu=False),
            ],
        ),
    ],
    abschluss=[
        K("KIRA hilft nicht nur den Technikern, [sondern] auch der Umwelt.", falsch=["aber", "oder", "denn"],
          warum="nicht nur … sondern auch.",
          es="KIRA no solo ayuda a los técnicos, sino también al medio ambiente.", gram=DK, neu=True),
        L("Carlos hat [weder] Hunger noch Durst.", falsch=["nicht", "kein", "keinen"],
          hinweis="ni … ni → weder … noch, sin kein.",
          es="Carlos no tiene ni hambre ni sed.", gram=DK, neu=True),
        L("Während [der] Pause spricht niemand über Fußball.", falsch=["die", "dem", "den"],
          hinweis="während + Genitiv; die Pause (femenino) → der Pause.",
          es="Durante la pausa nadie habla de fútbol.", gram=WD, neu=True),
        K("[Während] Lena die Folien macht, sucht Carlos die Zahlen.", falsch=["dank", "trotz", "wegen"],
          warum="Frase con verbo al final (macht) → während como conjunción.",
          es="Mientras Lena hace las diapositivas, Carlos busca las cifras.", gram=WD, neu=True),
        L("Die Präsentation [wird] am Donnerstag gehalten.", falsch=["werden", "ist", "hat"],
          hinweis="die Präsentation = singular → wird + Partizip II.",
          es="La presentación se da el jueves.", gram=PAS, neu=False),
        L("Die Kontrollrunde wird nicht [abgeschafft].", falsch=["abschaffen", "abschafft", "geabschafft"],
          hinweis="Pasivo con Partizip II; verbo separable: ab- + ge- + schafft → abgeschafft.",
          es="La ronda de control no se suprime.", gram=PAS, neu=False),
        L("Das ist die Folie, [die] Lena am besten gefällt.", falsch=["der", "den", "dem"],
          hinweis="die Folie es el sujeto de gefällt (Nominativ) → die. La persona (Lena) va en Dativ.",
          es="Esa es la diapositiva que más le gusta a Lena.", gram=REL, neu=False),
        L("Tim ist der Praktikant, [dem] Carlos alles erklärt.", falsch=["den", "der", "die"],
          hinweis="jemandem etwas erklären → Dativ; der Praktikant → dem.",
          es="Tim es el becario al que Carlos se lo explica todo.", gram=RD, neu=False),
    ],
    wortschatz=[
        W("der", "Bericht", "Berichte", "informe", "Herr Brenner möchte einen Bericht über KIRA."),
        W("die", "Geschäftsleitung", "Geschäftsleitungen", "dirección (de la empresa)", "Der Bericht wird vor der Geschäftsleitung vorgestellt."),
        W("", "eine Präsentation halten", "", "dar una presentación", "Ich möchte, dass Sie die Präsentation halten."),
        W("", "unterbrechen", "", "interrumpir", "„Ihr Deutsch ist gut genug“, unterbricht ihn Frau Krüger."),
        W("die", "Folie", "Folien", "diapositiva", "Carlos schreibt den Satz auf die erste Folie."),
        W("der", "Erfolg", "Erfolge", "éxito", "Ich will nicht nur über Erfolge sprechen."),
        W("die", "Wahrheit", "Wahrheiten", "verdad", "Die Geschäftsleitung soll die ganze Wahrheit hören."),
        W("", "zittern", "", "temblar", "In der ersten Minute zittert seine Stimme."),
        W("", "sich Notizen machen", "", "tomar notas", "Herr Brenner hört genau zu und macht sich Notizen."),
        W("der", "Stillstand", "Stillstände", "parada (de una máquina)", "Dank des neuen Systems gibt es weniger Stillstände."),
        W("das", "Werkzeug", "Werkzeuge", "herramienta", "KIRA ist nur ein Werkzeug."),
        W("das", "Personal", "", "personal, plantilla", "Können wir dank KIRA Personal sparen?"),
        W("", "bestätigen", "", "confirmar", "„Das kann ich bestätigen.“"),
        W("der", "Ansprechpartner", "Ansprechpartner", "persona de contacto", "Carlos wird der Ansprechpartner für KIRA."),
        W("", "klatschen", "", "aplaudir", "Frau Haas klatscht am Ende."),
    ],
)
