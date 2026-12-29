// Gemeinsame Mechanik der eigenen Bereiche (Themen, Gespräche): lesen und schreiben,
// Tage zählen, Serie und die spanische Übersetzung je nach Einstellung.
// Beide Bereiche liegen getrennt vom Übungsfortschritt in eigenen localStorage-Schlüsseln
// (siehe BEREICHE in js/store.js: Export, Import und Löschen fassen sie mit an).
import { h, today } from './dom.js';
import { S, dauerhaft } from './store.js';

// Datum in n Tagen (n darf negativ sein) als 'YYYY-MM-DD'
export const plus = n => {
  const d = new Date();
  d.setDate(d.getDate() + n);
  return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
};

export function bereichLesen(key, frisch) {
  try {
    const s = JSON.parse(localStorage.getItem(key));
    if (s && typeof s === 'object') return { ...frisch(), ...s };
  } catch { /* unlesbar: von vorn */ }
  return frisch();
};

export const bereichSchreiben = (key, P) => {
  try { localStorage.setItem(key, JSON.stringify(P)); } catch { /* Speicher voll */ }
};

// Eine erledigte Aufgabe/Runde für den heutigen Tag zählen (Grundlage der Serie)
export const tagZaehlen = P => { P.tage[today()] = (P.tage[today()] || 0) + 1; dauerhaft(); };

// Serie: wie viele Tage in Folge (heute oder ab gestern) etwas getan wurde
export function serieVon(P) {
  let n = 0, i = P.tage[today()] ? 0 : 1;
  while (P.tage[plus(-i)]) { n++; i++; }
  return n;
}

// Spanische Übersetzung: bei „Viel“ sichtbar, sonst verdeckt und erst nach einem Tipp zu lesen.
// Die Aufgabenstellung selbst (die spanische Idee in den Phasen 2 und 3) geht hier nicht durch.
export function esText(text, klasse = 'cue es') {
  if (S.settings.spanisch === 2) return h('div', { class: klasse }, text);
  const el = h('div', { class: klasse + ' veil', title: 'Tippen für die Übersetzung' }, text);
  el.addEventListener('click', () => el.classList.remove('veil'));
  return el;
}

// Steht Spanisch gerade offen da?
export const spanischOffen = () => S.settings.spanisch === 2;
