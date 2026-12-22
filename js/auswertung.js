// Auswertung für „Fortschritt“ und den Hinweis am Ende einer Runde.
// Quellen: Üben (C.items), Geschichte (C.gItems), Kasus (C.kItems). Grundlage ist der Verlauf S.log:
// Jede Antwort zählt für alle Regeln ihres Satzes und – bei Deklinationsaufgaben – für ihre Etiketten
// (Fall × Genus × Wortart), egal aus welcher Quelle sie kommt. Anrufe sind Selbsteinschätzung und
// fließen in keine Quote ein.
import { C, gramById, kapById } from './content.js';
import { S } from './store.js';
import { isDue, verfuegbar } from './scheduler.js';
import { kapOffen } from './kapitel.js';
import { stufeOffen } from './kasus.js';

export const LETZTE = 20;  // Quote, Ampel und Tendenz beziehen sich auf die letzten 20 Versuche
export const WENIG = 5;    // darunter: „wenig Daten“ (wird trotzdem gezeigt)

export const QUELLEN = [['ueben', 'Üben', '🎯'], ['geschichte', 'Geschichte', '📖'], ['kasus', 'Kasus', '🔍']];
export const FALL = { N: 'Nominativ', A: 'Akkusativ', D: 'Dativ', G: 'Genitiv' };
export const GENUS = { m: 'maskulin', f: 'feminin', n: 'neutral', pl: 'Plural' };
export const WORTART = {
  best: 'bestimmter Artikel', unbest: 'unbestimmter Artikel', kein: 'kein', poss: 'Possessiv',
  pron: 'Pronomen', rel: 'Relativpronomen', adj: 'Adjektivendung', nomen: 'n-Deklination / Genitiv-s'
};

export const alleItems = () => [...C.items, ...C.gItems, ...C.kItems];
let index = null;
export function itemByKey(k) {
  if (!index || index.size !== C.items.length + C.gItems.length + C.kItems.length) index = new Map(alleItems().map(i => [i.key, i]));
  return index.get(k);
}
export const quelle = it => (it.s.block === 'geschichte' ? 'geschichte' : it.s.block === 'kasus' ? 'kasus' : 'ueben');

// Erreichbar: Geschichte nur aus offenen Kapiteln, Kasus nur aus offenen Stufen
export function offen(it) {
  if (!verfuegbar(it)) return false;
  if (it.s.block === 'geschichte') return kapOffen(kapById(it.s.kap));
  if (it.s.block === 'kasus') return stufeOffen(C.kasus.stufen.find(s => s.nr === it.s.stufe));
  return true;
}

// Verlauf mit Aufgabe (Einträge zu nicht mehr vorhandenen Aufgaben fallen weg), älteste zuerst
export const eintraege = () => S.log.map(e => ({ ...e, it: itemByKey(e.k) })).filter(e => e.it);

const quote = list => list.filter(e => e.ok).length / list.length;

// Kennzahlen einer Gruppe (chronologisch): letzte 20, Tendenz aus echten (nicht rekonstruierten) Versuchen
export function kennzahl(list) {
  const last = list.slice(-LETZTE);
  const n = last.length, ok = last.filter(e => e.ok).length;
  const echt = list.filter(e => !e.m).slice(-LETZTE);
  let trend = null;
  if (echt.length >= 8) {
    const h = Math.floor(echt.length / 2);
    const d = quote(echt.slice(h)) - quote(echt.slice(0, h));
    trend = d >= 0.1 ? 'up' : d <= -0.1 ? 'down' : 'same';
  }
  return { n, ok, q: n ? ok / n : null, total: list.length, trend, wenig: n < WENIG };
}

export const ampel = q => (q == null ? '⚪' : q < 0.6 ? '🔴' : q <= 0.8 ? '🟡' : '🟢');
export const ampelKlasse = q => (q == null ? 'a-0' : q < 0.6 ? 'a-rot' : q <= 0.8 ? 'a-gelb' : 'a-gruen');
export const pfeil = t => ({ up: '↑', down: '↓', same: '→' }[t] || '');
export const pfeilText = t => ({ up: 'besser als vorher', down: 'schlechter als vorher', same: 'gleich wie vorher' }[t] || '');

function gruppe(list, keysOf) {
  const m = new Map();
  for (const e of list) for (const k of keysOf(e)) { if (!m.has(k)) m.set(k, []); m.get(k).push(e); }
  return m;
}
export const nachRegel = (list = eintraege()) => gruppe(list, e => e.it.s.gram);
export const tagsOf = it => it.s.tags || [];
export const nachEtikett = (list, keyFn) => gruppe(list, e => [...new Set(tagsOf(e.it).map(keyFn).filter(Boolean))]);

export const faellig = () => alleItems().filter(it => S.items[it.key] && offen(it) && isDue(it.key));
export const itemsZuRegel = g => alleItems().filter(it => offen(it) && it.s.gram.includes(g));
export const itemsZuEtikett = (fall, genus, wortart) => alleItems().filter(it => offen(it) && tagsOf(it).some(t =>
  (!fall || t.fall === fall) && (!genus || t.genus === genus) && (!wortart || t.wortart === wortart)));

export const regelTitel = g => (gramById(g) || { titel: g }).titel;

// Die richtige Lösung einer Aufgabe als Text (für „Meine Fehler“)
export function loesung(it) {
  const s = it.s;
  if (it.typ === 'satzbau') return s.de;
  if (it.typ === 'konnektor') return s.chunks[s.konnektor.i];
  if (it.typ === 'luecke') return s.luecke.wort;
  if (it.typ === 'detektiv') return `${FALL[s.detektiv.fall]} · ${s.detektiv.wort}`;
  if (it.typ === 'fehler') return `${s.stelle} → ${s.richtig}`;
  if (it.typ === 'cloze') return s.luecken.map(l => l.wort).join(' · ');
  return s.de || '';
}

// Hinweis am Ende einer Runde: das Schwächste von heute (ein Fall oder eine Regel, ab 3 Versuchen, unter 80 %)
export function tagesHinweis() {
  const ab = new Date(); ab.setHours(0, 0, 0, 0);
  const list = eintraege().filter(e => e.t >= ab.getTime() && !e.m);
  const kand = [];
  for (const [f, es] of nachEtikett(list, t => t.fall)) kand.push({ art: 'fall', key: f, label: FALL[f], es });
  for (const [g, es] of nachRegel(list)) kand.push({ art: 'regel', key: g, label: regelTitel(g), es });
  const w = kand.map(k => ({ ...k, n: k.es.length, ok: k.es.filter(e => e.ok).length }))
    .filter(k => k.n >= 3 && k.ok / k.n < 0.8)
    .sort((a, b) => a.ok / a.n - b.ok / b.n || b.n - a.n)[0];
  return w ? { ...w, empfehlung: empfehlung(w) } : null;
}

function empfehlung(w) {
  // Fall → passende Kasus-Stufe; Kasus-Regel → ihre Stufe; sonst die Regel quer durch alle Quellen üben
  const g = w.art === 'regel' ? gramById(w.key) : null;
  const nr = w.art === 'fall' ? { N: 1, A: 1, D: 2 }[w.key] : g && g.kasus ? g.stufe : null;
  const st = nr && C.kasus.stufen.find(s => s.nr === nr);
  if (st && st.bereit && stufeOffen(st)) return { text: `Kasus, Stufe ${st.nr}`, href: `#/kasus/${st.id}?ueben=1` };
  if (w.art === 'fall') return { text: `${w.label} in allen Übungen`, items: itemsZuEtikett(w.key) };
  return { text: w.label, items: itemsZuRegel(w.key) };
}
