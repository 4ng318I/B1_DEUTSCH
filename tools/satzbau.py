"""Satzbau: Rollen der Satzteile und weitere Reihenfolgen → data/satzbau.json.

Gilt für alle Satzbau-Aufgaben (Üben, Geschichte, Kasus). Die App liest die Datei beim Laden und
  1. akzeptiert zusätzlich die Reihenfolgen aus AUCH (richtig und natürlich),
  2. akzeptiert die aus WENIGER mit dem Hinweis „✓ Correcto. Más natural: …“ (richtig, aber weniger
     üblich). Steht eine Reihenfolge schon in loesungen, wird sie dorthin verschoben,
  3. akzeptiert die aus GESPROCHEN mit dem Hinweis „✓ Correcto al hablar. Por escrito: …“ (gesprochen
     richtig, geschrieben mit Komma oder mit bitte im Satz),
  4. erkennt bei einer falschen Antwort über die ROLLEN, welche Regel verletzt ist (js/satzfehler.js).

ROLLEN: ein Buchstabe pro Satzteil, in der Reihenfolge der Satzteile (chunks):
  V  konjugiertes Verb im Hauptsatz (auch „können Sie“, „gab es“)
  W  Fragewort am Anfang einer W-Frage
  D  Konnektor auf Position 1 (deshalb, trotzdem, dann, außerdem, desto …)
  K  Konnektor auf Position 0 (und, aber, denn, sondern, oder, noch)
  S  leitet einen Nebensatz ein (weil, dass, ob, wenn, Relativpronomen, um …)
  X  Verb am Ende des Nebensatzes
  C  fester Satzteil mit eigenem Satz (z. B. „ich rufe an,“)
  E  zweiter Verbteil am Ende (Infinitiv, Partizip, Präfix)
  Z  zu + Infinitiv am Ende
  N  Vergleich nach dem Satzende (als …, wie …)
  A  Angabe mit freier Stellung (bitte, auch, schon, heute, leider …)
  M  sonstiges Satzglied (Subjekt, Objekt, Ergänzung)

Aufruf: python tools/satzbau.py   (prüft alles und schreibt data/satzbau.json)
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

ROLLEN = {
    "abt-01": "MVMM", "abt-02": "WVAMM", "abt-04": "MVAM", "abt-05": "MVM", "abt-06": "MVMMME", "abt-07": "VMMAE",
    "abt-08": "CSMAX", "abt-09": "CSMMAX", "abt-10": "CKMVME", "abt-11": "CSXC", "abt-12": "VMMMAE", "abt-13": "MVA",
    "abt-14": "MVMN", "abt-16": "MVMA", "abt-17": "WVMME", "abt-18": "MVAE", "abt-19": "CSMX", "abt-20": "CDVMME",
    "abt-21": "SMMXVMM", "abt-22": "CDVMME", "abt-23": "MVAE", "abt-24": "CSMAX", "abt-25": "MVAAE", "abt-26": "SMMXVME",
    "abt-27": "CSMXC", "abt-28": "CSMMXC", "abt-29": "MVMME", "abt-30": "VMAME", "abt-31": "SMAXVM", "abt-32": "MVAM",
    "abt-33": "MVAE", "abt-34": "MVMA", "abt-35": "CMMZ", "abt-36": "CKAME", "abt-38": "CSMMX", "abt-39": "MVAE",
    "abt-40": "DVAMM",
    "anf-01": "MVAMM", "anf-02": "VMAME", "anf-03": "MVMM", "anf-04": "WVMM", "anf-05": "CSMMX", "anf-06": "CMAZ",
    "anf-07": "CSMAMX", "anf-08": "MVMM", "anf-09": "VMME", "anf-10": "MVMAE", "anf-11": "MVMN", "anf-12": "VMAM",
    "anf-13": "WVMM", "anf-14": "MVMMM", "anf-15": "CKVMAM", "anf-16": "CSSMXC", "anf-17": "CDVMMMA", "anf-18": "DVMM",
    "anf-19": "MVMKM", "anf-20": "WVMMME", "anf-21": "MVAME", "anf-22": "CMMSMX", "anf-23": "MVMME", "anf-24": "SMXVM",
    "anf-25": "SMXVMM", "anf-26": "CKMVM", "anf-27": "VMAME", "anf-28": "MVMA", "anf-29": "MVMN", "anf-30": "AVMM",
    "anf-31": "CSMMX", "anf-32": "CMAZ", "anf-33": "CSMX", "anf-34": "MVMM", "anf-35": "VMMAE", "anf-36": "CSMMX",
    "anf-37": "AVMM", "anf-38": "MVAE", "anf-39": "MVAE", "anf-40": "CSMMAX",
    "dl-01": "CDVMM", "dl-02": "WVME", "dl-03": "CKMVM", "dl-04": "MVAE", "dl-05": "MVAE", "dl-06": "CSMAX",
    "dl-07": "CSMX", "dl-08": "MVMM", "dl-09": "MVMME", "dl-10": "CSMAXC", "dl-11": "CSMX", "dl-12": "MVMAE",
    "dl-13": "MVME", "dl-14": "MVMMM", "dl-15": "SMAXVMM", "dl-16": "MVAE", "dl-17": "VMMME", "dl-18": "MVME",
    "dl-19": "SMAXVME", "dl-20": "CSMMX", "dl-21": "VMAE", "dl-22": "AVMM", "dl-23": "CSMMX", "dl-24": "MVMKM",
    "dl-25": "CSMAX", "dl-26": "MVAM", "dl-27": "VMAME", "dl-28": "CDVME", "dl-30": "MVAE", "dl-31": "VMAME",
    "dl-32": "MVMM", "dl-33": "CSMAX", "dl-34": "AVAE", "dl-35": "CSMX", "dl-36": "CSMAX", "dl-37": "MVAE",
    "dl-38": "MVAMME", "dl-39": "AVMM", "dl-40": "CDVME", "dl-41": "MVAM",
    "mail-02": "AVMM", "mail-03": "AVMMAM", "mail-04": "AVMME", "mail-05": "CSMMX", "mail-06": "MVMME",
    "mail-07": "AVMAM", "mail-09": "CSMMAX", "mail-10": "CSSMX", "mail-11": "MVMME", "mail-12": "MVMAE",
    "mail-13": "CSMX", "mail-14": "MVMMA", "mail-15": "CSMAX", "mail-16": "CSMMAX", "mail-17": "AVMME",
    "mail-19": "CMSAX", "mail-20": "CSMZ", "mail-21": "MVAE", "mail-22": "MVAE", "mail-23": "CKMVME",
    "mail-24": "MVMM", "mail-25": "VMME", "mail-26": "CDVMMM", "mail-27": "CSMMX", "mail-28": "MVMM",
    "mail-29": "CVMMM", "mail-30": "CSAMX", "mail-31": "CSMX", "mail-32": "MVME", "mail-33": "AVMM",
    "mail-34": "AVMM", "mail-35": "CKMVM", "mail-36": "MVMAM", "mail-37": "AVMAM", "mail-38": "AVAM", "mail-39": "CSAMX", "mail-40": "MAM",
    "tel-01": "MVMM", "tel-02": "MVAM", "tel-03": "VMMME", "tel-04": "VMEMZ", "tel-05": "CSMMMX", "tel-06": "MVMAE",
    "tel-07": "CDVMMA", "tel-08": "VMAME", "tel-09": "VMAE", "tel-10": "CMVMME", "tel-11": "MVME", "tel-12": "SMAXVMA",
    "tel-13": "SMXVE", "tel-14": "CSMAMX", "tel-15": "CSMAMX", "tel-16": "CSMZ", "tel-17": "MVAM", "tel-18": "WVAM",
    "tel-19": "MVMAAE", "tel-20": "MVAM", "tel-21": "MVMAE", "tel-22": "CSMMX", "tel-23": "MVAM", "tel-24": "CWVM",
    "tel-25": "VAME", "tel-26": "MVMAME", "tel-27": "SMXVAM", "tel-28": "CDVMME", "tel-30": "CMSMX", "tel-31": "CSSMX",
    "tel-32": "VMMAE", "tel-33": "MVAMM", "tel-34": "WVMMAE", "tel-35": "MVAEMZ", "tel-36": "CMVMM", "tel-37": "VMMME",
    "tel-38": "CSMMXC", "tel-39": "CSMMX", "tel-40": "MVMEMZ",
    "ter-01": "VMMAA", "ter-02": "AVMM", "ter-03": "VMMME", "ter-04": "MVMAE", "ter-05": "WVMM", "ter-06": "AVMMM",
    "ter-07": "AVMAM", "ter-08": "MVMAM", "ter-09": "VMMM", "ter-10": "CMSMMX", "ter-11": "CKMVM", "ter-12": "SMMXVM",
    "ter-13": "VMAM", "ter-14": "MVAKVM", "ter-15": "MVMMM", "ter-16": "MVAE", "ter-17": "VMMME", "ter-18": "VAMZ",
    "ter-19": "MVMAE", "ter-20": "SMXVMM", "ter-21": "CSSXC", "ter-22": "VMMMME", "ter-23": "CDVME", "ter-24": "SMXVME",
    "ter-25": "SMXVMM", "ter-26": "MVMKM", "ter-27": "CSMAX", "ter-28": "WVME", "ter-29": "VAME", "ter-30": "MVMMAE",
    "ter-31": "MVAM", "ter-32": "MVMME", "ter-33": "MVAME", "ter-34": "CSMAX", "ter-35": "CDVMMM", "ter-36": "VMKVM",
    "ter-37": "AVMMM", "ter-38": "AVMM", "ter-39": "CSMX", "ter-40": "CSMX", "ter-41": "MVAMM", "ter-42": "MVAAM",
    "k01-03": "AVMME", "k01-05": "AVM", "k01-11": "AVMME", "k01-12": "MVMAE", "k01-17": "AVMM", "k01-22": "AVMME",
    "k01-23": "AVMM", "k01-28": "AVMME", "k01-29": "AVME", "k01-30": "WVMAM", "k01-32": "AVMME",
    "k02-09": "DVMAME", "k02-10": "SMMXVMM", "k02-12": "MVMME", "k02-17": "AVMME", "k02-21": "DVMM", "k02-22": "SMMXC",
    "k02-24": "AVMME", "k02-31": "AVMME",
    "k03-02": "AVMAE", "k03-08": "MVMAE", "k03-09": "AVMME", "k03-11": "SMMXC", "k03-14": "SMMXC", "k03-20": "AVMME",
    "k03-22": "MVAE", "k03-24": "DVMAM", "k03-27": "MVMAE", "k03-28": "SMMXVM", "k03-32": "SMMXVM",
    "k04-04": "MVMMM", "k04-05": "MVAE", "k04-11": "MVME", "k04-14": "MVMM", "k04-15": "MVMM", "k04-18": "AVMME",
    "k04-21": "AVMMN", "k04-22": "MVMM", "k04-28": "MVMM", "k04-30": "AVMAE",
    "k05-02": "AVME", "k05-05": "MVME", "k05-07": "AVME", "k05-12": "MVMM", "k05-14": "MVAE", "k05-15": "AVMAE",
    "k05-21": "MVAE", "k05-23": "AVME", "k05-26": "AVME", "k05-30": "MVMM",
    "k06-02": "MVMAE", "k06-09": "SMMXC", "k06-14": "MVAE", "k06-17": "SMMXC", "k06-21": "SMAXC", "k06-26": "MVAME",
    "k06-31": "AVME",
    "k07-03": "MVMME", "k07-06": "MVMM", "k07-09": "CMSMMX", "k07-16": "MVMM", "k07-18": "MVMM", "k07-21": "AVMMM",
    "k07-27": "MVMAE", "k07-32": "MVMMN",
    "k08-03": "SMXC", "k08-06": "MVAE", "k08-09": "MVAAE", "k08-14": "SMXVE", "k08-18": "MVMME", "k08-22": "AVMME",
    "k08-27": "SMXVM", "k08-30": "AVMME",
    "k09-06": "MVAE", "k09-08": "MVMKM", "k09-15": "MVMKM", "k09-22": "SMXVME", "k09-23": "AVMME",
    "k10-08": "SXDVM", "k10-15": "SXDVM", "k10-16": "MVME", "k10-22": "SMXDVM",
    "k11-01": "AVMM", "k11-11": "MVMM", "k11-17": "SMXDVM", "k11-25": "AVMM", "k11-27": "MVAME", "k11-39": "MVMSMMX",
    "k12-02": "MVME", "k12-25": "MVAME", "k12-34": "MVAE", "k12-47": "SMXDVM",
    "k13-10": "MVAM", "k13-16": "MVAM", "k13-27": "MVMM",
    "k14-04": "MVMA", "k14-09": "CMZ", "k14-14": "MVMMZ", "k14-21": "CMAZ", "k14-27": "MVMM",
    "k15-04": "MVMMM", "k15-10": "VMMAME", "k15-22": "VMME", "k15-28": "MVMMAE",
    "k16-02": "MVAE", "k16-09": "CVMMA", "k16-15": "AVMAE", "k16-25": "CSMEX",
    "kas1-39": "MVM", "kas1-40": "MVMAE", "kas2-42": "MVMMA", "kas2-43": "MVMM",
}

# Weitere richtige Reihenfolgen, genauso natürlich wie die erste
AUCH = {
    "abt-02": ["Wer ist für Bestellungen im Einkauf zuständig?"],
    "abt-29": ["Ich muss über meinen Urlaub mit der Personalabteilung sprechen."],
    "abt-34": ["Herr Kaya hat im Team die meiste Erfahrung."],
    "anf-10": ["Wir haben im Internet Ihre Anzeige gesehen."],
    "dl-22": ["Schicken Sie bitte die Rechnung direkt an unsere Buchhaltung."],
    "mail-02": ["Sie finden die Rechnung im Anhang."],
    "mail-38": ["Bitte wenden Sie sich in dringenden Fällen an meinen Kollegen.",
                "Wenden Sie sich in dringenden Fällen bitte an meinen Kollegen.",
                "Wenden Sie sich bitte in dringenden Fällen an meinen Kollegen."],
    "tel-18": ["Wie war Ihr Name noch mal?"],
    "k03-08": ["Wir werden früher Probleme erkennen."],
    "k14-04": ["Jeden Tag denke ich daran."],
}

# Richtig, aber weniger üblich: wird akzeptiert, mit Hinweis auf die natürlichere Reihenfolge
WENIGER = {
    "abt-01": ["Um Ihre Bestellung kümmert sich mein Kollege."],
    "abt-06": ["Die Unterlagen habe ich Ihnen auf den Schreibtisch gelegt."],
    "abt-16": ["Alle Rechnungen braucht die Buchhaltung bis Ende des Monats."],
    "abt-24": ["Weißt du, ob heute Frau Braun da ist?"],
    "abt-25": ["Im Marketing würde ich gern arbeiten.", "Ich würde im Marketing gern arbeiten."],
    "abt-30": ["Hast du mit dem Chef schon gesprochen?"],
    "anf-02": ["Könnten Sie mir den aktuellen Katalog bitte schicken?"],
    "anf-15": ["Wir haben Ihre Anfrage erhalten und schicken Ihnen das Angebot morgen."],
    "anf-21": ["Wir möchten die Preise zuerst vergleichen."],
    "anf-28": ["Wir brauchen bis nächste Woche die Teile."],
    "anf-32": ["Es ist wichtig, pünktlich die Ware zu bekommen."],
    "anf-38": ["Je nach Menge wird der Preis berechnet."],
    "dl-05": ["Dringend muss die Heizung überprüft werden."],
    "dl-06": ["Ich rufe an, weil seit heute Morgen unser Internet nicht funktioniert."],
    "dl-15": ["Wenn morgen das Ersatzteil nicht kommt, haben wir ein Problem."],
    "dl-21": ["Könnte morgen früh der Techniker kommen?"],
    "dl-25": ["Ich bestätige Ihnen, dass am Montag die Bestellung geliefert wird."],
    "dl-27": ["Kann ich mit der zuständigen Person bitte sprechen?"],
    "dl-31": ["Könnten Sie mir den Prüfbericht bitte zuschicken?"],
    "dl-33": ["Es wäre besser, wenn am Nachmittag der Techniker kommen würde."],
    "dl-34": ["Rufen Sie vorher bitte kurz an."],
    "dl-38": ["Ich habe mit Ihrem Kollegen gestern über das Problem gesprochen."],
    "mail-03": ["Ich stehe Ihnen gern bei Fragen zur Verfügung."],
    "mail-14": ["So schnell wie möglich schicke ich Ihnen die Informationen."],
    "mail-21": ["So schnell wie möglich wird Ihre Anfrage bearbeitet."],
    "tel-08": ["Können Sie mir Ihre Telefonnummer bitte geben?"],
    "tel-09": ["Können Sie bitte das wiederholen?"],
    "tel-11": ["Wegen der Rechnung vom März rufe ich an."],
    "tel-12": ["Als ich gestern angerufen habe, war im Büro niemand."],
    "tel-14": ["Ich weiß nicht, ob heute Frau Klein im Büro ist."],
    "tel-26": ["Auf dem Handy können Sie mich auch anrufen."],
    "tel-35": ["Mehrmals habe ich versucht, Sie anzurufen."],
    "ter-08": ["Wir treffen uns im Besprechungsraum um neun Uhr."],
    "k01-03": ["Ariel hat fast eine Stunde am Hauptbahnhof gewartet."],
    "k02-09": ["Deshalb hat Ariel ein Telefon immer dabei."],
    "k03-22": ["In einem großen Krankenhaus wird Ola arbeiten."],
    "k04-05": ["Ganz unten wird Ariel starten."],
    "k04-22": ["Der beste Tipp des Wochenendes war das."],
    "k07-16": ["Für Ihre Hilfe danke ich Ihnen."],
    "k08-06": ["Noch drei Wochen wird es regnen."],
    "k11-11": ["Seine Methode erklärt Ariel dem Praktikanten.", "Dem Praktikanten erklärt Ariel seine Methode."],
    "k12-25": ["Ariel hat die B1-Prüfung im Juli bestanden."],
    "k12-34": ["Sofort wird der Sensor ausgetauscht."],
    "k13-10": ["Zum Schaltschrank ging ich sofort."],
    "k13-16": ["In der Schublade liegen jetzt die Sicherungen."],
    "k13-27": ["Fertig war das Lager am Donnerstag."],
    "k14-21": ["Es ist wichtig, früher wichtige Teile zu bestellen."],
    "k14-27": ["Jonas spricht über den Lauf mit Neo."],
}

# Gesprochen richtig, geschrieben nur mit Komma: „bitte“ vor einer Ja/Nein-Frage
GESPROCHEN = {
    "tel-25": ["Bitte können Sie etwas lauter sprechen?"],
    "tel-08": ["Bitte können Sie mir Ihre Telefonnummer geben?"],
    "tel-09": ["Bitte können Sie das wiederholen?"],
    "anf-02": ["Bitte könnten Sie mir den aktuellen Katalog schicken?"],
    "dl-27": ["Bitte kann ich mit der zuständigen Person sprechen?"],
    "dl-31": ["Bitte könnten Sie mir den Prüfbericht zuschicken?"],
}

ROLLEN_OK = set("VWDKSXCEZNAM")


def cap(t):
    return t[:1].upper() + t[1:]


def saetze():
    for f in sorted((ROOT / "data").glob("saetze-*.json")):
        yield from json.loads(f.read_text(encoding="utf-8"))
    for f in sorted((ROOT / "data").glob("geschichte-kap*.json")):
        k = json.loads(f.read_text(encoding="utf-8"))
        for sz in k["szenen"]:
            yield from sz["saetze"]
        yield from k["abschluss"]
    for st in json.loads((ROOT / "data" / "kasus.json").read_text(encoding="utf-8"))["stufen"]:
        yield from st.get("saetze", [])


def order_of(satz, chunks, ende):
    """Reihenfolge der Satzteile, die genau `satz` ergibt (oder None)."""
    satz = satz.strip()
    if not satz.endswith(ende):
        return None
    body = satz[: -len(ende)].rstrip()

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


def bauen():
    """Prüft alles und gibt (daten, fehler) zurück."""
    fehler, out = [], {}
    sb = {s["id"]: s for s in saetze() if "loesungen" in s}
    for sid in set(ROLLEN) | set(AUCH) | set(WENIGER) | set(GESPROCHEN):
        if sid not in sb:
            fehler.append(f"{sid}: kein Satzbau mit dieser ID")
    for sid, s in sb.items():
        r = ROLLEN.get(sid)
        if r is None:
            fehler.append(f"{sid}: Rollen fehlen (tools/satzbau.py, ROLLEN)")
            continue
        if len(r) != len(s["chunks"]) or set(r) - ROLLEN_OK:
            fehler.append(f"{sid}: Rollen „{r}“ passen nicht zu {len(s['chunks'])} Satzteilen")
            continue
        ende = s.get("ende", ".")
        eintrag = {"r": r}
        for feld, liste in (("auch", AUCH), ("weniger", WENIGER), ("gesprochen", GESPROCHEN)):
            orders = []
            for satz in liste.get(sid, []):
                o = order_of(satz, s["chunks"], ende)
                if o is None:
                    fehler.append(f"{sid}: „{satz}“ passt nicht zu den Satzteilen {s['chunks']}")
                elif feld != "weniger" and o in s["loesungen"]:
                    fehler.append(f"{sid}: „{satz}“ steht schon in loesungen")
                elif o == s["loesungen"][0]:
                    fehler.append(f"{sid}: „{satz}“ ist die erste (natürlichste) Lösung")
                elif o in orders:
                    fehler.append(f"{sid}: „{satz}“ doppelt")
                else:
                    orders.append(o)
            if orders:
                eintrag[feld] = orders
        listen = [set(eintrag.get(f, [])) for f in ("auch", "weniger", "gesprochen")]
        if listen[0] & listen[1] or listen[0] & listen[2] or listen[1] & listen[2]:
            fehler.append(f"{sid}: dieselbe Reihenfolge in zwei Listen (AUCH, WENIGER, GESPROCHEN)")
        out[sid] = eintrag
    return dict(sorted(out.items())), fehler


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    out, fehler = bauen()
    if fehler:
        sys.exit("\n".join(fehler))
    path = ROOT / "data" / "satzbau.json"
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace('},"', '},\n"') + "\n", encoding="utf-8")
    n_auch = sum(len(e.get("auch", [])) for e in out.values())
    n_weniger = sum(len(e.get("weniger", [])) for e in out.values())
    n_gespr = sum(len(e.get("gesprochen", [])) for e in out.values())
    print(f"{len(out)} Satzbau-Aufgaben: Rollen; {n_auch} weitere Reihenfolgen, {n_weniger} weniger übliche, "
          f"{n_gespr} nur gesprochen → {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
