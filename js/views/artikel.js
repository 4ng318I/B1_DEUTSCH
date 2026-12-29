// 🏷️ Artikel: der, die oder das? Regeln zum Nachlesen und viele kurze Runden zum Auswendiglernen.
//   #/artikel                      Übersicht: tägliche Runde, Blitz, schwache Wörter, Gruppen
//   #/artikel/regeln               alle Regeln mit Beispielen aus der Liste
//   #/artikel/<gruppe>             Wörter einer Gruppe, nach Artikel sortiert
//   ?ueben=1                       Runde (alle Gruppen: Fälliges zuerst, dann Neues; mit Gruppe nur diese)
//   ?ueben=1&regel=<id> · &schwach=1 · &modus=schreiben · &modus=blitz (60 Sekunden)
// Ein falsches Wort kommt in derselben Runde wieder, bis es stimmt.
// Fortschritt: localStorage "deutschb1:artikel" = { b: { id: [Kasten, fällig, letzte Antwort, Fehlerpunkte] },
// tage: { 'YYYY-MM-DD': Antworten }, blitz: Rekord }.
import { h, put, shuffle, today, pct, navNow, rerender, cap } from '../dom.js';
import { speakBtn, hatDeutscheStimme } from '../speech.js';
import { plus, bereichLesen, bereichSchreiben, tagZaehlen, serieVon, esText } from '../bereich.js';
import { norm } from '../exercises/schreiben.js';

const KEY = 'deutschb1:artikel';
const RUNDE = 20;
const ABSTAND = 3;      // so viele Aufgaben später kommt ein falsches Wort wieder
const SITZT = 4;        // ab diesem Kasten gilt ein Wort als gelernt
const BLITZ_SEK = 60;
const INTERVALL = [0, 1, 2, 4, 8, 16, 32]; // Tage je Kasten
const ARTIKEL = ['der', 'die', 'das'];
const AKK = { der: 'den', die: 'die', das: 'das' };
let D = null;

const frisch = () => ({ b: {}, tage: {}, blitz: 0 });
const lesen = () => bereichLesen(KEY, frisch);
const schreiben = P => bereichSchreiben(KEY, P);

const laden = async () => {
  const r = await fetch('data/artikel.json');
  if (!r.ok) throw new Error('artikel.json: ' + r.status);
  const d = await r.json();
  d.gruppen.forEach(g => g.woerter.forEach(w => { w.g = g; }));
  return d;
};
const alle = () => D.gruppen.flatMap(g => g.woerter);
const faellig = (P, ws) => ws.filter(w => P.b[w.id] && P.b[w.id][1] <= today());
const schwache = (P, ws) => ws.filter(w => P.b[w.id] && P.b[w.id][3] > 0);
const regel = id => D.regeln.find(r => r.id === id);

export const artikelInfo = async () => {
  D = D || await laden();
  const P = lesen(), a = alle();
  return { faellig: faellig(P, a).length, neu: a.filter(w => !P.b[w.id]).length, schwach: schwache(P, a).length,
           sitzt: a.filter(w => P.b[w.id] && P.b[w.id][0] >= SITZT).length,
           heute: P.tage[today()] || 0, serie: serieVon(P), tage: P.tage, gesamt: a.length };
};

// Richtig rückt nur vor, was neu oder fällig ist: Dasselbe Wort fünfmal am selben Tag zu üben
// verschiebt die Wiederholung nicht um Wochen. Falsch geht immer zurück auf Anfang.
function bewerten(w, ok) {
  const P = lesen(), alt = P.b[w.id], [k, due, , f] = alt || [0, '', '', 0];
  if (!ok) P.b[w.id] = [0, today(), today(), Math.min((f || 0) + 2, 6)];
  else if (!alt || due <= today()) {
    const nk = Math.min(k + 1, INTERVALL.length - 1);
    P.b[w.id] = [nk, plus(INTERVALL[nk]), today(), Math.max((f || 0) - 1, 0)];
  } else P.b[w.id] = [k, due, today(), Math.max((f || 0) - 1, 0)];
  tagZaehlen(P);
  schreiben(P);
}

