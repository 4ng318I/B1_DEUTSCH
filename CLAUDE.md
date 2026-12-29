# Satzbau B1 · Deutsch im Betrieb

PWA de repaso de alemán B1 para el trabajo (HTML, CSS y JS sin framework ni build; datos en `data/*.json`).
Publicada con GitHub Pages desde `main`: https://4ng318I.github.io/B1_DEUTSCH/. Gemelo de Satzbau B2
(repo `4ng318I/Deutsch_B2`): mismo código, otros datos, nombres y claves de almacenamiento.
Resumen para el proyecto de Claude: [docs/contexto-proyecto.md](docs/contexto-proyecto.md).

## Ahorro de tokens (obligatorio)
- Respuestas cortas, en español. Resumen final de 10 líneas como máximo: qué cambió, pruebas, commit.
- No leer enteros README.md ni ficheros grandes de data/: buscar con grep/rg y leer solo la sección que haga falta.
- Leer solo los ficheros que toca la tarea. Nada de exploraciones amplias del repositorio.
- No lanzar subagentes, análisis largos ni capturas de pantalla salvo que el usuario lo pida.
- Pruebas escalonadas: primero las del módulo tocado; la batería completa solo al final de un cambio grande.
- Si una tarea es ambigua o cara, preguntar UNA vez antes de empezar; si el usuario dijo «sin preguntar», decidir y documentar.
- No inventar datos ni cifras: si algo no se puede medir, decirlo. Las cifras actuales las da `python tools/validate.py`.
- Entre tareas distintas, el usuario hará /clear; no depender del historial de la conversación: el contexto está en este fichero.

## Ramas y publicación
- Una sola rama: `main` (remoto `origin`). Push a `main` = publicación en Pages (uno o dos minutos).
- Hook de pre-commit en `.githooks/` (`git config core.hooksPath .githooks`, una vez por clon): bloquea
  commits que cambian archivos servidos sin subir `VERSION`.
- Commits: un commit por bloque de trabajo, mensaje en alemán, terminado en la línea `Co-Authored-By`.

## Comandos (desde la raíz)
```
python -m http.server              # local → http://localhost:8000
python tools/validate.py           # todo el banco de datos + control de VERSION (debe dar OK)
python tools/check_version.py      # solo el control de VERSION respecto a origin/main
python tools/test_check_version.py # prueba del control de VERSION y del hook
python tools/e2e.py [carpeta]      # batería completa en Chromium (Playwright); con carpeta, guarda capturas
python tools/screenshots.py        # capturas de docs/img/
python tools/gen_geschichte.py [kapXX …]  # tools/geschichte/kapXX.py → data/geschichte-kapXX.json
python tools/gen_uebungen.py [tipo …]     # tools/uebungen/<tipo>.py → data/uebungen-<tipo>.json
python tools/gen_praxis.py         # data/praxis.json (Práctica extra por capítulo)
python tools/gespraeche.py         # data/gespraeche.json (Gespräche: 7 temas, 41 conversaciones)
python tools/gen_kasus.py          # tools/kasus/ → data/kasus.json
python tools/themen.py             # data/themen.json (Themen: vocabulario, gramática, huecos)
python tools/artikel.py            # data/artikel.json (Artikel: der/die/das; --regeln lista el consejo de cada palabra)
python tools/satzbau.py            # data/satzbau.json (papeles de las piezas, órdenes extra)
python tools/etiketten.py          # data/etiketten.json (caso × género × tipo de palabra)
python tools/make_icons.py         # icons/*.png desde icons/icon.svg
```

## Estructura
- `index.html`, `sw.js` (service worker, `VERSION`, `ASSETS`), `manifest.webmanifest`, `css/`, `icons/`.
- `js/`: `content.js` (carga de datos en paralelo, `NEUE_TYPEN`), `store.js` (progreso, `SCHEMA`, migraciones,
  `dauerhaft()`), `scheduler.js` (Leitner, `verfuegbar`), `bereich.js` (lo común de Themen, Gespräche y Artikel: leer/guardar,
  días, serie, `esText`), `kapitel.js`, `satzfehler.js`, `views/` (pantallas), `exercises/` (un tipo por archivo).
- Pantallas principales: `views/heute.js` (`#/`), `views/uebungen.js` (`#/uebungen`), `views/mehr.js` (`#/mehr`),
  `views/weiterlernen.js` (tarjetas de Geschichte, Kasus y Artikel).
- `data/`: frases por bloque (`saetze-<bloque>.json`), `index.json` (bloques y capítulos, `bereit`, `schwelle`),
  `geschichte-kap01…16.json`, `uebungen-<tipo>.json`, `praxis.json`, `kasus.json`, `satzbau.json`, `etiketten.json`,
  `gespraeche.json` (Gespräche)…
