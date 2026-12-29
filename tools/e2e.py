"""End-to-End-Test in Chromium (Playwright): Installierbarkeit, Offline, alle Übungen, Geschichte.

Aufruf (aus dem Projektordner):  python tools/e2e.py [Ordner für Screenshots]
"""
import functools
import http.server
import json
import pathlib
import sys
import re
import tempfile
import threading

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
sys.stdout.reconfigure(encoding="utf-8")
fails = []


def _watchdog():
    print("FEHLER Zeitüberschreitung: Test hängt (über 7 Minuten)", flush=True)
    import os
    os._exit(2)


_wd = threading.Timer(420, _watchdog)
_wd.daemon = True
_wd.start()


def check(cond, msg):
    print(("OK    " if cond else "FEHLER"), msg)
    if not cond:
        fails.append(msg)


class Quiet(http.server.SimpleHTTPRequestHandler):
    bump = False  # True: sw.js wird verändert ausgeliefert → simuliert eine neue Version

    def log_message(self, *a):
        pass

    def do_GET(self):
        if Quiet.bump and self.path.split("?")[0].endswith("/sw.js"):
            body = (ROOT / "sw.js").read_bytes() + b"\n// neue Version (Test)\n"
            self.send_response(200)
            self.send_header("Content-Type", "text/javascript")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


def serve():
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


# Prüft im Browser jede Aufgabe direkt über die Module der App.
IN_PAGE = r"""
async () => {
  const { C } = await import('/js/content.js');
  const sb = await import('/js/exercises/satzbau.js');
  const ko = await import('/js/exercises/konnektor.js');
  const lu = await import('/js/exercises/luecke.js');
  const de = await import('/js/exercises/detektiv.js');
  const out = { satzbau: 0, falschAkzeptiert: [], richtigAbgelehnt: [], choice: 0, choiceErr: [], detektiv: 0, detektivErr: [] };
  const click = (box, sel, text) => {
    const b = [...box.querySelectorAll(sel)].find(x => x.textContent === text);
    if (!b) throw new Error('Knopf fehlt: ' + text);
    b.click();
  };
  for (const it of [...C.items, ...C.gItems, ...C.kItems]) {
    const s = it.s;
    if (it.typ === 'detektiv') {
      const d = s.detektiv, err = m => out.detektivErr.push(it.key + ' ' + m);
      for (const [a, b] of [[true, true], [false, true], [true, false], [false, false]]) {
        const box = document.createElement('div');
        let res = null;
        de.render(box, it, ok => { res = ok; });
        const o1 = [...box.querySelectorAll('.opts.grund button')];
        const o2 = () => [...box.querySelectorAll('.opts:not(.grund) button')];
        if (o1.length !== 3 || new Set(o1.map(x => x.dataset.fall)).size !== 3 || o1.filter(x => x.dataset.ok).length !== 1) err('Schritt 1: Optionen');
        const t2 = o2().map(x => x.textContent.toLowerCase());
        if (t2.length !== 4 || new Set(t2).size !== 4 || !t2.includes(d.wort.toLowerCase())) err('Schritt 2: Optionen ' + t2.join('|'));
        o2()[0].click();
        if (res !== null || box.querySelector('.step[hidden]') === null) err('Schritt 2 vor Schritt 1 möglich');
        (a ? o1.find(x => x.dataset.ok) : o1.find(x => !x.dataset.ok)).click();
        const pick2 = o2().find(x => (x.textContent.toLowerCase() === d.wort.toLowerCase()) === b);
        pick2.click();
        const v = box.querySelector('.verdict').textContent;
        if (res !== (a && b)) err(`Bewertung ${a}/${b}`);
        if (!a && !v.includes('Schritt 1')) err('Rückmeldung nennt Schritt 1 nicht: ' + v);
        if (a && !b && !v.includes('Fehler in Schritt 2')) err('Rückmeldung nennt Schritt 2 nicht: ' + v);
        if (a && b && !v.startsWith('Richtig')) err('Rückmeldung: ' + v);
        const full = box.querySelector('.satz').textContent.replace(/\s+/g, ' ');
        if (full !== s.de.replace(/\s+/g, ' ')) err('Satz nach Lösung: "' + full + '" statt "' + s.de + '"');
        out.detektiv++;
      }
    } else if (it.typ === 'satzbau') {
      // alle natürlichen Lösungen, alle weniger üblichen (mit Hinweis) und die umgekehrte Reihenfolge
      const weniger = [...(s.weniger || []), ...(s.gesprochen || [])];
      if (!s.rollen) out.falschAkzeptiert.push(s.id + ' ohne Rollen');
      const orders = [...s.loesungen, ...weniger, [...s.loesungen[0]].reverse().join('')];
      orders.forEach((ord, k) => {
        const box = document.createElement('div');
        let res = null, info = null;
        sb.render(box, it, (ok, a, i) => { res = ok; info = i; });
        for (const d of ord) click(box.querySelector('.bank'), 'button', s.chunks[+d]);
        box.querySelector('.btn.primary').click();
        const soll = k < s.loesungen.length + weniger.length || s.loesungen.includes(ord) || weniger.includes(ord);
        if (res !== soll) (soll ? out.richtigAbgelehnt : out.falschAkzeptiert).push(s.id + ' ' + ord);
        const hinweis = box.textContent.includes('✓ Correcto. Más natural: ' + s.de);
        const gespr = box.textContent.includes('✓ Correcto al hablar. Por escrito: ') && box.textContent.includes(' / ' + s.de);
        if (res && hinweis !== (s.weniger || []).includes(ord)) out.falschAkzeptiert.push(s.id + ' Hinweis „Más natural“ falsch bei ' + ord);
        if (res && gespr !== (s.gesprochen || []).includes(ord)) out.falschAkzeptiert.push(s.id + ' Hinweis „al hablar“ falsch bei ' + ord);
        if (res === false && (!box.querySelector('.fehlerart') || !info || !info.regel || !C.grammatik.some(g => g.id === info.regel)))
          out.falschAkzeptiert.push(s.id + ' ohne Regel zum Fehler');
        out.satzbau++;
      });
    } else if (it.typ === 'konnektor' || it.typ === 'luecke') {
      const mod = it.typ === 'konnektor' ? ko : lu;
      for (const pickRight of [true, false]) {
        const box = document.createElement('div');
        let res = null;
        mod.render(box, it, ok => { res = ok; });
        const opts = [...box.querySelectorAll('.opts button')].map(b => b.textContent);
        if (opts.length !== 4 || new Set(opts.map(o => o.toLowerCase())).size !== 4) out.choiceErr.push(it.key + ' Optionen: ' + opts.join('|'));
        const satz = box.querySelector('.satz').textContent;
        const right = it.typ === 'konnektor' ? s.chunks[s.konnektor.i] : s.luecke.wort;
        const rightOpt = opts.find(o => o.toLowerCase() === right.toLowerCase());
        if (!rightOpt) { out.choiceErr.push(it.key + ' richtige Option fehlt'); continue; }
        click(box, '.opts button', pickRight ? rightOpt : opts.find(o => o !== rightOpt));
        if (res !== pickRight) out.choiceErr.push(it.key + ' Bewertung falsch');
        const full = box.querySelector('.satz').textContent.replace(/\s+/g, ' ');
        if (full !== s.de.replace(/\s+/g, ' ') && pickRight) out.choiceErr.push(it.key + ' Satz nach Lösung: "' + full + '" statt "' + s.de + '"');
        if (satz.includes('  ')) out.choiceErr.push(it.key + ' doppelte Leerzeichen');
        out.choice++;
      }
    }
  }
  return out;
}
"""

# Die neuen Übungstypen (natuerlich, fehler, …): jede Aufgabe richtig und falsch durchspielen.
IN_PAGE_NEU = r"""
async (pyNorm) => {
  const { C, NEUE_TYPEN } = await import('/js/content.js');
  const store = await import('/js/store.js');
  const out = { typen: NEUE_TYPEN, n: {}, err: [] };
  const mods = {};
  for (const t of NEUE_TYPEN) mods[t] = await import('/js/exercises/' + t + '.js');
  const err = (it, m) => out.err.push(it.key + ' ' + m);
  const gramOk = it => (it.s.gram || []).length && it.s.gram.every(g => C.grammatik.some(x => x.id === g)
    || C.gItems.some(x => (x.s.gram || []).includes(g)) || C.kItems.some(x => (x.s.gram || []).includes(g)));
  for (const it of C.items.filter(i => NEUE_TYPEN.includes(i.typ))) {
    const s = it.s;
    out.n[it.typ] = (out.n[it.typ] || 0) + 1;
    if (!s.es || !s.de) err(it, 'ohne es/de');
    if (it.typ === 'natuerlich') {
      for (const right of [true, false]) {
        const box = document.createElement('div');
        let res = null, ant = null;
        mods.natuerlich.render(box, it, (ok, a) => { res = ok; ant = a; });
        const bs = [...box.querySelectorAll('.opts.nat button')];
        if (bs.length !== 2 || bs.filter(b => b.dataset.nat).length !== 1) err(it, 'Optionen');
        if (!bs.some(b => b.textContent === s.natuerlich) || !bs.some(b => b.textContent === s.calco)) err(it, 'Texte fehlen');
        bs.find(b => !!b.dataset.nat === right).click();
        bs[0].click(); bs[1].click();
        const v = box.querySelector('.verdict');
        if (res !== right) err(it, 'Bewertung ' + right);
        if (ant !== (right ? s.natuerlich : s.calco)) err(it, 'Antwort ' + ant);
        if (!v || !v.classList.contains(right ? 'ok' : 'bad')) err(it, 'Rückmeldung');
        if (!box.textContent.includes(s.warum)) err(it, 'Erklärung fehlt');
        if (!bs.every(b => b.disabled)) err(it, 'nicht gesperrt');
      }
    } else if (it.typ === 'fehler') {
      for (const [a, b] of [[true, true], [false, true], [true, false], [false, false]]) {
        const box = document.createElement('div');
        let res = null, calls = 0;
        mods.fehler.render(box, it, ok => { res = ok; calls++; });
        const w = [...box.querySelectorAll('button.wort')];
        const markiert = w.filter(x => x.dataset.fehler).map(x => x.textContent).join(' ');
        if (!markiert.includes(s.stelle.split(' ')[0]) || w.filter(x => !x.dataset.fehler).length === 0) err(it, 'Fehlerstelle ' + markiert);
        const o = () => [...box.querySelectorAll('.opts button')];
        const t = o().map(x => x.textContent);
        if (t.length !== 4 || new Set(t).size !== 4 || !t.includes(s.richtig)) err(it, 'Optionen ' + t.join('|'));
        o()[0].click();
        if (res !== null || !box.querySelector('.step[hidden]')) err(it, 'Schritt 2 vor Schritt 1 möglich');
        (a ? w.find(x => x.dataset.fehler) : w.find(x => !x.dataset.fehler)).click();
        if (box.querySelector('.step[hidden]')) err(it, 'Schritt 2 bleibt verborgen');
        o().find(x => (x.textContent === s.richtig) === b).click();
        o()[0].click();
        if (res !== (a && b) || calls !== 1) err(it, `Bewertung ${a}/${b}`);
        const v = box.querySelector('.verdict').textContent;
        if (!a && !v.includes('Schritt 1')) err(it, 'Rückmeldung nennt Schritt 1 nicht');
        if (a && !b && !v.includes('Schritt 2')) err(it, 'Rückmeldung nennt Schritt 2 nicht');
        if (!box.textContent.includes(s.korrekt) || !box.textContent.includes(s.warum)) err(it, 'Lösung/Erklärung fehlt');
      }
    } else if (it.typ === 'umformen' || it.typ === 'kurz') {
      const sch = await import('/js/exercises/schreiben.js');
      const tippe = (text) => {
        const box = document.createElement('div');
        const r = { res: null, info: null, box };
        mods[it.typ].render(box, it, (ok, a, info) => { r.res = ok; r.info = info; r.calls = (r.calls || 0) + 1; });
        box.querySelector('textarea').value = text;
        box.querySelector('.btn.primary').click();
        return r;
      };
      for (const a of s.aceptadas) {
        if (sch.norm(a) !== pyNorm[a]) err(it, `norm JS „${sch.norm(a)}“ ≠ Python „${pyNorm[a]}“`);
        const r = tippe(a);
        if (r.res !== true || r.box.querySelector('.auch')) err(it, 'gespeicherte Lösung abgelehnt: ' + a);
      }
      if (!s.aceptadas.includes(s.modelo)) err(it, 'Modell nicht in aceptadas');
      // Varianten: klein, ohne Punkt, ss statt ß, ae/oe/ue, doppelte Leerzeichen
      const v = s.modelo.toLowerCase().replace(/[.!?]$/, '').replace(/ß/g, 'ss').replace(/ä/g, 'ae').replace(/ö/g, 'oe')
        .replace(/ü/g, 'ue').replace(/ /g, '  ');
      if (tippe(v).res !== true) err(it, 'Variante abgelehnt: ' + v);
      // unbekannte Antwort: Modell, Hinweis und zwei Knöpfe; „Me he equivocado“ → Fehler
      const falsch = 'Xyz abc. Qrs tuv.';
      let r = tippe(falsch);
      const t = r.box.textContent;
      if (r.res !== null || !t.includes('No coincide con mis respuestas guardadas') || !t.includes(s.modelo) || !t.includes(s.hinweis))
        err(it, 'unbekannte Antwort: Rückmeldung');
      const kn = [...r.box.querySelectorAll('.auch button')];
      if (kn.length !== 2 || !kn[0].textContent.includes('Mi respuesta también es correcta')) err(it, 'Knöpfe fehlen');
      kn[1].click();
      if (r.res !== false || r.calls !== 1 || r.box.querySelector('.auch')) err(it, '„Me he equivocado“ zählt nicht als Fehler');
      // Hinweis statt Wertung
      if (s.modo) {
        r = tippe(s.satz);
        const w = r.box.querySelector('.note.warn');
        if (r.res !== null || !w || w.hidden || !w.textContent.includes(s.modo === 'ohne' ? 'verbo modal' : 'dos frases')) err(it, 'kein Hinweis bei ' + s.modo);
        r.box.querySelector('textarea').value = s.modelo;
        r.box.querySelector('.btn.primary').click();
        if (r.res !== true) err(it, 'nach dem Hinweis nicht richtig');
      }
      if (out.extraTest === undefined && it.typ === 'umformen') {
        // „Mi respuesta también es correcta“: zählt als richtig, wird gespeichert und beim nächsten Mal erkannt
        r = tippe(falsch);
        r.box.querySelector('.auch button').click();
        const gespeichert = (store.S.extras[it.key] || []).some(e => e.a === falsch);
        const r2 = tippe(falsch);
        out.extraTest = r.res === true && r.info && r.info.extra && gespeichert && r2.res === true && !r2.box.querySelector('.auch');
        store.removeExtra(it.key, falsch);
        out.extraTest = out.extraTest && !store.S.extras[it.key];
      }
    } else if (it.typ === 'diktat') {
      const text = s.de;
      for (const right of [true, false]) {
        const box = document.createElement('div');
        document.body.append(box);
        let res = null, ant = null;
        window.__gesprochen.length = 0;
        mods.diktat.render(box, it, (ok, a) => { res = ok; ant = a; });
        if (out.n.diktat <= 2) {
          await new Promise(r => setTimeout(r, 400));
          if (!window.__gesprochen.some(g => g[0] === text)) err(it, 'nicht automatisch vorgelesen');
        }
        const [wied, langsam] = box.querySelectorAll('.hoeren button');
        window.__gesprochen.length = 0;
        wied.click(); langsam.click();
        const g = window.__gesprochen;
        if (g.length !== 2 || g[0][0] !== text || g[1][0] !== text || !(g[1][1] < g[0][1])) err(it, 'Wiederholen/Langsamer ' + JSON.stringify(g));
        const bank = () => [...box.querySelectorAll('.bank button')];
        if (bank().length !== s.chunks.length || bank().map(b => b.textContent).join('|') === s.chunks.join('|')) err(it, 'Satzteile');
        const ord = right ? s.chunks : [...s.chunks.slice(1), s.chunks[0]];
        for (const c of ord) bank().find(b => b.textContent === c).click();
        box.querySelector('.btn.primary').click();
        if (res !== right) err(it, 'Bewertung ' + right);
        if (!box.querySelector('.fb').textContent.includes(text)) err(it, 'Lösung fehlt');
        if (right && ant !== text) err(it, 'Antwort ' + ant + ' statt ' + text);
        box.remove();
      }
    } else if (it.typ === 'cloze') {
      const L = s.luecken;
      for (const fall of ['alle', 'eine', 'keine']) {
        const box = document.createElement('div');
        let res = null, calls = 0;
        mods.cloze.render(box, it, ok => { res = ok; calls++; });
        const sels = [...box.querySelectorAll('.satz.cloze select')];
        const pruef = box.querySelector('.btn.primary');
        if (sels.length !== L.length || sels.length < 4 || sels.length > 6) err(it, 'Anzahl Lücken');
        sels.forEach((sel, i) => {
          const o = [...sel.options].filter(x => x.value).map(x => x.value);
          if (o.length < 3 || o.length > 4 || new Set(o).size !== o.length || !o.includes(L[i].wort)) err(it, 'Optionen ' + o.join('|'));
        });
        const words = box.querySelector('.satz').textContent.split(/\s+/).filter(Boolean).length;
        sels.forEach((sel, i) => {
          if (!pruef.disabled) err(it, 'Prüfen vor der letzten Lücke möglich');
          const wrong = fall === 'keine' || (fall === 'eine' && i === 0);
          sel.value = wrong ? L[i].falsch[0] : L[i].wort;
          sel.dispatchEvent(new Event('change'));
        });
        if (pruef.disabled) err(it, 'Prüfen bleibt gesperrt');
        pruef.click();
        const bad = box.querySelectorAll('.gap.bad').length, good = box.querySelectorAll('.gap.ok').length;
        const soll = fall === 'alle' ? 0 : fall === 'eine' ? 1 : L.length;
        if (res !== (fall === 'alle') || calls !== 1) err(it, 'Bewertung ' + fall);
        if (bad !== soll || good !== L.length - soll || box.querySelectorAll('.gap .war').length !== soll) err(it, 'Markierung ' + fall);
        if (box.querySelectorAll('ul.hinweise li').length !== soll) err(it, 'Hinweise ' + fall);
        if (fall === 'eine' && !box.querySelector('ul.hinweise').textContent.includes(L[0].hinweis)) err(it, 'Hinweis fehlt');
        if (fall === 'alle' && box.querySelector('.satz').textContent.replace(/\s+/g, ' ').trim() !== s.voll) err(it, 'Text nach Lösung');
        if (fall === 'alle' && (words < 30)) err(it, 'Text zu kurz');
      }
    }
  }
  return out;
}
"""

