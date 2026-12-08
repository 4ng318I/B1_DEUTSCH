"""Bausteine für das Kasus-Training. tools/gen_kasus.py baut daraus data/kasus.json.

Die Lücke steht in eckigen Klammern: "Ich helfe [dem] Kollegen."

D(satz, grund, es, warum=None, falsch=None)   Detektiv in zwei Schritten:
                                              1. Fall + Grund wählen, 2. die Form wählen
L(satz, grund, es, hinweis=None, falsch=None) Lückentext: nur die Form wählen
S("der Azubi | sucht | den Hammer", es, auch=["210"], gram=[...], tags=[("der Azubi", "N"), …], warum=…)
                                              Satzbau; warum erscheint, wenn die Antwort falsch ist

Jede Übung bekommt "tags": [{wort, fall, genus, wortart, person?}] für die Auswertung in „Fortschritt“.
Beim Lückenwort werden sie berechnet (Fall aus dem Grund, Genus aus NOMEN, Wortart aus der Form) und
gegen die Deklinationstabelle geprüft: Passt die Form nicht zu Fall und Genus, bricht der Generator ab.

grund: Schlüssel, der Fall, Begründung und Regel festlegt (siehe GRUND):
  subj, obj, sein, gibt, empf, sache, vakk:<Verb>, vdat:<Verb>
falsch: drei falsche Formen; ohne Angabe werden sie aus den Artikeln / Endungen gebildet.
"""

FALL = {"N": "Nominativ", "A": "Akkusativ", "D": "Dativ"}

SUBJ = ("N", "es el sujeto: ¿quién o qué? (Wer? / Was?)")
OBJ = ("A", "es el objeto directo: ¿a quién o qué? (Wen? / Was?)")
EMPF = ("D", "es la persona que recibe algo: ¿a quién? (Wem?)")


def grund(code):
    """code → (richtig (Fall, Text), [zwei falsche (Fall, Text)], Regel-ID). Je Fall genau eine Option."""
    name, _, verb = code.partition(":")
    if name == "subj":
        return SUBJ, [OBJ, EMPF], "kas-wer-wen"
    if name == "obj":
        return OBJ, [SUBJ, EMPF], "kas-wer-wen"
    if name == "sein":
        return (("N", "va con sein / werden / heißen: es la misma persona o cosa que el sujeto"),
                [("A", "es el objeto directo del verbo: ¿qué es? (Was?)"), EMPF], "kas-sein-gibt")
    if name == "gibt":
        return (("A", "«es gibt» (hay) siempre lleva Akkusativ"),
                [("N", "es el sujeto de la frase: ¿qué hay?"), EMPF], "kas-sein-gibt")
    if name == "empf":
        return EMPF, [OBJ, SUBJ], "kas-empfaenger"
    if name == "sache":
        return (("A", "es la cosa que se da, se envía o se explica: objeto directo (Was?)"),
                [EMPF, SUBJ], "kas-empfaenger")
    if name == "vakk":
        return ((("A", f"{verb} lleva Akkusativ (aunque en español se diga «le»)")),
                [("D", f"{verb} lleva Dativ, como «le» en español"), SUBJ], "kas-akk-verben")
    if name == "vdat":
        return (("D", f"{verb} lleva Dativ"),
                [("A", f"{verb} lleva Akkusativ: es el objeto directo (Wen?)"), SUBJ], "kas-dativ-verben")
    raise ValueError("unbekannter Grund: " + code)


# ---------- falsche Formen ----------
DEF = {"der": ["den", "dem", "die"], "den": ["der", "dem", "die"], "dem": ["den", "der", "die"],
       "die": ["der", "den", "dem"], "das": ["dem", "den", "der"]}
