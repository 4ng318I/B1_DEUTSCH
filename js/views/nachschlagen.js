import { h, add, put } from '../dom.js';
import { C, blockById, kapById } from '../content.js';
import { speakBtn, ergebnisseInWorten } from '../speech.js';
import { S } from '../store.js';
import { L, T } from '../i18n.js';

const TABS = [['wortschatz', 'wortschatz', '📖'], ['redemittel', 'redemittel', '💬'], ['grammatik', 'grammatik', '🧠']];
const flag = e => (e.revisar ? h('span', { class: 'flag' }, 'prüfen lassen') : null);

// Etikett: Themenblock oder Kapitel der Geschichte
function herkunft(w) {
  if (w.kap) {
    const k = kapById(w.kap);
    return h('a', { class: 'tag c-geschichte', href: '#/kapitel/' + k.id }, `📖 Kap. ${k.nr} · ${k.titel}`);
  }
  const b = blockById(w.block);
  return h('span', { class: 'tag c-' + b.id }, b.emoji + ' ' + b.titel);
}

function wortschatz(box) {
  const list = h('div', {});
  const q = h('input', { type: 'search', placeholder: 'Suchen (Deutsch oder Spanisch) …', 'aria-label': 'Suchen' });
  const selB = h('select', { 'aria-label': 'Block' }, h('option', { value: '' }, 'Alle Blöcke'),
    C.bloecke.map(b => h('option', { value: b.id }, b.titel)),
    C.kapitel.length ? h('option', { value: 'geschichte' }, '📖 Geschichte') : null);
  const abts = [...new Set(C.wortschatz.filter(w => !w.kap).map(w => w.abt))].sort();
  const selA = h('select', { 'aria-label': 'Abteilung' }, h('option', { value: '' }, 'Alle Abteilungen'),
    abts.map(a => h('option', { value: a }, a)));
  function draw() {
    const s = q.value.trim().toLowerCase();
    const hits = C.wortschatz.filter(w =>
      (!selB.value || w.block === selB.value) && (!selA.value || w.abt === selA.value) &&
      (!s || w.de.toLowerCase().includes(s) || w.es.toLowerCase().includes(s)));
    put(list, h('p', { class: 'muted small' }, hits.length + ' Einträge'),
      ...hits.map(w => h('div', { class: 'entry' }, speakBtn(w.kap ? ergebnisseInWorten(w.bsp) : w.bsp),
        h('div', {},
          h('div', {}, h('span', { class: 'w' }, (w.art ? w.art + ' ' : '') + w.de),
            w.pl && w.pl !== '-' ? h('span', { class: 'muted' }, ', Pl. ' + w.pl) : null,
            ' – ', w.es, ' ', flag(w)),
          h('div', { class: 'bsp' }, w.bsp),
          h('div', {}, herkunft(w), w.kap ? null : h('span', { class: 'tag' }, w.abt))))));
  }
  q.addEventListener('input', draw); selB.addEventListener('change', draw); selA.addEventListener('change', draw);
  add(box, h('div', { class: 'row' }, q, selB, selA), list);
  draw();
}

function redemittel(box) {
  const groups = {};
  for (const r of C.redemittel) (groups[r.f] = groups[r.f] || []).push(r);
  for (const f of C.index.funktionen) {
    const g = groups[f.id] || [];
    add(box, h('details', {},
      h('summary', {}, `${f.emoji} ${f.titel} (${g.length})`, S.settings.spanisch === 2 ? h('span', { class: 'gl' }, f.es) : null),
      g.map(r => h('div', { class: 'entry' }, speakBtn(r.de.replace(/…/g, '')),
        h('div', {},
          h('div', { class: 'w' }, r.de, ' ', flag(r)),
          S.settings.spanisch > 0 ? h('div', { class: 'bsp' }, r.es) : null,
          h('div', {}, h('span', { class: 'tag' }, r.kanal), h('span', { class: 'tag' }, r.reg)))))));
  }
}

function grammatik(box) {
  const basis = C.grammatik.filter(g => !g.kap && !g.kasus), story = C.grammatik.filter(g => g.kap);
  const kasus = C.grammatik.filter(g => g.kasus);
  for (const g of basis) add(box, regelBox(g));
  if (kasus.length) {
    add(box, h('h2', {}, '🔍 Kasus-Training'));
    for (const g of kasus) add(box, regelBox(g));
  }
  if (story.length) {
    add(box, h('h2', {}, '📖 Aus der Geschichte'));
    for (const g of story) add(box, regelBox(g));
  }
}

function regelBox(g) {
  const n = C.items.filter(i => i.s.gram.includes(g.id)).length;
  const k = g.kap && kapById(g.kap);
  return h('details', {},
    h('summary', {}, g.titel),
    h('p', { class: 'muster' }, g.muster),
    h('p', {}, g.erklaerung_es),
    h('h3', {}, 'Beispiele'),
    h('ul', {}, g.beispiele.map(b => h('li', {}, b))),
    h('h3', {}, 'Typische Fehler'),
    h('ul', {}, g.fehler.map(f => h('li', {}, h('s', { class: 'muted' }, f.falsch), ' → ', h('strong', {}, f.richtig),
      f.warum ? h('div', { class: 'small muted' }, f.warum) : null))),
    n ? h('a', { class: 'btn primary', href: '#/ueben?gram=' + g.id }, `${T('ueben')} (${n} Aufgaben)`) : null,
    k ? h('a', { class: 'btn', href: '#/kapitel/' + k.id }, `📖 Kapitel ${k.nr}: ${k.titel}`) : null,
    g.kasus ? h('a', { class: 'btn', href: '#/kasus/s' + g.stufe }, `🔍 Kasus-Training · Stufe ${g.stufe}`) : null);
}

const RENDER = { wortschatz, redemittel, grammatik };

export function nachschlagenView(root, arg) {
  const tab = RENDER[arg] ? arg : 'wortschatz';
  const box = h('div', {});
  add(root, 
    h('h1', {}, '📚 ', L('nachschlagen')),
    h('div', { class: 'tabs' }, TABS.map(([id, key, emo]) =>
      h('a', { class: 'btn' + (id === tab ? ' on' : ''), href: '#/nachschlagen/' + id }, emo + ' ' + T(key)))),
    box);
  RENDER[tab](box);
}
