// Fortschritt in localStorage.
//
// Zwei getrennte Welten:
//  - items  : objektiv gemessene Aufgaben (Satzbau, Konnektor, Lückentext) → richtig/falsch
//  - anrufe : Selbsteinschätzung pro Gesprächszug (2 = saß, 1 = fast, 0 = noch nicht)
//  - geschichte: Stand der Kapitel (Lesestelle, Antworten des laufenden Durchgangs, bestanden)
//  - extras : eigene freie Antworten (Umformen, Kurz & klar), die man selbst als korrekt markiert hat
//  - log    : Verlauf aller gemessenen Antworten (Üben, Geschichte, Kasus) für „Fortschritt“
// Sie werden nie zu einer gemeinsamen Quote verrechnet.
//
// Alle Schlüssel tragen das Präfix "deutschb1:", weil sich alle GitHub-Pages-Projekte
// eines Kontos denselben Ursprung (und damit dasselbe localStorage) teilen.
//
// Schema-Versionen: Der gespeicherte Stand trägt "v". Beim Laden und beim Import
// wird er über MIGRATIONS schrittweise auf SCHEMA gehoben. Ein Stand aus einer
// NEUEREN App-Version wird nie überschrieben (siehe "blocked").
import { today } from './dom.js';

export const APP = 'deutschb1';
export const SCHEMA = 2;
const P = APP + ':';
export const KEY = P + 'progress';
const LEGACY_KEYS = []; // Schlüssel ohne Präfix aus früheren Veröffentlichungen (für B1 keine)
export const BOX_DAYS = [0, 1, 3, 7, 14, 30]; // Leitner: Wiedervorlage nach n Tagen
export const LOG_MAX = 5000; // ältere Einträge des Verlaufs fallen weg (die Summen in items bleiben)

// MIGRATIONS[n] hebt einen Stand von Schema n auf n + 1 und gibt ihn zurück.
//   1 → 2: Verlauf "log" eingeführt. Bis dahin gab es nur Summen pro Aufgabe (n, ok, last); daraus wird
//          ein Verlauf rekonstruiert (Markierung m: 1). Die letzte Antwort passt zum Leitner-Fach
//          (Fach 0 = zuletzt falsch); die Reihenfolge davor ist unbekannt und zählt nicht für Tendenzen.
export const MIGRATIONS = {
  1: s => { s.log = logAusSummen(s.items || {}); s.v = 2; return s; }
};

export function logAusSummen(items) {
  const log = [];
  for (const [k, p] of Object.entries(items)) {
    if (!p || !p.n) continue;
    const t0 = Date.parse((p.last || '2026-01-01') + 'T12:00:00') || 0;
    const ok = Math.min(p.ok || 0, p.n), bad = p.n - ok;
    // zuletzt falsch (Fach 0): erst die richtigen, dann die falschen; sonst umgekehrt
    const seq = p.box === 0 && bad ? [...Array(ok).fill(1), ...Array(bad).fill(0)] : [...Array(bad).fill(0), ...Array(ok).fill(1)];
    seq.forEach((o, i) => log.push({ k, ok: o, t: t0 - (seq.length - i), m: 1 }));
  }
  log.sort((a, b) => a.t - b.t);
  return log.slice(-LOG_MAX);
}

const fresh = () => ({
  v: SCHEMA,
  settings: { spanisch: 2, stimme: '', tempo: 1, theme: 'dark', runde: 10, nurHoeren: false },
  items: {},   // "anf-01:satzbau" → { box, n, ok, last }
  anrufe: {},  // "a-01:3" → { n, last, d }
  tage: {},    // "2026-11-16" → { satzbau:[n,ok], konnektor:[n,ok], luecke:[n,ok], anruf:[nicht,fast,sass] }
  // "kap01" → { pos:{s,teil}, antworten:{"k01-03":1|0}, best, bestanden, versuche, last }
  // Kam mit dem Modus „Geschichte“ dazu; ältere Stände ohne das Feld werden in complete() ergänzt.
  geschichte: {},
  // Kasus-Training: stufen."s1" → { best, bestanden, runden, last }. Ältere Stände bekommen es in complete().
  kasus: { stufen: {} },
  // "umf-03:umformen" → [{ a: "eigene Antwort", d: "2026-12-22" }]. Ältere Stände bekommen es in complete().
  extras: {},
  // [{ k: "k01-07:luecke", ok: 1|0, t: Zeitstempel, a: eigene Antwort (nur bei Fehlern), m: 1 = rekonstruiert }]
  log: []
});

