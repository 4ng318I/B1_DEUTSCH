// Themen-Pakete (Staatsbürgerschaft, Politik, Aktuelles): Wortschatz, Grammatik, Lückenaufgaben + tägliche Runde.
//   #/themen                 Übersicht, Tagesziel, Serie
//   #/themen/<id>            Thema: Grammatik, Wörter, Üben
//   #/themen/<id>?ueben=1    Runde nur dieses Themas
//   #/themen?heute=1         Tägliche Runde über alle Themen (Fälliges zuerst, dann Neues)
// Fortschritt: localStorage "deutschb1:themen" = { b: { id: [Kasten, fällig] }, tage: { 'YYYY-MM-DD': Anzahl } }.
import { h, put, shuffle, today, pct } from '../dom.js';
import { speakBtn, hatDeutscheStimme } from '../speech.js';

const KEY = 'deutschb1:themen';
const TAGESZIEL = 10;
const INTERVALL = [0, 1, 2, 4, 8, 16, 32]; // Tage je Kasten
let D = null;

const lesen = () => {
  try { const s = JSON.parse(localStorage.getItem(KEY)); if (s && typeof s === 'object') return { b: {}, tage: {}, ...s }; } catch { /* leer */ }
  return { b: {}, tage: {} };
};
const schreiben = P => { try { localStorage.setItem(KEY, JSON.stringify(P)); } catch { /* voll */ } };
const plus = n => { const d = new Date(); d.setDate(d.getDate() + n); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };

export function serie(P = lesen()) {
  let n = 0, i = P.tage[today()] ? 0 : 1;
  while (P.tage[plus(-i)]) { n++; i++; }
  return n;
}
const alle = () => D.themen.flatMap(t => t.items.map(i => ({ ...i, thema: t.id })));
const faellig = (P, items) => items.filter(i => P.b[i.id] && P.b[i.id][1] <= today());
export const themenInfo = async () => {
  D = D || await fetch('data/themen.json').then(r => r.json());
  const P = lesen(), a = alle();
  return { faellig: faellig(P, a).length, neu: a.filter(i => !P.b[i.id]).length, heute: P.tage[today()] || 0, serie: serie(P) };
};

function bewerten(P, id, richtig) {
  const [k] = P.b[id] || [0];
  const nk = richtig ? Math.min(k + 1, INTERVALL.length - 1) : 0;
  P.b[id] = [nk, plus(richtig ? INTERVALL[nk] : 0)];
  P.tage[today()] = (P.tage[today()] || 0) + 1;
  schreiben(P);
}

function aufgabe(it, fertig) {
  const P = lesen();
  const weiter = h('button', { class: 'btn primary', style: 'margin-top:10px', onclick: () => fertig() }, 'Weiter →');
  if (it.typ === 'wort') {
    const rueck = h('div');
    const zeigen = h('button', { class: 'btn primary', onclick: () => {
      zeigen.remove();
      put(rueck, h('p', {}, h('b', {}, it.es)), h('p', { class: 'cue' }, it.bsp, ' ', speakBtn(it.bsp)), h('p', { class: 'cue' }, it.bsp_es),
        h('div', { class: 'row' },
          h('button', { class: 'btn', onclick: () => { bewerten(P, it.id, true); fertig(); } }, '✅ Gewusst'),
          h('button', { class: 'btn', onclick: () => { bewerten(P, it.id, false); fertig(); } }, '🔁 Nochmal')));
    } }, 'Zeigen');
    return h('div', { class: 'ex' }, h('p', { class: 'muted small' }, 'Was bedeutet das?'),
      h('p', { class: 'ebt-q' }, it.de, ' ', speakBtn(it.de)), zeigen, rueck);
  }
  const reihe = shuffle(it.opt.map((_, i) => i)), box = h('div', { class: 'ebt-opts' }), fb = h('div');
  reihe.forEach(i => box.append(h('button', { class: 'btn', 'data-i': i, onclick: () => {
    box.querySelectorAll('button').forEach(b => { b.disabled = true; if (+b.dataset.i === it.ok) b.classList.add('right'); else if (+b.dataset.i === i) b.classList.add('wrong'); });
    bewerten(P, it.id, i === it.ok);
    put(fb, h('div', { class: 'fb' }, h('div', { class: 'verdict ' + (i === it.ok ? 'ok' : 'bad') }, i === it.ok ? 'Richtig' : 'Falsch'),
      h('p', { class: 'sol' }, it.satz.replace('___', it.opt[it.ok])), h('p', { class: 'cue' }, it.es)), weiter);
  } }, it.opt[i])));
  return h('div', { class: 'ex' }, h('p', { class: 'muted small' }, 'Welche Form passt?'), h('p', { class: 'ebt-q' }, it.satz), box, fb);
}