- `data/themen.json` (sección Themen), `data/artikel.json` (sección Artikel), `data/einbuergerung.json` y `data/ebt/` (catálogo BAMF, importado; no se genera).
- `tools/`: generadores y pruebas; fuentes en `tools/geschichte/` (kap01–16), `tools/uebungen/` (6 tipos), `tools/kasus/`.
- `docs/`: `geschichte-plan.md` (plan y dudas de la novela), `uebungstypen-dudas.md` (tipos nuevos y Práctica extra),
  `kasus-plan.md`, `gespraeche-dudas.md` (Gespräche), `img/`.

## Reglas vigentes
**Publicar**
- Cada push que cambie archivos servidos sube `const VERSION` en `sw.js` (hoy 38). Todo archivo de `js/`, `data/`,
  `css/` e `icons/` debe estar en `ASSETS`; validate.py lo comprueba.
- No se editan a mano los JSON generados: se cambia la fuente en `tools/` y se regenera.
- El service worker guarda en caché todo lo de `ASSETS` al instalarse y sirve siempre desde ahí (cache-first, sin
  refrescar por detrás): lo nuevo llega solo al instalarse la VERSION siguiente.

**IDs y contenido**
- Los IDs salen del orden en la fuente (`k01-07`, `kas1-07`, `nat-41`…): nunca reordenar; solo añadir al final.
  En `tools/uebungen/kurz.py` lo nuevo va en `MEHR` (si fuera a OHNE se renumerarían los TEILEN).
- No tocar capítulos publicados (`tools/geschichte/kapXX.py`, sus JSON e IDs) salvo petición expresa.
- La traducción `es` de cada ejercicio es única en todo el repo (gen_uebungen.py da error; los repetidos antiguos son aviso).
- Las opciones falsas deben ser agramaticales en la frase completa (si una da otra frase correcta, se cambia).
- Umformen y Kurz & klar: al menos 3 respuestas aceptadas, el modelo entre ellas, distintas tras `tools/uebnorm.py`
  (la misma normalización que `js/exercises/schreiben.js`); «sin modal» sin modal; «partir» en dos frases.
- Cloze: 40–70 palabras, 4–6 huecos, 3–4 opciones. Diktat: 4–7 piezas distintas.
- Todo Satzbau necesita sus papeles en `ROLLEN` de `tools/satzbau.py`; un Lückentext de regla de declinación
  necesita etiqueta en `tools/etiketten.py` o estar en `OHNE`.
- Las dudas de contenido se anotan en `docs/geschichte-plan.md` o `docs/uebungstypen-dudas.md`.

**Pantalla «Heute» y menú**
- `#/` es «☀️ Heute»: los cuatro pasos del día (repasar, Gespräche, Themen, «im echten Leben»), progreso, serie
  compartida y un botón grande que abre el primer paso pendiente. No bloquea nada; un paso sin contenido no cuenta.
- La elección de ejercicios vive en `#/uebungen` (`#/ueben` sigue siendo la ronda) y lo demás en `#/mehr`.
- Menú: ☀️ Heute · 🎯 Üben · 💬 Gespräche · 📖 Geschichte · ☰ Mehr; hasta 760 px barra fija abajo (se oculta
  durante una ronda), arriba a partir de ahí, y desde 1100 px también 🌍 Themen y 🔍 Kasus.
- Las salidas de una ronda se pasan como parámetro `zurueck` de `roundEnd()`; por defecto van a `#/uebungen`.

**Themen** (`tools/themen.py`)
- Personas y empresas siempre con nombres inventados. IDs según el orden: solo añadir al final.
- Los temas nuevos (golf, fútbol) llevan `gruppe` en cada palabra: ≥ 4 grupos, ≥ 40 palabras (≥ 5 por grupo),
  16 huecos y una regla de gramática que no repita las de los demás temas; validate.py lo comprueba.

**Artikel** (`tools/artikel.py`, `#/artikel`, comprobado por validate.py)
- Género de los sustantivos, no declinación (eso es Kasus). 701 palabras en 19 grupos y 14 reglas. IDs según el
  orden dentro del grupo: solo añadir al final de cada grupo. Ninguna palabra repetida entre grupos.
- Solo palabras con un único artículo usual en Alemania; las de dos artículos y dos significados van en `doppelt`.
  Masculinos débiles (der Name, der Löwe), nunca en grupos con frases. Cada frase debe valer para todo su grupo.
- Contrastado el 29-12-2026 con datos de Wiktionary: artículos y plurales con el paquete de PyPI `german-nouns`;
  traducciones con el de npm `@langle/de-es`. Lo que se añada se contrasta igual antes de publicar.
- El consejo de cada palabra (`r`, `basis`) se calcula por la terminación: tras añadir palabras, revisar `--regeln`.
- Acertar solo hace avanzar lo nuevo o vencido; fallar devuelve a la caja 0. No es un paso de Heute (tarjeta en
  «Weiterlernen»), pero cuenta para la serie compartida.