// Fehlende Felder ergänzen (z. B. neue Einstellungen), ohne Vorhandenes anzutasten.
function complete(s) {
  const f = fresh();
  return {
    ...f, ...s,
    settings: { ...f.settings, ...(s.settings || {}) },
    items: s.items || {}, anrufe: s.anrufe || {}, tage: s.tage || {}, geschichte: s.geschichte || {},
    kasus: { ...f.kasus, ...(s.kasus || {}), stufen: (s.kasus && s.kasus.stufen) || {} },
    extras: s.extras && typeof s.extras === 'object' ? s.extras : {},
    log: Array.isArray(s.log) ? s.log : []
  };
}

export function migrate(raw, steps = MIGRATIONS, target = SCHEMA) {
  if (!raw || typeof raw !== 'object' || typeof raw.v !== 'number') throw new Error('Kein Fortschritt im Format dieser App');
  if (raw.v > target) {
    const e = new Error(`Der Stand stammt aus einer neueren Version der App (Schema ${raw.v}, diese App kennt ${target}). Bitte die Seite neu laden, um die App zu aktualisieren.`);
    e.zukunft = true;
    throw e;
  }
  let s = JSON.parse(JSON.stringify(raw));
  while (s.v < target) {
    const step = steps[s.v];
    if (!step) throw new Error(`Keine Migration von Schema ${s.v} vorhanden`);
    const from = s.v;
    s = step(s);
    if (!s || s.v !== from + 1) throw new Error(`Migration ${from} → ${from + 1} fehlerhaft`);
  }
  return complete(s);
}

// Export-Datei: { app, schema, exportiert, progress }.
// Nur Dateien mit der Kennung dieser App werden angenommen. Exporte ohne Kennung
// (z. B. alte Exporte des B2-Trainers) werden abgelehnt, damit sich nichts vermischt.
export function unwrap(obj) {
  if (obj && typeof obj === 'object' && 'app' in obj) {
    if (obj.app !== APP) throw new Error(`Die Datei gehört zu einer anderen App („${obj.app}“)`);
    return obj.progress;
  }
  throw new Error('Unbekanntes Dateiformat (keine Fortschrittsdatei von Satzbau B1)');
}

const ls = {
  get: k => { try { return localStorage.getItem(k); } catch { return null; } },
  set: (k, v) => { try { localStorage.setItem(k, v); return true; } catch { return false; } },
  del: k => { try { localStorage.removeItem(k); } catch { /* egal */ } }
};
// Sicherung vor jedem Eingriff; pro Anlass nur einmal, damit sich nichts ansammelt.
const backupOnce = (name, text) => { if (ls.get(P + name) == null) ls.set(P + name, text); };

let blocked = false; // true: gespeicherter Stand unlesbar oder zu neu → nichts überschreiben
export let status = { state: 'ok', msg: '' };

function load() {
  let text = ls.get(KEY), legacy = null;
  if (text == null) {
    for (const k of LEGACY_KEYS) {
      const t = ls.get(k);
      if (t != null) { text = t; legacy = k; break; }
    }
  }
  if (text == null) return fresh();
  try {
    const raw = JSON.parse(text);
    const s = migrate(raw);
    if (legacy || raw.v !== s.v) {
      backupOnce(`backup-schema-${raw.v}`, text);
      ls.set(KEY, JSON.stringify(s));
      if (legacy) ls.del(legacy);
      status = { state: 'migriert', msg: `Fortschritt von Schema ${raw.v} auf ${s.v} übernommen.` };
    }
    return s;
  } catch (e) {
    blocked = true;
    backupOnce('backup-gesperrt', text);
    status = { state: e.zukunft ? 'zukunft' : 'defekt', msg: e.message };
    return fresh();
  }
}

