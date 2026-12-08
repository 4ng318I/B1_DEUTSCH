// Satzbau: Welche Regel verletzt eine falsche Reihenfolge?
// Grundlage sind die Rollen der Satzteile (data/satzbau.json, siehe tools/satzbau.py):
//   V Verb im Hauptsatz · W Fragewort · D Konnektor Position 1 · K Konnektor Position 0 ·
//   S Nebensatz-Einleitung · X Verb am Ende des Nebensatzes · C fester Satz · E zweiter Verbteil ·
//   Z zu + Infinitiv · N Vergleich (als/wie) · A freie Angabe · M sonstiges Satzglied
// Vorgehen: Für jede Gruppe von Rollen (Verb zuerst) wird geprüft, ob die Antwort richtig wäre,
// wenn man NUR die Teile dieser Gruppe anders stellt. Die erste Gruppe, bei der das klappt, ist der
// Fehler. Klappt es bei keiner, zählt der wichtigste Teil, der gegenüber der nächsten Lösung verrutscht ist.

const GRUPPEN = ['VWD', 'K', 'SXC', 'EZ', 'N', 'MA'];
const NEBENSATZ = ['g-relativ', 'k-relativ-dativ', 'g-ob', 'g-wennals', 'g-obwohl', 'k-obwohl', 'g-damit', 'k-temporal',
  'k-bevor-nachdem', 'k-waehrend-dank', 'k-deshalb-da', 'k-je-desto', 'g-nebensatz'];
const POS1 = ['g-konn1', 'k-deshalb-da', 'k-je-desto', 'g-obwohl'];
const PRONOMEN = /^(mir|mich|dir|dich|ihm|ihn|ihr|uns|euch|Ihnen|es|sich|ihnen)$/;

const wahl = (s, ids, sonst) => s.gram.find(g => ids.includes(g)) || sonst;
const ohne = (order, R, set) => order.filter(i => !set.includes(R[i])).join(',');

