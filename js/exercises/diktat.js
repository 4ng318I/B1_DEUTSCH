// Diktat: Das Gerät liest einen Satz vor; man bringt die Satzteile in genau diese Reihenfolge.
// „Wiederholen“ liest noch einmal, „Langsamer“ liest langsam. Ohne deutsche Stimme ist der Typ ausgeblendet
// (scheduler.verfuegbar, Start, Runde).
import { h, shuffle, cap, add, put } from '../dom.js';
import { satzText } from '../content.js';
import { speak, speakBtn } from '../speech.js';

export const LANGSAM = 0.6;

export function render(box, item, done) {
  const s = item.s;
  const text = satzText(s);
  const richtig = s.chunks.join('|');
  let pool, tries = 0;
  do { pool = shuffle(s.chunks); } while (pool.join('|') === richtig && ++tries < 20);
  let ans = [], locked = false;

  const line = h('div', { class: 'answer', 'aria-label': 'Dein Satz' });
  const bank = h('div', { class: 'bank' });
  const fb = h('div', { class: 'fb' });
  const check = h('button', { class: 'btn primary', disabled: true, onclick: verify }, 'Prüfen');

  function draw() {
    put(line, ...ans.map((c, k) =>
      h('button', { class: 'chunk', onclick: () => { if (locked) return; ans.splice(k, 1); pool.push(c); draw(); } }, k === 0 ? cap(c) : c)));
    if (!ans.length) add(line, h('span', { class: 'ph' }, 'Hör zu und tippe die Satzteile an …'));
    else if (!pool.length) add(line, h('span', { class: 'ende' }, s.ende || '.'));
    put(bank, ...pool.map((c, k) =>
      h('button', { class: 'chunk', onclick: () => { if (locked) return; pool.splice(k, 1); ans.push(c); draw(); } }, c)));
    check.disabled = pool.length > 0;
  }

  function verify() {
    locked = true;
    check.remove();
    const ok = ans.join('|') === richtig;
    line.classList.add(ok ? 'ok' : 'bad');
    add(fb, h('div', { class: 'verdict ' + (ok ? 'ok' : 'bad') }, ok ? 'Richtig gehört.' : 'Nicht ganz. Gesagt wurde:'),
      h('div', { class: 'sol' }, speakBtn(text), h('strong', {}, text)));
    done(ok, cap(ans.join(' ')) + (s.ende || '.'));
  }

  add(box,
    h('div', { class: 'row hoeren' },
      h('button', { class: 'btn', onclick: () => speak(text) }, '🔊 Wiederholen'),
      h('button', { class: 'btn', onclick: () => speak(text, LANGSAM) }, '🐢 Langsamer')),
    line, bank, h('div', { class: 'row' }, check), fb);
  draw();
  setTimeout(() => { if (box.isConnected) speak(text); }, 300);
}
