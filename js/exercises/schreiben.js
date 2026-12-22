// Freie Eingabe für „Umformen“ und „Kurz & klar“: Satz umformen und tippen.
// Verglichen wird normalisiert (wie tools/uebnorm.py): Kleinschreibung, Leerzeichen, Satzzeichen am Ende,
// ß/ss, ä/ae, ö/oe, ü/ue. Passt die Antwort zu keiner gespeicherten Lösung, entscheidet man selbst:
// „Mi respuesta también es correcta“ zählt als richtig und wird in S.extras gemerkt (kommt dann nicht mehr als
// unbekannt); „Me he equivocado“ zählt als Fehler.
import { h, add } from '../dom.js';
import { speakBtn } from '../speech.js';
import { S, recordExtra } from '../store.js';

export function norm(s) {
  return String(s).trim().toLowerCase()
    .replace(/ß/g, 'ss').replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue')
    .replace(/[„“”"‚‘’'«»()]/g, ' ').replace(/[,;:–—-]/g, ' ')
    .trim().replace(/[.!?]+\s*$/, '').replace(/\s*[.!?]+\s*/g, ' . ')
    .replace(/\s+/g, ' ').trim();
}

const MODALE = 'kann|kannst|können|könnt|konnte\\p{L}*|könnte\\p{L}*|muss|musst|müssen|müsst|musste\\p{L}*|müsste\\p{L}*'
  + '|will|willst|wollen|wollt|wollte\\p{L}*|soll|sollst|sollen|sollt|sollte\\p{L}*|darf|darfst|dürfen|dürft|durfte\\p{L}*'
  + '|dürfte\\p{L}*|mag|magst|mögen|mögt|mochte\\p{L}*|möchte\\p{L}*';
const MODAL = new RegExp('(?<!\\p{L})(' + MODALE + ')(?!\\p{L})', 'iu');
export const modalIn = s => (MODAL.exec(s) || [])[1] || null;
export const saetze = s => s.trim().split(/[.!?]+/).filter(x => x.trim()).length;

// Tastatur auf dem Tablet: Eingabefeld im sichtbaren Bereich halten
function sichtbar(ta) {
  const zeigen = () => ta.scrollIntoView({ block: 'center', behavior: 'smooth' });
  const vv = window.visualViewport;
  ta.addEventListener('focus', () => {
    setTimeout(zeigen, 250);
    if (vv) vv.addEventListener('resize', zeigen);
  });
  ta.addEventListener('blur', () => { if (vv) vv.removeEventListener('resize', zeigen); });
}

// warnung(text): Text eines Hinweises (dann nicht werten, nochmal schreiben) oder null
export function render(box, item, done, warnung = () => null) {
  const s = item.s;
  const eigene = (S.extras[item.key] || []).map(e => e.a);
  const ok = new Set([...s.aceptadas, ...eigene].map(norm));
  const ta = h('textarea', { rows: 2, lang: 'de', spellcheck: 'false', autocapitalize: 'sentences', autocomplete: 'off',
    'aria-label': 'Deine Antwort', placeholder: 'Schreib hier deinen Satz …' });
  const warn = h('div', { class: 'note warn', hidden: true });
  const fb = h('div', { class: 'fb' });
  let fertig = false;

  const loesung = () => h('div', { class: 'sol' }, speakBtn(s.modelo), h('span', {}, 'Modell: '), h('strong', {}, s.modelo));
  const tipp = () => h('div', { class: 'small' }, '💡 ', s.hinweis);

  function pruefen() {
    if (fertig) return;
    const text = ta.value.trim().replace(/\s+/g, ' ');
    if (!text) { ta.focus(); return; }
    const w = warnung(text);
    if (w) { warn.textContent = '⚠️ ' + w; warn.hidden = false; ta.focus(); return; }
    warn.hidden = true;
    fertig = true;
    ta.readOnly = true;
    pruef.hidden = true;
    const n = norm(text);
    if (ok.has(n)) {
      const eigen = !s.aceptadas.some(a => norm(a) === n);
      add(fb, h('div', { class: 'verdict ok' }, eigen ? 'Richtig – diese Antwort hattest du als korrekt markiert.' : 'Richtig.'),
        norm(s.modelo) !== n ? loesung() : h('div', { class: 'sol' }, speakBtn(s.modelo), h('strong', {}, s.modelo)), tipp());
      done(true, text);
      return;
    }
    const knoepfe = h('div', { class: 'row auch' });
    const entscheiden = richtig => {
      knoepfe.remove();
      if (richtig) recordExtra(item.key, text);
      add(fb, h('div', { class: 'verdict ' + (richtig ? 'ok' : 'bad') },
        richtig ? 'Gezählt als richtig. Deine Antwort ist gespeichert (Fortschritt → Eigene Antworten).' : 'Gezählt als Fehler.'));
      done(richtig, text, richtig ? { extra: true } : {});
    };
    add(knoepfe,
      h('button', { class: 'btn', onclick: () => entscheiden(true) }, '✅ Mi respuesta también es correcta'),
      h('button', { class: 'btn', onclick: () => entscheiden(false) }, '❌ Me he equivocado'));
    add(fb, h('div', { class: 'verdict neutral' }, 'No coincide con mis respuestas guardadas.'), loesung(), tipp(), knoepfe);
  }

  const pruef = h('button', { class: 'btn primary', onclick: pruefen }, 'Prüfen');
  ta.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); pruefen(); } });
  sichtbar(ta);
  add(box,
    h('p', { class: 'auftrag' }, '✏️ ', s.auftrag),
    h('p', { class: 'satz ausgang' }, s.satz),
    ta, warn, h('div', { class: 'row' }, pruef), fb);
}
