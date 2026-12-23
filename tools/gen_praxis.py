"""Práctica extra der Geschichte: welche Aufgaben der neuen Übungstypen zu welchem Kapitel gehören → data/praxis.json.

Ergebnis: { "kap01": ["nat-01", "feh-03", …], … } – die Kapiteldateien selbst bleiben unverändert.

Regeln eines Kapitels: seine eigenen k-Regeln (regeln[].id) und die passende allgemeine g-Regel (ALLG).
Auswahl je Kapitel, höchstens 20:
  1. Aufgaben zu den eigenen k-Regeln,
  2. dann zu ihren g-Regeln,
  3. nur wenn es weniger als 12 sind: Wiederholung mit Regeln früherer Kapitel.
  Innerhalb einer Stufe wird nach Typ und Regel verteilt; mindestens 4 Typen.
Kapitel ohne neue Regeln (11, 12): Wiederholung der Kapitel 1–10, 15 bzw. 20 Aufgaben, ohne Doppelungen zwischen beiden.

Reihenfolge der Einführung: Keine Aufgabe in Kapitel N darf eine Regel haben, die erst nach Kapitel N vorkommt.
  k-Regel: das Kapitel, das sie in regeln hat.
  g-Regel: das erste Kapitel, das sie in neu oder wiederholung nennt – oder früher, wenn ihre k-Regel früher kommt
  (z. B. g-komparativ steht erst in der Wiederholung von Kap. 11, k-komparativ ist aber Kap. 4 → 4).
  g-Regeln, die in der Geschichte nirgends vorkommen (g-damit, g-tekamolo), schränken nicht ein,
  zählen aber auch nicht als Bezug zu einem Kapitel.
Eine Aufgabe mit mehreren Regeln gehört zum Kapitel der spätesten.

pruefen() wird auch von tools/validate.py benutzt.
Aufruf (aus dem Projektordner):  python tools/gen_praxis.py
"""
import collections
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

TYPEN = ["natuerlich", "fehler", "umformen", "kurz", "cloze", "diktat"]
ALLG = {"k-perfekt": "g-perfekt", "k-adjektiv": "g-adjektiv", "k-deshalb-da": "g-konn1", "k-obwohl": "g-obwohl",
        "k-komparativ": "g-komparativ", "k-passiv": "g-passiv", "k-relativ-dativ": "g-relativ",
        "k-konj2-modal": "g-konj2", "k-praeteritum": "g-praeteritum", "k-wechsel": "g-wechsel",
        "k-rektion": "g-rektion", "k-zuinf": "g-zuinf", "k-passiv-modal": "g-passiv", "k-falls": "g-wennals"}
MIN, MAX, MIN_TYPEN = 12, 20, 4
WIEDERHOLUNG = {"kap11": 15, "kap12": 20}  # Kapitel ohne neue Regeln: Anzahl Aufgaben
WDH_BIS = 10                                # … nur Regeln der Kapitel 1–10


def load(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))


def kapitel():
    return [(m["nr"], m["id"], load(f"geschichte-{m['id']}")) for m in load("index")["geschichte"]["kapitel"] if m.get("bereit")]


def einfuehrung(kaps):
    """Regel → Kapitel, in dem sie eingeführt wird."""
    ein = {}
    for nr, _, k in kaps:
        for r in k["regeln"]:
            ein[r["id"]] = nr
    for nr, _, k in kaps:
        for g in k["neu"] + k["wiederholung"]:
            if g.startswith("g-"):
                ein[g] = min(ein.get(g, nr), nr)
    for kr, g in ALLG.items():
        if kr in ein:
            ein[g] = min(ein.get(g, ein[kr]), ein[kr])
    return ein


def aufgaben():
    return [{"id": x["id"], "typ": t, "gram": x["gram"]} for t in TYPEN for x in load(f"uebungen-{t}")]


def kap_von(it, ein):
    """Kapitel der spätesten Regel; 0, wenn keine Regel in der Geschichte vorkommt."""
    return max([ein.get(g, 0) for g in it["gram"]] or [0])


def verteilen(kand, n, gewaehlt, regeln):
    """Bis zu n Aufgaben aus kand, gleichmäßig nach Typ und Regel (gezählt mit den schon gewählten)."""
    typ = collections.Counter(i["typ"] for i in gewaehlt)
    reg = collections.Counter(haupt(i, regeln) for i in gewaehlt)
    rest = [i for i in kand if i not in gewaehlt]
    neu = []
    while rest and len(neu) < n:
        best = min(rest, key=lambda i: (typ[i["typ"]], reg[haupt(i, regeln)], rest.index(i)))
        rest.remove(best)
        neu.append(best)
        typ[best["typ"]] += 1
        reg[haupt(best, regeln)] += 1
    return neu


def haupt(it, regeln):
    """Die erste Regel der Aufgabe, die zum Kapitel gehört (sonst die erste überhaupt)."""
    return next((g for g in it["gram"] if g in regeln), it["gram"][0])