# Endungen von ein / kein / mein …: richtige Endung → drei falsche
SUF = {"": ["en", "em", "e"], "en": ["", "em", "e"], "em": ["en", "", "er"], "e": ["er", "en", ""], "er": ["e", "em", "en"]}
STAEMME = ["kein", "mein", "dein", "sein", "unser", "Ihr", "ihr", "ein"]
PRON = {"mir": ["mich", "ich", "dir"], "mich": ["mir", "ich", "dich"], "dir": ["dich", "du", "mir"],
        "dich": ["dir", "du", "mich"], "ihm": ["ihn", "er", "ihr"], "ihn": ["ihm", "er", "sie"],
        "Ihnen": ["Sie", "Ihr", "euch"], "ich": ["mich", "mir", "mein"], "er": ["ihn", "ihm", "es"]}
# mehrdeutig (Pronomen oder Possessiv, mehrere Fälle): falsche Formen immer von Hand angeben
MEHRDEUTIG = {"ihr", "sie", "Sie", "es", "uns", "euch"}


def falsche_formen(wort):
    if wort in MEHRDEUTIG:
        raise ValueError(f"„{wort}“ ist mehrdeutig: falsch=[…] angeben")
    if wort in PRON:
        return PRON[wort]
    w = wort.lower()
    if w in PRON:
        return PRON[w]
    if w in DEF:
        return DEF[w]
    for stamm in STAEMME:
        st = stamm if stamm == "Ihr" else stamm.lower()
        x = wort if stamm == "Ihr" else w
        if x.startswith(st) and x[len(st):] in SUF:
            return [st + e for e in SUF[x[len(st):]]]
    raise ValueError(f"keine falschen Formen für „{wort}“: falsch=[…] angeben")


# ---------- Etiketten: Fall, Genus, Wortart ----------
GENERA = ("m", "f", "n", "pl")
NOMEN = {g: set(w.split()) for g, w in {
    "m": "Schraubendreher Chef Spannungsprüfer Prüfer Kollege Kollegen Fehler Kunden Meister FI-Schalter Opa Termin "
         "Mietvertrag Käse Einkaufswagen Elfmeter BVB Hausmeister Elektriker Techniker Schaltschrank Motor Kurzschluss "
         "Schalter Lieferant Lieferschein Kasten Hausarzt Azubi Helm Schlüssel Kassierer Patienten Vater Hammer Schaltplan",
    "f": "Leiter Firma Familie Sachbearbeiterin Arzthelferin Schwester",
    "n": "Messgerät Problem Ersatzteil",
    "pl": "Eltern Kindern Elektrikern Fans",
}.items()}
# Pronomen: Fall, Genus (nur 3. Person), Person
PRON_INFO = {"ich": ("N", None, "1sg"), "mich": ("A", None, "1sg"), "mir": ("D", None, "1sg"),
             "du": ("N", None, "2sg"), "dich": ("A", None, "2sg"), "dir": ("D", None, "2sg"),
             "er": ("N", "m", "3sg"), "ihn": ("A", "m", "3sg"), "ihm": ("D", "m", "3sg"),
             "es": ("NA", "n", "3sg"), "wir": ("N", None, "1pl"), "uns": ("AD", None, "1pl"),
             "euch": ("AD", None, "2pl"), "ihnen": ("D", "pl", "3pl"),
             "Sie": ("NA", None, "Sie"), "Ihnen": ("D", None, "Sie")}
# Bestimmter Artikel und Endungen von ein/kein/mein…: (Form/Endung, Fall) → mögliche Genera
DEF_OK = {("der", "N"): "m", ("der", "D"): "f", ("die", "N"): "f pl", ("die", "A"): "f pl", ("das", "N"): "n",
          ("das", "A"): "n", ("den", "A"): "m", ("den", "D"): "pl", ("dem", "D"): "m n"}
END_OK = {("", "N"): "m n", ("", "A"): "n", ("en", "A"): "m", ("en", "D"): "pl", ("em", "D"): "m n",
          ("e", "N"): "f pl", ("e", "A"): "f pl", ("er", "D"): "f"}
POSS = ("mein", "dein", "sein", "ihr", "unser", "Ihr")


def nomen_genus(nomen):
    for g, ws in NOMEN.items():
        if nomen in ws:
            return g
    raise ValueError(f"Genus von „{nomen}“ unbekannt: in NOMEN eintragen")


