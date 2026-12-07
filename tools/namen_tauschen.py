"""Tauscht die Namen der Geschichte nach tools/geschichte/namen.txt.

Aufruf (aus dem Projektordner):
  python tools/namen_tauschen.py              Vorschau: was sich ändert, ohne etwas zu schreiben
  python tools/namen_tauschen.py --anwenden   schreibt die Änderungen, erzeugt die Kapitel neu und prüft
  python tools/namen_tauschen.py --test       Selbsttest (Genitiv, Schutz längerer Namen)

Ersetzt wird in den Quellen der Kapitel (Text, Übersetzungen, Übungen, Regeln, Wortschatz – und damit
auch in dem, was die Stimme vorliest), in data/index.json, im Plan, im README und im Kopf von geschichte.js.
Nicht angefasst wird data/anrufe.json: Die Telefonate haben eigene Figuren (dort gibt es z. B. auch eine Lena).

- Längere Namen zuerst und über Platzhalter: „Brenner Technik“ bleibt eine eigene Zeile,
  auch wenn „Brenner“ (die Person) geändert wird.
- Genitiv: „Mehmets“ und „Carlos'“ werden passend zum neuen Namen gebildet
  (Apostroph nach s, ß, x, z; sonst -s).
- Wechselt bei einer Person das Geschlecht, ersetzt das Skript NUR den Namen und listet alle Stellen
  der Kapitel, in denen die Person vorkommt. Pronomen, Artikel, Frau/Herr(n), señora/señor und Endungen
  (-in, Chefin, Ingenieurin …) werden danach von Hand angepasst.
- Die Satz-IDs bleiben gleich; der gespeicherte Fortschritt passt also weiter.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8")
LISTE = ROOT / "tools" / "geschichte" / "namen.txt"
if "--liste" in sys.argv:  # andere Liste (zum Testen)
    LISTE = pathlib.Path(sys.argv[sys.argv.index("--liste") + 1])

# Geschlecht der Personen in der jetzigen Fassung (die rechte Spalte der Datei kann der Nutzer ändern)
SEXO = {"Ariel": "m", "Lucía": "f", "Haas": "f", "Novak": "m", "Krüger": "f", "Jonas": "m", "Neo": "m",
        "Elif": "f", "Brenner": "m", "Lena": "f", "Olena": "f", "Petersen": "f", "Wagner": "m", "Ole": "m",
        "Berger": "f", "Ana": "f"}

ZIELE = sorted((ROOT / "tools" / "geschichte").glob("kap*.py")) + [
    ROOT / "data" / "index.json", ROOT / "docs" / "geschichte-plan.md", ROOT / "README.md",
    ROOT / "js" / "views" / "geschichte.js"]


def lesen():
    paare, wechsel, fehler = [], [], []
    for nr, zeile in enumerate(LISTE.read_text(encoding="utf-8").splitlines(), 1):
        zeile = zeile.split("#", 1)[0].strip()
        if not zeile:
            continue
        m = re.fullmatch(r"(.+?)\s*(?:->|→)\s*(.*?)\s*(?:\|\s*([mfMF]))?\s*", zeile)
        if not m:
            fehler.append(f"Zeile {nr}: nicht lesbar: {zeile}")
            continue
        alt, neu, sexo = m.group(1).strip(), (m.group(2).strip() or m.group(1).strip()), (m.group(3) or "").lower()
        if alt in SEXO and sexo and sexo != SEXO[alt]:
            wechsel.append((alt, neu, SEXO[alt], sexo))
        paare.append((alt, neu))
    alte = [a for a, _ in paare]
    for a in set(alte):
        if alte.count(a) > 1:
            fehler.append(f"{a} steht mehrmals links")
    geaendert = [(a, n) for a, n in paare if a != n]
    neue = [n for _, n in geaendert]
    for n in set(neue):
        if neue.count(n) > 1:
            fehler.append(f"zwei Namen werden zu „{n}“")
    for a, n in geaendert:
        if n in alte and dict(paare)[n] == n:
            fehler.append(f"„{n}“ (neu für {a}) ist schon der Name einer anderen Figur, die bleibt")
    return paare, geaendert, wechsel, fehler


def genitiv(name):
    return name + "'" if re.search(r"(s|ß|x|z|ce)$", name) else name + "s"


def tauschen(text, paare):
    """Ersetzt über Platzhalter, längste Namen zuerst. Gibt (neuer Text, Zähler je Name) zurück."""
    zaehler = {}
    platz = {}
    for i, (alt, neu) in enumerate(sorted(paare, key=lambda p: -len(p[0]))):
        a = re.escape(alt)
        g_alt = r"'(?![\w])" if re.search(r"(s|ß|x|z)$", alt) else r"s\b"
        n = 0

        def setze(wert):
            nonlocal n
            n += 1
            key = f"\x00{len(platz)}\x00"
            platz[key] = wert
            return key

        text = re.sub(rf"(?<![\w\x00]){a}{g_alt}", lambda m: setze(genitiv(neu)), text)
        text = re.sub(rf"(?<![\w\x00]){a}(?![\w\x00])", lambda m: setze(neu), text)
        zaehler[alt] = n if alt != neu else 0
    for key, wert in platz.items():
        text = text.replace(key, wert)
    return text, zaehler


def stellen(person):
    """Alle Absätze, Übungen, Regelbeispiele und Wortschatz-Beispiele der Kapitel, in denen die Person vorkommt."""
    import importlib.util
    sys.path.insert(0, str(ROOT / "tools" / "geschichte"))
    res = []
    pat = re.compile(rf"(?<!\w){re.escape(person)}")
    for f in sorted((ROOT / "tools" / "geschichte").glob("kap*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        k = mod.KAPITEL
        if not pat.search(repr(k)):
            continue
        res.append(f"  == {k['id']} (alle Absätze des Kapitels prüfen: auch er/sie, ihm/ihr ohne Namen) ==")
        for si, sz in enumerate(k["szenen"], 1):
            for p in sz["absaetze"]:
                if pat.search(p["de"]) or pat.search(p["es"]):
                    res.append(f"  {si}  DE {p['de']}\n     ES {p['es']}")
        for s in [s for sz in k["szenen"] for s in sz["saetze"]] + k["abschluss"]:
            if pat.search(repr(s)):
                res.append(f"  Übung: {s.get('teile') or s.get('satz')}  | {s['es']}")
        for w in k["wortschatz"]:
            if pat.search(w["bsp"]):
                res.append(f"  Wortschatz: {w['de']}: {w['bsp']}")
    return res


def selbsttest():
    """Genitiv bei neuen Namen auf -s, -ß, -x, -z: nur Apostroph (Felix → Felix', nicht Felixs)."""
    faelle = {"Felix": "Felix'", "Max": "Max'", "Lutz": "Lutz'", "Hans": "Hans'", "Grieß": "Grieß'",
              "Ariel": "Ariels", "Ayse": "Ayses", "Pedro": "Pedros"}
    for name, soll in faelle.items():
        assert genitiv(name) == soll, (name, genitiv(name), soll)
    for neu in ("Felix", "Ariel"):
        t, _ = tauschen("Genau Carlos' Tipp! Mehmets Tasse. Carlos sagt: Carlos'", [("Carlos", neu), ("Mehmet", neu + "a")])
        g = genitiv(neu)
        assert t == f"Genau {g} Tipp! {genitiv(neu + 'a')} Tasse. {neu} sagt: {g}", t
    t, _ = tauschen("Herr Brenner, Brenner Technik, Lena und Olena", [("Brenner", "Lindner"), ("Brenner Technik", "Brenner Technik"),
                                                                       ("Lena", "Lea"), ("Olena", "Olena")])
    assert t == "Herr Lindner, Brenner Technik, Lea und Olena", t
    print("Selbsttest OK")


def liste_nachfuehren(paare, wechsel):
    """Nach dem Tausch stehen in namen.txt und in SEXO links die neuen Namen (für einen späteren Tausch)."""
    neu_von = dict(paare)
    zeilen = []
    for zeile in LISTE.read_text(encoding="utf-8").splitlines():
        code, raute, kommentar = zeile.partition("#")
        m = re.fullmatch(r"(.+?)\s*(?:->|→)\s*(.*?)\s*(?:\|\s*([mfMF]))?\s*", code.strip())
        if m:
            neu = neu_von.get(m.group(1).strip(), m.group(1).strip())
            sexo = (m.group(3) or "").lower()
            code = f"{neu:<8} -> {neu:<8}" + (f" | {sexo}" if sexo else "    ") + "   "
        if raute:
            kommentar = tauschen(kommentar, paare)[0]
        zeilen.append((code + raute + kommentar).rstrip() if m else zeile)
    LISTE.write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    skript = pathlib.Path(__file__)
    s = skript.read_text(encoding="utf-8")
    for alt, neu in paare:
        if alt in SEXO and alt != neu:
            sexo = next((sn for a, _, _, sn in wechsel if a == alt), SEXO[alt])
            s = s.replace(f'"{alt}": "{SEXO[alt]}"', f'"{neu}": "{sexo}"', 1)
    skript.write_text(s, encoding="utf-8")


def main():
    if "--test" in sys.argv:
        return selbsttest()
    paare, geaendert, wechsel, fehler = lesen()
    for f in fehler:
        print("FEHLER:", f)
    if fehler:
        sys.exit(1)
    if not geaendert and not wechsel:
        print("namen.txt enthält keine Änderungen – nichts zu tun.")
        return
    print("Änderungen:")
    for a, n in geaendert:
        print(f"  {a} → {n}")
    neu_texte = {}
    gesamt = {a: 0 for a, _ in geaendert}
    for ziel in ZIELE:
        t = ziel.read_text(encoding="utf-8")
        # alle Zeilen übergeben: auch unveränderte Namen (z. B. „Brenner Technik“) schützen ihren Text
        t2, z = tauschen(t, paare)
        if t2 != t:
            neu_texte[ziel] = t2
            print(f"  {ziel.relative_to(ROOT)}: " + ", ".join(f"{a} {z[a]}×" for a in gesamt if z.get(a)))
            for a in gesamt:
                gesamt[a] += z.get(a, 0)
    for a, n in gesamt.items():
        if not n:
            print(f"  Hinweis: {a} kommt nirgends vor")
    for alt, neu, s_alt, s_neu in wechsel:
        print(f"\nGESCHLECHT {alt} ({s_alt}) → {neu} ({s_neu}): diese Stellen danach von Hand anpassen")
        print("\n".join(stellen(alt)))
    # Reste: alter Name als Anfang eines längeren Wortes (z. B. „Mehmetes“), den der Tausch nicht erfasst
    for ziel, t in neu_texte.items():
        for alt, _ in geaendert:
            for m in re.finditer(rf"(?<!\w){re.escape(alt)}\w+", t):
                print(f"  ACHTUNG Rest in {ziel.relative_to(ROOT)}: „{m.group(0)}“ – von Hand ändern")
    if "--anwenden" not in sys.argv:
        print("\nVorschau – nichts geschrieben. Zum Anwenden: python tools/namen_tauschen.py --anwenden")
        return
    for ziel, t in neu_texte.items():
        ziel.write_text(t, encoding="utf-8")
    liste_nachfuehren(paare, wechsel)
    print("\nGeschrieben. Kapitel neu erzeugen und prüfen …")
    r1 = subprocess.run([sys.executable, str(ROOT / "tools" / "gen_geschichte.py")], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    print(r1.stdout.strip().splitlines()[-1] if r1.stdout.strip() else r1.stderr)
    for zeile in r1.stdout.splitlines():
        if zeile.startswith("FEHLER"):
            print(zeile)
    r2 = subprocess.run([sys.executable, str(ROOT / "tools" / "validate.py")], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    print("validate:", r2.stdout.strip().splitlines()[-1] if r2.stdout.strip() else r2.stderr)
    if wechsel:
        print("ACHTUNG: Geschlecht geändert – die oben gelisteten Stellen sind noch nicht angepasst.")


if __name__ == "__main__":
    main()
