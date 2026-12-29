"""Quelle des Artikel-Trainers (der, die oder das?) -> data/artikel.json.

Aufruf:  python tools/artikel.py          (mit --regeln: zeigt, welches Wort welchen Tipp bekommt)
Eine Zeile je Wort: Artikel Wort|Plural|Spanisch. „-“ heißt: kein (üblicher) Plural.
Nur Wörter mit EINEM üblichen Artikel in Deutschland (also nicht Joghurt, Laptop, Ketchup, Filter …);
Wörter mit zwei Artikeln und zwei Bedeutungen stehen in der Gruppe „doppelt“.
Schwache Maskulina (der Name, der Löwe …) gehören nicht in Gruppen mit Sätzen: Akkusativ wäre „den Namen“.
IDs entstehen aus der Reihenfolge: nie umsortieren, nur am Ende einer Gruppe anhängen.
"""
import json, pathlib, sys

# Sätze: (Fall, Text). N = Nominativ (der/die/das), A = Akkusativ (den/die/das).
# Jeder Satz muss mit jedem Wort der Gruppe sinnvoll sein.
GRUPPEN = [
 ("kueche", "🍴", "Küche", "En la cocina",
  [("N", "Wo ist ___ {w}?"), ("A", "Ich brauche ___ {w}."), ("A", "Ich suche ___ {w}.")], """
der Löffel|Löffel|la cuchara
die Gabel|Gabeln|el tenedor
das Messer|Messer|el cuchillo
der Teller|Teller|el plato
die Tasse|Tassen|la taza
das Glas|Gläser|el vaso
der Topf|Töpfe|la olla
die Pfanne|Pfannen|la sartén
der Deckel|Deckel|la tapa
die Schüssel|Schüsseln|el bol, la fuente
das Sieb|Siebe|el colador
das Schneidebrett|Schneidebretter|la tabla de cortar
der Kühlschrank|Kühlschränke|el frigorífico
der Herd|Herde|la cocina (aparato), los fogones
der Backofen|Backöfen|el horno
die Spülmaschine|Spülmaschinen|el lavavajillas
die Mikrowelle|Mikrowellen|el microondas
der Wasserkocher|Wasserkocher|el hervidor de agua
die Kaffeemaschine|Kaffeemaschinen|la cafetera
die Spüle|Spülen|el fregadero
der Mülleimer|Mülleimer|el cubo de la basura
der Schwamm|Schwämme|la esponja
das Geschirrtuch|Geschirrtücher|el paño de cocina
die Kanne|Kannen|la jarra, la cafetera (recipiente)
die Flasche|Flaschen|la botella
der Korkenzieher|Korkenzieher|el sacacorchos
der Dosenöffner|Dosenöffner|el abrelatas
die Serviette|Servietten|la servilleta
das Tablett|Tabletts|la bandeja
das Geschirr|-|la vajilla
das Besteck|-|los cubiertos
"""),
 ("moebel", "🛋️", "Möbel und Einrichtung", "Muebles y decoración",
  [("N", "___ {w} ist neu."), ("A", "Ich kaufe heute ___ {w}."), ("N", "Wie teuer ist ___ {w}?")], """
der Tisch|Tische|la mesa
der Stuhl|Stühle|la silla
das Sofa|Sofas|el sofá
der Sessel|Sessel|el sillón
das Bett|Betten|la cama
der Schrank|Schränke|el armario
das Regal|Regale|la estantería
die Kommode|Kommoden|la cómoda
die Lampe|Lampen|la lámpara
der Teppich|Teppiche|la alfombra
der Vorhang|Vorhänge|la cortina
das Kissen|Kissen|el cojín, la almohada
die Decke|Decken|la manta, el techo (de una habitación)
der Spiegel|Spiegel|el espejo
das Bild|Bilder|el cuadro
die Matratze|Matratzen|el colchón
die Uhr|Uhren|el reloj
der Fernseher|Fernseher|el televisor
die Pflanze|Pflanzen|la planta
die Vase|Vasen|el jarrón
der Hocker|Hocker|el taburete
die Kerze|Kerzen|la vela
der Nachttisch|Nachttische|la mesilla de noche
das Bettlaken|Bettlaken|la sábana
der Schreibtisch|Schreibtische|el escritorio
der Kleiderschrank|Kleiderschränke|el armario ropero
das Bücherregal|Bücherregale|la estantería de libros
die Garderobe|Garderoben|el perchero, el guardarropa
der Wecker|Wecker|el despertador
die Stehlampe|Stehlampen|la lámpara de pie
"""),
 ("haus", "🏠", "Haus und Wohnung", "La casa por dentro y por fuera",
  [("N", "___ {w} ist alt."), ("A", "Ich fotografiere ___ {w}.")], """
das Haus|Häuser|la casa
die Wohnung|Wohnungen|el piso
das Zimmer|Zimmer|la habitación
die Küche|Küchen|la cocina
das Bad|Bäder|el baño
das Wohnzimmer|Wohnzimmer|el salón
das Schlafzimmer|Schlafzimmer|el dormitorio
der Flur|Flure|el pasillo
der Keller|Keller|el sótano
der Dachboden|Dachböden|el desván
der Balkon|Balkone|el balcón
die Terrasse|Terrassen|la terraza
der Garten|Gärten|el jardín
die Garage|Garagen|el garaje
die Tür|Türen|la puerta
das Fenster|Fenster|la ventana
die Wand|Wände|la pared
der Boden|Böden|el suelo
das Dach|Dächer|el tejado
die Treppe|Treppen|la escalera (de un edificio)
der Aufzug|Aufzüge|el ascensor
die Heizung|Heizungen|la calefacción
der Eingang|Eingänge|la entrada
der Ausgang|Ausgänge|la salida
der Briefkasten|Briefkästen|el buzón
die Klingel|Klingeln|el timbre
die Mauer|Mauern|el muro
der Zaun|Zäune|la valla
der Schlüssel|Schlüssel|la llave
die Steckdose|Steckdosen|el enchufe (de la pared)
der Lichtschalter|Lichtschalter|el interruptor de la luz
der Kamin|Kamine|la chimenea
"""),
 ("bad", "🧼", "Bad und Haushalt", "Baño, limpieza y costura",
  [("N", "Wo ist ___ {w}?"), ("A", "Ich sehe ___ {w} nicht."), ("A", "Ich suche ___ {w}.")], """
die Dusche|Duschen|la ducha
die Badewanne|Badewannen|la bañera
das Waschbecken|Waschbecken|el lavabo
die Toilette|Toiletten|el váter, el servicio
das Handtuch|Handtücher|la toalla
die Seife|Seifen|el jabón
das Shampoo|Shampoos|el champú
die Zahnbürste|Zahnbürsten|el cepillo de dientes
die Zahnpasta|Zahnpasten|la pasta de dientes
der Kamm|Kämme|el peine
die Bürste|Bürsten|el cepillo
der Föhn|Föhne|el secador de pelo
der Rasierer|Rasierer|la maquinilla de afeitar
das Toilettenpapier|-|el papel higiénico
die Creme|Cremes|la crema
das Parfüm|Parfüms|el perfume
das Deo|Deos|el desodorante
die Waschmaschine|Waschmaschinen|la lavadora
der Trockner|Trockner|la secadora
das Waschmittel|Waschmittel|el detergente
das Bügeleisen|Bügeleisen|la plancha
das Bügelbrett|Bügelbretter|la tabla de planchar
der Staubsauger|Staubsauger|la aspiradora
der Besen|Besen|la escoba
der Eimer|Eimer|el cubo
der Lappen|Lappen|el trapo
der Wäschekorb|Wäschekörbe|el cesto de la ropa
die Schere|Scheren|las tijeras
das Pflaster|Pflaster|la tirita
die Nadel|Nadeln|la aguja
der Faden|Fäden|el hilo
"""),
 ("essen", "🍎", "Lebensmittel", "Comida",
  [("N", "Wo ist ___ {w}?"), ("A", "Ich nehme ___ {w}."), ("A", "Ich kaufe ___ {w}.")], """
das Brot|Brote|el pan
das Brötchen|Brötchen|el panecillo
die Butter|-|la mantequilla
der Käse|Käse|el queso
die Wurst|Würste|la salchicha, el embutido
der Schinken|Schinken|el jamón
das Ei|Eier|el huevo
die Milch|-|la leche
das Fleisch|-|la carne
der Fisch|Fische|el pescado, el pez
das Hähnchen|Hähnchen|el pollo (para comer)
der Reis|-|el arroz
die Nudel|Nudeln|la pasta, el fideo
die Kartoffel|Kartoffeln|la patata
die Tomate|Tomaten|el tomate
die Gurke|Gurken|el pepino
der Salat|Salate|la ensalada, la lechuga
die Zwiebel|Zwiebeln|la cebolla
der Knoblauch|-|el ajo
die Karotte|Karotten|la zanahoria
der Apfel|Äpfel|la manzana
die Birne|Birnen|la pera
die Banane|Bananen|el plátano
die Orange|Orangen|la naranja
die Erdbeere|Erdbeeren|la fresa
die Zitrone|Zitronen|el limón
die Traube|Trauben|la uva
die Kirsche|Kirschen|la cereza
das Obst|-|la fruta
das Gemüse|-|la verdura
der Kuchen|Kuchen|el pastel, el bizcocho
die Torte|Torten|la tarta
das Eis|-|el helado, el hielo
die Schokolade|Schokoladen|el chocolate
der Zucker|-|el azúcar
das Salz|Salze|la sal
der Pfeffer|-|la pimienta
der Honig|-|la miel
die Marmelade|Marmeladen|la mermelada
die Suppe|Suppen|la sopa
die Soße|Soßen|la salsa
das Öl|Öle|el aceite
der Essig|-|el vinagre
"""),
 ("restaurant", "🍷", "Getränke und Restaurant", "Bebidas y restaurante",
  [("A", "Ich bestelle ___ {w}."), ("N", "___ {w} ist sehr gut."), ("N", "Was kostet ___ {w}?")], """
das Getränk|Getränke|la bebida
das Wasser|-|el agua
das Mineralwasser|-|el agua mineral
der Kaffee|Kaffees|el café (bebida)
der Tee|Tees|el té
der Saft|Säfte|el zumo
der Apfelsaft|Apfelsäfte|el zumo de manzana
der Orangensaft|Orangensäfte|el zumo de naranja
das Bier|Biere|la cerveza
der Wein|Weine|el vino
der Rotwein|Rotweine|el vino tinto
der Weißwein|Weißweine|el vino blanco
der Sekt|-|el vino espumoso
der Schnaps|Schnäpse|el aguardiente
der Likör|Liköre|el licor
der Cocktail|Cocktails|el cóctel
die Limonade|Limonaden|el refresco, la limonada
der Kakao|-|el cacao
das Frühstück|Frühstücke|el desayuno
das Mittagessen|Mittagessen|la comida del mediodía
das Abendessen|Abendessen|la cena
die Vorspeise|Vorspeisen|el entrante
das Hauptgericht|Hauptgerichte|el plato principal
der Nachtisch|Nachtische|el postre
die Beilage|Beilagen|la guarnición
das Menü|Menüs|el menú
die Pizza|Pizzas|la pizza
das Schnitzel|Schnitzel|el escalope
der Burger|Burger|la hamburguesa
der Döner|Döner|el kebab
"""),
 ("kleidung", "👕", "Kleidung", "Ropa y complementos",
  [("N", "___ {w} gefällt mir."), ("A", "Ich nehme ___ {w}."), ("N", "Was kostet ___ {w}?")], """
das Hemd|Hemden|la camisa
die Hose|Hosen|el pantalón
der Rock|Röcke|la falda
das Kleid|Kleider|el vestido
die Jacke|Jacken|la chaqueta
der Mantel|Mäntel|el abrigo
der Pullover|Pullover|el jersey
das T-Shirt|T-Shirts|la camiseta
die Bluse|Blusen|la blusa
der Anzug|Anzüge|el traje
die Krawatte|Krawatten|la corbata
der Gürtel|Gürtel|el cinturón
der Schuh|Schuhe|el zapato
der Stiefel|Stiefel|la bota
die Socke|Socken|el calcetín
der Hut|Hüte|el sombrero
die Mütze|Mützen|el gorro, la gorra
der Schal|Schals|la bufanda
der Handschuh|Handschuhe|el guante
die Unterhose|Unterhosen|el calzoncillo, la braga
der Bikini|Bikinis|el bikini
die Badehose|Badehosen|el bañador
der Ring|Ringe|el anillo
die Kette|Ketten|la cadena, el collar
der Ohrring|Ohrringe|el pendiente
die Brille|Brillen|las gafas
die Sonnenbrille|Sonnenbrillen|las gafas de sol
die Tasche|Taschen|el bolso, la bolsa
die Handtasche|Handtaschen|el bolso de mano
der Rucksack|Rucksäcke|la mochila
der Regenschirm|Regenschirme|el paraguas
der Knopf|Knöpfe|el botón
der Reißverschluss|Reißverschlüsse|la cremallera
das Portemonnaie|Portemonnaies|el monedero, la cartera
"""),
 ("koerper", "🫀", "Körper", "El cuerpo",
  [("A", "Die Ärztin untersucht ___ {w}."), ("A", "Ich zeichne ___ {w}.")], """
der Kopf|Köpfe|la cabeza
das Haar|Haare|el pelo
das Auge|Augen|el ojo
das Ohr|Ohren|la oreja, el oído
die Nase|Nasen|la nariz
der Mund|Münder|la boca
der Zahn|Zähne|el diente
die Zunge|Zungen|la lengua
die Lippe|Lippen|el labio
das Gesicht|Gesichter|la cara
die Stirn|Stirnen|la frente
die Wange|Wangen|la mejilla
das Kinn|Kinne|la barbilla
der Hals|Hälse|el cuello, la garganta
die Schulter|Schultern|el hombro
der Arm|Arme|el brazo
der Ellenbogen|Ellenbogen|el codo
die Hand|Hände|la mano
der Finger|Finger|el dedo (de la mano)
der Daumen|Daumen|el pulgar
der Rücken|Rücken|la espalda
die Brust|Brüste|el pecho
der Bauch|Bäuche|la barriga
der Magen|Mägen|el estómago
das Herz|Herzen|el corazón
die Lunge|Lungen|el pulmón
die Leber|Lebern|el hígado
die Niere|Nieren|el riñón
das Gehirn|Gehirne|el cerebro
das Bein|Beine|la pierna
das Knie|Knie|la rodilla
der Fuß|Füße|el pie
die Zehe|Zehen|el dedo del pie
die Ferse|Fersen|el talón
die Hüfte|Hüften|la cadera
die Haut|Häute|la piel
der Knochen|Knochen|el hueso
der Muskel|Muskeln|el músculo
das Gelenk|Gelenke|la articulación
"""),
 ("stadt", "🏙️", "In der Stadt", "Edificios y lugares",
  [("N", "Wo ist ___ {w}?"), ("A", "Ich suche ___ {w}."), ("A", "Ich sehe ___ {w} nicht.")], """
die Straße|Straßen|la calle
der Platz|Plätze|la plaza, el sitio
die Kreuzung|Kreuzungen|el cruce
die Ampel|Ampeln|el semáforo
die Brücke|Brücken|el puente
der Park|Parks|el parque
das Rathaus|Rathäuser|el ayuntamiento
der Bahnhof|Bahnhöfe|la estación de tren
der Flughafen|Flughäfen|el aeropuerto
die Haltestelle|Haltestellen|la parada
das Krankenhaus|Krankenhäuser|el hospital
die Apotheke|Apotheken|la farmacia
die Praxis|Praxen|la consulta médica
die Schule|Schulen|la escuela
der Kindergarten|Kindergärten|la guardería
die Universität|Universitäten|la universidad
die Bibliothek|Bibliotheken|la biblioteca
das Museum|Museen|el museo
das Theater|Theater|el teatro
das Kino|Kinos|el cine
das Restaurant|Restaurants|el restaurante
das Café|Cafés|la cafetería
die Kneipe|Kneipen|el bar
das Hotel|Hotels|el hotel
der Supermarkt|Supermärkte|el supermercado
die Bäckerei|Bäckereien|la panadería
die Metzgerei|Metzgereien|la carnicería
der Markt|Märkte|el mercado
das Einkaufszentrum|Einkaufszentren|el centro comercial
das Geschäft|Geschäfte|la tienda
die Post|-|la oficina de correos, el correo
die Bank|Banken|el banco (de dinero)
die Polizei|-|la policía
die Feuerwehr|Feuerwehren|los bomberos
die Kirche|Kirchen|la iglesia
das Schwimmbad|Schwimmbäder|la piscina
der Spielplatz|Spielplätze|el parque infantil
der Parkplatz|Parkplätze|el aparcamiento
die Tankstelle|Tankstellen|la gasolinera
das Gebäude|Gebäude|el edificio
das Hochhaus|Hochhäuser|el rascacielos
der Turm|Türme|la torre
das Stadion|Stadien|el estadio
das Amt|Ämter|la oficina pública
der Brunnen|Brunnen|la fuente, el pozo
der Friedhof|Friedhöfe|el cementerio
die Fabrik|Fabriken|la fábrica
"""),
 ("verkehr", "✈️", "Verkehr und Reise", "Transporte y viajes",
  [("N", "Wo ist ___ {w}?"), ("A", "Ich sehe ___ {w} nicht.")], """
das Auto|Autos|el coche
der Bus|Busse|el autobús
der Zug|Züge|el tren
die Straßenbahn|Straßenbahnen|el tranvía
die U-Bahn|U-Bahnen|el metro
das Fahrrad|Fahrräder|la bicicleta
das Motorrad|Motorräder|la moto
der Lkw|Lkws|el camión
der Lieferwagen|Lieferwagen|la furgoneta
das Taxi|Taxis|el taxi
das Flugzeug|Flugzeuge|el avión
das Schiff|Schiffe|el barco
das Boot|Boote|la barca, el bote
die Fähre|Fähren|el ferry
der Roller|Roller|el patinete, el escúter
der Kinderwagen|Kinderwagen|el cochecito de bebé
der Koffer|Koffer|la maleta
das Gepäck|-|el equipaje
der Reisepass|Reisepässe|el pasaporte
der Ausweis|Ausweise|el carné, el documento de identidad
die Fahrkarte|Fahrkarten|el billete (de tren, de bus)
das Ticket|Tickets|el tique, la entrada
der Fahrplan|Fahrpläne|el horario (de trenes, de buses)
das Gleis|Gleise|la vía
der Bahnsteig|Bahnsteige|el andén
der Sitzplatz|Sitzplätze|el asiento
der Schalter|Schalter|la ventanilla, el interruptor
die Autobahn|Autobahnen|la autopista
der Stau|Staus|el atasco
der Parkschein|Parkscheine|el tique del aparcamiento
der Führerschein|Führerscheine|el carné de conducir
das Lenkrad|Lenkräder|el volante
der Reifen|Reifen|el neumático
die Bremse|Bremsen|el freno
der Motor|Motoren|el motor
das Kennzeichen|Kennzeichen|la matrícula
der Kofferraum|Kofferräume|el maletero
der Stadtplan|Stadtpläne|el plano de la ciudad
die Landkarte|Landkarten|el mapa
"""),
 ("buero", "🖇️", "Büro", "La oficina",
  [("N", "Wo ist ___ {w}?"), ("A", "Ich brauche ___ {w}."), ("A", "Ich suche ___ {w}.")], """
der Stift|Stifte|el lápiz, el boli (en general)
der Kugelschreiber|Kugelschreiber|el bolígrafo
der Bleistift|Bleistifte|el lápiz
der Radiergummi|Radiergummis|la goma de borrar
das Lineal|Lineale|la regla
das Papier|Papiere|el papel
das Blatt|Blätter|la hoja
das Heft|Hefte|el cuaderno
das Buch|Bücher|el libro
der Ordner|Ordner|el archivador, la carpeta
die Mappe|Mappen|la carpeta
der Locher|Locher|la perforadora
der Tacker|Tacker|la grapadora
die Büroklammer|Büroklammern|el clip
der Klebstoff|Klebstoffe|el pegamento
das Klebeband|Klebebänder|la cinta adhesiva
der Umschlag|Umschläge|el sobre
die Briefmarke|Briefmarken|el sello (de correos)
der Brief|Briefe|la carta
das Paket|Pakete|el paquete
der Stempel|Stempel|el sello (de tinta)
der Kalender|Kalender|el calendario, la agenda
der Notizblock|Notizblöcke|el bloc de notas
die Rechnung|Rechnungen|la factura
der Vertrag|Verträge|el contrato
das Formular|Formulare|el formulario
die Unterschrift|Unterschriften|la firma
der Drucker|Drucker|la impresora
der Taschenrechner|Taschenrechner|la calculadora
der Papierkorb|Papierkörbe|la papelera
das Büro|Büros|la oficina
das Protokoll|Protokolle|el acta
die Liste|Listen|la lista
die Tafel|Tafeln|la pizarra
das Wörterbuch|Wörterbücher|el diccionario
"""),
 ("technik", "💻", "Computer und Technik", "Ordenador y aparatos",
  [("N", "___ {w} funktioniert nicht."), ("A", "Ich brauche ___ {w}.")], """
der Computer|Computer|el ordenador
der Bildschirm|Bildschirme|la pantalla
die Tastatur|Tastaturen|el teclado
die Maus|Mäuse|el ratón
das Handy|Handys|el móvil
das Telefon|Telefone|el teléfono
das Smartphone|Smartphones|el teléfono inteligente
das Tablet|Tablets|la tableta
die Kamera|Kameras|la cámara
der Lautsprecher|Lautsprecher|el altavoz
der Kopfhörer|Kopfhörer|el auricular
das Mikrofon|Mikrofone|el micrófono
das Kabel|Kabel|el cable
der Stecker|Stecker|el enchufe (del cable)
das Ladegerät|Ladegeräte|el cargador
der Akku|Akkus|la batería recargable
die Batterie|Batterien|la pila
der USB-Stick|USB-Sticks|la memoria USB
die Festplatte|Festplatten|el disco duro
das Programm|Programme|el programa
die App|Apps|la aplicación
die Datei|Dateien|el archivo
das Passwort|Passwörter|la contraseña
das Internet|-|internet
das Netzwerk|Netzwerke|la red
die Webseite|Webseiten|la página web
der Link|Links|el enlace
das Radio|Radios|la radio
die Fernbedienung|Fernbedienungen|el mando a distancia
der Server|Server|el servidor
der Router|Router|el router
der Scanner|Scanner|el escáner
der Beamer|Beamer|el proyector
der Roboter|Roboter|el robot
die Taste|Tasten|la tecla
das Gerät|Geräte|el aparato
die Software|-|el software
die Antenne|Antennen|la antena
"""),
 ("werkzeug", "🔧", "Werkzeug und Werkstatt", "Herramientas y taller",
  [("N", "Wo ist ___ {w}?"), ("A", "Wir brauchen ___ {w}."), ("A", "Ich sehe ___ {w} nicht.")], """
das Werkzeug|Werkzeuge|la herramienta
der Hammer|Hämmer|el martillo
der Schraubenzieher|Schraubenzieher|el destornillador
der Schraubenschlüssel|Schraubenschlüssel|la llave inglesa, la llave fija
die Zange|Zangen|los alicates
die Säge|Sägen|la sierra
die Bohrmaschine|Bohrmaschinen|el taladro
der Bohrer|Bohrer|la broca
der Nagel|Nägel|el clavo
die Schraube|Schrauben|el tornillo
der Dübel|Dübel|el taco
die Feile|Feilen|la lima
der Werkzeugkasten|Werkzeugkästen|la caja de herramientas
das Maßband|Maßbänder|la cinta métrica
die Wasserwaage|Wasserwaagen|el nivel de burbuja
der Pinsel|Pinsel|el pincel, la brocha
die Farbe|Farben|la pintura, el color
der Lack|Lacke|el barniz, el esmalte
der Kleber|Kleber|el pegamento
das Seil|Seile|la cuerda
der Haken|Haken|el gancho
das Rohr|Rohre|el tubo
der Schlauch|Schläuche|la manguera
die Dichtung|Dichtungen|la junta
das Ventil|Ventile|la válvula
die Pumpe|Pumpen|la bomba (de agua, de aire)
die Maschine|Maschinen|la máquina
das Getriebe|Getriebe|la caja de cambios, el engranaje
das Ersatzteil|Ersatzteile|la pieza de recambio
die Sicherung|Sicherungen|el fusible
der Helm|Helme|el casco
die Schutzbrille|Schutzbrillen|las gafas de protección
die Palette|Paletten|el palé
der Karton|Kartons|la caja de cartón
die Kiste|Kisten|la caja, el cajón
das Lager|Lager|el almacén
die Werkstatt|Werkstätten|el taller
der Gabelstapler|Gabelstapler|la carretilla elevadora
die Taschenlampe|Taschenlampen|la linterna
das Holz|Hölzer|la madera
das Metall|Metalle|el metal
"""),
 ("natur", "🌳", "Natur", "Naturaleza y paisaje",
  [("A", "Ich fotografiere ___ {w}."), ("N", "Wie schön ___ {w} ist!")], """
der Baum|Bäume|el árbol
die Blume|Blumen|la flor
die Rose|Rosen|la rosa
der Wald|Wälder|el bosque
die Wiese|Wiesen|el prado
der Berg|Berge|la montaña
das Tal|Täler|el valle
der Fluss|Flüsse|el río
das Meer|Meere|el mar
der Strand|Strände|la playa
die Insel|Inseln|la isla
die Küste|Küsten|la costa
der Himmel|Himmel|el cielo
die Sonne|Sonnen|el sol
der Mond|Monde|la luna
der Stern|Sterne|la estrella
die Erde|-|la tierra
der Stein|Steine|la piedra
der Sand|-|la arena
das Gras|Gräser|la hierba
der Busch|Büsche|el arbusto
der Ast|Äste|la rama
die Wurzel|Wurzeln|la raíz
das Feld|Felder|el campo
der Weg|Wege|el camino
der Bach|Bäche|el arroyo
der Wasserfall|Wasserfälle|la cascada
die Landschaft|Landschaften|el paisaje
die Welle|Wellen|la ola
der Hügel|Hügel|la colina
die Höhle|Höhlen|la cueva
das Feuer|Feuer|el fuego
das Gebirge|Gebirge|la cordillera
"""),
 ("tiere", "🐾", "Tiere", "Animales",
  [("N", "Wo ist ___ {w}?"), ("A", "Ich sehe ___ {w}."), ("A", "Ich fotografiere ___ {w}.")], """
das Tier|Tiere|el animal
der Hund|Hunde|el perro
die Katze|Katzen|el gato
das Pferd|Pferde|el caballo
die Kuh|Kühe|la vaca
das Schwein|Schweine|el cerdo
das Schaf|Schafe|la oveja
die Ziege|Ziegen|la cabra
das Huhn|Hühner|la gallina
der Hahn|Hähne|el gallo
die Ente|Enten|el pato
der Vogel|Vögel|el pájaro
das Kaninchen|Kaninchen|el conejo
der Frosch|Frösche|la rana
die Schlange|Schlangen|la serpiente
die Spinne|Spinnen|la araña
die Biene|Bienen|la abeja
die Fliege|Fliegen|la mosca
die Mücke|Mücken|el mosquito
die Ameise|Ameisen|la hormiga
der Käfer|Käfer|el escarabajo
der Schmetterling|Schmetterlinge|la mariposa
der Wolf|Wölfe|el lobo
der Fuchs|Füchse|el zorro
der Hirsch|Hirsche|el ciervo
das Reh|Rehe|el corzo
der Igel|Igel|el erizo
das Eichhörnchen|Eichhörnchen|la ardilla
der Esel|Esel|el burro
die Schildkröte|Schildkröten|la tortuga
das Krokodil|Krokodile|el cocodrilo
der Tiger|Tiger|el tigre
die Giraffe|Giraffen|la jirafa
"""),
 ("zeit", "⛅", "Zeit und Wetter", "Tiempo: el reloj y el cielo", [], """
der Tag|Tage|el día
die Woche|Wochen|la semana
der Monat|Monate|el mes
das Jahr|Jahre|el año
die Stunde|Stunden|la hora
die Minute|Minuten|el minuto
der Morgen|Morgen|la mañana
der Vormittag|Vormittage|la mañana (hasta mediodía)
der Mittag|Mittage|el mediodía
der Nachmittag|Nachmittage|la tarde
der Abend|Abende|la tarde-noche
die Nacht|Nächte|la noche
der Montag|Montage|el lunes
der Freitag|Freitage|el viernes
der Sonntag|Sonntage|el domingo
das Wochenende|Wochenenden|el fin de semana
der Feiertag|Feiertage|el día festivo
der Januar|-|enero
der Mai|-|mayo
der August|-|agosto
der Dezember|-|diciembre
der Frühling|Frühlinge|la primavera
der Sommer|Sommer|el verano
der Herbst|Herbste|el otoño
der Winter|Winter|el invierno
die Jahreszeit|Jahreszeiten|la estación del año
das Wetter|-|el tiempo (atmosférico)
der Regen|-|la lluvia
der Schnee|-|la nieve
der Wind|Winde|el viento
der Nebel|Nebel|la niebla
der Sturm|Stürme|la tormenta de viento
das Gewitter|Gewitter|la tormenta (con rayos)
der Blitz|Blitze|el relámpago
der Donner|Donner|el trueno
die Wolke|Wolken|la nube
die Hitze|-|el calor
die Kälte|-|el frío
der Frost|Fröste|la helada
die Temperatur|Temperaturen|la temperatura
das Klima|-|el clima
der Schatten|Schatten|la sombra
das Licht|Lichter|la luz
"""),
 ("freizeit", "⚽", "Freizeit und Sport", "Ocio y deporte",
  [("N", "Wo ist ___ {w}?"), ("A", "Ich suche ___ {w}."), ("N", "Wie findest du ___ {w}?")], """
der Ball|Bälle|el balón, la pelota
das Spiel|Spiele|el juego, el partido
das Tor|Tore|la portería, el gol
der Schläger|Schläger|la raqueta, el palo
das Netz|Netze|la red
das Trikot|Trikots|la camiseta (de un equipo)
der Pokal|Pokale|la copa
die Medaille|Medaillen|la medalla
der Golfplatz|Golfplätze|el campo de golf
das Zelt|Zelte|la tienda de campaña
der Schlafsack|Schlafsäcke|el saco de dormir
das Fernglas|Ferngläser|los prismáticos
die Angel|Angeln|la caña de pescar
der Schlitten|Schlitten|el trineo
die Gitarre|Gitarren|la guitarra
das Klavier|Klaviere|el piano
die Trommel|Trommeln|el tambor
die Geige|Geigen|el violín
die Flöte|Flöten|la flauta
die Musik|-|la música
das Lied|Lieder|la canción
die Zeitung|Zeitungen|el periódico
die Zeitschrift|Zeitschriften|la revista
der Roman|Romane|la novela
der Film|Filme|la película
das Foto|Fotos|la foto
das Spielzeug|Spielzeuge|el juguete
die Puppe|Puppen|la muñeca
der Würfel|Würfel|el dado, el cubo
die Karte|Karten|la carta, la tarjeta, el mapa
das Puzzle|Puzzles|el puzle
das Geschenk|Geschenke|el regalo
der Luftballon|Luftballons|el globo
die Eintrittskarte|Eintrittskarten|la entrada (de un espectáculo)
die Pfeife|Pfeifen|el silbato, la pipa
"""),
 ("endungen", "🧠", "Wörter mit klarer Endung", "La terminación te dice el artículo", [], """
die Freiheit|Freiheiten|la libertad
die Gesundheit|-|la salud
die Krankheit|Krankheiten|la enfermedad
die Sicherheit|Sicherheiten|la seguridad
die Möglichkeit|Möglichkeiten|la posibilidad
die Schwierigkeit|Schwierigkeiten|la dificultad
die Geschwindigkeit|Geschwindigkeiten|la velocidad
die Freundschaft|Freundschaften|la amistad
die Mannschaft|Mannschaften|el equipo
die Wirtschaft|-|la economía
die Qualität|Qualitäten|la calidad
die Realität|Realitäten|la realidad
die Aktivität|Aktivitäten|la actividad
die Information|Informationen|la información
die Station|Stationen|la estación, la parada
die Situation|Situationen|la situación
die Diskussion|Diskussionen|la discusión, el debate
die Produktion|Produktionen|la producción
die Kultur|Kulturen|la cultura
die Natur|-|la naturaleza
die Reparatur|Reparaturen|la reparación
die Politik|-|la política
die Technik|Techniken|la técnica
die Grammatik|Grammatiken|la gramática
die Ausbildung|Ausbildungen|la formación profesional
die Bedeutung|Bedeutungen|el significado
die Lösung|Lösungen|la solución
die Erfahrung|Erfahrungen|la experiencia
die Konferenz|Konferenzen|la conferencia, el congreso
die Differenz|Differenzen|la diferencia
die Distanz|Distanzen|la distancia
die Toleranz|-|la tolerancia
der Tourismus|-|el turismo
der Optimismus|-|el optimismo
der Kapitalismus|-|el capitalismo
der Lehrling|Lehrlinge|el aprendiz
der Zwilling|Zwillinge|el gemelo
der Reaktor|Reaktoren|el reactor
der Traktor|Traktoren|el tractor
der Käfig|Käfige|la jaula
das Mädchen|Mädchen|la chica
das Märchen|Märchen|el cuento
das Büchlein|Büchlein|el librito
das Instrument|Instrumente|el instrumento
das Dokument|Dokumente|el documento
das Argument|Argumente|el argumento
das Medikament|Medikamente|el medicamento
das Zentrum|Zentren|el centro
das Datum|Daten|la fecha
das Studium|Studien|los estudios universitarios
das Eigentum|-|la propiedad
das Wachstum|-|el crecimiento
der Reichtum|Reichtümer|la riqueza
das Thema|Themen|el tema
das Essen|-|la comida
das Leben|Leben|la vida
das Schwimmen|-|la natación, el nadar
das Rauchen|-|el fumar
das Gespräch|Gespräche|la conversación
das Gefühl|Gefühle|el sentimiento
das Gesetz|Gesetze|la ley
der Geschmack|Geschmäcker|el gusto, el sabor
"""),
 ("doppelt", "👯", "Zwei Artikel, zwei Bedeutungen", "La misma palabra cambia de significado", [], """
der See|Seen|el lago
die See|-|el mar
der Leiter|Leiter|el jefe, el director
die Leiter|Leitern|la escalera de mano
das Steuer|Steuer|el volante, el timón
die Steuer|Steuern|el impuesto
der Kiefer|Kiefer|la mandíbula
die Kiefer|Kiefern|el pino
das Gehalt|Gehälter|el sueldo
der Gehalt|Gehalte|el contenido (p. ej. de azúcar)
das Schild|Schilder|el cartel, la señal
der Schild|Schilde|el escudo
der Erbe|Erben|el heredero
das Erbe|-|la herencia
der Verdienst|Verdienste|las ganancias, lo que uno gana
das Verdienst|Verdienste|el mérito
der Tau|-|el rocío
das Tau|Taue|la maroma, el cabo
der Band|Bände|el tomo (de un libro)
das Band|Bänder|la cinta
die Band|Bands|el grupo de música
das Golf|-|el golf (deporte)
der Golf|Golfe|el golfo (de mar)
das Pony|Ponys|el poni
der Pony|Ponys|el flequillo
"""),
]

