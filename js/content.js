// Lädt die Datenbank aus /data und leitet daraus die Aufgaben ab.
// Ein Satz kann bis zu drei Aufgaben liefern: Satzbau, Konnektor, Lückentext.
// Die Geschichte (data/geschichte-kapXX.json) bringt eigene Sätze mit: Sie landen in
// C.gItems (nicht in C.items), damit „Üben“ und „Fortschritt“ unverändert bleiben.
// Ihre Regeln kommen mit dem Feld "kap" in C.grammatik, ihr Wortschatz mit block "geschichte"
// in C.wortschatz (beides für „Nachschlagen“).
// Das Kasus-Training (data/kasus.json) liegt ebenfalls getrennt: C.kasus, Aufgaben in C.kItems,
// Regeln (Feld "kasus") in C.grammatik.
// Weitere Übungstypen (data/uebungen-<typ>.json, erzeugt von tools/gen_uebungen.py) gehören zu „Üben“:
// Sie landen in C.items, mit Themenblock und Regeln wie die übrigen Aufgaben.
// data/praxis.json ordnet jedem Kapitel einige davon als „Práctica extra“ zu (k.praxis); sie zählen nicht zum Kapitel.
import { cap } from './dom.js';

// Natürlich oder Lehnübersetzung · Fehler finden · Umformen · Kurz & klar · Texte mit Lücken · Diktat
export const NEUE_TYPEN = ['natuerlich', 'fehler', 'umformen', 'kurz', 'cloze', 'diktat'];

export const C = { index: null, bloecke: [], saetze: [], items: [], wortschatz: [], redemittel: [], anrufe: [], grammatik: [], ui: {},
  kapitel: [], gItems: [], kasus: null, kItems: [], praxis: {} };

const j = name => fetch('data/' + name + '.json').then(r => {
  if (!r.ok) throw new Error('data/' + name + '.json: ' + r.status);
  return r.json();
});

export const satzText = (s, order) =>
  cap((order ? [...order].map(d => s.chunks[+d]) : s.chunks).join(' ')) + (s.ende || '.');

// Eine Anfrage, deren Antwort erst später gebraucht wird: der Fehler wird hier schon abgefangen,
// damit der Browser ihn nicht als „unbehandelt“ meldet; beim Warten kommt er trotzdem an.
const warten = p => { p.catch(() => {}); return p; };

export async function loadContent() {
  // Alles, was nicht von index.json abhängt, startet sofort und läuft nebeneinander.
  const basis = ['index', 'ui', 'wortschatz', 'redemittel', 'anrufe', 'grammatik', 'etiketten', 'satzbau', 'praxis'].map(j);
  const neuP = NEUE_TYPEN.map(t => warten(j('uebungen-' + t)));
  const kasusP = warten(j('kasus'));
  const [index, ui, wortschatz, redemittel, anrufe, grammatik, etiketten, satzbau, praxis] = await Promise.all(basis);
  Object.assign(C, { index, ui, wortschatz, redemittel, anrufe, grammatik, praxis, bloecke: index.bloecke });
  // Sätze und Geschichte hängen an index.json und starten zusammen, sobald es da ist.
  const saetzeP = warten(Promise.all(C.bloecke.map(b => j('saetze-' + b.id))));
  const g = index.geschichte;
  const kapP = warten(Promise.all((g ? g.kapitel.filter(k => k.bereit) : []).map(k => j('geschichte-' + k.id))));
  const perBlock = await saetzeP;
  C.saetze = []; C.items = [];
  perBlock.forEach((list, i) => {
    for (const s of list) {
      s.block = C.bloecke[i].id;
      C.saetze.push(s);
      C.items.push(...itemsOf(s));
    }
  });
  const neu = await Promise.all(neuP);
  NEUE_TYPEN.forEach((typ, i) => {
    for (const s of neu[i]) {
      s.gram = s.gram || [];
      s.de = deutsch(typ, s);
      C.items.push({ key: s.id + ':' + typ, typ, s });
    }
  });
  await loadGeschichte(await kapP);
  // Práctica extra je Kapitel (data/praxis.json, tools/gen_praxis.py): Aufgaben der neuen Typen aus C.items
  const nachId = new Map(C.items.filter(it => NEUE_TYPEN.includes(it.typ)).map(it => [it.s.id, it]));
  for (const k of C.kapitel) k.praxis = (C.praxis[k.id] || []).map(id => nachId.get(id)).filter(Boolean);
  await loadKasus(await kasusP);
  // Deklinations-Etiketten (Fall × Genus × Wortart) für Üben und Geschichte; Kasus bringt sie selbst mit
  for (const it of [...C.items, ...C.gItems]) if (etiketten[it.s.id]) it.s.tags = etiketten[it.s.id];
  // Satzbau (alle Quellen): Rollen der Satzteile, weitere und weniger übliche Reihenfolgen (tools/satzbau.py)
  for (const it of [...C.items, ...C.gItems, ...C.kItems]) {
    const x = it.typ === 'satzbau' && satzbau[it.s.id];
    if (!x) continue;
    const s = it.s, weniger = x.weniger || [];
    s.rollen = x.r;
    s.loesungen = [...s.loesungen.filter(l => !weniger.includes(l)), ...(x.auch || []).filter(l => !s.loesungen.includes(l))];
    s.weniger = weniger;
    s.gesprochen = x.gesprochen || [];
  }
}

// Der richtige deutsche Satz (für „Noch einmal ansehen“, „Meine Fehler“ und zum Anhören)
function deutsch(typ, s) {
  if (typ === 'natuerlich') return s.natuerlich;
  if (typ === 'fehler') return s.korrekt;
  if (typ === 'umformen' || typ === 'kurz') return s.modelo;
  if (typ === 'cloze') return s.voll;
  if (typ === 'diktat') return satzText(s);
  return '';
}

function itemsOf(s) {
  s.gram = s.gram || [];
  if (s.luecke && s.luecke.lemma && !s.gram.includes('g-rektion')) s.gram.push('g-rektion');
  s.de = satzText(s);
  const out = [];
  if (s.loesungen) out.push({ key: s.id + ':satzbau', typ: 'satzbau', s });
  if (s.konnektor) out.push({ key: s.id + ':konnektor', typ: 'konnektor', s });
  if (s.luecke) out.push({ key: s.id + ':luecke', typ: 'luecke', s });
  if (s.detektiv) out.push({ key: s.id + ':detektiv', typ: 'detektiv', s });
  return out;
}

function loadGeschichte(kapitel) {
  C.kapitel = kapitel;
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

function loadKasus(kasus) {
  C.kasus = kasus;
  C.kItems = [];
  C.grammatik.push(...C.kasus.regeln);
  for (const st of C.kasus.stufen) {
    for (const s of st.saetze || []) {
      s.block = 'kasus'; s.stufe = st.nr;
      C.kItems.push(...itemsOf(s));
    }
    st.items = C.kItems.filter(i => i.s.stufe === st.nr);
  }
}

export const kapById = id => C.kapitel.find(k => k.id === id);
export const stufeById = id => C.kasus.stufen.find(s => s.id === id);

export const gramById = id => C.grammatik.find(g => g.id === id);
export const blockById = id => C.bloecke.find(b => b.id === id);
