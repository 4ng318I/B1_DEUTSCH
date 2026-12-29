// Gespräche: gesprochene Situationen auswendig lernen – in vier Phasen, durch Wiederholen.
//   #/gespraeche                       Übersicht: heutige Runde, „Heute im echten Leben“, Themen
//   #/gespraeche/<thema>               Thema: seine Gespräche, Stand, schwache Sätze
//   #/gespraeche/<thema>?g=<id>        Ein Gespräch: die vier Phasen
//   #/gespraeche/<thema>?g=<id>&ph=N   Phase N üben (1 Lesen, 2 Lücken, 3 Auswendig, 4 Automatisch)
//   #/gespraeche/<thema>?schwach=1     Nur die eigenen schwachen Sätze des Themas
// Fortschritt: localStorage "deutschb1:gespraeche" (eigener Bereich, siehe BEREICHE in js/store.js):
//   { g: { <gid>: { ph, best: { <phase>: Quote }, wdh, due, sitzt, frei, pos } },
//     s: { <turn-id>: offene Fehler }, tage: { 'YYYY-MM-DD': Anzahl }, letzte: <gid zuletzt geübt>,
//     echt: { d, ids, ok }, getan: [Ausdruck-IDs] }
// pos (unterbrochene Runde): { ph, rest, gesehen, ersteOk }; das alte Format { ph, rest } wird mitgelesen.
import { h, put, add, today, pct, shuffle, datum, navNow } from '../dom.js';
import { speak, speakAll, speakBtn, stopSpeaking, hatDeutscheStimme } from '../speech.js';
import { norm } from '../exercises/schreiben.js';
import { plus, bereichLesen, bereichSchreiben, tagZaehlen, serieVon, esText, spanischOffen } from '../bereich.js';

const KEY = 'deutschb1:gespraeche';
const WDH = [1, 3, 7, 14, 30];        // Wiederholung der Phase 4 nach n Tagen
const SEK = [5, 8, 12];               // Wartezeit in Phase 4
const SCHWELLE = 80;                  // Prozent beim ersten Versuch, um die nächste Phase zu öffnen
const PHASEN = [
  { n: 1, emo: '📖', titel: 'Lesen', es: 'Leer y escuchar el diálogo entero.' },
  { n: 2, emo: '🧩', titel: 'Lücken', es: 'Escribir las palabras tapadas.' },
  { n: 3, emo: '🧠', titel: 'Auswendig', es: 'Solo con la idea en español.' },
  { n: 4, emo: '⚡', titel: 'Automatisch', es: 'Sin ayuda y con tiempo.' },
];
const RATE = [[2, '✅ Saß'], [1, '🤏 Fast'], [0, '🔁 Noch nicht']];
let D = null;

const frisch = () => ({ g: {}, s: {}, tage: {}, echt: null, getan: [], sek: 8, letzte: '' });
// Beim Lesen werden zwei Altlasten aufgeräumt: Stände der Runde „schwache Sätze“, die nie ein
// Gespräch waren, und widersprüchliche Stände (sitzt gewinnt: Phase 4, keine Wiederholung offen).
function lesen() {
  const P = bereichLesen(KEY, frisch);
  for (const [gid, z] of Object.entries(P.g)) {
    if (gid.endsWith('-schwach')) { delete P.g[gid]; continue; }
    if (z.sitzt && (z.ph !== 4 || z.due)) { z.ph = 4; z.due = ''; }
  }
  return P;
}
const schreiben = P => bereichSchreiben(KEY, P);

const zFrisch = () => ({ ph: 1, best: {}, wdh: 0, due: '', sitzt: false, frei: false, pos: null });
const zustand = (P, gid) => ({ ...zFrisch(), ...(P.g[gid] || {}) });
const setzen = (P, gid, z) => { P.g[gid] = z; schreiben(P); };

const alleG = () => D.themen.flatMap(t => t.gespraeche.map(g => ({ ...g, thema: t })));
const meine = g => g.turns.filter(x => x.wer === 'ich');
// Fällige Wiederholungen, die älteste zuerst
const faellig = P => alleG().filter(g => { const z = zustand(P, g.id); return z.due && !z.sitzt && z.due <= today(); })
  .sort((a, b) => (zustand(P, a.id).due < zustand(P, b.id).due ? -1 : 1));