# Regeln: (id, Artikel, Titel, Erklärung auf Spanisch, Ausnahmen)
REGELN = [
 ("komp", "", "Zusammengesetzte Wörter", "En una palabra compuesta manda SIEMPRE la última: der Schrank → der Kühlschrank. Lo de delante no cuenta: die Küche + der Tisch = der Küchentisch. Aprendes un artículo y te sirve para muchas palabras.", "der Mittwoch (aunque sea die Woche)"),
 ("ung", "die", "-ung", "Los sustantivos en -ung que vienen de un verbo son siempre femeninos: wohnen → die Wohnung.", "der Sprung (el salto) no lleva la terminación -ung: ahí es parte de la raíz."),
 ("heit", "die", "-heit, -keit, -schaft", "Siempre femeninos. Suelen corresponder a -dad o -tad: die Freiheit, la libertad.", ""),
 ("ion", "die", "-ion, -tät, -ik, -ur, -enz, -anz", "Palabras internacionales, casi todas femeninas también en español: la información, la calidad, la cultura.", "das Stadion, das Abitur, der Pazifik, der Atlantik; también der Tanz, der Schwanz y las personas (der Spion, der Friseur)"),
 ("ei", "die", "-ei, -ie", "Negocios y cosas en -ei (con el acento al final) y palabras en -ie: die Bäckerei, die Batterie.", "das Ei, der Papagei, der Brei, der Schrei, das Knie"),
 ("e", "die", "-e", "La mayoría de las cosas acabadas en -e son femeninas. Es la regla que más palabras te resuelve.", "der Käse, das Auge, das Ende (y das Wochenende), der Name; las de Ge-…-e son «das»: das Gemüse, das Gebäude"),
 ("er", "der", "-er (Geräte und Berufe)", "Aparatos y personas que hacen algo, casi siempre a partir de un verbo: drucken → der Drucker, bohren → der Bohrer, lehren → der Lehrer.", "Otras palabras en -er pueden tener cualquier artículo: das Messer, das Fenster, die Butter, die Mauer"),
 ("ling", "der", "-ling, -ismus, -or, -ig", "Masculinos: der Schmetterling, der Tourismus, der Motor, der Honig.", "das Labor, das Tor; las palabras inglesas en -ing son otra cosa: das Bowling"),
 ("zeit", "der", "Tage, Monate, Jahreszeiten, Niederschlag", "Días, meses, estaciones y partes del día son masculinos, y también lo que cae del cielo o sopla: der Montag, der Mai, der Sommer, der Abend, der Regen, der Wind.", "die Nacht, das Jahr, die Woche, das Frühjahr, das Gewitter"),
 ("alk", "der", "Alkohol", "Las bebidas alcohólicas son masculinas: der Wein, der Schnaps, der Sekt.", "das Bier"),
 ("chen", "das", "-chen, -lein", "Los diminutivos son siempre neutros, también las personas: das Mädchen.", "der Kuchen y der Knochen no son diminutivos: el -chen es parte de la raíz."),
 ("ment", "das", "-ment, -um, -ma", "Palabras que vienen del latín o del griego: das Dokument, das Museum, das Thema.", "der Moment, der Zement, der Reichtum, der Irrtum, die Firma, die Oma; en der Raum y der Baum, -um es parte de la raíz"),
 ("ge", "das", "Ge-…", "Es una pista, no una regla fija: muchas palabras con el prefijo Ge- son neutras, sobre todo si nombran un conjunto: das Geschirr, das Gepäck, das Gemüse.", "der Geschmack, der Geruch, der Gedanke, die Geschichte, die Gefahr, die Gemeinde; y si la terminación manda, gana ella: die Gesundheit"),
 ("inf", "das", "Verb als Nomen", "Un verbo en infinitivo usado como sustantivo es siempre neutro: essen → das Essen.", ""),
]

