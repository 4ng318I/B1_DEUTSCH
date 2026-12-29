// ☀️ Heute: die Mitte der App. Vier Schritte für den Tag, jeder mit eigenem Stand,
// darüber Serie und Tagesfortschritt, darunter „Weiterlernen“ (Geschichte, Kasus und Artikel).
//   #/   Heute
// Ein Schritt ohne Inhalt (nichts fällig, noch keine Ausdrücke) zählt nicht mit und blockiert nichts.
// Die Runden selbst liegen in den jeweiligen Ansichten; „von=heute“ bringt hinterher hierher zurück.
import { h, add, put, pct, today, rerender, navNow } from '../dom.js';
import { S } from '../store.js';
import { faellig } from '../auswertung.js';
import { uebeListe } from './session.js';
import { themenInfo } from './themen.js';
import { gespraecheInfo, echtInfo, echtGesagt } from './gespraeche.js';
import { artikelInfo } from './artikel.js';
import { speakBtn } from '../speech.js';
import { esText, plus } from '../bereich.js';
import { geschichteKarte, kasusKarte, artikelKarte } from './weiterlernen.js';

const TAGESZIEL = 10;   // Themen-Aufgaben pro Tag (wie in themen.js)
const ECHT_ZIEL = 3;    // Ausdrücke für den echten Alltag

// Antworten in „Üben“ (alle Typen außer den selbst eingeschätzten Anrufen)
const uebenAm = d => Object.entries(S.tage[d] || {}).some(([t, v]) => t !== 'anruf' && v && v[0]);
const uebenHeute = () => Object.entries(S.tage[today()] || {})
  .filter(([t]) => t !== 'anruf').reduce((n, [, v]) => n + ((v && v[0]) || 0), 0);

// Gemeinsame Serie: Tage am Stück mit Üben, Themen, Artikeln oder Gesprächen
function serie(th, gs, ar) {
  const aktiv = d => uebenAm(d) || !!th[d] || !!gs[d] || !!ar[d];
  let n = 0, i = aktiv(today()) ? 0 : 1;
  while (aktiv(plus(-i))) { n++; i++; }
  return n;
}

async function schritte() {
  const [th, gs, echt, ar] = await Promise.all([themenInfo(), gespraecheInfo(), echtInfo(), artikelInfo()]);
  const due = faellig();
  const ziel = S.settings.runde;
  const a = gs.aktuell;
  return { th, gs, echt, ar, liste: [
    { id: 'wdh', emo: '🔁', titel: 'Heute wiederholen', es: 'Lo que vence hoy, de todas las fuentes',
      leer: !due.length,
      fertig: !due.length || uebenHeute() >= ziel,
      stand: due.length ? `${due.length} fällige Aufgabe(n) · heute ${uebenHeute()}/${ziel}` : 'Nichts fällig',
      knopf: due.length ? '▶ Wiederholung' : null,
      start: () => uebeListe(due, 'Heute wiederholen', false, { href: '#/', text: '☀️ Weiter mit Heute' }) },
    { id: 'gespraeche', emo: '💬', titel: 'Heute dran', es: 'Una conversación: repaso o la actual',
      leer: !a,
      fertig: !!gs.heute && !gs.faellig,
      stand: a ? (gs.faellig ? `${gs.faellig} Wiederholung(en) · ` : '') + a.titel : 'Kein Gespräch offen',
      knopf: a ? (gs.faellig ? '🔁 Wiederholen' : '▶ Üben') : null,
      href: a ? `#/gespraeche/${a.thema}?g=${a.id}&ph=${a.ph}&von=heute` : null },
    { id: 'themen', emo: '🌍', titel: 'Heute üben', es: 'Diez tareas de Temas',
      leer: !th.gesamt,
      fertig: th.heute >= TAGESZIEL,
      stand: `Heute ${th.heute}/${TAGESZIEL} · ${th.faellig} fällig · ${th.neu} neu`,
      knopf: th.heute >= TAGESZIEL ? '▶ Noch eine Runde' : '▶ Üben',
      href: '#/themen?heute=1&von=heute' },
    { id: 'echt', emo: '🗣️', titel: 'Heute im echten Leben', es: 'Tres frases para decirle a alguien hoy',
      leer: !echt.liste.length && !echt.ok,
      fertig: echt.ok >= ECHT_ZIEL || !echt.liste.length,
      stand: `${echt.ok} von ${ECHT_ZIEL} gesagt`,
      karte: echtKarte(echt) }
  ] };
}

