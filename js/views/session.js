import { h, add, put, shuffle } from '../dom.js';
import { gramById, blockById } from '../content.js';
import { S, record, dauerhaft } from '../store.js';
import { pick, verfuegbar } from '../scheduler.js';
import { T, cue } from '../i18n.js';
import { TYP_EMOJI } from './uebungen.js';
import { tagesHinweis } from '../auswertung.js';
import * as satzbau from '../exercises/satzbau.js';
import * as konnektor from '../exercises/konnektor.js';
import * as luecke from '../exercises/luecke.js';
import * as detektiv from '../exercises/detektiv.js';
import * as natuerlich from '../exercises/natuerlich.js';
import * as fehler from '../exercises/fehler.js';
import * as umformen from '../exercises/umformen.js';
import * as kurz from '../exercises/kurz.js';
import * as cloze from '../exercises/cloze.js';
import * as diktat from '../exercises/diktat.js';

import { hatDeutscheStimme, KEINE_STIMME } from '../speech.js';

const EX = { satzbau, konnektor, luecke, detektiv, natuerlich, fehler, umformen, kurz, cloze, diktat };
const AUFGABE = Object.fromEntries(Object.keys(EX).map(t => [t, 'aufgabe_' + t]));

// regel: bei einem Satzbau-Fehler die verletzte Regel – dann wird nur sie gezeigt (offen)
export function ruleBox(s, open, regel) {
  const fehler = regel && gramById(regel);
  if (fehler) return h('div', { class: 'rule' }, h('details', { open: true, class: 'fehlerregel' },
    h('summary', {}, 'Regel zu deinem Fehler: ' + fehler.titel),
    h('p', { class: 'muster' }, fehler.muster),
    h('p', { class: 'small' }, fehler.erklaerung_es)));
  const rules = s.gram.map(gramById).filter(Boolean);
  if (!rules.length) return null;
  return h('div', { class: 'rule' }, rules.map((g, i) =>
    h('details', { open: open && i === 0 },
      h('summary', {}, 'Regel: ' + g.titel),
      h('p', { class: 'muster' }, g.muster),
      h('p', { class: 'small' }, g.erklaerung_es))));
}

const blockTag = it => {
  const b = blockById(it.s.block);
  return h('span', { class: 'tag c-' + b.id }, b.emoji + ' ' + b.titel);
};

// Etikett für Aufgaben aus allen Quellen (Runden aus „Fortschritt“)
export const quelleTag = it => it.s.block === 'geschichte' ? h('span', { class: 'tag c-geschichte' }, `📖 Kap. ${+it.s.kap.slice(3)}`)
  : it.s.block === 'kasus' ? h('span', { class: 'tag c-kasus' }, `🔍 Stufe ${it.s.stufe}`) : blockTag(it);

// Eine Runde aus einer beliebigen Liste (Fehler wiederholen, fällige Aufgaben, ein Thema aus „Fortschritt“,
// Práctica extra eines Kapitels). alle = true: genau diese Aufgaben (höchstens 20); sonst wählt der Leitner-Plan
// eine Runde daraus aus. zurueck: { href, text } – wohin „Abbrechen“ und der Hauptknopf nach der Runde führen
// (Standard: Fortschritt bzw. die Übungsauswahl).
let liste = null;
export function uebeListe(items, titel, alle = false, zurueck = null) {
  liste = { items, titel, alle, zurueck };
  location.hash = '#/ueben?liste=' + Date.now();
}

function listeRunde(root) {
  if (!liste || !liste.items.length) {
    add(root, h('p', {}, 'Diese Auswahl ist nicht mehr da.'), h('a', { class: 'btn', href: '#/fortschritt' }, 'Zum Fortschritt'));
    return;
  }
  const { titel, alle, zurueck } = liste;
  const items = liste.items.filter(verfuegbar);
  if (!items.length) {
    add(root, h('p', { class: 'note' }, KEINE_STIMME), h('a', { class: 'btn', href: '#/fortschritt' }, 'Zum Fortschritt'));
    return;
  }
  const runde = alle ? shuffle(items).slice(0, 20) : pick({}, S.settings.runde, items);
  runRound(root, runde, { tag: quelleTag, exit: (zurueck && zurueck.href) || '#/fortschritt',
    end: results => roundEnd(root, results, () => { put(root); listeRunde(root); }, titel, zurueck) });
}

// Hinweis nach einer Runde: das Schwächste von heute und ein Knopf, um genau das zu üben
export function hinweisBox() {
  const w = tagesHinweis();
  if (!w) return null;
  const e = w.empfehlung;
  return h('div', { class: 'note hinweis' },
    h('div', {}, `⚠️ Heute: ${w.label} ${w.ok}/${w.n}. Empfohlen: ${e.text}.`),
    h('div', { class: 'row', style: 'margin-top:8px' },
      e.href ? h('a', { class: 'btn primary', href: e.href }, '▶ Genau das üben')
        : h('button', { class: 'btn primary', onclick: () => uebeListe(e.items, e.text) }, '▶ Genau das üben')));
}

