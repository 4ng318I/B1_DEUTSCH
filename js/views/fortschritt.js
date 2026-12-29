// Fortschritt. Gemessen wird alles, was die App prüft – aus allen Quellen (Üben, Geschichte, Kasus):
//  1. Heute: fällige Aufgaben (Leitner) und der Hinweis auf das Schwächste von heute
//  2. Quellen im Überblick (Anrufe nur als Selbsteinschätzung, ohne Quote)
//  3. Beherrschung pro Thema: jede Regel mit Ampel über die letzten 20 Versuche und Tendenz
//  4. Deklination im Detail: Fall × Genus und Wortart (aus den Etiketten der Aufgaben)
//  5. Meine Fehler: letzte Fehler mit eigener Antwort, Lösung und Regel; filtern und wiederholen
//  6. Geschichte pro Kapitel: Ergebnis und schwache Themen
//  7. Themen, Artikel und Gespräche: eigener Plan, eigene Zahlen – getrennt von den gemessenen Quoten
//  8. Verlauf pro Übungstyp, weitere Schwachstellen, Anrufe (selbst eingeschätzt)
import { h, pct, add, put } from '../dom.js';
import { C, blockById, NEUE_TYPEN } from '../content.js';
import { S, kapState, removeExtra } from '../store.js';
import { lineChart, hbars, stack, legend } from '../charts.js';
import { L, T } from '../i18n.js';
import { uebeListe, hinweisBox } from './session.js';
import { themenInfo } from './themen.js';
import { artikelInfo } from './artikel.js';
import { gespraecheInfo } from './gespraeche.js';
import { kapOffen } from '../kapitel.js';
import {
  LETZTE, WENIG, QUELLEN, FALL, GENUS, WORTART, alleItems, quelle, eintraege, kennzahl, ampel, ampelKlasse, pfeil,
  pfeilText, nachRegel, nachEtikett, faellig, itemsZuRegel, itemsZuEtikett, regelTitel, loesung
} from '../auswertung.js';

const TYPEN = [['satzbau', 'var(--s1)'], ['konnektor', 'var(--s2)'], ['luecke', 'var(--s3)'], ['detektiv', '#9cc33b'],
  ...NEUE_TYPEN.map(t => [t, `var(--t-${t})`])];
const SELBST = [
  { val: 2, label: '✓ Saß', color: 'var(--good)' },
  { val: 1, label: '~ Fast', color: 'var(--warn)' },
  { val: 0, label: '✗ Noch nicht', color: 'var(--crit)' }
];
const QNAME = Object.fromEntries(QUELLEN.map(([id, name, emo]) => [id, emo + ' ' + name]));
const proz = q => (q == null ? '–' : Math.round(q * 100) + ' %');
const datum = t => { const d = new Date(t); return `${d.getDate()}.${d.getMonth() + 1}.`; };

// Eine Zeile mit Ampel, Balken, Zahlen, Tendenz und Übungsknopf
function zeile(label, k, sub, items, titel) {
  return h('div', { class: 'azeile ' + ampelKlasse(k.q) },
    h('span', { class: 'amp', title: k.q == null ? 'keine Daten' : proz(k.q) }, ampel(k.q)),
    h('div', { class: 'at' }, h('div', {}, label),
      h('div', { class: 'muted small' }, [sub, k.n === 1 ? '1 Versuch' : k.n ? `letzte ${k.n} Versuche` : null, k.wenig && k.n ? 'wenig Daten' : null].filter(Boolean).join(' · '))),
    h('div', { class: 'track' }, h('i', { style: `width:${k.q == null ? 0 : Math.round(k.q * 100)}%` })),
    h('span', { class: 'num' }, k.n ? `${k.ok}/${k.n}` : '–', k.trend ? h('span', { class: 'trend ' + k.trend, title: pfeilText(k.trend) }, ' ' + pfeil(k.trend)) : null),
    items && items.length ? h('button', { class: 'btn small', onclick: () => uebeListe(items, titel || label) }, 'Üben') : h('span', {}));
}

export function fortschrittView(root) {
  const E = eintraege();
  add(root, h('h1', {}, '📈 ', L('fortschritt')),
    h('p', { class: 'muted small' }, `Hier zählt alles, was du übst: Üben, Geschichte und Kasus. Ampeln und Quoten beziehen sich auf die letzten ${LETZTE} Versuche, damit du siehst, ob du besser wirst. 🔴 unter 60 % · 🟡 60–80 % · 🟢 über 80 % · ↑↓ Tendenz.`));
  heute(root);
  quellen(root, E);
  eigene(root);
  themen(root, E);
  deklination(root, E);
  fehler(root, E);
  extras(root);
  kapitel(root, E);
  verlauf(root);
  weitere(root);
  anrufe(root);
}