// Die drei Ausdrücke stehen direkt auf der Heute-Seite und werden hier abgehakt.
function echtKarte(echt) {
  if (!echt.liste.length) {
    return h('div', { class: 'muted small' }, echt.ok
      ? '🎉 Alle Ausdrücke von heute sind gesagt.'
      : 'Fang ein Gespräch an, dann stehen hier Sätze für heute.');
  }
  return h('ul', { class: 'plain echt' }, echt.liste.map(x =>
    h('li', {}, h('label', { class: 'row' },
      h('input', { type: 'checkbox', onchange: e => { if (e.target.checked) { echtGesagt(x.id); rerender(); } } }),
      h('span', {}, h('b', {}, x.de), ' ', speakBtn(x.de), esText(x.es + ' · ' + x.woher, 'muted small es'))))));
}

function schrittKarte(s) {
  return h('div', { class: 'card schritt' + (s.fertig ? ' fertig' : '') + (s.leer ? ' leer' : ''), id: 'schritt-' + s.id },
    h('h3', {}, h('span', { class: 'emo' }, s.emo), s.titel,
      h('span', { class: 'stand' }, s.fertig ? '✓' : 'offen')),
    esText(s.es, 'muted small es'),
    h('div', { class: 'muted small' }, s.stand),
    s.karte || null,
    s.knopf ? h('div', { class: 'row', style: 'margin-top:10px' },
      s.href ? h('a', { class: s.fertig ? 'btn' : 'btn primary', href: s.href }, s.knopf)
        : h('button', { class: s.fertig ? 'btn' : 'btn primary', onclick: s.start }, s.knopf)) : null);
}

export function heuteView(root) {
  put(root, h('h1', {}, '☀️ Heute'), h('p', { class: 'muted' }, 'Lädt …'));
  const nav = navNow();
  schritte().then(({ th, gs, ar, liste }) => {
    if (nav !== navNow()) return;   // inzwischen ist eine andere Seite offen
    const zaehlt = liste.filter(s => !s.leer);
    const getan = zaehlt.filter(s => s.fertig).length;
    const offen = liste.find(s => !s.leer && !s.fertig);
    const alles = zaehlt.length > 0 && getan === zaehlt.length;
    const weiter = offen && (offen.href
      ? h('a', { class: 'btn primary gross', href: offen.href }, getan ? '▶ Weiter' : '▶ Heute starten')
      : h('button', { class: 'btn primary gross',
          onclick: offen.start || (() => document.getElementById('schritt-' + offen.id).scrollIntoView({ block: 'center' })) },
        getan ? '▶ Weiter' : '▶ Heute starten'));
    put(root,
      h('h1', {}, '☀️ Heute'),
      h('div', { class: 'card heute-kopf' },
        h('div', { class: 'muted small' }, `${getan} von ${zaehlt.length} erledigt · Serie ${serie(th.tage, gs.tage, ar.tage)} Tag(e)`),
        h('div', { class: 'meter' }, h('i', { style: `width:${pct(getan, zaehlt.length)}%` })),
        alles ? h('p', { class: 'note gut', style: 'margin-top:10px' }, '🎉 Für heute fertig. Mehr geht trotzdem.')
          : h('div', { class: 'row', style: 'margin-top:10px' }, weiter)),
      h('div', { class: 'grid heute-schritte' }, liste.map(schrittKarte)),
      h('h2', {}, '📚 Weiterlernen'),
      h('div', { class: 'grid klein' }, [geschichteKarte(), kasusKarte(), artikelKarte(ar)].filter(Boolean)),
      h('p', { class: 'muted small', style: 'margin-top:18px' },
        'Alles Weitere steht unter ', h('a', { href: '#/uebungen' }, '🎯 Üben'), ' und ', h('a', { href: '#/mehr' }, '☰ Mehr'), '.'));
  }).catch(e => { if (nav === navNow()) put(root, h('h1', {}, '☀️ Heute'), h('p', {}, 'Die Daten für heute konnten nicht geladen werden: ' + e.message)); });
}
