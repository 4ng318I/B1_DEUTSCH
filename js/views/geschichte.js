// Geschichte: „Ein Jahr bei Brenner Technik“ – ein Grammatikkurs als Roman in Kapiteln.
//   #/geschichte              Kapitelübersicht (+ ?wdh=1: Wiederholung im Leitner-System)
//   #/kapitel/kap01           Kapitel: Szenen, Grammatik, Wortschatz, Ergebnis
//   #/kapitel/kap01?s=2       Szene 2 lesen (Absätze mit Anhören und spanischer Übersetzung)
//   #/kapitel/kap01?s=2&ueben=1   Übungen zu Szene 2
//   #/kapitel/kap01?s=a       Abschluss (Wiederholung: Neues + Früheres), danach Wertung
// Unter dem Abschluss: „💪 Práctica extra“ mit Aufgaben der neuen Übungstypen zu den Regeln des Kapitels
// (data/praxis.json). Sie läuft wie eine Runde aus „Üben“: zählt nicht für die 70 % und ändert das Kapitel nicht.
import { h, add, put, pct, shuffle } from '../dom.js';
import { C, gramById } from '../content.js';
import { S, kapState, setKapPos, recordKapAntwort, finishKapitel, resetKapitel } from '../store.js';
import { speakAll, speakBtn as speakBtnRoh, hasTTS, stopSpeaking, ergebnisseInWorten } from '../speech.js';
import { pick, isDue, verfuegbar } from '../scheduler.js';
import { runRound, roundEnd, fehlerListe, hinweisBox, uebeListe } from './session.js';
import { L, T, cue } from '../i18n.js';
import {
  kapById, schwelle, teilItems, teilStand, teilFertig, durchgangFertig, quote, kapOffen,
  szeneOffen, abschlussOffen, naechster, href, schrittText, aktuellesKapitel, abschlussName
} from '../kapitel.js';

// Vorlesen in der Geschichte: Ergebnisse wie 2:1 als „zwei zu eins“ (angezeigt bleibt 2:1)
const speakBtn = text => speakBtnRoh(ergebnisseInWorten(text));

const kapTag = it => {
  const k = kapById(it.s.kap);
  return h('span', { class: 'tag c-geschichte' }, `📖 Kap. ${k.nr}` + (it.s.teil === 'a' ? (k.pruefung ? ' · Prüfung' : ' · Abschluss') : ` · Szene ${it.s.teil}`));
};
const kapTitel = k => `${k.emoji} Kapitel ${k.nr}: ${k.titel}`;
const prozent = q => Math.round(q * 100) + ' %';
const back = (to, text) => h('a', { href: to, class: 'back' }, '← ' + text);