// Gespräche, an denen jetzt gearbeitet werden kann: offen, noch nicht durch und keine
// Wiederholung, die erst in der Zukunft dran ist (die würde sonst alles Weitere verdecken).
const dran = (P, g) => {
  const z = zustand(P, g.id);
  return offen(P, g) && !z.sitzt && !(z.due && z.due > today());
};

// Das Gespräch, an dem gerade gearbeitet wird: erst das nächste offene des zuletzt geübten
// Themas, danach das erste offene der übrigen Themen.
function aktuell(P) {
  const kand = alleG().filter(g => dran(P, g));
  if (!kand.length) return null;
  const letzte = P.letzte && alleG().find(g => g.id === P.letzte);
  return (letzte && kand.find(g => g.thema.id === letzte.thema.id)) || kand[0];
}

// Freigabe: das erste Gespräch immer, danach erst, wenn beim vorherigen Phase 3 bestanden ist.
function offen(P, g) {
  if (g.nr === 1 || zustand(P, g.id).frei) return true;
  const vor = g.thema.gespraeche[g.nr - 2];
  return (zustand(P, vor.id).best[3] || 0) >= SCHWELLE;
}

export const serie = (P = lesen()) => serieVon(P);

const laden = () => fetch('data/gespraeche.json').then(r => { if (!r.ok) throw new Error('gespraeche.json: ' + r.status); return r.json(); });

// Für die Tageskarte: das Ziel ist die älteste fällige Wiederholung, sonst das aktuelle Gespräch.
export const gespraecheInfo = async () => {
  D = D || await laden();
  const P = lesen();
  const f = faellig(P);
  const a = f[0] || aktuell(P);
  return { faellig: f.length, serie: serie(P), heute: P.tage[today()] || 0, tage: P.tage,
           aktuell: a && { id: a.id, titel: a.titel, thema: a.thema.id, ph: zustand(P, a.id).ph, wdh: !!f.length },
           sitzt: alleG().filter(g => zustand(P, g.id).sitzt).length, gesamt: alleG().length };
};

// Eine laufende Runde: beim Verlassen der Seite Stimme und Uhr anhalten und die Stelle merken.
let laufend = null;
function anhalten() {
  if (!laufend) return;
  clearTimeout(laufend.uhr);
  stopSpeaking();
  laufend.merken();
  laufend = null;
}
window.addEventListener('hashchange', anhalten);

// ---------- Bewertung eines Zuges ----------
function schwach(P, id, richtig) {
  const n = P.s[id] || 0;
  const neu = richtig ? Math.max(0, n - 1) : Math.min(4, n + 2);
  if (neu) P.s[id] = neu; else delete P.s[id];
}

// Eine Runde ist zu Ende. wdh und due bewegen sich nur beim ersten Bestehen der Phase 4 und
// bei einer fälligen Wiederholung. Freiwilliges Üben zählt nur für die beste Quote, den Tag und
// die schwachen Sätze: Es bringt einen weder schneller zu „Sitzt“ noch zurück in Phase 3.
function rundeFertig(P, g, ph, quote) {
  const z = zustand(P, g.id);
  z.best[ph] = Math.max(z.best[ph] || 0, quote);
  z.pos = null;
  const pflicht = ph === 4 && !z.sitzt && (!z.wdh || (z.due && z.due <= today()));
  if (ph < 4) {
    if (quote >= SCHWELLE) z.ph = Math.max(z.ph, ph + 1);
  } else if (pflicht) {
    if (quote >= SCHWELLE) {
      z.wdh++;
      if (z.wdh <= WDH.length) z.due = plus(WDH[z.wdh - 1]);
      else { z.sitzt = true; z.due = ''; }
    } else { z.ph = 3; z.wdh = 0; z.due = ''; }   // in der Wiederholung durchgefallen
  }
  tagZaehlen(P);
  P.letzte = g.id;
  setzen(P, g.id, z);
  return z;
}

