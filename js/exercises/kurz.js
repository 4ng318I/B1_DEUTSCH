// Kurz & klar: (1) ohne Modalverb sagen oder (2) einen langen Satz in zwei kurze teilen. Freie Eingabe.
// Steht noch ein konjugiertes Modalverb da (bzw. nur ein Satz), gibt es einen Hinweis statt einer Wertung.
import { render as schreiben, modalIn, saetze } from './schreiben.js';

export function render(box, item, done) {
  const warnung = item.s.modo === 'ohne'
    ? t => { const m = modalIn(t); return m ? `Tu frase todavía tiene un verbo modal («${m}»). Dilo sin él.` : null; }
    : t => (saetze(t) < 2 ? 'Escribe dos frases, cada una con su punto.' : null);
  schreiben(box, item, done, warnung);
}
