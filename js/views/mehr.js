// ☰ Mehr (#/mehr): alles, was nicht ins Hauptmenü passt – als große Karten mit einer Zeile Erklärung.
import { h, put } from '../dom.js';
import { T } from '../i18n.js';

const EINTRAEGE = [
  ['themen', '🌍', 'themen', 'Wortschatz, Grammatik und Aufgaben zu Themen außerhalb der Arbeit.'],
  ['artikel', '🏷️', 'artikel', 'Der, die oder das? Regeln und viele kurze Runden, bis der Artikel sitzt.'],
  ['kasus', '🔍', 'kasus', 'Nominativ, Akkusativ und Dativ Stufe für Stufe.'],
  ['einbuergerung', '🇩🇪', 'einbuergerung', 'Der Fragenkatalog des BAMF mit Probetest und Erklärungen auf Spanisch.'],
  ['anrufe', '📞', 'anrufe', 'Telefonate Zug um Zug mitsprechen, mit eigener Einschätzung.'],
  ['nachschlagen', '📚', 'nachschlagen', 'Wortschatz, Redemittel und alle Grammatikregeln zum Nachlesen.'],
  ['fortschritt', '📈', 'fortschritt', 'Quoten, Ampeln, Tendenzen und deine Fehler aus allen Quellen.'],
  ['einstellungen', '⚙️', 'einstellungen', 'Spanisch, Stimme, Design sowie Sichern, Laden und Löschen der Daten.']
];

export function mehrView(root) {
  put(root, h('h1', {}, '☰ ', T('mehr')),
    h('p', { class: 'muted' }, 'Alles, was nicht jeden Tag dran ist.'),
    h('div', { class: 'grid', style: 'margin-top:14px' }, EINTRAEGE.map(([id, emo, key, text]) =>
      h('a', { class: 'card mehr-karte', href: '#/' + id, style: 'text-decoration:none;color:inherit' },
        h('h3', {}, h('span', { class: 'emo' }, emo), T(key)),
        h('div', { class: 'muted small' }, text)))));
}
