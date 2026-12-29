// Einbürgerungstest: Fragenkatalog des BAMF (300 allgemeine + 16 × 10 Landesfragen), eigener Bereich.
//   #/einbuergerung              Start: Probetest, Übungen, Katalog
//   #/einbuergerung?m=test       Probetest: 33 Fragen (30 allgemeine + 3 des Bundeslands), 60 Min., bestanden ab 17
//   #/einbuergerung?m=weiter     unterbrochenen Probetest fortsetzen (die Uhr läuft nur, solange er offen ist)
//   #/einbuergerung?m=fehler     Meine Fehler (raus nach 2 richtigen Antworten in Folge)
//   #/einbuergerung?m=zehn       10 schnelle Fragen (zuerst ungesehene)
//   #/einbuergerung?m=land       10 Fragen des gewählten Bundeslands
//   #/einbuergerung?m=katalog    ganzer Katalog mit Lösung und Suche
// Fortschritt: localStorage "deutschb1:ebt" (eigener Schlüssel, unabhängig von SCHEMA).
import { h, add, put, shuffle, pct, navNow } from '../dom.js';

const KEY = 'deutschb1:ebt';
const LAENDER = { BW: 'Baden-Württemberg', BY: 'Bayern', BE: 'Berlin', BB: 'Brandenburg', HB: 'Bremen', HH: 'Hamburg', HE: 'Hessen',
  MV: 'Mecklenburg-Vorpommern', NI: 'Niedersachsen', NW: 'Nordrhein-Westfalen', RP: 'Rheinland-Pfalz', SL: 'Saarland',
  SN: 'Sachsen', ST: 'Sachsen-Anhalt', SH: 'Schleswig-Holstein', TH: 'Thüringen' };
const DAUER = 60 * 60, BESTANDEN = 17;
let FRAGEN = null, timer = null;

const lesen = () => {
  try { const s = JSON.parse(localStorage.getItem(KEY)); if (s && typeof s === 'object') return { land: 'NW', st: {}, ex: [], ...s }; } catch { /* leer */ }
  return { land: 'NW', st: {}, ex: [] };
};
let E = lesen();
const speichern = () => { try { localStorage.setItem(KEY, JSON.stringify(E)); } catch { /* voll: egal */ } };

async function laden() {
  if (!FRAGEN) FRAGEN = await fetch('data/einbuergerung.json').then(r => { if (!r.ok) throw new Error('einbuergerung.json'); return r.json(); });
  return FRAGEN;
}

const allg = () => FRAGEN.filter(q => !q.l);
const landFragen = l => FRAGEN.filter(q => q.l === l);
const bild = (f, cls) => h('img', { src: 'data/ebt/' + f, alt: '', loading: 'lazy', class: cls || '' });
const zurueck = () => h('a', { href: '#/einbuergerung', class: 'back' }, '← Einbürgerungstest');

function merken(q, richtig) {
  const s = E.st[q.id] || [0, 0, 0];
  s[0]++; if (!richtig) { s[1]++; s[2] = 0; } else s[2]++;
  E.st[q.id] = s;
}
const offenerFehler = id => { const s = E.st[id]; return s && s[1] > 0 && s[2] < 2; };

function bild_fragen(q) {
  return q.im && q.im.length > 1 && q.o.every(o => /^Bild \d$/.test(o));
}

