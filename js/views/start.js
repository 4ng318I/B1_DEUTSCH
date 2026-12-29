import { h, pct, rerender, add, put } from '../dom.js';
import { C, NEUE_TYPEN } from '../content.js';
import { S, save } from '../store.js';
import { pool } from '../scheduler.js';
import { hatDeutscheStimme, KEINE_STIMME } from '../speech.js';
import { aktuellesKapitel, naechster, href, schrittText } from '../kapitel.js';
import { L, T, G } from '../i18n.js';
import { aktuelleStufe, stufeStatus } from '../kasus.js';
import { stufeState } from '../store.js';
import { themenInfo } from './themen.js';
import { gespraecheInfo } from './gespraeche.js';

export const TYP_EMOJI = { '': '🎲', satzbau: '🧩', konnektor: '🔗', luecke: '✏️', detektiv: '🔍',
  natuerlich: '🌿', fehler: '🐞', umformen: '🔄', kurz: '✂️', cloze: '📄', diktat: '🎧' };

function stats(items) {
  let seen = 0, n = 0, ok = 0;
  for (const i of items) { const p = S.items[i.key]; if (p) { seen++; n += p.n; ok += p.ok; } }
  return { seen, total: items.length, n, ok };
}

const statLine = st => `${st.seen} von ${st.total} gesehen` + (st.n ? ` · ${pct(st.ok, st.n)} % richtig` : '');

// Einstieg in die Geschichte: das Kapitel, an dem man gerade arbeitet
function geschichteKarte() {
  const k = aktuellesKapitel();
  if (!k) return null;
  const schritt = naechster(k);
  return [h('h2', {}, '📖 ', L('geschichte')),
    h('div', { class: 'card c-geschichte' },
      h('div', { class: 'muted small' }, C.index.geschichte.titel),
      h('h3', {}, h('span', { class: 'emo' }, k.emoji), `Kapitel ${k.nr}: ${k.titel}`),
      h('div', { class: 'row', style: 'margin-top:10px' },
        h('a', { class: 'btn primary', href: href(k, schritt) }, schrittText(k, schritt)),
        h('a', { class: 'btn', href: '#/geschichte' }, 'Alle Kapitel')))];
}

// Hervorgehobener Einstieg ins Kasus-Training: die Stufe, an der man gerade arbeitet
function kasusKarte() {
  const st = C.kasus && aktuelleStufe();
  if (!st) return null;
  const z = stufeState(st.id);
  return [h('h2', {}, '🔍 ', L('kasus')),
    h('div', { class: 'card c-kasus kasus-start' },
      h('div', { class: 'muted small' }, C.kasus.titel + ' · ' + T('kasus_kurz')),
      h('h3', {}, h('span', { class: 'emo' }, st.emoji), `Stufe ${st.nr}: ${st.titel}`),
      h('div', { class: 'meter' }, h('i', { style: `width:${pct(z.best * 100, 100)}%` })),
      h('div', { class: 'muted small' }, stufeStatus(st)),
      h('div', { class: 'row', style: 'margin-top:10px' },
        h('a', { class: 'btn primary', href: `#/kasus/${st.id}?ueben=1` }, '▶ Runde starten'),
        h('a', { class: 'btn', href: '#/kasus/' + st.id }, '🧠 Erklärung'),
        h('a', { class: 'btn', href: '#/kasus' }, 'Alle Stufen')))];
}