// ---------- Übersicht ----------
export function geschichteView(root, _arg, params) {
  if (params.wdh) return wiederholung(root);
  const g = C.index.geschichte;
  const akt = aktuellesKapitel();
  const seen = C.gItems.filter(i => S.items[i.key] && kapOffen(kapById(i.s.kap)));
  const due = seen.filter(i => isDue(i.key)).length;

  add(root,
    h('h1', {}, '📖 ', L('geschichte')),
    h('h2', { style: 'margin-top:0' }, g.titel),
    cue(g.es),
    h('p', { class: 'muted small' }, T('geschichte_hinweis')),
    akt ? h('div', { class: 'row', style: 'margin:12px 0' },
      h('a', { class: 'btn primary', href: href(akt, naechster(akt)) },
        `▶ Kapitel ${akt.nr} · ` + schrittText(akt, naechster(akt)).replace(/^\S+ /, '')),
      seen.length ? h('a', { class: 'btn', href: '#/geschichte?wdh=1' }, `🔁 Wiederholen (${due} fällig)`) : null) : null,
    h('div', { class: 'grid', style: 'margin-top:14px' }, g.kapitel.map(meta => {
      const k = kapById(meta.id);
      if (!k) {
        return h('div', { class: 'card locked' },
          h('div', { class: 'muted small' }, `Kapitel ${meta.nr} · ${meta.zeit}`),
          h('h3', {}, h('span', { class: 'emo' }, meta.emoji), meta.titel),
          h('div', { class: 'muted small' }, '🕓 In Arbeit'));
      }
      const st = kapState(k.id);
      const offen = kapOffen(k);
      const body = [
        h('div', { class: 'muted small' }, `Kapitel ${k.nr} · ${k.zeit}`),
        h('h3', {}, h('span', { class: 'emo' }, k.emoji), k.titel, S.settings.spanisch === 2 ? h('span', { class: 'gl' }, k.es) : null),
        h('div', { class: 'meter' }, h('i', { style: `width:${pct(st.best * 100, 100)}%` })),
        h('div', { class: 'muted small' }, !offen ? `🔒 Erst Kapitel ${k.nr - 1} bestehen`
          : st.bestanden ? `✅ Bestanden · bestes Ergebnis ${prozent(st.best)}`
          : st.versuche ? `🔁 Noch nicht bestanden · bestes Ergebnis ${prozent(st.best)}`
          : Object.keys(st.antworten).length ? '▶ Angefangen' : '🆕 Neu')
      ];
      return offen
        ? h('a', { class: 'card c-geschichte', href: '#/kapitel/' + k.id, style: 'text-decoration:none;color:inherit' }, body)
        : h('div', { class: 'card c-geschichte locked' }, body);
    })));
}

function wiederholung(root) {
  const list = C.gItems.filter(i => S.items[i.key] && kapOffen(kapById(i.s.kap)));
  if (!list.length) {
    add(root, h('p', {}, 'Noch nichts zu wiederholen.'), back('#/geschichte', 'Geschichte'));
    return;
  }
  const items = pick({}, S.settings.runde, list);
  runRound(root, items, { tag: kapTag, exit: '#/geschichte',
    end: results => {
      roundEnd(root, results, () => { put(root); wiederholung(root); });
      root.querySelector('.row a[href="#/"]').replaceWith(h('a', { class: 'btn', href: '#/geschichte' }, 'Zur Geschichte'));
    } });
}

// ---------- Kapitel ----------
export function kapitelView(root, id, params) {
  const k = kapById(id);
  if (!k) { add(root, h('p', {}, 'Kapitel nicht gefunden.'), back('#/geschichte', 'Geschichte')); return; }
  if (!kapOffen(k)) {
    add(root, back('#/geschichte', 'Geschichte'), h('h1', {}, kapTitel(k)),
      h('p', { class: 'note' }, `🔒 Dieses Kapitel öffnet sich, wenn du Kapitel ${k.nr - 1} mit mindestens ${prozent(schwelle())} bestanden hast.`));
    return;
  }
  root.className = 'c-geschichte';
  if (params.s === 'a') return abschluss(root, k);
  if (params.s) {
    const nr = +params.s;
    const sz = k.szenen[nr - 1];
    if (!sz) return kapitelView(root, id, {});
    if (!szeneOffen(k, nr)) {
      add(root, back('#/kapitel/' + k.id, kapTitel(k)), h('h1', {}, `Szene ${nr} · ${sz.titel}`),
        h('p', { class: 'note' }, `🔒 Szene ${nr} öffnet sich nach den Übungen zu Szene ${nr - 1}.`));
      return;
    }
    return params.ueben ? szeneUeben(root, k, sz) : szeneLesen(root, k, sz);
  }
  kapitelStart(root, k);
}