// ---------- Phase 1: Lesen ----------
function lesenPhase(root, g, fertig) {
  const chat = h('div', { class: 'chat' });
  // Der Schalter steht da, wo die Einstellung „Spanisch: Viel“ es vorgibt.
  let spanisch = spanischOffen();
  const schalter = h('label', { class: 'row small' },
    h('input', { type: 'checkbox', checked: spanisch, onchange: e => { spanisch = e.target.checked; chat.classList.toggle('ohne-es', !spanisch); } }),
    'Spanisch zeigen');
  for (const x of g.turns) {
    if (x.wer === 'p') chat.append(h('div', { class: 'bubble p' }, speakBtn(x.de),
      h('div', {}, h('span', {}, x.de), h('div', { class: 'cue es' }, x.es))));
    else chat.append(h('div', { class: 'card turn' },
      h('div', { class: 'model' }, speakBtn(x.modell), h('span', {}, x.modell)),
      h('div', { class: 'cue es' }, x.es)));
  }
  put(root, kopf(g),
    h('p', { class: 'muted small' }, '📖 Phase 1: Lies und hör das ganze Gespräch. ' + (hatDeutscheStimme() ? 'Mit ▶ hörst du jeden Satz.' : 'Ohne deutsche Stimme liest du nur mit.')),
    schalter,
    hatDeutscheStimme() ? h('div', { class: 'row' }, h('button', { class: 'btn', onclick: () => speakAll(g.turns.map(x => x.de || x.modell)) }, '▶ Ganzes Gespräch')) : null,
    chat,
    h('div', { class: 'row', style: 'margin-top:14px' },
      h('button', { class: 'btn primary', onclick: () => { stopSpeaking(); fertig(100); } }, 'Gelesen – weiter zu den Lücken')));
  chat.classList.toggle('ohne-es', !spanisch);
}

const kopf = g => h('h1', {}, g.thema.emoji + ' ' + g.titel);

// ---------- Runde über einzelne Züge (Phasen 2–4) ----------
// ids: die noch offenen Züge; falsch beantwortete hängen wieder hinten an.
// stelle: eine unterbrochene Runde fortsetzen ({ rest, gesehen, ersteOk }).
function zugRunde(root, g, ph, stelle, P, fertig) {
  const rest = [...stelle.rest];
  const ersteOk = new Set(stelle.ersteOk || []), gesehen = new Set(stelle.gesehen || []);
  const box = h('div');
  const stand = h('div', { class: 'muted small' });
  put(root, kopf(g), h('p', { class: 'muted small' }, PHASEN[ph - 1].emo + ' Phase ' + ph + ': ' + PHASEN[ph - 1].es), stand, box);
  // Beim Verlassen nur die Stelle sichern, und zwar auf dem frischen Stand aus dem Speicher:
  // ein zwischendurch anderswo geschriebener Fortschritt soll nicht überschrieben werden.
  // Die Runde „schwache Sätze“ ist kein Gespräch und bekommt darum keinen eigenen Stand.
  laufend = { uhr: null, merken: () => {
    if (g.fluechtig) return;
    const akt = lesen();
    setzen(akt, g.id, { ...zustand(akt, g.id),
      pos: rest.length ? { ph, rest, gesehen: [...gesehen], ersteOk: [...ersteOk] } : null });
  } };

  function weiter() {
    clearTimeout(laufend.uhr);
    // Gesamtzahl der Runde: jeder Satz zählt einmal, auch wenn er nach einem Fehler wieder hinten ansteht.
    const gesamt = new Set([...gesehen, ...rest]).size;
    stand.textContent = `Noch ${rest.length} von ${gesamt} · richtig beim ersten Mal: ${ersteOk.size}`;
    if (!rest.length) {
      laufend = null;
      return fertig(gesehen.size ? Math.round(ersteOk.size * 100 / gesehen.size) : 100);
    }
    const id = rest[0];
    const turn = g.turns.find(x => x.id === id);
    const erst = !gesehen.has(id);   // beim ersten Mal gezeigt? (gezählt wird erst beim Antworten)
    const mein = ++zugNr;
    const bewerten = ok => {
      gesehen.add(id);
      rest.shift();
      if (ok) { if (erst) ersteOk.add(id); } else rest.push(id);
      schwach(P, id, ok);
      schreiben(P);
      laufend && laufend.merken();
      weiter();
    };
    put(box, zug(g, turn, ph, bewerten, P, mein));
    box.firstChild && box.firstChild.scrollIntoView({ block: 'nearest' });
  }
  weiter();
}

