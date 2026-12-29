"""Prüft die Datenbank in /data: IDs, Verweise, Lösungslisten und Zählung (auch die Geschichte).

Aufruf (aus dem Projektordner):  python tools/validate.py
Ende mit Code 1, wenn Fehler gefunden wurden. Warnungen sind nur Hinweise.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
KONNEKTOREN = {
    "und", "oder", "aber", "denn", "sondern", "deshalb", "deswegen", "trotzdem", "außerdem", "dann",
    "danach", "weil", "dass", "ob", "wenn", "als", "obwohl", "damit", "um", "bevor", "nachdem", "da",
    "während", "sobald", "bis", "falls", "sonst", "zuerst", "also", "seitdem", "seit", "weder", "noch", "je", "desto",
}
errors, warnings = [], []
sys.stdout.reconfigure(encoding="utf-8")


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def bare(word):
    return re.sub(r"[.,;:!?]", "", word)


def unique(items, label):
    seen = set()
    for it in items:
        if it["id"] in seen:
            errors.append(f"{label}: doppelte ID {it['id']}")
        seen.add(it["id"])


index = load("index")
gram = load("grammatik")
gram_ids = {g["id"] for g in gram} | {"g-rektion"}
blocks = [b["id"] for b in index["bloecke"]]
count = {"saetze": 0, "satzbau": 0, "konnektor": 0, "luecke": 0, "revisar": 0}
all_s = []

def check_sentence(s, gram_known, cnt=None):
    """Prüft einen Satz und zählt seine Aufgaben (in cnt, Standard: count)."""
    cnt = count if cnt is None else cnt
    sid, n = s["id"], len(s["chunks"])
    cnt["saetze"] += 1
    cnt["revisar"] += bool(s.get("revisar"))
    if n > 10:
        errors.append(f"{sid}: mehr als 10 Satzteile")
    if len(set(s["chunks"])) != n:
        errors.append(f"{sid}: zwei gleiche Satzteile")
    if not s.get("es"):
        errors.append(f"{sid}: Übersetzung fehlt")
    for g in s.get("gram", []):
        if g not in gram_known:
            errors.append(f"{sid}: unbekannte Regel {g}")
    if "loesungen" in s:
        cnt["satzbau"] += 1
        want = sorted(str(i) for i in range(n))
        if s["loesungen"][0] != "".join(want):
            errors.append(f"{sid}: erste Lösung muss die Grundreihenfolge sein")
        if len(set(s["loesungen"])) != len(s["loesungen"]):
            errors.append(f"{sid}: doppelte Lösung")
        for sol in s["loesungen"]:
            if sorted(sol) != want:
                errors.append(f"{sid}: Lösung {sol} ist keine Permutation von {n} Teilen")
    if "konnektor" in s:
        cnt["konnektor"] += 1
        k = s["konnektor"]
        if not 0 <= k["i"] < n:
            errors.append(f"{sid}: konnektor.i außerhalb")
        else:
            word = s["chunks"][k["i"]].lower()
            if word not in KONNEKTOREN:
                warnings.append(f"{sid}: Satzteil {k['i']} („{word}“) ist kein bekannter Konnektor")
            if word in [f.lower() for f in k["falsch"]]:
                errors.append(f"{sid}: richtige Antwort steht unter den falschen")
        if len(k["falsch"]) != 3 or len(set(k["falsch"])) != 3:
            errors.append(f"{sid}: konnektor.falsch braucht 3 verschiedene Einträge")
        if not k.get("warum"):
            errors.append(f"{sid}: konnektor.warum fehlt")
    if "luecke" in s:
        cnt["luecke"] += 1
        lu = s["luecke"]
        if not 0 <= lu["i"] < n:
            errors.append(f"{sid}: luecke.i außerhalb")
        elif lu["wort"] not in [bare(w) for w in s["chunks"][lu["i"]].split(" ")]:
            errors.append(f"{sid}: Wort „{lu['wort']}“ steht nicht in Satzteil {lu['i']}")
        if "falsch" in lu and (len(lu["falsch"]) != 3 or len(set(f.lower() for f in lu["falsch"])) != 3
                               or lu["wort"].lower() in [f.lower() for f in lu["falsch"]]):
            errors.append(f"{sid}: luecke.falsch braucht 3 falsche Einträge")
        if not (lu.get("lemma") or lu.get("hinweis")):
            errors.append(f"{sid}: luecke braucht lemma oder hinweis")


for b in blocks:
    for s in load(f"saetze-{b}"):
        all_s.append(s)
        check_sentence(s, gram_ids)
unique(all_s, "saetze")

wort = load("wortschatz")
unique(wort, "wortschatz")
for w in wort:
    if w["block"] not in blocks:
        errors.append(f"{w['id']}: unbekannter Block {w['block']}")
    for f in ("de", "es", "abt", "bsp"):
        if not w.get(f):
            errors.append(f"{w['id']}: Feld {f} fehlt")
    count["revisar"] += bool(w.get("revisar"))

rede = load("redemittel")
unique(rede, "redemittel")
funktionen = {f["id"] for f in index["funktionen"]}
for r in rede:
    if r["f"] not in funktionen:
        errors.append(f"{r['id']}: unbekannte Funktion {r['f']}")
    count["revisar"] += bool(r.get("revisar"))

anrufe = load("anrufe")
unique(anrufe, "anrufe")
zuege = 0
for a in anrufe:
    if a["block"] not in blocks:
        errors.append(f"{a['id']}: unbekannter Block")
    prev = None
    for i, t in enumerate(a["turns"]):
        if t["wer"] == prev:
            errors.append(f"{a['id']}: Zug {i} – zweimal hintereinander {t['wer']}")
        prev = t["wer"]
        if t["wer"] == "ich":
            zuege += 1
            count["revisar"] += bool(t.get("revisar"))
            if not t.get("aufgabe") or not t.get("modelle"):
                errors.append(f"{a['id']}: Zug {i} unvollständig")
        elif not t.get("de"):
            errors.append(f"{a['id']}: Zug {i} ohne Text")

unique(gram, "grammatik")
used = {g for s in all_s for g in s.get("gram", [])} | {"g-rektion"}
for g in gram:
    if g["id"] not in used:
        warnings.append(f"{g['id']}: keine Sätze zu dieser Regel")

# ---------- Geschichte ----------
def words(text):
    return [w for w in text.split() if re.search(r"\w", w)]


norm = lambda x: re.sub(r"\s+", " ", x).strip()
story = index.get("geschichte")
story_lines = []
if story:
    metas = story["kapitel"]
    if [m["nr"] for m in metas] != list(range(1, len(metas) + 1)):
        errors.append("index.geschichte: Kapitel nicht fortlaufend nummeriert")
    bereit = [m for m in metas if m.get("bereit")]
    if [m["nr"] for m in bereit] != list(range(1, len(bereit) + 1)):
        errors.append("index.geschichte: fertige Kapitel müssen lückenlos ab Kapitel 1 kommen")
    if not 0 < story.get("schwelle", 0) <= 1:
        errors.append("index.geschichte: schwelle fehlt oder ist ungültig")
    earlier = set()          # Regeln früherer Kapitel
    seen_ids = {s["id"] for s in all_s}
    seen_rules = set(gram_ids)
    total_words = 0
    story_es = {}            # spanische Vorgabe → Satz-ID, über alle Kapitel eindeutig
    for meta in bereit:
        path = DATA / f"geschichte-{meta['id']}.json"
        if not path.exists():
            errors.append(f"{meta['id']}: Datei {path.name} fehlt")
            continue
        k = json.loads(path.read_text(encoding="utf-8"))
        kid = k["id"]
        for f in ("id", "nr", "titel"):
            if k[f] != meta[f]:
                errors.append(f"{kid}: Feld {f} passt nicht zu index.json")
        own = {r["id"] for r in k["regeln"]}
        if k["neu"] != [r["id"] for r in k["regeln"]]:
            errors.append(f"{kid}: neu muss die Regeln des Kapitels auflisten")
        for r in k["regeln"]:
            if r["id"] in seen_rules:
                errors.append(f"{kid}: Regel-ID {r['id']} doppelt")
            seen_rules.add(r["id"])
            if r.get("kap") != kid:
                errors.append(f"{kid}: Regel {r['id']} ohne passendes Feld kap")
            for f in ("titel", "muster", "erklaerung_es"):
                if not r.get(f):
                    errors.append(f"{kid}: Regel {r['id']}: Feld {f} fehlt")
            if len(r.get("beispiele", [])) < 3 or len(r.get("fehler", [])) < 2:
                errors.append(f"{kid}: Regel {r['id']} braucht ≥ 3 Beispiele und ≥ 2 typische Fehler")
        allowed_review = gram_ids | earlier
        for g in k["wiederholung"]:
            if g not in allowed_review:
                errors.append(f"{kid}: Wiederholung {g} ist keine Regel aus früheren Kapiteln oder der Grammatik")
        known = allowed_review | own
        cnt = {"saetze": 0, "satzbau": 0, "konnektor": 0, "luecke": 0, "revisar": 0}

        if not 3 <= len(k["szenen"]) <= 4:
            errors.append(f"{kid}: {len(k['szenen'])} Szenen (erwartet 3–4)")
        text = ""
        kw = 0
        sents = []
        for si, sz in enumerate(k["szenen"], 1):
            for pa in sz["absaetze"]:
                if not pa.get("de") or not pa.get("es"):
                    errors.append(f"{kid} Szene {si}: Absatz ohne de oder es")
            wc = sum(len(words(pa["de"])) for pa in sz["absaetze"])
            kw += wc
            text += " " + " ".join(pa["de"] for pa in sz["absaetze"])
            if not 150 <= wc <= 250:
                errors.append(f"{kid} Szene {si}: {wc} Wörter (erwartet 150–250)")
            if not 5 <= len(sz["saetze"]) <= 8:
                errors.append(f"{kid} Szene {si}: {len(sz['saetze'])} Übungen (erwartet 5–8)")
            sents += sz["saetze"]
        if k.get("pruefung"):
            # Abschlussprüfung: größer, und jede Regel der Geschichte kommt mindestens einmal vor
            # 20–30, plus nachträglich angehängte Wiederholung (IDs dürfen nicht verschoben werden)
            if not 20 <= len(k["abschluss"]) <= 32:
                errors.append(f"{kid}: Abschlussprüfung mit {len(k['abschluss'])} Übungen (erwartet 20–32)")
            for g in sorted(earlier | own):
                if not any(g in s["gram"] for s in k["abschluss"]):
                    errors.append(f"{kid}: Abschlussprüfung ohne Übung zu {g}")
        # 5–10, plus bis zu 6 nachträglich angehängte Übungen (IDs dürfen nicht verschoben werden)
        elif not 5 <= len(k["abschluss"]) <= 16:
            errors.append(f"{kid}: Abschluss mit {len(k['abschluss'])} Übungen (erwartet 5–16)")
        # Kapitel ohne eigene Regeln (reine Wiederholung) haben nur Wiederholung
        if k["nr"] > 1 and own and not ({s["neu"] for s in k["abschluss"]} == {True, False}):
            errors.append(f"{kid}: Abschluss braucht Neues und Wiederholung")
        if not own and any(s["neu"] for s in k["abschluss"] + [s for sz in k["szenen"] for s in sz["saetze"]]):
            errors.append(f"{kid}: Kapitel ohne eigene Regeln, aber Übungen als neu markiert")
        if not own and len(k["wiederholung"]) < 8:
            errors.append(f"{kid}: Wiederholungskapitel braucht eine breite Wiederholung (≥ 8 Regeln)")
        sents += k["abschluss"]
        total_words += kw
        if not 600 <= kw <= 800:
            errors.append(f"{kid}: {kw} Wörter (erwartet etwa 700)")

        es_seen = set()
        review_grams = set()
        for s in sents:
            check_sentence(s, known, cnt)
            sid = s["id"]
            if sid in seen_ids:
                errors.append(f"{kid}: doppelte Satz-ID {sid}")
            seen_ids.add(sid)
            if not sid.startswith(f"k{k['nr']:02d}-"):
                errors.append(f"{kid}: Satz-ID {sid} passt nicht zum Kapitel")
            if sum(("loesungen" in s, "konnektor" in s, "luecke" in s)) != 1:
                errors.append(f"{sid}: Sätze der Geschichte liefern genau eine Übung")
            if s["es"] in es_seen:
                errors.append(f"{sid}: Übersetzung im Kapitel doppelt")
            elif s["es"] in story_es:
                errors.append(f"{sid}: Übersetzung schon in {story_es[s['es']]} (muss in der Geschichte eindeutig sein)")
            es_seen.add(s["es"])
            story_es.setdefault(s["es"], sid)
            if not s.get("gram"):
                errors.append(f"{sid}: gram fehlt")
            if s.get("neu") is True:
                if not set(s["gram"]) & own:
                    errors.append(f"{sid}: als neu markiert, aber ohne Regel des Kapitels")
            elif s.get("neu") is False:
                if set(s["gram"]) & own:
                    errors.append(f"{sid}: Wiederholung mit einer neuen Regel des Kapitels")
                review_grams |= set(s["gram"])
            else:
                errors.append(f"{sid}: Feld neu fehlt")
        for g in set(k["wiederholung"]) - review_grams:
            warnings.append(f"{kid}: Wiederholung {g} kommt in keiner Übung vor")
        for g in own - {g for s in sents for g in s["gram"]}:
            errors.append(f"{kid}: neue Regel {g} ohne Übung")
        share = sum(s["neu"] for s in sents) / len(sents)
        if own and not 0.5 <= share <= 0.7:
            errors.append(f"{kid}: Anteil neuer Grammatik {share:.0%} (erwartet etwa 60 %)")

        for r in k["regeln"]:
            for b in r["beispiele"]:
                if norm(b).rstrip(".!?:") not in norm(text):
                    errors.append(f"{kid}: Beispiel der Regel {r['id']} steht nicht im Text: {b}")
        unique(k["wortschatz"], f"{kid} wortschatz")
        if not 10 <= len(k["wortschatz"]) <= 15:
            errors.append(f"{kid}: {len(k['wortschatz'])} Wörter im Wortschatz (erwartet 10–15)")
        for w in k["wortschatz"]:
            for f in ("de", "es", "bsp"):
                if not w.get(f):
                    errors.append(f"{kid} {w.get('id')}: Feld {f} fehlt")
        count["revisar"] += cnt["revisar"]
        earlier |= own
        story_lines.append(f"  Kap. {k['nr']} {k['titel']}: {len(k['szenen'])} Szenen, {kw} Wörter, {cnt['saetze']} Übungen "
                           f"(Satzbau {cnt['satzbau']}, Konnektor {cnt['konnektor']}, Lückentext {cnt['luecke']}), "
                           f"neu {share:.0%}, Wortschatz {len(k['wortschatz'])}")
    # im Schnitt 660–760 Wörter pro Kapitel (bei 12 Kapiteln etwa 8 000–9 000)
    lo, hi = 660 * len(metas), 760 * len(metas)
    if len(bereit) == len(metas) and not lo <= total_words <= hi:
        errors.append(f"Geschichte: {total_words} Wörter insgesamt (erwartet {lo}–{hi} bei {len(metas)} Kapiteln)")
    story_lines.insert(0, f"Geschichte: {len(bereit)} von {len(metas)} Kapiteln fertig, {total_words} Wörter")

# ---------- Kasus-Training ----------
kasus = load("kasus")
kas_lines = []
kas_gram = {r["id"] for r in kasus["regeln"]}
unique(kasus["regeln"], "kasus.regeln")
if kas_gram & gram_ids:
    errors.append(f"kasus: Regel-IDs doppelt mit grammatik.json: {kas_gram & gram_ids}")
stufen_nr = [st["nr"] for st in kasus["stufen"]]
if stufen_nr != list(range(1, len(stufen_nr) + 1)):
    errors.append("kasus: Stufen nicht fortlaufend nummeriert")
for r in kasus["regeln"]:
    for f in ("titel", "muster", "erklaerung_es", "beispiele", "fehler"):
        if not r.get(f):
            errors.append(f"kasus {r['id']}: Feld {f} fehlt")
    if r.get("stufe") not in stufen_nr:
        errors.append(f"kasus {r['id']}: unbekannte Stufe {r.get('stufe')}")
kas_all, kas_cues = [], {}
for st in kasus["stufen"]:
    if not st.get("bereit"):
        continue
    cnt = {"saetze": 0, "satzbau": 0, "konnektor": 0, "luecke": 0, "revisar": 0, "detektiv": 0}
    for f in ("ziel", "abschnitte", "tabellen", "faelle", "tricks", "fehler", "saetze"):
        if not st.get(f):
            errors.append(f"kasus Stufe {st['nr']}: Feld {f} fehlt")
    for t in st.get("tabellen", []):
        if t not in ("artikel", "ein", "pronomen"):
            errors.append(f"kasus Stufe {st['nr']}: unbekannte Tabelle {t}")
    for s in st.get("saetze", []):
        sid = s["id"]
        kas_all.append(s)
        if not re.fullmatch(rf"kas{st['nr']}-\d\d", sid):
            errors.append(f"{sid}: ID passt nicht zu Stufe {st['nr']}")
        check_sentence(s, kas_gram | gram_ids, cnt)
        if not s.get("gram"):
            errors.append(f"{sid}: gram fehlt")
        if s["es"] in kas_cues:
            errors.append(f"{sid}: gleiche Übersetzung wie {kas_cues[s['es']]} (die Tests finden Aufgaben daran)")
        kas_cues[s["es"]] = sid
        if sum(k in s for k in ("loesungen", "luecke", "konnektor", "detektiv")) != 1:
            errors.append(f"{sid}: genau ein Aufgabentyp pro Satz erwartet")
        tags = s.get("tags") or []
        if not tags or any(x.get("fall") not in ("N", "A", "D") or x.get("genus") not in ("m", "f", "n", "pl", None)
                           or x.get("wortart") not in ("best", "unbest", "kein", "poss", "pron") for x in tags):
            errors.append(f"{sid}: Etiketten (Fall, Genus, Wortart) fehlen oder sind ungültig")
        gap = s.get("detektiv") or s.get("luecke")
        if gap and tags and (len(tags) != 1 or tags[0]["wort"] != gap["wort"]
                             or ("fall" in gap and tags[0]["fall"] != gap["fall"])):
            errors.append(f"{sid}: Etikett passt nicht zum Lückenwort")
        if "detektiv" in s:
            cnt["detektiv"] += 1
            d = s["detektiv"]
            if not 0 <= d["i"] < len(s["chunks"]) or bare(s["chunks"][d["i"]].split(" ")[0]) != d["wort"]:
                errors.append(f"{sid}: Lückenwort „{d['wort']}“ steht nicht am Anfang von Satzteil {d['i']}")
            fl = [x.lower() for x in d["falsch"]]
            if len(fl) != 3 or len(set(fl)) != 3 or d["wort"].lower() in fl:
                errors.append(f"{sid}: detektiv.falsch braucht 3 verschiedene falsche Formen")
            if sorted([d["fall"]] + [f[0] for f in d["fallen"]]) != ["A", "D", "N"]:
                errors.append(f"{sid}: Schritt 1 braucht je eine Option für Nominativ, Akkusativ und Dativ")
            if not d.get("grund") or not all(f[1] for f in d["fallen"]):
                errors.append(f"{sid}: Begründung fehlt")
    if cnt["saetze"] < 25:
        errors.append(f"kasus Stufe {st['nr']}: nur {cnt['saetze']} Übungen (mindestens 25)")
    count["revisar"] += cnt["revisar"]
    kas_lines.append(f"  Stufe {st['nr']} {st['titel']}: {cnt['saetze']} Übungen (Detektiv {cnt['detektiv']}, "
                     f"Lückentext {cnt['luecke']}, Satzbau {cnt['satzbau']})")
unique(kas_all, "kasus")
used_kas = {g for s in kas_all for g in s["gram"]}
for g in kas_gram - used_kas:
    if any(r["id"] == g and r["stufe"] in [st["nr"] for st in kasus["stufen"] if st.get("bereit")] for r in kasus["regeln"]):
        errors.append(f"kasus: keine Übung zur Regel {g}")
kas_lines.insert(0, f"Kasus-Training: {sum(1 for st in kasus['stufen'] if st.get('bereit'))} von {len(kasus['stufen'])} Stufen fertig, "
                    f"{len(kas_all)} Übungen")

# Etiketten der Deklinationsaufgaben aus Üben und Geschichte (data/etiketten.json, erzeugt von tools/etiketten.py)
sys.path.insert(0, str(ROOT / "tools"))
import etiketten as etk  # noqa: E402

etik = load("etiketten")
lueck = {s["id"]: s for s in etk.saetze() if "luecke" in s}
if set(etik) != set(etk.ETIKETTEN):
    errors.append("etiketten.json passt nicht zu tools/etiketten.py – python tools/etiketten.py ausführen")
for sid, tags in etik.items():
    s = lueck.get(sid)
    if not s:
        errors.append(f"etiketten.json: {sid} ist kein Lückentext")
        continue
    if len(tags) != 1 or tags[0]["wort"] != s["luecke"]["wort"]:
        errors.append(f"etiketten.json {sid}: Etikett passt nicht zum Lückenwort „{s['luecke']['wort']}“")
    for x in tags:
        if x.get("fall") not in ("N", "A", "D", "G") or x.get("genus") not in ("m", "f", "n", "pl", None)                 or x.get("wortart") not in ("best", "unbest", "kein", "poss", "pron", "rel", "adj", "nomen"):
            errors.append(f"etiketten.json {sid}: ungültiges Etikett {x}")
for sid, s in lueck.items():
    if set(s.get("gram", [])) & etk.DEKL_REGELN and sid not in etik and sid not in etk.OHNE:
        errors.append(f"{sid}: Lückentext zur Deklination ohne Etikett (tools/etiketten.py: ETIKETTEN oder OHNE)")
# Satzbau: Rollen und weitere Reihenfolgen (data/satzbau.json, erzeugt von tools/satzbau.py)
import satzbau as sbt  # noqa: E402

sb_soll, sb_fehler = sbt.bauen()
errors.extend("satzbau: " + f for f in sb_fehler)
if not sb_fehler and load("satzbau") != sb_soll:
    errors.append("data/satzbau.json passt nicht zu tools/satzbau.py – python tools/satzbau.py ausführen")
kas_lines.append(f"Satzbau: {len(sb_soll)} Aufgaben mit Rollen, {sum(len(e.get('auch', [])) for e in sb_soll.values())} weitere und "
                 f"{sum(len(e.get('weniger', [])) for e in sb_soll.values())} weniger übliche und "
                 f"{sum(len(e.get('gesprochen', [])) for e in sb_soll.values())} nur gesprochen richtige Reihenfolgen")
kas_lines.append(f"Etiketten (Fall × Genus × Wortart): {len(etik)} Lückentexte aus Üben und Geschichte, "
                 f"{len(etk.OHNE)} ohne Deklination")

# ---------- Weitere Übungstypen (data/uebungen-<typ>.json, erzeugt von tools/gen_uebungen.py) ----------
import gen_uebungen as gue  # noqa: E402
from uebnorm import MODAL, norm, saetze as satzzahl  # noqa: E402

m_typen = re.search(r"NEUE_TYPEN = \[([^\]]*)\]", (ROOT / "js" / "content.js").read_text(encoding="utf-8"))
neue_typen = re.findall(r"'(\w+)'", m_typen.group(1)) if m_typen else []
ue_soll, ue_fehler = gue.bauen()
errors.extend("übungen: " + f for f in ue_fehler)
ue_zahl = {}
for t in neue_typen:
    if not (DATA / f"uebungen-{t}.json").exists():
        errors.append(f"data/uebungen-{t}.json fehlt (python tools/gen_uebungen.py {t})")
        continue
    items = load(f"uebungen-{t}")
    ue_zahl[t] = len(items)
    if not ue_fehler and items != ue_soll[t]:
        errors.append(f"data/uebungen-{t}.json passt nicht zu tools/uebungen/{t}.py – python tools/gen_uebungen.py {t} ausführen")
    for it in items:
        if t in ("umformen", "kurz"):
            akz = it["aceptadas"]
            if it["modelo"] not in akz:
                errors.append(f"{it['id']}: modelo steht nicht in aceptadas")
            if len(akz) < 3:
                errors.append(f"{it['id']}: weniger als 3 akzeptierte Antworten")
            if len({norm(a) for a in akz}) != len(akz) or any(not norm(a) or norm(norm(a)) != norm(a) for a in akz):
                errors.append(f"{it['id']}: akzeptierte Antworten bestehen die eigene Normalisierung nicht (leer, instabil oder doppelt)")
            if it.get("modo") == "ohne" and any(MODAL.search(a) for a in akz):
                errors.append(f"{it['id']}: akzeptierte Antwort mit Modalverb, obwohl „sin modal“")
            if it.get("modo") == "teilen" and any(satzzahl(a) != 2 for a in akz):
                errors.append(f"{it['id']}: akzeptierte Antwort nicht in zwei Sätze geteilt")
for path in DATA.glob("uebungen-*.json"):
    if path.stem.split("-", 1)[1] not in neue_typen:
        errors.append(f"{path.name}: Typ fehlt in NEUE_TYPEN (js/content.js)")
# Spanische Übersetzungen über alle Quellen: die neuen Typen prüft gue.bauen() (Fehler); ältere Doppelungen nur als Warnung
alle_es = {}
for s in all_s + kas_all + [x for k in [load(f"geschichte-{m['id']}") for m in index["geschichte"]["kapitel"] if m.get("bereit")]
                            for x in [y for sz in k["szenen"] for y in sz["saetze"]] + k["abschluss"]]:
    alle_es.setdefault(s["es"], []).append(s["id"])
for cue, ids in alle_es.items():
    if len(ids) > 1 and not all(i.startswith("k") and i[1:3].isdigit() for i in ids):
        warnings.append(f"gleiche Übersetzung in mehreren Quellen: {', '.join(ids)} („{cue}“)")
kas_lines.append("Weitere Übungstypen: " + (", ".join(f"{t} {n}" for t, n in ue_zahl.items()) or "keine"))

# ---------- Práctica extra der Geschichte (data/praxis.json, erzeugt von tools/gen_praxis.py) ----------
import gen_praxis as gpx  # noqa: E402

if not (DATA / "praxis.json").exists():
    errors.append("data/praxis.json fehlt (python tools/gen_praxis.py)")
else:
    praxis = load("praxis")
    errors.extend(gpx.pruefen(praxis))
    if not ue_fehler and praxis != gpx.auswahl():
        errors.append("data/praxis.json passt nicht zu den Übungen – python tools/gen_praxis.py ausführen")
    kas_lines.append("Práctica extra: " + ", ".join(f"{int(k[3:])}: {len(v)}" for k, v in praxis.items()))

# ---------- Themen-Pakete (data/themen.json, erzeugt von tools/themen.py) ----------
import themen as thm  # noqa: E402

if not (DATA / "themen.json").exists() or load("themen") != thm.bauen():
    errors.append("data/themen.json fehlt oder passt nicht zu tools/themen.py – python tools/themen.py ausführen")
thm_d = thm.bauen()
errors.extend(thm.pruefen(thm_d))
kas_lines.append("Themen: " + ", ".join(
    f"{t['id']} {sum(1 for i in t['items'] if i['typ'] == 'wort')} Wörter"
    + (f" in {len(t['gruppen'])} Gruppen" if t.get('gruppen') else "")
    + f"/{sum(1 for i in t['items'] if i['typ'] == 'luecke')} Lücken"
    + (f"/{len(t['schlagzeilen'])} Schlagzeilen" if t.get('schlagzeilen') else "")
    for t in thm_d["themen"]))
# ---------- Artikel-Trainer (data/artikel.json, erzeugt von tools/artikel.py) ----------
import artikel as art  # noqa: E402

art_d = art.bauen()
if not (DATA / "artikel.json").exists() or load("artikel") != art_d:
    errors.append("data/artikel.json fehlt oder passt nicht zu tools/artikel.py – python tools/artikel.py ausführen")
errors.extend(art.pruefen(art_d))
kas_lines.append(f"Artikel: {sum(len(g['woerter']) for g in art_d['gruppen'])} Wörter in {len(art_d['gruppen'])} Gruppen, {len(art_d['regeln'])} Regeln")

if len(load("einbuergerung")) != 460:
    errors.append("data/einbuergerung.json: erwartet 460 Fragen")

# ---------- Gespräche (data/gespraeche.json, erzeugt von tools/gespraeche.py) ----------
import gespraeche as gsp  # noqa: E402

gsp_d = gsp.bauen()
if not (DATA / "gespraeche.json").exists() or load("gespraeche") != gsp_d:
    errors.append("data/gespraeche.json fehlt oder passt nicht zu tools/gespraeche.py – python tools/gespraeche.py ausführen")
errors.extend(gsp.pruefen(gsp_d))
kas_lines.append("Gespräche: " + ", ".join(
    f"{t['id']} {len(t['gespraeche'])}×{'/'.join(str(sum(1 for x in g['turns'] if x['wer'] == 'ich')) for g in t['gespraeche'])}"
    for t in gsp_d["themen"]) + f" · {sum(1 for t in gsp_d['themen'] for g in t['gespraeche'] for x in g['turns'] if x['wer'] == 'ich')} eigene Züge"
    + f", {sum(1 for t in gsp_d['themen'] for g in t['gespraeche'] for x in g['turns'] if x['wer'] == 'p')} Partner-Züge"
    + f", {sum(len(g['ausdruecke']) for t in gsp_d['themen'] for g in t['gespraeche'])} Ausdrücke")

ui = load("ui")
for path in (ROOT / "js").rglob("*.js"):
    for key in re.findall(r"\b[TGL]\('([a-z_]+)'\)", path.read_text(encoding="utf-8")):
        if key not in ui:
            errors.append(f"ui.json: Schlüssel {key} fehlt ({path.name})")

sw = (ROOT / "sw.js").read_text(encoding="utf-8")
cached = set(re.findall(r"'([\w./-]+\.(?:js|json|css|png|svg|html|webmanifest))'", sw))
for path in list(ROOT.glob("js/**/*.js")) + list(DATA.glob("*.json")) + list(ROOT.glob("css/*.css")) + list(ROOT.glob("icons/*.png")) + list(ROOT.glob("icons/*.svg")):
    rel = path.relative_to(ROOT).as_posix()
    if rel not in cached:
        errors.append(f"sw.js: {rel} fehlt in der Cache-Liste")
for rel in cached:
    if not (ROOT / rel).exists():
        errors.append(f"sw.js: {rel} existiert nicht")

sys.path.insert(0, str(ROOT / "tools"))
from check_version import check as check_version  # noqa: E402

v_ok, v_msg = check_version(ROOT)
if not v_ok:
    errors.append(v_msg)
else:
    print("Version:", v_msg)

print(f"Sätze: {count['saetze']}  →  Satzbau {count['satzbau']}, Konnektor {count['konnektor']}, Lückentext {count['luecke']}")
print(f"Wortschatz: {len(wort)}   Redemittel: {len(rede)}   Regeln: {len(gram)}")
print(f"Anrufe: {len(anrufe)} mit {zuege} eigenen Gesprächszügen")
for line in story_lines + kas_lines:
    print(line)
print(f"Mit „revisar“ markiert: {count['revisar']}")
for w in warnings:
    print("WARNUNG:", w)
for e in errors:
    print("FEHLER:", e)
print("OK" if not errors else f"{len(errors)} Fehler")
sys.exit(1 if errors else 0)
