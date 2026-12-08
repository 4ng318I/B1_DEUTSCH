// Satzbau: Satzteile antippen und in die richtige Reihenfolge bringen.
// Akzeptiert wird JEDE Reihenfolge aus s.loesungen, nicht nur die erste. Reihenfolgen aus s.weniger
// sind richtig, aber weniger üblich: Sie zählen als richtig, mit Hinweis auf die natürlichere.
// Reihenfolgen aus s.gesprochen (z. B. „Bitte können Sie …?“) sind gesprochen richtig: Hinweis auf die
// geschriebene Form mit Komma und auf die übliche Form.
// Bei einem Fehler nennt die Rückmeldung die verletzte Regel (js/satzfehler.js).
import { h, shuffle, cap, add, put } from '../dom.js';
import { satzText, gramById } from '../content.js';
import { speakBtn } from '../speech.js';
import { diagnose } from '../satzfehler.js';

export function render(box, item, done) {
  const s = item.s;
  const sols = s.loesungen.map(l => [...l].map(d => s.chunks[+d]));
  const solKeys = new Set(sols.map(a => a.join('|')));
  const keysOf = list => new Set((list || []).map(l => [...l].map(d => s.chunks[+d]).join('|')));
  const wenigerKeys = keysOf(s.weniger), gesprochenKeys = keysOf(s.gesprochen);
  let pool, tries = 0;
  do { pool = shuffle(s.chunks); } while (s.chunks.length > 1 && (solKeys.has(pool.join('|')) || wenigerKeys.has(pool.join('|')) || gesprochenKeys.has(pool.join('|'))) && ++tries < 20);
  let ans = [], locked = false;

  const line = h('div', { class: 'answer', 'aria-label': 'Dein Satz' });
  const bank = h('div', { class: 'bank' });
  const fb = h('div', { class: 'fb' });
  const check = h('button', { class: 'btn primary', disabled: true, onclick: verify }, 'Prüfen');

  function draw() {
    put(line, ...ans.map((c, k) =>
      h('button', { class: 'chunk', onclick: () => { if (locked) return; ans.splice(k, 1); pool.push(c); draw(); } }, k === 0 ? cap(c) : c)));
    if (!ans.length) add(line, h('span', { class: 'ph' }, 'Satzteile antippen …'));
    else if (!pool.length) add(line, h('span', { class: 'ende' }, s.ende || '.'));
    put(bank, ...pool.map((c, k) =>
      h('button', { class: 'chunk', onclick: () => { if (locked) return; pool.splice(k, 1); ans.push(c); draw(); } }, c)));
    check.disabled = pool.length > 0;
  }

  function verify() {
    locked = true;
    check.remove();
    const mine = ans.join('|');
    const weniger = wenigerKeys.has(mine), gesprochen = gesprochenKeys.has(mine);
    const ok = solKeys.has(mine) || weniger || gesprochen;
    line.classList.add(ok ? 'ok' : 'bad');
    const others = s.loesungen.filter(l => [...l].map(d => s.chunks[+d]).join('|') !== mine);
    let fehler = null;
    if (gesprochen) {
      const best = s.loesungen[0];
      const komma = cap(ans[0]) + ', ' + ans.slice(1).join(' ') + (s.ende || '.');
      add(fb, h('div', { class: 'verdict ok weniger' }, '✓ Correcto al hablar. Por escrito: ',
          h('strong', {}, komma), ' / ', h('strong', {}, satzText(s, best))),
        h('div', { class: 'sol' }, speakBtn(satzText(s, best)),
          h('span', { class: 'muted small' }, 'Sin coma, «bitte» delante de la pregunta solo se usa hablando.')));
      others.shift();
    } else if (weniger) {
      const best = s.loesungen[0];
      add(fb, h('div', { class: 'verdict ok weniger' }, '✓ Correcto. Más natural: ', h('strong', {}, satzText(s, best))),
        h('div', { class: 'sol' }, speakBtn(satzText(s, best)), h('span', { class: 'muted small' }, 'Las dos formas son correctas; esta es la más habitual.')));
      others.shift();
    } else if (!ok) {
      add(fb, h('div', { class: 'verdict bad' }, 'Nicht ganz.'));
      const first = others.shift();
      add(fb, h('div', { class: 'sol' }, speakBtn(satzText(s, first)), h('span', {}, satzText(s, first))));
      const idx = [], frei = s.chunks.map((c, i) => i);
      for (const c of ans) { const k = frei.findIndex(i => s.chunks[i] === c); idx.push(frei.splice(k, 1)[0]); }
      fehler = diagnose(s, idx);
      if (fehler) {
        const g = gramById(fehler.regel);
        add(fb, h('div', { class: 'fehlerart' }, h('div', {}, '💡 ', fehler.text),
          g ? h('div', { class: 'muted small' }, 'Regel: ', g.titel) : null));
      } else if (s.warum) add(fb, h('div', { class: 'small' }, '💡 ', s.warum));
    } else {
      add(fb, h('div', { class: 'verdict ok' }, 'Richtig.'),
        h('div', { class: 'sol' }, speakBtn(satzText(s, s.loesungen.find(l => !others.includes(l))))));
    }
    if (others.length) {
      add(fb, h('div', { class: 'muted small' }, 'Auch möglich:'),
        others.map(l => h('div', { class: 'small' }, satzText(s, l))));
    }
    done(ok, cap(ans.join(' ')) + (s.ende || '.'), fehler ? { regel: fehler.regel } : { weniger, gesprochen });
  }

  add(box, line, bank, check, fb);
  draw();
}