export function sessionView(root, _arg, params) {
  if (params.liste) return listeRunde(root);
  const filter = { typ: params.typ || '', block: params.block || '', gram: params.gram || '' };
  if (filter.typ === 'diktat' && !hatDeutscheStimme()) {
    add(root, h('p', { class: 'note' }, KEINE_STIMME), h('a', { class: 'btn', href: '#/uebungen' }, 'Zur Übungsauswahl'));
    return;
  }
  const items = pick(filter, S.settings.runde);
  if (!items.length) {
    add(root, h('p', {}, 'Für diese Auswahl gibt es keine Aufgaben.'), h('a', { class: 'btn', href: '#/uebungen' }, 'Zur Übungsauswahl'));
    return;
  }
  runRound(root, items, { exit: '#/uebungen', end: results => roundEnd(root, results, () => { put(root); sessionView(root, null, params); }) });
}

// Eine Runde Aufgaben nacheinander. Wird auch von der Geschichte benutzt.
// opts.tag(it): Etikett oben (Standard: Themenblock) · opts.exit: Ziel von „Beenden“
// opts.onAnswer(it, ok): nach jeder Antwort (zusätzlich zu record) · opts.end(results): Auswertung
export function runRound(root, items, opts = {}) {
  const tag = opts.tag || blockTag;
  const results = [];
  let idx = 0;

  function show() {
    if (idx >= items.length) return end();
    const it = items[idx];
    const box = h('div', { class: 'ex', 'data-key': it.key });
    const after = h('div', {});
    const next = h('button', { class: 'btn primary next', hidden: true, onclick: () => { idx++; show(); } },
      idx === items.length - 1 ? 'Auswertung' : 'Weiter');
    root.className = 'c-' + it.typ;
    put(root,
      h('div', { class: 'sess-head' },
        h('span', { class: 'muted small' }, `${idx + 1} / ${items.length} `, tag(it)),
        h('a', { href: opts.exit || '#/', class: 'small' }, 'Beenden')),
      h('div', { class: 'meter prog' }, h('i', { style: `width:${(idx / items.length) * 100}%` })),
      h('h2', { style: 'margin-top:.8em' }, TYP_EMOJI[it.typ] + ' ', T(AUFGABE[it.typ])),
      cue(it.s.es), box, after, next);
    EX[it.typ].render(box, it, (ok, antwort, info = {}) => {
      record(it.key, it.typ, ok, antwort, info.regel);
      if (opts.onAnswer) opts.onAnswer(it, ok);
      results.push({ it, ok });
      const r = ruleBox(it.s, !ok, ok ? null : info.regel);
      if (r) add(after, r);
      next.hidden = false;
      next.focus({ preventScroll: true });
    });
    window.scrollTo(0, 0);
  }

  function end() {
    root.className = '';
    (opts.end || (r => roundEnd(root, r)))(results);
    window.scrollTo(0, 0);
  }

  show();
}

// Liste der falsch gelösten Aufgaben (auch für die Auswertung der Geschichte)
export const fehlerListe = (wrong, hint = 'Diese Aufgaben kommen in der nächsten Runde zuerst wieder.') => wrong.length
  ? [h('h2', {}, 'Noch einmal ansehen'),
     h('ul', { class: 'plain fehler' }, wrong.map(r => h('li', {}, r.it.s.de,
       h('div', { class: 'muted small' }, T(r.it.typ) + (r.it.s.es ? ' · ' + r.it.s.es : ''))))),
     h('p', { class: 'muted small' }, hint)]
  : h('p', {}, '🎉 Alles richtig.');

// zurueck: { href, text } – der Hauptknopf nach der Runde. Ohne Angabe geht es zur Übungsauswahl.
// (Die Ansichten geben ihn mit, statt ihn hinterher im fertigen DOM auszutauschen.)
export function roundEnd(root, results, again, titel, zurueck) {
  dauerhaft();   // erste fertige Runde: den Speicher dauerhaft machen lassen
  const ok = results.filter(r => r.ok).length;
  const q = ok / results.length;
  const ziel = zurueck || { href: '#/uebungen', text: 'Zur Übungsauswahl' };
  put(root,
    h('div', { class: 'result-emo' }, q >= 0.9 ? '🏆' : q >= 0.6 ? '💪' : '🔁'),
    titel ? h('div', { class: 'muted small' }, titel) : null,
    h('h1', {}, `${ok} von ${results.length} richtig`),
    hinweisBox(),
    fehlerListe(results.filter(r => !r.ok)),
    h('div', { class: 'row', style: 'margin-top:16px' },
      again ? h('button', { class: 'btn primary', onclick: again }, 'Noch eine Runde') : null,
      h('a', { class: 'btn', href: ziel.href }, ziel.text),
      h('a', { class: 'btn', href: '#/fortschritt' }, 'Fortschritt')));
}
