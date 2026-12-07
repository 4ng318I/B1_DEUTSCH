"""Bausteine für die Kapitel-Quellen (tools/geschichte/kapXX.py).

Schreibweise der Übungssätze:
  S("am Sonntag | ist | Carlos | zur Firma | gefahren.", "Carlos ist am Sonntag zur Firma gefahren.", ...)
      Satzbau: Satzteile mit „|“ getrennt (erster Teil klein, außer Nomen/Namen).
      Weitere Argumente: alle anderen richtigen Reihenfolgen als ganze Sätze.
  L("Carlos [ist] um fünf Uhr aufgestanden.", falsch=[...], hinweis="...")
      Lückentext: das Wort in [ ] wird zur Lücke.
  K("Die Reise war lang, [aber] gut.", falsch=[...], warum="...")
      Konnektor: der Konnektor in [ ] wird zur Lücke.
Jeder Satz liefert genau EINE Übung. neu=True: Grammatik des Kapitels, neu=False: Wiederholung.
"""


def S(teile, *andere, es, gram, neu):
    return {"art": "satzbau", "teile": teile, "andere": list(andere), "es": es, "gram": gram, "neu": neu}


def L(satz, *, falsch, hinweis, es, gram, neu):
    return {"art": "luecke", "satz": satz, "falsch": falsch, "hinweis": hinweis, "es": es, "gram": gram, "neu": neu}


def K(satz, *, falsch, warum, es, gram, neu):
    return {"art": "konnektor", "satz": satz, "falsch": falsch, "warum": warum, "es": es, "gram": gram, "neu": neu}


def P(de, es):
    """Ein Absatz der Geschichte mit spanischer Übersetzung."""
    return {"de": de, "es": es}


def W(art, de, pl, es, bsp):
    """Ein Eintrag im Wortschatz des Kapitels."""
    return {"art": art, "de": de, "pl": pl, "es": es, "bsp": bsp}
