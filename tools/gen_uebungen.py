"""Erzeugt die neuen Übungstypen aus tools/uebungen/*.py → data/uebungen-<typ>.json.

Typen: natuerlich (A), fehler (B), umformen (C), kurz (D), cloze (E), diktat (F).
IDs ergeben sich aus der Reihenfolge (nat-01 …); neue Aufgaben nur hinten anhängen (bei kurz in MEHR). bauen() prüft alles und wird auch von tools/validate.py benutzt.

Aufruf (aus dem Projektordner):  python tools/gen_uebungen.py [typ …]   (ohne Angabe: alle Typen)
"""
import importlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "uebungen"))
from uebnorm import MODAL, norm, saetze  # noqa: E402

TYPEN = {"natuerlich": "nat", "fehler": "feh", "umformen": "umf", "kurz": "kur", "cloze": "clo", "diktat": "dik"}
SOLL = {"natuerlich": 44, "fehler": 66, "umformen": 60, "kurz": 51, "cloze": 17, "diktat": 57}
AUFTRAG_OHNE = "Dilo sin verbo modal."
AUFTRAG_TEILEN = "Parte la frase en dos frases cortas."


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def bekannt():
    """Bekannte Regeln, Blöcke und alle spanischen Übersetzungen der übrigen Übungen."""
    index = load("index")
    regeln = {g["id"] for g in load("grammatik")} | {"g-rektion"}
    es = {}
    for b in index["bloecke"]:
        for s in load(f"saetze-{b['id']}"):
            es[s["es"]] = s["id"]
    for k in index["geschichte"]["kapitel"]:
        if not k.get("bereit"):
            continue
        kap = load(f"geschichte-{k['id']}")
        regeln |= {r["id"] for r in kap["regeln"]}
        for teil in [sz["saetze"] for sz in kap["szenen"]] + [kap["abschluss"]]:
            for s in teil:
                es[s["es"]] = s["id"]
    kas = load("kasus")
    regeln |= {r["id"] for r in kas["regeln"]}
    for st in kas["stufen"]:
        for s in st.get("saetze") or []:
            es[s["es"]] = s["id"]
    return regeln, {b["id"] for b in index["bloecke"]}, es


def woerter(text):
    return [w for w in text.split() if re.search(r"\w", w)]


def stelle_finden(satz, stelle):
    """Fundstellen von `stelle` als ganze Wörter."""
    return [m.start() for m in re.finditer(r"(?<![\wäöüÄÖÜß])" + re.escape(stelle) + r"(?![\wäöüÄÖÜß])", satz)]