// ---------- 1. Heute ----------
function heute(root) {
  const due = faellig();
  const pro = QUELLEN.map(([id, name]) => [name, due.filter(i => quelle(i) === id).length]).filter(([, n]) => n);
  add(root, h('div', { class: 'card heute' },
    h('h2', { style: 'margin-top:0' }, '🔁 Heute wiederholen'),
    h('p', {}, due.length ? `${due.length} Aufgaben sind heute fällig (Leitner): ${pro.map(([n, c]) => `${n} ${c}`).join(' · ')}.`
      : 'Heute ist nichts fällig. 🎉'),
    due.length ? h('button', { class: 'btn primary', onclick: () => uebeListe(due, 'Fällige Aufgaben') }, '▶ Wiederholung starten') : null,
    hinweisBox()));
}

// ---------- Themen, Artikel und Gespräche ----------
// Sie haben einen eigenen Plan (Kasten bzw. Phasen) und keine gemessene Quote;
// sie stehen darum in einem eigenen Abschnitt und fließen in nichts oben ein.
function eigene(root) {
  const box = h('div', { class: 'grid' }, h('p', { class: 'muted small' }, 'Lädt …'));
  add(root, h('h2', {}, '🌍 Themen, 🏷️ Artikel und 💬 Gespräche'),
    h('p', { class: 'muted small' }, 'Eigener Plan, eigene Zahlen: Sie zählen nicht in die Quoten und Ampeln oben.'),
    box);
  Promise.all([themenInfo(), gespraecheInfo(), artikelInfo()]).then(([t, g, a]) => put(box,
    h('div', { class: 'card' },
      h('h3', {}, h('span', { class: 'emo' }, '🌍'), 'Themen'),
      h('div', { class: 'meter' }, h('i', { style: `width:${pct(t.gesamt - t.neu, t.gesamt)}%` })),
      h('div', { class: 'muted small' }, `${t.gesamt - t.neu} von ${t.gesamt} Aufgaben gesehen · ${t.faellig} fällig · heute ${t.heute} · Serie ${t.serie} Tag(e)`),
      h('div', { class: 'row', style: 'margin-top:8px' }, h('a', { class: 'btn small', href: '#/themen' }, 'Zu den Themen'))),
    h('div', { class: 'card' },
      h('h3', {}, h('span', { class: 'emo' }, '🏷️'), 'Artikel'),
      h('div', { class: 'meter' }, h('i', { style: `width:${pct(a.sitzt, a.gesamt)}%` })),
      h('div', { class: 'muted small' }, `${a.sitzt} von ${a.gesamt} Wörtern sitzen · ${a.faellig} fällig · ${a.schwach} schwach · heute ${a.heute} · Serie ${a.serie} Tag(e)`),
      h('div', { class: 'row', style: 'margin-top:8px' }, h('a', { class: 'btn small', href: '#/artikel' }, 'Zu den Artikeln'))),
    h('div', { class: 'card' },
      h('h3', {}, h('span', { class: 'emo' }, '💬'), 'Gespräche'),
      h('div', { class: 'meter' }, h('i', { style: `width:${pct(g.sitzt, g.gesamt)}%` })),
      h('div', { class: 'muted small' }, `${g.sitzt} von ${g.gesamt} Gesprächen sitzen · ${g.faellig} Wiederholung(en) fällig · heute ${g.heute} Runde(n) · Serie ${g.serie} Tag(e)`),
      h('div', { class: 'row', style: 'margin-top:8px' }, h('a', { class: 'btn small', href: '#/gespraeche' }, 'Zu den Gesprächen')))))
    .catch(() => put(box, h('p', { class: 'muted small' }, 'Diese Zahlen konnten nicht geladen werden.')));
}

