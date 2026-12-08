"""Stufe 1: Nominativ oder Akkusativ? (der/den, ein/einen)"""
from bausteine import D, L, S

ZIEL = ("Reconocer quién hace algo (Nominativ) y a quién o qué afecta (Akkusativ), y saber que en Akkusativ "
        "solo cambia el masculino: der → den, ein → einen.")
FAELLE = ["N", "A"]
TABELLEN = ["artikel", "ein", "pronomen"]

ABSCHNITTE = [
    dict(h="Wer? → Nominativ", fall="N",
         p="El sujeto es quien hace la acción (o de quien se dice algo). Pregunta: ¿quién? → Wer? Da igual dónde esté: "
           "puede ir delante o detrás del verbo.",
         liste=["Der Chef ruft gleich zurück.", "Heute prüft der Prüfer alle Verteiler."]),
    dict(h="Wen? / Was? → Akkusativ", fall="A",
         p="El objeto directo: ¿a quién o qué? → Wen? / Was? Solo cambia el masculino: der → den, ein → einen. "
           "Femenino (die Leiter), neutro (das Messgerät) y plural se quedan igual.",
         liste=["Ich brauche einen Schraubendreher.", "Ich brauche die Leiter aus dem Lager.", "Den Elfmeter hält der Torwart."]),
    dict(h="sein → Nominativ · es gibt → Akkusativ", fall="N",
         p="Detrás de sein (y werden, heißen, bleiben) va Nominativ: es la misma persona o cosa que el sujeto. "
           "En cambio, lo que «hay» con es gibt va en Akkusativ.",
         liste=["Ist das der Prüfer für die DGUV-Prüfung?", "Es gibt einen Fehler im Schaltplan."]),
    dict(h="Verbos con Akkusativ que en español llevan «le» o «a»", fall="A",
         p="fragen, anrufen, besuchen, bitten, kennen, sehen, treffen: la persona va en Akkusativ. «Le pregunto al jefe» → "
           "Ich frage den Chef. La «a personal» no se traduce: Ich besuche meine Eltern.",
         liste=["Morgen frage ich den Chef.", "Ich rufe den Kunden morgen an."]),
]

TRICKS = [
    "Solo el masculino cambia en Akkusativ: der → den, ein → einen. Si el sustantivo es femenino, neutro o plural, "
    "el artículo es el mismo que en Nominativ.",
    "Para encontrar el sujeto no mires la posición: pregunta «¿quién?». En «Den Verteiler prüft der Kollege», "
    "quien revisa es der Kollege.",
    "n-Deklination: der Kollege → den Kollegen, der Kunde → den Kunden, der Herr → den Herrn.",
]

FEHLER = [
    dict(falsch="Ich brauche ein Schraubendreher.", richtig="Ich brauche einen Schraubendreher.",
         warum="Masculino y objeto directo: ein → einen."),
    dict(falsch="Es gibt ein Fehler.", richtig="Es gibt einen Fehler.",
         warum="En español «un error» parece el sujeto de «hay», pero con es gibt va en Akkusativ."),
    dict(falsch="Ich frage ihm.", richtig="Ich frage ihn.", warum="«Le pregunto» → fragen lleva Akkusativ."),
    dict(falsch="Ich rufe dem Kunden an.", richtig="Ich rufe den Kunden an.", warum="anrufen lleva Akkusativ."),
    dict(falsch="Ich besuche zu meinen Eltern.", richtig="Ich besuche meine Eltern.",
         warum="La «a personal» del español no se traduce."),
    dict(falsch="Das ist den Chef.", richtig="Das ist der Chef.", warum="Con sein va Nominativ."),
]

