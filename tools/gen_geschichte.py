"""Erzeugt data/geschichte-kapXX.json aus den Quellen in tools/geschichte/kapXX.py.

Aufruf (aus dem Projektordner):  python tools/gen_geschichte.py [kap01 kap02 …]
Ohne Argumente werden alle vorhandenen Quellen übersetzt.

Die Quelle schreibt Sätze lesbar (siehe tools/geschichte/bausteine.py). Hier werden
daraus Satzteile, Lösungsreihenfolgen und Lücken berechnet und dabei geprüft:
  - jede angegebene Alternative ist wirklich eine Umstellung derselben Satzteile,
  - Lücke/Konnektor stehen genau einmal im Satz, Distraktoren sind verschieden,
  - Wortzahl der Szenen, Beispiele der Regeln stehen wörtlich im Text.
WICHTIG: Die IDs (k01-01, k01-02 …) entstehen aus der Reihenfolge. Nach der
Veröffentlichung Sätze nur noch ANHÄNGEN, nicht umsortieren, sonst passt der
gespeicherte Fortschritt nicht mehr zu den Sätzen.
"""
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "geschichte"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(SRC))

cap = lambda s: s[:1].upper() + s[1:]
problems = []


def words(text):
    return [w for w in text.split() if re.search(r"\w", w)]


def split_end(text):
    text = text.strip()
    if text[-1] in ".?!":
        return text[:-1].rstrip(), text[-1]
    raise ValueError(f"Satz ohne Schlusszeichen: {text}")


def order_of(sentence, chunks, ende):
    """Findet die Reihenfolge der Satzteile, die genau `sentence` ergibt."""
    body, e = split_end(sentence)
    if e != ende:
        return None

    def go(rest, used, first):
        if not rest:
            return "" if len(used) == len(chunks) else None
        for i, c in enumerate(chunks):
            if i in used:
                continue
            cc = cap(c) if first else c
            if rest.startswith(cc) and (len(rest) == len(cc) or rest[len(cc)] == " "):
                r = go(rest[len(cc):].lstrip(" "), used | {i}, False)
                if r is not None:
                    return str(i) + r
        return None

    return go(body, frozenset(), True)


def gap(satz):
    m = re.fullmatch(r"(.*?)\[([^\]]+)\](.*)", satz.strip())
    if not m or "[" in m.group(3):
        raise ValueError(f"Genau eine [Lücke] erwartet: {satz}")
    before, word, after = m.group(1).rstrip(), m.group(2), m.group(3)
    after, ende = split_end(after) if after.strip() else ("", None)
    if ende is None:
        raise ValueError(f"Satz ohne Schlusszeichen: {satz}")
    return before, word, after.strip(), ende


def build_sentence(raw, sid, label):
    out = {"id": sid, "es": raw["es"]}
    if raw["art"] == "satzbau":
        body, ende = split_end(raw["teile"])
        chunks = [c.strip() for c in body.split("|")]
        sols = ["".join(str(i) for i in range(len(chunks)))]
        for alt in raw["andere"]:
            o = order_of(alt, chunks, ende)
            if o is None:
                problems.append(f"{label} {sid}: Alternative passt nicht zu den Satzteilen: {alt}")
            elif o in sols:
                problems.append(f"{label} {sid}: Alternative doppelt: {alt}")
            else:
                sols.append(o)
        out.update(chunks=chunks, loesungen=sols)
    else:
        before, word, after, ende = gap(raw["satz"])
        join = "" if after[:1] in ",;:" else " "
        chunks = ([before] if before else []) + [word + (join + after if after and raw["art"] == "luecke" else "")]
        if raw["art"] == "konnektor" and after:
            chunks.append(after)
        i = 1 if before else 0
        if len(raw["falsch"]) != 3 or len({f.lower() for f in raw["falsch"]}) != 3 or word.lower() in [f.lower() for f in raw["falsch"]]:
            problems.append(f"{label} {sid}: falsch braucht 3 verschiedene falsche Einträge")
        out["chunks"] = chunks
        if raw["art"] == "luecke":
            out["luecke"] = {"i": i, "wort": word, "falsch": raw["falsch"], "hinweis": raw["hinweis"]}
        else:
            out["konnektor"] = {"i": i, "falsch": raw["falsch"], "warum": raw["warum"]}
    if ende != ".":
        out["ende"] = ende
    if len(set(out["chunks"])) != len(out["chunks"]):
        problems.append(f"{label} {sid}: zwei gleiche Satzteile")
    out["gram"] = raw["gram"]
    out["neu"] = raw["neu"]
    out["de"] = cap(" ".join(out["chunks"])) + ende  # nur zur Kontrolle, wird nicht gespeichert
    return out