// ---------- Bausteine ----------
const mitArtikel = w => h('span', {}, h('span', { class: 'art a-' + w.art }, w.art), ' ', w.de);

// Bei zwei Artikeln (der See / die See) entscheidet die Bedeutung: dann steht Spanisch immer offen da.
const bedeutung = w => (w.g.id === 'doppelt' ? h('div', { class: 'cue es' }, w.es) : esText(w.es, 'cue es'));

function tipp(w) {
  const r = w.r && regel(w.r);
  if (w.basis) return `Das letzte Wort entscheidet: ${w.art} ${w.basis} → ${w.art} ${w.de}`;
  if (r) return `Regel ${r.titel}: ${r.art}`;
  if (w.g.id === 'doppelt') {
    return 'Zwei Bedeutungen: ' + w.g.woerter.filter(x => x.de === w.de).map(x => `${x.art} ${x.de} = ${x.es}`).join(' · ');
  }
  return null;
}

const loesung = w => [
  h('p', { class: 'sol' }, h('b', {}, mitArtikel(w)), speakBtn(`${w.art} ${w.de}`)),
  h('div', { class: 'muted small' }, w.pl ? ['Plural: ', h('span', { class: 'art a-pl' }, 'die'), ' ' + w.pl] : 'Kein üblicher Plural'),
  tipp(w) ? h('div', { class: 'note art-tipp' }, '💡 ' + tipp(w)) : null];

// Drei Knöpfe, immer in derselben Reihenfolge und Farbe
function dreiKnoepfe(formen, richtig, dann) {
  const box = h('div', { class: 'art-drei' });
  formen.forEach((f, i) => box.append(h('button', { class: 'btn a-' + ARTIKEL[i], onclick: e => {
    [...box.children].forEach((b, j) => { b.disabled = true; if (j === richtig) b.classList.add('right'); });
    if (i !== richtig) e.currentTarget.classList.add('wrong');
    dann(i === richtig);
  } }, f)));
  return box;
}

// ---------- Aufgaben ----------
// Jede Aufgabe ruft dann(ok, Zusatz) genau einmal auf.
const AUFGABEN = {
  wahl: (w, dann) => [h('p', { class: 'muted small' }, 'Der, die oder das?'),
    h('p', { class: 'art-wort' }, w.de), bedeutung(w),
    dreiKnoepfe(ARTIKEL, ARTIKEL.indexOf(w.art), dann)],

  satz: (w, dann) => {
    const s = shuffle(w.g.saetze)[0], akk = s.fall === 'A', am = s.text.startsWith('___');
    const formen = ARTIKEL.map(a => { const f = akk ? AKK[a] : a; return am ? cap(f) : f; });
    const i = ARTIKEL.indexOf(w.art), text = s.text.replace('{w}', w.de);
    return [h('p', { class: 'muted small' }, 'Welcher Artikel passt in den Satz?'),
      h('p', { class: 'art-wort' }, text), bedeutung(w),
      dreiKnoepfe(formen, i, ok => dann(ok, h('p', { class: 'cue' }, text.replace('___', formen[i]), ' ',
        speakBtn(text.replace('___', formen[i])),
        akk && w.art === 'der' ? h('span', { class: 'muted small' }, ' (Akkusativ: der → den)') : null)))];
  },

  finde: (w, dann) => {
    const andere = shuffle(w.g.woerter.filter(x => x.art !== w.art)).slice(0, 3), box = h('div', { class: 'ebt-opts' });
    shuffle([w, ...andere]).forEach(x => box.append(h('button', { class: 'btn', 'data-id': x.id, onclick: e => {
      box.querySelectorAll('button').forEach(b => { b.disabled = true; if (b.dataset.id === w.id) b.classList.add('right'); });
      if (x !== w) e.currentTarget.classList.add('wrong');
      dann(x === w, h('p', { class: 'cue' }, andere.map((y, i) => [i ? ' · ' : '', mitArtikel(y)])));
    } }, x.de)));
    return [h('p', { class: 'muted small' }, 'Nur ein Wort passt.'),
      h('p', { class: 'art-wort' }, 'Welches Wort ist ', h('span', { class: 'art a-' + w.art }, w.art), '?'), box];
  },

  schreiben: (w, dann) => {
    const feld = h('input', { type: 'text', class: 'art-eingabe', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false',
      'aria-label': 'Artikel und Wort', placeholder: 'Artikel + Wort' });
    const glatt = s => norm(s).replace(/ae/g, 'a').replace(/oe/g, 'o').replace(/ue/g, 'u'); // ä, ae und a gelten gleich
    const knopf = h('button', { class: 'btn primary', style: 'margin-top:10px' }, 'Prüfen');
    const form = h('form', { onsubmit: e => {
      e.preventDefault();
      if (!feld.value.trim() || feld.disabled) return;
      feld.disabled = true; knopf.remove();
      const [a, ...rest] = norm(feld.value).split(' ');
      const artOk = a === w.art, wortOk = glatt(rest.join(' ')) === glatt(w.de);
      dann(artOk && wortOk, artOk === wortOk ? null
        : h('p', { class: 'cue' }, artOk ? 'Der Artikel stimmt, das Wort nicht.' : 'Das Wort stimmt, der Artikel nicht.'));
    } }, feld, knopf);
    setTimeout(() => feld.isConnected && feld.focus(), 50);
    return [h('p', { class: 'muted small' }, 'Schreib das Wort mit Artikel.'),
      h('p', { class: 'art-wort' }, w.es),
      h('p', { class: 'muted small' }, `Das Wort beginnt mit ${w.de[0]} und hat ${w.de.length} Zeichen.`), form];
  }
};

