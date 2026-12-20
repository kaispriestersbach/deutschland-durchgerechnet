"""Vergleich der Stundenstruktur zweier veröffentlichter Jobgruppen, keine Wirkungszahl."""
import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import subprocess

URL = "https://www.destatis.de/DE/Methoden/WISTA-Wirtschaft-und-Statistik/2018/05/einfluss-mindestlohns-052018.pdf?__blob=publicationFile"
SHA = "2b131f470cfe8dc576f98b0d557f11fe096cbc5a8424c77872afea5ad0b7df4b"
# Tabelle 3. Jeweils insgesamt, Vollzeit, Teilzeit, Minijob. April 2014 und April 2015.
JOBS_TSD = [(3974, 884, 880, 2209), (1907, 322, 500, 1085)]
STUNDEN_ZEHNTEL = [(192, 401, 238, 90), (171, 363, 242, 82)]


def abgleich(datei):
    if sha256(datei.read_bytes()).hexdigest() != SHA:
        raise ValueError("Geänderte Veröffentlichung")
    text = subprocess.check_output(["pdftotext", "-layout", "-f", "6", "-l", "6",
                                    datei, "-"]).decode("utf-8").split("Tabelle 3")[-1]
    daten = []
    for zeile in text.splitlines():
        if zeile.startswith(("Jobs insgesamt", "stunden je Woche", "Vollzeit (", "Teilzeit (",
                             "entlohnte Beschäftigung)")):
            spalten = re.split("  +", zeile.strip())[1:]
            if len(spalten) != 12:
                raise ValueError("Neue Tabelleneinteilung")
            daten.append([int(spalten[i].replace(" ", "").replace(",", "")) for i in (0, 3)])
    if len(daten) != 11 or list(zip(*daten[:4])) != JOBS_TSD or list(zip(*daten[-4:])) != STUNDEN_ZEHNTEL:
        raise ValueError("Werte aus Tabelle 3 prüfen")


def zerlegen(jobs, stunden):
    if any(len(x) != 3 or min(x) <= 0 for x in jobs) or any(len(x) != 3 for x in stunden):
        raise ValueError("Drei besetzte Gruppen erforderlich")
    a, b = [[Fraction(n, sum(jahr)) for n in jahr] for jahr in jobs]
    h, k = stunden
    mittel = lambda w, x: sum(p*t for p, t in zip(w, x))
    start, ende = mittel(a, h), mittel(b, k)
    nur_stunden = mittel(a, k) - start, ende - mittel(b, h)
    nur_anteile = mittel(b, h) - start, ende - mittel(a, k)
    return dict(vorher=start, nachher=ende, differenz=ende-start,
                stunden=sum(nur_stunden)/2, anteile=sum(nur_anteile)/2)


def rechnung(ecken=None):
    ecken = iter([0]*12 if ecken is None else ecken)
    jobs = [[2*n+next(ecken) for n in x[1:]] for x in JOBS_TSD]
    std = [[Fraction(2*h+next(ecken), 20) for h in x[1:]] for x in STUNDEN_ZEHNTEL]
    return zerlegen(jobs, std)


def bericht():
    punkt = rechnung()
    if punkt["stunden"] + punkt["anteile"] != punkt["differenz"]:
        raise ValueError("Zerlegung unvollständig")
    # Je Tabellenzelle einzeln eine linear gebrochene Funktion ohne Polstelle.
    grenzen = {k: [v, v] for k, v in punkt.items()}
    for ecke in product((-1, 1), repeat=12):
        for k, v in rechnung(ecke).items():
            lo, hi = grenzen[k]
            grenzen[k] = [min(lo, v), max(hi, v)]
    return {"quelle": URL, "zeit": ["April 2014 unter 8,50 €", "April 2015 von 8,45 bis 8,54 €"],
            "einheit": "bezahlte Stunden je Woche und Job", "kausale_wirkung": None,
            "abweichung_zeilensumme_tausend": [sum(x[1:])-x[0] for x in JOBS_TSD],
            "werte": {k: {"mittelwert": float(v), "nur_druckrundung": list(map(float, grenzen[k]))}
                      for k, v in punkt.items()}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path)
    args = parser.parse_args()
    if args.pdf:
        abgleich(args.pdf)
    print(json.dumps(bericht(), indent=2, ensure_ascii=False))