// Eine Frage mit gemischten Antworten. onAntwort(richtig) wird beim Wählen gerufen; sofort=true zeigt die Lösung.
function frageKarte(q, { sofort, gewaehlt, onWahl }) {
  const reihe = q._reihe || (q._reihe = shuffle(q.o.map((t, i) => i)));
  const mitBild = bild_fragen(q);
  const box = h('div', { class: 'ebt-opts' + (mitBild ? ' bild' : '') });
  const fb = h('div');
  const zeigen = i => {
    box.querySelectorAll('button').forEach(b => {
      b.disabled = true;
      const k = +b.dataset.i;
      if (k === q.s) b.classList.add('right');
      else if (k === i) b.classList.add('wrong');
    });
    put(fb, h('div', { class: 'fb' },
      h('div', { class: 'verdict ' + (i === q.s ? 'ok' : 'bad') }, i === q.s ? 'Richtig' : 'Falsch'),
      h('p', { class: 'cue' }, h('b', {}, 'ES: '), q.es[0]),
      h('p', { class: 'cue' }, h('b', {}, 'Respuesta correcta: '), q.es[1])));
  };
  reihe.forEach(i => box.append(h('button', {
    class: 'btn' + (gewaehlt === i ? ' on' : ''), 'data-i': i,
    onclick: () => {
      onWahl(i);
      if (sofort) zeigen(i);
      else { box.querySelectorAll('button').forEach(b => b.classList.toggle('on', +b.dataset.i === i)); }
    }
  }, mitBild ? [bild(q.im[i]), h('span', {}, 'Bild ' + (i + 1))] : q.o[i])));
  if (sofort && gewaehlt != null) zeigen(gewaehlt);
  return h('div', { class: 'ex' },
    h('p', { class: 'ebt-q' }, q.q),
    !mitBild && q.im && q.im.length ? h('figure', { class: 'ebt-pic' }, bild(q.im[0]), q.cr ? h('figcaption', { class: 'muted small' }, q.cr) : null) : null,
    box, fb);
}

// Eine Runde (Übung oder Probetest)
function runde(root, fragen, { titel, test, stand }) {
  const antw = stand ? { ...stand.antw } : {};
  let pos = stand ? stand.pos : 0, rest = stand ? stand.rest : DAUER, beendet = false;
  const sichern = () => { if (test && !beendet) { E.lauf = { ids: fragen.map(q => q.id), antw, pos, rest }; speichern(); } };
  const kopf = h('div', { class: 'sess-head' });
  const body = h('div');
  const uhr = h('span', { class: 'tag' });
  const tick = () => { uhr.textContent = '⏱️ ' + String(Math.floor(rest / 60)).padStart(2, '0') + ':' + String(rest % 60).padStart(2, '0'); };

  const fertig = () => {
    if (beendet) return; beendet = true; clearInterval(timer); if (test) delete E.lauf;
    const ok = fragen.filter(q => antw[q.id] === q.s).length;
    if (test) { E.ex.push({ t: Date.now(), ok, n: fragen.length, sec: DAUER - rest }); E.ex = E.ex.slice(-30); }
    if (test) fragen.forEach(q => { if (antw[q.id] != null) merken(q, antw[q.id] === q.s); });
    speichern();
    const bestanden = test && ok >= BESTANDEN;
    put(root, zurueck(),
      h('div', { class: 'card result' },
        h('div', { class: 'result-emo' }, test ? (bestanden ? '🎉' : '💪') : '✅'),
        h('h2', {}, `${ok} von ${fragen.length} richtig`),
        test ? h('p', {}, bestanden ? `Bestanden (ab ${BESTANDEN} richtig).` : `Noch nicht bestanden: ab ${BESTANDEN} richtigen Antworten.`) : null,
        h('div', { class: 'row' },
          h('a', { class: 'btn primary', href: '#/einbuergerung' }, 'Zurück'),
          h('button', { class: 'btn', onclick: () => location.reload() }, '🔁 Nochmal'))),
      h('h3', {}, 'Auswertung'),
      fragen.map(q => katalogEintrag(q, antw[q.id])));
  };

  const zeigeFrage = () => {
    const q = fragen[pos];
    sichern();
    put(kopf, h('span', { class: 'tag' }, `${titel} · ${pos + 1}/${fragen.length}`), test ? uhr : null);
    put(body,
      h('div', { class: 'meter' }, h('i', { style: `width:${pct(pos, fragen.length)}%` })),
      frageKarte(q, { sofort: !test, gewaehlt: antw[q.id], onWahl: i => { if (!test && antw[q.id] != null) return; antw[q.id] = i; if (test) sichern(); else { merken(q, i === q.s); speichern(); } } }),
      h('div', { class: 'row', style: 'margin-top:12px' },
        pos > 0 && test ? h('button', { class: 'btn', onclick: () => { pos--; zeigeFrage(); } }, '← Zurück') : null,
        h('button', { class: 'btn primary', onclick: () => { if (pos + 1 < fragen.length) { pos++; zeigeFrage(); } else fertig(); } },
          pos + 1 < fragen.length ? 'Weiter →' : 'Fertig'),
        test ? h('button', { class: 'btn', onclick: () => { if (confirm('Probetest jetzt abgeben?')) fertig(); } }, 'Abgeben') : null));
  };
  // Übung: merken() läuft beim Antworten; im Probetest erst in fertig()
  put(root, zurueck(), kopf, body);
  if (test) {
    tick();
    timer = setInterval(() => { rest--; tick(); if (rest <= 0) fertig(); else if (rest % 5 === 0) sichern(); }, 1000);
    // Beim Verlassen der Ansicht anhalten, sonst schriebe der Test später in eine andere Seite
    const lauf = timer;
    window.addEventListener('hashchange', () => { clearInterval(lauf); sichern(); }, { once: true });
  }
  zeigeFrage();
}

