// Lädt die Datenbank aus /data und leitet daraus die Aufgaben ab.
// Ein Satz kann bis zu drei Aufgaben liefern: Satzbau, Konnektor, Lückentext.
// Die Geschichte (data/geschichte-kapXX.json) bringt eigene Sätze mit: Sie landen in
// C.gItems (nicht in C.items), damit „Üben“ und „Fortschritt“ unverändert bleiben.
// Ihre Regeln kommen mit dem Feld "kap" in C.grammatik, ihr Wortschatz mit block "geschichte"
// in C.wortschatz (beides für „Nachschlagen“).
import { cap } from './dom.js';

export const C = { index: null, bloecke: [], saetze: [], items: [], wortschatz: [], redemittel: [], anrufe: [], grammatik: [], ui: {},
  kapitel: [], gItems: [] };

const j = name => fetch('data/' + name + '.json').then(r => {
  if (!r.ok) throw new Error('data/' + name + '.json: ' + r.status);
  return r.json();
});

export const satzText = (s, order) =>
  cap((order ? [...order].map(d => s.chunks[+d]) : s.chunks).join(' ')) + (s.ende || '.');

export async function loadContent() {
  const [index, ui, wortschatz, redemittel, anrufe, grammatik] =
    await Promise.all(['index', 'ui', 'wortschatz', 'redemittel', 'anrufe', 'grammatik'].map(j));
  Object.assign(C, { index, ui, wortschatz, redemittel, anrufe, grammatik, bloecke: index.bloecke });
  const perBlock = await Promise.all(C.bloecke.map(b => j('saetze-' + b.id)));
  C.saetze = []; C.items = [];
  perBlock.forEach((list, i) => {
    for (const s of list) {
      s.block = C.bloecke[i].id;
      C.saetze.push(s);
      C.items.push(...itemsOf(s));
    }
  });
  await loadGeschichte();
}

function itemsOf(s) {
  s.gram = s.gram || [];
  if (s.luecke && s.luecke.lemma && !s.gram.includes('g-rektion')) s.gram.push('g-rektion');
  s.de = satzText(s);
  const out = [];
  if (s.loesungen) out.push({ key: s.id + ':satzbau', typ: 'satzbau', s });
  if (s.konnektor) out.push({ key: s.id + ':konnektor', typ: 'konnektor', s });
  if (s.luecke) out.push({ key: s.id + ':luecke', typ: 'luecke', s });
  return out;
}

async function loadGeschichte() {
  const g = C.index.geschichte;
  const ids = g ? g.kapitel.filter(k => k.bereit).map(k => k.id) : [];
  C.kapitel = await Promise.all(ids.map(id => j('geschichte-' + id)));
  C.gItems = [];
  for (const k of C.kapitel) {
    C.grammatik.push(...k.regeln);
    k.szenen.forEach((sz, i) => { sz.nr = i + 1; });
    const teile = [...k.szenen.map(sz => [sz.nr, sz.saetze]), ['a', k.abschluss]];
    for (const [teil, saetze] of teile) {
      for (const s of saetze) {
        s.block = 'geschichte'; s.kap = k.id; s.teil = teil;
        C.gItems.push(...itemsOf(s));
      }
    }
    k.items = C.gItems.filter(i => i.s.kap === k.id);
    for (const w of k.wortschatz) C.wortschatz.push({ ...w, block: 'geschichte', kap: k.id, abt: 'Geschichte' });
  }
}

export const kapById = id => C.kapitel.find(k => k.id === id);

export const gramById = id => C.grammatik.find(g => g.id === id);
export const blockById = id => C.bloecke.find(b => b.id === id);
