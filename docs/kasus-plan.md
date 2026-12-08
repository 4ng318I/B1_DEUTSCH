# 🔍 Kasus-Training: plan y notas

Módulo aparte de la historia para practicar Nominativ, Akkusativ y Dativ.
Fuentes en `tools/kasus/`; `python tools/gen_kasus.py` genera `data/kasus.json`.

## Niveles

| Nivel | Tema | Estado |
|---|---|---|
| 1 👤 | Nominativ o Akkusativ: der/den, ein/einen; sein → N, es gibt → A; fragen/anrufen/besuchen/bitten + A | ✅ 40 ejercicios |
| 2 🎁 | Dativ: la persona que recibe (geben, zeigen, schicken, erklären…); verbos con Dativ (helfen, danken, gefallen, gehören, passen, schmecken, fehlen, wehtun…); Dativ plural -n | ✅ 43 ejercicios |
| 3 🧭 | Preposiciones fijas: durch, für, gegen, ohne, um (A) · aus, bei, mit, nach, seit, von, zu (D); contracciones | pendiente |
| 4 📦 | Wechselpräpositionen: wo? → D, wohin? → A; liegen/legen, stehen/stellen, hängen | pendiente |
| 5 🔑 | Posesivos y kein | pendiente |
| 6 🗣️ | Pronombres personales: ihn/ihm, sie/ihr… | pendiente |
| 7 ✉️ | Todo mezclado: emails y conversaciones con huecos | pendiente |

Cada nivel se abre con un 80 % en una ronda de 10 ejercicios del nivel anterior.

**Prueba de diagnóstico (15 preguntas):** se hará cuando estén los 7 niveles, porque tiene que poder
recomendar cualquier nivel y abrir hasta él. Con solo dos niveles no tiene sentido.

## Ejercicio detective

- Paso 1: tres opciones, una por caso, cada una con su motivo. Las falsas son las confusiones típicas
  («helfen lleva Akkusativ: es el objeto directo», «fragen lleva Dativ, como «le» en español»,
  «es gibt: es el sujeto»).
- Paso 2: cuatro formas (der/den/dem/die, ein/einen/einem/eine, mir/mich/ich/dir…).
- Cuenta como acierto solo si los dos pasos están bien. La respuesta dice qué paso falló.

## Etiquetas para Fortschritt

Cada ejercicio lleva `tags`: caso (N/A/D), género (m/f/n/pl; en pronombres de 1.ª y 2.ª persona y
Sie no hay) y tipo de palabra (`best` der/die/das, `unbest` ein, `kein`, `poss` posesivo, `pron`
pronombre; los pronombres llevan además la persona). En los huecos se calculan solos y el generador
comprueba que forma, caso y género casen con la tabla de declinación; si no casan, no genera nada.
Los Satzbau llevan una etiqueta por cada grupo con caso.

Los Lückentexte de declinación de Üben y Geschichte llevan las mismas etiquetas (con Genitiv y
además `rel`, `adj` y `nomen`) desde `tools/etiketten.py` → `data/etiketten.json`. Fortschritt las
usa para la tabla caso × género y el análisis por tipo de palabra.

## Frases dudosas (revisadas: se quedan todas)

| ID | Frase | Duda |
|---|---|---|
| kas1-08 | Frag doch den Meister! | «Meister» como encargado o jefe de taller; en algunas empresas se dice «Vorarbeiter». |
| kas1-17 | Am Samstag gewinnt der BVB bestimmt. | «der BVB» es masculino (der Ballspielverein); hablando se dice a menudo solo «Dortmund». |
| kas1-22 | Wer hat den Schaltschrank offen gelassen? | Se escribe «offen gelassen» o «offengelassen»; las dos formas valen. |
| kas2-19 | Wie geht es dem Opa? | Natural en familia («Wie geht's dem Opa?»); con desconocidos sería «Ihrem Großvater». |
| kas2-21 | Geben Sie bitte der Arzthelferin Ihre Versichertenkarte. | El nombre oficial es «Medizinische Fachangestellte»; «Arzthelferin» es lo que se oye en la consulta. |
| kas2-17 | Es fehlt ein Ersatzteil. | Correcta. Lo dudoso es la explicación: «es» solo ocupa la posición 1 y el sujeto es «ein Ersatzteil». |
| kas2-18 | Meine Familie fehlt mir sehr. | Correcta, pero «Ich vermisse meine Familie» es más frecuente. Se eligió fehlen por el Dativ. |
| kas2-23 | Das Ergebnis gefällt den Fans nicht. | Plural en -s sin -n en Dativ; correcta, pero puede despistar al lado de la regla del -n. |
| kas2-27 | Ich glaube dir kein Wort! | Coloquial y frecuente; «kein Wort» es Akkusativ (la cosa) y «dir» Dativ (la persona). |
| kas2-42 | Satzbau: Ich zeige es Ihnen morgen. | Solo se aceptan «Ich zeige es Ihnen morgen» y «Morgen zeige ich es Ihnen». Si fallas, explica la regla: con dos pronombres, primero el Akkusativ (es) y después el Dativ (Ihnen). |
| kas2-43 | Satzbau: Der Chef erklärt dem Azubi den Schaltplan. | No se acepta «… den Schaltplan dem Azubi» (posible con énfasis, pero no es el orden neutro). |

## Cambios en la gramática general (fase 1)

- **g-verb2** ahora se llama «Verbposition: 1 oder 2». Posición 2 en declarativas y W-Fragen;
  posición 1 en Ja/Nein-Fragen e imperativo. Se ha quitado el falso «siempre en posición 2».
  37 ejercicios de preguntas de sí/no e imperativos de los bloques y uno de la historia (k07-01)
  enlazan ahora con esta regla.
- **g-tekamolo:** «nunca suena mal» → «casi siempre suena natural».
- **Kap. 1, Perfekt:** «El participio va siempre al final de la frase» → «En la oración principal el
  participio va al final (en una subordinada, detrás aún va el auxiliar)».
- Revisados y correctos tal como están: g-ob («nunca con wenn»), «mit/von/bei… siempre Dativ»,
  «für siempre Akkusativ», Genitiv del adjetivo «siempre -en» y mehr/weniger «nunca se declinan».
  Los «casi siempre» de las terminaciones del adjetivo, el Futur y la pasiva ya están matizados.