// Der Satz des Partners vor dem eigenen Zug (Anlass für die Antwort)
const davor = (g, turn) => {
  const i = g.turns.indexOf(turn);
  for (let k = i - 1; k >= 0; k--) if (g.turns[k].wer === 'p') return g.turns[k];
  return null;
};

// Der Satz des Partners: in den Phasen 2 und 3 steht die Übersetzung verdeckt darunter
// (ein Tipp deckt sie auf), in Phase 4 gar nicht.
function partnerBlase(p, ph) {
  const innen = h('div', {}, h('span', {}, p.de));
  // In den Phasen 2 und 3 steht die Übersetzung verdeckt darunter, in Phase 4 gar nicht.
  if (ph < 4) innen.append(h('div', { class: 'cue es veil', title: 'Tippen für die Übersetzung', onclick: e => e.target.classList.remove('veil') }, p.es));
  return h('div', { class: 'bubble p' }, speakBtn(p.de), innen);
}

// Laufende Nummer des gezeigten Zuges: Rückrufe eines älteren Zuges tun nichts mehr.
let zugNr = 0;

function zug(g, turn, ph, bewerten, P, mein) {
  const p = davor(g, turn);
  const karte = h('div', { class: 'card turn' });
  const anlass = p ? partnerBlase(p, ph) : null;
  if (ph === 2) { if (p) speak(p.de); return h('div', {}, anlass, luecken(turn, bewerten, karte)); }
  if (ph === 3) { if (p) speak(p.de); return h('div', {}, anlass, auswendig(turn, bewerten, karte, true)); }
  return h('div', {}, anlass, automatisch(turn, bewerten, karte, P, p, mein));
}

// Phase 2: die Wörter aus „luecken“ sind verdeckt und werden getippt.
function luecken(turn, bewerten, karte) {
  const felder = [];
  const zeile = h('div', { class: 'luecken-satz' });
  let rest = turn.modell;
  for (const w of turn.luecken) {
    const re = new RegExp('(?<!\\p{L})' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?!\\p{L})', 'u');
    const m = re.exec(rest);
    if (!m) continue;
    zeile.append(document.createTextNode(rest.slice(0, m.index)));
    const inp = h('input', { type: 'text', class: 'luecke-eingabe', size: Math.max(4, w.length), 'aria-label': 'Fehlendes Wort' });
    felder.push([inp, w]);
    zeile.append(inp);
    rest = rest.slice(m.index + w.length);
  }
  zeile.append(document.createTextNode(rest));
  const fb = h('div');
  const pruefen = h('button', { class: 'btn primary', style: 'margin-top:10px', onclick: () => {
    const ok = felder.every(([i, w]) => norm(i.value) === norm(w));
    felder.forEach(([i, w]) => i.classList.add(norm(i.value) === norm(w) ? 'ok' : 'bad'));
    pruefen.remove();
    put(fb, h('div', { class: ok ? 'verdict ok' : 'verdict bad' }, ok ? '✅ Richtig' : '❌ Richtig wäre:'),
      ok ? null : h('div', { class: 'model' }, speakBtn(turn.modell), h('span', {}, turn.modell)),
      h('div', { class: 'hint' }, turn.hinweis),
      h('button', { class: 'btn primary', onclick: () => bewerten(ok) }, ok ? 'Weiter →' : 'Noch einmal später'));
  } }, 'Prüfen');
  add(karte, h('div', { class: 'task' }, turn.es), zeile, pruefen, fb);
  felder[0] && setTimeout(() => felder[0][0].focus(), 50);
  return karte;
}