# Beantwortet die angezeigte Aufgabe in einer Üben-Runde, gleich welcher Typ (erkannt an der Oberfläche).
def answer_any(page, wrong=False):
    if page.locator(".ex .hoeren").count():
        chunks = page.evaluate("""async () => { const { C } = await import('/js/content.js');
            const key = document.querySelector('.ex').dataset.key;
            return C.items.find(i => i.key === key).s.chunks; }""")
        for c in (chunks[1:] + chunks[:1] if wrong else chunks):
            # exakter Text: ein Teil kann in einem anderen stecken („ich“ in „kümmere mich“)
            page.locator(".bank button", has_text=re.compile(r"^\s*" + re.escape(c) + r"\s*$")).first.click()
        page.locator(".ex .btn.primary").click()
    elif page.locator(".ex .bank").count():
        bs = page.locator(".bank button")
        while bs.count():
            (bs.first if wrong else bs.last).click()
        page.locator(".ex .btn.primary").click()
    elif page.locator(".ex .opts.nat").count():
        page.locator(".opts.nat button" + (":not([data-nat])" if wrong else "[data-nat]")).click()
    elif page.locator(".ex .satz.cloze select").count():
        woerter = page.evaluate("""async () => { const { C } = await import('/js/content.js');
            const key = document.querySelector('.ex').dataset.key;
            return C.items.find(i => i.key === key).s.luecken.map(l => [l.wort, l.falsch[0]]); }""")
        for i, (w, f) in enumerate(woerter):
            page.locator(f".satz.cloze select[aria-label='Lücke {i + 1}']").select_option(f if wrong and i == 0 else w)
        page.locator(".ex .btn.primary", has_text="Prüfen").click()
    elif page.locator(".ex textarea").count():
        modell = page.evaluate("""async () => { const { C } = await import('/js/content.js');
            const key = document.querySelector('.ex').dataset.key;
            return C.items.find(i => i.key === key).s.modelo; }""")
        page.locator(".ex textarea").fill("Xyz abc. Qrs tuv." if wrong else modell)
        page.locator(".ex .btn.primary", has_text="Prüfen").click()
        if wrong:
            page.locator(".auch button", has_text="Me he equivocado").click()
    elif page.locator(".ex button.wort").count():
        page.locator("button.wort" + (":not([data-fehler])" if wrong else "[data-fehler]")).first.click()
        page.locator(".ex .opts button").first.click()
    else:
        page.locator(".ex .opts button").first.click()


# Beantwortet die gerade angezeigte Aufgabe der Geschichte (erkannt an der spanischen Übersetzung).
ANSWER = r"""
async (wrong) => {
  const { C } = await import('/js/content.js');
  const cue = document.querySelector('main .cue')?.textContent;
  const it = C.gItems.find(i => i.s.es === cue);
  if (!it) return 'keine Aufgabe zu: ' + cue;
  const s = it.s;
  const btn = (sel, txt) => [...document.querySelectorAll(sel)].find(b => b.textContent.toLowerCase() === txt.toLowerCase());
  if (it.typ === 'satzbau') {
    const ord = wrong ? [...s.loesungen[0]].reverse().join('') : s.loesungen[0];
    for (const d of ord) btn('.bank button', s.chunks[+d]).click();
    document.querySelector('.ex .btn.primary').click();
  } else {
    const right = it.typ === 'konnektor' ? s.chunks[s.konnektor.i] : s.luecke.wort;
    const opts = [...document.querySelectorAll('.opts button')];
    (wrong ? opts.find(b => b.textContent.toLowerCase() !== right.toLowerCase()) : btn('.opts button', right)).click();
  }
  return 'ok';
}"""


# Dasselbe für das Kasus-Training (C.kItems). „Falsch“ heißt beim Detektiv: Schritt 1 falsch.
# Die Schlüssel der beantworteten Aufgaben sammelt window.__kkeys.
KANSWER = r"""
async (wrong) => {
  const { C } = await import('/js/content.js');
  const cue = document.querySelector('main .cue')?.textContent;
  const it = C.kItems.find(i => i.s.es === cue);
  if (!it) return 'keine Kasus-Aufgabe zu: ' + cue;
  (window.__kkeys = window.__kkeys || []).push(it.key);
  const s = it.s;
  const btn = (sel, txt) => [...document.querySelectorAll(sel)].find(b => b.textContent.toLowerCase() === txt.toLowerCase());
  if (it.typ === 'satzbau') {
    const ord = wrong ? s.loesungen[0].slice(1) + s.loesungen[0][0] : s.loesungen[0];
    for (const d of ord) btn('.bank button', s.chunks[+d]).click();
    document.querySelector('.ex .btn.primary').click();
  } else if (it.typ === 'detektiv') {
    const o1 = [...document.querySelectorAll('.opts.grund button')];
    (wrong ? o1.find(b => !b.dataset.ok) : o1.find(b => b.dataset.ok)).click();
    btn('.opts:not(.grund) button', s.detektiv.wort).click();
  } else {
    const opts = [...document.querySelectorAll('.opts button')];
    (wrong ? opts.find(b => b.textContent.toLowerCase() !== s.luecke.wort.toLowerCase()) : btn('.opts button', s.luecke.wort)).click();
  }
  return 'ok';
}"""


def answer_round(page, wrong=False, limit=None, js=ANSWER):
    """Beantwortet Aufgaben, bis die Auswertung kommt (oder limit erreicht ist). Gibt die Anzahl zurück."""
    n = 0
    while limit is None or n < limit:
        page.wait_for_selector(".ex, .result-emo")
        if not page.locator(".ex").count():
            break
        r = page.evaluate(js, wrong)
        if r != "ok":
            check(False, "Antworten: " + r)
            break
        n += 1
        page.locator("button.next").click()
    return n


# Sprachausgabe im Test: eine deutsche Test-Stimme; mit sessionStorage 'test-stimme' = 'keine' nur eine englische.
# Gesprochenes landet in window.__gesprochen ([Text, Tempo]).
STIMME = r"""
(() => {
  if (!('speechSynthesis' in window)) return;
  let keine = false;
  try { keine = sessionStorage.getItem('test-stimme') === 'keine'; } catch (e) { /* about:blank */ }
  const v = (name, lang) => ({ name, lang, default: false, localService: true, voiceURI: name });
  window.__gesprochen = [];
  speechSynthesis.getVoices = () => keine ? [v('Test English', 'en-US')] : [v('Test Deutsch', 'de-DE'), v('Test English', 'en-US')];
  // Wie im Browser: „end“ kommt kurz nach dem Sprechen, cancel() verhindert es.
  let offen = [];
  speechSynthesis.speak = u => {
    window.__gesprochen.push([u.text, u.rate]);
    const t = setTimeout(() => (u.__h.end || []).forEach(f => f()), 30);
    offen.push(t);
  };
  speechSynthesis.cancel = () => { offen.forEach(clearTimeout); offen = []; };
  window.SpeechSynthesisUtterance = class {
    constructor(t) { this.text = t; this.lang = ''; this.rate = 1; this.voice = null; this.__h = {}; }
    addEventListener(n, f) { (this.__h[n] = this.__h[n] || []).push(f); }
  };
})();
"""

srv = serve()
base = f"http://127.0.0.1:{srv.server_address[1]}/"
profile = tempfile.mkdtemp(prefix="satzbau-e2e-")
errors = []