ENDUNG = [("heit", "die", ("heit", "keit", "schaft")), ("ung", "die", ("ung",)),
          ("ion", "die", ("ion", "tät", "ik", "ur", "enz", "anz")), ("ei", "die", ("ei", "ie")),
          ("ling", "der", ("ling", "ismus", "or", "ig")), ("chen", "das", ("chen", "lein")),
          ("ment", "das", ("ment", "um", "ma")), ("e", "die", ("e",))]
# Geräte und Handelnde: -er aus einem Verb
ER = set("""Wasserkocher Korkenzieher Dosenöffner Fernseher Wecker Lichtschalter Schalter Rasierer Trockner Staubsauger
Roller Kugelschreiber Ordner Locher Tacker Drucker Taschenrechner Computer Lautsprecher Kopfhörer Stecker Server Router Scanner
Beamer Schraubenzieher Bohrer Kleber Gabelstapler Schläger""".split())
ZEIT = set("""Tag Morgen Vormittag Mittag Nachmittag Abend Montag Freitag Sonntag Feiertag Januar Mai August Dezember
Frühling Sommer Herbst Winter Regen Schnee Wind Nebel Sturm Frost Monat""".split())
ALK = set("Wein Sekt Schnaps Likör Cocktail".split())
INF = set("Essen Leben Schwimmen Rauchen".split())
GE_NICHT = set("Gehalt".split())
# Letzte Wörter, die selbst nicht in der Liste stehen
BASIS = {"Rad": "das", "Tuch": "das", "Brett": "das", "Zeug": "das", "Raum": "der", "Bahn": "die", "Wagen": "der",
         "Hof": "der", "Schein": "der", "Kasten": "der", "Korb": "der", "Plan": "der", "Zeit": "die", "Stelle": "die",
         "Becken": "das", "Schirm": "der", "Sack": "der", "Hafen": "der", "Ofen": "der", "Pass": "der", "Teil": "das", "Werk": "das",
         "Wort": "das", "Schrift": "die", "Fall": "der", "Gericht": "das", "Zeichen": "das", "Seite": "die", "Platte": "die",
         "Ende": "das", "Mittel": "das", "Eisen": "das", "Block": "der", "Stoff": "der", "Steig": "der", "Band": "das",
         "Speise": "die", "Lage": "die", "Marke": "die", "Klammer": "die", "Gang": "der", "Wanne": "die", "Stick": "der",
         "Wehr": "die", "Dose": "die", "Laken": "das"}