export function startView(root) {
  const runde = h('div', { class: 'row' }, h('span', { class: 'muted' }, '⏱️ ' + T('rundenlaenge') + ':'),
    [5, 10, 20].map(n => h('button', { class: 'btn' + (S.settings.runde === n ? ' on' : ''),
      onclick: () => { S.settings.runde = n; save(); rerender(); } }, n + ' ' + T('aufgaben'))));

  const typBtn = (typ, key) => {
    const st = stats(pool({ typ }));
    return h('a', { class: 'card c-' + (typ || 'gemischt'), href: '#/ueben' + (typ ? '?typ=' + typ : ''), style: 'text-decoration:none;color:inherit' },
      h('h3', {}, h('span', { class: 'emo' }, TYP_EMOJI[typ]), L(key)),
      h('div', { class: 'meter' }, h('i', { style: `width:${pct(st.seen, st.total)}%` })),
      h('div', { class: 'muted small' }, statLine(st)));
  };

  // Tägliche Themen-Runde: füllt sich, sobald themen.json geladen ist
  const tagesKarte = h('div');
  themenInfo().then(i => {
    const offen = i.heute < 10;
    put(tagesKarte, h('div', { class: 'card c-geschichte' },
      h('h3', {}, h('span', { class: 'emo' }, '📅'), 'Tägliche Themen-Runde'),
      h('div', { class: 'muted small' }, `Heute ${i.heute}/10 · ${i.faellig} fällig · Serie ${i.serie} Tag(e)`),
      h('div', { class: 'row', style: 'margin-top:10px' },
        h('a', { class: offen ? 'btn primary' : 'btn', href: '#/themen?heute=1' }, offen ? '▶ Heute üben' : '✅ Noch eine Runde'),
        h('a', { class: 'btn', href: '#/themen' }, 'Themen'))));
  }).catch(() => {});

  // Tägliche Gesprächsrunde: Wiederholungen zuerst, danach das Gespräch, an dem gerade gearbeitet wird
  const gespraechKarte = h('div');
  gespraecheInfo().then(i => {
    const ziel = i.aktuell;   // die älteste fällige Wiederholung, sonst das aktuelle Gespräch
    put(gespraechKarte, h('div', { class: 'card c-geschichte' },
      h('h3', {}, h('span', { class: 'emo' }, '💬'), 'Gespräche heute'),
      h('div', { class: 'muted small' }, `${i.faellig} Wiederholung(en) · ${i.sitzt} von ${i.gesamt} sitzen · Serie ${i.serie} Tag(e)`),
      h('div', { class: 'row', style: 'margin-top:10px' },
        ziel ? h('a', { class: 'btn primary', href: `#/gespraeche/${ziel.thema}?g=${ziel.id}&ph=${ziel.ph}` },
          (ziel.wdh ? '🔁 ' : '▶ ') + ziel.titel) : null,
        h('a', { class: 'btn', href: '#/gespraeche' }, 'Alle Gespräche'))));
  }).catch(() => {});

  add(root,
    h('h1', {}, '👋 ', L('start_titel')),
    runde,
    h('div', { class: 'grid', style: 'margin-top:14px' },
      typBtn('', 'gemischt'), typBtn('satzbau', 'satzbau'), typBtn('konnektor', 'konnektor'), typBtn('luecke', 'luecke'),
      NEUE_TYPEN.filter(t => t !== 'diktat' || hatDeutscheStimme()).map(t => typBtn(t, t))),
    hatDeutscheStimme() ? null : h('p', { class: 'note keine-stimme' }, '🎧 ', KEINE_STIMME),
    tagesKarte,
    gespraechKarte,
    kasusKarte(),
    geschichteKarte(),
    h('h2', {}, '🗂️ ', L('bloecke')),
    h('div', { class: 'grid' }, C.bloecke.map(b => {
      const st = stats(pool({ block: b.id }));
      const calls = C.anrufe.filter(a => a.block === b.id).length;
      return h('div', { class: 'card c-' + b.id },
        h('h3', {}, h('span', { class: 'emo' }, b.emoji), b.titel, S.settings.spanisch === 2 ? h('span', { class: 'gl' }, b.es) : null),
        h('div', { class: 'meter' }, h('i', { style: `width:${pct(st.seen, st.total)}%` })),
        h('div', { class: 'muted small' }, statLine(st)),
        h('div', { class: 'row', style: 'margin-top:10px' },
          h('a', { class: 'btn primary', href: '#/ueben?block=' + b.id }, '▶ ' + T('ueben')),
          calls ? h('a', { class: 'btn', href: '#/anrufe?block=' + b.id }, `📞 ${T('anrufe')} (${calls})`) : null));
    })),
    h('p', { class: 'muted small', style: 'margin-top:24px' }, '🧘 ', T('start_hinweis'), G('start_hinweis')));
}
