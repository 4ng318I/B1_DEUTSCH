// Natürlich oder Lehnübersetzung: zwei richtige Sätze; einer klingt deutsch, der andere wie aus dem Spanischen
// übersetzt (oder zu lang). Man wählt den natürlichen; danach erklärt der Hinweis, warum der andere nach Spanisch klingt.
import { h, shuffle, add } from '../dom.js';
import { speakBtn } from '../speech.js';

export function render(box, item, done) {
  const s = item.s;
  const fb = h('div', { class: 'fb' });
  const opts = h('div', { class: 'opts nat' });
  let locked = false;
  for (const [text, nat] of shuffle([[s.natuerlich, true], [s.calco, false]])) {
    const b = h('button', { class: 'btn', 'data-nat': nat ? '1' : null, onclick: () => {
      if (locked) return;
      locked = true;
      for (const x of opts.children) {
        x.disabled = true;
        if (x.dataset.nat) x.classList.add('right');
      }
      if (!nat) b.classList.add('wrong');
      add(fb,
        h('div', { class: 'verdict ' + (nat ? 'ok' : 'bad') }, nat ? 'Richtig – so klingt es natürlich.' : 'Korrekt, aber es klingt nach Spanisch.'),
        h('div', { class: 'sol' }, speakBtn(s.natuerlich), h('strong', {}, s.natuerlich)),
        h('div', { class: 'small' }, '💡 ', s.warum));
      done(nat, text);
    } }, text);
    add(opts, b);
  }
  add(box, opts, fb);
}