function lcsMenge(a, b) {
  // Teile, die in a und b in derselben Reihenfolge stehen (längste gemeinsame Teilfolge)
  const n = a.length, m = b.length, L = Array.from({ length: n + 1 }, () => new Array(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--)
    L[i][j] = a[i] === b[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const keep = new Set();
  for (let i = 0, j = 0; i < n && j < m;) {
    if (a[i] === b[j]) { keep.add(a[i]); i++; j++; } else if (L[i + 1][j] >= L[i][j + 1]) i++; else j++;
  }
  return keep;
}

// order: Indizes der Satzteile in der Reihenfolge der Antwort. Gibt { rolle, teil, regel, text } oder null.
export function diagnose(s, order) {
  const R = s.rollen;
  if (!R || R.length !== s.chunks.length) return null;
  // Vorbild sind nur die geschriebenen Formen (nicht s.gesprochen: „Bitte können Sie …“)
  const sols = [...s.loesungen, ...(s.weniger || [])].map(l => [...l].map(Number));
  let treffer = null;
  for (const g of GRUPPEN) {
    const set = [...g];
    if (!order.some(i => set.includes(R[i]))) continue;
    const mine = ohne(order, R, set);
    const sol = sols.find(l => ohne(l, R, set) === mine);
    if (sol) {
      const teil = order.find((c, k) => set.includes(R[c]) && sol[k] !== c);
      treffer = { sol, teil: teil ?? order.find(c => set.includes(R[c])) };
      break;
    }
  }
  if (!treffer) {
    // mehrere Fehler: nächste Lösung, verrutschte Teile, der wichtigste zählt
    let best = null;
    for (const sol of sols) {
      const keep = lcsMenge(order, sol);
      if (!best || keep.size > best.keep.size) best = { sol, keep };
    }
    const moved = order.filter(c => !best.keep.has(c));
    const rang = c => GRUPPEN.findIndex(g => g.includes(R[c]));
    const teil = moved.sort((a, b) => rang(a) - rang(b))[0] ?? order[0];
    treffer = { sol: best.sol, teil };
  }
  return erklaere(s, treffer.sol, treffer.teil);
}

function erklaere(s, sol, teil) {
  const R = s.rollen, rolle = R[teil], c = s.chunks[teil].replace(/,$/, '');
  const k = sol.indexOf(teil);
  const vor = k > 0 ? sol[k - 1] : null, vorRolle = vor == null ? null : R[vor];
  const vorText = vor == null ? '' : s.chunks[vor].replace(/,$/, '');
  if ('VWD'.includes(rolle)) {
    if (rolle === 'D') return { rolle, teil, regel: wahl(s, POS1, 'g-konn1'),
      text: `«${c}» ocupa la posición 1: el verbo conjugado va justo detrás y el sujeto después.` };
    if (rolle === 'W') return { rolle, teil, regel: 'g-verb2',
      text: `El interrogativo «${c}» va al principio y el verbo conjugado justo detrás.` };
    if (vorRolle === 'D') return { rolle, teil, regel: wahl(s, POS1, 'g-konn1'),
      text: `Después de «${vorText}» viene enseguida el verbo conjugado «${c}» y luego el sujeto.` };
    if (vorRolle === 'X' || vorRolle === 'C') return { rolle, teil, regel: 'g-verb2',
      text: `La primera parte («…${vorText}») ocupa la posición 1: después viene enseguida el verbo conjugado «${c}».` };
    if (vorRolle === 'W') return { rolle, teil, regel: 'g-verb2',
      text: `En la pregunta con «${vorText}», el verbo conjugado «${c}» va justo detrás del interrogativo.` };
    if (vorRolle === 'K') return { rolle, teil, regel: wahl(s, ['g-konn0', 'k-doppelkonj'], 'g-konn0'),
      text: `«${vorText}» no ocupa posición: detrás viene una frase normal con el verbo «${c}» en la posición 2.` };
    const v1 = k === 0 || (k === 1 && R[sol[0]] === 'A' && /^bitte$/i.test(s.chunks[sol[0]]));
    if (v1) return { rolle, teil, regel: 'g-verb2',
      text: s.ende === '?' ? `Pregunta de sí o no: el verbo conjugado «${c}» va en la posición 1.`
        : `Orden con «Sie»: el verbo «${c}» va en la posición 1 (bitte puede ir delante o detrás).` };
    return { rolle, teil, regel: 'g-verb2',
      text: `«${c}» es el verbo conjugado: va en la posición 2, detrás de un solo elemento.` };
  }
  if (rolle === 'K') return { rolle, teil, regel: wahl(s, ['g-konn0', 'k-doppelkonj'], 'g-konn0'),
    text: `«${c}» une las dos partes y no ocupa posición: va entre ellas.` };
  if (rolle === 'X') return { rolle, teil, regel: wahl(s, NEBENSATZ, 'g-nebensatz'),
    text: `En la subordinada, el verbo conjugado va al final: «… ${c}».` };
  if (rolle === 'S') return { rolle, teil, regel: wahl(s, NEBENSATZ, 'g-nebensatz'),
    text: `«${c}» abre la subordinada: va al principio de ella.` };
  if (rolle === 'C') return { rolle, teil, regel: wahl(s, NEBENSATZ, 'g-verb2'),
    text: `«${c}» es una parte fija de la frase: el orden de las dos partes no es correcto.` };
  if (rolle === 'E') return { rolle, teil, regel: 'g-klammer',
    text: `«${c}» es la segunda parte del verbo: va al final y cierra el «paréntesis» que abre el verbo conjugado.` };
  if (rolle === 'Z') return { rolle, teil, regel: wahl(s, ['g-zuinf', 'g-damit'], 'g-zuinf'),
    text: `«${c}» (zu + infinitivo) va al final.` };
  if (rolle === 'N') return { rolle, teil, regel: wahl(s, ['g-komparativ', 'k-komparativ'], 'g-komparativ'),
    text: `La comparación «${c}» va detrás de todo, al final de la frase.` };
  // Mittelfeld: Reihenfolge der Satzglieder
  if (s.warum) return { rolle, teil, regel: s.gram[0] || 'g-tekamolo', text: s.warum };
  const pron = s.chunks.filter((x, i) => 'MA'.includes(R[i]) && PRONOMEN.test(x));
  return { rolle, teil, regel: 'g-tekamolo',
    text: pron.length
      ? `Los pronombres (${pron.join(', ')}) van pronto, justo detrás del verbo y del sujeto; después tiempo, causa, modo y lugar.`
      : 'El orden en el centro de la frase no es el habitual: primero los pronombres, después tiempo – causa – modo – lugar.' };
}