export let S = load();

export function save() {
  if (blocked) return;
  ls.set(KEY, JSON.stringify(S));
}

// Nach der ersten fertigen Runde einmal nachfragen, ob der Browser den Speicher dauerhaft behält.
// Ohne das darf er localStorage bei Platzmangel von selbst löschen. Fehlt die Funktion, passiert nichts.
let gefragt = false;
export function dauerhaft() {
  if (gefragt) return;
  gefragt = true;
  const st = navigator.storage;
  if (!st || !st.persist || !st.persisted) return;
  st.persisted().then(ok => { if (!ok) return st.persist(); }).catch(() => {});
}

function day() {
  const d = today();
  return S.tage[d] || (S.tage[d] = {});
}

// antwort: die eigene Antwort als Text (nur bei Fehlern gespeichert, für „Meine Fehler“)
// regel: bei Satzbau-Fehlern die verletzte Regel (Feld r im Verlauf, optional)
export function record(key, typ, ok, antwort, regel) {
  const e = { k: key, ok: ok ? 1 : 0, t: Date.now() };
  if (!ok && antwort) e.a = String(antwort).slice(0, 200);
  if (!ok && regel) e.r = regel;
  S.log.push(e);
  if (S.log.length > LOG_MAX) S.log.splice(0, S.log.length - LOG_MAX);
  const it = S.items[key] || (S.items[key] = { box: 0, n: 0, ok: 0, last: '' });
  it.n++;
  if (ok) { it.ok++; it.box = Math.min(it.box + 1, BOX_DAYS.length - 1); } else it.box = 0;
  it.last = today();
  const a = day()[typ] || (day()[typ] = [0, 0]);
  a[0]++; if (ok) a[1]++;
  save();
}

// Eigene Antwort, die man bei freier Eingabe als korrekt markiert hat (zählt danach als bekannte Lösung)
export function recordExtra(key, antwort) {
  const a = String(antwort).slice(0, 300);
  const l = S.extras[key] || (S.extras[key] = []);
  if (!l.some(e => e.a === a)) l.push({ a, d: today() });
  save();
}

export function removeExtra(key, antwort) {
  const l = (S.extras[key] || []).filter(e => e.a !== antwort);
  if (l.length) S.extras[key] = l; else delete S.extras[key];
  save();
}

export function recordAnruf(id, turn, wert) {
  const k = id + ':' + turn;
  const a = S.anrufe[k] || (S.anrufe[k] = { n: 0, last: 0, d: '' });
  a.n++; a.last = wert; a.d = today();
  const c = day().anruf || (day().anruf = [0, 0, 0]);
  c[wert]++;
  save();
}

// Eigene Bereiche mit eigenem Schlüssel (Themen, Einbürgerungstest, Gespräche, Artikel): gehören zu Export, Import und Löschen dazu.
const BEREICHE = ['themen', 'ebt', 'gespraeche', 'artikel'];
const bereich = n => { try { return JSON.parse(ls.get(P + n)) || null; } catch { return null; } };
const exportBereiche = () => Object.fromEntries(BEREICHE.map(n => [n, bereich(n)]).filter(([, v]) => v));

