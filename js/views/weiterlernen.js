// Kleine Einstiegskarten für Geschichte, Kasus-Training und Artikel (auf der Heute-Seite unter „Weiterlernen“).
import { h, pct } from '../dom.js';
import { C } from '../content.js';
import { stufeState } from '../store.js';
import { aktuellesKapitel, naechster, href, schrittText } from '../kapitel.js';
import { aktuelleStufe, stufeStatus } from '../kasus.js';

// Das Kapitel, an dem gerade gearbeitet wird
export function geschichteKarte() {
  const k = aktuellesKapitel();
  if (!k) return null;
  const schritt = naechster(k);
  return h('div', { class: 'card c-geschichte' },
    h('h3', {}, h('span', { class: 'emo' }, k.emoji), `📖 Kapitel ${k.nr}: ${k.titel}`),
    h('div', { class: 'muted small' }, C.index.geschichte.titel),
    h('div', { class: 'row', style: 'margin-top:10px' },
      h('a', { class: 'btn primary', href: href(k, schritt) }, schrittText(k, schritt)),
      h('a', { class: 'btn', href: '#/geschichte' }, 'Alle Kapitel')));
}

// Der, die, das: a = artikelInfo()
export const artikelKarte = a => h('div', { class: 'card c-artikel' },
  h('h3', {}, h('span', { class: 'emo' }, '🏷️'), 'Der, die oder das?'),
  h('div', { class: 'meter' }, h('i', { style: `width:${pct(a.gesamt - a.neu, a.gesamt)}%` })),
  h('div', { class: 'muted small' }, `Heute ${a.heute} · ${a.faellig} fällig · ${a.neu} neu`),
  h('div', { class: 'row', style: 'margin-top:10px' },
    h('a', { class: 'btn primary', href: '#/artikel?ueben=1&von=heute' }, '▶ Runde'),
    h('a', { class: 'btn', href: '#/artikel' }, 'Alle Gruppen')));

// Die Stufe, an der gerade gearbeitet wird
export function kasusKarte() {
  const st = C.kasus && aktuelleStufe();
  if (!st) return null;
  const z = stufeState(st.id);
  return h('div', { class: 'card c-kasus' },
    h('h3', {}, h('span', { class: 'emo' }, st.emoji), `🔍 Stufe ${st.nr}: ${st.titel}`),
    h('div', { class: 'meter' }, h('i', { style: `width:${pct(z.best * 100, 100)}%` })),
    h('div', { class: 'muted small' }, stufeStatus(st)),
    h('div', { class: 'row', style: 'margin-top:10px' },
      h('a', { class: 'btn primary', href: `#/kasus/${st.id}?ueben=1` }, '▶ Runde'),
      h('a', { class: 'btn', href: '#/kasus' }, 'Alle Stufen')));
}
