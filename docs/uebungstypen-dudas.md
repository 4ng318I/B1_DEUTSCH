# Nuevos tipos de ejercicio: dudas de contenido para revisar

Fuentes: `tools/uebungen/<tipo>.py` → `python tools/gen_uebungen.py` → `data/uebungen-<tipo>.json`.
Para cambiar un ítem, edita la fuente, regenera y ejecuta `python tools/validate.py`.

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

## Repetidos antiguos (no tocados)

En los JSON existentes, que no se tocan, hay dos traducciones repetidas. `validate.py` lo avisa como advertencia,
no como error:

- abt-07 / kas2-02: «¿Me puedes ayudar un momento?»
- dl-32 / kas2-35 / k07-16: «Le agradezco su ayuda.»
