// Stand der Geschichte, abgeleitet aus dem gespeicherten Fortschritt (ohne Ansichten,
// damit Start- und Geschichte-Ansicht es gleichermaßen benutzen können).
//
// Ein Kapitel besteht aus Teilen: Szenen 1 … n (lesen, dann Übungen) und dem Abschluss ('a').
// Ein Teil ist erledigt, wenn im laufenden Durchgang alle seine Übungen beantwortet sind.
// Szene n öffnet sich, wenn Szene n-1 erledigt ist; der Abschluss, wenn alle Szenen erledigt sind.
// Kapitel n öffnet sich, wenn Kapitel n-1 bestanden ist (Quote ≥ Schwelle).
import { C, kapById } from './content.js';
import { kapState } from './store.js';

export const schwelle = () => (C.index.geschichte ? C.index.geschichte.schwelle : 0.7);

export const teilItems = (k, teil) => k.items.filter(i => i.s.teil === teil);

export function teilStand(k, teil) {
  const a = kapState(k.id).antworten;
  const items = teilItems(k, teil);
  const done = items.filter(i => i.s.id in a);
  return { n: items.length, done: done.length, ok: done.filter(i => a[i.s.id] === 1).length };
}

export const teilFertig = (k, teil) => { const t = teilStand(k, teil); return t.n > 0 && t.done === t.n; };

export const durchgangFertig = k => k.szenen.every(sz => teilFertig(k, sz.nr)) && teilFertig(k, 'a');

export function quote(k) {
  const a = kapState(k.id).antworten;
  return k.items.filter(i => a[i.s.id] === 1).length / k.items.length;
}

export function kapOffen(k) {
  if (k.nr === 1) return true;
  const prev = C.kapitel.find(x => x.nr === k.nr - 1);
  return !!prev && kapState(prev.id).bestanden;
}

export const szeneOffen = (k, nr) => nr === 1 || teilFertig(k, nr - 1);
export const abschlussOffen = k => k.szenen.every(sz => teilFertig(k, sz.nr));

// Nächster Schritt im laufenden Durchgang: { s: Szenennummer | 'a', ueben: bool } oder null (fertig).
// Die gespeicherte Lesestelle (pos) entscheidet, ob es mit dem Lesen oder den Übungen weitergeht.
export function naechster(k) {
  const pos = kapState(k.id).pos;
  const offen = k.szenen.find(sz => !teilFertig(k, sz.nr));
  if (offen) return { s: offen.nr, ueben: !!pos && pos.s === offen.nr && pos.teil === 'ueben' && teilStand(k, offen.nr).done > 0 };
  return teilFertig(k, 'a') ? null : { s: 'a', ueben: true };
}

export function href(k, schritt) {
  if (!schritt) return '#/kapitel/' + k.id;
  return '#/kapitel/' + k.id + '?s=' + schritt.s + (schritt.ueben && schritt.s !== 'a' ? '&ueben=1' : '');
}

// Name des Abschlusses: im letzten Kapitel die Abschlussprüfung über die ganze Geschichte.
export const abschlussName = k => k.pruefung ? '🎓 Abschlussprüfung' : '✍️ Abschluss: Wiederholung';

export const schrittText = (k, schritt) => !schritt ? 'Ergebnis ansehen'
  : schritt.s === 'a' ? abschlussName(k)
  : schritt.ueben ? `✍️ Übungen zu Szene ${schritt.s}`
  : `📖 ${schritt.s === 1 && !Object.keys(kapState(k.id).antworten).length ? 'Lesen' : 'Weiterlesen'}: Szene ${schritt.s}`;

// Das Kapitel, an dem man gerade arbeitet: das erste offene, noch nicht bestandene; sonst das letzte offene.
export function aktuellesKapitel() {
  const offen = C.kapitel.filter(kapOffen);
  return offen.find(k => !kapState(k.id).bestanden) || offen[offen.length - 1] || null;
}

export { kapById };
