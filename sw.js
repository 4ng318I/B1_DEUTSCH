// Service Worker: alles vorab cachen (offline ab dem ersten Besuch), danach "cache-first":
// Was im Cache dieser VERSION liegt, kommt immer von dort und wird nicht nachgeladen.
// So mischen sich nie Dateien zweier Versionen und jeder Besuch kostet keinen neuen Download.
// Neue Dateien erreichen die App nur über die Installation einer neuen VERSION.
//
// Bei jeder Veröffentlichung VERSION erhöhen: Dann installiert der Browser den neuen
// Worker, die App zeigt „Neue Version verfügbar“ und lädt erst auf Knopfdruck neu.
//
// Der Ursprung (4ng318i.github.io) wird von allen Pages-Projekten geteilt. Deshalb
// trägt der Cache ein eigenes Präfix und es werden NUR eigene Caches gelöscht.
const PREFIX = 'deutschb1-';
const VERSION = 38;
const CACHE = PREFIX + 'v' + VERSION;
const LEGACY_CACHES = []; // Cache-Namen früherer Veröffentlichungen (für B1 keine)
const ASSETS = [
  './', 'index.html', 'manifest.webmanifest', 'css/app.css',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-maskable-512.png',
  'icons/apple-touch-icon.png', 'icons/favicon-32.png', 'icons/icon.svg',
  'js/app.js', 'js/dom.js', 'js/store.js', 'js/content.js', 'js/scheduler.js', 'js/bereich.js',
  'js/i18n.js', 'js/speech.js', 'js/charts.js', 'js/kapitel.js', 'js/kasus.js', 'js/auswertung.js', 'js/satzfehler.js',
  'js/exercises/choice.js', 'js/exercises/satzbau.js', 'js/exercises/konnektor.js',
  'js/exercises/luecke.js', 'js/exercises/detektiv.js',
  'js/exercises/natuerlich.js', 'js/exercises/fehler.js', 'js/exercises/schreiben.js', 'js/exercises/umformen.js', 'js/exercises/kurz.js', 'js/exercises/cloze.js', 'js/exercises/diktat.js',
  'js/views/heute.js', 'js/views/uebungen.js', 'js/views/mehr.js', 'js/views/weiterlernen.js',
  'js/views/session.js', 'js/views/anrufe.js',
  'js/views/nachschlagen.js', 'js/views/fortschritt.js', 'js/views/einstellungen.js',
  'js/views/geschichte.js', 'js/views/kasus.js', 'js/views/einbuergerung.js', 'js/views/themen.js', 'js/views/artikel.js', 'js/views/gespraeche.js',
  'data/index.json', 'data/ui.json', 'data/wortschatz.json', 'data/redemittel.json',
  'data/anrufe.json', 'data/grammatik.json', 'data/kasus.json', 'data/etiketten.json', 'data/satzbau.json',
  'data/saetze-telefon.json', 'data/saetze-anfrage.json', 'data/saetze-termin.json',
  'data/saetze-email.json', 'data/saetze-abteilung.json', 'data/saetze-dienstleister.json',
  'data/geschichte-kap01.json', 'data/geschichte-kap02.json',
  'data/geschichte-kap03.json', 'data/geschichte-kap04.json',
  'data/geschichte-kap05.json', 'data/geschichte-kap06.json',
  'data/geschichte-kap07.json', 'data/geschichte-kap08.json',
  'data/geschichte-kap09.json', 'data/geschichte-kap10.json', 'data/geschichte-kap11.json', 'data/geschichte-kap12.json',
  'data/geschichte-kap13.json', 'data/geschichte-kap14.json', 'data/geschichte-kap15.json', 'data/geschichte-kap16.json',
  'data/uebungen-natuerlich.json', 'data/uebungen-fehler.json', 'data/uebungen-umformen.json', 'data/uebungen-kurz.json', 'data/uebungen-cloze.json', 'data/uebungen-diktat.json',
  'data/praxis.json', 'data/einbuergerung.json', 'data/themen.json', 'data/artikel.json', 'data/gespraeche.json',
  ...Array.from({ length: 55 }, (_, i) => `data/ebt/${i + 1}.webp`)
];

// Kein skipWaiting bei der Installation: Eine neue Version wartet, bis die App
// sie per Nachricht aktiviert (Knopf „Neu laden“). Beim allerersten Besuch gibt es
// keinen alten Worker, dann wird der neue ohnehin sofort aktiv.
self.addEventListener('install', e => {
  // cache: 'reload' umgeht den HTTP-Cache, damit wirklich die neuen Dateien geladen werden
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS.map(u => new Request(u, { cache: 'reload' })))));
});

self.addEventListener('message', e => {
  if (e.data === 'SKIP_WAITING') self.skipWaiting();
});

self.addEventListener('activate', e => {
  const mine = k => (k.startsWith(PREFIX) || LEGACY_CACHES.includes(k)) && k !== CACHE;
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(mine).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith(
    caches.open(CACHE).then(async cache => {
      const cached = await cache.match(req, { ignoreSearch: true });
      if (cached) return cached;
      // Nicht im Cache: aus dem Netz holen, aber NICHT in den Cache dieser Version schreiben
      // (validate.py sorgt dafür, dass alle ausgelieferten Dateien in ASSETS stehen).
      const res = await fetch(req).catch(() => null);
      return res || new Response('Offline', { status: 503, statusText: 'Offline' });
    })
  );
});
