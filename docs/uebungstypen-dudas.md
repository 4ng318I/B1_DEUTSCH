# Nuevos tipos de ejercicio: nota y dudas de contenido para revisar

Fuentes: `tools/uebungen/<tipo>.py` → `python tools/gen_uebungen.py` → `data/uebungen-<tipo>.json`.
Para cambiar un ítem, edita la fuente, regenera y ejecuta `python tools/validate.py`.

## Nota breve

| Tipo | ID | Ítems | Módulo | Se cuenta como acierto si… |
|---|---|---|---|---|
| 🌿 Natürlich? | nat-01… | 40 | js/exercises/natuerlich.js | eliges la versión natural |
| 🐞 Fehlersuche | feh-01… | 40 | js/exercises/fehler.js | aciertas la palabra **y** la corrección |
| 🔄 Umformen | umf-01… | 40 | js/exercises/umformen.js → schreiben.js | coincide con `aceptadas` (normalizado) o la marcas tú como correcta |
| ✂️ Kurz & klar | kur-01… | 40 (20 sin modal + 20 partir) | js/exercises/kurz.js → schreiben.js | igual que Umformen; si queda un modal o una sola frase, solo avisa |
| 📄 Texte mit Lücken | clo-01… | 12 (59 huecos) | js/exercises/cloze.js | aciertas todos los huecos del texto |
| 🎧 Diktat | dik-01… | 40 | js/exercises/diktat.js | ordenas las piezas exactamente como se oyó |

- Las respuestas propias marcadas como correctas se guardan en `S.extras`. Es un campo nuevo, pero el
  esquema sigue en 2: `complete()` lo añade a los progresos antiguos y la importación lo combina.
- Sin voz alemana, `scheduler.verfuegbar()` quita el Diktat de todas las rondas y la portada lo avisa.
- Las pruebas e2e simulan la voz (y la falta de voz) con un script de inicio.

## A. Natürlich? (natuerlich)

- **nat-16** «Wenn ich Zeit haben würde, würde ich dir helfen.» El Duden da «würde + haben» como coloquial,
  no como error. Por eso sirve de «calco correcto pero torpe». Si prefieres que la otra versión sea impecable,
  cámbiala.
- **nat-33** «Der Techniker kommt am Montag, der kommt.» Gramaticalmente es una frase relativa, pero suena muy rara.
  Es el calco más extremo del lote.
- **nat-22, nat-24, nat-34, nat-37**: «bezaubert», «Eile haben», «satt vom Warten», «ohne Batterie geblieben».
  Son correctas pero muy literales; se quedan como ejemplos de calco.
- Corregidas antes de publicar porque el calco no era alemán correcto:
  - nat-10: orden;
  - nat-20: «zu können»;
  - nat-32: «Ich bin darin»;
  - nat-36: «klingt mir nicht»;
  - nat-38: «heraus».

## B. Fehlersuche (fehler)

- Se cambiaron dos distractores porque también eran correctos:
  - feh-03: «war gekommen» se cambió por «wurde»;
  - feh-23: «denn» (arcaico tras un comparativo) se cambió por «wenn».
- **feh-37** «Wegen der Stau»: la solución es «des Staus» (Genitiv). En la calle se oye «wegen dem Stau», pero no está
  entre las opciones.

## C. Umformen y D. Kurz & klar (escritura libre)

- Cada ítem tiene entre 3 y 5 respuestas guardadas. Lo que escribas fuera de ellas y marques como correcto queda en
  Fortschritt → «Eigene Antworten». **Revisa esa lista de vez en cuando**: son buenas candidatas para añadirlas a
  `aceptadas` en `tools/uebungen/umformen.py` / `kurz.py`.
- umf-32: se quitó la variante «Der Motor ist neu, den wir gestern eingebaut haben» (frase relativa desplazada:
  coloquial, dudosa).
- En «partir en dos frases», la traducción española ya muestra dos frases y es una pista fuerte. Si te parece
  demasiado, baja el nivel de español en Einstellungen (1 o 0) para ocultarla.
- Las formas de cortesía con «Sie» (umf-25, umf-39 y kur-08) se aceptan además de las de «du».

## Repetidos antiguos (no tocados)

En los JSON existentes, que no se tocan, hay dos traducciones repetidas. `validate.py` lo avisa como advertencia,
no como error:

- abt-07 / kas2-02: «¿Me puedes ayudar un momento?»
- dl-32 / kas2-35 / k07-16: «Le agradezco su ayuda.»
