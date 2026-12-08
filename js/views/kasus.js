// Kasus-Training: Nominativ, Akkusativ, Dativ – eigener Bereich außerhalb der Geschichte.
//   #/kasus                Übersicht: Stufen, Wiederholung, Grundlagen
//   #/kasus/grundlagen     Was den Fall bestimmt, Tabellen, Tricks, typische Fehler
//   #/kasus/s1             Stufe 1: Erklärung, Tabellen, Tricks, typische Fehler
//   #/kasus/s1?ueben=1     Runde der Stufe (Leitner: Falsches zuerst); ab 80 % ist die nächste Stufe offen
//   #/kasus?wdh=1          Wiederholung aus allen offenen Stufen
import { h, add, put, pct } from '../dom.js';
import { C, stufeById } from '../content.js';
import { S, stufeState, finishStufe } from '../store.js';
import { pick, isDue } from '../scheduler.js';
import { speakBtn } from '../speech.js';
import { runRound, fehlerListe, hinweisBox } from './session.js';
import { fallChip } from '../exercises/detektiv.js';
import { L, T, G } from '../i18n.js';
import { kasusSchwelle, stufeOffen, aktuelleStufe, offeneItems, prozent, stufeStatus } from '../kasus.js';

const back = (to, text) => h('a', { href: to, class: 'back' }, '← ' + text);
const gl = es => (S.settings.spanisch === 2 && es ? h('span', { class: 'gl' }, es) : null);
const stufeTag = it => h('span', { class: 'tag c-kasus' }, `🔍 Stufe ${it.s.stufe}`);

// ---------- Tabellen ----------
const GENUS = [['m', 'maskulin', 'der Schlüssel'], ['f', 'feminin', 'die Leiter'], ['n', 'neutral', 'das Kabel'], ['pl', 'Plural', 'die Kabel']];
const TAB = {
  artikel: {
    titel: 'der / die / das',
    zeilen: { N: ['der', 'die', 'das', 'die'], A: ['den', 'die', 'das', 'die'], D: ['dem', 'der', 'dem', 'den …n'] },
    note: 'Dativ plural: el sustantivo añade -n: den Kabeln, den Kindern (salvo si ya termina en -n o en -s).'
  },
  ein: {
    titel: 'ein / kein / mein',
    zeilen: { N: ['ein', 'eine', 'ein', 'keine'], A: ['einen', 'eine', 'ein', 'keine'], D: ['einem', 'einer', 'einem', 'keinen …n'] },
    note: 'kein, mein, dein, sein, ihr, unser e Ihr llevan las mismas terminaciones: keinen Hammer, meiner Schwester. ein no tiene plural: keine / meine.'
  }
};
const PRONOMEN = [
  ['ich', 'mich', 'mir'], ['du', 'dich', 'dir'], ['er', 'ihn', 'ihm'], ['sie', 'sie', 'ihr'], ['es', 'es', 'ihm'],
  ['wir', 'uns', 'uns'], ['ihr', 'euch', 'euch'], ['sie', 'sie', 'ihnen'], ['Sie', 'Sie', 'Ihnen']
];
const FI = { N: 0, A: 1, D: 2 };

function tabelle(key, faelle) {
  if (key === 'pronomen') {
    return h('div', { class: 'card ktab' }, h('h3', {}, 'Pronomen'),
      h('table', { class: 'kt' },
        h('tr', {}, faelle.map(f => h('th', { class: 'f-' + f }, fallChip(f)))),
        PRONOMEN.map(p => h('tr', {}, faelle.map(f => {
          const w = p[FI[f]];
          return h('td', { class: (f !== 'N' && w !== p[0] ? 'chg ' : '') + 'f-' + f }, w);
        })))),
      h('p', { class: 'small muted' }, 'En negrita, lo que cambia respecto al Nominativ.'));
  }
  const t = TAB[key];
  return h('div', { class: 'card ktab' }, h('h3', {}, t.titel),
    h('table', { class: 'kt' },
      h('tr', {}, h('th', {}), GENUS.map(([g, name, bsp]) => h('th', { class: 'g-' + g }, name, h('div', { class: 'small muted' }, bsp)))),
      faelle.map(f => h('tr', {}, h('th', { class: 'f-' + f }, fallChip(f)),
        t.zeilen[f].map((w, i) => h('td', { class: (w !== t.zeilen.N[i] ? 'chg ' : '') + 'f-' + f }, w))))),
    t.note && (key !== 'artikel' || faelle.includes('D')) ? h('p', { class: 'small muted' }, t.note) : null);
}