// ---------- 2. Quellen ----------
function quellen(root, E) {
  const items = alleItems();
  const zuege = Object.values(S.anrufe);
  add(root, h('div', { class: 'tiles', style: 'margin-top:14px' },
    QUELLEN.map(([id, name, emo]) => {
      const es = E.filter(e => quelle(e.it) === id);
      const all = items.filter(i => quelle(i) === id);
      const seen = all.filter(i => S.items[i.key]).length;
      const k = kennzahl(es);
      return h('div', { class: 'card src c-' + (id === 'ueben' ? 'gemischt' : id) },
        h('div', { class: 'lab' }, emo + ' ' + name),
        h('div', { class: 'big' }, proz(k.q)),
        h('div', { class: 'muted small' }, es.length ? `${es.length} Antworten · letzte ${k.n}: ${k.ok} richtig` : 'noch nicht geübt'),
        h('div', { class: 'muted small' }, `${seen} von ${all.length} Aufgaben gesehen`));
    }),
    h('div', { class: 'card src c-anruf' },
      h('div', { class: 'lab' }, '📞 Anrufe'),
      h('div', { class: 'big' }, String(zuege.length)),
      h('div', { class: 'muted small' }, 'Gesprächszüge geübt'),
      h('div', { class: 'muted small' }, 'Selbsteinschätzung, ohne Quote (unten)'))));
}

// ---------- 3. Beherrschung pro Thema ----------
function themen(root, E) {
  const box = h('div', {});
  let filter = '';
  const draw = () => {
    const es = filter ? E.filter(e => quelle(e.it) === filter) : E;
    const by = nachRegel(es);
    const rows = C.grammatik.map(g => ({ g, k: kennzahl(by.get(g.id) || []) }));
    const geuebt = rows.filter(r => r.k.n).sort((a, b) => a.k.q - b.k.q || b.k.n - a.k.n);
    const nie = rows.filter(r => !r.k.n);
    put(box,
      h('div', { class: 'tabs', style: 'margin:8px 0' }, [['', 'Alle'], ...QUELLEN.map(([id, n, e]) => [id, e + ' ' + n])].map(([id, n]) =>
        h('button', { class: 'btn small' + (filter === id ? ' on' : ''), onclick: () => { filter = id; draw(); } }, n))),
      geuebt.length ? h('div', { class: 'card' }, geuebt.map(({ g, k }) => zeile(g.titel,
        k, g.kasus ? '🔍 Kasus' : g.kap ? '📖 Geschichte' : null, itemsZuRegel(g.id)))) : h('p', { class: 'muted small' }, 'Noch keine Antworten.'),
      nie.length ? h('details', {}, h('summary', { class: 'small' }, `Noch nicht geübt (${nie.length})`),
        h('ul', { class: 'small' }, nie.map(({ g }) => h('li', {}, g.titel)))) : null);
  };
  add(root, h('h2', {}, '🚦 Beherrschung pro Thema'),
    h('p', { class: 'muted small' }, `Alle Regeln, die schwächsten zuerst. Jede Antwort zählt für die Regeln ihres Satzes, egal ob aus Üben, Geschichte oder Kasus. Unter ${WENIG} Versuchen steht „wenig Daten“.`),
    box);
  draw();
}

// ---------- 4. Deklination im Detail ----------
function deklination(root, E) {
  const es = E.filter(e => (e.it.s.tags || []).length);
  add(root, h('h2', {}, '🔬 Deklination im Detail'));
  if (!es.length) {
    add(root, h('p', { class: 'muted small' }, 'Noch keine Antworten zu Artikeln, Endungen oder Pronomen.'));
    return;
  }
  const zelle = nachEtikett(es, t => t.fall + ' ' + (t.genus || '-'));
  const spalten = [...Object.keys(GENUS), ...(es.some(e => e.it.s.tags.some(t => !t.genus)) ? ['-'] : [])];
  const felder = [];
  const tab = h('table', { class: 'dm' },
    h('tr', {}, h('th', {}), spalten.map(g => h('th', {}, g === '-' ? 'ohne Genus' : GENUS[g]))),
    Object.keys(FALL).map(f => h('tr', {}, h('th', {}, FALL[f]), spalten.map(g => {
      const list = zelle.get(f + ' ' + g);
      if (!list) return h('td', { class: 'a-0' }, '–');
      const k = kennzahl(list);
      felder.push({ f, g, k });
      return h('td', { class: ampelKlasse(k.q), title: `${FALL[f]} ${g === '-' ? '' : GENUS[g]}: ${k.ok}/${k.n}` },
        h('button', { class: 'zelle', onclick: () => uebeListe(itemsZuEtikett(f, g === '-' ? null : g), `${FALL[f]} ${g === '-' ? '' : GENUS[g]}`) },
          `${k.ok}/${k.n}`, k.wenig ? h('span', { class: 'wenig' }, '*') : null));
    }))));
  const schwach = felder.filter(x => x.k.q < 0.8).sort((a, b) => a.k.wenig - b.k.wenig || a.k.q - b.k.q || b.k.n - a.k.n).slice(0, 3);
  const byArt = nachEtikett(es, t => t.wortart);
  add(root,
    schwach.length ? h('div', { class: 'note' }, h('strong', {}, 'Am schwächsten: '),
      schwach.map((x, i) => [i ? ' · ' : '', `${FALL[x.f]} ${x.g === '-' ? '(ohne Genus)' : GENUS[x.g]}: ${x.k.ok}/${x.k.n} ${ampel(x.k.q)}`])) : null,
    h('div', { class: 'card ktab' }, tab,
      h('p', { class: 'muted small' }, `Fall × Genus über die letzten ${LETZTE} Versuche je Feld. Antippen, um genau das zu üben. * = wenig Daten.`)),
    h('h3', {}, 'Nach Wortart'),
    h('div', { class: 'card' }, Object.keys(WORTART).filter(w => byArt.has(w)).map(w => {
      const k = kennzahl(byArt.get(w));
      return zeile(WORTART[w], k, null, itemsZuEtikett(null, null, w));
    })));
}