function katalogEintrag(q, gewaehlt) {
  const mitBild = bild_fragen(q);
  return h('div', { class: 'card ebt-item' },
    h('div', { class: 'muted small' }, q.l ? LAENDER[q.l] + ' · ' + q.id : q.id),
    h('p', { class: 'ebt-q' }, q.q),
    !mitBild && q.im && q.im.length ? bild(q.im[0], 'ebt-small') : null,
    gewaehlt != null ? h('p', { class: gewaehlt === q.s ? 'verdict ok' : 'verdict bad' },
      gewaehlt === q.s ? 'Richtig' : 'Deine Antwort: ' + (mitBild ? 'Bild ' + (gewaehlt + 1) : q.o[gewaehlt])) : null,
    h('p', {}, h('b', {}, '✔ '), mitBild ? 'Bild ' + (q.s + 1) : q.o[q.s]),
    mitBild ? h('div', { class: 'ebt-opts bild' }, q.im.map((f, i) => h('div', { class: 'btn' + (i === q.s ? ' right' : '') }, bild(f), 'Bild ' + (i + 1)))) : null,
    h('p', { class: 'cue' }, q.es[0]), h('p', { class: 'cue' }, '➜ ' + q.es[1]));
}

function katalog(root) {
  const liste = h('div');
  const suche = h('input', { type: 'search', placeholder: 'Suchen (Deutsch oder Español)', 'aria-label': 'Suche' });
  const zeige = () => {
    const t = suche.value.trim().toLowerCase();
    const f = FRAGEN.filter(q => !t || (q.q + ' ' + q.o.join(' ') + ' ' + q.es.join(' ')).toLowerCase().includes(t)).slice(0, 60);
    put(liste, f.map(q => katalogEintrag(q)), f.length === 60 ? h('p', { class: 'muted' }, 'Nur die ersten 60 – verfeinere die Suche.') : null);
  };
  suche.addEventListener('input', zeige);
  put(root, zurueck(), h('h1', {}, '📚 Katalog'), suche, liste);
  zeige();
}

