"""Erneuter Auszug aus der amtlichen PDF mit pdftotext -layout (optional)."""
import argparse
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
import re
from subprocess import check_output

ORT = Path(__file__).resolve().parent
SHA = "ca43ac6eea91804b2a68d25e4e0e25fa70ab1091780ebdd60aa6aaf780fde613"
KLASSEN = (0, 900, 1300, 1500, 2000, 2600, 3600, 5000)


def extrakt(pdf, schreiben=False):
    if sha256(pdf.read_bytes()).hexdigest() != SHA:
        raise ValueError("Andere Fassung von EVS 2018, Heft 4")
    seiten = check_output(["pdftotext", "-layout", str(pdf), "-"]).decode().split("\f")

    def zeile(s, i):
        text = seiten[s-1].splitlines()[i]
        werte = re.split("  +", text[77:].strip(" ."))
        if len(werte) != 9:
            raise ValueError((s, i, text))
        return [v.replace(" ", "") for v in werte]

    def ausgabe(name, teile):
        buf = StringIO()
        out = csv.writer(buf, delimiter=";", lineterminator="\n")
        out.writerow("Seite Gruppe Ab Erfasst Tausend Erwerb Kapital Oeffentlich ALGII Kindergeld Brutto Netto".split())
        for s, gruppe, j, ab in teile:
            out.writerow([s, gruppe, ab] + [zeile(s, i)[j] for i in (10, 11, 15, 21, 25, 34, 37, 59)]
                         + [zeile(s+1, 13)[j]])
        ziel = ORT/(name+".csv")
        if schreiben:
            ziel.write_bytes(buf.getvalue().encode())
        if ziel.read_bytes() != buf.getvalue().encode():
            raise ValueError(name)
        print(name, "entspricht der PDF")

    gruppen = {101: "F", 103: "M", 107: "AE1", 109: "AE2", 111: "AE3+",
               119: "PK1", 121: "PK2", 123: "PK3", 125: "PK4+"}
    ausgabe("untergruppen", ((s, g, j, ab) for s, g in gruppen.items()
                             for j, ab in enumerate(KLASSEN, 1)))
    ausgabe("vergleich", [(29, "F", 3, ""), (29, "M", 2, ""), (31, "AE1", 3, ""),
                           (31, "AE2+", 4, ""), (31, "PK1", 6, ""), (31, "PK2", 7, ""),
                           (31, "PK3+", 8, "")])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    extrakt(args.pdf, args.schreiben)
