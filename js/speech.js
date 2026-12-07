// Sprachausgabe über die SpeechSynthesis des Geräts. Keine Aussprachebewertung.
import { S } from './store.js';
import { h } from './dom.js';

export const hasTTS = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window;
let voices = [];

function loadVoices() {
  voices = speechSynthesis.getVoices().filter(v => v.lang.toLowerCase().startsWith('de'));
}
if (hasTTS) {
  loadVoices();
  if (speechSynthesis.addEventListener) speechSynthesis.addEventListener('voiceschanged', loadVoices);
}

export const deVoices = () => { if (hasTTS && !voices.length) loadVoices(); return voices; };

function utter(text) {
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'de-DE';
  const v = deVoices().find(x => x.name === S.settings.stimme) || voices[0];
  if (v) u.voice = v;
  u.rate = S.settings.tempo || 1;
  return u;
}

export function speak(text) {
  if (!hasTTS) return;
  speechSynthesis.cancel();
  speechSynthesis.speak(utter(text));
}

// Längere Texte Satz für Satz in die Warteschlange: Manche Stimmen (u. a. in Chrome)
// brechen sehr lange Äußerungen sonst nach einigen Sekunden ab.
export function speakAll(texts) {
  if (!hasTTS) return;
  speechSynthesis.cancel();
  for (const t of texts) {
    for (const satz of t.split(/(?<=[.!?:“])\s+(?=[„A-ZÄÖÜ])/)) {
      if (satz.trim()) speechSynthesis.speak(utter(satz));
    }
  }
}

export const stopSpeaking = () => { if (hasTTS) speechSynthesis.cancel(); };

export const speakBtn = text => hasTTS
  ? h('button', { class: 'icon', title: 'Anhören', 'aria-label': 'Anhören', onclick: e => { e.stopPropagation(); speak(text); } }, '▶')
  : null;