// Neue und wacklige Wörter: nur der Artikel. Danach wechseln die Aufgaben, damit nicht nur die Taste sitzt.
function typFuer(w, modus) {
  if (modus === 'schreiben') return 'schreiben';
  const k = (lesen().b[w.id] || [0])[0];
  if (k < 2) return 'wahl';
  const typen = ['wahl', 'schreiben'];
  if (w.g.saetze.length) typen.push('satz', 'satz');
  if (w.g.id !== 'doppelt') typen.push('finde');
  return shuffle(typen)[0];
}

// ---------- Runde ----------
function runde(root, woerter, titel, { zurueck, modus, vonHeute }) {
  const liste = [...woerter], falsch = new Set(), nav = navNow();
  let fertig = 0;
  const kopf = () => [h('a', { href: zurueck, class: 'back' }, '← Beenden'),
    h('div', { class: 'sess-head' }, h('span', { class: 'tag' }, `${titel} · ${fertig}/${woerter.length}`)),
    h('div', { class: 'meter' }, h('i', { style: `width:${pct(fertig, woerter.length)}%` }))];
  const ende = () => put(root, h('a', { href: '#/artikel', class: 'back' }, '← Artikel'),
    h('div', { class: 'card result' }, h('div', { class: 'result-emo' }, falsch.size ? '💪' : '🎉'),
      h('h2', {}, `${woerter.length - falsch.size} von ${woerter.length} beim ersten Mal richtig`),
      h('p', {}, `Heute insgesamt: ${lesen().tage[today()] || 0} Antworten · Serie: ${serieVon(lesen())} Tag(e)`),
      falsch.size ? [h('p', { class: 'muted small' }, 'Diese Wörter kommen bald wieder:'),
        h('ul', { class: 'plain' }, [...falsch].map(w => h('li', {}, mitArtikel(w), ' ', speakBtn(`${w.art} ${w.de}`))))] : null,
      h('div', { class: 'row' },
        vonHeute ? h('a', { class: 'btn primary', href: '#/' }, '☀️ Weiter mit Heute') : null,
        h('button', { class: vonHeute ? 'btn' : 'btn primary', onclick: rerender }, '▶ Noch eine Runde'),
        h('a', { class: 'btn', href: zurueck }, 'Zurück'))));
  const zeig = () => {
    if (nav !== navNow()) return;
    if (!liste.length) return ende();
    const w = liste.shift(), fb = h('div'), typ = typFuer(w, modus);
    const dann = (ok, zusatz) => {
      bewerten(w, ok);
      if (ok) fertig++;
      else { falsch.add(w); liste.splice(Math.min(ABSTAND, liste.length), 0, w); }
      const weiter = h('button', { class: 'btn primary', style: 'margin-top:10px', onclick: zeig }, 'Weiter →');
      put(fb, h('div', { class: 'fb' }, h('div', { class: 'verdict ' + (ok ? 'ok' : 'bad') }, ok ? 'Richtig' : 'Falsch'),
        loesung(w), zusatz, typ === 'finde' ? bedeutung(w) : null), weiter);
      weiter.focus({ preventScroll: true });
      weiter.scrollIntoView({ block: 'nearest' });
    };
    put(root, kopf(), h('div', { class: 'ex', 'data-wort': w.id, 'data-typ': typ }, AUFGABEN[typ](w, dann), fb));
  };
  zeig();
}