**Geschichte** (validate.py, solo capítulos con `bereit: true` en `index.json`)
- 3–4 escenas de 150–250 palabras, 5–8 ejercicios por escena, Abschluss de 5–16 (examen del Kap. 12: 20–32);
  media de 660–760 palabras por capítulo; 50–70 % de ejercicios nuevos; vocabulario 10–15; cada regla con
  ≥ 3 ejemplos literales del texto y ≥ 2 errores típicos.
- El capítulo siguiente se abre con un 70 % (`schwelle`). Kasus: nivel siguiente con un 80 % en una ronda.

**Práctica extra** (`tools/gen_praxis.py`, comprobada por validate.py)
- 12–20 ejercicios por capítulo, al menos 4 tipos; primero las reglas k-… propias, después su g-…, y repaso solo si faltan.
- Ningún ejercicio usa una regla de un capítulo posterior (regla g-…: el capítulo más temprano entre el que la
  nombra y el de su k-…). Kap. 11 (15) y 12 (20): solo reglas de los Kap. 1–10, sin repetir entre ellos.
- No cuenta para el 70 % ni cambia el estado del capítulo; sin voz alemana se quitan los Diktat.

**Gespräche** (`tools/gespraeche.py`, comprobado por validate.py)
- 7 temas, 41 conversaciones, 291 turnos míos. Los turnos van en `zuege` por tema: `[4, 5, 6, 8, 10]` en staat,
  politik, aktuell, alltag y kollegen; `[4, 5, 6, 8, 8, 10, 10, 12]` en golf y fussball. No reordenar: los IDs
  salen del orden (`staat-g1-t01`…).
- Cada turno mío: `es`, `modell`, `akzeptiert` (≥ 2, con el modelo, distintas tras `tools/uebnorm.py`),
  `luecken` (1–3 palabras del modelo, en su orden) y `hinweis`. La `es` no se repite en todo gespraeche.json.
- Cada turno del interlocutor lleva también `es` (obligatorio en validate.py): se ve en la fase 1 con el mismo
  interruptor que la mía, en las fases 2 y 3 tapada tras un toque, y en la fase 4 nunca.
- 5–8 `ausdruecke` por conversación, cada una literal en algún modelo. staat/politik/aktuell/golf/fussball
  reutilizan ≥ 4 palabras de `data/themen.json`; alltag/kollegen repiten ≥ 3 expresiones de conversaciones
  anteriores del tema (manda el sonido natural).
- Sin partidos ni políticos reales, sin noticias concretas ni datos legales; nadie me llama Herr ni Frau.
  En golf y fútbol, jugadores, clubes, entrenadores, campos, torneos y emisoras también son inventados.
- Fases: 80 % a la primera abre la siguiente; la conversación siguiente se abre al superar la fase 3 de la
  anterior («Trotzdem öffnen» la fuerza). Tras la fase 4: repasos a 1, 3, 7, 14 y 30 días; bajar del 80 % en un
  repaso devuelve a la fase 3. Las dudas de alemán van a `docs/gespraeche-dudas.md`.
- Solo cuentan como repaso la primera pasada de la fase 4 y los repasos cuya fecha ya llegó: repetir antes de
  tiempo o practicar lo que ya «sitzt» no cambia `wdh` ni `due` ni devuelve a la fase 3. La ronda de frases
  flojas no guarda estado propio, pero cuenta como día practicado.
- Cambiar un texto no borra el progreso: el progreso va por ID; las IDs que ya no existen se pasan por alto.

**Almacenamiento** (origen compartido `4ng318i.github.io` con otras apps de Pages)
- Claves de `localStorage` con prefijo `deutschb1:`; caché `deutschb1-vN`; el SW solo controla `/B1_DEUTSCH/`
  y solo borra sus cachés.
- Themen, Einbürgerungstest, Gespräche y Artikel guardan aparte (`deutschb1:themen`, `deutschb1:ebt`,
  `deutschb1:gespraeche`, `deutschb1:artikel`); `BEREICHE` en `js/store.js` los incluye en exportar, importar y borrar.
  Al importar, Gespräche se fusiona por el estado más avanzado (sitzt, repaso, fase) y la mejor cuota.
- `deutschb1:stimme-ok` («1») marca que el usuario confirmó oír el alemán aunque `getVoices()` no dé ninguna voz
  «de» (Android con SherpaTTS). Depende del dispositivo: va en `js/speech.js`, no en `S.settings` ni en el export.
- Progreso con esquema `SCHEMA = 2` en `js/store.js`; un cambio de formato exige migración en `MIGRATIONS`
  y un caso en `tools/e2e.py`.

## Pruebas
- Cambio pequeño: validate.py y la prueba del módulo tocado.
- Cambio grande o antes de publicar: validate.py, check_version.py y e2e.py completo. Los fallos se arreglan
  en su causa; no se desactivan pruebas.