const fehlerBox = list => h('ul', { class: 'plain kfehler' }, list.map(f => h('li', {},
  h('s', { class: 'muted' }, f.falsch), ' → ', h('strong', {}, f.richtig), h('div', { class: 'small muted' }, f.warum))));

const abschnitt = a => h('div', { class: 'card abschnitt f-' + a.fall },
  h('h3', {}, fallChip(a.fall), ' ', a.h),
  h('p', { class: 'small' }, a.p),
  h('ul', { class: 'bsp' }, a.liste.map(x => h('li', {}, speakBtn(x), ' ', x))));

// ---------- Ansichten ----------
export function kasusView(root, arg, params) {
  if (params.wdh) return wiederholung(root);
  if (arg === 'grundlagen') return grundlagen(root);
  const st = arg && stufeById(arg);
  if (st && st.bereit) return params.ueben && stufeOffen(st) ? runde(root, st) : stufeSeite(root, st);
  uebersicht(root);
}

function uebersicht(root) {
  const K = C.kasus;
  const akt = aktuelleStufe();
  const seen = offeneItems().filter(i => S.items[i.key]);
  const due = seen.filter(i => isDue(i.key)).length;
  add(root,
    h('h1', {}, '🔍 ', L('kasus')),
    h('h2', { style: 'margin-top:0' }, K.titel, gl(K.es)),
    h('p', { class: 'small' }, T('kasus_hinweis'), G('kasus_hinweis')),
    h('div', { class: 'row', style: 'margin:12px 0' },
      akt ? h('a', { class: 'btn primary', href: `#/kasus/${akt.id}?ueben=1` }, `▶ Stufe ${akt.nr}: Runde starten`) : null,
      seen.length ? h('a', { class: 'btn', href: '#/kasus?wdh=1' }, `🔁 Wiederholen (${due} fällig)`) : null,
      h('a', { class: 'btn', href: '#/kasus/grundlagen' }, '📋 Tabellen & Tricks')),
    h('div', { class: 'grid', style: 'margin-top:14px' }, K.stufen.map(st => {
      if (!st.bereit) {
        return h('div', { class: 'card locked' },
          h('div', { class: 'muted small' }, `Stufe ${st.nr}`),
          h('h3', {}, h('span', { class: 'emo' }, st.emoji), st.titel, gl(st.es)),
          h('div', { class: 'muted small' }, '🕓 In Arbeit'));
      }
      const z = stufeState(st.id);
      const body = [
        h('div', { class: 'muted small' }, `Stufe ${st.nr} · ${st.items.length} Übungen`),
        h('h3', {}, h('span', { class: 'emo' }, st.emoji), st.titel, gl(st.es)),
        h('div', { class: 'meter' }, h('i', { style: `width:${pct(z.best * 100, 100)}%` })),
        h('div', { class: 'muted small' }, stufeStatus(st))
      ];
      return stufeOffen(st)
        ? h('a', { class: 'card c-kasus', href: '#/kasus/' + st.id, style: 'text-decoration:none;color:inherit' }, body)
        : h('div', { class: 'card c-kasus locked' }, body);
    })));
}

function startKnopf(st) {
  if (!stufeOffen(st)) {
    return h('p', { class: 'note' }, `🔒 Diese Stufe öffnet sich, wenn du in Stufe ${st.nr - 1} eine Runde mit mindestens ${prozent(kasusSchwelle())} schaffst. Die Erklärung kannst du schon lesen.`);
  }
  return h('div', { class: 'row', style: 'margin:10px 0' },
    h('a', { class: 'btn primary', href: `#/kasus/${st.id}?ueben=1` }, `▶ Runde starten (${C.kasus.runde} Aufgaben)`));
}