// Phase 3: nur das spanische Stichwort; schreiben (Vergleich mit norm) oder laut sagen (Selbsteinschätzung).
function auswendig(turn, bewerten, karte, mitEs) {
  const fb = h('div');
  const eingabe = h('textarea', { placeholder: 'Schreiben – oder laut sagen und vergleichen', 'aria-label': 'Deine Antwort' });
  const modellZeigen = (eigene, ok) => {
    put(fb, eigene ? h('div', { class: 'mine' }, eigene) : null,
      h('div', { class: 'muted small' }, 'Modell:'),
      h('div', { class: 'model' }, speakBtn(turn.modell), h('span', {}, turn.modell)),
      h('div', { class: 'hint' }, turn.hinweis),
      ok === true ? h('div', { class: 'verdict ok' }, '✅ Richtig')
      : ok === false ? h('div', { class: 'rate' },
          h('div', { class: 'muted small' }, 'Dein Satz stand nicht in der Liste – entscheide selbst:'),
          h('div', { class: 'row', style: 'margin-top:6px' },
            h('button', { class: 'btn r2', onclick: () => bewerten(true) }, '✅ Mein Satz war auch richtig'),
            h('button', { class: 'btn r0', onclick: () => bewerten(false) }, '🔁 Ich hatte es falsch')))
      : h('div', { class: 'rate' },
          h('div', { class: 'muted small' }, 'Eigene Einschätzung – saß der Satz?'),
          h('div', { class: 'row', style: 'margin-top:6px' }, RATE.map(([val, label]) =>
            h('button', { class: 'btn r' + val, onclick: () => bewerten(val === 2) }, label)))),
      ok === true ? h('button', { class: 'btn primary', style: 'margin-top:10px', onclick: () => bewerten(true) }, 'Weiter →') : null);
  };
  add(karte, mitEs ? h('div', { class: 'task' }, turn.es) : null, eingabe,
    h('div', { class: 'row', style: 'margin-top:8px' },
      h('button', { class: 'btn primary', onclick: () => {
        const mein = eingabe.value.trim();
        eingabe.remove();
        if (!mein) return modellZeigen('', null);
        modellZeigen(mein, turn.akzeptiert.some(a => norm(a) === norm(mein)));
      } }, 'Vergleichen')),
    fb);
  return karte;
}

// Phase 4: kein Spanisch, keine Hilfe. Nach den eingestellten Sekunden kommt das Modell.
function automatisch(turn, bewerten, karte, P, p, mein) {
  const sek = SEK.includes(P.sek) ? P.sek : 8;
  const uhrText = h('div', { class: 'uhr' }, `⏱️ ${sek} s`);
  const fb = h('div');
  let rest = sek;
  const zeigen = () => {
    clearTimeout(laufend.uhr);
    uhrText.remove();
    put(fb, h('div', { class: 'model' }, speakBtn(turn.modell), h('span', {}, turn.modell)),
      h('div', { class: 'rate' },
        h('div', { class: 'muted small' }, 'Eigene Einschätzung – saß der Satz?'),
        h('div', { class: 'row', style: 'margin-top:6px' }, RATE.map(([val, label]) =>
          h('button', { class: 'btn r' + val, onclick: () => bewerten(val === 2) }, label)))));
  };
  const tick = () => {
    rest--;
    if (rest <= 0) return zeigen();
    uhrText.textContent = `⏱️ ${rest} s`;
    laufend.uhr = setTimeout(tick, 1000);
  };
  // Erst sprechen lassen, dann zählen: Sonst läuft die Uhr, während der Partner noch redet.
  const dieRunde = laufend;
  const starten = () => { if (laufend !== dieRunde || mein !== zugNr) return; laufend.uhr = setTimeout(tick, 1000); };
  if (p && hatDeutscheStimme()) { uhrText.textContent = '🗣️ …'; speak(p.de, null, () => { uhrText.textContent = `⏱️ ${rest} s`; starten(); }); }
  else starten();
  add(karte, uhrText, h('div', { class: 'row' }, h('button', { class: 'btn', onclick: zeigen }, 'Modell zeigen')), fb);
  return karte;
}

// ---------- Ansichten ----------
function abschluss(root, g, ph, quote, z, zurueck, vonHeute) {
  const neu = quote >= SCHWELLE;
  put(root, kopf(g),
    h('h2', {}, `${quote} % beim ersten Mal`),
    h('p', { class: 'note' + (neu ? ' gut' : '') },
      ph < 4 ? (neu ? `✅ Phase ${ph + 1} ist offen.` : `Noch einmal: Ab ${SCHWELLE} % öffnet sich Phase ${ph + 1}.`)
      : !neu && !z.due && !z.sitzt ? 'Zurück in Phase 3 – da festigt sich der Satzbau.'
      : z.sitzt ? '🏆 Sitzt! Dieses Gespräch ist durch.'
      : neu ? (z.due ? `✅ Wiederholung am ${datum(z.due)}.` : '✅ Geübt – die Wiederholung bleibt, wo sie war.')
      : 'Geübt – gezählt wird nur die beste Quote.'),
    h('div', { class: 'row', style: 'margin-top:12px' },
      vonHeute ? h('a', { class: 'btn primary', href: '#/' }, '☀️ Weiter mit Heute') : null,
      h('button', { class: vonHeute ? 'btn' : 'btn primary', onclick: zurueck }, 'Zum Gespräch'),
      h('a', { class: 'btn', href: '#/gespraeche/' + g.thema.id }, 'Thema'),
      h('a', { class: 'btn', href: '#/gespraeche' }, 'Übersicht')));
}