# Endet nur zufällig so (Rohr/Ohr, Gleis/Eis …) – kein zusammengesetztes Wort
KEIN_KOMP = set("Rohr Gleis Bauch Ausweis Schlauch Knoblauch".split())
OHNE = {"Uhr", "Software"}   # sieht nur so aus wie eine Endung
ARTIKEL = ("der", "die", "das")


def zeilen():
    for gid, _, _, _, _, text in GRUPPEN:
        for z in text.strip().splitlines():
            links, pl, es = z.split("|")
            art, wort = links.split(" ", 1)
            yield gid, art, wort, pl, es


def basis_von(wort, art, alle):
    """Längstes letztes Wort mit demselben Artikel: Kühlschrank -> Schrank."""
    if wort in KEIN_KOMP:
        return None
    best = None
    for b, a in alle.items():
        rest = len(wort) - len(b)
        if rest >= 2 and wort.endswith(b.lower()) and a == art and len(b) >= 3 and (not best or len(b) > len(best)):
            best = b
    return best


def regel_von(wort, art, alle):
    if wort in OHNE:
        return None, None
    b = None if wort in ZEIT else basis_von(wort, art, alle)
    if b:
        return "komp", b
    if wort in INF:
        return "inf", None
    for menge, rid in ((ER, "er"), (ZEIT, "zeit"), (ALK, "alk")):
        if wort in menge and art == "der":
            return rid, None
    for rid, a, enden in ENDUNG:
        if a == art and wort.endswith(enden):
            return rid, None
    if art == "das" and wort.startswith("Ge") and wort not in GE_NICHT:
        return "ge", None
    return None, None


