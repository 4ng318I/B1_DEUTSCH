// Detektiv in zwei Schritten (Kasus-Training):
//   1. Welcher Fall – und warum? (je Fall eine Option mit Begründung)
//   2. Welche Form passt? (Artikel / Pronomen / Endung)
// Richtig ist die Aufgabe nur, wenn beide Schritte stimmen. Die Rückmeldung sagt, in welchem Schritt der Fehler lag.
import { h, shuffle, add, cap } from '../dom.js';
import { speakBtn } from '../speech.js';

export const FALL = { N: 'Nominativ', A: 'Akkusativ', D: 'Dativ' };
export const fallChip = f => h('span', { class: 'fall ' + f }, FALL[f]);

export function render(box, item, done) {
  const s = item.s, d = s.detektiv;
  const first = d.i === 0;
  const f = x => (first ? cap(x) : x);
  const words = s.chunks[d.i].split(' ');
  const before = s.chunks.slice(0, d.i).join(' ');
  const tail = words[0].slice(d.wort.length); // Satzzeichen direkt hinter dem Lückenwort
  const rest = [...words.slice(1), ...s.chunks.slice(d.i + 1)].join(' ');
  const after = tail + (rest ? ' ' + rest : '') + (s.ende || '.');
  const gap = h('span', { class: 'gap' }, ' ');
  const satz = h('p', { class: 'satz' }, cap(before), before ? ' ' : '', gap, after);

  const opts1 = h('div', { class: 'opts grund' });
  const opts2 = h('div', { class: 'opts' });
  const note1 = h('div', { class: 'small step-note' });
  const step2 = h('div', { class: 'step', hidden: true },
    h('div', { class: 'step-h' }, '2️⃣ Welche Form passt?'), opts2);
  const fb = h('div', { class: 'fb' });
  let ok1 = null, fall1 = null, locked2 = false;

  for (const [fall, grund, richtig] of shuffle([[d.fall, d.grund, true], ...d.fallen.map(([a, b]) => [a, b, false])])) {
    const b = h('button', { class: 'btn', 'data-fall': fall, onclick: () => {
      if (ok1 !== null) return;
      ok1 = richtig;
      fall1 = fall;
      for (const x of opts1.children) {
        x.disabled = true;
        if (x.dataset.ok) x.classList.add('right');
      }
      if (!richtig) b.classList.add('wrong');
      note1.textContent = richtig ? 'Richtig erkannt.' : `Richtig ist: ${FALL[d.fall]} – ${d.grund}.`;
      note1.className = 'small step-note ' + (richtig ? 'ok' : 'bad');
      step2.hidden = false;
      opts2.querySelector('button').focus({ preventScroll: true });
    } }, fallChip(fall), ' ', h('span', { class: 'grund-text' }, grund));
    if (richtig) b.dataset.ok = '1';
    add(opts1, b);
  }

  const right = f(d.wort);
  for (const o of shuffle([right, ...d.falsch.map(f)])) {
    const b = h('button', { class: 'btn', onclick: () => {
      if (locked2 || ok1 === null) return;
      locked2 = true;
      const ok2 = o === right;
      gap.textContent = right;
      gap.classList.add(ok1 && ok2 ? 'ok' : 'bad');
      for (const x of opts2.children) {
        x.disabled = true;
        if (x.textContent === right) x.classList.add('right');
      }
      if (!ok2) b.classList.add('wrong');
      const fall = `${FALL[d.fall]} (${d.grund})`;
      const verdict = ok1 && ok2 ? 'Richtig – Fall und Form stimmen.'
        : !ok1 && ok2 ? `Fehler in Schritt 1: Der Fall ist ${fall}. Die Form „${right}“ hast du richtig gewählt.`
        : ok1 ? `Schritt 1 richtig, Fehler in Schritt 2: Im ${FALL[d.fall]} heißt es hier „${right}“.`
        : `Fehler in Schritt 1 und 2: ${fall} → „${right}“.`;
      add(fb,
        h('div', { class: 'verdict ' + (ok1 && ok2 ? 'ok' : 'bad') }, verdict),
        h('div', { class: 'sol' }, speakBtn(s.de), d.warum ? h('span', { class: 'small' }, d.warum) : null));
      done(ok1 && ok2, `${FALL[fall1]} · ${o}`);
    } }, o);
    add(opts2, b);
  }

  add(box, satz,
    h('div', { class: 'step' }, h('div', { class: 'step-h' }, '1️⃣ Welcher Fall – und warum?'), opts1, note1),
    step2, fb);
}