function gespraech(root, g, P) {
  const z = zustand(P, g.id);
  const frei = offen(P, g);
  const zeile = p => {
    const auf = p.n <= z.ph && frei;
    const best = z.best[p.n] || 0;
    return h('div', { class: 'card' + (auf ? '' : ' zu') },
      h('h3', {}, h('span', { class: 'emo' }, p.emo), `Phase ${p.n}: ${p.titel}`),
      h('div', { class: 'muted small' }, p.es),
      h('div', { class: 'meter' }, h('i', { style: `width:${Math.min(100, best)}%` })),
      h('div', { class: 'muted small' }, best ? `beste Quote: ${best} %` : 'noch nicht geübt'),
      auf ? h('div', { class: 'row', style: 'margin-top:8px' },
        h('a', { class: 'btn' + (p.n === z.ph ? ' primary' : ''), href: `#/gespraeche/${g.thema.id}?g=${g.id}&ph=${p.n}` },
          '▶ ' + (z.pos && z.pos.ph === p.n ? 'Weiter' : 'Üben'))) : h('div', { class: 'muted small' }, '🔒 Noch zu'));
  };
  put(root, h('a', { href: '#/gespraeche/' + g.thema.id, class: 'back' }, '← ' + g.thema.titel),
    kopf(g), esText(g.es, 'cue es'),
    h('p', { class: 'muted small' }, '🗣️ Im Gespräch: ' + g.partner + ' · ' + meine(g).length + ' eigene Sätze'),
    z.sitzt ? h('p', { class: 'note gut' }, '🏆 Sitzt') : null,
    z.due && !z.sitzt ? h('p', { class: 'muted small' }, 'Nächste Wiederholung: ' + datum(z.due)) : null,
    frei ? null : h('p', { class: 'note' }, '🔒 Dieses Gespräch öffnet sich, wenn beim vorherigen Phase 3 sitzt. ',
      h('a', { href: `#/gespraeche/${g.thema.id}?g=${g.id}&frei=1`, class: 'small' }, 'Trotzdem öffnen')),
    h('div', { class: 'grid', style: 'margin-top:14px' }, PHASEN.map(zeile)),
    h('h2', {}, '🗂️ Ausdrücke'),
    h('table', { class: 't themen-w' }, g.ausdruecke.map(a =>
      h('tr', {}, h('td', {}, h('b', {}, a.de), ' ', speakBtn(a.de)), h('td', {}, esText(a.es, 'es'))))));
}

function thema(root, t, P) {
  const schw = t.gespraeche.flatMap(g => meine(g).filter(x => P.s[x.id])).length;
  put(root, h('a', { href: '#/gespraeche', class: 'back' }, '← Gespräche'),
    h('h1', {}, t.emoji + ' ' + t.titel), h('p', { class: 'muted' }, t.hinweis),
    schw ? h('div', { class: 'row' }, h('a', { class: 'btn', href: `#/gespraeche/${t.id}?schwach=1` }, `🔁 Nur meine schwachen Sätze (${schw})`)) : null,
    h('div', { class: 'grid', style: 'margin-top:14px' }, t.gespraeche.map(g0 => {
      const g = { ...g0, thema: t }, z = zustand(P, g.id), frei = offen(P, g);
      return h('a', { class: 'card' + (frei ? '' : ' zu'), href: `#/gespraeche/${t.id}?g=${g.id}`, style: 'text-decoration:none;color:inherit' },
        h('h3', {}, h('span', { class: 'emo' }, z.sitzt ? '🏆' : frei ? PHASEN[z.ph - 1].emo : '🔒'), `${g.nr}. ${g.titel}`),
        esText(g.es, 'muted small es'),
        h('div', { class: 'meter' }, h('i', { style: `width:${pct(Math.min(4, z.sitzt ? 4 : z.ph - 1), 4)}%` })),
        h('div', { class: 'muted small' }, z.sitzt ? 'Sitzt' : frei ? `Phase ${z.ph} von 4 · ${meine(g).length} Sätze` : 'Noch zu'));
    })));
}

