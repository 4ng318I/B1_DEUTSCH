import { h, navTick } from './dom.js';
import { loadContent } from './content.js';
import { S, status } from './store.js';
import { T } from './i18n.js';
import { stopSpeaking } from './speech.js';
import { heuteView } from './views/heute.js';
import { uebungenView } from './views/uebungen.js';
import { mehrView } from './views/mehr.js';
import { sessionView } from './views/session.js';
import { anrufeView, anrufView } from './views/anrufe.js';
import { geschichteView, kapitelView } from './views/geschichte.js';
import { kasusView } from './views/kasus.js';
import { themenView } from './views/themen.js';
import { artikelView } from './views/artikel.js';
import { gespraecheView } from './views/gespraeche.js';
import { einbuergerungView } from './views/einbuergerung.js';
import { nachschlagenView } from './views/nachschlagen.js';
import { fortschrittView } from './views/fortschritt.js';
import { einstellungenView } from './views/einstellungen.js';

const VIEWS = {
  '': heuteView, uebungen: uebungenView, mehr: mehrView, ueben: sessionView,
  anrufe: anrufeView, anruf: anrufView, geschichte: geschichteView, kapitel: kapitelView, kasus: kasusView,
  einbuergerung: einbuergerungView, themen: themenView, artikel: artikelView, gespraeche: gespraecheView,
  nachschlagen: nachschlagenView, fortschritt: fortschrittView, einstellungen: einstellungenView
};
// Hauptmenü: fünf Einträge; ab 1100 px kommen Themen und Kasus dazu (Klasse „xl“, darunter ausgeblendet).
const NAV = [['', 'heute', '☀️'], ['uebungen', 'ueben', '🎯'], ['gespraeche', 'gespraeche', '💬'],
  ['geschichte', 'geschichte', '📖'], ['mehr', 'mehr', '☰'],
  ['themen', 'themen', '🌍', 'xl'], ['kasus', 'kasus', '🔍', 'xl']];
// Welcher Menüeintrag gehört zu welcher Ansicht? Was unter „Mehr“ steckt, färbt „Mehr“ ein;
// Themen und Kasus färben zusätzlich ihren eigenen Eintrag (sichtbar erst ab 1100 px).
const NAV_OF = {
  ueben: 'uebungen', anruf: 'anrufe', kapitel: 'geschichte',
  artikel: 'mehr', anrufe: 'mehr', einbuergerung: 'mehr', nachschlagen: 'mehr', fortschritt: 'mehr', einstellungen: 'mehr',
  themen: 'themen', kasus: 'kasus'
};
const MEHR_AUCH = ['themen', 'kasus'];   // nur aktiv, solange der eigene Eintrag ausgeblendet ist
// Während einer Runde verschwindet die Menüleiste: dort gibt es „Beenden“.
const RUNDE = (name, params) => name === 'ueben'
  || (name === 'themen' && (params.heute || params.ueben))
  || (name === 'artikel' && params.ueben)
  || (name === 'gespraeche' && (params.ph || params.schwach))
  || (name === 'kasus' && params.ueben)
  || (name === 'anruf');

const root = document.getElementById('view');
const nav = document.getElementById('nav');

function route() {
  const [path, query] = location.hash.replace(/^#\/?/, '').split('?');
  const [name, arg] = path.split('/');
  const params = Object.fromEntries(new URLSearchParams(query || ''));
  navTick();
  const view = VIEWS[name] || heuteView;   // unbekannte Adresse: zurück zu „Heute“
  document.documentElement.dataset.theme = S.settings.theme;
  document.querySelector('meta[name=theme-color]').content = S.settings.theme === 'light' ? '#f9f9f7' : '#0d0d0d';
  stopSpeaking();
  const active = name in NAV_OF ? NAV_OF[name] : (VIEWS[name] ? name : '');
  document.body.classList.toggle('in-runde', !!RUNDE(name, params));
  nav.replaceChildren(...NAV.map(([id, key, emo, extra]) => {
    const an = id === active;
    const klein = id === 'mehr' && MEHR_AUCH.includes(active);
    return h('a', { href: '#/' + id, class: [extra, an ? 'on' : '', klein ? 'on-klein' : ''].filter(Boolean).join(' '),
      title: T(key), 'aria-current': an ? 'page' : null },
      h('span', { class: 'ico' }, emo), h('span', { class: 'lbl' }, T(key)));
  }));
  root.replaceChildren();
  root.className = '';
  view(root, arg, params);
  window.scrollTo(0, 0);
}

// Hinweis, wenn der gespeicherte Fortschritt nicht gelesen werden konnte.
// Er wird dann nicht überschrieben; eine Kopie liegt unter "deutschb1:backup-gesperrt".
function storeNotice() {
  if (status.state !== 'zukunft' && status.state !== 'defekt') return;
  const box = document.getElementById('notice');
  box.hidden = false;
  box.replaceChildren(h('div', { class: 'note' }, '⚠️ ', status.msg,
    ' Dein gespeicherter Fortschritt bleibt unverändert; bis dahin wird nichts gespeichert.'));
}

// „Neue Version verfügbar“: erscheint, wenn ein neuer Service Worker installiert ist
// und wartet. Erst der Knopf aktiviert ihn und lädt die Seite neu.
function updateToast(worker) {
  if (document.querySelector('.toast')) return;
  const t = h('div', { class: 'toast', role: 'status' },
    h('span', {}, '✨ Neue Version verfügbar'),
    h('button', { class: 'btn primary', onclick: () => { reloadWanted = true; worker.postMessage('SKIP_WAITING'); } }, 'Neu laden'),
    h('button', { class: 'icon', 'aria-label': 'Später', title: 'Später', onclick: () => t.remove() }, '×'));
  document.body.append(t);
}
let reloadWanted = false;

async function registerSW() {
  if (!('serviceWorker' in navigator)) return;
  try {
    const reg = await navigator.serviceWorker.register('sw.js');
    if (reg.waiting && navigator.serviceWorker.controller) updateToast(reg.waiting);
    reg.addEventListener('updatefound', () => {
      const w = reg.installing;
      w && w.addEventListener('statechange', () => {
        if (w.state === 'installed' && navigator.serviceWorker.controller) updateToast(w);
      });
    });
    // Nur neu laden, wenn der Nutzer es wollte (beim ersten Besuch übernimmt der Worker sonst auch die Kontrolle).
    navigator.serviceWorker.addEventListener('controllerchange', () => { if (reloadWanted) { reloadWanted = false; location.reload(); } });
    // Installierte App bleibt oft lange offen: beim Zurückkehren nach Updates schauen.
    document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') reg.update().catch(() => {}); });
  } catch { /* ohne Service Worker läuft die App trotzdem, nur nicht offline */ }
}

async function main() {
  document.documentElement.dataset.theme = S.settings.theme;
  storeNotice();
  try {
    await loadContent();
  } catch (e) {
    root.replaceChildren(h('p', {}, 'Die Daten konnten nicht geladen werden: ' + e.message));
    return;
  }
  window.addEventListener('hashchange', route);
  route();
}

window.addEventListener('load', registerSW);

main();
