"""Quellenprüfung der Paarlöhne in Heft 4 der EVS 2018."""
from hashlib import sha256
from pathlib import Path
import re
from subprocess import check_output
import sys

ORT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ORT.parents[1]))
from bevoelkerung.steuer.quelle import KLASSEN, SHA
from programmauftrag.r1.pruefen import csv_bytes


def extrakt(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != SHA:
        raise ValueError("Andere Fassung von Heft 4")
    seiten = check_output(["pdftotext", "-layout", str(pdf), "-"]).decode().split("\f")
    for s, typ in [(115, "Paar"), (117, "PaarMitKind"), (119, "PK1"),
                   (121, "PK2"), (123, "PK3"), (125, "PK4+")]:
        zeilen = seiten[s-1].splitlines()
        def spalte(i, text):
            werte = re.split("  +", zeilen[i][77:].strip(" ."))
            if text not in zeilen[i] or len(werte) != 9:
                raise ValueError((s, i))
            return [x.replace(" ", "") for x in werte[1:]]
        for ab, a, b in zip(KLASSEN, spalte(18, "Haupteinkommens"), spalte(19, "Lebenspartner")):
            yield dict(Seite=s, Typ=typ, Ab=ab, Haupt=a, Partner=b)


if __name__ == "__main__":
    pfad = ORT/"loehne.csv"
    daten = csv_bytes(list(extrakt(Path(sys.argv[1]))))
    if "--schreiben" in sys.argv:
        pfad.write_bytes(daten)
    if pfad.read_bytes() != daten:
        raise ValueError("Abweichende Lohnangaben")
    print("EVS-Auszug bestätigt")
