"""Etiketten für die Deklinations-Auswertung in „Fortschritt“: Fall × Genus × Wortart je Lückentext.

Aufruf (aus dem Projektordner):  python tools/etiketten.py   → data/etiketten.json

Gilt für die Lückentexte aus „Üben“ (data/saetze-*.json) und der Geschichte (data/geschichte-kapXX.json).
Das Kasus-Training trägt seine Etiketten selbst (tools/kasus/, Feld "tags").

Format: "ID": "Fall Genus Wortart"
  Fall    N A D G
  Genus   m f n pl -   (- = ohne Genus: ich/du/wir/ihr/Sie, wem)
  Wortart best (der/die/das, dieser, im/ins …) · unbest (ein) · kein · poss (mein, Ihr …) · pron (Pronomen)
          rel (Relativpronomen) · adj (Adjektivendung) · nomen (n-Deklination, Genitiv-s)
Lücken ohne Deklination (Präposition, Konnektor, prädikatives Adjektiv, mehr, wessen) stehen in OHNE.
Das Skript prüft jede Form gegen die Deklinationstabellen und bricht bei Widersprüchen ab;
tools/validate.py meldet Lückentexte zu Deklinationsregeln, die weder hier noch in OHNE stehen.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

ETIKETTEN = {
    # ---------- Üben ----------
    "abt-03": "D f best", "abt-04": "A f best", "abt-05": "D m poss", "abt-06": "A m best", "abt-11": "N m rel",
    "abt-18": "N m adj", "abt-27": "A m rel", "abt-28": "D pl rel",
    "anf-02": "A m adj", "anf-05": "A n adj", "anf-09": "D m best", "anf-12": "A n adj", "anf-14": "A f adj",
    "anf-16": "D f rel", "anf-22": "A pl rel", "anf-30": "A pl adj", "anf-31": "A f adj",
    "dl-10": "A m rel", "dl-14": "D pl adj", "dl-17": "A n adj", "dl-22": "A f poss", "dl-27": "D f adj",
    "dl-29": "A n adj", "dl-35": "N m rel", "dl-38": "D m poss",
    "mail-01": "A f adj", "mail-02": "D m best", "mail-08": "D pl adj", "mail-10": "A n rel", "mail-17": "A m adj",
    "mail-18": "N f adj", "mail-19": "N f rel", "mail-24": "D f poss", "mail-25": "A f adj", "mail-33": "A f best",
    "mail-34": "D f adj", "mail-36": "A f adj",
    "tel-02": "D n best", "tel-17": "D f unbest", "tel-27": "D f poss", "tel-30": "N f rel", "tel-31": "D m rel",
    "tel-36": "A n best", "tel-37": "D m poss", "tel-38": "A f rel",
    "ter-08": "D m best", "ter-21": "D m rel", "ter-30": "D f unbest", "ter-31": "A m adj", "ter-35": "A n best",
    "ter-37": "D f best", "ter-41": "D m best",
    # ---------- Geschichte ----------
    "k01-04": "A m best", "k01-07": "D m pron", "k01-08": "D m poss", "k01-09": "A n best", "k01-13": "D m best",
    "k01-14": "A m pron", "k01-15": "A m best", "k01-19": "D f poss", "k01-25": "D f best", "k01-26": "A n unbest",
    "k02-01": "A f adj", "k02-02": "A m adj", "k02-03": "A pl adj", "k02-06": "A m best", "k02-07": "N pl adj",
    "k02-13": "N m adj", "k02-14": "A m adj", "k02-15": "D n adj", "k02-18": "D m best", "k02-19": "A m adj",
    "k02-25": "D pl adj", "k02-26": "N m adj", "k02-29": "D f poss", "k02-30": "D f best",
    "k03-05": "N m adj", "k03-12": "A f adj", "k03-18": "A f adj", "k03-23": "D pl adj", "k03-29": "N f adj",
    "k04-01": "G f best", "k04-02": "G m poss", "k04-07": "A f adj", "k04-08": "A n adj", "k04-09": "A pl adj",
    "k04-10": "A f adj", "k04-16": "N f adj", "k04-19": "G n best", "k04-20": "G m nomen", "k04-25": "G m best",
    "k04-27": "A f adj",
    "k05-04": "G n best", "k05-06": "G n best", "k05-10": "G pl best", "k05-17": "G m best", "k05-28": "G m best",
    "k05-29": "G pl best",
    "k06-06": "A m adj", "k06-11": "A m adj", "k06-15": "D f adj", "k06-23": "D n adj", "k06-24": "A m adj",
    "k06-32": "A m adj",
    "k07-01": "D m nomen", "k07-02": "D m nomen", "k07-04": "D - pron", "k07-05": "D f best", "k07-07": "D f rel",
    "k07-08": "D f rel", "k07-10": "D f pron", "k07-12": "D f pron", "k07-13": "D n best", "k07-14": "D - pron",
    "k07-15": "D m pron", "k07-19": "D m rel", "k07-20": "D m rel", "k07-22": "D - pron", "k07-23": "A pl adj",
    "k07-25": "D pl rel", "k07-26": "D m nomen", "k07-28": "D m best", "k07-29": "A m best", "k07-30": "D pl poss",
    "k09-04": "G n best", "k09-05": "A f rel", "k09-10": "G f best", "k09-12": "D m rel", "k09-14": "G f best",
    "k09-16": "G n best", "k09-17": "N pl rel", "k09-18": "D f rel", "k09-24": "D n rel", "k09-27": "G f best",
    "k09-31": "N f rel", "k09-32": "D m rel",
    "k10-01": "N pl adj", "k10-02": "N f adj", "k10-03": "D f adj", "k10-06": "G n best", "k10-09": "N m adj",
    "k10-12": "D m nomen", "k10-13": "A n adj", "k10-14": "A n adj", "k10-17": "G f best", "k10-19": "N m adj",
    "k10-21": "D pl adj", "k10-23": "A m nomen", "k10-27": "N f adj", "k10-28": "N pl adj", "k10-30": "D m best",
    "k10-32": "G m best",
    "k11-02": "A m rel", "k11-07": "A pl poss", "k11-14": "N m adj", "k11-16": "D - pron", "k11-18": "G m best",
    "k11-20": "D m pron", "k11-22": "D m rel", "k11-23": "D m best", "k11-31": "G f best", "k11-36": "N pl adj",
    "k11-37": "G n best", "k11-42": "G m best",
    "k12-01": "D n unbest", "k12-09": "D f poss", "k12-11": "D - pron", "k12-12": "A m adj", "k12-15": "A f rel",
    "k12-16": "G n best", "k12-18": "D f poss", "k12-21": "N f rel", "k12-23": "D m pron", "k12-26": "N f adj",
    "k12-32": "G f best", "k12-33": "A n adj", "k12-35": "G m best", "k12-40": "D m rel", "k12-41": "D f pron",
    "k12-42": "D m nomen", "k12-48": "A n adj", "k12-49": "G pl best", "k12-51": "G f best", "k12-54": "G f best",
    "k13-01": "D m best", "k13-02": "D f best", "k13-03": "A m best", "k13-05": "A m best", "k13-13": "A f best",
    "k13-14": "D f best", "k13-17": "D m rel", "k13-18": "A pl adj", "k13-19": "A m best", "k13-28": "A m best",
    "k13-29": "D m best", "k13-31": "G m best", "k13-32": "G f best",
    "k14-06": "A m nomen", "k14-17": "N pl adj", "k14-22": "A m best", "k14-23": "G n best", "k14-24": "D n best",
    "k14-34": "D m rel",
    "k15-01": "A - pron", "k15-02": "A - pron", "k15-08": "A - pron", "k15-11": "D pl best", "k15-12": "A m adj",
    "k15-14": "A - pron", "k15-16": "D - pron", "k15-20": "A - pron", "k15-23": "D - pron", "k15-26": "D - pron",
    "k15-33": "G f best", "k15-34": "D m rel",
    "k16-05": "A - pron", "k16-11": "A n best", "k16-23": "D m pron", "k16-31": "A m adj", "k16-33": "D m nomen",
    "k16-36": "A m adj",
}

# Lückentexte zu Deklinationsregeln, bei denen keine deklinierte Form gewählt wird
OHNE = set("""anf-03 k02-20 k03-30 k04-03 k04-13 k04-26 k05-03 k05-19 k05-22 k07-11 k07-17 k07-24 k07-31
k09-03 k09-07 k09-21 k10-05 k10-29 k12-46
k13-04 k13-15 k13-20 k14-05 k16-22 k16-35""".split())

# Regeln, deren Lückentexte etikettiert sein müssen (für den Validator)
DEKL_REGELN = {"g-adjektiv", "g-wechsel", "g-relativ", "k-kasus", "k-adjektiv", "k-genitiv", "k-n-dekl",
               "k-verben-dativ", "k-relativ-dativ", "k-wegen-trotz", "k-waehrend-dank", "k-partizip-adj", "k-komparativ"}

# ---------- Deklinationstabellen ----------
G4 = ("m", "f", "n", "pl")
ART = {"der": {"N m", "D f", "G f", "G pl"}, "die": {"N f", "A f", "N pl", "A pl"}, "das": {"N n", "A n"},
       "den": {"A m", "D pl"}, "dem": {"D m", "D n"}, "des": {"G m", "G n"},
       "im": {"D m", "D n"}, "am": {"D m", "D n"}, "zum": {"D m", "D n"}, "vom": {"D m", "D n"}, "beim": {"D m", "D n"},
       "zur": {"D f"}, "ins": {"A n"}, "ans": {"A n"}, "aufs": {"A n"}}
DIES = {"e": {"N f", "A f", "N pl", "A pl"}, "er": {"N m", "D f", "G f", "G pl"}, "es": {"N n", "A n", "G m", "G n"},
        "en": {"A m", "D pl"}, "em": {"D m", "D n"}}
EIN = {"": {"N m", "N n", "A n"}, "e": {"N f", "A f", "N pl", "A pl"}, "en": {"A m", "D pl"}, "em": {"D m", "D n"},
       "er": {"D f", "G f", "G pl"}, "es": {"G m", "G n"}}
REL = {"der": {"N m", "D f"}, "die": {"N f", "A f", "N pl", "A pl"}, "das": {"N n", "A n"}, "den": {"A m"},
       "dem": {"D m", "D n"}, "denen": {"D pl"}, "dessen": {"G m", "G n"}, "deren": {"G f", "G pl"}}
PRON = {"ich": "N -", "mich": "A -", "mir": "D -", "du": "N -", "dich": "A -", "dir": "D -", "er": "N m",
        "ihn": "A m", "ihm": "D m D n", "sie": "N f A f N pl A pl", "ihr": "D f", "es": "N n A n", "uns": "A - D -",
        "euch": "A - D -", "ihnen": "D pl", "Sie": "N - A -", "Ihnen": "D -", "wem": "D -", "wen": "A -"}
STAEMME = ("kein", "mein", "dein", "sein", "ihr", "Ihr", "unser", "euer", "eur", "ein")
# Adjektivendung je nach Begleiter: schwach (der …), gemischt (ein …), stark (ohne Begleiter)
SCHWACH = {f"{f} {g}": ("e" if (f == "N" and g != "pl") or (f == "A" and g in "fn") else "en")
           for f in "NADG" for g in G4}
GEMISCHT = dict(SCHWACH, **{"N m": "er", "N n": "es", "A n": "es"})
STARK = {"N m": "er", "N f": "e", "N n": "es", "N pl": "e", "A m": "en", "A f": "e", "A n": "es", "A pl": "e",
         "D m": "em", "D f": "er", "D n": "em", "D pl": "en", "G m": "en", "G f": "er", "G n": "en", "G pl": "er"}


def ein_endung(w):
    for st in STAEMME:
        x = w if st == "Ihr" else w.lower()
        if x.startswith(st if st == "Ihr" else st.lower()) and x[len(st):] in EIN:
            return st, x[len(st):]
    return None, None


def endung(adj):
    for e in ("en", "em", "er", "es"):
        if adj.endswith(e):
            return e
    return "e" if adj.endswith("e") else ""


def pruefe(sid, wort, fall, genus, art, vorher):
    fg = f"{fall} {genus}"
    w = wort.lower()
    if art == "best":
        ok = fg in ART.get(w, set()) or (w.startswith("dies") and fg in DIES.get(w[4:], set()))
    elif art in ("unbest", "kein", "poss"):
        st, e = ein_endung(wort)
        ok = st is not None and fg in EIN[e] and not (st == "ein" and genus == "pl") and \
            {"unbest": st == "ein", "kein": st == "kein"}.get(art, st not in ("ein", "kein"))
    elif art == "rel":
        ok = fg in REL.get(w, set())
    elif art == "pron":
        teile = PRON.get(wort, PRON.get(w, "")).split()
        ok = fg in [" ".join(teile[i:i + 2]) for i in range(0, len(teile), 2)]
    elif art == "adj":
        v = (vorher or "").lower()
        if v in ART or v.startswith("dies"):
            soll = SCHWACH[fg]
        elif ein_endung(vorher or "")[0]:
            # ein/kein/mein ohne Endung → das Adjektiv zeigt das Genus (-er/-es); sonst wie nach der/die/das
            soll = GEMISCHT[fg] if ein_endung(vorher)[1] == "" else SCHWACH[fg]
        else:
            soll = STARK[fg]
        ok = endung(wort) == soll
        if not ok:
            sys.exit(f"{sid}: „{vorher} {wort}“ – für {fg} erwartet die Tabelle -{soll}")
    elif art == "nomen":
        ok = True
    else:
        sys.exit(f"{sid}: unbekannte Wortart {art}")
    if not ok:
        sys.exit(f"{sid}: „{wort}“ passt nicht zu {fg} ({art})")


def saetze():
    for f in sorted((ROOT / "data").glob("saetze-*.json")):
        yield from json.loads(f.read_text(encoding="utf-8"))
    for f in sorted((ROOT / "data").glob("geschichte-kap*.json")):
        k = json.loads(f.read_text(encoding="utf-8"))
        for sz in k["szenen"]:
            yield from sz["saetze"]
        yield from k["abschluss"]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    by_id = {s["id"]: s for s in saetze()}
    out = {}
    for sid, code in ETIKETTEN.items():
        s = by_id.get(sid)
        if not s or "luecke" not in s:
            sys.exit(f"{sid}: kein Lückentext mit dieser ID")
        fall, genus, art = code.split()
        l = s["luecke"]
        words = " ".join(s["chunks"][:l["i"] + 1]).split()
        idx = max(i for i, w in enumerate(words) if re.sub(r"[.,;:!?]", "", w) == l["wort"])
        vorher = re.sub(r"[.,;:!?]", "", words[idx - 1]) if idx else None
        pruefe(sid, l["wort"], fall, genus, art, vorher)
        out[sid] = [dict(wort=l["wort"], fall=fall, genus=None if genus == "-" else genus, wortart=art)]
    path = ROOT / "data" / "etiketten.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(out)} Etiketten → {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