function start(root) {
  const fehler = FRAGEN.filter(q => offenerFehler(q.id));
  const gesehen = allg().filter(q => E.st[q.id]).length;
  const sel = h('select', { 'aria-label': 'Bundesland', onchange: e => { E.land = e.target.value; speichern(); start(root); } },
    Object.entries(LAENDER).map(([k, v]) => h('option', { value: k, selected: k === E.land }, v)));
  const kachel = (emo, titel, sub, m, n) => h('a', { class: 'card c-geschichte', href: '#/einbuergerung?m=' + m, style: 'text-decoration:none;color:inherit' },
    h('h3', {}, h('span', { class: 'emo' }, emo), titel, n != null ? ` (${n})` : ''), h('div', { class: 'muted small' }, sub));
  const hist = E.ex.slice(-6).reverse().map(x => h('div', { class: 'row small' },
    new Date(x.t).toLocaleDateString('de-DE'), ' · ', h('b', {}, `${x.ok}/${x.n}`), x.ok >= BESTANDEN ? ' ✅' : ' ❌'));
  put(root,
    h('h1', {}, '🇩🇪 Einbürgerungstest'),
    h('p', { class: 'muted' }, '33 Fragen, 60 Minuten, bestanden ab 17. Fragen: BAMF-Gesamtfragenkatalog (07.05.2025). La ayuda en español es propia, no oficial.'),
    h('div', { class: 'field' }, h('label', {}, 'Dein Bundesland (3 von 33 Fragen)'), sel),
    h('p', { class: 'muted small' }, `${gesehen} von ${allg().length} allgemeinen Fragen gesehen.`),
    h('div', { class: 'grid' },
      E.lauf ? kachel('⏯️', 'Probetest fortsetzen', `Frage ${E.lauf.pos + 1} von ${E.lauf.ids.length} · noch ${Math.ceil(E.lauf.rest / 60)} Min.`, 'weiter') : null,
      kachel('📝', 'Probetest', '33 Fragen, Zeit, Auswertung am Ende', 'test'),
      kachel('🔁', 'Meine Fehler', 'Weg nach 2 richtigen Antworten in Folge', 'fehler', fehler.length),
      kachel('⚡', '10 schnelle Fragen', 'Zuerst die ungesehenen', 'zehn'),
      kachel('🗺️', LAENDER[E.land], 'Die 10 Landesfragen', 'land'),
      kachel('📚', 'Katalog', 'Alle Fragen mit Lösung und Suche', 'katalog')),
    hist.length ? [h('h2', {}, 'Letzte Tests'), hist] : null);
}

export async function einbuergerungView(root, _arg, params) {
  clearInterval(timer);
  put(root, h('p', { class: 'muted' }, 'Lädt …'));
  const nav = navNow();
  try { await laden(); } catch (e) { put(root, h('p', {}, 'Die Fragen konnten nicht geladen werden: ' + e.message)); return; }
  if (nav !== navNow()) return;   // inzwischen ist eine andere Seite offen
  E = lesen();
  const m = params.m;
  FRAGEN.forEach(q => delete q._reihe);
  if (m === 'weiter' && E.lauf) {
    const f = E.lauf.ids.map(id => FRAGEN.find(q => q.id === id)).filter(Boolean);
    return runde(root, f, { titel: 'Probetest', test: true, stand: E.lauf });
  }
  if (m === 'test') return runde(root, shuffle([...shuffle(allg()).slice(0, 30), ...shuffle(landFragen(E.land)).slice(0, 3)]), { titel: 'Probetest', test: true });
  if (m === 'fehler') {
    const f = shuffle(FRAGEN.filter(q => offenerFehler(q.id))).slice(0, 20);
    return f.length ? runde(root, f, { titel: 'Fehler' }) : put(root, zurueck(), h('p', {}, '🎉 Keine offenen Fehler.'));
  }
  if (m === 'zehn') {
    const a = allg(), neu = shuffle(a.filter(q => !E.st[q.id])), alt = shuffle(a.filter(q => E.st[q.id]));
    return runde(root, [...neu, ...alt].slice(0, 10), { titel: 'Schnell' });
  }
  if (m === 'land') return runde(root, shuffle(landFragen(E.land)), { titel: LAENDER[E.land] });
  if (m === 'katalog') return katalog(root);
  start(root);
}
