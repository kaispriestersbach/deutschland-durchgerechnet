"""Vergleich der Wohngeldformel mit veröffentlichten Tabellen, ohne Antragsprüfung."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from subprocess import check_output

from .transfers import wohngeld

# BMUB, Wohngeld 2016/2017, 2. Auflage, S. 16–19. Zeilen nach Mietenstufe,
# Spalten für ein bis drei Personen. Monatliches Gesamteinkommen in Euro.
ORIENTIERUNG = ((855, 1166, 1427), (892, 1216, 1483), (923, 1262, 1534),
                (955, 1307, 1585), (986, 1350, 1635), (1010, 1384, 1672))


def grenzen():
    ergebnisse = []
    for stufe, zeile in enumerate(ORIENTIERUNG, 1):
        for n, angabe in enumerate(zeile, 1):
            # Miete oberhalb aller Höchstbeträge. Letztes positives Ergebnis bei ganzen Euro.
            unten, oben = 0, 3000
            while oben-unten > 1:
                y = (oben+unten)//2
                if wohngeld(2016, n, stufe, 100000, y*100):
                    unten = y
                else:
                    oben = y
            ergebnisse.append(dict(stufe=stufe, n=n, tabelle_euro=angabe,
                                     modell_euro=unten, differenz_euro=unten-angabe))
    return ergebnisse


def tabelle(datei):
    if sha256(datei.read_bytes()).hexdigest() != "a596c74f41418a2121061ea54a835a1cd8f2b00f9ee8dc901b7a2fe644bd3061":
        raise ValueError("Unbekannte Fassung der Wohngeldtabelle")
    text = check_output(["pdftotext", "-f", "1", "-l", "1", "-raw", str(datei.resolve()), "-"]).decode()
    # Linker Block, Spalten 1–14. Gedruckte Leerzellen stehen links vor dem ersten Betrag.
    zeilen = re.findall(r"^(\d+) - (\d+)([ 0-9]*)$", text, re.M)
    if [int(y) for _, y, _ in zeilen[:44]] != list(range(210, 641, 10)):
        raise ValueError("Spalten oder Zeilen der Wohngeldtabelle unvollständig")
    eintraege = []
    for _, ende, roh in zeilen[:44]:
        werte = list(map(int, roh.split()))
        if len(werte) > 14:
            raise ValueError("Zu viele Spalten")
        for miete, zahlung in zip(range(50, 181, 10), [0]*(14-len(werte))+werte):
            ist = wohngeld(2015, 1, 1, miete*100, int(ende)*100)
            eintraege.append(dict(miete_euro=miete, einkommen_euro=int(ende),
                                  tabelle_cent=zahlung*100, modell_cent=ist))
    if sum(bool(z["tabelle_cent"]) for z in eintraege) != 414:  # Anzahl im Original
        raise ValueError("Textauszug unvollständig")
    return eintraege


def bericht(datei=None):
    werte = grenzen()
    daten = dict(empirisch=None, freigabe=False, tabelle_2015=None,
                 orientierung_2016=dict(n=len(werte), werte=werte,
                                        abweichungen=sum(z["differenz_euro"] != 0 for z in werte)))
    if datei is not None:
        zellen = tabelle(datei)
        anders = [z for z in zellen if z["tabelle_cent"] != z["modell_cent"]]
        daten["tabelle_2015"] = dict(n=len(zellen), abweichungen=len(anders), details=anders)
    return daten


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tabelle", type=Path)
    print(json.dumps(bericht(parser.parse_args().tabelle), indent=2, ensure_ascii=False))