function runde(root, items, titel) {
  let pos = 0, richtig0 = lesen().tage[today()] || 0;
  const zeig = () => {
    if (pos >= items.length) {
      const P = lesen();
      return put(root, h('a', { href: '#/themen', class: 'back' }, '← Themen'),
        h('div', { class: 'card result' }, h('div', { class: 'result-emo' }, '🎉'),
          h('h2', {}, `${items.length} Aufgaben erledigt`),
          h('p', {}, `Heute insgesamt: ${P.tage[today()] || 0} · Serie: ${serie(P)} Tag(e)`),
          h('a', { class: 'btn primary', href: '#/themen' }, 'Zurück')));
    }
    put(root, h('a', { href: '#/themen', class: 'back' }, '← Themen'),
      h('div', { class: 'sess-head' }, h('span', { class: 'tag' }, `${titel} · ${pos + 1}/${items.length}`)),
      h('div', { class: 'meter' }, h('i', { style: `width:${pct(pos, items.length)}%` })),
      aufgabe(items[pos], () => { pos++; zeig(); }));
  };
  void richtig0; zeig();
}

function uebersicht(root) {
  const P = lesen(), a = alle(), f = faellig(P, a), neu = a.filter(i => !P.b[i.id]);
  const heute = P.tage[today()] || 0;
  put(root, h('h1', {}, '🧩 Themen'),
    h('p', { class: 'muted' }, 'Wortschatz, Grammatik und Aufgaben zu Themen außerhalb der Arbeit. Alle Namen sind erfunden.'),
    h('div', { class: 'card c-geschichte' },
      h('h3', {}, h('span', { class: 'emo' }, '📅'), 'Tägliche Runde'),
      h('div', { class: 'meter' }, h('i', { style: `width:${Math.min(100, pct(heute, TAGESZIEL))}%` })),
      h('div', { class: 'muted small' }, `Heute ${heute}/${TAGESZIEL} · ${f.length} fällig · ${neu.length} neu · Serie ${serie(P)} Tag(e)`),
      h('div', { class: 'row', style: 'margin-top:10px' }, h('a', { class: 'btn primary', href: '#/themen?heute=1' }, '▶ Heute üben'))),
    hatDeutscheStimme() ? null : h('p', { class: 'note keine-stimme' }, '🔇 Keine deutsche Stimme auf diesem Gerät: Die Wörter lassen sich nur lesen.'),
    h('div', { class: 'grid', style: 'margin-top:14px' }, D.themen.map(t => {
      const gesehen = t.items.filter(i => P.b[i.id]).length;
      return h('a', { class: 'card', href: '#/themen/' + t.id, style: 'text-decoration:none;color:inherit' },
        h('h3', {}, h('span', { class: 'emo' }, t.emoji), t.titel), h('div', { class: 'muted small' }, t.es),
        h('div', { class: 'meter' }, h('i', { style: `width:${pct(gesehen, t.items.length)}%` })),
        h('div', { class: 'muted small' }, `${gesehen} von ${t.items.length} gesehen`));
    })));
}

function thema(root, t) {
  const g = t.grammatik;
  put(root, h('a', { href: '#/themen', class: 'back' }, '← Themen'),
    h('h1', {}, t.emoji + ' ' + t.titel),
    h('div', { class: 'row' }, h('a', { class: 'btn primary', href: `#/themen/${t.id}?ueben=1` }, '▶ Üben')),
    h('h2', {}, '🧠 ' + g.titel), h('p', {}, g.es), h('p', {}, h('b', {}, g.regel)),
    h('ul', { class: 'plain' }, g.beispiele.map(b => h('li', {}, b, ' ', speakBtn(b)))),
    h('ul', { class: 'plain fehler' }, g.fehler.map(b => h('li', {}, b))),
    h('h2', {}, '📚 Wörter'),
    h('table', { class: 't' }, t.items.filter(i => i.typ === 'wort').map(w =>
      h('tr', {}, h('td', {}, h('b', {}, w.de), ' ', speakBtn(w.de)), h('td', {}, w.es), h('td', { class: 'muted small' }, w.bsp)))));
}

export async function themenView(root, arg, params) {
  put(root, h('p', { class: 'muted' }, 'Lädt …'));
  try { D = D || await fetch('data/themen.json').then(r => { if (!r.ok) throw new Error('themen.json'); return r.json(); }); }
  catch (e) { return put(root, h('p', {}, 'Die Themen konnten nicht geladen werden: ' + e.message)); }
  const P = lesen();
  if (params.heute) {
    const a = alle(), f = shuffle(faellig(P, a)), neu = a.filter(i => !P.b[i.id]);
    // Neues in Textreihenfolge, aber Wörter vor Lücken eines Themas bleiben gemischt
    const items = [...f, ...neu.sort(() => Math.random() - .5)].slice(0, TAGESZIEL);
    return items.length ? runde(root, items, 'Heute') : put(root, h('a', { href: '#/themen', class: 'back' }, '← Themen'), h('p', {}, '🎉 Alles erledigt.'));
  }
  const t = D.themen.find(x => x.id === arg);
  if (!t) return uebersicht(root);
  if (params.ueben) return runde(root, shuffle(t.items).slice(0, 12), t.titel);
  thema(root, t);
}