// „Heute im echten Leben“: drei Ausdrücke aus schon begonnenen Gesprächen für ein echtes Gespräch.
function echtListe(P) {
  const alle = [];
  for (const g of alleG()) {
    if (!P.g[g.id]) continue;
    g.ausdruecke.forEach((a, i) => alle.push({ id: `${g.id}-a${i + 1}`, de: a.de, es: a.es, woher: g.titel }));
  }
  const getan = new Set(P.getan);
  if (!P.echt || P.echt.d !== today()) {
    // Was gestern offen geblieben ist, kommt heute wieder; Abgehaktes fällt raus.
    P.echt = { d: today(), ids: ((P.echt && P.echt.ids) || []).filter(id => !getan.has(id)).slice(0, 3), ok: [] };
  }
  if (P.echt.ids.length < 3) {   // auffüllen, sobald neue Gespräche begonnen sind
    for (const a of alle) {
      if (P.echt.ids.length >= 3) break;
      if (!getan.has(a.id) && !P.echt.ids.includes(a.id)) P.echt.ids.push(a.id);
    }
  }
  schreiben(P);
  return P.echt.ids.map(id => alle.find(a => a.id === id)).filter(Boolean);
}

// „Heute im echten Leben“ für die Heute-Seite: die offenen Ausdrücke und wie viele heute schon gesagt sind
export const echtInfo = async () => {
  D = D || await laden();
  const P = lesen();
  return { liste: echtListe(P), ok: (P.echt && P.echt.ok.length) || 0 };
};

export function echtGesagt(id) {
  const P = lesen();
  if (!P.echt) return;
  P.echt.ok.push(id);
  P.getan.push(id);
  P.echt.ids = P.echt.ids.filter(x => x !== id);
  schreiben(P);
}

function uebersicht(root, P) {
  const f = faellig(P), a = aktuell(P);
  const heute = [...f, ...(a && !f.some(x => x.id === a.id) ? [a] : [])];
  const echt = echtListe(P);
  put(root, h('h1', {}, '💬 Gespräche'),
    h('p', { class: 'muted' }, 'Gesprochene Situationen so lange wiederholen, bis sie sitzen. Alle Personen und Firmen sind erfunden.'),
    h('div', { class: 'card c-geschichte' },
      h('h3', {}, h('span', { class: 'emo' }, '📅'), 'Heute dran'),
      h('div', { class: 'muted small' }, `${f.length} Wiederholung(en) · Serie ${serie(P)} Tag(e)`),
      heute.length
        ? h('div', { class: 'row', style: 'margin-top:10px' }, heute.slice(0, 3).map((g, i) =>
            h('a', { class: i ? 'btn' : 'btn primary', href: `#/gespraeche/${g.thema.id}?g=${g.id}&ph=${zustand(P, g.id).ph}` },
              (f.some(x => x.id === g.id) ? '🔁 ' : '▶ ') + g.titel)))
        : h('div', { class: 'muted small', style: 'margin-top:10px' }, '🎉 Für heute ist alles erledigt.')),
    h('div', { class: 'card', style: 'margin-top:12px' },
      h('h3', {}, h('span', { class: 'emo' }, '🗣️'), 'Heute im echten Leben'),
      h('div', { class: 'muted small' }, `Sag diese Sätze heute einer echten Person. Was offen bleibt, kommt morgen wieder.${P.echt && P.echt.ok.length ? ' Heute schon gesagt: ' + P.echt.ok.length + '.' : ''}`),
      echt.length ? h('ul', { class: 'plain echt' }, echt.map(x => {
        return h('li', {}, h('label', { class: 'row' },
          h('input', { type: 'checkbox', onchange: e => { if (e.target.checked) { echtGesagt(x.id); rerenderHash(); } } }),
          h('span', {}, h('b', {}, x.de), ' ', speakBtn(x.de), esText(x.es + ' · ' + x.woher, 'muted small es'))));
      })) : h('div', { class: 'muted small', style: 'margin-top:8px' }, 'Fang ein Gespräch an, dann stehen hier Sätze für heute.')),
    h('div', { class: 'grid', style: 'margin-top:14px' }, D.themen.map(t =>
      h('a', { class: 'card', href: '#/gespraeche/' + t.id, style: 'text-decoration:none;color:inherit' },
        h('h3', {}, h('span', { class: 'emo' }, t.emoji), t.titel),
        esText(t.es, 'muted small es'),
        h('div', { class: 'meter' }, h('i', { style: `width:${pct(t.gespraeche.filter(g => zustand(P, g.id).sitzt).length, t.gespraeche.length)}%` })),
        h('div', { class: 'muted small' }, `${t.gespraeche.filter(g => zustand(P, g.id).ph > 1 || zustand(P, g.id).sitzt).length} von ${t.gespraeche.length} begonnen`)))),
    h('p', { class: 'muted small', style: 'margin-top:14px' }, '⏱️ Wartezeit in Phase 4: ',
      h('span', { class: 'row' }, SEK.map(s => h('button', { class: 'btn small' + (P.sek === s ? ' on' : ''),
        onclick: () => { P.sek = s; schreiben(P); rerenderHash(); } }, s + ' s')))));
}