// ---------- 5. Meine Fehler ----------
function fehler(root, E) {
  const falsch = E.filter(e => !e.ok).reverse();
  add(root, h('h2', {}, '❌ Meine Fehler'));
  if (!falsch.length) { add(root, h('p', { class: 'muted small' }, 'Noch keine Fehler. 🎉')); return; }
  const regelnVon = e => (e.r ? [e.r] : e.it.s.gram);
  const regeln = [...new Set(falsch.flatMap(regelnVon))];
  const box = h('div', {});
  let regel = '', zeigen = 10;
  const draw = () => {
    const list = regel ? falsch.filter(e => regelnVon(e).includes(regel)) : falsch;
    const items = [...new Map(list.map(e => [e.it.key, e.it])).values()];
    put(box,
      h('div', { class: 'row' },
        h('select', { 'aria-label': 'Thema', onchange: ev => { regel = ev.target.value; zeigen = 10; draw(); } },
          h('option', { value: '' }, `Alle Themen (${falsch.length})`),
          regeln.map(g => h('option', { value: g, selected: g === regel }, regelTitel(g)))),
        h('button', { class: 'btn primary', onclick: () => uebeListe(items, 'Meine Fehler', true) },
          `🔁 Diese Fehler wiederholen (${Math.min(items.length, 20)})`)),
      h('ul', { class: 'plain meine' }, list.slice(0, zeigen).map(e => h('li', {},
        h('div', {}, e.it.s.de),
        h('div', { class: 'small' }, h('span', { class: 'deine' }, 'Deine Antwort: ', e.a || (e.m ? 'nicht gespeichert (ältere Antwort)' : '–')),
          ' · ', h('span', { class: 'richtig' }, 'Richtig: ', loesung(e.it))),
        h('div', { class: 'muted small' }, `${datum(e.t)} · ${QNAME[quelle(e.it)]} · ${T(e.it.typ)} · `
          + (e.r ? 'Fehler: ' + regelTitel(e.r) : e.it.s.gram.map(regelTitel).join(', ')))))),
      list.length > zeigen ? h('div', { class: 'row', style: 'margin-top:8px' },
        h('span', { class: 'muted small' }, `Gezeigt: die letzten ${zeigen} von ${list.length}.`),
        h('button', { class: 'btn small', onclick: () => { zeigen += 20; draw(); } }, 'Mehr zeigen')) : null);
  };
  add(root, box);
  draw();
}

// ---------- 5b. Eigene Antworten (freie Eingabe, selbst als korrekt markiert) ----------
function extras(root) {
  const byKey = new Map(C.items.map(i => [i.key, i]));
  const list = Object.entries(S.extras).flatMap(([k, l]) => l.map(e => ({ it: byKey.get(k), ...e }))).filter(e => e.it)
    .sort((a, b) => (b.d || '').localeCompare(a.d || ''));
  if (!list.length) return;
  const box = h('ul', { class: 'plain meine extras' });
  const draw = () => put(box, list.map(e => h('li', {},
    h('div', {}, e.a),
    h('div', { class: 'small' }, h('span', { class: 'richtig' }, 'Modell: ', e.it.s.modelo)),
    h('div', { class: 'muted small' }, `${e.d} · ${T(e.it.typ)} · `,
      h('button', { class: 'btn small', onclick: () => { removeExtra(e.it.key, e.a); list.splice(list.indexOf(e), 1); draw(); } },
        'Doch nicht richtig – entfernen')))));
  add(root, h('h2', {}, '✍️ Eigene Antworten'),
    h('p', { class: 'muted small' }, 'Antworten, die nicht in der Liste standen und die du als korrekt markiert hast. '
      + 'Sie zählen beim nächsten Mal als richtig. Bitte bei Gelegenheit prüfen lassen.'), box);
  draw();
}