def etikett(wort, fall, nomen=None):
    """Etikett für ein Lückenwort bzw. Satzglied; prüft, ob Form, Fall und Genus zusammenpassen."""
    if wort in PRON_INFO or wort.lower() in PRON_INFO:
        f, g, p = PRON_INFO.get(wort) or PRON_INFO[wort.lower()]
        if fall not in f:
            raise ValueError(f"Pronomen „{wort}“ ist kein {fall}")
        return dict(wort=wort, fall=fall, genus=g, wortart="pron", person=p)
    w = wort.lower()
    genus = nomen_genus(nomen)
    if w in ("der", "die", "das", "den", "dem"):
        art, ok = "best", DEF_OK.get((w, fall), "")
    else:
        stamm = next((s for s in ("kein", *POSS, "ein") if (wort if s == "Ihr" else w).startswith(s if s == "Ihr" else s.lower())), None)
        if not stamm:
            raise ValueError(f"Wortart von „{wort}“ unbekannt")
        art = "kein" if stamm == "kein" else "unbest" if stamm == "ein" else "poss"
        ok = END_OK.get((w[len(stamm):], fall), "")
        if stamm == "ein":
            ok = ok.replace("pl", "")
    if genus not in ok.split():
        raise ValueError(f"„{wort} {nomen}“ passt nicht zu {fall} {genus}")
    return dict(wort=wort, fall=fall, genus=genus, wortart=art)


def _etikett_luecke(chunks, i, wort, fall, nomen):
    if wort in PRON_INFO or wort.lower() in PRON_INFO:
        return etikett(wort, fall)
    if not nomen:
        rest = " ".join(chunks[i:]).split()[1:]
        nomen = next(x.strip(",.!?") for x in rest if x[0].isupper())
    return etikett(wort, fall, nomen)


# ---------- Bausteine ----------
def _luecke(satz):
    ende = satz[-1] if satz[-1] in ".?!" else "."
    text = satz[:-1] if satz[-1] in ".?!" else satz
    vor, rest = text.split("[", 1)
    wort, nach = rest.split("]", 1)
    vor = vor.strip()
    chunk = (wort + nach).strip()
    chunks = [vor, chunk] if vor else [chunk]
    return chunks, len(chunks) - 1, wort, ende


def D(satz, grund_code, es, warum=None, falsch=None, gram=None, nomen=None):
    chunks, i, wort, ende = _luecke(satz)
    (fall, text), fallen, regel = grund(grund_code)
    return dict(es=es, chunks=chunks, ende=ende, gram=gram or [regel],
                tags=[_etikett_luecke(chunks, i, wort, fall, nomen)],
                detektiv=dict(i=i, wort=wort, falsch=falsch or falsche_formen(wort), fall=fall, grund=text,
                              fallen=[list(f) for f in fallen], **({"warum": warum} if warum else {})))


def L(satz, grund_code, es, hinweis=None, falsch=None, gram=None, nomen=None):
    chunks, i, wort, ende = _luecke(satz)
    (fall, text), _, regel = grund(grund_code)
    h = f"{FALL[fall]}: {text}." + (" " + hinweis if hinweis else "")
    return dict(es=es, chunks=chunks, ende=ende, gram=gram or [regel],
                tags=[_etikett_luecke(chunks, i, wort, fall, nomen)],
                luecke=dict(i=i, wort=wort, falsch=falsch or falsche_formen(wort), hinweis=h))


def S(satz, es, auch=(), gram=None, tags=(), warum=None):
    ende = satz[-1] if satz[-1] in ".?!" else "."
    text = satz[:-1] if satz[-1] in ".?!" else satz
    chunks = [c.strip() for c in text.split("|")]
    if not tags:
        raise ValueError(f"Satzbau „{satz}“: tags=[(Satzglied, Fall), …] angeben")
    et = [etikett(*(glied.split(" ", 1) if " " in glied else (glied, None))[:1], fall,
                  *(glied.split(" ", 1)[1:] or [None])) for glied, fall in tags]
    return dict(es=es, chunks=chunks, ende=ende, gram=gram or [], tags=et,
                loesungen=["".join(str(i) for i in range(len(chunks))), *auch],
                **({"warum": warum} if warum else {}))