const rerenderHash = () => window.dispatchEvent(new Event('hashchange'));

export async function gespraecheView(root, arg, params) {
  anhalten();
  put(root, h('p', { class: 'muted' }, 'Lädt …'));
  const nav = navNow();
  try { D = D || await laden(); }
  catch (e) { return put(root, h('p', {}, 'Die Gespräche konnten nicht geladen werden: ' + e.message)); }
  if (nav !== navNow()) return;   // inzwischen ist eine andere Seite offen
  const P = lesen();
  const t = D.themen.find(x => x.id === arg);
  if (!t) return uebersicht(root, P);
  root.className = 'c-geschichte';

  if (params.schwach) {
    const ids = t.gespraeche.flatMap(g0 => meine({ ...g0, thema: t }).filter(x => P.s[x.id]).map(x => ({ g: g0, x })));
    if (!ids.length) return thema(root, t, P);
    // Alle schwachen Sätze des Themas in einer Runde, in Phase 3 (nur die Idee auf Spanisch)
    const eins = { ...t.gespraeche[0], id: t.id + '-schwach', thema: t, titel: 'Schwache Sätze', fluechtig: true,
      turns: shuffle(ids).flatMap(({ g, x }) => {
        const p = davor({ ...g, thema: t }, x);
        return p ? [p, x] : [x];
      }) };
    return zugRunde(root, eins, 3, { rest: meine(eins).map(x => x.id) }, P, () => {
      const akt = lesen();
      tagZaehlen(akt); schreiben(akt);
      put(root, h('a', { href: '#/gespraeche/' + t.id, class: 'back' }, '← ' + t.titel),
        h('h2', {}, '✅ Runde fertig'), h('p', {}, 'Die Sätze, die noch wackeln, bleiben in der Liste.'));
    });
  }

  const g0 = t.gespraeche.find(x => x.id === params.g);
  if (!g0) return thema(root, t, P);
  const g = { ...g0, thema: t };
  if (params.frei) {
    const z = zustand(P, g.id); z.frei = true; setzen(P, g.id, z);
  }
  const ph = Number(params.ph || 0);
  if (!ph || !offen(P, g) || ph > zustand(P, g.id).ph) return gespraech(root, g, P);

  const zurueck = () => { location.hash = `#/gespraeche/${t.id}?g=${g.id}`; };
  const fertig = quote => abschluss(root, g, ph, quote, rundeFertig(P, g, ph, quote), zurueck, params.von === 'heute');
  if (ph === 1) return lesenPhase(root, g, fertig);
  const z = zustand(P, g.id);
  // Unterbrochene Runde fortsetzen – samt dem, was beim ersten Mal saß (altes Format: nur rest)
  const pos = z.pos && z.pos.ph === ph ? z.pos : null;
  const rest = pos ? pos.rest.filter(id => g.turns.some(x => x.id === id)) : [];
  const stelle = rest.length
    ? { rest, gesehen: (pos.gesehen || []).filter(id => g.turns.some(x => x.id === id)), ersteOk: (pos.ersteOk || []).filter(id => g.turns.some(x => x.id === id)) }
    : { rest: meine(g).map(x => x.id) };
  zugRunde(root, g, ph, stelle, P, fertig);
}
