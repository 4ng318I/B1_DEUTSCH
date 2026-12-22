"""Normalisierung freier Antworten (Umformen, Kurz) – dieselbe Regel steht in js/exercises/schreiben.js.

Kleinbuchstaben, ß → ss, ä/ö/ü → ae/oe/ue, Anführungszeichen, Kommas, Doppelpunkte und Bindestriche weg,
Satzzeichen am Ende weg, Satzzeichen zwischen zwei Sätzen werden zu „ . “, mehrfache Leerzeichen zu einem.
"""
import re

MODAL = re.compile(r"\b(kann|kannst|können|könnt|konnte\w*|könnte\w*|muss|musst|müssen|müsst|musste\w*|müsste\w*|"
                   r"will|willst|wollen|wollt|wollte\w*|soll|sollst|sollen|sollt|sollte\w*|darf|darfst|dürfen|dürft|"
                   r"durfte\w*|dürfte\w*|mag|magst|mögen|mögt|mochte\w*|möchte\w*)\b", re.I)


def norm(s):
    s = s.strip().lower()
    for a, b in (("ß", "ss"), ("ä", "ae"), ("ö", "oe"), ("ü", "ue")):
        s = s.replace(a, b)
    s = re.sub(r"[„“”\"‚‘’'«»()]", " ", s)
    s = re.sub(r"[,;:–—-]", " ", s)
    s = re.sub(r"[.!?]+\s*$", "", s.strip())
    s = re.sub(r"\s*[.!?]+\s*", " . ", s)
    return re.sub(r"\s+", " ", s).strip()


def saetze(s):
    """Anzahl der Sätze (für „in zwei Sätze teilen“)."""
    return len([x for x in re.split(r"[.!?]+", s.strip()) if x.strip()])
