// Stand des Kasus-Trainings, abgeleitet aus dem gespeicherten Fortschritt
// (ohne Ansichten, damit Start- und Kasus-Ansicht es gleichermaßen benutzen können).
// Stufe n öffnet sich, wenn Stufe n-1 bestanden ist: eine Runde mit mindestens 80 % richtig.
import { C } from './content.js';
import { stufeState } from './store.js';

export const kasusSchwelle = () => C.kasus.schwelle;

export function stufeOffen(st) {
  if (!st.bereit) return false;
  if (st.nr === 1) return true;
  const prev = C.kasus.stufen.find(x => x.nr === st.nr - 1);
  return !!prev && stufeState(prev.id).bestanden;
}

// Die Stufe, an der man gerade arbeitet: die erste offene, noch nicht bestandene; sonst die letzte offene.
export function aktuelleStufe() {
  const offen = C.kasus.stufen.filter(stufeOffen);
  return offen.find(s => !stufeState(s.id).bestanden) || offen[offen.length - 1] || null;
}

// Aufgaben aller offenen Stufen (für die Wiederholung)
export const offeneItems = () => C.kasus.stufen.filter(stufeOffen).flatMap(st => st.items);

export const prozent = q => Math.round(q * 100) + ' %';

export function stufeStatus(st) {
  const z = stufeState(st.id);
  if (!stufeOffen(st)) return `🔒 Erst Stufe ${st.nr - 1} bestehen (${prozent(kasusSchwelle())})`;
  if (z.bestanden) return `✅ Bestanden · bestes Ergebnis ${prozent(z.best)}`;
  if (z.runden) return `🔁 Noch nicht bestanden · bestes Ergebnis ${prozent(z.best)}`;
  return '🆕 Neu';
}
