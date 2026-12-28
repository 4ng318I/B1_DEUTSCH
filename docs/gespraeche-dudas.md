# Gespräche: nota y dudas de alemán para revisar

Fuente: `tools/gespraeche.py` → `python tools/gespraeche.py` → `data/gespraeche.json`.
Para cambiar un turno, edita la fuente, regenera y ejecuta `python tools/validate.py`.
Los IDs salen del orden (`staat-g1-t01`…): nunca reordenar, solo añadir al final.

## Nota breve

| Tema | ID | Conversaciones | Mis turnos | Contenido |
|---|---|---|---|---|
| 🛂 Beim Amt | staat-g1… | 5 | 4/5/6/8/10 | cita, papeles, entregar la solicitud, falta un papel, cómo va |
| 🏛️ Politik und Meinungen | politik-g1… | 5 | 4/5/6/8/10 | día de elecciones, resultado, una ley, discrepar, qué cambiarías |
| 📰 Nachrichten und Preise | aktuell-g1… | 5 | 4/5/6/8/10 | precios, huelga, sube el alquiler, buscar piso, clima |
| 🏠 Alltag und Nachbarschaft | alltag-g1… | 5 | 4/5/6/8/10 | vecino, médico, tienda, avería en el piso, restaurante y cine |
| 👷 Mit den Kollegen | kollegen-g1… | 5 | 4/5/6/8/10 | lunes, pausa, un favor, malentendido, despedida |

- 165 turnos míos, 172 expresiones. Cada turno: `es`, `modell`, `akzeptiert` (≥ 3, el modelo incluido),
  `luecken` (en el orden del modelo) y `hinweis`. Las frases crecen: simples → weil/dass/wenn →
  relativas, Passiv y Konjunktiv II.
- `staat`, `politik` y `aktuell` reutilizan al menos 4 palabras de `data/themen.json` por conversación;
  `alltag` y `kollegen` repiten al menos 4 expresiones de conversaciones anteriores del mismo tema.
- Todo inventado: Lindhausen, Nordwerk, Frau Teicher, Herr Sowada, Mira, Marek, Dilara, Kerstin, Thomas…
  Sin partidos ni políticos reales, sin noticias concretas y sin datos legales (plazos, importes, requisitos).
  El interlocutor nunca me llama Herr ni Frau.

## Cambios ya hechos en la relectura

- `politik-g3`: «Da hast du einen Punkt» (calco del inglés) → **«Da ist was dran»**.
- `politik-g5`: «Lass uns das weiterdenken» → **«Lass uns nächste Woche weiterreden»**.
- `kollegen-g4`: «Die Mail … ging um den Ablauf» → **«In der Mail …, ging es um den Ablauf»**.
- `kollegen-g5`: «in der neuen Stelle» → **«an der neuen Stelle»**.
- `aktuell-g5`: «schrecken mich die Preise» → **«schrecken mich die Preise ab»**; «Am Anfang hat es
  gekostet» → «Am Anfang war es teuer».
- `alltag-g4`: «entschuldigung» en medio de la frase → **«Entschuldigung»** (es sustantivo).
- `staat-g4`: «weil ich dachte, dass ich alles eingereicht hätte» → «weil ich dachte, ich hätte alles
  eingereicht» (más hablado).

## Dudas para un hablante nativo

1. **staat-g4-t16** «Dann sind wir uns einig.» en una ventanilla: ¿suena demasiado a negociación?
   Alternativa: «Dann machen wir das so.»
2. **politik-g5-t08** «Stell dir vor, dass zuerst dort investiert wird …»: ¿mejor con dos puntos y frase
   principal («Stell dir vor: Zuerst wird dort investiert, wo …»)?
3. **aktuell-g3-t02** «Haben Sie auch den Brief bekommen, wegen der Miete?»: el «wegen der Miete» va
   detrás como en la lengua hablada. ¿Se oye así o mejor integrarlo?
4. **aktuell-g2-t06** «dass dich das voll trifft»: ¿«voll» es demasiado coloquial para un B1 en el trabajo?
5. **alltag-g4-t02** Llamar a la administración de fincas y decir «darf ich kurz stören»: ¿demasiado
   humilde cuando atender es su trabajo?
6. **alltag-g5-t16** En la misma conversación hablo de «du» a la amiga y de «Sie» a la camarera.
   Es correcto, pero conviene confirmar que el salto no despista.
7. **kollegen-g3-t12** «Davon gehe ich aus.» como respuesta a «verlass dich drauf»: ¿seco de más?
8. **kollegen-g1-t08** «Dann mal los, die Arbeit wartet.»: ¿se dice así entre compañeros de turno?