// ---------- 6. Geschichte pro Kapitel ----------
function kapitel(root, E) {
  if (!C.kapitel.length) return;
  add(root, h('h2', {}, '📖 Geschichte pro Kapitel'),
    h('div', { class: 'card' }, C.kapitel.map(k => {
      const st = kapState(k.id);
      const es = E.filter(e => e.it.s.kap === k.id);
      const by = nachRegel(es);
      const schwach = [...by].map(([g, l]) => ({ g, k: kennzahl(l) })).filter(x => x.k.q < 0.8).sort((a, b) => a.k.q - b.k.q).slice(0, 4);
      const ges = kennzahl(es);
      return h('div', { class: 'kzeile' },
        h('div', { class: 'kt' }, h('a', { href: '#/kapitel/' + k.id }, `${k.emoji} Kap. ${k.nr}: ${k.titel}`),
          h('div', { class: 'muted small' }, !kapOffen(k) ? '🔒 noch gesperrt'
            : `${st.bestanden ? '✅ bestanden' : st.versuche ? '🔁 noch nicht bestanden' : es.length ? '▶ angefangen' : '🆕 neu'}`
              + (st.versuche ? ` · bestes Ergebnis ${proz(st.best)}` : '') + (es.length ? ` · ${es.length} Antworten` : ''))),
        h('div', { class: 'big2 ' + ampelKlasse(ges.q) }, es.length ? `${ampel(ges.q)} ${proz(ges.q)}` : '–'),
        h('div', { class: 'chips' }, schwach.map(x => h('button', { class: 'chip ' + ampelKlasse(x.k.q), title: `${x.k.ok}/${x.k.n}`,
          onclick: () => uebeListe(itemsZuRegel(x.g), regelTitel(x.g)) }, `${ampel(x.k.q)} ${regelTitel(x.g)} ${x.k.ok}/${x.k.n}`))));
    })));
}

// ---------- 7. Verlauf pro Übungstyp ----------
function verlauf(root) {
  const items = alleItems();
  add(root, h('h2', {}, '📏 ', L('gemessen')),
    h('p', { class: 'muted small' }, T('gemessen_hinweis')),
    h('div', { class: 'tiles' }, TYPEN.map(([t, color]) => {
      const all = items.filter(i => i.typ === t);
      let n = 0, ok = 0, seen = 0;
      for (const i of all) { const p = S.items[i.key]; if (p) { seen++; n += p.n; ok += p.ok; } }
      return h('div', { class: 'card tile c-' + t },
        h('div', { class: 'lab' }, h('i', { class: 'dot', style: 'background:' + color }), T(t)),
        h('div', { class: 'big' }, n ? pct(ok, n) + ' %' : '–'),
        h('div', { class: 'muted small' }, `${ok} von ${n} Versuchen richtig`),
        h('div', { class: 'muted small' }, `${seen} von ${all.length} Aufgaben gesehen`));
    })));
  const dates = Object.keys(S.tage).filter(d => TYPEN.some(([t]) => S.tage[d][t])).sort().slice(-30);
  add(root, h('h3', {}, '📊 Trefferquote pro Übungstag'));
  if (dates.length === 1) {
    add(root, h('p', { class: 'muted small' }, 'Ab dem zweiten Übungstag erscheint hier der Verlauf.'));
  } else if (dates.length) {
    const lab = d => d.slice(8) + '.' + d.slice(5, 7) + '.';
    const mit = TYPEN.filter(([t]) => dates.some(d => S.tage[d][t])); // nur Typen mit Antworten im Zeitraum
    const series = mit.map(([t, color]) => ({
      name: T(t), color,
      vals: dates.map(d => { const v = S.tage[d][t]; return v ? { n: v[0], ok: v[1], p: pct(v[1], v[0]) } : null; })
    }));
    add(root, h('div', { class: 'card' },
      legend(series.map(s => ({ label: s.name, color: s.color }))),
      lineChart({ days: dates.map(lab), series }),
      h('details', {}, h('summary', { class: 'small' }, 'Als Tabelle'),
        h('table', { class: 't' },
          h('tr', {}, h('th', {}, 'Tag'), mit.map(([t]) => h('th', {}, T(t)))),
          dates.map(d => h('tr', {}, h('td', {}, lab(d)),
            mit.map(([t]) => { const v = S.tage[d][t]; return h('td', {}, v ? `${v[1]}/${v[0]}` : '–'); })))))));
  } else add(root, h('p', { class: 'muted small' }, 'Noch keine Übungstage.'));
}