function importBereiche(neu, ersetzen) {
  if (ersetzen) BEREICHE.forEach(n => ls.del(P + n));
  if (!neu || typeof neu !== 'object') return; // Datei aus einer Version ohne diese Bereiche
  const e = neu.ebt;
  for (const name of ['themen', 'artikel']) {   // gleiche Form: Kästen je ID und Tage
    const t = neu[name];
    if (!t) continue;
    const m = bereich(name) || { b: {}, tage: {} };
    // Es gewinnt die zuletzt gegebene Antwort (drittes Feld); ohne sie das spätere Fälligkeitsdatum.
    for (const [k, v] of Object.entries(t.b || {})) {
      const a = m.b[k];
      if (!a || (v[2] && a[2] ? v[2] > a[2] : v[1] > a[1])) m.b[k] = v;
    }
    for (const [d, n] of Object.entries(t.tage || {})) m.tage[d] = Math.max(m.tage[d] || 0, n);
    if (t.blitz) m.blitz = Math.max(m.blitz || 0, t.blitz);   // Rekord der Blitzrunde (nur Artikel)
    ls.set(P + name, JSON.stringify(m));
  }
  const sp = neu.gespraeche;
  if (sp) {
    const m = bereich('gespraeche') || { g: {}, s: {}, tage: {}, echt: null, getan: [], sek: 8 };
    // Pro Gespräch gewinnt der weitere Stand (Phase, dann Wiederholung, dann beste Quoten).
    for (const [k, v] of Object.entries(sp.g || {})) {
      if (k.endsWith('-schwach')) continue;   // kein echtes Gespräch (alte Stände der Runde „schwache Sätze“)
      const a = m.g[k];
      const weiter = !a || (v.sitzt && !a.sitzt) || v.wdh > (a.wdh || 0) || (v.wdh === (a.wdh || 0) && (v.ph || 1) > (a.ph || 1));
      const best = { ...(a && a.best), ...(v.best || {}) };
      for (const [ph, q] of Object.entries((a && a.best) || {})) best[ph] = Math.max(q, best[ph] || 0);
      m.g[k] = weiter ? { ...v, best } : { ...a, best };
    }
    for (const [k, v] of Object.entries(sp.s || {})) m.s[k] = Math.max(m.s[k] || 0, v);
    for (const [d, n] of Object.entries(sp.tage || {})) m.tage[d] = Math.max(m.tage[d] || 0, n);
    m.getan = [...new Set([...(m.getan || []), ...(sp.getan || [])])];
    if (sp.echt && (!m.echt || sp.echt.d > m.echt.d)) m.echt = sp.echt;
    if (sp.sek) m.sek = sp.sek;
    ls.set(P + 'gespraeche', JSON.stringify(m));
  }
  if (e) {
    const m = bereich('ebt') || { land: e.land || 'NW', st: {}, ex: [] };
    for (const [k, v] of Object.entries(e.st || {})) if (!m.st[k] || v[0] > m.st[k][0]) m.st[k] = v;
    const da = new Set(m.ex.map(x => x.t));
    m.ex = [...m.ex, ...(e.ex || []).filter(x => !da.has(x.t))].sort((a, b) => a.t - b.t).slice(-30);
    ls.set(P + 'ebt', JSON.stringify(m));
  }
}

export const exportJSON = () =>
  JSON.stringify({ app: APP, schema: SCHEMA, exportiert: new Date().toISOString(), progress: S, bereiche: exportBereiche() }, null, 1);

// mode "ersetzen": Datei überschreibt alles. mode "zusammenfuehren": pro Eintrag gewinnt der neuere Stand.
// Ein bewusster Import hebt die Sperre auf (der alte Stand liegt in der Sicherung).
export function importJSON(text, mode) {
  const datei = JSON.parse(text);
  const r = migrate(unwrap(datei));
  blocked = false;
  status = { state: 'ok', msg: '' };
  importBereiche(datei.bereiche, mode === 'ersetzen');
  if (mode === 'ersetzen') { S = r; save(); return; }
  for (const [k, v] of Object.entries(r.items)) {
    const mine = S.items[k];
    if (!mine || v.last > mine.last || (v.last === mine.last && v.n > mine.n)) S.items[k] = v;
  }
  for (const [k, v] of Object.entries(r.anrufe)) {
    const mine = S.anrufe[k];
    if (!mine || v.d > mine.d || (v.d === mine.d && v.n > mine.n)) S.anrufe[k] = v;
  }
  for (const [k, v] of Object.entries(r.geschichte)) {
    const mine = S.geschichte[k];
    if (!mine) { S.geschichte[k] = v; continue; }
    const newer = (v.last || '') > (mine.last || '') ? v : mine;
    S.geschichte[k] = { ...newer, best: Math.max(v.best || 0, mine.best || 0), bestanden: !!(v.bestanden || mine.bestanden),
      versuche: Math.max(v.versuche || 0, mine.versuche || 0) };
  }
  for (const [k, v] of Object.entries(r.kasus.stufen)) {
    const mine = S.kasus.stufen[k];
    S.kasus.stufen[k] = !mine ? v : { best: Math.max(v.best || 0, mine.best || 0), bestanden: !!(v.bestanden || mine.bestanden),
      runden: Math.max(v.runden || 0, mine.runden || 0), last: (v.last || '') > (mine.last || '') ? v.last : mine.last };
  }
  for (const [k, l] of Object.entries(r.extras)) {
    const mine = S.extras[k] || (S.extras[k] = []);
    for (const e of l) if (!mine.some(m => m.a === e.a)) mine.push(e);
  }
  // Verlauf: beide zusammen, doppelte Einträge (gleiche Aufgabe, gleicher Zeitpunkt) nur einmal
  const seen = new Set(S.log.map(e => e.k + '|' + e.t));
  S.log = [...S.log, ...r.log.filter(e => !seen.has(e.k + '|' + e.t))].sort((a, b) => a.t - b.t).slice(-LOG_MAX);
  const sum = t => Object.values(t).flat().reduce((a, b) => a + b, 0);
  for (const [d, v] of Object.entries(r.tage)) {
    if (!S.tage[d] || sum(v) > sum(S.tage[d])) S.tage[d] = v;
  }
  save();
}

