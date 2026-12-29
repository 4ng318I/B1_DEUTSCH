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

// Einige Geräte (z. B. Android mit SherpaTTS) sprechen Deutsch, melden über getVoices() aber keine
// deutsche Stimme. Hat man in den Einstellungen bestätigt, dass man den Testsatz gehört hat, steht
// hier eine Marke. Sie hängt am Gerät und gehört darum weder in S.settings noch in den Export.
const STIMME_OK = 'deutschb1:stimme-ok';
export const stimmeBestaetigt = () => { try { return localStorage.getItem(STIMME_OK) === '1'; } catch { return false; } };
export const stimmeBestaetigen = () => { try { localStorage.setItem(STIMME_OK, '1'); } catch { /* egal */ } };
export const stimmeVergessen = () => { try { localStorage.removeItem(STIMME_OK); } catch { /* egal */ } };

// Gibt es eine deutsche Stimme? (Ohne sie wird das Diktat ausgeblendet.)
export const hatDeutscheStimme = () => hasTTS && (deVoices().length > 0 || stimmeBestaetigt());
export const KEINE_STIMME = 'Dieses Gerät bietet keine deutsche Sprachausgabe. Das Diktat ist ausgeblendet.';

// Manche Browser laden die Stimmen erst nach dem Start: Kommt eine deutsche Stimme dazu, werden die
// Übersichten mit dem Hinweis neu gezeichnet (Start, Einstellungen, Themen, Artikel), damit das Diktat und die
// Hörknöpfe erscheinen. Nie während einer laufenden Runde.
const UEBERSICHTEN = ['', '#', '#/', '#/uebungen', '#/einstellungen', '#/themen', '#/artikel'];
if (hasTTS && speechSynthesis.addEventListener) {
  speechSynthesis.addEventListener('voiceschanged', () => {
    if (voices.length && document.querySelector('.keine-stimme') && UEBERSICHTEN.includes(location.hash)) {
      window.dispatchEvent(new Event('hashchange'));
    }
  });
}

// rate: eigenes Tempo (z. B. „langsamer“ im Diktat), sonst das aus den Einstellungen
function utter(text, rate) {
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'de-DE';
  const v = deVoices().find(x => x.name === S.settings.stimme) || voices[0];
  if (v) u.voice = v;
  u.rate = rate || S.settings.tempo || 1;
  return u;
}

// fertig: wird einmal aufgerufen, wenn der Satz zu Ende gesprochen ist (oder gar nicht erst anfing).
// Jeder neue speak()-Aufruf und jedes stopSpeaking() machen ältere Rückrufe ungültig; ein Sicherheitsnetz
// sorgt dafür, dass der Rückruf auch kommt, wenn die Stimme kein „end“ meldet.
let lauf = 0;
export function speak(text, rate, fertig) {
  if (!hasTTS) { fertig && fertig(); return; }
  const mein = ++lauf;
  speechSynthesis.cancel();
  const u = utter(text, rate);
  if (fertig) {
    let getan = false;
    const ende = () => { if (getan || mein !== lauf) return; getan = true; fertig(); };
    if (u.addEventListener) { u.addEventListener('end', ende); u.addEventListener('error', ende); }
    setTimeout(ende, Math.min(30000, 2500 + text.length * 90));
  }
  speechSynthesis.speak(u);
}

// Längere Texte Satz für Satz in die Warteschlange: Manche Stimmen (u. a. in Chrome)
// brechen sehr lange Äußerungen sonst nach einigen Sekunden ab.
export function speakAll(texts) {
  if (!hasTTS) return;
  lauf++;
  speechSynthesis.cancel();
  for (const t of texts) {
    for (const satz of t.split(/(?<=[.!?:“])\s+(?=[„A-ZÄÖÜ])/)) {
      if (satz.trim()) speechSynthesis.speak(utter(satz));
    }
  }
}

export const stopSpeaking = () => { if (hasTTS) { lauf++; speechSynthesis.cancel(); } };

// Fußballergebnisse für die Stimme ausschreiben: „2:1“ → „zwei zu eins“, sonst liest die Stimme
// sie wie eine Uhrzeit. Nur für die Geschichte (dort stehen Uhrzeiten immer in Worten);
// der angezeigte Text bleibt unverändert.
const ZAHL = ['null', 'eins', 'zwei', 'drei', 'vier', 'fünf', 'sechs', 'sieben', 'acht', 'neun', 'zehn'];
export const ergebnisseInWorten = text =>
  text.replace(/(?<![\d:])(\d{1,2}):(\d{1,2})(?![\d:])/g, (m, a, b) => (+a <= 10 && +b <= 10) ? `${ZAHL[+a]} zu ${ZAHL[+b]}` : m);

export const speakBtn = text => hasTTS
  ? h('button', { class: 'icon', title: 'Anhören', 'aria-label': 'Anhören', onclick: e => { e.stopPropagation(); speak(text); } }, '▶')
  : null;
