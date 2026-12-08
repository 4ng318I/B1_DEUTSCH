"""Baut data/kasus.json aus tools/kasus/ (grundlagen.py + stufe01.py, stufe02.py …).

Aufruf (aus dem Projektordner):  python tools/gen_kasus.py
IDs der Übungen: kas<Stufe>-<laufende Nummer>, in der Reihenfolge der Liste SAETZE.
Der Fortschritt hängt an diesen IDs: neue Übungen nur ANHÄNGEN, nichts dazwischen einfügen.
"""
import importlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "kasus"
sys.path.insert(0, str(SRC))

import grundlagen as G  # noqa: E402


def stufe(meta):
    nr = meta["nr"]
    out = dict(id=f"s{nr}", **meta)
    if not (SRC / f"stufe{nr:02d}.py").exists():
        out["bereit"] = False
        return out
    m = importlib.import_module(f"stufe{nr:02d}")
    saetze = []
    for i, s in enumerate(m.SAETZE, 1):
        saetze.append(dict(id=f"kas{nr}-{i:02d}", **s))
    out.update(bereit=True, ziel=m.ZIEL, faelle=m.FAELLE, tabellen=m.TABELLEN, abschnitte=m.ABSCHNITTE,
               tricks=m.TRICKS, fehler=m.FEHLER, saetze=saetze)
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    data = dict(titel=G.TITEL, es=G.ES, schwelle=G.SCHWELLE, runde=G.RUNDE,
                grundlagen=dict(entscheidet=G.ENTSCHEIDET, tricks=G.TRICKS, fehler=G.FEHLER),
                regeln=[dict(r, kasus=True) for r in G.REGELN],
                stufen=[stufe(m) for m in G.STUFEN])
    path = ROOT / "data" / "kasus.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for s in data["stufen"]:
        if s["bereit"]:
            typen = {}
            for x in s["saetze"]:
                t = "detektiv" if "detektiv" in x else "luecke" if "luecke" in x else "satzbau"
                typen[t] = typen.get(t, 0) + 1
            print(f"Stufe {s['nr']}: {len(s['saetze'])} Übungen {typen}")
    print("→", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