function kapitelStart(root, k) {
  const st = kapState(k.id);
  const schritt = naechster(k);
  const fertig = durchgangFertig(k);
  const neu = k.neu.map(gramById).filter(Boolean);
  const wdh = k.wiederholung.map(gramById).filter(Boolean);

  const teilZeile = (teil, titel, offen, link) => {
    const t = teilStand(k, teil);
    const stat = t.done === t.n ? `✅ ${t.ok} von ${t.n} richtig` : t.done ? `▶ ${t.done} von ${t.n} Übungen` : offen ? '' : '🔒';
    const inner = [h('span', { class: 'st' }, titel), h('span', { class: 'muted small' }, stat)];
    return offen ? h('a', { class: 'card step c-geschichte', href: link }, inner) : h('div', { class: 'card step locked' }, inner);
  };

  add(root,
    back('#/geschichte', 'Geschichte'),
    h('h1', {}, kapTitel(k), S.settings.spanisch === 2 ? h('span', { class: 'gl' }, k.es) : null),
    h('p', { class: 'muted small' }, `${k.zeit} · ${k.szenen.length} Szenen · ${k.items.length} Übungen · bestanden ab ${prozent(schwelle())}`
      + (st.versuche ? ` · bestes Ergebnis ${prozent(st.best)}` : '')),
    fertig ? ergebnis(k, quote(k)) : h('div', { class: 'row', style: 'margin:12px 0' },
      h('a', { class: 'btn primary', href: href(k, schritt) }, schrittText(k, schritt))),
    h('h2', {}, '🎬 Szenen'),
    h('div', { class: 'steps' },
      k.szenen.map(sz => teilZeile(sz.nr, `Szene ${sz.nr} · ${sz.titel}`, szeneOffen(k, sz.nr), href(k, { s: sz.nr }))),
      teilZeile('a', abschlussName(k), abschlussOffen(k), href(k, { s: 'a' }))),
    praxisKnopf(k),
    h('h2', {}, neu.length ? '🧠 Grammatik in diesem Kapitel' : '🧠 Grammatik: alles Gelernte wiederholen'),
    neu.map(g => regel(g)),
    // Kapitel ohne neue Regeln (Wiederholung, Abschlussprüfung): die Regeln selbst zum Nachlesen zeigen
    !neu.length ? [h('p', { class: 'small muted' }, k.pruefung
        ? `Keine neue Grammatik. Die Abschlussprüfung fragt Regeln aus den Kapiteln 1–${k.nr - 1} ab – hier kannst du sie nachlesen:`
        : 'Keine neue Grammatik: In diesem Kapitel wiederholst du diese Regeln.'), wdh.map(g => regel(g))]
      : wdh.length ? h('p', { class: 'small muted' }, 'Wiederholung: ', wdh.map(g => h('span', { class: 'tag' }, g.titel))) : null,
    h('h2', {}, '📝 Neue Wörter'),
    h('div', {}, k.wortschatz.map(w => h('div', { class: 'entry' }, speakBtn(w.bsp),
      h('div', {},
        h('div', {}, h('span', { class: 'w' }, (w.art ? w.art + ' ' : '') + w.de),
          w.pl && w.pl !== '-' ? h('span', { class: 'muted' }, w.pl.startsWith('(') ? ' ' + w.pl : ', Pl. ' + w.pl) : null, ' – ', w.es),
        h('div', { class: 'bsp' }, w.bsp))))));
}

// Práctica extra: ohne deutsche Stimme ohne Diktat (die Zahl passt sich an)
function praxisKnopf(k) {
  const items = (k.praxis || []).filter(verfuegbar);
  if (!items.length) return null;
  return h('div', { class: 'row praxis', style: 'margin:10px 0 4px' },
    h('button', { class: 'btn', onclick: () => uebeListe(items, `💪 Práctica extra · Kapitel ${k.nr}`, true, '#/kapitel/' + k.id) },
      `💪 Práctica extra (${items.length} ejercicios)`),
    h('span', { class: 'muted small' }, 'Opcional: no cuenta para el capítulo.'));
}

function regel(g) {
  return h('details', {},
    h('summary', {}, g.titel),
    h('p', { class: 'muster' }, g.muster),
    h('p', {}, g.erklaerung_es),
    h('h3', {}, 'Aus dem Text'),
    h('ul', {}, g.beispiele.map(b => h('li', {}, b))),
    h('h3', {}, 'Typische Fehler'),
    h('ul', {}, g.fehler.map(f => h('li', {}, h('s', { class: 'muted' }, f.falsch), ' → ', h('strong', {}, f.richtig),
      f.warum ? h('div', { class: 'small muted' }, f.warum) : null))));
}

