"""E · Lückentext im Zusammenhang: ein kurzer Text (40–70 Wörter) mit 4–6 Lücken.
Lücke: [richtig|falsch|falsch(|falsch)]. hinweise: eine spanische Erklärung pro Lücke, in derselben Reihenfolge.
Felder: block, es (spanischer Titel), titel (deutscher Titel), text, hinweise, gram."""

T, A, M, E, B, D = "telefon", "anfrage", "termin", "email", "abteilung", "dienstleister"

ITEMS = [
    (B, "Informe: la prensa se para", "Störungsbericht: Presse",
     "Am Dienstag um sechs Uhr [blieb|bleibte|blieben] die Presse plötzlich stehen. Ich [ging|gang|gehte] sofort zum "
     "Schaltschrank und [prüfte|prüft|geprüft] die Sicherungen. Eine Sicherung [war|ist|wäre] defekt. Ich [tauschte|tauscht|tauschen] "
     "sie aus, und um halb sieben [lief|laufte|läuft] die Presse wieder. Insgesamt stand die Produktion nur eine halbe Stunde still.",
     ["bleiben es irregular: blieb.", "gehen es irregular: ging.", "Regular: prüf + -te → prüfte.",
      "Informe en pasado: sein → war.", "Regular: tausch + -te → tauschte; el prefijo aus va al final.", "laufen es irregular: lief."],
     ["g-praeteritum", "k-praeteritum"]),
    (E, "Correo al proveedor: la entrega no llega", "E-Mail an den Lieferanten",
     "Sehr geehrter Herr Wolf, wir warten seit zwei Wochen [auf|für|an] die Lieferung der Sensoren. Leider haben wir noch keine "
     "Antwort [von|aus|bei] Ihnen bekommen. Können Sie sich bitte [darum|dafür|um es] kümmern? Wir brauchen die Teile dringend "
     "[für|zu|an] die neue Linie. Ich freue mich [auf|über|an] Ihre Antwort. Mit freundlichen Grüßen, Ariel Martínez",
     ["warten auf + Akkusativ.", "Antwort von jemandem (von + Dativ).", "sich kümmern um + cosa ya dicha → darum (nunca «um es»).",
      "für + Akkusativ: para qué la necesitamos.", "sich freuen auf = algo que todavía va a llegar (la respuesta)."],
     ["g-rektion", "k-rektion"]),
    (B, "Normas del almacén", "Ordnung im Lager",
     "Die neuen Motoren stehen jetzt [im|ins|in den] Regal ganz unten. Bitte leg die Sicherungen immer [in die|in der|im] graue "
     "Schublade. Die Kabel hängen [an der|an die|am] Wand neben der Tür. Wenn du etwas nimmst, stell die Kiste wieder [auf das|auf dem|auf den] "
     "Regal und schreib es [in die|in der|im] Liste.",
     ["stehen = estar (¿dónde?) → Dativ: in dem → im Regal.", "legen = poner (¿adónde?) → Akkusativ: in die Schublade.",
      "hängen sin objeto = estar colgado (¿dónde?) → Dativ: an der Wand.", "stellen = poner (¿adónde?) → Akkusativ: auf das Regal.",
      "schreiben in = ¿adónde? → Akkusativ: in die Liste."],
     ["g-wechsel", "k-wechsel"]),
    (T, "Llamada al servicio técnico", "Anruf beim Service",
     "Guten Tag, hier ist Martínez von Brenner Technik. [Könnten|Könnte|Könntet] Sie mir bitte sagen, wann der Techniker kommt? "
     "Es [wäre|war|wären] gut, wenn er schon morgen kommen [könnte|könntest|könnten]. Ich [hätte|hättest|hätten] auch noch eine "
     "Frage zur Rechnung. Wenn Sie mich zurückrufen [würden|wurden|würdest], wäre das sehr nett.",
     ["Petición cortés: Konjunktiv II con Sie → Könnten Sie …?", "Deseo: Konjunktiv II de sein → es wäre.",
      "Konjunktiv II de können, 3.ª persona singular: er könnte.", "Cortés: ich hätte (Konjunktiv II de haben).",
      "Konjunktiv II con Sie: würden + infinitivo."],
     ["g-konj2", "k-konj2-modal"]),
    (B, "La compañera nueva", "Die neue Kollegin",
     "Seit Montag haben wir eine [neue|neuen|neuer] Kollegin. Sie kommt aus einer [kleinen|kleine|kleiner] Stadt in Portugal und hat "
     "viel Erfahrung mit [modernen|moderne|modernem] Anlagen. Heute hat sie mit dem [alten|alte|altem] Kompressor gearbeitet. "
     "Wir sind froh, dass sie da ist. Am Abend sagt Neo: „Ein [guter|gute|guten] Start!“",
     ["eine + femenino (Akkusativ): -e → eine neue Kollegin.", "aus + Dativ, femenino: einer kleinen Stadt.",
      "mit + Dativ plural sin artículo: -en → modernen Anlagen.", "mit dem + masculino: -en → dem alten Kompressor.",
      "ein + masculino (Nominativ): -er → ein guter Start."],
     ["g-adjektiv", "k-adjektiv"]),
    (D, "Instrucciones: cambiar los filtros", "Arbeitsanweisung: Filterwechsel",
     "Diese Anleitung gilt für alle Kompressoren in Halle 2. Zuerst [wird|werden|worden] die Maschine ausgeschaltet. Dann [werden|wird|worden] die alten Filter ausgebaut. Die neuen Filter "
     "werden genau [geprüft|prüfen|geprüfen], bevor sie eingebaut [werden|wird|worden]. Am Ende wird die Maschine wieder "
     "[gestartet|starten|startet]. Zum Schluss wird das Datum in die Liste eingetragen.",
     ["die Maschine (singular) → wird + Partizip II.", "die Filter (plural) → werden.", "Pasiva: Partizip II → geprüft.",
      "sie = die Filter (plural) → werden.", "Partizip II de starten: gestartet."],
     ["g-passiv", "k-passiv"]),
    (E, "Mensaje a Lucía", "Nachricht an Lucía",
     "Liebe Lucía, die Arbeit gefällt mir, [obwohl|weil|deshalb] die Schichten lang sind. Letzte Woche war ich krank, "
     "[deshalb|weil|obwohl] konnte ich nicht zum Deutschkurs gehen. [Wenn|Als|Ob] ich Zeit habe, lerne ich am Wochenende. "
     "Ich weiß noch nicht, [ob|wenn|dass] ich im Sommer nach Valencia komme. Viele Grüße, Ariel",
     ["Contraste (aunque) con el verbo al final → obwohl.", "Consecuencia con el verbo justo detrás (konnte) → deshalb.",
      "Cada vez que / si (presente) → wenn.", "Pregunta indirecta de sí o no → ob."],
     ["g-konn1", "g-obwohl", "g-wennals", "g-ob"]),
    (B, "Por teléfono: lo que hice ayer", "Am Telefon: mein Tag gestern",
     "Gestern [bin|habe|hat] ich um fünf Uhr aufgestanden. Ich bin mit dem Fahrrad zur Arbeit [gefahren|gefahrt|fuhr]. Dort [habe|bin|hat] "
     "ich den ganzen Tag einen Schaltschrank verdrahtet. Am Abend [sind|haben|hat] wir zusammen essen gegangen. "
     "Es [war|ist gewesen|wäre] ein langer Tag. Jetzt bin ich sehr müde und gehe früh ins Bett.",
     ["aufstehen es un cambio de estado → Perfekt con sein.", "fahren es irregular: Partizip gefahren.",
      "verdrahten tiene objeto (einen Schaltschrank) → haben.", "gehen es movimiento → wir sind … gegangen.",
      "Con sein se usa el Präteritum también al hablar: es war."],
     ["g-perfekt", "k-perfekt"]),
    (B, "Ana en el equipo", "Ana im Team",
     "Das ist Ana, die Kollegin, [die|der|den] seit September bei uns arbeitet. Der Schrank, [den|der|dem] sie gestern verdrahtet hat, "
     "läuft schon. Die Kollegen, mit [denen|die|der] sie arbeitet, sind zufrieden. Und Neo, [dem|den|der] die alte Taschenlampe "
     "gehört, hilft ihr gern. Wir haben Glück mit ihr.",
     ["Sujeto de la relativa, femenino → die.", "Objeto (Akkusativ) de verdrahten, masculino → den.",
      "mit + Dativ plural → denen.", "gehören + Dativ, masculino → dem."],
     ["g-relativ", "k-relativ-dativ"]),
    (B, "El informe mensual", "Der Monatsbericht",
     "Ich habe keine Lust, den Monatsbericht [zu schreiben|schreiben|zu schreibe]. Aber es ist wichtig, ihn pünktlich "
     "[abzugeben|zu abgeben|abgeben]. Ich versuche, jeden Tag eine halbe Stunde daran [zu arbeiten|arbeiten|gearbeitet]. Ich trinke "
     "einen Kaffee, [um|damit|für] wach zu bleiben. Morgen muss ich ihn [schicken|zu schicken|geschickt]. Dann ist das Wochenende frei.",
     ["keine Lust haben + zu + infinitivo.", "Separable: zu en medio → abzugeben.", "versuchen + zu + infinitivo.",
      "Finalidad con el mismo sujeto: um … zu.", "Después de un modal (muss) no hay zu."],
     ["g-zuinf", "k-zuinf", "g-damit"]),
    (B, "El primer día del becario", "Der erste Tag des Praktikanten",
     "Am Montag zeige ich [dem|den|der] neuen Praktikanten die Halle. Er ist neunzehn und lernt schnell. Ich erkläre [ihm|ihn|er] die Sicherheitsregeln. Dann gebe ich "
     "[ihm|ihn|sein] einen Helm. Später hilft er [mir|mich|ich] bei der Wartung. Ich glaube, die Arbeit gefällt [ihm|ihn|er]. Am Freitag bekommt er sein eigenes Werkzeug.",
     ["zeigen: a quién → Dativ; Praktikant es N-Deklination: dem Praktikanten.", "erklären: a quién → Dativ (ihm).",
      "geben: a quién → Dativ (ihm); el casco es el Akkusativ.", "helfen + Dativ → mir.", "gefallen + Dativ → ihm."],
     ["k-kasus", "k-verben-dativ", "k-n-dekl"]),
    (D, "La tormenta y el corte de luz", "Sturm und Stromausfall",
     "[Wegen|Trotz|Obwohl] des Sturms gab es gestern einen Stromausfall. Die Linie stand fast drei Stunden still. [Trotz|Wegen|Weil] der Probleme blieb Frau Krüger ruhig. "
     "Die neue Anlage ist viel [schneller|schnell|schnellste] als die alte, aber auch [lauter|lauteste|laut]. Je früher wir die Ursache "
     "finden, [desto|als|dann] besser.",
     ["Causa + Genitiv → wegen des Sturms.", "Contraste + Genitiv → trotz der Probleme.", "Comparativo + als: schneller.",
      "Comparativo: lauter (más ruidosa).", "je …, desto … = cuanto más …, más …"],
     ["k-wegen-trotz", "k-genitiv", "g-komparativ", "k-je-desto"]),
    # --- Práctica extra de la Geschichte (clo-13 …) ---
    (B, "La tabla de la porra", "Die Tabelle",
     "Am Ende [der|des|dem] Saison hängt die Tabelle am Schwarzen Brett. Der Name [des|der|den] Siegers steht ganz oben: Neo. "
     "Seine Tipps waren [besser|gut|am besten] als alle anderen. „Nächstes Jahr wähle ich die [bessere|besser|besseren] Strategie“, "
     "sagt Jonas. Neo lacht: „Du brauchst nur [mehr|mehre|mehrere] Glück.“",
     ["die Saison es femenino → Genitiv der Saison.", "der Sieger, masculino: Genitiv des Siegers (-s).",
      "Comparación con als → comparativo: gut → besser.",
      "Comparativo delante del sustantivo, con terminación: die bessere Strategie (Akk. femenino → -e).",
      "mehr no se declina nunca."],
     ["k-genitiv", "k-komparativ", "g-komparativ"]),
    (B, "Un viaje de trabajo a Stuttgart", "Die Dienstreise",
     "Am Montag fuhren wir zu einem Kunden nach Stuttgart. Bevor wir [losfuhren|losgefahren|losfahren], tankte ich das Auto. "
     "Nachdem wir [angekommen|ankommen|ankamen] waren, gingen wir direkt in die Halle. Der Kunde [hatte|war|wurde] schon alles "
     "vorbereitet. Nachdem ich die Anlage erklärt [hatte|habe|war], gingen alle zusammen essen. Erst um zehn Uhr [waren|hatten|seid] "
     "wir wieder zu Hause.",
     ["bevor: el mismo tiempo en las dos partes (Präteritum): losfuhren.",
      "ankommen hace el Perfekt con sein: waren … angekommen (Plusquamperfekt).",
      "Pasó antes de que llegáramos → Plusquamperfekt con haben: hatte … vorbereitet.",
      "nachdem con la principal en Präteritum → Plusquamperfekt: erklärt hatte.",
      "Narración en pasado: sein → waren."],
     ["k-plusquam", "k-bevor-nachdem"]),
    (B, "KIRA en la nave 2", "KIRA in Halle 2",
     "Seit Montag läuft KIRA in Halle 2. Die Software ist nicht nur schnell, [sondern|aber|oder] auch einfach. "
     "[Dank|Trotz|Obwohl] des neuen Systems gibt es weniger Stillstände. Neo ist trotzdem skeptisch: Er mag [weder|nicht|kein] "
     "den Bildschirm noch die vielen Meldungen. [Während|Wenn|Dass] der Frühschicht prüft er lieber alles selbst. "
     "[Während|Dass|Trotz] er arbeitet, schaut Ole auf den Bildschirm.",
     ["nicht nur … sondern auch.", "Causa positiva + Genitiv → dank des neuen Systems.",
      "weder … noch: ni … ni (sin nicht ni kein).", "Delante de un sustantivo sin verbo → preposición während + Genitiv.",
      "Con una frase con verbo (er arbeitet) → conjunción während, verbo al final."],
     ["k-doppelkonj", "k-waehrend-dank"]),
    (B, "De vuelta tras el resfriado", "Wieder gesund",
     "Letzte Woche habe ich [mich|mir|ich] erkältet und war drei Tage zu Hause. Heute fühle ich [mich|mir|mein] schon viel besser. "
     "In der Werkstatt ziehe ich [mir|mich|ich] sofort die warme Jacke an. Jonas fragt: „Hast du [dich|dir|du] gut erholt?“ "
     "Ich sage: „Ja, danke. Und ich freue [mich|mir|meine] schon auf die Weihnachtsfeier.“",
     ["sich erkälten, sin otro objeto → Akkusativ: mich.", "sich fühlen, sin otro objeto → mich.",
      "Ya hay un Akkusativ (die Jacke) → Dativ: mir.", "du + sich erholen, sin otro objeto → dich.",
      "sich freuen auf → mich."],
     ["k-reflexiv"]),
    (E, "Correo antes de la inspección", "Vor der Prüfung",
     "Liebe Kolleginnen und Kollegen, nächste Woche kommt der Prüfer. Bis dahin [müssen|muss|müsst] alle Protokolle "
     "unterschrieben werden. Die Fluchtwege dürfen nicht [blockiert|blockieren|blockierte] werden. Der Notausschalter an der "
     "Presse muss sofort repariert [werden|worden|wird]. [Falls|Ob|Als] ihr Fragen habt, ruft mich bitte an. "
     "Viele Grüße, Sabine Krüger",
     ["El modal concuerda con el sujeto: alle Protokolle (plural) → müssen.", "Participio II + werden: blockiert werden.",
      "Passiv con modal: repariert werden (infinitivo, no worden).", "Condición posible → falls, con el verbo al final."],
     ["k-passiv-modal", "g-passiv", "k-falls", "g-wennals"]),
]
