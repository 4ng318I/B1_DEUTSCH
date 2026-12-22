// Fehler finden in zwei Schritten:
//   1. das falsche Wort antippen (die Fehlerstelle s.stelle kann aus mehreren Wörtern bestehen)
//   2. die Korrektur aus vier Optionen wählen
// Richtig ist die Aufgabe nur, wenn beide Schritte stimmen. Danach: Erklärung und die Regel (ruleBox in session.js).
import { h, shuffle, add } from '../dom.js';
import { speakBtn } from '../speech.js';

// Fundstelle als ganze Wörter (wie in tools/gen_uebungen.py)
export function stelleIn(satz, stelle) {
  const esc = stelle.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const m = new RegExp('(?<![\\p{L}\\p{N}])' + esc + '(?![\\p{L}\\p{N}])', 'u').exec(satz);
  return m ? m.index : -1;
}

export function render(box, item, done) {
  const s = item.s;
  const a = stelleIn(s.satz, s.stelle), b = a + s.stelle.length;
  const tokens = [];
  for (const m of s.satz.matchAll(/\S+/g)) tokens.push({ t: m[0], a: m.index, b: m.index + m[0].length });
  const imFehler = tk => tk.a < b && tk.b > a;

  const satz = h('p', { class: 'satz woerter' });
  const note1 = h('div', { class: 'small step-note' });
  const opts = h('div', { class: 'opts' });
  const step2 = h('div', { class: 'step', hidden: true }, h('div', { class: 'step-h' }, '2️⃣ Wie heißt es richtig?'), opts);
  const fb = h('div', { class: 'fb' });
  let ok1 = null, getippt = '', locked = false;

  tokens.forEach(tk => {
    add(satz, h('button', { class: 'wort', 'data-fehler': imFehler(tk) ? '1' : null, onclick: e => {
      if (ok1 !== null) return;
      ok1 = imFehler(tk);
      getippt = tk.t;
      for (const x of satz.children) {
        x.disabled = true;
        if (x.dataset.fehler) x.classList.add('stelle');
      }
      if (!ok1) e.currentTarget.classList.add('wrong');
      note1.textContent = ok1 ? 'Richtig erkannt.' : `Der Fehler steckt in „${s.stelle}“.`;
      note1.className = 'small step-note ' + (ok1 ? 'ok' : 'bad');
      step2.hidden = false;
      opts.querySelector('button').focus({ preventScroll: true });
    } }, tk.t), ' ');
  });

  for (const o of shuffle([s.richtig, ...s.falsch])) {
    const btn = h('button', { class: 'btn', onclick: () => {
      if (locked || ok1 === null) return;
      locked = true;
      const ok2 = o === s.richtig;
      for (const x of opts.children) {
        x.disabled = true;
        if (x.textContent === s.richtig) x.classList.add('right');
      }
      if (!ok2) btn.classList.add('wrong');
      const verdict = ok1 && ok2 ? 'Richtig – Fehler gefunden und korrigiert.'
        : !ok1 && ok2 ? `Fehler in Schritt 1: Falsch war „${s.stelle}“. Die Korrektur hast du richtig gewählt.`
        : ok1 ? `Schritt 1 richtig, Fehler in Schritt 2: Richtig ist „${s.richtig}“.`
        : `Fehler in Schritt 1 und 2: „${s.stelle}“ → „${s.richtig}“.`;
      add(fb,
        h('div', { class: 'verdict ' + (ok1 && ok2 ? 'ok' : 'bad') }, verdict),
        h('div', { class: 'sol' }, speakBtn(s.korrekt), h('span', {}, s.korrekt)),
        h('div', { class: 'small' }, '💡 ', s.warum));
      done(ok1 && ok2, `${getippt} → ${o}`);
    } }, o);
    add(opts, btn);
  }

  add(box,
    h('div', { class: 'step' }, h('div', { class: 'step-h' }, '1️⃣ Tippe auf das falsche Wort.'), satz, note1),
    step2, fb);
}