// ---------- Szene lesen ----------
function szeneLesen(root, k, sz) {
  setKapPos(k.id, sz.nr, 'lesen');
  const t = teilStand(k, sz.nr);
  const next = k.szenen[sz.nr];
  const para = p => {
    const es = h('div', { class: 'es', hidden: true }, p.es);
    const btn = h('button', { class: 'icon es-btn', title: 'Übersetzung', 'aria-label': 'Übersetzung zeigen', 'aria-expanded': 'false',
      onclick: () => {
        es.hidden = !es.hidden;
        btn.classList.toggle('on', !es.hidden);
        btn.setAttribute('aria-expanded', String(!es.hidden));
      } }, 'ES');
    return h('div', { class: 'para' }, h('div', { class: 'tools' }, speakBtn(p.de), btn), h('div', { class: 'txt' }, p.de, es));
  };

  add(root,
    back('#/kapitel/' + k.id, kapTitel(k)),
    h('p', { class: 'muted small', style: 'margin:0' }, `Kapitel ${k.nr} · Szene ${sz.nr} von ${k.szenen.length}`),
    h('h1', {}, sz.titel),
    hasTTS ? h('div', { class: 'row' },
      h('button', { class: 'btn', onclick: () => speakAll(sz.absaetze.map(p => ergebnisseInWorten(p.de))) }, '▶ Szene anhören'),
      h('button', { class: 'btn', onclick: stopSpeaking }, '■ Stopp')) : null,
    h('div', { class: 'story' }, sz.absaetze.map(para)),
    t.done === t.n ? h('p', { class: 'muted small' }, `Übungen zu dieser Szene: ${t.ok} von ${t.n} richtig.`) : null,
    h('div', { class: 'row', style: 'margin-top:8px' },
      t.done < t.n
        ? h('a', { class: 'btn primary', href: href(k, { s: sz.nr, ueben: true }) }, `✍️ Übungen zur Szene (${t.n - t.done})`)
        : [h('a', { class: 'btn primary', href: next ? href(k, { s: next.nr }) : href(k, { s: 'a' }) },
             next ? `▶ Weiter: Szene ${next.nr}` : abschlussName(k).replace(/: .*/, '')),
           h('a', { class: 'btn', href: href(k, { s: sz.nr, ueben: true }) }, '🔁 Übungen noch einmal')],
      h('a', { class: 'btn', href: '#/kapitel/' + k.id }, 'Zum Kapitel')));
}

// ---------- Übungen zu einer Szene ----------
function szeneUeben(root, k, sz) {
  setKapPos(k.id, sz.nr, 'ueben');
  const a = kapState(k.id).antworten;
  const alle = teilItems(k, sz.nr);
  const offen = alle.filter(i => !(i.s.id in a));
  const items = offen.length ? offen : alle; // alles beantwortet → die ganze Szene noch einmal
  runRound(root, items, {
    tag: kapTag, exit: '#/kapitel/' + k.id,
    onAnswer: (it, ok) => recordKapAntwort(k.id, it.s.id, ok),
    end: results => {
      const t = teilStand(k, sz.nr);
      const next = k.szenen[sz.nr];
      put(root,
        h('div', { class: 'result-emo' }, t.ok / t.n >= 0.9 ? '🏆' : t.ok / t.n >= schwelle() ? '💪' : '🔁'),
        h('h1', {}, `Szene ${sz.nr}: ${t.ok} von ${t.n} richtig`),
        hinweisBox(),
        fehlerListe(results.filter(r => !r.ok), 'Falsche Antworten kommen bei „Wiederholen“ zuerst wieder.'),
        h('div', { class: 'row', style: 'margin-top:16px' },
          h('a', { class: 'btn primary', href: next ? href(k, { s: next.nr }) : href(k, { s: 'a' }) },
            next ? `▶ Weiter: Szene ${next.nr}` : abschlussName(k).replace(/: .*/, '')),
          h('a', { class: 'btn', href: href(k, { s: sz.nr }) }, 'Szene noch einmal lesen'),
          h('a', { class: 'btn', href: '#/kapitel/' + k.id }, 'Zum Kapitel')));
    }
  });
}