SAETZE = [
    # ---------- Detektiv ----------
    D("Ich brauche [einen] Schraubendreher.", "obj", es="Necesito un destornillador."),
    D("[Der] Chef ruft gleich zurück.", "subj", es="El jefe devuelve la llamada enseguida."),
    D("Hast du [den] Spannungsprüfer gesehen?", "obj", es="¿Has visto el comprobador de tensión?"),
    D("Heute prüft [der] Prüfer alle Verteiler.", "subj", es="Hoy el inspector revisa todos los cuadros eléctricos.",
      warum="¿Quién revisa? → der Prüfer. Va detrás del verbo, pero es el sujeto."),
    D("Den Verteiler im Keller prüft [der] Kollege.", "subj", es="El cuadro del sótano lo revisa el compañero.",
      warum="«Den Verteiler» ya es el objeto (Wen?). ¿Quién revisa? → der Kollege: el sujeto, aunque vaya al final."),
    D("Es gibt [einen] Fehler im Schaltplan.", "gibt", es="Hay un error en el esquema eléctrico."),
    D("Ich rufe [den] Kunden morgen an.", "vakk:anrufen", es="Mañana llamo al cliente.",
      warum="der Kunde añade -n fuera del Nominativ: den Kunden."),
    D("Frag doch [den] Meister!", "vakk:fragen", es="¡Pregúntale al encargado!"),
    D("Ist das [der] Prüfer für die DGUV-Prüfung?", "sein", es="¿Es ese el inspector de la prueba DGUV?"),
    D("Wir bestellen [einen] FI-Schalter für Halle 2.", "obj", es="Pedimos un diferencial para la nave 2."),
    D("Am Wochenende ruft [der] Opa aus Spanien an.", "subj", es="El fin de semana llama el abuelo desde España.",
      warum="¿Quién llama? → der Opa: el sujeto. Aquí anrufen no tiene objeto."),
    D("Ich brauche [einen] Termin beim Hausarzt.", "obj", es="Necesito una cita con el médico de cabecera."),
    D("Die Sachbearbeiterin braucht [den] Mietvertrag.", "obj", es="La funcionaria necesita el contrato de alquiler."),
    D("[Der] Käse ist heute im Angebot.", "subj", es="El queso está hoy de oferta."),
    D("Nimmst du [einen] Einkaufswagen?", "obj", es="¿Coges un carro de la compra?"),
    D("[Den] Elfmeter hält der Torwart.", "obj", es="El penalti lo para el portero.",
      warum="¿Qué para? → den Elfmeter (objeto directo). El sujeto es der Torwart, aunque vaya detrás."),
    D("Am Samstag gewinnt [der] BVB bestimmt.", "subj", es="El sábado seguro que gana el BVB.",
      warum="¿Quién gana? → der BVB (der Ballspielverein): el sujeto."),
    D("Kennst du [den] Hausmeister?", "obj", es="¿Conoces al conserje?",
      warum="«al conserje»: la «a personal» del español no cambia nada; kennen lleva Akkusativ."),
    D("Wir suchen [einen] Elektriker mit Erfahrung.", "obj", es="Buscamos un electricista con experiencia."),
    D("Morgen frage ich [den] Chef.", "vakk:fragen", es="Mañana le pregunto al jefe."),
    D("Der Kunde bittet [den] Techniker um Hilfe.", "vakk:bitten", es="El cliente le pide ayuda al técnico.",
      warum="jemanden um etwas bitten: la persona en Akkusativ; lo que pides va con um."),
    D("Wer hat [den] Schaltschrank offen gelassen?", "obj", es="¿Quién ha dejado abierto el armario eléctrico?",
      warum="Wer es el sujeto. ¿Qué ha dejado abierto? → den Schaltschrank."),
    D("Ich brauche [die] Leiter aus dem Lager.", "obj", es="Necesito la escalera del almacén.",
      warum="die Leiter es femenino: en Akkusativ no cambia."),
    D("Hast du [das] Messgerät?", "obj", es="¿Tienes el aparato de medición?",
      warum="das Messgerät es neutro: en Akkusativ no cambia."),
    D("Heute tauschen wir [den] Motor aus.", "obj", es="Hoy cambiamos el motor."),
    D("Haben Sie [einen] Termin?", "obj", es="¿Tiene cita?"),
    D("Wann kommt [der] Techniker?", "subj", es="¿Cuándo viene el técnico?"),
    # ---------- Lückentext ----------
    L("Es gibt [einen] Kurzschluss in Halle 3.", "gibt", es="Hay un cortocircuito en la nave 3."),
    L("Der Elektriker repariert [den] Schalter.", "obj", es="El electricista repara el interruptor."),
    L("[Der] Lieferant bringt die Ersatzteile um acht.", "subj", es="El proveedor trae los repuestos a las ocho."),
    L("Ich suche [den] Lieferschein.", "obj", es="Busco el albarán."),
    L("Im Supermarkt kaufe ich [einen] Kasten Wasser.", "obj", es="En el súper compro una caja de agua."),
    L("Rufen Sie bitte [den] Hausmeister an!", "vakk:anrufen", es="Llame al conserje, por favor."),
    L("Das ist [ein] Problem für die Produktion.", "sein", es="Eso es un problema para la producción."),
    L("Der Schiedsrichter pfeift [einen] Elfmeter.", "obj", es="El árbitro pita un penalti."),
    L("Hast du schon [einen] Hausarzt in Deutschland?", "obj", es="¿Ya tienes médico de cabecera en Alemania?"),
    L("Im August besuche ich [meine] Eltern in Spanien.", "vakk:besuchen", es="En agosto visito a mis padres en España.",
      hinweis="Sin «zu»: la «a personal» del español no se traduce."),
    L("Siehst du [den] Fehler?", "obj", es="¿Ves el fallo?"),
    # ---------- Satzbau ----------
    S("der Azubi | sucht | den Hammer", es="El aprendiz busca el martillo.", auch=["210"], gram=["kas-wer-wen"],
      tags=[("der Azubi", "N"), ("den Hammer", "A")]),
    S("der Chef | ruft | den Kunden | morgen | an", es="El jefe llama mañana al cliente.",
      auch=["01324", "31024", "21034"], gram=["kas-akk-verben"],
      tags=[("der Chef", "N"), ("den Kunden", "A")]),
]
