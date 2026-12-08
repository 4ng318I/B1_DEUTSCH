"""Stufe 2: Dativ – wer etwas bekommt, und die Verben mit Dativ"""
from bausteine import D, L, S

ZIEL = ("Reconocer a la persona que recibe algo (Wem? → Dativ) y los verbos que piden Dativ: helfen, danken, "
        "gefallen, gehören, passen, schmecken, fehlen …")
FAELLE = ["N", "A", "D"]
TABELLEN = ["artikel", "ein", "pronomen"]

ABSCHNITTE = [
    dict(h="Wem? → Dativ: la persona que recibe", fall="D",
         p="geben, zeigen, schicken, erklären, bringen, schreiben, sagen: la persona que recibe va en Dativ y la cosa en "
           "Akkusativ. Como en español «le doy (a él) la llave (la cosa)».",
         liste=["Ich gebe dem Prüfer den Schlüssel für den Keller.", "Ich schicke der Firma den Prüfbericht per E-Mail."]),
    dict(h="Verbos que piden Dativ", fall="D",
         p="helfen (ayudar), danken (dar las gracias), antworten (contestar a alguien), gratulieren (felicitar), "
           "glauben (creer a alguien): en español parecen objeto directo, pero en alemán van en Dativ.",
         liste=["Kannst du mir kurz helfen?", "Ich danke den Elektrikern für die Hilfe."]),
    dict(h="Como «me gusta»: gefallen, schmecken, passen, fehlen, gehören, wehtun", fall="D",
         p="La persona va en Dativ y la cosa es el sujeto (Nominativ), igual que en «me gusta el pan». Ojo con fehlen: "
           "«echo de menos a mi familia» → Meine Familie fehlt mir (la familia es el sujeto).",
         liste=["Die neue Halle gefällt dem Chef.", "Mir tut der Rücken weh.", "Meine Familie fehlt mir sehr."]),
    dict(h="Orden: primero el Dativ", fall="A",
         p="Si la persona y la cosa son sustantivos, primero va el Dativ: Der Chef erklärt dem Azubi den Schaltplan. "
           "Si la cosa es un pronombre (es, ihn, sie), va delante: Ich zeige es Ihnen morgen.",
         liste=["Der Chef erklärt dem Azubi den Schaltplan.", "Ich zeige es Ihnen morgen."]),
]

TRICKS = [
    "Formas del Dativ: dem (masculino y neutro), der (femenino), den (plural). ein → einem, eine → einer.",
    "En Dativ plural el sustantivo añade -n: den Kindern, den Elektrikern. Sin -n si ya termina en -n o en -s: "
    "den Kollegen, den Fans.",
    "«Me gusta, me duele, me falta, me viene bien» → mir: Das gefällt mir, mir tut … weh, mir fehlt …, das passt mir.",
    "Pronombres en Dativ: mir, dir, ihm, ihr, ihm, uns, euch, ihnen, Ihnen.",
]

FEHLER = [
    dict(falsch="Ich helfe dich.", richtig="Ich helfe dir.", warum="helfen lleva Dativ."),
    dict(falsch="Kannst du mich helfen?", richtig="Kannst du mir helfen?", warum="helfen lleva Dativ: mir."),
    dict(falsch="Das gefällt mich.", richtig="Das gefällt mir.", warum="Como «me gusta»: la persona va en Dativ."),
    dict(falsch="Ich gebe den Chef den Bericht.", richtig="Ich gebe dem Chef den Bericht.",
         warum="El jefe recibe el informe: Dativ masculino → dem."),
    dict(falsch="Ich vermisse mir meine Familie. / Ich fehle meine Familie.", richtig="Meine Familie fehlt mir.",
         warum="Con fehlen, lo que echas de menos es el sujeto; tú vas en Dativ. (También: Ich vermisse meine Familie.)"),
    dict(falsch="Ich antworte die E-Mail.", richtig="Ich antworte auf die E-Mail. / Ich beantworte die E-Mail.",
         warum="antworten: a la persona en Dativ (dem Kunden), a la cosa con auf + Akkusativ; beantworten + Akkusativ."),
]