function stufeSeite(root, st) {
  const z = stufeState(st.id);
  add(root,
    back('#/kasus', 'Kasus-Training'),
    h('h1', {}, st.emoji + ' ', `Stufe ${st.nr}: ${st.titel}`, gl(st.es)),
    h('p', {}, st.ziel),
    h('div', { class: 'card c-kasus' },
      h('div', { class: 'muted small' }, `${st.items.length} Übungen · ${prozent(kasusSchwelle())} in einer Runde öffnen die nächste Stufe`),
      h('div', { class: 'meter' }, h('i', { style: `width:${pct(z.best * 100, 100)}%` })),
      h('div', { class: 'small' }, stufeStatus(st)),
      startKnopf(st)),
    h('h2', {}, '🧠 Erklärung'),
    h('div', { class: 'abschnitte' }, st.abschnitte.map(abschnitt)),
    h('h2', {}, '📋 Tabellen'),
    st.tabellen.map(t => tabelle(t, st.faelle)),
    h('h2', {}, '💡 Tricks'),
    h('ul', { class: 'tricks' }, st.tricks.map(t => h('li', {}, t))),
    h('h2', {}, '⚠️ Typische Fehler'),
    fehlerBox(st.fehler),
    startKnopf(st));
}

function grundlagen(root) {
  const g = C.kasus.grundlagen;
  add(root,
    back('#/kasus', 'Kasus-Training'),
    h('h1', {}, '📋 Tabellen & Tricks'),
    h('h2', {}, '🔎 Was bestimmt den Fall?'),
    h('div', { class: 'abschnitte' }, g.entscheidet.map(e => abschnitt({ ...e, fall: e.farbe }))),
    h('h2', {}, '📋 Tabellen'),
    ['artikel', 'ein', 'pronomen'].map(t => tabelle(t, ['N', 'A', 'D'])),
    h('h2', {}, '💡 Tricks'),
    h('ul', { class: 'tricks' }, g.tricks.map(t => h('li', {}, t))),
    h('h2', {}, '⚠️ Typische Fehler'),
    fehlerBox(g.fehler));
}

function runde(root, st) {
  const items = pick({}, C.kasus.runde, st.items);
  runRound(root, items, { tag: stufeTag, exit: '#/kasus/' + st.id, end: results => ergebnis(root, st, results) });
}

function ergebnis(root, st, results) {
  const ok = results.filter(r => r.ok).length;
  const q = ok / results.length;
  const schwelle = kasusSchwelle();
  const neu = finishStufe(st.id, q, schwelle);
  const z = stufeState(st.id);
  const next = C.kasus.stufen.find(x => x.nr === st.nr + 1);
  put(root,
    h('div', { class: 'card result c-kasus' },
      h('div', { class: 'result-emo' }, q >= schwelle ? '🏆' : q >= 0.6 ? '💪' : '🔁'),
      h('h1', {}, `${ok} von ${results.length} richtig (${prozent(q)})`),
      h('p', {}, q >= schwelle
        ? (neu ? `✅ Stufe ${st.nr} bestanden!` : `✅ Wieder mindestens ${prozent(schwelle)}.`)
        : `Für die nächste Stufe brauchst du ${prozent(schwelle)} in einer Runde. Bestes Ergebnis bisher: ${prozent(z.best)}.`),
      neu && next ? h('p', {}, next.bereit ? `🔓 Stufe ${next.nr} ist jetzt offen: ${next.titel}` : `🕓 Stufe ${next.nr} ist noch in Arbeit.`) : null),
    hinweisBox(),
    fehlerListe(results.filter(r => !r.ok)),
    h('div', { class: 'row', style: 'margin-top:16px' },
      h('button', { class: 'btn primary', onclick: () => { put(root); runde(root, st); } }, 'Noch eine Runde'),
      next && stufeOffen(next) ? h('a', { class: 'btn', href: `#/kasus/${next.id}` }, `▶ Stufe ${next.nr}`) : null,
      h('a', { class: 'btn', href: '#/kasus' }, 'Kasus-Übersicht')));
}

function wiederholung(root) {
  const list = offeneItems().filter(i => S.items[i.key]);
  if (!list.length) {
    add(root, h('p', {}, 'Noch nichts zu wiederholen.'), back('#/kasus', 'Kasus-Training'));
    return;
  }
  runRound(root, pick({}, S.settings.runde, list), { tag: stufeTag, exit: '#/kasus',
    end: results => {
      const ok = results.filter(r => r.ok).length;
      put(root,
        h('div', { class: 'result-emo' }, ok / results.length >= 0.8 ? '🏆' : '🔁'),
        h('h1', {}, `${ok} von ${results.length} richtig`),
        hinweisBox(),
        fehlerListe(results.filter(r => !r.ok)),
        h('div', { class: 'row', style: 'margin-top:16px' },
          h('button', { class: 'btn primary', onclick: () => { put(root); wiederholung(root); } }, 'Noch eine Runde'),
          h('a', { class: 'btn', href: '#/kasus' }, 'Kasus-Übersicht')));
    } });
}