// ---------- Abschluss und Wertung ----------
function abschluss(root, k) {
  if (!abschlussOffen(k)) {
    add(root, back('#/kapitel/' + k.id, kapTitel(k)), h('h1', {}, abschlussName(k).replace(/^\S+ /, '')),
      h('p', { class: 'note' }, `🔒 ${k.pruefung ? 'Die Prüfung' : 'Der Abschluss'} öffnet sich, wenn alle Szenen geübt sind.`));
    return;
  }
  setKapPos(k.id, 'a', 'ueben');
  const a = kapState(k.id).antworten;
  const alle = teilItems(k, 'a');
  const offen = alle.filter(i => !(i.s.id in a));
  runRound(root, shuffle(offen.length ? offen : alle), {
    tag: kapTag, exit: '#/kapitel/' + k.id,
    onAnswer: (it, ok) => recordKapAntwort(k.id, it.s.id, ok),
    end: results => {
      const q = quote(k);
      finishKapitel(k.id, q, schwelle());
      put(root,
        back('#/kapitel/' + k.id, kapTitel(k)),
        ergebnis(k, q),
        hinweisBox(),
        fehlerListe(results.filter(r => !r.ok), 'Falsche Antworten kommen bei „Wiederholen“ zuerst wieder.'));
    }
  });
}

function ergebnis(k, q) {
  const ok = q >= schwelle();
  const nextMeta = C.index.geschichte.kapitel.find(m => m.nr === k.nr + 1);
  const next = nextMeta && kapById(nextMeta.id);
  return h('div', { class: 'card result c-geschichte' },
    h('div', { class: 'result-emo' }, ok ? (!nextMeta || k.pruefung ? '🎓' : q >= 0.9 ? '🏆' : '✅') : '🔁'),
    h('h2', { style: 'margin-top:.3em' }, `${k.pruefung ? 'Abschlussprüfung' : 'Kapitel ' + k.nr}: ${prozent(q)} richtig`),
    ok ? h('p', {}, k.pruefung && nextMeta ? `Bestanden! Du hast die Prüfung über die Kapitel 1–${k.nr - 1} geschafft – herzlichen Glückwunsch! `
                         + (next ? `Die Geschichte geht weiter: Kapitel ${next.nr} „${next.titel}“ ist jetzt offen.`
                                 : `Die Geschichte geht bald weiter mit Kapitel ${nextMeta.nr} „${nextMeta.titel}“.`)
                         : next ? `Bestanden! Kapitel ${next.nr} „${next.titel}“ ist jetzt offen.`
                         : nextMeta ? `Bestanden! Kapitel ${nextMeta.nr} „${nextMeta.titel}“ folgt bald.`
                         : `Bestanden! Du hast den ganzen Roman „${C.index.geschichte.titel}“ geschafft – herzlichen Glückwunsch!`)
       : h('p', {}, `Zum Bestehen brauchst du ${prozent(schwelle())}. Lies die Szenen noch einmal und starte einen neuen Durchgang.`),
    h('div', { class: 'row', style: 'margin-top:10px' },
      ok && next ? h('a', { class: 'btn primary', href: '#/kapitel/' + next.id }, `▶ Kapitel ${next.nr}`) : null,
      h('button', { class: 'btn' + (ok ? '' : ' primary'), onclick: () => { resetKapitel(k.id); location.hash = href(k, { s: 1 }); } },
        '🔁 Kapitel noch einmal'),
      h('a', { class: 'btn', href: '#/geschichte' }, 'Zur Geschichte')));
}