def build(mod):
    k = mod.KAPITEL
    nr = k["nr"]
    label = k["id"]
    n = 0

    def sentences(raws):
        nonlocal n
        res = []
        for raw in raws:
            n += 1
            res.append(build_sentence(raw, f"k{nr:02d}-{n:02d}", label))
        return res

    szenen = []
    for si, sz in enumerate(k["szenen"], 1):
        szenen.append({"titel": sz["titel"], "absaetze": sz["absaetze"], "saetze": sentences(sz["saetze"])})
    abschluss = sentences(k["abschluss"])

    text = " ".join(p["de"] for sz in szenen for p in sz["absaetze"])
    norm = lambda s: re.sub(r"\s+", " ", s).strip()
    for r in k["regeln"]:
        for b in r["beispiele"]:
            if norm(b).rstrip(".!?:") not in norm(text):
                problems.append(f"{label}: Beispiel steht nicht im Text: {b}")

    all_s = [s for sz in szenen for s in sz["saetze"]] + abschluss
    seen_es = {}
    for s in all_s:
        if s["es"] in seen_es:
            problems.append(f"{label}: Übersetzung doppelt ({seen_es[s['es']]}, {s['id']})")
        seen_es[s["es"]] = s["id"]

    # Bericht
    print(f"\n{label} – {k['titel']}")
    total = 0
    for si, sz in enumerate(szenen, 1):
        wc = sum(len(words(p["de"])) for p in sz["absaetze"])
        total += wc
        print(f"  Szene {si} „{sz['titel']}“: {wc} Wörter, {len(sz['saetze'])} Übungen")
    neu = sum(s["neu"] for s in all_s)
    typen = {t: sum(1 for s in all_s if (t == "satzbau" and "loesungen" in s) or t in s) for t in ("satzbau", "konnektor", "luecke")}
    print(f"  Abschluss: {len(abschluss)} Übungen")
    print(f"  Gesamt: {total} Wörter, {len(all_s)} Übungen, neu {neu} ({round(100 * neu / len(all_s))} %), {typen}")
    print(f"  Wortschatz: {len(k['wortschatz'])}")
    if "--saetze" in sys.argv:
        for s in all_s:
            print(f"    {s['id']} {'N' if s['neu'] else 'W'} {s['de']}  [{len(s.get('loesungen', [])) or ''}]")

    for s in all_s:
        del s["de"]
    return {
        "id": k["id"], "nr": nr, "titel": k["titel"], "es": k["es"], "zeit": k["zeit"], "emoji": k["emoji"],
        "neu": [r["id"] for r in k["regeln"]], "wiederholung": k["wiederholung"],
        "regeln": [{**r, "kap": k["id"]} for r in k["regeln"]],
        "szenen": szenen, "abschluss": abschluss, **({"pruefung": True} if k.get("pruefung") else {}),
        "wortschatz": [{"id": f"k{nr:02d}-w{i:02d}", **w} for i, w in enumerate(k["wortschatz"], 1)],
    }


def main():
    wanted = [a for a in sys.argv[1:] if not a.startswith("--")]
    files = sorted(SRC.glob("kap*.py"))
    for f in files:
        if wanted and f.stem not in wanted:
            continue
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        data = build(mod)
        out = ROOT / "data" / f"geschichte-{f.stem}.json"
        out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for p in problems:
        print("FEHLER:", p)
    print("OK" if not problems else f"{len(problems)} Fehler")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
