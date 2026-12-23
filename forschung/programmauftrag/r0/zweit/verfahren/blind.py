"""Importiert Seitenurteile ohne Lesarten der anderen Erfassungen."""
import argparse
import csv
import hashlib
import io
import re
from collections import defaultdict
from pathlib import Path

HIER = Path(__file__).resolve().parent
FELDER = {z.split(";")[0] for z in (HIER / "felder").read_text(encoding="utf-8").splitlines()}
GRUPPEN = {"gruene": 1, "fdp": 1, "linke": 2, "union": 2, "afd": 3, "bsw": 3, "spd": 3}


def aufteilen(wort):
    if wort in {"K", "B", "X", "F"}:
        return []
    if not re.fullmatch(r"(?:[MZEAPW][A-Z]{2})+", wort):
        raise ValueError(f"Unbekannter Code {wort}")
    ergebnis = [wort[i:i+3] for i in range(0, len(wort), 3)]
    if not all(token[1:] in FELDER for token in ergebnis):
        raise ValueError(f"Unbekanntes Feld in {wort}")
    return ergebnis


def zuordnen(seiten, zeilen):
    ergebnis = {}
    gesehen = set()
    for zeile in zeilen:
        if not zeile.strip():
            continue
        nummer, *codes = zeile.split()
        nr = int(nummer)
        if nr in gesehen or nr not in seiten or len(codes) != len(seiten[nr]):
            raise ValueError(f"Seite {nummer} doppelt, unbekannt oder mit falscher Länge")
        gesehen.add(nr)
        for k, code in zip(seiten[nr], codes):
            aufteilen(code)
            ergebnis[k] = code
    if gesehen != seiten.keys():
        raise ValueError(f"Fehlende Seiten {seiten.keys() - gesehen}")
    return ergebnis


def lesen(ordner):
    soll = {name: wert for wert, name in (z.split() for z in
            (HIER / "eingang.sha256").read_text(encoding="utf-8").splitlines())}
    for name in ("felder", "hilfe.py"):
        if (ordner / name).read_bytes() != (HIER / name).read_bytes():
            raise ValueError(f"Veränderte Erfassungshilfe {name}")
    for partei, gruppe in sorted(GRUPPEN.items()):
        basis = ordner / partei
        for name in ("bogen.csv", "original.pdf"):
            if hashlib.sha256((basis / name).read_bytes()).hexdigest() != soll[f"{partei}/{name}"]:
                raise ValueError(f"Falscher Eingang {partei} {name}")
        seiten = defaultdict(list)
        with (basis / "bogen.csv").open(encoding="utf-8", newline="") as f:
            for z in csv.DictReader(f, delimiter=";"):
                seiten[int(z["PDF"])].append(z["Textteil"])
        urteile = zuordnen(seiten, (basis / "codes").read_text(encoding="utf-8").splitlines())
        notizen = defaultdict(list)
        for zeile in (basis / "notizen").read_text(encoding="utf-8").splitlines():
            if zeile.strip():
                k, notiz = zeile.split(maxsplit=1)
                if k not in urteile:
                    raise ValueError(f"Unbekannter Notizanker {k}")
                notizen[k].append(notiz)
        for k, code in sorted(urteile.items()):
            yield k, gruppe, code, " / ".join(notizen[k])


def export(ordner):
    tabelle = io.StringIO()
    writer = csv.writer(tabelle, delimiter=";", lineterminator="\n")
    writer.writerow(["Textteil", "Gruppe", "Code", "Notiz"])
    writer.writerows(lesen(ordner))
    return tabelle.getvalue().encode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path)
    pfad = parser.parse_args().ordner
    daten = export(pfad)
    (pfad / "zweit.csv").write_bytes(daten)
    print("Zweitcodierung", hashlib.sha256(daten).hexdigest())