// ---------- Blitz: 60 Sekunden, nur der Artikel ----------
// Rückt keine Wiederholung vor (Raten unter Zeitdruck); ein Fehler zählt aber als schwaches Wort.
function blitz(root, woerter, zurueck) {
  const nav = navNow(), bis = Date.now() + BLITZ_SEK * 1000, falsch = new Set();
  let stapel = [], richtig = 0, n = 0, aus = false;
  const uhr = h('span', { class: 'tag' }), feld = h('div');
  const ende = () => {
    aus = true;
    clearInterval(takt);
    if (nav !== navNow()) return;
    const P = lesen(), rekord = richtig > (P.blitz || 0);
    if (rekord) P.blitz = richtig;
    if (n) tagZaehlen(P);
    schreiben(P);
    put(root, h('a', { href: '#/artikel', class: 'back' }, '← Artikel'),
      h('div', { class: 'card result' }, h('div', { class: 'result-emo' }, rekord ? '🏆' : '⚡'),
        h('h2', {}, `${richtig} richtige Artikel in ${BLITZ_SEK} Sekunden`),
        h('p', {}, rekord ? 'Neuer Rekord!' : `Dein Rekord: ${P.blitz || 0}`, ` · ${n - richtig} falsch`),
        falsch.size ? h('ul', { class: 'plain' }, [...falsch].map(w => h('li', {}, mitArtikel(w)))) : null,
        h('div', { class: 'row' }, h('button', { class: 'btn primary', onclick: rerender }, '⚡ Noch einmal'),
          h('a', { class: 'btn', href: zurueck }, 'Zurück'))));
  };
  const tick = () => {
    if (nav !== navNow()) { aus = true; return clearInterval(takt); }
    const rest = Math.max(0, Math.ceil((bis - Date.now()) / 1000));
    uhr.textContent = `⚡ ${rest} s · ${richtig} richtig`;
    if (!rest) ende();
  };
  const zeig = () => {
    if (aus) return;
    if (!stapel.length) stapel = shuffle(woerter);
    const w = stapel.pop();
    put(feld, h('p', { class: 'art-wort' }, w.de), bedeutung(w), dreiKnoepfe(ARTIKEL, ARTIKEL.indexOf(w.art), ok => {
      if (aus) return;
      n++;
      if (ok) richtig++;
      else {
        falsch.add(w);
        const P = lesen(), [, , , f] = P.b[w.id] || [];
        P.b[w.id] = [0, today(), today(), Math.min((f || 0) + 2, 6)];
        schreiben(P);
      }
      setTimeout(zeig, ok ? 200 : 1100);
    }));
  };
  const takt = setInterval(tick, 250);
  put(root, h('a', { href: zurueck, class: 'back' }, '← Beenden'), h('div', { class: 'sess-head' }, uhr), h('div', { class: 'ex' }, feld));
  tick();
  zeig();
}

