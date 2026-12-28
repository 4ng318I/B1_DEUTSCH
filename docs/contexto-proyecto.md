# Contexto del proyecto: Satzbau B1 · Deutsch im Betrieb

Resumen para el proyecto de Claude (28-12-2026). Las reglas de trabajo completas están en [CLAUDE.md](../CLAUDE.md).

## Qué hace
- App web instalable (PWA) para repasar alemán B1 del trabajo: construir frases, conectores, huecos, llamadas
  con otros departamentos y proveedores, gramática y vocabulario. Funciona sin conexión y sin cuenta.
- Abrir: https://4ng318I.github.io/B1_DEUTSCH/ · Repo: `4ng318I/B1_DEUTSCH`.
- HTML, CSS y JavaScript sin framework ni build. Datos en `data/*.json`, generados desde `tools/`.

## Estado actual (VERSION 35 en `sw.js`)
- Üben: 243 frases en 6 bloques (telefon, anfrage, termin, email, abteilung, dienstleister) → 235 Satzbau,
  77 conectores, 136 Lückentext.
- Seis tipos nuevos: 44 Natürlich?, 66 Fehlersuche, 60 Umformen, 51 Kurz & klar, 17 textos con huecos, 57 Diktat.
- Geschichte «Ein Jahr bei Brenner Technik»: 16 de 16 capítulos, 11 490 palabras. Cada capítulo tiene un
  botón opcional «💪 Práctica extra» con 12–20 ejercicios de los tipos nuevos (255 en total).
- Kasus: 2 de 7 niveles, 83 ejercicios. Satzbau: 347 tareas con papeles de las piezas.
- Themen (`#/themen`): 3 temas fuera del trabajo (Staatsbürgerschaft, Politik, Aktuelles), 36 palabras, 24 huecos,
  3 notas de gramática y ronda diaria de 10 con repaso espaciado. Fortschritt todavía no los incluye.
- Einbürgerungstest (`#/einbuergerung`): 460 preguntas del BAMF (07.05.2025), 55 imágenes, Probetest de 33.
- Gespräche (`#/gespraeche`): 5 temas × 5 conversaciones (25) con 165 turnos míos, 180 del interlocutor y 170 expresiones, en cuatro
  fases (Lesen, Lücken, Auswendig, Automatisch) con repaso a 1/3/7/14/30 días y «Heute im echten Leben».
  Los 180 turnos del interlocutor llevan traducción: visible en la fase 1, tapada tras un toque en las
  fases 2 y 3, nunca en la 4.
  Aparte de Anrufe. Fuente `tools/gespraeche.py`, dudas en `docs/gespraeche-dudas.md`.
- 200 palabras de vocabulario, 100 Redemittel, 20 reglas de gramática, 8 llamadas (47 turnos propios).
- Pendiente de revisión por el usuario: Kap. 13–16, los tipos nuevos, la Práctica extra y los Gespräche (dudas en `docs/`).

## Reglas y decisiones vigentes
- Publicar = push a `main`, con `VERSION` +1 en `sw.js` si cambian archivos servidos; todos en `ASSETS`.
- IDs según el orden de la fuente: nunca se reordena, solo se añade al final.
- No se tocan capítulos publicados salvo petición expresa.
- La traducción española de cada ejercicio es única en todo el repo.
- Las opciones falsas tienen que ser agramaticales en la frase completa.
- Respuestas libres (Umformen, Kurz & klar): al menos 3 aceptadas. «Mi respuesta también es correcta» cuenta
  como acierto y se guarda.
- Geschichte: 3–4 escenas de 150–250 palabras; 5–8 ejercicios por escena; media de 660–760 palabras por
  capítulo; 50–70 % de ejercicios nuevos; se pasa con un 70 %.
- Themen: personas y empresas siempre con nombres inventados; sin datos personales del usuario.
- Kasus: se pasa de nivel con un 80 %.
- Práctica extra: 12–20 ejercicios y al menos 4 tipos por capítulo. Nunca usa una regla de un capítulo posterior.
  No cuenta para el 70 %. Kap. 11 y 12 repasan solo los Kap. 1–10.
- Sin voz alemana en el dispositivo, el Diktat se oculta en toda la app.
- Comprobaciones: `tools/validate.py` (datos y VERSION); `tools/e2e.py` (Playwright, también vistas de
  tablet de 1280×800 y 800×1280).

## Ramas y rutas
- Rama única `main`; hook de pre-commit en `.githooks/` (control de VERSION).
- Fuentes: `tools/geschichte/kapXX.py`, `tools/uebungen/<tipo>.py`, `tools/kasus/`, `tools/satzbau.py`,
  `tools/etiketten.py`, `tools/themen.py`.
- Datos generados: `data/geschichte-kapXX.json`, `data/uebungen-<tipo>.json`, `data/praxis.json`, `data/kasus.json`.
- Documentación: `README.md` (uso y desarrollo), `docs/geschichte-plan.md`, `docs/uebungstypen-dudas.md`,
  `docs/kasus-plan.md`.

## Relación con otros proyectos
- Gemelo de **Satzbau B2** (`4ng318I/Deutsch_B2`): mismo código, contenido B2. Los progresos no se mezclan:
  B1 usa `deutschb1:` y B2 `deutschb2:`.
- Todas las apps de GitHub Pages de la cuenta comparten el origen `4ng318i.github.io`. B1 solo usa sus claves
  y su caché (`deutschb1-vN`), y el e2e comprueba que no toca los datos de otras apps.
