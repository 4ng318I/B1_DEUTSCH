// Text mit Lücken: ein kurzer Text (40–70 Wörter) mit 4–6 Lücken, je 3–4 Optionen zur Auswahl.
// Gewertet wird erst am Ende des Absatzes: richtige Lücken grün, falsche rot mit der Lösung und einem Hinweis.
// Die Aufgabe zählt als richtig, wenn alle Lücken stimmen.
import { h, shuffle, add } from '../dom.js';
import { speakBtn } from '../speech.js';

export function render(box, item, done) {
  const s = item.s;
  const satz = h('p', { class: 'satz cloze', lang: 'de' });
  const sels = [];
  const teile = s.text.split(/\{(\d+)\}/);
  teile.forEach((t, i) => {
    if (i % 2 === 0) { if (t) add(satz, t); return; }
    const l = s.luecken[+t];
    const sel = h('select', { 'aria-label': `Lücke ${+t + 1}`, onchange: () => { pruef.disabled = sels.some(x => !x.value); } },
      h('option', { value: '', selected: true, disabled: true }, '…'),
      shuffle([l.wort, ...l.falsch]).map(o => h('option', { value: o }, o)));
    sels[+t] = sel;
    add(satz, h('span', { class: 'gap' }, sel));
  });
  const fb = h('div', { class: 'fb' });

  const pruef = h('button', { class: 'btn primary', disabled: true, onclick: () => {
    if (sels.some(x => !x.value)) return;
    pruef.hidden = true;
    const falsch = [];
    sels.forEach((sel, i) => {
      const l = s.luecken[i], ok = sel.value === l.wort;
      const gap = sel.parentElement;
      gap.classList.add(ok ? 'ok' : 'bad');
      gap.replaceChildren(...(ok ? [l.wort] : [h('span', { class: 'war' }, sel.value), l.wort]));
      if (!ok) falsch.push({ i, war: sel.value, l });
    });
    const n = s.luecken.length, alle = !falsch.length;
    add(fb,
      h('div', { class: 'verdict ' + (alle ? 'ok' : 'bad') }, alle ? `Richtig – alle ${n} Lücken.` : `${n - falsch.length} von ${n} Lücken richtig.`),
      falsch.length ? h('ul', { class: 'hinweise small' }, falsch.map(f => h('li', {}, `${f.i + 1}. „${f.l.wort}“ (nicht „${f.war}“): `, f.l.hinweis))) : null,
      h('div', { class: 'sol' }, speakBtn(s.voll), h('span', { class: 'small muted' }, 'Ganzen Text anhören')));
    done(alle, falsch.map(f => `${f.war} → ${f.l.wort}`).join('; '));
  } }, 'Prüfen');

  add(box, h('h3', { style: 'margin:.4em 0 0' }, s.titel), satz, h('div', { class: 'row' }, pruef), fb);
}