// ---------- Seiten ----------
function uebersicht(root) {
  const P = lesen(), a = alle(), f = faellig(P, a), s = schwache(P, a), neu = a.filter(w => !P.b[w.id]);
  put(root, h('h1', {}, '🏷️ Der, die oder das?'),
    h('p', { class: 'muted' }, `${a.length} Wörter für Dinge aus dem Alltag. Kurze Runden, jeden Tag: Was falsch war, kommt sofort wieder.`),
    h('div', { class: 'card c-artikel' },
      h('h3', {}, h('span', { class: 'emo' }, '📅'), 'Tägliche Runde'),
      h('div', { class: 'muted small' }, `${f.length} fällig · ${neu.length} neu · heute ${P.tage[today()] || 0} Antworten · Serie ${serieVon(P)} Tag(e)`),
      h('div', { class: 'row', style: 'margin-top:10px' },
        h('a', { class: 'btn primary', href: '#/artikel?ueben=1' }, `▶ ${RUNDE} Wörter`),
        h('a', { class: 'btn', href: '#/artikel?ueben=1&modus=blitz' }, `⚡ Blitz (Rekord ${P.blitz || 0})`),
        s.length ? h('a', { class: 'btn', href: '#/artikel?ueben=1&schwach=1' }, `🔁 Schwache Wörter (${s.length})`) : null)),
    h('div', { class: 'card', style: 'margin-top:14px' },
      h('h3', {}, h('span', { class: 'emo' }, '🧠'), 'Regeln'),
      esText('Muchos artículos se pueden saber por la terminación. El resto, solo repitiendo.', 'muted small es'),
      h('div', { class: 'row', style: 'margin-top:10px' }, h('a', { class: 'btn', href: '#/artikel/regeln' }, `${D.regeln.length} Regeln ansehen`))),
    hatDeutscheStimme() ? null : h('p', { class: 'note keine-stimme' }, '🔇 Keine deutsche Stimme auf diesem Gerät: Die Wörter lassen sich nur lesen.'),
    h('h2', {}, '📦 Gruppen'),
    h('div', { class: 'grid' }, D.gruppen.map(g => {
      const sitzt = g.woerter.filter(w => P.b[w.id] && P.b[w.id][0] >= SITZT).length, gesehen = g.woerter.filter(w => P.b[w.id]).length;
      return h('a', { class: 'card', href: '#/artikel/' + g.id, style: 'text-decoration:none;color:inherit' },
        h('h3', {}, h('span', { class: 'emo' }, g.emoji), g.titel), esText(g.es, 'muted small es'),
        h('div', { class: 'meter' }, h('i', { style: `width:${pct(gesehen, g.woerter.length)}%` })),
        h('div', { class: 'muted small' }, `${gesehen} von ${g.woerter.length} gesehen · ${sitzt} sitzen`));
    })));
}

const wortTabelle = ws => h('table', { class: 't themen-w' }, ws.map(w => h('tr', {},
  h('td', {}, h('b', {}, mitArtikel(w)), ' ', speakBtn(`${w.art} ${w.de}`), w.pl ? h('div', { class: 'muted small' }, 'die ' + w.pl) : null),
  h('td', {}, w.g.id === 'doppelt' ? w.es : esText(w.es, 'es')))));

function gruppe(root, g) {
  const basis = `#/artikel/${g.id}?ueben=1`;
  put(root, h('a', { href: '#/artikel', class: 'back' }, '← Artikel'),
    h('h1', {}, g.emoji + ' ' + g.titel), esText(g.es, 'muted es'),
    h('div', { class: 'row' }, h('a', { class: 'btn primary', href: basis }, '▶ Üben'),
      h('a', { class: 'btn', href: basis + '&modus=blitz' }, '⚡ Blitz'),
      h('a', { class: 'btn', href: basis + '&modus=schreiben' }, '✍️ Schreiben')),
    g.id === 'doppelt' ? wortTabelle(g.woerter) : ARTIKEL.map(a => {
      const ws = g.woerter.filter(w => w.art === a);
      return ws.length ? h('div', { class: 'art-liste a-' + a }, h('h2', {}, h('span', { class: 'art a-' + a }, a), ` (${ws.length})`), wortTabelle(ws)) : null;
    }));
}

