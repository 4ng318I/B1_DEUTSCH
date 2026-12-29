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

- 165 turnos míos, 180 del interlocutor, 170 expresiones. Cada turno: `es`, `modell`, `akzeptiert` (≥ 3, el modelo incluido),
  `luecken` (en el orden del modelo) y `hinweis`. Las frases crecen: simples → weil/dass/wenn →
  relativas, Passiv y Konjunktiv II.
- Los 180 turnos del interlocutor llevan también `es`. Se ve en la fase 1 con el mismo interruptor que
  la mía, en las fases 2 y 3 tapada tras un toque, y en la fase 4 nunca.
- `staat`, `politik` y `aktuell` reutilizan al menos 4 palabras de `data/themen.json` por conversación;
  `alltag` y `kollegen` repiten al menos 3 expresiones de conversaciones anteriores del mismo tema
  (antes 4: el sonido natural manda sobre la repetición).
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

## Dudas resueltas

Repasadas con la corrección del 2026-12-28. Seis se cambiaron en la fuente; dos se quedan como están.

1. **staat-g4-t16** «Dann sind wir uns einig.» sonaba a negociación → **«Gut, dann mache ich das so.
   Ich wünsche Ihnen noch einen schönen Tag!»** ✔
2. **politik-g5-t08** → **«Stell dir vor, man würde zuerst dort investieren, wo es am nötigsten ist.»**
   (Konjunktiv II, sin el «dass» pesado). ✔
3. **aktuell-g3-t02** el «wegen der Miete» ya no va detrás: **«Haben Sie auch den Brief wegen der Miete
   bekommen?»** ✔
4. **aktuell-g2-t06** fuera el «voll»: **«Ich verstehe, dass dich das besonders trifft.»** ✔
5. **alltag-g4-t02** sin «darf ich kurz stören» al llamar a la administración; la expresión es ahora
   **«Ich hätte eine Bitte»**. ✔
6. **alltag-g5-16** El salto du/Sie en la misma conversación (amiga y camarera) **se queda**: es lo
   normal en un restaurante y conviene practicarlo.
7. **kollegen-g3-t12** «Davon gehe ich aus.» era seco → **«Mach das ruhig!»** ✔
8. **kollegen-g1-t08** «Dann mal los, die Arbeit wartet.» **se queda**: se dice así entre turnos.

## Corrección del 29-12-2026 (golf y fútbol)

Se aplicaron todas las correcciones de alemán pedidas. Una excepción:

- `golf-g7-t14`: el modelo pasa a «… und dann unterschreiben mein Zähler und ich», así que la expresión
  «dann unterschreiben wir beide» ya no era literal en ningún modelo (validate.py lo exige) y se cambió a
  **«dann unterschreiben mein Zähler und ich»**. Las respuestas aceptadas sí se quedaron como estaban.
- `golf-g8-t04` pasa de Bogeys a Doppelbogeys: con hándicap 21 un bogey no estropea la vuelta.
- `fussball-g7-t14` usa ahora «anlaufen» en lugar de «zustellen», y la segunda palabra tapada es «an».

## Dudas nuevas

(Ninguna pendiente. Las que salgan en la próxima relectura van aquí.)
