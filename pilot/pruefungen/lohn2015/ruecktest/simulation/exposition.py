"""Viergruppenprüfung für die F1-Chronik. Künstliche Gegenproben und leere Erhebungsbögen."""
import argparse
import csv
from datetime import date
from fractions import Fraction
from hashlib import sha256
from io import StringIO
import json
from math import ceil
from pathlib import Path

from . import ereignisse as e

FRUEH = Path(__file__).with_name("vorereignisse.json")
GRUPPEN = ("markt1_ziel", "markt1_vergleich", "markt2_ziel", "markt2_vergleich")
BASIS = ("2013-09-30", "2013-10-31")
FELDER = ("vorstand", "gesamt", "exponiert", "unbekannt")


def chronik():
    """Beide Dateien getrennt prüfen. Der Datenstand des früheren Schocktests bleibt erhalten."""
    voll = e.laden()
    alt = json.loads(FRUEH.read_bytes(), object_pairs_hook=e._eindeutig)
    if not isinstance(alt, list) or not alt:
        raise ValueError("Leere Chronik")
    for x in alt:
        if set(x) != e.FELDER or x["kanal"] not in ("zins", "handel", "flut"):
            raise ValueError("Ereignisfelder oder Kanal unpassend")
        for feld in e.FELDER - {"grenze_cent"}:
            if not isinstance(x[feld], str) or not x[feld].strip():
                raise ValueError("Fehlender Text")
        for feld in ("datum", "belegt_am"):
            d = x[feld]
            if date.fromisoformat(d).isoformat() != d or d > e.STICHTAG:
                raise ValueError("Unzulässiges Datum")
        if (x["datum"] < "2012-10-01" or x["grenze_cent"] is not None
                or x["achse"] not in e.ACHSEN or not x["quelle"].startswith("https://")
                or not x["id"].isascii() or not x["id"].replace("_", "").isalpha()):
            raise ValueError("Ungültiger Eintrag oder vorweggenommene Wirkung")
    if len({x["id"] for x in alt+voll}) != len(alt)+len(voll):
        raise ValueError("Doppelte Ereigniskennung")
    return sorted(alt+voll, key=lambda x: (x["datum"], x["id"]))


def _zeitpunkt(basis, ereignis):
    if basis not in BASIS or date.fromisoformat(ereignis).isoformat() != ereignis:
        raise ValueError("Unzulässiger Ausgangsmonat oder Ereignistag")
    return min(basis[:7]+"-01", ereignis)


def grenzen(gruppen, basis, ereignis, betrag_cent):
    """Extrema über alle vier Anteilsintervalle. Integergewichte in gleicher Skalierung je Gruppe."""
    grenze = _zeitpunkt(basis, ereignis)
    if set(gruppen) != set(GRUPPEN):
        raise ValueError("Vier festgelegte Gruppen erwartet")
    if betrag_cent is not None and (type(betrag_cent) is not int or betrag_cent < 0):
        raise ValueError("Unzulässige Obergrenze")
    unten = oben = faktor = Fraction(0)
    for name, vorzeichen in zip(GRUPPEN, (1, -1, -1, 1)):
        z = gruppen[name]
        if set(z) != set(FELDER):
            raise ValueError("Nur Vordaten und Gruppensummen zulässig")
        tag, n, ja, fehlt = (z[k] for k in FELDER)
        if (not isinstance(tag, str) or date.fromisoformat(tag).isoformat() != tag or tag >= grenze
                or any(type(x) is not int for x in (n, ja, fehlt))
                or n <= 0 or min(ja, fehlt) < 0 or ja+fehlt > n):
            raise ValueError("Ungültiger Vorstichtag oder inkonsistente Gruppengewichte")
        a, b = Fraction(ja, n), Fraction(ja+fehlt, n)
        unten += a if vorzeichen > 0 else -b
        oben += b if vorzeichen > 0 else -a
        faktor += b
    def euro(x):
        return None if betrag_cent is None else ceil(x*betrag_cent)
    return dict(kontrast=[str(unten), str(oben)], verschieden_faktor=str(faktor),
                gleich_cent=euro(max(abs(unten), abs(oben))), verschieden_cent=euro(faktor))


def auftrag(basis):
    ereignisse = chronik()
    puffer = StringIO()
    t = csv.writer(puffer, delimiter="\t", lineterminator="\n")
    t.writerow(("id", "datum", "belegt_am", "zeitlage", "beleg_bis_2014", "achse", "gruppe",
                "vorstand_strikt_vor", *FELDER, "nachweis_anteil", "kanalgrenze_cent",
                "nachweis_grenze", "ueberschneidungen", "zweitpruefung", "quelle"))
    for x in ereignisse:
        lage = ("vor_oder_in_B" if x["datum"] <= basis else
                "bis_wissensschluss" if x["datum"] <= e.STICHTAG else "pruefzeitraum")
        for g in GRUPPEN:
            t.writerow((x["id"], x["datum"], x["belegt_am"], lage,
                        int(x["belegt_am"] <= e.STICHTAG), x["achse"], g,
                        _zeitpunkt(basis, x["datum"]), *[""]*(len(FELDER)+5), x["quelle"]))
    return puffer.getvalue()


def laufen(ziel):
    daten = chronik()
    ziel.mkdir(parents=True, exist_ok=True)
    dateien = {p.name: sha256(p.read_bytes()).hexdigest() for p in (FRUEH, e.REGISTER, Path(__file__))}
    for b in BASIS:
        name = f"pruefung-{b}.tsv"
        dateien[name] = e.sichern(ziel/name, auftrag(b).encode())
    beispiele = {}
    for fehlt in (0, 10, 40):
        gruppen = {g: dict(vorstand="2013-08-31", gesamt=100, exponiert=a, unbekannt=fehlt)
                   for g, a in zip(GRUPPEN, (60, 20, 30, 10))}
        beispiele[str(fehlt)] = grenzen(gruppen, BASIS[0], "2014-01-01", 5000)
    bericht = dict(freigabe=False, empirisch=None, unabhaengig_geprueft=False,
                   anzahl=len(daten), belege_bis_2014=[x["id"] for x in daten if x["belegt_am"] <= e.STICHTAG],
                   grenzen_offen=[x["id"] for x in daten if x["grenze_cent"] is None],
                   sha256=dateien, kuenstliche_anteile=beispiele)
    e.sichern(ziel/"bericht.json", (json.dumps(bericht, indent=2)+"\n").encode())
    return bericht


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    laufen(parser.parse_args().ausgabe)