function regeln(root) {
  put(root, h('a', { href: '#/artikel', class: 'back' }, '← Artikel'), h('h1', {}, '🧠 Regeln für der, die, das'),
    h('p', {}, 'No hay una regla para todo: muchas palabras cortas y corrientes (der Tisch, die Wand, das Bett) hay que memorizarlas. Pero estas pistas te ahorran buena parte del trabajo.'),
    h('ul', { class: 'plain' },
      h('li', {}, 'Aprende siempre la palabra con su artículo y dilo en voz alta: «der Löffel», nunca «Löffel».'),
      h('li', {}, 'El género español no sirve de guía: la cuchara es ', h('b', {}, 'der'), ' Löffel y el sol es ', h('b', {}, 'die'), ' Sonne.'),
      h('li', {}, 'En esta sección ', ARTIKEL.map((a, i) => [i ? ', ' : '', h('span', { class: 'art a-' + a }, a)]), ' tienen siempre el mismo color. Asocia cada cosa a su color.'),
      h('li', {}, 'En plural el artículo es siempre ', h('span', { class: 'art a-pl' }, 'die'), '.')),
    D.regeln.map(r => {
      const ws = alle().filter(w => w.r === r.id);
      return h('div', { class: 'card art-regel', 'data-regel': r.id },
        h('h3', {}, r.art ? [h('span', { class: 'art a-' + r.art }, r.art), ' · '] : null, r.titel),
        h('p', {}, r.es),
        h('p', { class: 'cue' }, ws.slice(0, 5).map((w, i) => [i ? ' · ' : '', mitArtikel(w)])),
        r.ausnahmen ? h('p', { class: 'small' }, h('b', {}, '⚠️ Ojo: '), r.ausnahmen) : null,
        h('a', { class: 'btn small', href: `#/artikel?ueben=1&regel=${r.id}` }, `▶ Üben (${ws.length} Wörter)`));
    }));
}

export async function artikelView(root, arg, params) {
  put(root, h('p', { class: 'muted' }, 'Lädt …'));
  const nav = navNow();
  try { D = D || await laden(); }
  catch (e) { return put(root, h('p', {}, 'Die Artikel konnten nicht geladen werden: ' + e.message)); }
  if (nav !== navNow()) return;   // inzwischen ist eine andere Seite offen
  if (arg === 'regeln') return regeln(root);
  const g = D.gruppen.find(x => x.id === arg);
  if (!params.ueben) return g ? gruppe(root, g) : uebersicht(root);

  const P = lesen(), r = params.regel && regel(params.regel);
  const quelle = g ? g.woerter : r ? alle().filter(w => w.r === r.id) : params.schwach ? schwache(P, alle()) : alle();
  const zurueck = g ? '#/artikel/' + g.id : r ? '#/artikel/regeln' : '#/artikel';
  if (!quelle.length) return put(root, h('a', { href: zurueck, class: 'back' }, '← Zurück'), h('p', {}, '🎉 Keine schwachen Wörter.'));
  if (params.modus === 'blitz') return blitz(root, quelle, zurueck);
  // Fälliges, dann Neues (in der Reihenfolge der Gruppen), dann der Rest – und das Ganze gemischt.
  const f = shuffle(faellig(P, quelle)), neu = quelle.filter(w => !P.b[w.id]);
  const rest = shuffle(quelle.filter(w => P.b[w.id] && P.b[w.id][1] > today()));
  const ws = shuffle([...f, ...(g || r ? shuffle(neu) : neu), ...rest].slice(0, RUNDE));
  runde(root, ws, g ? g.titel : r ? r.titel : params.schwach ? 'Schwache Wörter' : 'Heute',
    { zurueck, modus: params.modus, vonHeute: params.von === 'heute' });
}