def bauen():
    alle = dict(BASIS)
    for gid, art, wort, _, _ in zeilen():
        if gid != "doppelt":
            alle[wort] = art
    gruppen = []
    for gid, emoji, titel, es, saetze, _ in GRUPPEN:
        woerter = []
        for i, (_, art, wort, pl, wes) in enumerate((z for z in zeilen() if z[0] == gid), 1):
            w = {"id": f"{gid}-{i:02d}", "art": art, "de": wort, "pl": "" if pl == "-" else pl, "es": wes}
            if gid != "doppelt":
                r, b = regel_von(wort, art, alle)
                if r:
                    w["r"] = r
                if b:
                    w["basis"] = b
            woerter.append(w)
        gruppen.append({"id": gid, "emoji": emoji, "titel": titel, "es": es,
                        "saetze": [{"fall": f, "text": t} for f, t in saetze], "woerter": woerter})
    regeln = [{"id": r, "art": a, "titel": t, "es": e, **({"ausnahmen": x} if x else {})} for r, a, t, e, x in REGELN]
    return {"regeln": regeln, "gruppen": gruppen}


def pruefen(d):
    fehler, gesehen, ids = [], {}, {r["id"]: r for r in d["regeln"]}
    for g in d["gruppen"]:
        if len(g["woerter"]) < 24:
            fehler.append(f"artikel {g['id']}: nur {len(g['woerter'])} Wörter, erwartet mindestens 24")
        for s in g["saetze"]:
            if s["fall"] not in "NA" or s["text"].count("___") != 1 or "___ {w}" not in s["text"]:
                fehler.append(f"artikel {g['id']}: Satz fehlerhaft: {s['text']}")
        for w in g["woerter"]:
            if w["art"] not in ARTIKEL or not w["de"][:1].isupper() or not w["es"].strip():
                fehler.append(f"artikel {w['id']}: unvollständig")
            if w.get("r") and (w["r"] not in ids or ids[w["r"]]["art"] not in ("", w["art"])):
                fehler.append(f"artikel {w['id']}: Regel {w['r']} passt nicht zu {w['art']}")
            gesehen.setdefault(w["de"], []).append((g["id"], w["art"]))
    for wort, orte in gesehen.items():
        doppelt = {g for g, _ in orte} == {"doppelt"}
        if doppelt and (len(orte) < 2 or len({a for _, a in orte}) != len(orte)):
            fehler.append(f"artikel: „{wort}“ braucht in „doppelt“ zwei verschiedene Artikel")
        if not doppelt and len(orte) > 1:
            fehler.append(f"artikel: „{wort}“ steht mehrfach in der Liste {orte}")
    for rid in ids:
        n = sum(1 for g in d["gruppen"] for w in g["woerter"] if w.get("r") == rid)
        if n < 4:
            fehler.append(f"artikel: Regel {rid} hat nur {n} Wörter")
    return fehler


if __name__ == "__main__":
    d = bauen()
    f = pruefen(d)
    if "--regeln" in sys.argv:
        for r in d["regeln"] + [{"id": None, "titel": "ohne Tipp"}]:
            print(r["titel"], ":", ", ".join(f"{w['art']} {w['de']}" + (f"←{w['basis']}" if w.get("basis") else "")
                  for g in d["gruppen"] for w in g["woerter"] if w.get("r") == r["id"]), "\n")
    if f:
        print("\n".join(f)); sys.exit(1)
    p = pathlib.Path(__file__).resolve().parent.parent / "data" / "artikel.json"
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = [w["art"] for g in d["gruppen"] for w in g["woerter"]]
    print("data/artikel.json:", len(n), "Wörter,", ", ".join(f"{a} {n.count(a)}" for a in ARTIKEL))
