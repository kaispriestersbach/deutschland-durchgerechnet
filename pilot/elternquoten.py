"""Mikrozensus 2022 · getrennte Bezugsgruppen, ohne Verbindung zu Modellfällen."""
import argparse
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
import subprocess

SHA = "318107bb8cd66754f527f250f9d47a68256feea27ac599e95b11f9b1f74e09eb"
URL = "https://www.destatis.de/DE/Methoden/WISTA-Wirtschaft-und-Statistik/2023/04/erwerbstaetigkeit-arbeitszeit-042023.pdf?__blob=publicationFile&v=5"
# Zehntelprozent, erst Mütter, dann Väter. Tabelle 3 je Vollzeit vor Teilzeit.
T2 = {"Insgesamt": (693, 918), "unter 1 Jahr": (132, 867),
      "1 bis unter 2 Jahre": (462, 905), "2 bis unter 3 Jahre": (638, 920),
      "3 bis unter 6 Jahre": (729, 926), "6 bis unter 10 Jahre": (799, 930),
      "10 bis unter 15 Jahre": (831, 926), "15 bis unter 18 Jahre": (843, 926)}
T3 = {"Insgesamt": (325, 675, 923, 77), "unter 3 Jahren": (303, 697, 921, 79),
      "3 bis unter 6 Jahre": (270, 730, 915, 85), "6 bis unter 10 Jahre": (292, 708, 918, 82),
      "10 bis unter 15 Jahre": (358, 642, 930, 70), "15 bis unter 18 Jahre": (405, 595, 934, 66)}


def abgleich(datei):
    if hashlib.sha256(datei.read_bytes()).hexdigest() != SHA:
        raise ValueError("Andere Publikationsfassung")
    for seite, tabelle in ((6, T2), (8, T3)):
        seite = str(seite)
        text = subprocess.check_output(["pdftotext", "-layout", "-f", seite, "-l", seite,
                                       datei, "-"]).decode("utf-8")
        for gruppe, soll in tabelle.items():
            zahl = r"\s+([0-9]+,[0-9])"
            muster = re.escape(gruppe) + zahl * len(soll) + r"[ \t]*$"
            zeilen = re.findall(muster, text, re.M)
            if len(zeilen) != 3 or tuple(int(x.replace(",", "")) for x in zeilen[-1]) != soll:
                raise ValueError(f"Tabelle mit drei Zeitständen prüfen · {gruppe}")


def zeile(alter, rolle):
    i = ("Mutter", "Vater").index(rolle)
    e = T2.get(alter, (None, None))[i]
    volle, teil = T3.get(alter, (None,) * 4)[2*i:2*i+2]
    if e is None and teil is None:
        raise ValueError("Unbekannte Gruppe")
    if teil is not None and volle + teil != 1000:
        raise ValueError("Arbeitszeitanteile widersprechen sich")
    produkt = None
    if e is not None and teil is not None:
        # Prozente × Prozente / 100, nach außen auf 0,001 Prozentpunkte gerundet.
        niedrig = (2*e - 1) * (2*teil - 1)
        hoch = (2*e + 1) * (2*teil + 1)
        produkt = {"prozent": str(Decimal(e * teil) / 10000),
                   "nur_druckrundung": [str(Decimal(niedrig // 40) / 1000),
                                        str(Decimal((hoch + 39) // 40) / 1000)]}
    return {"gruppe": rolle, "juengstes_kind": alter, "erwerb_zehntelprozent": e,
            "teilzeit_unter_erwerbstaetigen_zehntelprozent": teil,
            "teilzeit_unter_allen": produkt,
            "grund": None if produkt else "Altersgruppen passen nicht zusammen"}


def bericht():
    return {"quelle": URL, "jahr": 2022, "verwendung": "Deskriptiver Vergleich",
            "kalibrierung": False, "hochrechnung": False, "unabhaengige_validierung": False,
            "referenzen": [zeile(a, r) for a in dict.fromkeys([*T2, *T3]) for r in ("Mutter", "Vater")]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, help="Optionaler Quellenabgleich mit Poppler")
    args = parser.parse_args()
    if args.pdf:
        abgleich(args.pdf)
    print(json.dumps(bericht(), indent=2, ensure_ascii=False))