export function resetAll() {
  const settings = S.settings;
  S = fresh();
  S.settings = settings;
  BEREICHE.forEach(n => ls.del(P + n));
  blocked = false;
  status = { state: 'ok', msg: '' };
  save();
}

// ---------- Geschichte ----------
// Ein Durchgang durch ein Kapitel: Szenen lesen, Übungen pro Szene, Abschluss.
// Die Antworten des laufenden Durchgangs liegen in "antworten"; sind alle beantwortet,
// wird die Quote gewertet (finishKapitel). Jede Antwort zählt außerdem im Leitner-System (record).
const kapFresh = () => ({ pos: null, antworten: {}, best: 0, bestanden: false, versuche: 0, last: '' });
export const kapState = id => S.geschichte[id] || kapFresh();
const kapEdit = id => S.geschichte[id] || (S.geschichte[id] = kapFresh());

export function setKapPos(id, s, teil) {
  const k = kapEdit(id);
  if (k.pos && k.pos.s === s && k.pos.teil === teil) return;
  k.pos = { s, teil };
  k.last = today();
  save();
}

export function recordKapAntwort(id, sid, ok) {
  const k = kapEdit(id);
  k.antworten[sid] = ok ? 1 : 0;
  k.last = today();
  save();
}

// q: Anteil richtig im Durchgang. Gibt zurück, ob das Kapitel (jetzt oder früher) bestanden ist.
export function finishKapitel(id, q, schwelle) {
  const k = kapEdit(id);
  k.versuche++;
  k.best = Math.max(k.best, q);
  if (q >= schwelle) k.bestanden = true;
  k.last = today();
  save();
  return k.bestanden;
}

// Neuer Durchgang: Antworten und Lesestelle zurücksetzen; bestanden und Bestwert bleiben.
export function resetKapitel(id) {
  const k = kapEdit(id);
  k.antworten = {};
  k.pos = { s: 1, teil: 'lesen' };
  k.last = today();
  save();
}

// ---------- Kasus-Training ----------
// Eine Runde pro Stufe wird gewertet; ab der Schwelle (80 %) ist die Stufe bestanden und die nächste offen.
const stufeFresh = () => ({ best: 0, bestanden: false, runden: 0, last: '' });
export const stufeState = id => S.kasus.stufen[id] || stufeFresh();

// Gibt zurück, ob die Stufe mit dieser Runde zum ersten Mal bestanden wurde.
export function finishStufe(id, q, schwelle) {
  const st = S.kasus.stufen[id] || (S.kasus.stufen[id] = stufeFresh());
  const vorher = st.bestanden;
  st.runden++;
  st.best = Math.max(st.best, q);
  if (q >= schwelle) st.bestanden = true;
  st.last = today();
  save();
  return st.bestanden && !vorher;
}