def typen_auffuellen(gewaehlt, reserve):
    """Mindestens MIN_TYPEN Typen: fehlende Typen aus der Reserve dazunehmen oder tauschen."""
    while len({i["typ"] for i in gewaehlt}) < MIN_TYPEN:
        da = collections.Counter(i["typ"] for i in gewaehlt)
        kand = [i for i in reserve if i["typ"] not in da and i not in gewaehlt]
        if not kand:
            return
        if len(gewaehlt) < MAX:
            gewaehlt.append(kand[0])
        else:
            haeufig = max(da, key=da.get)
            weg = next(i for i in reversed(gewaehlt) if i["typ"] == haeufig)
            gewaehlt[gewaehlt.index(weg)] = kand[0]


def auswahl():
    kaps = kapitel()
    ein = einfuehrung(kaps)
    alle = aufgaben()
    out, schon_wdh = {}, set()
    for nr, kid, k in kaps:
        eigene = [r["id"] for r in k["regeln"]]
        if not eigene:
            pool = [i for i in alle if 1 <= kap_von(i, ein) <= WDH_BIS]
            frei = [i for i in pool if i["id"] not in schon_wdh] or pool
            gewaehlt = verteilen(frei, WIEDERHOLUNG.get(kid, MIN), [], set())
            schon_wdh |= {i["id"] for i in gewaehlt}
        else:
            allg = {ALLG[r] for r in eigene if r in ALLG}
            erlaubt = [i for i in alle if kap_von(i, ein) <= nr]
            s1 = [i for i in erlaubt if set(i["gram"]) & set(eigene)]
            s2 = [i for i in erlaubt if set(i["gram"]) & allg and i not in s1]
            s3 = sorted((i for i in erlaubt if i not in s1 and i not in s2 and kap_von(i, ein) >= 1),
                        key=lambda i: -kap_von(i, ein))
            regeln = set(eigene) | allg
            gewaehlt = verteilen(s1, MAX, [], regeln)
            gewaehlt += verteilen(s2, MAX - len(gewaehlt), gewaehlt, regeln)
            if len(gewaehlt) < MIN:
                gewaehlt += verteilen(s3, MIN - len(gewaehlt), gewaehlt, set())
            typen_auffuellen(gewaehlt, s2 + s3)
        reihe = {t: n for n, t in enumerate(TYPEN)}
        out[kid] = [i["id"] for i in sorted(gewaehlt, key=lambda i: (reihe[i["typ"]], i["id"]))]
    return out


def pruefen(praxis):
    """Fehlerliste für data/praxis.json (Umfang, Typen, IDs, Reihenfolge der Einführung)."""
    fehler = []
    kaps = kapitel()
    ein = einfuehrung(kaps)
    nach_id = {i["id"]: i for i in aufgaben()}
    for nr, kid, k in kaps:
        ids = praxis.get(kid)
        if ids is None:
            fehler.append(f"praxis.json: {kid} fehlt")
            continue
        if len(set(ids)) != len(ids):
            fehler.append(f"praxis.json: {kid} enthält eine Aufgabe doppelt")
        unbekannt = [x for x in ids if x not in nach_id]
        if unbekannt:
            fehler.append(f"praxis.json: {kid}: unbekannte IDs {unbekannt}")
        its = [nach_id[x] for x in ids if x in nach_id]
        if not MIN <= len(ids) <= MAX:
            fehler.append(f"praxis.json: {kid}: {len(ids)} Aufgaben (erwartet {MIN}–{MAX})")
        if len({i["typ"] for i in its}) < MIN_TYPEN:
            fehler.append(f"praxis.json: {kid}: nur {len({i['typ'] for i in its})} Übungstypen (mindestens {MIN_TYPEN})")
        grenze = nr if k["regeln"] else WDH_BIS
        for i in its:
            if kap_von(i, ein) > grenze:
                spaet = [g for g in i["gram"] if ein.get(g, 0) > grenze]
                fehler.append(f"praxis.json: {kid}: {i['id']} hat {', '.join(f'{g} (Kap. {ein[g]})' for g in spaet)}"
                              " – Regel erst in einem späteren Kapitel")
    for kid in praxis:
        if kid not in {x[1] for x in kaps}:
            fehler.append(f"praxis.json: unbekanntes Kapitel {kid}")
    return fehler


def main():
    praxis = auswahl()
    fehler = pruefen(praxis)
    for f in fehler:
        print("FEHLER:", f)
    if fehler:
        sys.exit(1)
    (DATA / "praxis.json").write_text(
        "{\n" + ",\n".join(f'  "{k}": {json.dumps(v)}' for k, v in praxis.items()) + "\n}\n", encoding="utf-8")
    nach_id = {i["id"]: i for i in aufgaben()}
    for kid, ids in praxis.items():
        z = collections.Counter(nach_id[x]["typ"] for x in ids)
        print(f"{kid}: {len(ids):2d} Aufgaben  " + "  ".join(f"{t[:3]} {z.get(t, 0)}" for t in TYPEN))
    print("→ data/praxis.json")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