with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(profile, headless=True, viewport={"width": 1280, "height": 860})
    ctx.add_init_script(STIMME)
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))

    # Gemeinsamer Ursprung simulieren: Daten einer fremden App und des B2-Trainers
    b2 = '{"v":1,"items":{"anf-01:satzbau":{"box":2,"n":3,"ok":2,"last":"2026-11-01"}},"anrufe":{},"tage":{}}'
    page.goto(base + "README.md")
    page.evaluate("""async (b2) => {
        localStorage.setItem('progress', 'DATEN-VON-ANA');
        localStorage.setItem('ana:settings', '{"x":1}');
        localStorage.setItem('deutschb2:progress', b2);
        await (await caches.open('ana-english-v1')).put('/ana.txt', new Response('ana'));
        await (await caches.open('deutschb2-v2')).put('/b2.txt', new Response('b2'));
    }""", b2)

    page.goto(base)
    page.wait_for_selector("text=Weiterlernen")
    page.evaluate("navigator.serviceWorker.ready")
    page.reload()
    page.wait_for_selector("text=Weiterlernen")
    check(page.evaluate("!!navigator.serviceWorker.controller"), "Service Worker kontrolliert die Seite")
    page.goto(base + "#/ueben?typ=konnektor")
    page.locator(".opts button").first.click()
    st = page.evaluate("""async () => ({
        b1: localStorage.getItem('deutschb1:progress'),
        b2: localStorage.getItem('deutschb2:progress'),
        ana: [localStorage.getItem('progress'), localStorage.getItem('ana:settings')],
        caches: await caches.keys() })""")
    check(st["b2"] == b2, "Fortschritt des B2-Trainers bleibt unverändert")
    check(st["b1"] is not None and "anf-01:satzbau" not in st["b1"], "B1 speichert getrennt unter 'deutschb1:progress'")
    check(st["ana"] == ["DATEN-VON-ANA", '{"x":1}'], "Daten der anderen App im selben Ursprung unberührt")
    check("ana-english-v1" in st["caches"] and "deutschb2-v2" in st["caches"] and any(c.startswith("deutschb1-") for c in st["caches"]),
          f"Fremde Caches (auch B2) bleiben erhalten, eigener Cache mit Präfix {st['caches']}")

    mig = page.evaluate("""async () => {
        const m = await import('/js/store.js');
        const out = {};
        // Migrationskette mit einem erfundenen Schritt 0→1 und dem echten 1→2 testen
        const s = m.migrate({ v: 0, punkte: { 'anf-01:satzbau': 5 } }, {
            0: s => ({ v: 1, items: { 'anf-01:satzbau': { box: 0, n: s.punkte['anf-01:satzbau'], ok: 0, last: '' } } }), 1: m.MIGRATIONS[1] });
        out.kette = s.v === m.SCHEMA && s.items['anf-01:satzbau'].n === 5 && s.settings.runde === 10 && typeof s.tage === 'object'
          && s.log.length === 5;
        // Schema 1 → 2: Verlauf aus den Summen; zuletzt falsch (Fach 0) → die Fehler stehen am Ende
        const v2 = m.migrate({ v: 1, items: { 'anf-01:satzbau': { box: 0, n: 5, ok: 3, last: '2026-11-01' },
            'anf-02:luecke': { box: 2, n: 2, ok: 2, last: '2026-11-03' } }, anrufe: {}, tage: {} });
        const a = v2.log.filter(e => e.k === 'anf-01:satzbau');
        out.log = v2.v === 2 && v2.log.length === 7 && v2.log.every(e => e.m === 1) && a.filter(e => e.ok).length === 3
          && a.at(-1).ok === 0 && v2.log.at(-1).k === 'anf-02:luecke' && v2.items['anf-01:satzbau'].n === 5;
        try { m.migrate({ v: 99, items: {} }); out.zukunft = false; } catch (e) { out.zukunft = !!e.zukunft; }
        try { m.unwrap({ app: 'ana-english', progress: {} }); out.fremd = false; } catch { out.fremd = true; }
        const env = JSON.parse(m.exportJSON());
        out.huelle = env.app === 'deutschb1' && env.schema === m.SCHEMA && env.progress.v === m.SCHEMA;
        // Exporte ohne App-Kennung (z. B. alte B2-Exporte) und B2-Exporte werden abgelehnt
        try { m.importJSON(JSON.stringify({ v: 1, items: {}, anrufe: {}, tage: {} }), 'zusammenfuehren'); out.ohneKennung = false; } catch { out.ohneKennung = true; }
        try { m.importJSON(JSON.stringify({ app: 'deutschb2', schema: 1, progress: { v: 1, items: {} } }), 'zusammenfuehren'); out.b2 = false; } catch { out.b2 = true; }
        return out; }""")
    check(mig["kette"], "Migration: Schritte werden der Reihe nach angewandt, fehlende Felder ergänzt")
    check(mig["log"], "Migration 1 → 2: Verlauf wird aus den gespeicherten Summen rekonstruiert, Summen bleiben")
    check(mig["zukunft"], "Migration: Stand aus neuerer Version wird erkannt")
    check(mig["fremd"], "Import: Datei einer anderen App wird abgelehnt")
    check(mig["huelle"], "Export enthält App-Name und Schema-Version")
    check(mig["ohneKennung"] and mig["b2"], "Import: Dateien ohne Kennung und Exporte des B2-Trainers werden abgelehnt")
    page.evaluate("import('/js/store.js').then(m => m.resetAll())")
    check(page.evaluate("document.documentElement.dataset.theme") == "dark", "Dunkles Design als Standard")

    cdp = ctx.new_cdp_session(page)
    inst = cdp.send("Page.getInstallabilityErrors")["installabilityErrors"]
    check(not inst, f"Installierbar (Chromium meldet keine Hindernisse) {inst or ''}")
    man = cdp.send("Page.getAppManifest")
    check(not man.get("errors"), f"Manifest ohne Fehler {man.get('errors') or ''}")

    r = page.evaluate(IN_PAGE)
    check(not r["richtigAbgelehnt"], f"Satzbau: alle {r['satzbau']} Reihenfolgen korrekt bewertet; abgelehnt: {r['richtigAbgelehnt'][:5]}")
    check(not r["falschAkzeptiert"], f"Satzbau: umgekehrte Reihenfolge wird abgelehnt und nennt die Regel des Fehlers; "
          f"weniger übliche Reihenfolgen mit Hinweis {r['falschAkzeptiert'][:5]}")

    # Satzbau: weniger übliche Reihenfolge und die Regel des Fehlers (nicht die allgemeine Regel des Satzes)
    dg = page.evaluate("""async () => {
        const { C } = await import('/js/content.js');
        const sb = await import('/js/exercises/satzbau.js');
        const { diagnose } = await import('/js/satzfehler.js');
        const s = id => [...C.items, ...C.kItems].find(i => i.typ === 'satzbau' && i.s.id === id).s;
        const ord = (id, satz) => { const x = s(id), frei = x.chunks.map((c, i) => i), out = [];
          let rest = satz.replace(/[.?!]$/, '');
          while (rest) { const k = frei.find(i => rest.toLowerCase().startsWith(x.chunks[i].toLowerCase()));
            if (k === undefined) throw new Error(id + ': ' + rest); out.push(k); frei.splice(frei.indexOf(k), 1);
            rest = rest.slice(x.chunks[k].length).trim(); }
          return out; };
        const d = (id, satz) => { const r = diagnose(s(id), ord(id, satz)); return r && r.regel; };
        const box = document.createElement('div'); let res = null;
        const it = C.items.find(i => i.key === 'tel-09:satzbau');
        sb.render(box, it, ok => { res = ok; });
        for (const k of ord('tel-09', 'Können Sie bitte das wiederholen?'))
          [...box.querySelectorAll('.bank button')].find(b => b.textContent === it.s.chunks[k]).click();
        box.querySelector('.btn.primary').click();
        const box2 = document.createElement('div'); let res2 = null;
        const it2 = C.items.find(i => i.key === 'tel-25:satzbau');
        sb.render(box2, it2, ok => { res2 = ok; });
        for (const k of ord('tel-25', 'Bitte können Sie etwas lauter sprechen?'))
          [...box2.querySelectorAll('.bank button')].find(b => b.textContent === it2.s.chunks[k]).click();
        box2.querySelector('.btn.primary').click();
        return { bitte: res === true && box.textContent.includes('✓ Correcto. Más natural: Können Sie das bitte wiederholen?'),
          gesprochen: res2 === true && box2.querySelector('.verdict').textContent ===
            '✓ Correcto al hablar. Por escrito: Bitte, können Sie etwas lauter sprechen? / Können Sie bitte etwas lauter sprechen?',
          verb1: d('tel-09', 'Das können Sie bitte wiederholen?'),
          klammer: d('tel-09', 'Können Sie das wiederholen bitte?'),
          nebensatz: d('anf-05', 'Ich schreibe Ihnen, weil wir brauchen neues Büromaterial.'),
          deshalb: d('dl-01', 'Unser Drucker ist kaputt, deshalb wir brauchen einen Techniker.'),
          nachNebensatz: d('abt-21', 'Wenn du mir die Zahlen schickst, ich mache die Präsentation.'),
          pronomen: d('tel-08', 'Können Sie bitte mir Ihre Telefonnummer geben?'),
          vergleich: d('anf-11', 'Der Preis ist als im letzten Jahr höher.'),
          zuInf: d('anf-32', 'Es ist wichtig, die Ware zu bekommen pünktlich.'),
          relativ: d('tel-38', 'Die Nummer, Sie die mir gegeben haben, funktioniert nicht.'),
          warum: diagnose(s('kas2-42'), ord('kas2-42', 'Ich zeige Ihnen es morgen.')) };
    }""")
    check(dg["bitte"], "Satzbau: „Können Sie bitte das wiederholen?“ zählt als richtig, mit Hinweis auf die natürlichere Form")
    check(dg["gesprochen"], "Satzbau: „Bitte können Sie etwas lauter sprechen?“ zählt als richtig, mit Hinweis „al hablar“ und den geschriebenen Formen")
    erwartet = {"verb1": "g-verb2", "klammer": "g-klammer", "nebensatz": "g-nebensatz", "deshalb": "g-konn1",
                "nachNebensatz": "g-verb2", "pronomen": "g-tekamolo", "vergleich": "g-komparativ", "zuInf": "g-zuinf", "relativ": "g-relativ"}
    falsch = {k: dg[k] for k, v in erwartet.items() if dg[k] != v}
    check(not falsch, f"Satzbau: die Rückmeldung nennt die Regel des Fehlers (Verbposition, Satzklammer, Nebensatz, deshalb, "
          f"Pronomen, Vergleich, zu + Infinitiv, Relativsatz) {falsch}")
    check(dg["warum"]["regel"] == "kas-empfaenger" and "Akkusativ" in dg["warum"]["text"],
          "Satzbau: „Ich zeige Ihnen es“ → Erklärung zur Reihenfolge der Pronomen")
    check(not r["choiceErr"], f"Konnektor/Lückentext: {r['choice']} Durchläufe; Probleme: {r['choiceErr'][:8]}")
    check(r["detektiv"] > 0 and not r["detektivErr"],
          f"Kasus-Detektiv: {r['detektiv']} Durchläufe (beide Schritte richtig/falsch); Probleme: {r['detektivErr'][:8]}")

    sys.path.insert(0, str(ROOT / "tools"))
    from uebnorm import norm as pynorm
    akz = {}
    for t_ in ("umformen", "kurz"):
        f = ROOT / "data" / f"uebungen-{t_}.json"
        if f.exists():
            for s_ in json.loads(f.read_text(encoding="utf-8")):
                akz.update({a: pynorm(a) for a in s_["aceptadas"]})
    rn = page.evaluate(IN_PAGE_NEU, akz)
    soll = {t_: len(json.loads((ROOT / "data" / f"uebungen-{t_}.json").read_text(encoding="utf-8")))
            for t_ in ("natuerlich", "fehler", "umformen", "kurz", "cloze", "diktat")}
    check(all(rn["n"].get(t) == soll[t] for t in rn["typen"]) and not rn["err"],
          f"Neue Übungstypen {rn['n']}: jede Aufgabe richtig und falsch bewertet, mit Erklärung; Probleme: {rn['err'][:8]}")
    if "umformen" in rn["typen"]:
        check(rn.get("extraTest") is True, "Freie Eingabe: „Mi respuesta también es correcta“ zählt richtig, wird in extras gespeichert "
              "und beim nächsten Mal erkannt; Entfernen löscht sie")
        # dasselbe über die Oberfläche, mit Liste in „Fortschritt“
        page.goto(base + "#/ueben?typ=umformen")
        page.wait_for_selector(".ex textarea")
        page.locator(".ex textarea").fill("Das ist meine eigene Lösung.")
        page.locator(".ex .btn.primary", has_text="Prüfen").click()
        page.locator(".auch button", has_text="Mi respuesta también es correcta").click()
        check(page.locator(".verdict.ok").count() == 1 and page.locator("button.next").is_visible(),
              "Umformen: eigene Antwort als korrekt markiert → richtig, weiter")
        page.goto(base + "#/fortschritt")
        page.wait_for_selector("h2")
        check(page.locator("ul.extras li", has_text="Das ist meine eigene Lösung.").count() == 1,
              "Fortschritt: eigene Antworten getrennt aufgelistet")
        page.locator("ul.extras button").first.click()
        n_ex = page.evaluate("import('/js/store.js').then(m => Object.keys(m.S.extras).length)")
        check(n_ex == 0 and page.locator("ul.extras li").count() == 0, "Fortschritt: eigene Antwort lässt sich wieder entfernen")
        # Kurz & klar über die Oberfläche: Modalverb → Hinweis, keine Wertung
        page.goto(base + "#/ueben?typ=kurz")
        for _ in range(20):
            page.wait_for_selector(".ex textarea")
            if page.locator(".auftrag", has_text="sin verbo modal").count():
                break
            answer_any(page)
            page.locator("button.next").click()
        page.locator(".ex textarea").fill(page.locator(".satz.ausgang").inner_text())
        page.locator(".ex .btn.primary", has_text="Prüfen").click()
        check(page.locator(".note.warn", has_text="verbo modal").is_visible() and not page.locator("button.next").is_visible(),
              "Kurz & klar: mit Modalverb kommt ein Hinweis statt einer Wertung")
    for t in rn["typen"]:
        page.goto(base + "#/uebungen")
        page.wait_for_selector(".ex-grid, .card")
        check(page.locator(f"a[href='#/ueben?typ={t}']").count() >= 1, f"Üben: Knopf für {t}")
        page.goto(base + f"#/ueben?typ={t}")
        page.wait_for_selector(".ex")
        cues = []
        n = 0
        while page.locator(".ex").count() and n < 25:
            cues.append(page.locator("main .cue").inner_text())
            answer_any(page, wrong=(n == 0))
            if n == 0:
                page.wait_for_selector(".rule")
                check(page.locator(".rule details").count() >= 1, f"{t}: nach einem Fehler steht die Regel da")
            n += 1
            page.locator("button.next").click()
            page.wait_for_selector(".ex, .result-emo")
        check(page.locator("h1", has_text="richtig").count() == 1 and len(set(cues)) == n == 10,
              f"{t}: Runde mit 10 verschiedenen Aufgaben bis zur Auswertung ({n})")
    if "diktat" in rn["typen"]:
        # Ohne deutsche Stimme: Diktat ausgeblendet, Hinweis wie bei den Anrufen
        page.evaluate("sessionStorage.setItem('test-stimme', 'keine')")
        page.goto(base + "#/uebungen")
        page.reload()
        page.wait_for_selector(".card")
        ohne = page.evaluate("""async () => {
            const sc = await import('/js/scheduler.js'), a = await import('/js/auswertung.js'), { C } = await import('/js/content.js');
            const d = C.items.filter(i => i.typ === 'diktat');
            return { pool: sc.pool({}).some(i => i.typ === 'diktat'), pick: sc.pick({}, 500).some(i => i.typ === 'diktat'),
                     offen: d.some(a.offen), regel: a.itemsZuRegel(d[0].s.gram[0]).some(i => i.typ === 'diktat') }; }""")
        check(page.locator("a[href='#/ueben?typ=diktat']").count() == 0
              and page.locator(".note.keine-stimme", has_text="keine deutsche Sprachausgabe").count() == 1,
              "Ohne deutsche Stimme: kein Diktat-Knopf, Hinweis unter „Üben“")
        check(not any(ohne.values()), f"Ohne deutsche Stimme: Diktat in keiner Runde (gemischt, Thema, Regel, fällig) {ohne}")
        page.goto(base + "#/ueben?typ=diktat")
        page.wait_for_selector("main .note")
        check(page.locator(".ex").count() == 0 and page.locator("main .note", has_text="keine deutsche Sprachausgabe").count() == 1,
              "Ohne deutsche Stimme: #/ueben?typ=diktat zeigt nur den Hinweis")
        page.goto(base + "#/ueben")
        mit_diktat = 0
        for _ in range(10):
            page.wait_for_selector(".ex")
            mit_diktat += page.locator(".ex .hoeren").count()
            answer_any(page)
            page.locator("button.next").click()
        check(mit_diktat == 0, "Ohne deutsche Stimme: gemischte Runde ohne Diktat")

        # Gerät spricht Deutsch, meldet über getVoices() aber keine deutsche Stimme (Android mit
        # SherpaTTS): „Stimme testen“ + „Ja“ setzt die Marke für dieses Gerät, das Diktat kommt wieder.
        page.goto(base + "#/einstellungen")
        page.wait_for_selector("main .field")
        check(page.locator(".note.keine-stimme", has_text="Keine deutsche Stimme gefunden").count() == 1
              and page.get_by_role("button", name="Zurücksetzen", exact=True).count() == 0,
              "Ohne Marke: Einstellungen zeigen den Hinweis auf die fehlende deutsche Stimme")
        page.get_by_role("button", name="Stimme testen", exact=True).click()
        check(page.locator(".stimme-frage", has_text="Hast du den Satz auf Deutsch gehört?").count() == 1,
              "Nach „Stimme testen“: Frage, ob der Satz auf Deutsch zu hören war")
        page.get_by_role("button", name="Nein", exact=True).click()
        check(page.locator(".stimme-frage").count() == 0
              and page.locator(".note.keine-stimme").count() == 1,
              "„Nein“: der Hinweis bleibt stehen")
        page.get_by_role("button", name="Stimme testen", exact=True).click()
        page.get_by_role("button", name="Ja", exact=True).click()
        check(page.locator(".keine-stimme").count() == 0
              and page.locator(".note.gut", has_text="Deutsche Stimme des Systems aktiv").count() == 1
              and page.evaluate("() => localStorage.getItem('deutschb1:stimme-ok')") == "1",
              "„Ja“ setzt die Marke: Einstellungen melden die aktive Stimme statt des Hinweises")
        page.goto(base + "#/uebungen")
        page.wait_for_selector(".card")
        check(page.locator(".keine-stimme").count() == 0
              and page.locator("a[href='#/ueben?typ=diktat']").count() == 1,
              "Mit Marke: „Üben“ ohne Hinweis und mit Diktat-Knopf")
        mit = page.evaluate("""async () => {
            const sc = await import('/js/scheduler.js');
            return sc.pick({}, 500).some(i => i.typ === 'diktat'); }""")
        check(mit, "Mit Marke: das Diktat ist wieder in der Runde")
        page.goto(base + "#/themen")
        page.wait_for_selector("main .card")
        check(page.locator(".keine-stimme").count() == 0, "Mit Marke: Themen-Übersicht ohne Hinweis")
        page.reload()
        page.wait_for_selector("main .card")
        check(page.locator(".keine-stimme").count() == 0, "Die Marke bleibt nach dem Neuladen erhalten")
        exp = page.evaluate("() => import('/js/store.js').then(m => m.exportJSON())")
        check("stimme-ok" not in exp, "Die Marke der Stimme steht nicht im Export (sie hängt am Gerät)")
        page.goto(base + "#/einstellungen")
        page.wait_for_selector("main .field")
        page.get_by_role("button", name="Zurücksetzen", exact=True).click()
        check(page.locator(".note.keine-stimme", has_text="Keine deutsche Stimme gefunden").count() == 1
              and page.evaluate("() => localStorage.getItem('deutschb1:stimme-ok')") is None,
              "„Zurücksetzen“ nimmt die Marke zurück und der Hinweis steht wieder da")

        page.evaluate("sessionStorage.removeItem('test-stimme')")
        page.goto(base + "#/")
        page.reload()
        page.wait_for_selector("main")
    st = page.evaluate("""() => import('/js/store.js').then(m => ({ tage: Object.values(m.S.tage).at(-1),
        items: Object.keys(m.S.items).filter(k => k.endsWith(':natuerlich') || k.endsWith(':fehler')).length }))""")
    check(all(st["tage"].get(t) for t in rn["typen"]) and st["items"] >= 20, f"Neue Typen in Statistik und Wiederholung gespeichert {st}")

    # Satzbau in der Oberfläche: falsche Reihenfolge → nur die Regel des Fehlers, offen; im Verlauf gespeichert
    page.goto(base + "#/ueben?typ=satzbau")
    page.wait_for_selector(".ex .bank")
    ui = page.evaluate("""async () => {
        const { C } = await import('/js/content.js');
        const { diagnose } = await import('/js/satzfehler.js');
        const it = C.items.find(i => i.typ === 'satzbau' && i.s.es === document.querySelector('main .cue').textContent);
        const s = it.s, ok = new Set([...s.loesungen, ...s.weniger]);
        const base = [...s.loesungen[0]].map(Number);
        let wahl = null;
        for (let i = 0; i < base.length && !wahl; i++) for (let p = 0; p < base.length && !wahl; p++) {
          const o = base.slice(); const [c] = o.splice(i, 1); o.splice(p, 0, c);
          if (!ok.has(o.join(''))) wahl = o;
        }
        for (const k of wahl) [...document.querySelectorAll('.bank button')].find(b => b.textContent === s.chunks[k]).click();
        document.querySelector('.ex .btn.primary').click();
        const d = diagnose(s, wahl);
        return { regel: d.regel, titel: C.grammatik.find(g => g.id === d.regel).titel, key: it.key }; }""")
    page.wait_for_selector(".rule")
    check(page.locator(".rule details").count() == 1 and page.locator(".rule details[open] summary", has_text=ui["titel"]).count() == 1
          and page.locator(".fehlerart", has_text="Regel: " + ui["titel"]).count() == 1,
          f"Satzbau: bei einem Fehler steht nur die Regel des Fehlers da, aufgeklappt ({ui['titel']})")
    r_log = page.evaluate("k => import('/js/store.js').then(m => m.S.log.filter(e => e.k === k).at(-1))", ui["key"])
    check(r_log and r_log.get("r") == ui["regel"] and r_log.get("a"), "Verlauf: Fehler mit eigener Antwort und Regel des Fehlers gespeichert")

    # Echte Runde über die Oberfläche, gemischt
    page.goto(base + "#/ueben")
    for _ in range(10):
        page.wait_for_selector(".ex")
        answer_any(page, wrong=True)
        if SHOTS and not (SHOTS / "uebung.png").exists():
            page.screenshot(path=str(SHOTS / "uebung.png"), full_page=True)
        page.locator("button.next").click()
    check(page.locator("h1", has_text="richtig").count() == 1, "Runde über die Oberfläche bis zur Auswertung")

    # Anruf durchspielen
    page.goto(base + "#/anruf/a-01")
    page.wait_for_selector("textarea")
    eigene = page.evaluate("import('/js/content.js').then(({ C }) => C.anrufe.find(a => a.id === 'a-01').turns.filter(t => t.wer === 'ich').length)")
    for _ in range(eigene):
        page.locator("textarea").last.fill("Testantwort")
        page.locator("button", has_text="Mit Modell vergleichen").click()
        page.locator(".rate button").first.click()
    check(page.locator("text=Gespräch beendet.").count() == 1, "Anruf a-01 vollständig durchgespielt")
    if SHOTS:
        page.screenshot(path=str(SHOTS / "anruf.png"), full_page=True)

    # ---------- Geschichte ----------
    # Stand aus der Zeit vor dem Modus (ohne Feld "geschichte") bleibt erhalten
    alt = page.evaluate("localStorage.getItem('deutschb1:progress')")
    # (zugleich Schema 1 ohne Verlauf: der Verlauf wird aus den Summen rekonstruiert)
    page.evaluate("""() => { const s = JSON.parse(localStorage.getItem('deutschb1:progress')); delete s.geschichte;
        delete s.log; s.v = 1;
        s.items['tel-01:satzbau'] = { box: 3, n: 4, ok: 4, last: '2026-11-30' };
        localStorage.setItem('deutschb1:progress', JSON.stringify(s)); }""")
    page.goto(base + "#/geschichte")
    page.reload()
    page.wait_for_selector(".card")
    st = page.evaluate("""import('/js/store.js').then(m => [m.S.geschichte, m.S.items['tel-01:satzbau'], m.S.v,
        m.S.log.length === Object.values(m.S.items).reduce((a, p) => a + p.n, 0) && m.S.log.every(e => e.m === 1),
        m.S.log.filter(e => e.k === 'tel-01:satzbau' && e.ok).length, !!localStorage.getItem('deutschb1:backup-schema-1')])""")
    check(st[0] == {} and st[1]["box"] == 3 and st[2] == 2, "Geschichte: älterer Fortschritt ohne Geschichte wird übernommen, nichts geht verloren")
    check(st[3] and st[4] == 4 and st[5], "Schema 1 → 2: jede gespeicherte Antwort steht im Verlauf, Sicherung des alten Stands angelegt")
    k = page.evaluate("""import('/js/content.js').then(({ C }) => C.kapitel.map(k => ({ id: k.id, szenen: k.szenen.map(s => [s.absaetze.length, s.saetze.length]),
        abschluss: k.abschluss.length, n: k.items.length })))""")
    check(len(k) >= 2 and all(x["n"] == sum(s[1] for s in x["szenen"]) + x["abschluss"] for x in k),
          f"Geschichte: {len(k)} Kapitel geladen, je eine Übung pro Satz")
    check(page.locator(".card.locked", has_text=re.compile(r"Erst Kapitel 1 bestehen")).count() == 1, "Geschichte: Kapitel 2 ist gesperrt, solange Kapitel 1 nicht bestanden ist")
    page.goto(base + "#/kapitel/kap02")
    page.wait_for_selector("main h1")
    check(page.locator(".note", has_text="öffnet sich").count() == 1, "Geschichte: gesperrtes Kapitel zeigt Hinweis statt Inhalt")

    # Szene lesen: Absätze, Übersetzung verborgen bis zum Antippen
    page.goto(base + "#/kapitel/kap01?s=1")
    page.wait_for_selector(".para")
    check(page.locator(".para").count() == k[0]["szenen"][0][0], "Szene 1: alle Absätze werden angezeigt")
    check(not page.locator(".para .es").first.is_visible(), "Szene 1: spanische Übersetzung zunächst verborgen")
    page.locator(".para .es-btn").first.click()
    check(page.locator(".para .es").first.is_visible() and page.locator(".para .es:visible").count() == 1,
          "Szene 1: Übersetzung pro Absatz auf Knopfdruck")
    if SHOTS:
        page.screenshot(path=str(SHOTS / "geschichte-szene.png"), full_page=True)

    # Lesestelle: Übungen anfangen, abbrechen, neu laden → es geht dort weiter
    page.locator("a", has_text="Übungen zur Szene").click()
    answer_round(page, limit=2)
    page.goto(base + "#/geschichte")
    page.reload()
    page.wait_for_selector(".card")
    check(page.locator("a.btn.primary", has_text="Übungen zu Szene 1").count() == 1, "Lesestelle: nach Neuladen geht es mit den Übungen zu Szene 1 weiter")
    page.locator("a.btn.primary", has_text="Übungen zu Szene 1").click()
    page.wait_for_selector(".ex")
    rest = k[0]["szenen"][0][1] - 2
    check(page.locator(".sess-head", has_text=f"1 / {rest}").count() == 1, f"Lesestelle: nur die {rest} offenen Übungen der Szene")
    answer_round(page)
    page.goto(base + "#/kapitel/kap01?s=2")
    page.wait_for_selector(".para")
    page.goto(base + "#/")
    page.wait_for_selector("text=Weiterlernen")
    check(page.locator(".card.c-geschichte a.btn.primary", has_text="Szene 2").count() == 1,
          "Lesestelle: Heute zeigt unter „Weiterlernen“ „Weiterlesen: Szene 2“")

    # Kapitel 1 vollständig richtig → bestanden, Kapitel 2 offen
    for nr in range(2, len(k[0]["szenen"]) + 1):
        page.goto(base + f"#/kapitel/kap01?s={nr}&ueben=1")
        answer_round(page)
    page.goto(base + "#/kapitel/kap01?s=a")
    answer_round(page)
    page.wait_for_selector(".card.result")
    check(page.locator(".card.result", has_text="100 % richtig").count() == 1 and page.locator(".card.result", has_text="Bestanden").count() == 1,
          "Kapitel 1: alles richtig → 100 %, bestanden")
    if SHOTS:
        page.screenshot(path=str(SHOTS / "geschichte-ergebnis.png"), full_page=True)
    page.goto(base + "#/geschichte")
    page.wait_for_selector(".card")
    check(page.locator(".card.locked", has_text=re.compile(r"Erst Kapitel 1 bestehen")).count() == 0
          and page.locator("a.card[href='#/kapitel/kap02']").count() == 1, "Kapitel 2 ist nach dem Bestehen offen")
    if len(k) > 2:
        check(page.locator(".card.locked", has_text=re.compile(r"Erst Kapitel 2 bestehen")).count() == 1, "Kapitel 3 bleibt gesperrt, bis Kapitel 2 bestanden ist")

    # Kapitel 2 alles falsch → nicht bestanden; Fehler landen im Leitner-System
    for nr in range(1, len(k[1]["szenen"]) + 1):
        page.goto(base + f"#/kapitel/kap02?s={nr}&ueben=1")
        answer_round(page, wrong=True)
    page.goto(base + "#/kapitel/kap02?s=a")
    answer_round(page, wrong=True)
    page.wait_for_selector(".card.result")
    st = page.evaluate("""import('/js/store.js').then(m => ({ g: m.S.geschichte.kap02,
        box0: Object.entries(m.S.items).filter(([key, v]) => key.startsWith('k02-') && v.box === 0).length }))""")
    check(not st["g"]["bestanden"] and st["g"]["versuche"] == 1 and page.locator(".card.result", has_text="Zum Bestehen").count() == 1,
          "Kapitel 2: unter 70 % → nicht bestanden, Hinweis zum Wiederholen")
    check(st["box0"] == k[1]["n"], f"Leitner: alle {k[1]['n']} falschen Antworten aus Kapitel 2 stehen in Fach 0")
    check(page.locator(".hinweis", has_text="Heute:").count() == 1
          and page.locator(".hinweis .btn", has_text="Genau das üben").count() == 1,
          "Kapitelende: Hinweis auf das Schwächste von heute mit Knopf zum Üben")

    # ---------- Fortschritt zählt die Geschichte (Fehler in Kapitel 2) ----------
    page.goto(base + "#/fortschritt")
    page.wait_for_selector("text=Beherrschung pro Thema")
    exp = page.evaluate("""Promise.all([import('/js/content.js'), import('/js/store.js')]).then(([{ C }, m]) => {
        const k2 = C.kapitel[1];
        const tags = k2.items.filter(i => (i.s.tags || []).length);
        // der zuletzt falsch beantwortete Lückentext aus Kapitel 2 (steht oben in „Meine Fehler“)
        const luecke = () => k2.items.find(i => i.key === m.S.log.filter(e => !e.ok && e.k.startsWith('k02-') && e.k.endsWith(':luecke')).at(-1).k);
        return { regeln: k2.neu.map(g => C.grammatik.find(x => x.id === g).titel), tags: tags.length,
          satz: luecke().s.de, wort: luecke().s.luecke.wort,
          log: m.S.log.filter(e => e.k.startsWith('k02-') && !e.ok && e.a).length, n: k2.items.length }; })""")
    check(exp["log"] == exp["n"], f"Verlauf: jede falsche Antwort aus Kapitel 2 mit der eigenen Antwort gespeichert ({exp['log']}/{exp['n']})")
    geq = page.locator(".card.src.c-geschichte .big").inner_text()
    check(geq.endswith("%"), f"Fortschritt: eigene Kachel für die Geschichte ({geq})")
    rot = [page.locator(".azeile.a-rot", has_text=t).count() for t in exp["regeln"]]
    check(exp["regeln"] and all(rot), f"Fortschritt: Regeln aus Kapitel 2 stehen mit roter Ampel in „Beherrschung pro Thema“ {exp['regeln']}")
    check(exp["tags"] > 0 and page.locator("table.dm td.a-rot").count() >= 1,
          f"Fortschritt: Fehler bei der Deklination in der Geschichte erscheinen in der Matrix Fall × Genus ({exp['tags']} Aufgaben)")
    li = page.locator("ul.meine li", has_text=exp["satz"]).first
    check(li.count() == 1 and "Deine Antwort" in li.inner_text() and f"Richtig: {exp['wort']}" in li.inner_text(),
          "Meine Fehler: Satz aus der Geschichte mit eigener Antwort und Lösung")
    check(page.locator(".kzeile", has_text="Kap. 2").locator(".big2.a-rot").count() == 1
          and page.locator(".kzeile", has_text="Kap. 2").locator(".chip").count() >= 1,
          "Fortschritt pro Kapitel: Kapitel 2 rot mit seinen schwachen Themen")
    heute = page.locator(".card.heute").inner_text()
    check("fällig" in heute and page.locator(".card.heute button", has_text="Wiederholung starten").count() == 1,
          f"Fortschritt: fällige Aufgaben (Leitner) mit Startknopf ({heute.splitlines()[1] if len(heute.splitlines()) > 1 else heute})")
    if SHOTS:
        page.set_viewport_size({"width": 800, "height": 1280})
        page.screenshot(path=str(SHOTS / "fortschritt-tablet.png"), full_page=True)
        page.set_viewport_size({"width": 1280, "height": 860})
    page.locator("button", has_text="Diese Fehler wiederholen").click()
    page.wait_for_selector(".ex")
    check(page.locator(".sess-head").count() == 1, "Meine Fehler: „wiederholen“ startet eine Runde mit genau diesen Aufgaben")
    page.goto(base + "#/fortschritt")
    page.wait_for_selector("table.dm")
    page.locator("table.dm td.a-rot button").first.click()
    page.wait_for_selector(".ex")
    check(page.locator(".ex").count() == 1, "Deklinationsmatrix: Feld antippen startet eine Runde zu genau diesem Fall und Genus")
    page.goto(base + "#/fortschritt")
    page.wait_for_selector(".card.heute")
    page.locator(".card.heute button", has_text="Wiederholung starten").click()
    page.wait_for_selector(".ex")
    check(page.locator(".ex").count() == 1, "Fortschritt: „Wiederholung starten“ startet die fälligen Aufgaben")
    page.goto(base + "#/geschichte")
    page.wait_for_selector(".card")
    due = page.locator("a.btn", has_text="Wiederholen").inner_text()
    check(f"{k[1]['n']} fällig" in due, f"Geschichte: Wiederholen zeigt die fälligen Aufgaben ({due})")
    page.locator("a.btn", has_text="Wiederholen").click()
    answer_round(page)
    check(page.locator("h1", has_text="richtig").count() == 1, "Geschichte: Wiederholungsrunde bis zur Auswertung")
    check(page.locator(".hinweis", has_text="Heute:").count() == 1, "Ende einer Runde: Hinweis auf das Schwächste von heute")
    # neuer Durchgang: Antworten weg, bester Wert und „bestanden“ bleiben
    page.goto(base + "#/kapitel/kap01")
    page.wait_for_selector(".card.result")
    page.locator("button", has_text="Kapitel noch einmal").click()
    page.wait_for_selector(".para")
    st = page.evaluate("import('/js/store.js').then(m => m.S.geschichte.kap01)")
    check(st["bestanden"] and st["best"] == 1 and st["antworten"] == {} and st["pos"]["s"] == 1,
          "Kapitel noch einmal: neuer Durchgang, Bestanden bleibt")

    # Kapitel ohne neue Grammatik (Wiederholung) und Abschlussprüfung im letzten Kapitel
    meta = page.evaluate("import('/js/content.js').then(({ C }) => C.kapitel.map(k => ({ id: k.id, nr: k.nr, neu: k.neu.length, "
                         "wdh: k.wiederholung.length, pruefung: !!k.pruefung, szenen: k.szenen.length })))")
    if len(meta) >= 12:
        page.evaluate("""() => { const s = JSON.parse(localStorage.getItem('deutschb1:progress'));
            for (let n = 1; n <= 11; n++) s.geschichte['kap' + String(n).padStart(2, '0')] =
              { pos: null, antworten: {}, best: 1, bestanden: true, versuche: 1, last: '' };
            localStorage.setItem('deutschb1:progress', JSON.stringify(s)); }""")
        page.goto(base + "#/kapitel/kap11")
        page.reload()
        page.wait_for_selector("main h1")
        check(meta[10]["neu"] == 0 and page.locator("h2", has_text="alles Gelernte wiederholen").count() == 1
              and page.locator("main details").count() == meta[10]["wdh"],
              f"Kapitel 11: keine neue Grammatik, die {meta[10]['wdh']} Wiederholungsregeln zum Nachlesen")
        page.goto(base + "#/kapitel/kap12")
        page.wait_for_selector("main h1")
        check(meta[11]["pruefung"] and page.locator(".card.step", has_text="Abschlussprüfung").count() == 1,
              "Kapitel 12: der Abschluss heißt „Abschlussprüfung“")
        for nr in range(1, meta[11]["szenen"] + 1):
            page.goto(base + f"#/kapitel/kap12?s={nr}&ueben=1")
            answer_round(page)
        page.goto(base + "#/kapitel/kap12?s=a")
        page.wait_for_selector(".ex")
        check(page.locator(".tag", has_text="Prüfung").count() >= 1, "Abschlussprüfung: Aufgaben tragen das Etikett „Prüfung“")
        answer_round(page)
        page.wait_for_selector(".card.result")
        if len(meta) == 12:
            check(page.locator(".card.result", has_text="Abschlussprüfung: 100 % richtig").count() == 1
                  and page.locator(".card.result", has_text="ganzen Roman").count() == 1,
                  "Abschlussprüfung bestanden → Glückwunsch zum ganzen Roman")
        else:
            check(page.locator(".card.result", has_text="Abschlussprüfung: 100 % richtig").count() == 1
                  and page.locator(".card.result", has_text="Kapitel 1–11 geschafft").count() == 1
                  and page.locator(".card.result", has_text="Kapitel 13").count() >= 1
                  and page.locator(".card.result", has_text="ganzen Roman").count() == 0,
                  "Abschlussprüfung bestanden → Glückwunsch, Kapitel 13 ist offen (nicht „ganzer Roman“)")
        if SHOTS:
            page.screenshot(path=str(SHOTS / "geschichte-pruefung.png"), full_page=True)
        if len(meta) > 12:
            # nach der Prüfung: Kapitel 13 offen, Kapitel 14 noch gesperrt
            page.goto(base + "#/geschichte")
            page.wait_for_selector(".card")
            check(page.locator("a.card", has_text="Kapitel 13 · Oktober").count() == 1
                  and page.locator(".card.locked", has_text="Erst Kapitel 13 bestehen").count() == 1,
                  "Kapitel 13 öffnet sich nach der Prüfung in Kapitel 12, Kapitel 14 bleibt gesperrt")
            # Kapitel 13 hat eigene Regeln; letztes Kapitel durchspielen → Glückwunsch zum ganzen Roman
            page.goto(base + "#/kapitel/kap13")
            page.wait_for_selector("main h1")
            check(meta[12]["neu"] == 2 and page.locator("h2", has_text="Grammatik in diesem Kapitel").count() == 1,
                  "Kapitel 13: zwei neue Regeln (Präteritum, Wechselpräpositionen)")
            last = meta[-1]
            page.evaluate("""n => { const s = JSON.parse(localStorage.getItem('deutschb1:progress'));
                for (let i = 1; i < n; i++) s.geschichte['kap' + String(i).padStart(2, '0')] =
                  { pos: null, antworten: {}, best: 1, bestanden: true, versuche: 1, last: '' };
                localStorage.setItem('deutschb1:progress', JSON.stringify(s)); }""", last["nr"])
            page.goto(base + f"#/kapitel/{last['id']}")
            page.reload()
            page.wait_for_selector("main h1")
            for nr in range(1, last["szenen"] + 1):
                page.goto(base + f"#/kapitel/{last['id']}?s={nr}&ueben=1")
                answer_round(page)
            page.goto(base + f"#/kapitel/{last['id']}?s=a")
            answer_round(page)
            page.wait_for_selector(".card.result")
            check(page.locator(".card.result", has_text=f"Kapitel {last['nr']}: 100 % richtig").count() == 1
                  and page.locator(".card.result", has_text="ganzen Roman").count() == 1,
                  f"Letztes Kapitel ({last['nr']}) bestanden → Glückwunsch zum ganzen Roman")

    # ---------- Práctica extra (data/praxis.json) ----------
    praxis = json.loads((ROOT / "data" / "praxis.json").read_text(encoding="utf-8"))
    gespeichert = page.evaluate("localStorage.getItem('deutschb1:progress')")
    page.evaluate("""() => { const s = JSON.parse(localStorage.getItem('deutschb1:progress'));
        s.geschichte = { kap01: { pos: null, antworten: {}, best: 1, bestanden: true, versuche: 1, last: '' },
                         kap02: { pos: null, antworten: { 'k02-01': true, 'k02-02': false }, best: 0.4, bestanden: false,
                                  versuche: 1, last: '' } };
        localStorage.setItem('deutschb1:progress', JSON.stringify(s)); }""")
    page.goto(base + "#/kapitel/kap03")
    page.reload()
    page.wait_for_selector("main h1")
    check(page.locator("button", has_text="Práctica extra").count() == 0 and page.locator("main .note", has_text="öffnet sich").count() == 1,
          "Práctica extra: kein Knopf in einem gesperrten Kapitel (Kap. 3)")
    page.goto(base + "#/kapitel/kap02")
    page.wait_for_selector("main h1")
    n2 = len(praxis["kap02"])
    knopf = page.locator("button", has_text="Práctica extra")
    check(knopf.count() == 1 and knopf.inner_text() == f"💪 Práctica extra ({n2} ejercicios)",
          f"Práctica extra: Knopf im offenen Kapitel 2 mit {n2} Übungen")
    vorher = page.evaluate("import('/js/store.js').then(m => JSON.stringify(m.S.geschichte.kap02))")
    knopf.click()
    keys = []
    while True:
        page.wait_for_selector(".ex, .result-emo")
        if not page.locator(".ex").count():
            break
        keys.append(page.locator(".ex").get_attribute("data-key"))
        answer_any(page)
        page.locator("button.next").click()
    soll_ids = set(praxis["kap02"])
    check(len(keys) == n2 and {k_.split(":")[0] for k_ in keys} == soll_ids,
          f"Práctica extra: die Runde bringt genau die {n2} Übungen von Kapitel 2 ({len(keys)})")
    h1 = page.locator("main h1").inner_text()
    check(re.fullmatch(rf"\d+ von {n2} richtig", h1) is not None, f"Práctica extra: Auswertung wie in „Üben“ ({h1})")
    check(page.locator(".row a.btn[href='#/kapitel/kap02']", has_text="Zum Kapitel").count() == 1,
          "Práctica extra: nach der Runde ein Knopf zurück zum Kapitel")
    nachher = page.evaluate("""import('/js/store.js').then(m => ({ kap: JSON.stringify(m.S.geschichte.kap02),
        items: Object.keys(m.S.items) }))""")
    check(nachher["kap"] == vorher, "Práctica extra: Stand und % von Kapitel 2 unverändert (zählt nicht für die 70 %)")
    check(all(k_ in nachher["items"] for k_ in keys), "Práctica extra: Ergebnisse landen in Fortschritt/Wiederholung wie eine Üben-Runde")
    page.goto(base + "#/kapitel/kap02")
    page.wait_for_selector("main h1")
    check(page.locator(".card.result").count() == 0 and page.locator("a.btn.primary").count() >= 1,
          "Práctica extra: Kapitel 2 weiterhin nicht abgeschlossen")
    # ohne deutsche Stimme: ohne Diktat, die Zahl passt sich an
    page.evaluate("sessionStorage.setItem('test-stimme', 'keine')")
    page.reload()
    page.wait_for_selector("main h1")
    ohne_d = len([x for x in praxis["kap02"] if not x.startswith("dik-")])
    check(page.locator("button", has_text="Práctica extra").inner_text() == f"💪 Práctica extra ({ohne_d} ejercicios)"
          and ohne_d < n2, f"Práctica extra ohne deutsche Stimme: ohne Diktat ({ohne_d} statt {n2})")
    page.evaluate("sessionStorage.removeItem('test-stimme')")
    page.reload()
    page.wait_for_selector("main h1")
    # Tablet: Knopf sichtbar, ohne horizontales Scrollen
    for w, hgt in ((1280, 800), (800, 1280)):
        page.set_viewport_size({"width": w, "height": hgt})
        page.goto(base + "#/kapitel/kap02")
        page.wait_for_selector("main h1")
        b = page.locator("button", has_text="Práctica extra")
        b.scroll_into_view_if_needed()
        box = b.bounding_box()
        check(b.is_visible() and box and box["x"] >= 0 and box["x"] + box["width"] <= w
              and page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"),
              f"Práctica extra: Knopf auf dem Tablet ({w}×{hgt}) sichtbar, ohne horizontales Scrollen")
        if SHOTS:
            page.screenshot(path=str(SHOTS / f"praxis-{w}x{hgt}.png"), full_page=False)
    page.set_viewport_size({"width": 1280, "height": 860})
    page.evaluate("s => localStorage.setItem('deutschb1:progress', s)", gespeichert)
    page.reload()
    page.wait_for_selector("main")

    # ---------- Kasus-Training ----------
    # Stand ohne Feld "kasus" (aus der Zeit davor) bleibt erhalten und bekommt einen leeren Kasus-Stand
    page.evaluate("""() => { const s = JSON.parse(localStorage.getItem('deutschb1:progress')); delete s.kasus;
        localStorage.setItem('deutschb1:progress', JSON.stringify(s)); }""")
    page.goto(base + "#/kasus")
    page.reload()
    page.wait_for_selector(".card")
    st = page.evaluate("import('/js/store.js').then(m => [m.S.kasus, m.S.geschichte.kap01.bestanden])")
    check(st[0] == {"stufen": {}} and st[1], "Kasus: älterer Stand ohne Kasus wird übernommen, die Geschichte bleibt")
    ks = page.evaluate("import('/js/content.js').then(({ C }) => C.kasus.stufen.map(s => ({ id: s.id, bereit: s.bereit, n: (s.items || []).length })))")
    check(len(ks) == 7 and ks[0]["bereit"] and all(x["n"] >= 25 for x in ks if x["bereit"]),
          f"Kasus: 7 Stufen, die fertigen mit mindestens 25 Übungen {[x['n'] for x in ks]}")
    check(page.locator("#nav a[href='#/kasus']").count() == 1, "Kasus: eigener Eintrag in der Navigation")
    check(page.locator(".card.locked", has_text="Erst Stufe 1 bestehen").count() == 1
          and page.locator(".card.locked", has_text="In Arbeit").count() == sum(1 for x in ks if not x["bereit"]),
          "Kasus: Stufe 2 gesperrt, noch nicht fertige Stufen „In Arbeit“")
    page.goto(base + "#/kasus/s2?ueben=1")
    page.wait_for_selector("main h1")
    check(page.locator(".note", has_text="öffnet sich").count() >= 1 and page.locator(".ex").count() == 0,
          "Kasus: gesperrte Stufe startet keine Runde")
    page.goto(base + "#/kasus/s1")
    page.wait_for_selector("table.kt")
    check(page.locator("table.kt").count() == 3 and page.locator(".kfehler li").count() >= 4 and page.locator(".card.abschnitt").count() >= 3,
          "Kasus Stufe 1: Erklärung, drei Tabellen, typische Fehler")
    if SHOTS:
        page.screenshot(path=str(SHOTS / "kasus-stufe.png"), full_page=True)
    page.locator("a.btn.primary", has_text="Runde starten").first.click()
    page.wait_for_selector(".ex")
    if SHOTS:
        page.screenshot(path=str(SHOTS / "kasus-aufgabe.png"), full_page=True)
    page.evaluate("window.__kkeys = []")
    answer_round(page, wrong=True, limit=2, js=KANSWER)
    falsch = page.evaluate("window.__kkeys.slice()")
    answer_round(page, js=KANSWER)
    page.wait_for_selector(".card.result")
    check(page.locator(".card.result", has_text="8 von 10 richtig (80 %)").count() == 1
          and page.locator(".card.result", has_text="Stufe 2 ist jetzt offen").count() == 1,
          "Kasus: 80 % in einer Runde → Stufe 1 bestanden, Stufe 2 offen")
    if SHOTS:
        page.screenshot(path=str(SHOTS / "kasus-ergebnis.png"), full_page=True)
    st = page.evaluate("""import('/js/store.js').then(m => ({ k: m.S.kasus.stufen.s1,
        box0: Object.entries(m.S.items).filter(([key, v]) => key.startsWith('kas1-') && v.box === 0).map(([key]) => key) }))""")
    check(st["k"]["bestanden"] and st["k"]["runden"] == 1 and sorted(st["box0"]) == sorted(falsch),
          "Kasus: Stand gespeichert, die 2 Fehler stehen im Leitner-Fach 0")
    page.locator("button", has_text="Noch eine Runde").click()
    page.evaluate("window.__kkeys = []")
    answer_round(page, js=KANSWER)
    check(set(falsch) <= set(page.evaluate("window.__kkeys")), "Kasus: in der nächsten Runde kommen die Fehler zuerst wieder")
    page.goto(base + "#/kasus/s2?ueben=1")
    answer_round(page, wrong=True, js=KANSWER)
    page.wait_for_selector(".card.result")
    st = page.evaluate("import('/js/store.js').then(m => m.S.kasus.stufen.s2)")
    check(not st["bestanden"] and page.locator(".card.result", has_text="brauchst du 80 %").count() == 1,
          "Kasus: Stufe 2 unter 80 % → nicht bestanden, Hinweis auf die Schwelle")
    page.goto(base + "#/")
    page.wait_for_selector("text=Weiterlernen")
    check(page.locator(".card.c-kasus", has_text="Stufe 2").count() == 1, "Heute: die Kasus-Karte zeigt die aktuelle Stufe")
    page.goto(base + "#/kasus")
    page.wait_for_selector(".card")
    page.locator("a.btn", has_text="Wiederholen").click()
    answer_round(page, js=KANSWER)
    check(page.locator("h1", has_text="richtig").count() == 1, "Kasus: Wiederholungsrunde bis zur Auswertung")
    page.goto(base + "#/kasus/grundlagen")
    page.wait_for_selector("table.kt")
    check(page.locator("table.kt").count() == 3 and page.locator("table.kt td.chg").count() > 10,
          "Kasus: Tabellen & Tricks mit hervorgehobenen Formen")
    page.goto(base + "#/nachschlagen/grammatik")
    page.wait_for_selector("details")
    check(page.locator("h2", has_text="Kasus-Training").count() == 1
          and page.locator("summary", has_text="Verbposition: 1 oder 2").count() == 1,
          "Nachschlagen: Kasus-Regeln eigener Abschnitt; Regel „Verbposition: 1 oder 2“")

    # Vorlesen: Fußballergebnisse als Wörter, keine Uhrzeit-Lesart mehr in der Geschichte
    st = page.evaluate("""Promise.all([import('/js/speech.js'), import('/js/content.js')]).then(([s, { C }]) => ({
        bsp: s.ergebnisseInWorten('Dortmund führt 1:0, dann 2:1. Jonas tippt 4:0.'),
        rest: C.kapitel.flatMap(k => k.szenen.flatMap(sz => sz.absaetze.map(p => s.ergebnisseInWorten(p.de))))
          .concat(C.kapitel.flatMap(k => k.wortschatz.map(w => s.ergebnisseInWorten(w.bsp)))).filter(t => /\\d:\\d/.test(t)) }))""")
    check(st["bsp"] == "Dortmund führt eins zu null, dann zwei zu eins. Jonas tippt vier zu null." and not st["rest"],
          f"Vorlesen: Ergebnisse werden als „zwei zu eins“ gesprochen {st['rest'][:2]}")
    page.goto(base + "#/nachschlagen/wortschatz")
    page.wait_for_selector(".entry")
    page.select_option("select[aria-label=Block]", "geschichte")
    n_ws = page.evaluate("import('/js/content.js').then(({ C }) => C.kapitel.reduce((a, k) => a + k.wortschatz.length, 0))")
    check(page.locator(".entry").count() == n_ws, f"Nachschlagen: {n_ws} Wörter aus der Geschichte filterbar")
    page.goto(base + "#/nachschlagen/grammatik")
    page.wait_for_selector("details")
    check(page.locator("h2", has_text="Aus der Geschichte").count() == 1, "Nachschlagen: Grammatik der Geschichte eigener Abschnitt")

    page.goto(base + "#/fortschritt")
    page.wait_for_selector("text=Selbst eingeschätzt")
    check(page.locator(".chart svg").count() == 0, "Fortschritt: mit nur einem Übungstag noch kein Diagramm")
    # zwei frühere Tage einfügen, damit ein Verlauf entsteht
    page.evaluate("""import('/js/store.js').then(m => {
        m.S.tage['2026-01-05'] = { satzbau: [10, 6], konnektor: [8, 7] };
        m.S.tage['2026-01-06'] = { satzbau: [12, 9], luecke: [5, 3] }; m.save(); })""")
    page.reload()
    page.wait_for_selector("text=Selbst eingeschätzt")
    check(page.locator(".chart svg").count() == 1, "Fortschritt: Liniendiagramm ab zwei Übungstagen")
    tiles = page.locator(".tile .big").all_inner_texts()
    check(len(tiles) == 4 + len(rn["typen"]) and all(t.endswith("%") or t == "–" for t in tiles),
          f"Fortschritt: alle Übungstypen (auch Kasus-Detektiv und die neuen) mit Quote {tiles}")
    src = page.locator(".card.src .big").all_inner_texts()
    check(len(src) == 4 and all(t.endswith("%") for t in src[:3]),
          f"Fortschritt: Üben, Geschichte und Kasus mit Quote, Anrufe nur gezählt {src}")
    check(page.locator(".azeile .muted", has_text="🔍 Kasus").count() >= 1, "Fortschritt: Kasus-Regeln in „Beherrschung pro Thema“")
    check(page.locator(".tile", has_text="Anruf").count() == 0, "Anrufe erscheinen in keiner gemessenen Quote")
    if SHOTS:
        page.screenshot(path=str(SHOTS / "fortschritt.png"), full_page=True)

    # Export → löschen → Import
    exp = page.evaluate("import('/js/store.js').then(m => m.exportJSON())")
    page.evaluate("import('/js/store.js').then(m => m.resetAll())")
    empty = page.evaluate("import('/js/store.js').then(m => Object.keys(m.S.items).length)")
    page.evaluate("t => import('/js/store.js').then(m => m.importJSON(t, 'zusammenfuehren'))", exp)
    nlog = page.evaluate("import('/js/store.js').then(m => m.S.log.length)")
    back = page.evaluate("import('/js/store.js').then(m => [Object.keys(m.S.items).length, Object.keys(m.S.anrufe).length, m.S.geschichte, m.S.kasus, m.S.log.length])")
    check(back[4] == nlog == len(json.loads(exp)["progress"]["log"]) and nlog > 0, f"Export/Import: Verlauf kommt mit ({back[4]} Einträge)")
    check(empty == 0 and back[0] >= 10 and back[1] == eigene, f"Export/Import stellt den Fortschritt wieder her {back[:2]}")
    check(back[2].get("kap01", {}).get("bestanden") and "kap02" in back[2], "Export/Import: Stand der Geschichte kommt mit")
    check(back[3]["stufen"].get("s1", {}).get("bestanden") and "s2" in back[3]["stufen"], "Export/Import: Stand des Kasus-Trainings kommt mit")

    # Kein "null" / "[object …]" als Text – auf allen Spanisch-Stufen
    junk = []
    for level in (2, 1, 0):
        page.evaluate(f"import('/js/store.js').then(m => {{ m.S.settings.spanisch = {level}; m.save(); }})")
        for route in ["#/", "#/ueben", "#/anrufe", "#/anruf/a-04", "#/nachschlagen/wortschatz", "#/nachschlagen/redemittel",
                      "#/nachschlagen/grammatik", "#/fortschritt", "#/einstellungen", "#/geschichte", "#/kapitel/kap01",
                      "#/kapitel/kap02", "#/kapitel/kap01?s=1", "#/kasus", "#/kasus/s1", "#/kasus/s2", "#/kasus/grundlagen",
                      "#/kasus/s1?ueben=1"]:
            page.goto(base + route)
            page.wait_for_selector("main h1, main h2")
            if route == "#/anruf/a-04":
                page.locator("button", has_text="Mit Modell vergleichen").click()
            if route == "#/ueben":
                for _ in range(10):
                    page.wait_for_selector(".ex")
                    answer_any(page)
                    page.locator("button.next").click()
            txt = page.locator("main").inner_text()
            if "[object" in txt or __import__("re").search(r"(^|\s)null(\s|$)", txt):
                junk.append(f"{route} (Stufe {level})")
    check(not junk, f"Keine Platzhalter wie null/[object] im Text {junk}")
    page.evaluate("import('/js/store.js').then(m => { m.S.settings.spanisch = 2; m.save(); })")

    # Tablet-Format
    page.set_viewport_size({"width": 800, "height": 1280})
    page.goto(base + "#/")
    page.wait_for_selector("text=Weiterlernen")
    sw = page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    check(sw, "Tablet hochkant: kein horizontales Scrollen")
    if SHOTS:
        page.screenshot(path=str(SHOTS / "tablet-start.png"), full_page=True)
    for w, hgt, name in ((360, 760, "Handy"), (1280, 800, "Tablet quer"), (800, 1280, "Tablet hochkant")):
        page.set_viewport_size({"width": w, "height": hgt})
        bad = []
        for t_ in rn["typen"]:
            page.goto(base + f"#/ueben?typ={t_}")
            page.wait_for_selector(".ex")
            for wrong in (True, False):
                if page.evaluate("document.documentElement.scrollWidth > window.innerWidth"):
                    bad.append(t_)
                answer_any(page, wrong=wrong)
                page.locator("button.next").click()
                page.wait_for_selector(".ex")
        for route in ["#/", "#/ueben?typ=satzbau", "#/ueben?typ=konnektor", "#/anrufe", "#/anruf/a-01", "#/nachschlagen/wortschatz",
                      "#/nachschlagen/grammatik", "#/fortschritt", "#/einstellungen", "#/geschichte", "#/kapitel/kap01",
                      "#/kapitel/kap01?s=2", "#/kapitel/kap01?s=1&ueben=1", "#/kasus", "#/kasus/s1", "#/kasus/grundlagen",
                      "#/kasus/s1?ueben=1"]:
            page.goto(base + route)
            page.wait_for_selector("main h1, main h2")
            if not page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"):
                bad.append(route)
        check(not bad, f"{name} ({w}px): kein horizontales Scrollen, auch in den neuen Übungstypen {bad}")
    # Tastatur auf dem Tablet: Das Eingabefeld bleibt sichtbar, wenn die Bildschirmtastatur den Bereich verkleinert
    if "umformen" in rn["typen"]:
        for (w, hgt, kb), t_ in (((1280, 800, 380), "umformen"), ((800, 1280, 700), "kurz"), ((1280, 800, 380), "kurz")):
            page.set_viewport_size({"width": w, "height": hgt})
            page.goto(base + f"#/ueben?typ={t_}")
            page.wait_for_selector(".ex textarea")
            page.evaluate("window.scrollTo(0, 0)")
            page.locator(".ex textarea").focus()
            page.set_viewport_size({"width": w, "height": kb})
            page.wait_for_timeout(900)
            pos = page.evaluate("""() => { const r = document.querySelector('.ex textarea').getBoundingClientRect();
                return [Math.round(r.top), Math.round(r.bottom), innerHeight]; }""")
            check(pos[0] >= 0 and pos[1] <= pos[2], f"Tastatur ({w}×{hgt}, sichtbar {kb}px): Eingabefeld bei {t_} bleibt sichtbar {pos}")
    page.set_viewport_size({"width": 1280, "height": 860})

    # Stand aus einer neueren App-Version: Hinweis zeigen, nichts überschreiben
    saved = page.evaluate("localStorage.getItem('deutschb1:progress')")
    zukunft = '{"v":99,"items":{},"irgendwas":"neu"}'
    page.evaluate(f"localStorage.setItem('deutschb1:progress', {zukunft!r})")
    page.goto(base + "#/ueben?typ=konnektor")
    page.reload()
    page.wait_for_selector(".opts button")
    page.locator(".opts button").first.click()
    check(page.locator("#notice", has_text="neueren Version").is_visible(), "Neuere Version: Hinweis wird angezeigt")
    check(page.evaluate("localStorage.getItem('deutschb1:progress')") == zukunft, "Neuere Version: gespeicherter Stand bleibt unverändert")
    page.evaluate(f"localStorage.setItem('deutschb1:progress', {saved!r})")
    page.goto(base + "#/")
    page.reload()
    page.wait_for_selector(".card")

    # Neue Version: Hinweis erscheint, Knopf aktiviert sie und lädt neu
    Quiet.bump = True
    page.evaluate("navigator.serviceWorker.getRegistration().then(r => r.update())")
    page.wait_for_selector(".toast", timeout=15000)
    check(page.locator(".toast", has_text="Neue Version verfügbar").count() == 1, "Update: Hinweis „Neue Version verfügbar“")
    page.evaluate("window.__vorher = 1")
    with page.expect_navigation():
        page.locator(".toast button", has_text="Neu laden").click()
    page.wait_for_selector(".card")
    check(page.evaluate("window.__vorher === undefined && !!navigator.serviceWorker.controller"),
          "Update: Knopf aktiviert die neue Version und lädt neu")
    check(page.locator(".toast").count() == 0, "Update: nach dem Neuladen kein Hinweis mehr")

    # ---------- Gespräche (vier Phasen, Wiederholung, Freigabe) ----------
    GES = json.loads((ROOT / "data" / "gespraeche.json").read_text(encoding="utf-8"))
    g_staat = GES["themen"][0]["gespraeche"]
    g1, g2 = g_staat[0], g_staat[1]
    g1_meine = [x for x in g1["turns"] if x["wer"] == "ich"]
    g_key = "localStorage['deutschb1:gespraeche']"

    def g_stand(gid="staat-g1"):
        return page.evaluate(f"() => (JSON.parse({g_key} || '{{}}').g || {{}})['{gid}'] || null")

    def g_luecken(turn, richtig=True):
        page.wait_for_selector(".luecke-eingabe")
        felder = page.locator(".luecke-eingabe")
        for k, w in enumerate(turn["luecken"]):
            felder.nth(k).fill(w if richtig else "quatsch")
        page.get_by_role("button", name="Prüfen", exact=True).click()
        page.get_by_role("button", name="Weiter →" if richtig else "Noch einmal später", exact=True).click()

    def g_schreiben(turn, richtig=True):
        page.wait_for_selector("textarea")
        page.locator("textarea").fill(turn["modell"] if richtig else "Das ist Quatsch")
        page.get_by_role("button", name="Vergleichen", exact=True).click()
        if richtig:
            page.get_by_role("button", name="Weiter →", exact=True).click()
        else:
            page.get_by_role("button", name="🔁 Ich hatte es falsch", exact=True).click()

    # Immer über die Gesprächsseite, damit auch bei gleichem Ziel ein hashchange entsteht
    def g_phase(gid, ph):
        page.goto(base + f"#/gespraeche/staat?g={gid}")
        page.goto(base + f"#/gespraeche/staat?g={gid}&ph={ph}")

    def g_laut(ok=True):
        page.get_by_role("button", name="Modell zeigen", exact=True).click()
        page.get_by_role("button", name="✅ Saß" if ok else "🔁 Noch nicht", exact=True).click()

    page.evaluate("localStorage.removeItem('deutschb1:gespraeche')")
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")
    check(page.locator(".grid .card").count() >= len(GES["themen"])
          and page.locator("text=Fang ein Gespräch an").count() == 1,
          "Gespräche: Übersicht mit Themen und noch leerem „Heute im echten Leben“")
    check(page.locator("text=Auf dem Golfplatz").count() == 1
          and page.locator("text=Rund um den Fußball").count() == 1,
          "Gespräche: die Themen Golf und Fußball stehen in der Übersicht")

    # Themen mit mehr als fünf Gesprächen: Golf und Fußball
    for tid, titel in (("golf", "Auf dem Golfplatz"), ("fussball", "Rund um den Fußball")):
        t = [x for x in GES["themen"] if x["id"] == tid][0]
        page.goto(base + "#/gespraeche/" + tid)
        page.wait_for_selector(f"text={titel}")
        check(page.locator(".grid a.card").count() == len(t["gespraeche"]),
              f"Gespräche {tid}: alle {len(t['gespraeche'])} Gespräche stehen in der Liste")
        lang = t["gespraeche"][-1]
        mein = [x for x in lang["turns"] if x["wer"] == "ich"]
        page.goto(base + f"#/gespraeche/{tid}?g={lang['id']}&frei=1")
        page.goto(base + f"#/gespraeche/{tid}?g={lang['id']}&ph=1")
        page.wait_for_selector(".chat")
        check(page.locator(".chat .turn").count() == len(mein),
              f"Gespräche {tid}: das längste Gespräch hat {len(mein)} eigene Züge")
    page.evaluate("localStorage.removeItem('deutschb1:gespraeche')")
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")

    # Phase 1: Lesen öffnet Phase 2
    g_phase(g1["id"], 1)
    page.wait_for_selector(".chat")
    partner = [x for x in g1["turns"] if x["wer"] == "p"]
    check(page.locator(".chat .bubble.p").count() + page.locator(".chat .turn").count() == len(g1["turns"])
          and page.locator(".chat .turn .es").count() == len(g1_meine)
          and page.locator(".chat .bubble.p .es").count() == len(partner),
          "Gespräche Phase 1: ganzes Gespräch mit Übersetzung, auch beim Partner")
    page.locator("input[type=checkbox]").first.uncheck()
    check(not page.locator(".chat .es").first.is_visible(), "Gespräche Phase 1: die Übersetzung lässt sich ausblenden")
    page.get_by_role("button", name="Gelesen – weiter zu den Lücken", exact=True).click()
    page.wait_for_selector("text=Phase 2 ist offen")
    check((g_stand() or {}).get("ph") == 2, "Gespräche: nach dem Lesen ist Phase 2 offen")

    # Phase 2: ein Fehler kommt am Ende der Runde noch einmal; 75 % reichen nicht
    g_phase(g1["id"], 2)
    es_p = page.locator(".bubble.p .es").first
    check(es_p.count() == 1 and "veil" in (es_p.get_attribute("class") or ""),
          "Gespräche Phase 2: die Übersetzung des Partners steht verdeckt darunter")
    es_p.click()
    check("veil" not in (es_p.get_attribute("class") or "") and es_p.inner_text().strip() == partner[0]["es"],
          "Gespräche Phase 2: ein Tipp deckt sie auf")
    g_luecken(g1_meine[0], richtig=False)
    for t in g1_meine[1:]:
        g_luecken(t)
    check("Noch 1 von " + str(len(g1_meine)) in page.locator("main .muted.small").nth(1).inner_text(),
          "Gespräche: der falsche Satz hängt hinten wieder an, ohne die Gesamtzahl zu erhöhen")
    g_luecken(g1_meine[0])
    page.wait_for_selector("h2")
    z = g_stand()
    check("75 %" in page.locator("main h2").inner_text() and z["ph"] == 2 and z["best"]["2"] == 75,
          f"Gespräche Phase 2: 75 % beim ersten Mal, Phase 3 bleibt zu {z}")
    g_phase(g1["id"], 2)
    for t in g1_meine:
        g_luecken(t)
    page.wait_for_selector("h2")
    check((g_stand() or {}).get("ph") == 3, "Gespräche: 100 % in Phase 2 öffnet Phase 3")

    # Freigabe: vor Phase 3 ist das zweite Gespräch zu, danach offen
    page.goto(base + f"#/gespraeche/staat?g={g2['id']}")
    check(page.locator("text=Trotzdem öffnen").count() == 1 and page.locator(".card.zu").count() == 4,
          "Gespräche: das nächste Gespräch ist noch zu, mit Link „Trotzdem öffnen“")

    # Phase 3: Auswendig, schreiben und mit den akzeptierten Antworten vergleichen
    g_phase(g1["id"], 3)
    page.wait_for_selector("textarea")
    check(page.locator(".task").first.inner_text().strip() == g1_meine[0]["es"],
          "Gespräche Phase 3: nur die spanische Absicht steht da")
    check(page.locator(".bubble.p .es.veil").count() == 1,
          "Gespräche Phase 3: die Übersetzung des Partners ist verdeckt da")
    for t in g1_meine:
        g_schreiben(t)
    page.wait_for_selector("h2")
    check((g_stand() or {}).get("ph") == 4, "Gespräche: Phase 3 bestanden öffnet Phase 4")
    page.goto(base + f"#/gespraeche/staat?g={g2['id']}")
    check(page.locator("text=Trotzdem öffnen").count() == 0
          and page.locator("a.btn", has_text="Üben").count() >= 1 and page.locator(".card.zu").count() == 3,
          "Gespräche: nach Phase 3 ist das nächste Gespräch frei (nur seine Phasen 2-4 sind noch zu)")

    # Phase 4: Uhr, Modell, Selbsteinschätzung – unter 80 % geht es zurück in Phase 3
    g_phase(g1["id"], 4)
    page.wait_for_selector(".uhr")
    check(page.locator(".task").count() == 0 and page.locator(".cue.es").count() == 0,
          "Gespräche Phase 4: kein Spanisch, auch nicht beim Partner, und keine Hilfe")
    g_laut(ok=False)
    for _ in g1_meine[1:]:
        g_laut()
    g_laut()
    page.wait_for_selector("h2")
    z = g_stand()
    check(z["ph"] == 3 and z["wdh"] == 0 and not z["due"],
          f"Gespräche: unter 80 % in Phase 4 geht es zurück in Phase 3 {z}")

    # Wieder hoch: Phase 3, dann Phase 4 bestehen -> Wiederholung morgen
    g_phase(g1["id"], 3)
    for t in g1_meine:
        g_schreiben(t)
    page.wait_for_selector("h2")
    g_phase(g1["id"], 4)
    for _ in g1_meine:
        g_laut()
    page.wait_for_selector("h2")
    z = g_stand()
    morgen = page.evaluate("() => { const d = new Date(); d.setDate(d.getDate() + 1); return d.toISOString().slice(0, 10); }")
    check(z["wdh"] == 1 and z["due"] == morgen and not z["sitzt"],
          f"Gespräche: Phase 4 bestanden -> Wiederholung am nächsten Tag {z}")

    # Wiederholung mit vorgestelltem Datum: das Gespräch steht wieder oben
    page.evaluate("""() => { const k = 'deutschb1:gespraeche', P = JSON.parse(localStorage[k]);
        const d = new Date(); d.setDate(d.getDate() - 1);
        P.g['staat-g1'].due = d.toISOString().slice(0, 10); localStorage[k] = JSON.stringify(P); }""")
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")
    check(page.locator(".card.c-geschichte .btn.primary", has_text=g1["titel"]).count() == 1
          and "1 Wiederholung" in page.locator(".card.c-geschichte .muted.small").first.inner_text(),
          "Gespräche: fällige Wiederholung steht in der Tageskarte")
    page.goto(base + "#/")
    page.wait_for_selector("#schritt-gespraeche")
    check(page.locator("#schritt-gespraeche a.btn.primary").count() == 1,
          "Gespräche: der Tagesschritt steht auf der Heute-Seite")

    # Mitten in der Runde aufhören: Stelle gemerkt, danach weiter
    g_phase(g1["id"], 4)
    page.wait_for_selector(".uhr")
    g_laut()
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")
    pos = page.evaluate(f"() => JSON.parse({g_key}).g['staat-g1'].pos")
    check(pos and pos["ph"] == 4 and len(pos["rest"]) == len(g1_meine) - 1,
          f"Gespräche: beim Verlassen wird die Stelle gemerkt {pos}")
    page.goto(base + f"#/gespraeche/staat?g={g1['id']}")
    check(page.locator("a.btn", has_text="▶ Weiter").count() == 1, "Gespräche: das Gespräch bietet „Weiter“ an")
    g_phase(g1["id"], 4)
    page.wait_for_selector(".uhr")
    check("Noch 3 von 4" in page.locator("main .muted.small").nth(1).inner_text(),
          "Gespräche: die Runde läuft an der gemerkten Stelle weiter")
    for _ in range(len(g1_meine) - 1):
        g_laut()
    page.wait_for_selector("h2")

    # Schwache Sätze: ein verpatzter Satz bleibt in der eigenen Liste, bis er wieder sitzt
    g_phase(g1["id"], 3)
    g_schreiben(g1_meine[0])
    g_schreiben(g1_meine[1], richtig=False)
    for t in g1_meine[2:]:
        g_schreiben(t)
    g_schreiben(g1_meine[1])
    page.wait_for_selector("h2")
    check(page.evaluate(f"() => Object.keys(JSON.parse({g_key}).s)") == [g1_meine[1]["id"]],
          "Gespräche: der verpatzte Satz steht unter den schwachen Sätzen")
    page.goto(base + "#/gespraeche/staat")
    page.wait_for_selector(".grid")
    schwach = page.locator("a.btn", has_text="Nur meine schwachen Sätze")
    check(schwach.count() == 1, "Gespräche: Knopf „Nur meine schwachen Sätze“ im Thema")
    schwach.click()
    page.wait_for_selector("textarea")
    check(page.locator(".bubble.p").count() == 1, "Gespräche: Runde nur mit den schwachen Sätzen")

    # Ein geänderter Text löscht den Fortschritt nicht: veraltete Satz-IDs werden nur übergangen
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")
    page.evaluate("""() => { const k = 'deutschb1:gespraeche', P = JSON.parse(localStorage[k]);
        P.g['staat-g1'].pos = { ph: 3, rest: ['staat-g1-t99', 'staat-g1-t02'] };
        P.s['staat-g1-t99'] = 2; localStorage[k] = JSON.stringify(P); }""")
    page.goto(base + f"#/gespraeche/staat?g={g1['id']}&ph=3")
    page.wait_for_selector("textarea")
    z = g_stand()
    check("Noch 1 von 1" in page.locator("main .muted.small").nth(1).inner_text()
          and z["ph"] == 4 and z["best"]["3"] == 100,
          f"Gespräche: ein geänderter Text löscht den Fortschritt nicht {z}")
    page.goto(base + "#/gespraeche/staat?schwach=1")
    page.wait_for_selector("textarea")
    check(page.locator(".task").first.inner_text().strip() == g1_meine[1]["es"],
          "Gespräche: eine veraltete ID stört die schwachen Sätze nicht")

    # Nach der letzten Wiederholung (30 Tage) sitzt das Gespräch
    page.goto(base + "#/gespraeche")   # erst die offene Runde verlassen, dann den Stand setzen
    page.wait_for_selector("text=Heute dran")
    page.evaluate("""() => { const k = 'deutschb1:gespraeche', P = JSON.parse(localStorage[k]), z = P.g['staat-g1'];
        z.ph = 4; z.wdh = 5; z.pos = null;
        const d = new Date(); d.setDate(d.getDate() - 1); z.due = d.toISOString().slice(0, 10);
        localStorage[k] = JSON.stringify(P); }""")
    g_phase(g1["id"], 4)
    for _ in g1_meine:
        g_laut()
    page.wait_for_selector("h2")
    z = g_stand()
    check(z["sitzt"] and not z["due"] and page.locator("text=Sitzt").count() >= 1,
          f"Gespräche: nach der letzten Wiederholung steht „Sitzt“ {z}")
    page.goto(base + "#/gespraeche/staat")
    page.wait_for_selector(".grid")
    check(page.locator(".card .emo", has_text="🏆").count() == 1, "Gespräche: das Thema zeigt das Gespräch als „sitzt“")

    # „Heute im echten Leben“: ein Ausdruck wird abgehakt und kommt nicht wieder
    page.goto(base + "#/gespraeche")
    page.wait_for_selector(".echt")
    check(page.locator(".echt li").count() == 3, "Gespräche: drei Ausdrücke für den echten Alltag")
    erster = page.locator(".echt li b").first.inner_text()
    page.locator(".echt input[type=checkbox]").first.click()   # nicht .check(): die Liste wird neu gezeichnet
    page.wait_for_timeout(300)
    getan = page.evaluate(f"() => JSON.parse({g_key}).getan")
    check(len(getan) == 1 and page.locator(".echt li b").first.inner_text() != erster,
          f"Gespräche: „Gesagt“ merkt sich den Ausdruck {getan}")

    # Export, Löschen und Import nehmen den Bereich mit
    check(page.evaluate("""async () => {
      const st = await import('./js/store.js'), k = 'deutschb1:gespraeche';
      const vorher = localStorage[k], datei = st.exportJSON();
      st.resetAll(); const leer = localStorage[k] === undefined;
      st.importJSON(datei, 'ersetzen');
      const n = JSON.parse(localStorage[k]), v = JSON.parse(vorher);
      return leer && n.g['staat-g1'].wdh === v.g['staat-g1'].wdh && n.getan.length === v.getan.length;
    }"""), "Gespräche: Export, Löschen und Import")

    # ---------- Korrigierte Fehler: Reihenfolge, Wiederholung, unterbrochene Runde ----------
    def g_setzen(g, tage=None, letzte=""):
        page.evaluate("""(s) => { localStorage['deutschb1:gespraeche'] = JSON.stringify(
            { g: s.g, s: {}, tage: s.tage || {}, echt: null, getan: [], sek: 8, letzte: s.letzte }); }""",
                      {"g": g, "tage": tage or {}, "letzte": letzte})

    def tag(n):
        return page.evaluate(f"() => {{ const d = new Date(); d.setDate(d.getDate() + ({n})); return d.toISOString().slice(0, 10); }}")

    morgen, gestern, vorgestern = tag(1), tag(-1), tag(-2)
    def durch(due, wdh=1, sitzt=False, ph=4):
        return {"ph": ph, "best": {"1": 100, "2": 100, "3": 100, "4": 100}, "wdh": wdh,
                "due": due, "sitzt": sitzt, "frei": False, "pos": None}

    # 1. Eine Wiederholung in der Zukunft steht nicht unter „Heute dran“ und blockiert nichts
    g_setzen({"staat-g1": durch(morgen)})
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")
    ziel = page.locator(".card.c-geschichte a.btn.primary").first
    check(ziel.count() == 1 and "g=staat-g2" in ziel.get_attribute("href"),
          "Gespräche: eine Wiederholung in der Zukunft verdeckt das nächste Gespräch nicht")
    # … und das zuletzt geübte Thema kommt zuerst
    g_setzen({"staat-g1": durch(morgen)}, letzte="politik-g1")
    page.goto(base + "#/gespraeche/staat")
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")
    check("g=politik-g1" in page.locator(".card.c-geschichte a.btn.primary").first.get_attribute("href"),
          "Gespräche: zuerst das nächste Gespräch des zuletzt geübten Themas")

    # 2. Die Tageskarte verweist auf die älteste fällige Wiederholung
    g_setzen({"staat-g1": durch(vorgestern), "politik-g1": durch(gestern)})
    page.goto(base + "#/")
    page.wait_for_selector("#schritt-gespraeche")
    karte = page.locator("#schritt-gespraeche a.btn.primary")
    check("g=staat-g1" in karte.get_attribute("href") and karte.inner_text().startswith("🔁"),
          "Gespräche: der Tagesschritt führt zur ältesten fälligen Wiederholung")

    # 3. Freiwilliges Üben der Phase 4 verschiebt die Wiederholung nicht
    g_setzen({"staat-g1": durch(morgen)})
    g_phase(g1["id"], 4)
    page.wait_for_selector(".uhr")
    for _ in g1_meine:
        g_laut()
    page.wait_for_selector("h2")
    z = g_stand()
    check(z["wdh"] == 1 and z["due"] == morgen and not z["sitzt"],
          f"Gespräche: freiwilliges Üben zählt nicht als Wiederholung {z}")
    # … und ein schlechter freiwilliger Durchgang wirft nicht in Phase 3 zurück
    g_phase(g1["id"], 4)
    page.wait_for_selector(".uhr")
    for _ in g1_meine:
        g_laut(ok=False)
    for _ in g1_meine:
        g_laut()
    page.wait_for_selector("h2")
    z = g_stand()
    check(z["ph"] == 4 and z["wdh"] == 1 and z["due"] == morgen,
          f"Gespräche: ein schlechter freiwilliger Durchgang ändert die Phase nicht {z}")

    # 4. Widersprüchliche Stände werden beim Lesen geradegezogen (sitzt gewinnt)
    g_setzen({"staat-g1": durch(gestern, wdh=3, sitzt=True, ph=3)})
    page.goto(base + f"#/gespraeche/staat?g={g1['id']}")
    page.wait_for_selector(".grid")
    check(page.locator("text=🏆 Sitzt").count() >= 1 and page.locator("text=Nächste Wiederholung").count() == 0,
          "Gespräche: „sitzt“ und Phase 3 gleichzeitig wird beim Lesen korrigiert")

    # 5. Eine unterbrochene Runde merkt sich auch, was beim ersten Mal falsch war
    g_setzen({"staat-g1": {"ph": 3, "best": {"1": 100, "2": 100}, "wdh": 0, "due": "", "sitzt": False, "frei": False, "pos": None}})
    g_phase(g1["id"], 3)
    for t in g1_meine[:2]:
        g_schreiben(t, richtig=False)
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")
    pos = page.evaluate(f"() => JSON.parse({g_key}).g['staat-g1'].pos")
    check(pos and sorted(pos["gesehen"]) == sorted(x["id"] for x in g1_meine[:2]) and pos["ersteOk"] == [],
          f"Gespräche: die Stelle merkt sich auch die Fehler des ersten Versuchs {pos}")
    g_phase(g1["id"], 3)
    for t in g1_meine[2:] + g1_meine[:2]:
        g_schreiben(t)
    page.wait_for_selector("h2")
    quote = page.locator("main h2").inner_text()
    check("50 %" in quote, f"Gespräche: nach dem Fortsetzen stimmt die Quote des ersten Versuchs ({quote})")

    # 6. Die Runde „schwache Sätze“ speichert keinen eigenen Stand, zählt aber den Tag
    g_setzen({"staat-g1": durch(morgen)})
    page.evaluate(f"""() => {{ const P = JSON.parse({g_key}); P.s = {{ '{g1_meine[0]["id"]}': 2 }}; {g_key} = JSON.stringify(P); }}""")
    page.goto(base + "#/gespraeche/staat?schwach=1")
    page.wait_for_selector("textarea")
    g_schreiben(g1_meine[0])
    page.wait_for_selector("h2")
    P = page.evaluate(f"() => JSON.parse({g_key})")
    check(not [k for k in P["g"] if k.endswith("-schwach")] and P["tage"],
          f"Gespräche: die Runde „schwache Sätze“ hinterlässt keinen falschen Stand {list(P['g'])}")
    # Alte Stände dieser Art verschwinden beim Lesen und beim Import
    page.evaluate(f"""() => {{ const P = JSON.parse({g_key}); P.g['staat-schwach'] = {{ ph: 2 }}; {g_key} = JSON.stringify(P); }}""")
    page.goto(base + "#/gespraeche")
    page.wait_for_selector("text=Heute dran")
    check(page.evaluate(f"() => Object.keys(JSON.parse({g_key}).g).filter(k => k.endsWith('-schwach')).length") == 0,
          "Gespräche: alte Stände der schwachen Sätze werden aufgeräumt")

    # Die Einstellung „Spanisch“ gilt auch in Themen und Gesprächen
    page.evaluate("""async () => { const st = await import('./js/store.js'); st.S.settings.spanisch = 0; st.save(); }""")
    page.goto(base + f"#/gespraeche/staat?g={g1['id']}")
    page.wait_for_selector(".grid")
    verdeckt = page.locator("main .cue.es").first
    check("veil" in (verdeckt.get_attribute("class") or ""), "Gespräche: mit „Spanisch: Keine“ sind die Übersetzungen verdeckt")
    verdeckt.click()
    check("veil" not in (verdeckt.get_attribute("class") or ""), "Gespräche: ein Tipp deckt sie auf")
    page.goto(base + "#/themen/staat")
    page.wait_for_selector("table.t")
    check(page.locator("table.t .es.veil").count() >= 1, "Themen: mit „Spanisch: Keine“ sind die Übersetzungen verdeckt")
    page.evaluate("""async () => { const st = await import('./js/store.js'); st.S.settings.spanisch = 2; st.save(); }""")

    # Ohne deutsche Stimme läuft alles als Text
    page.evaluate("sessionStorage.setItem('test-stimme', 'keine')")
    page.evaluate("localStorage.removeItem('deutschb1:gespraeche')")
    g_phase(g1["id"], 1)
    page.reload()
    page.wait_for_selector(".chat")
    check(page.locator(".chat .bubble.p").count() == len([x for x in g1["turns"] if x["wer"] == "p"])
          and page.locator("button", has_text="Ganzes Gespräch").count() == 0,
          "Gespräche: ohne deutsche Stimme bleibt der Text lesbar")
    page.get_by_role("button", name="Gelesen – weiter zu den Lücken", exact=True).click()
    page.wait_for_selector("h2")
    g_phase(g1["id"], 2)
    g_luecken(g1_meine[0])
    check(page.locator(".luecke-eingabe").count() >= 1, "Gespräche: Lücken funktionieren auch ohne Stimme")
    page.evaluate("sessionStorage.removeItem('test-stimme')")
    page.goto(base + "#/")
    page.reload()
    page.wait_for_selector("main")

    # Themen: tägliche Runde mit 10 Aufgaben; Einbürgerungstest: unterbrechen und fortsetzen; Export, Löschen, Import
    page.goto(base + "#/themen?heute=1")
    for _ in range(10):
        page.wait_for_selector(".ex")
        if page.locator("button", has_text="Zeigen").count():
            page.locator("button", has_text="Zeigen").click()
            page.locator("button", has_text="Gewusst").click()
        else:
            page.locator(".ebt-opts button").first.click()
            page.get_by_role("button", name="Weiter →", exact=True).click()
    page.wait_for_selector(".card.result")
    check(page.evaluate("Object.values(JSON.parse(localStorage['deutschb1:themen']).tage)[0]") == 10, "Themen: tägliche Runde zählt 10 Aufgaben")
    page.goto(base + "#/einbuergerung?m=test")
    for _ in range(3):
        page.locator(".ebt-opts button").first.click()
        page.get_by_role("button", name="Weiter →", exact=True).click()
    page.goto(base + "#/themen")
    page.wait_for_selector("text=Tägliche Runde")
    page.goto(base + "#/einbuergerung?m=weiter")
    page.wait_for_selector(".ebt-opts button")
    check("4/33" in page.locator(".sess-head").inner_text(), "Einbürgerungstest: Probetest lässt sich fortsetzen")
    page.once("dialog", lambda d: d.accept())
    page.locator("button", has_text="Abgeben").click()
    page.wait_for_selector(".card.result")
    check(page.locator(".ebt-item").count() == 33 and page.evaluate("!JSON.parse(localStorage['deutschb1:ebt']).lauf"),
          "Einbürgerungstest: Auswertung mit 33 Fragen")
    check(page.evaluate("""async () => {
      const st = await import('./js/store.js'), lies = () => ['themen', 'ebt'].map(k => localStorage['deutschb1:' + k]);
      const vorher = lies(), datei = st.exportJSON();
      st.resetAll(); const leer = lies().every(x => x === undefined);
      st.importJSON(datei, 'ersetzen');
      return leer && JSON.stringify(lies().map(JSON.parse)) === JSON.stringify(vorher.map(JSON.parse));
    }"""), "Themen und Einbürgerungstest: Export, Löschen und Import")
    # ---------- Artikel: der, die, das ----------
    ART = json.loads((ROOT / "data" / "artikel.json").read_text(encoding="utf-8"))
    WORT = {w["id"]: {**w, "g": g} for g in ART["gruppen"] for w in g["woerter"]}
    AKK = {"der": "den", "die": "die", "das": "das"}

    def art_stand():
        return page.evaluate("JSON.parse(localStorage['deutschb1:artikel'] || '{}')")

    def art_antwort(richtig=True):
        """Eine Aufgabe beantworten; gibt (Wort-ID, Typ) zurück."""
        ex = page.locator(".ex")
        ex.wait_for()
        wid, typ = ex.get_attribute("data-wort"), ex.get_attribute("data-typ")
        w = WORT[wid]
        if typ == "schreiben":
            page.locator(".art-eingabe").fill(f"{w['art'] if richtig else 'xx'} {w['de'].lower()}")
            page.keyboard.press("Enter")
        elif typ == "finde":
            b = page.locator(f".ebt-opts button[data-id='{wid}']")
            (b if richtig else page.locator(f".ebt-opts button:not([data-id='{wid}'])").first).click()
        else:
            i = ("der", "die", "das").index(w["art"])
            page.locator(".art-drei button").nth(i if richtig else (i + 1) % 3).click()
        page.wait_for_selector(".verdict")
        return wid, typ

    def art_weiter():
        page.get_by_role("button", name="Weiter →", exact=True).click()

    page.goto(base + "#/artikel")
    page.wait_for_selector(".grid .card")
    check(page.locator(".grid .card").count() == len(ART["gruppen"]), "Artikel: Übersicht mit allen Gruppen")
    page.goto(base + "#/artikel/regeln")
    page.wait_for_selector(".art-regel")
    check(page.locator(".art-regel").count() == len(ART["regeln"]), "Artikel: alle Regeln stehen auf der Regelseite")

    # Runde: ein falsches Wort kommt drei Aufgaben später wieder, bis es stimmt
    page.goto(base + "#/artikel/kueche?ueben=1")
    falsch, _ = art_antwort(False)
    check("bad" in page.locator(".verdict").get_attribute("class"), "Artikel: falscher Artikel wird als falsch gewertet")
    art_weiter()
    folge = []
    for _ in range(20):
        folge.append(art_antwort()[0])
        art_weiter()
    page.wait_for_selector(".card.result")
    check(folge[3] == falsch and "19 von 20" in page.locator(".card.result h2").inner_text(),
          "Artikel: das falsche Wort kommt in derselben Runde wieder")
    st_art = art_stand()
    check(len(st_art["b"]) == 20 and st_art["b"][falsch][3] > 0 and sum(st_art["tage"].values()) == 21,
          "Artikel: Stand, schwaches Wort und Tageszähler gespeichert")

    # Sichere Wörter: alle Aufgabentypen kommen vor und nehmen die richtige Lösung an
    kueche = [w for w in WORT if w.startswith("kueche-")]
    typen, abgelehnt = set(), []
    for _ in range(4):
        page.evaluate("""ids => localStorage.setItem('deutschb1:artikel',
          JSON.stringify({ b: Object.fromEntries(ids.map(i => [i, [3, '2020-01-01', '2020-01-01', 0]])), tage: {} }))""", kueche)
        page.goto(base + "#/artikel")
        page.wait_for_selector("h1")
        page.goto(base + "#/artikel/kueche?ueben=1")
        for _ in range(20):
            wid, typ = art_antwort()
            typen.add(typ)
            if "ok" not in page.locator(".verdict").get_attribute("class"):
                abgelehnt.append((wid, typ))
            art_weiter()
    check(typen == {"wahl", "satz", "finde", "schreiben"} and not abgelehnt, f"Artikel: vier Aufgabentypen {sorted(typen)} {abgelehnt}")

    # Dasselbe Wort am selben Tag noch einmal: die Fälligkeit rückt nicht weiter
    page.goto(base + "#/artikel")
    vorher = art_stand()["b"]
    page.goto(base + "#/artikel/kueche?ueben=1&modus=schreiben")
    wdh = None
    for _ in range(20):
        wid, typ = art_antwort()
        wdh = wid if vorher[wid][1] > "2020-01-01" and vorher[wid][0] == 4 else wdh
        art_weiter()
    check(wdh and art_stand()["b"][wdh][:2] == vorher[wdh][:2], "Artikel: Üben vor der Zeit verschiebt die Wiederholung nicht")

    page.goto(base + "#/artikel/doppelt?ueben=1&modus=blitz")
    page.wait_for_selector(".art-drei")
    check(page.locator(".ex .cue.es:not(.veil)").count() == 1, "Artikel: bei zwei Bedeutungen steht Spanisch offen da")
    page.locator(".art-drei button").first.click()
    page.goto(base + "#/artikel")
    page.wait_for_selector(".grid .card")
    check(page.evaluate("""async () => {
      const st = await import('./js/store.js'), lies = () => localStorage['deutschb1:artikel'];
      const a = JSON.parse(lies()); a.blitz = 7; localStorage['deutschb1:artikel'] = JSON.stringify(a);
      const datei = st.exportJSON();
      st.importJSON(datei, 'zusammenfuehren');
      const gleich = JSON.stringify(JSON.parse(lies())) === JSON.stringify(a);
      localStorage.removeItem('deutschb1:artikel');
      st.importJSON(datei, 'zusammenfuehren');
      const neu = JSON.parse(lies());
      return gleich && neu.blitz === 7 && Object.keys(neu.b).length === Object.keys(a.b).length;
    }"""), "Artikel: Export und Import (zusammenführen)")

    # ---------- Menü und Heute in vier Bildschirmbreiten ----------
    SEITEN = ("#/", "#/uebungen", "#/mehr", "#/gespraeche", "#/geschichte", "#/themen", "#/kasus", "#/artikel",
              "#/einbuergerung", "#/nachschlagen", "#/fortschritt", "#/einstellungen")
    for breite in (360, 768, 1024, 1280):
        page.set_viewport_size({"width": breite, "height": 820})
        for ziel in SEITEN:
            page.goto(base + ziel)
            page.wait_for_timeout(250)
            masse = page.evaluate("""() => {
              const n = document.getElementById('nav'), letzte = [...document.querySelectorAll('main .btn, main .card')].at(-1);
              const r = letzte && letzte.getBoundingClientRect(), nr = n.getBoundingClientRect();
              return { seite: document.documentElement.scrollWidth, fenster: window.innerWidth,
                       nav: n.scrollWidth, navSicht: n.clientWidth, unten: nr.top,
                       letzteUnten: r ? r.bottom : 0, hoehe: document.documentElement.scrollHeight,
                       fest: getComputedStyle(n).position === 'fixed' };
            }""")
            check(masse["seite"] <= masse["fenster"], f"{ziel} bei {breite} px: kein horizontales Scrollen ({masse['seite']})")
            check(masse["nav"] <= masse["navSicht"] + 1, f"{ziel} bei {breite} px: das Menü passt ohne Scrollen ({masse['nav']}/{masse['navSicht']})")
            # Feste Leiste unten: der letzte Knopf muss darüber noch erreichbar sein
            if masse["fest"]:
                check(masse["hoehe"] - masse["letzteUnten"] > 20,
                      f"{ziel} bei {breite} px: die untere Leiste verdeckt den letzten Knopf nicht")
    page.set_viewport_size({"width": 360, "height": 740})

    # Heute führt durch die Schritte: erst Gespräche, dann Themen, am Ende „Für heute fertig“
    page.evaluate("localStorage.removeItem('deutschb1:themen')")
    g_setzen({"staat-g1": durch(gestern)})
    page.goto(base + "#/")
    page.wait_for_selector(".heute-kopf")
    start = page.locator(".heute-kopf a.btn.gross, .heute-kopf button.btn.gross").first
    check(start.count() == 1 and ("Heute starten" in start.inner_text() or "Weiter" in start.inner_text()),
          "Heute: ein großer Knopf führt in den ersten offenen Schritt")
    check(page.locator(".card.schritt").count() == 4 and page.locator(".card.schritt.fertig").count() >= 1,
          "Heute: vier Schritte mit eigenem Stand")
    page.locator("#schritt-gespraeche a.btn").first.click()
    page.wait_for_selector(".uhr, .task, textarea")
    check(page.locator("#nav").evaluate("n => getComputedStyle(n).display") == "none",
          "Heute: während einer Runde ist die Menüleiste ausgeblendet")
    for _ in g1_meine:
        g_laut()
    page.wait_for_selector("h2")
    zurueck = page.locator("a.btn.primary", has_text="Weiter mit Heute")
    check(zurueck.count() == 1, "Heute: nach der Runde führt der Hauptknopf zurück zu Heute")
    zurueck.click()
    page.wait_for_selector(".heute-kopf")
    check("1 von" in page.locator(".heute-kopf .muted.small").first.inner_text()
          or "2 von" in page.locator(".heute-kopf .muted.small").first.inner_text(),
          "Heute: der Tagesfortschritt zählt mit")
    page.locator("#schritt-themen a.btn").first.click()
    for _ in range(10):
        page.wait_for_selector(".ex")
        if page.locator("button", has_text="Zeigen").count():
            page.locator("button", has_text="Zeigen").click()
            page.locator("button", has_text="✅ Gewusst").click()
        else:
            page.locator(".ebt-opts button").first.click()
            page.locator("button", has_text="Weiter →").click()
    page.wait_for_selector(".card.result")
    check(page.locator("a.btn.primary", has_text="Weiter mit Heute").count() == 1,
          "Themen: die Runde aus Heute führt zurück zu Heute")
    page.goto(base + "#/")
    page.wait_for_selector(".heute-kopf")
    check(page.locator(".card.schritt.fertig").count() >= 3, "Heute: erledigte Schritte sind abgehakt")

    # Unbekannte Adresse: „Heute“ statt eines Fehlers
    page.goto(base + "#/gibtsnicht")
    page.wait_for_selector(".heute-kopf")
    check(page.locator("h1", has_text="Heute").count() == 1
          and page.locator("#nav a.on", has_text="Heute").count() == 1,
          "Unbekannte Adresse zeigt Heute, ohne Fehler")

    for ziel in ("#/artikel/regeln", "#/artikel/endungen", "#/artikel/doppelt", "#/artikel/kueche?ueben=1", "#/themen", "#/themen/staat", "#/themen/politik", "#/einbuergerung", "#/einbuergerung?m=test", "#/einbuergerung?m=katalog",
                 "#/gespraeche", "#/gespraeche/staat", "#/gespraeche/staat?g=staat-g1",
                 "#/gespraeche/staat?g=staat-g1&ph=1", "#/gespraeche/staat?g=staat-g1&ph=2"):
        page.goto(base + ziel)
        page.wait_for_timeout(300)
        b = page.evaluate("document.documentElement.scrollWidth")
        check(b <= 360, f"{ziel}: kein horizontales Scrollen bei 360 px ({b})")

    keys = page.evaluate("Object.keys(localStorage)")
    fremd = {"progress", "ana:settings"}
    check(all(k.startswith("deutschb1:") for k in keys if k not in fremd | {"deutschb2:progress"}) and fremd <= set(keys),
          f"Alle eigenen localStorage-Schlüssel mit Präfix deutschb1: {sorted(keys)}")

    # Offline: Server stoppen, neu laden
    srv.shutdown()
    srv.server_close()
    ctx.set_offline(True)
    page.goto(base + "#/")
    page.reload()
    page.wait_for_selector("text=Weiterlernen", timeout=8000)
    page.goto(base + "#/ueben?typ=satzbau")
    page.wait_for_selector(".bank button")
    page.goto(base + "#/nachschlagen/grammatik")
    page.wait_for_selector("details")
    page.goto(base + "#/kapitel/kap02?s=1")
    page.wait_for_selector(".para")
    page.goto(base + "#/artikel/kueche?ueben=1")
    page.wait_for_selector(".art-drei, .art-eingabe, .ebt-opts")
    check(True, "Offline (Server gestoppt): Start, Übung, Nachschlagen und Geschichte laden aus dem Cache")
    ctx.close()

check(not errors, f"Keine JavaScript-Fehler in der Konsole {errors[:5]}")
print("\nALLES OK" if not fails else f"\n{len(fails)} FEHLER")
sys.exit(1 if fails else 0)