// ---------- Weitere Schwachstellen (alle Quellen, ohne Mindestzahl) ----------
function weitere(root) {
  const konn = {}, rek = {}, block = {};
  const plus = (map, key, p) => { const a = map[key] || (map[key] = { n: 0, ok: 0 }); a.n += p.n; a.ok += p.ok; };
  for (const it of alleItems()) {
    const p = S.items[it.key];
    if (!p) continue;
    plus(block, it.s.block, p);
    if (it.typ === 'konnektor') plus(konn, it.s.chunks[it.s.konnektor.i].toLowerCase(), p);
    else if (it.typ === 'luecke' && it.s.luecke.lemma) plus(rek, it.s.luecke.lemma, p);
  }
  const blockName = b => (b === 'geschichte' ? '📖 Geschichte' : b === 'kasus' ? '🔍 Kasus' : (blockById(b) || { titel: b }).titel);
  const rows = (map, labelOf) => Object.entries(map)
    .map(([k, a]) => ({ label: labelOf(k) + (a.n < WENIG ? ' (wenig Daten)' : ''), p: pct(a.ok, a.n), note: `${a.ok}/${a.n}` }))
    .sort((a, b) => a.p - b.p).slice(0, 10);
  add(root, h('h2', {}, '🎯 ', L('schwachstellen')));
  for (const [title, r] of [['Nach Konnektor', rows(konn, k => k)], ['Nach Verb + Präposition', rows(rek, k => k)], ['Nach Bereich', rows(block, blockName)]]) {
    add(root, h('h3', {}, title), r.length ? h('div', { class: 'card' }, hbars(r)) : h('p', { class: 'muted small' }, 'Noch keine Antworten.'));
  }
  add(root, h('p', { class: 'muted small' }, 'Gesamtquote aller Versuche, schwach nach stark, höchstens zehn Einträge pro Liste.'));
}

// ---------- Anrufe: selbst eingeschätzt ----------
function anrufe(root) {
  add(root, h('h2', {}, '🗣️ ', L('selbst')),
    h('p', { class: 'note' }, T('selbst_hinweis')));
  const all = Object.values(S.anrufe);
  if (!all.length) { add(root, h('p', { class: 'muted small' }, 'Noch kein Anruf geübt.')); return; }
  const count = val => all.filter(a => a.last === val).length;
  add(root,
    h('div', { class: 'card' },
      h('div', { class: 'small' }, `Letzte Einschätzung über ${all.length} geübte Gesprächszüge`),
      legend(SELBST.map(s => ({ label: `${s.label}: ${count(s.val)}`, color: s.color }))),
      stack(SELBST.map(s => ({ n: count(s.val), color: s.color, label: s.label })))),
    h('h3', {}, '📞 Pro Anruf'),
    h('div', { class: 'card' }, C.anrufe.map(a => {
      const mine = a.turns.map((t, i) => (t.wer === 'ich' ? (S.anrufe[a.id + ':' + i] || null) : undefined)).filter(x => x !== undefined);
      const done = mine.filter(Boolean);
      const parts = SELBST.map(s => ({ n: done.filter(m => m.last === s.val).length, color: s.color, label: s.label }));
      parts.push({ n: mine.length - done.length, color: 'var(--surface-2)', label: 'Noch nicht geübt' });
      return h('div', { style: 'padding:8px 0' },
        h('div', { class: 'small', style: 'display:flex;justify-content:space-between;gap:8px' },
          h('a', { href: '#/anruf/' + a.id }, a.titel),
          h('span', { class: 'muted' }, parts.slice(0, 3).map(p => p.n).join(' / ') + ` von ${mine.length}`)),
        stack(parts));
    }),
    h('div', { class: 'muted small' }, 'Zahlen: Saß / Fast / Noch nicht')));
}