SAETZE = [
    # ---------- Detektiv ----------
    D("Ich helfe [dem] Kollegen im Lager.", "vdat:helfen", es="Ayudo al compañero en el almacén.",
      warum="der Kollege añade -n: dem Kollegen."),
    D("Kannst du [mir] kurz helfen?", "vdat:helfen", es="¿Me puedes ayudar un momento?"),
    D("Der Schraubendreher gehört [dem] Azubi.", "vdat:gehören", es="El destornillador es del aprendiz."),
    D("Wem gehört [der] Helm?", "subj", es="¿De quién es el casco?",
      warum="Wem pregunta por la persona (Dativ). ¿Qué es de alguien? → der Helm: el sujeto."),
    D("Ich gebe [dem] Prüfer den Schlüssel für den Keller.", "empf", es="Le doy al inspector la llave del sótano."),
    D("Der Hausmeister gibt dem Prüfer [den] Schlüssel.", "sache", es="El conserje le da la llave al inspector.",
      warum="dem Prüfer recibe (Dativ); la cosa que da es der Schlüssel → den Schlüssel."),
    D("Zeigen Sie [dem] Prüfer bitte den Verteiler.", "empf", es="Enséñele el cuadro al inspector, por favor."),
    D("Ich schicke [der] Firma den Prüfbericht per E-Mail.", "empf",
      es="Le envío el informe de inspección a la empresa por email.",
      warum="die Firma recibe el informe: Dativ femenino → der Firma."),
    D("Kannst du [dem] Azubi den Schaltplan erklären?", "empf", es="¿Le puedes explicar el esquema al aprendiz?"),
    D("Die neue Halle gefällt [dem] Chef.", "vdat:gefallen", es="Al jefe le gusta la nave nueva."),
    D("[Mir] tut der Rücken weh.", "vdat:wehtun", es="Me duele la espalda."),
    D("Der Arzt gibt [mir] eine Krankmeldung.", "empf", es="El médico me da la baja."),
    D("Der Kuchen schmeckt [den] Kindern.", "vdat:schmecken", es="A los niños les gusta el pastel.",
      warum="Plural en Dativ: den + -n → den Kindern."),
    D("Ich danke [den] Elektrikern für die Hilfe.", "vdat:danken",
      es="Les doy las gracias a los electricistas por la ayuda.", warum="Plural en Dativ: den Elektrikern, con -n."),
    D("Der Termin passt [mir] nicht.", "vdat:passen", es="La cita no me viene bien."),
    D("Passt [Ihnen] Donnerstag um neun?", "vdat:passen", es="¿Le viene bien el jueves a las nueve?"),
    D("Es fehlt [ein] Ersatzteil.", "subj", es="Falta un repuesto.",
      warum="¿Qué falta? → ein Ersatzteil: el sujeto (Nominativ). «Es» solo ocupa la posición 1."),
    D("[Meine] Familie fehlt mir sehr.", "subj", es="Echo mucho de menos a mi familia.",
      warum="En español la familia es el objeto («echo de menos a…»), pero en alemán es el sujeto: ¿qué me falta? → "
            "meine Familie. Quien la echa de menos va en Dativ: mir."),
    D("Wie geht es [dem] Opa?", "vdat:«Wie geht es …?»", es="¿Qué tal está el abuelo?"),
    D("Ich schreibe [der] Sachbearbeiterin eine E-Mail.", "empf", es="Le escribo un email a la funcionaria."),
    D("Geben Sie bitte [der] Arzthelferin Ihre Versichertenkarte.", "empf",
      es="Dele su tarjeta sanitaria a la recepcionista de la consulta, por favor."),
    D("Ich gratuliere [dir] zum Geburtstag!", "vdat:gratulieren", es="¡Te felicito por tu cumpleaños!"),
    D("Das Ergebnis gefällt [den] Fans nicht.", "vdat:gefallen", es="A los aficionados no les gusta el resultado.",
      warum="Plural en Dativ: den Fans. Los plurales en -s no añaden -n."),
    D("Ich erkläre [dir] das Tippspiel.", "empf", es="Te explico la porra."),
    D("Antworten Sie [dem] Kunden bitte heute noch.", "vdat:antworten", es="Contéstele al cliente hoy mismo, por favor.",
      warum="antworten: la persona en Dativ (dem Kunden, con -n); la cosa con auf: auf die E-Mail antworten."),
    D("[Dem] Kassierer gebe ich den Pfandbon.", "empf", es="Al cajero le doy el vale de los envases."),
    D("Ich glaube [dir] kein Wort!", "vdat:glauben", es="¡No te creo ni una palabra!"),
    D("Ich habe [dem] Chef den Fehler gemeldet.", "empf", es="Le he comunicado el fallo al jefe."),
    D("Schick [mir] bitte die Fotos vom Verteiler!", "empf", es="¡Mándame las fotos del cuadro, por favor!"),
    D("Der Hammer gehört nicht mir, sondern [dem] Kollegen.", "vdat:gehören",
      es="El martillo no es mío, sino del compañero."),
    D("Wem hast du [den] Schlüssel gegeben?", "sache", es="¿A quién le has dado la llave?",
      warum="Wem es la persona (Dativ). ¿Qué has dado? → den Schlüssel: la cosa, en Akkusativ."),
    # ---------- Lückentext ----------
    L("Der Prüfer zeigt [dem] Chef die Mängelliste.", "empf", es="El inspector le enseña al jefe la lista de defectos."),
    L("Ich helfe [dem] Kunden am Telefon.", "vdat:helfen", es="Ayudo al cliente por teléfono.",
      hinweis="der Kunde → dem Kunden (n-Deklination)."),
    L("Die Arbeitsschuhe passen [mir] nicht.", "vdat:passen", es="Los zapatos de trabajo no me quedan bien."),
    L("Ich danke [Ihnen] für Ihre Hilfe.", "vdat:danken", es="Le agradezco su ayuda."),
    L("Gib [dem] Azubi bitte die Handschuhe!", "empf", es="¡Dale los guantes al aprendiz, por favor!"),
    L("Ich schicke [meiner] Schwester Fotos aus Deutschland.", "empf", es="Le mando a mi hermana fotos de Alemania."),
    L("Was fehlt [Ihnen] denn?", "vdat:fehlen", es="¿Qué le pasa?",
      hinweis="Pregunta típica del médico: literalmente «¿qué le falta?»."),
    L("Der Arzt erklärt [dem] Patienten die Tabletten.", "empf", es="El médico le explica las pastillas al paciente.",
      hinweis="der Patient → dem Patienten (n-Deklination)."),
    L("Das deutsche Brot schmeckt [meinem] Vater sehr.", "vdat:schmecken", es="A mi padre le gusta mucho el pan alemán."),
    L("Sag [dem] Chef bitte Bescheid!", "empf", es="¡Avísale al jefe, por favor!"),
    # ---------- Satzbau ----------
    S("ich | zeige | es | Ihnen | morgen", es="Se lo enseño mañana.", auch=["41023"], gram=["kas-empfaenger"],
      tags=[("ich", "N"), ("es", "A"), ("Ihnen", "D")],
      warum="Con dos pronombres, primero el Akkusativ (es) y después el Dativ (Ihnen): Ich zeige es Ihnen. "
            "«Ich zeige Ihnen es» no se dice."),
    S("der Chef | erklärt | dem Azubi | den Schaltplan", es="El jefe le explica el esquema al aprendiz.",
      auch=["2103", "3102"], gram=["kas-empfaenger"],
      tags=[("der Chef", "N"), ("dem Azubi", "D"), ("den Schaltplan", "A")],
      warum="Con dos sustantivos, primero el Dativ (dem Azubi: quien recibe) y después el Akkusativ (den Schaltplan)."),
]