def bauen():
    regeln, bloecke, es_alt = bekannt()
    out, fehler, es_neu = {}, [], {}

    def basis(typ, i, block, es, gram):
        sid = f"{TYPEN[typ]}-{i:02d}"
        if block not in bloecke:
            fehler.append(f"{sid}: unbekannter Block {block}")
        for g in gram:
            if g not in regeln:
                fehler.append(f"{sid}: unbekannte Regel {g}")
        if not gram:
            fehler.append(f"{sid}: gram fehlt")
        if es in es_alt:
            fehler.append(f"{sid}: gleiche Übersetzung wie {es_alt[es]}: {es}")
        if es in es_neu:
            fehler.append(f"{sid}: gleiche Übersetzung wie {es_neu[es]}: {es}")
        es_neu[es] = sid
        return {"id": sid, "block": block, "es": es, "gram": gram}

    def ende_ok(sid, *saetze_):
        for s in saetze_:
            if not s or s[-1] not in ".?!":
                fehler.append(f"{sid}: Satz ohne Schlusszeichen: {s}")

    def antworten(sid, a, ohne=False, teilen=False):
        if len(a) < 3:
            fehler.append(f"{sid}: mindestens 3 akzeptierte Antworten nötig")
        n = [norm(x) for x in a]
        if len(set(n)) != len(n):
            fehler.append(f"{sid}: zwei akzeptierte Antworten sind nach der Normalisierung gleich")
        for x, nx in zip(a, n):
            if not nx or norm(nx) != nx:
                fehler.append(f"{sid}: Normalisierung instabil: {x}")
            if ohne and MODAL.search(x):
                fehler.append(f"{sid}: akzeptierte Antwort mit Modalverb: {x}")
            if teilen and saetze(x) != 2:
                fehler.append(f"{sid}: Antwort ist nicht in zwei Sätze geteilt: {x}")
        ende_ok(sid, *a)

    mods = {t: importlib.import_module(t) for t in TYPEN}

    out["natuerlich"] = []
    for i, (block, es, nat, calco, warum, gram) in enumerate(mods["natuerlich"].ITEMS, 1):
        it = basis("natuerlich", i, block, es, gram)
        ende_ok(it["id"], nat, calco)
        if norm(nat) == norm(calco) or not warum:
            fehler.append(f"{it['id']}: zwei gleiche Fassungen oder Erklärung fehlt")
        out["natuerlich"].append({**it, "natuerlich": nat, "calco": calco, "warum": warum})

    out["fehler"] = []
    for i, (block, es, satz, stelle, richtig, falsch, warum, gram) in enumerate(mods["fehler"].ITEMS, 1):
        it = basis("fehler", i, block, es, gram)
        pos = stelle_finden(satz, stelle)
        if len(pos) != 1:
            fehler.append(f"{it['id']}: „{stelle}“ steht {len(pos)}-mal im Satz (genau einmal nötig)")
        opts = [richtig, *falsch]
        if len(falsch) != 3 or len({o.lower() for o in opts}) != 4 or stelle.lower() in {o.lower() for o in opts}:
            fehler.append(f"{it['id']}: 4 verschiedene Optionen nötig, ohne die falsche Stelle selbst")
        korrekt = satz[:pos[0]] + richtig + satz[pos[0] + len(stelle):] if pos else satz
        ende_ok(it["id"], satz)
        out["fehler"].append({**it, "satz": satz, "stelle": stelle, "richtig": richtig, "falsch": falsch,
                              "warum": warum, "korrekt": korrekt})

    out["umformen"] = []
    for i, (block, es, auftrag, satz, akz, hinweis, gram) in enumerate(mods["umformen"].ITEMS, 1):
        it = basis("umformen", i, block, es, gram)
        antworten(it["id"], akz)
        ende_ok(it["id"], satz)
        out["umformen"].append({**it, "auftrag": auftrag, "satz": satz, "modelo": akz[0], "aceptadas": akz, "hinweis": hinweis})

    out["kurz"] = []
    k = mods["kurz"]
    for i, (modo, (block, es, satz, akz, hinweis, gram)) in enumerate(
            [("ohne", x) for x in k.OHNE] + [("teilen", x) for x in k.TEILEN] + list(getattr(k, "MEHR", [])), 1):
        it = basis("kurz", i, block, es, gram)
        antworten(it["id"], akz, ohne=modo == "ohne", teilen=modo == "teilen")
        ende_ok(it["id"], satz)
        if modo == "ohne" and not MODAL.search(satz):
            fehler.append(f"{it['id']}: Ausgangssatz ohne Modalverb")
        if modo == "teilen" and saetze(satz) != 1:
            fehler.append(f"{it['id']}: Ausgangssatz ist schon geteilt")
        out["kurz"].append({**it, "modo": modo, "auftrag": AUFTRAG_OHNE if modo == "ohne" else AUFTRAG_TEILEN,
                            "satz": satz, "modelo": akz[0], "aceptadas": akz, "hinweis": hinweis})

    out["cloze"] = []
    for i, (block, es, titel, text, hinweise, gram) in enumerate(mods["cloze"].ITEMS, 1):
        it = basis("cloze", i, block, es, gram)
        luecken = []

        def ersetzen(m):
            opts = m.group(1).split("|")
            luecken.append({"wort": opts[0], "falsch": opts[1:]})
            return "{" + str(len(luecken) - 1) + "}"
        vorlage = re.sub(r"\[([^\]]+)\]", ersetzen, text)
        if len(hinweise) != len(luecken):
            fehler.append(f"{it['id']}: {len(luecken)} Lücken, aber {len(hinweise)} Hinweise")
        for lu, hw in zip(luecken, hinweise):
            lu["hinweis"] = hw
            if not 2 <= len(lu["falsch"]) <= 3 or len({o.lower() for o in [lu["wort"], *lu["falsch"]]}) != len(lu["falsch"]) + 1:
                fehler.append(f"{it['id']}: Lücke „{lu['wort']}“ braucht 3–4 verschiedene Optionen")
        voll = re.sub(r"\{(\d+)\}", lambda m: luecken[int(m.group(1))]["wort"], vorlage)
        if not 4 <= len(luecken) <= 6:
            fehler.append(f"{it['id']}: {len(luecken)} Lücken (4–6 erwartet)")
        if not 40 <= len(woerter(voll)) <= 70:
            fehler.append(f"{it['id']}: {len(woerter(voll))} Wörter (40–70 erwartet)")
        out["cloze"].append({**it, "titel": titel, "text": vorlage, "luecken": luecken, "voll": voll})

    out["diktat"] = []
    for i, (block, es, teile, gram) in enumerate(mods["diktat"].ITEMS, 1):
        it = basis("diktat", i, block, es, gram)
        t = teile.strip()
        ende, t = (t[-1], t[:-1]) if t[-1] in ".?!" else (None, t)
        chunks = [c.strip() for c in t.split("|")]
        if ende is None:
            fehler.append(f"{it['id']}: Satz ohne Schlusszeichen")
        if not 4 <= len(chunks) <= 7 or len(set(chunks)) != len(chunks):
            fehler.append(f"{it['id']}: 4–7 verschiedene Satzteile nötig")
        out["diktat"].append({**it, "chunks": chunks, "ende": ende or "."})

    for t, n in SOLL.items():
        if len(out[t]) != n:
            fehler.append(f"{t}: {len(out[t])} Aufgaben (erwartet {n})")
    return out, fehler


def main(wanted):
    out, fehler = bauen()
    for f in fehler:
        print("FEHLER:", f)
    if fehler:
        sys.exit(1)
    for t, items in out.items():
        if wanted and t not in wanted:
            continue
        (DATA / f"uebungen-{t}.json").write_text(json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{len(items):3d} {t} → data/uebungen-{t}.json")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
