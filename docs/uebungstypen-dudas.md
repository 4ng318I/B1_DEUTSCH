# Nuevos tipos de ejercicio: nota y dudas de contenido para revisar

Fuentes: `tools/uebungen/<tipo>.py` → `python tools/gen_uebungen.py` → `data/uebungen-<tipo>.json`.
Para cambiar un ítem, edita la fuente, regenera y ejecuta `python tools/validate.py`.

## Nota breve

| Tipo | ID | Ítems | Módulo | Se cuenta como acierto si… |
|---|---|---|---|---|
| 🌿 Natürlich? | nat-01… | 44 | js/exercises/natuerlich.js | eliges la versión natural |
| 🐞 Fehlersuche | feh-01… | 66 | js/exercises/fehler.js | aciertas la palabra **y** la corrección |
| 🔄 Umformen | umf-01… | 60 | js/exercises/umformen.js → schreiben.js | coincide con `aceptadas` (normalizado) o la marcas tú como correcta |
| ✂️ Kurz & klar | kur-01… | 51 (25 sin modal + 26 partir) | js/exercises/kurz.js → schreiben.js | igual que Umformen; si queda un modal o una sola frase, solo avisa |
| 📄 Texte mit Lücken | clo-01… | 17 (83 huecos) | js/exercises/cloze.js | aciertas todos los huecos del texto |
| 🎧 Diktat | dik-01… | 57 | js/exercises/diktat.js | ordenas las piezas exactamente como se oyó |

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

## Práctica extra de la Geschichte (ítems nuevos, pendientes de revisión)

83 ítems nuevos, añadidos al final de cada tipo sin tocar los anteriores: nat-41–44, feh-41–66, umf-41–60, kur-41–51,
clo-13–17 y dik-41–57. En kurz.py van en una lista aparte, `MEHR`; si se añadieran a OHNE, se renumerarían los
de TEILEN. El reparto por capítulo está en `data/praxis.json`, que genera `tools/gen_praxis.py`; validate.py lo comprueba.

| Capítulo | Reglas | Nuevos |
|---|---|---|
| 2 | k-adjektiv, k-deshalb-da | 3 (feh-41, umf-41, dik-41). No estaba en la lista del encargo: tras la norma de orden le quedaban 9 ítems |
| 3 | k-futur, k-obwohl | 6 (nat-41, feh-42, feh-43, umf-42, kur-41, dik-42) |
| 4 | k-genitiv, k-komparativ | 7 (feh-44, feh-45, umf-43, umf-44, kur-42, clo-13, dik-43) |
| 6 | k-plusquam, k-bevor-nachdem | 8 (feh-46, feh-47, umf-45, umf-46, kur-43, clo-14, dik-44, dik-45) |
| 9 | k-doppelkonj, k-waehrend-dank | 11 (feh-48–51, umf-47, umf-48, kur-44, kur-45, clo-15, dik-46, dik-47) |
| 10 | k-je-desto, k-partizip-adj | 10 (feh-52–55, umf-49–51, kur-46, dik-48, dik-49) |
| 15 | k-reflexiv (10), k-lassen (9) | 19 (nat-42, nat-43, feh-56–60, umf-52–55, kur-47–49, clo-16, dik-50–53) |
| 16 | k-passiv-modal (10), k-falls (9) | 19 (nat-44, feh-61–66, umf-56–60, kur-50, kur-51, clo-17, dik-54–57) |

**Orden de presentación (cómo lo aplica gen_praxis.py)**
- Para una regla g-… tomo el capítulo más temprano entre el que la nombra en `neu`/`wiederholung` y el de su
  k-… equivalente. Literalmente, g-komparativ sería del Kap. 11, g-relativ del 9 y g-konj2 del 11; con la regla
  literal, el Kap. 4 se quedaría sin sus ítems de g-komparativ. Por eso quedan en el 4, el 7 y el 8, donde se
  enseña su k-…
- g-nebensatz, g-ob y g-wennals no tienen k-… equivalente (salvo wennals → falls, del 16). Cuentan desde el
  Kap. 11, el primero que las nombra. Por eso muchos ítems con weil/dass/ob no salen en los capítulos 1–10.
- g-damit y g-tekamolo no aparecen en ningún capítulo: no restringen, pero tampoco ligan un ítem a un capítulo.
- Kap. 11 (15 ítems) y 12 (20): solo ítems cuyas reglas son todas de los capítulos 1–10, sin repetir entre ambos.

**Dudas de contenido**
- **nat-41** «Morgen Nachmittag werde ich den Lieferanten anrufen» como versión «calco»: es correcta y el Futur I
  se enseña en el Kap. 3. Aquí solo suena solemne para un plan; la explicación lo dice así.
- **nat-44** «für den Fall, dass …» es correcto pero formal; se presenta como la versión larga de falls.
- **feh-47** «Nachdem wir gegessen haben, gingen wir …» se oye al hablar; se marca como error según la regla del
  Kap. 6 (nachdem + Plusquamperfekt con principal en Präteritum).
- **feh-66** «Falls ich nach Hause komme, koche ich immer …»: con «immer» solo vale wenn (cada vez que).
- **clo-15**, hueco 2: «Trotz des neuen Systems gibt es weniger Stillstände» es gramatical, pero no tiene sentido;
  es un distractor de significado, como en clo-12.
- **umf-48** acepta el verbo en singular y en plural con weder … noch («hat»/«haben»).
- **umf-55** acepta «entdecken» además de «finden»; **umf-58** acepta «gleich» y «entdeckt».
- **kur-44** acepta el infinitivo de cartel: «Während der Besprechung bitte nicht telefonieren.»
- **kur-51** no acepta la forma con pregunta («Ruft der Lieferant an? Dann …»), igual que kur-29 tras tu corrección.
- **dik-54** «freigehalten werden» va junto (freihalten es separable).
