"""Zweite Rechnung auf den eigenen, separat abgegrenzten R2-Profilen."""
import csv
import hashlib
import io
from collections import defaultdict
from pathlib import Path

from .basis import ORT, PAKETE, lesen, pruefe

STAND = "da3381bebad6a82eb5d2914d19d02105d0082697"
DATEI = "forschung/programmauftrag/r2/abgleich/ergebnisse/profile.csv"
PRUEFSUMME = "70bbe81a570cd47ea213347da150bc1b1f729e62fbf4d52fa52fa348496f5f87"
VERGLEICH = {"ifo fest": 172, "Programm fest": 172, "Vollbezug": 96, "Vorrang": 96,
             "Vorrang Lohnindex": 96}


def auszug(roh):
    """Erneuerung aus dem eingefrorenen R2-Stand ohne Netzverbindung."""
    pruefe(hashlib.sha256(roh).hexdigest() == PRUEFSUMME, "Anderer R2-Stand")
    basis, daten = {}, {}
    for z in csv.DictReader(io.StringIO(roh.decode("utf8")), delimiter=";"):
        lauf, p, nr = z["Lauf"], z["Partei"], z["ID"]
        if lauf not in VERGLEICH:
            continue
        vor, staat, handel = (int(z[k]) for k in ("Vorteil", "Staat", "Handel"))
        pruefe(vor+staat+handel == 0, "R2-Saldo")
        schluessel = (lauf, nr)
        wert = (z["Typ"], z["Gewicht"], z["Netto"])
        pruefe(basis.setdefault(nr, wert) == wert, "Geänderte Ausgangsgewichte")
        gruppe = daten.setdefault(schluessel, {})
        pruefe(p not in gruppe, "Doppelte Ausgabe")
        gruppe[p] = (vor, staat)
    f = io.StringIO()
    w = csv.writer(f, delimiter=";", lineterminator="\n")
    w.writerow(["Lauf", "ID", "Typ", "Gewicht", "Netto"] +
               [p+"_"+k for p in PAKETE for k in ("Vorteil", "Staat")])
    for (lauf, nr), datenreihe in daten.items():
        w.writerow([lauf, nr, *basis[nr], *(n for p in PAKETE for n in datenreihe[p])])
    return f.getvalue()


def gegenprobe():
    """Gemeinsame Fälle, ohne Hochrechnung. Ausgangsnetto dient als Umlageschlüssel."""
    daten = defaultdict(dict)
    for z in lesen("profile.csv"):
        teile = daten[z["Lauf"]]
        pruefe(z["ID"] not in teile and int(z["Gewicht"]) > 0, "R2-Gewicht oder Duplikat")
        teile[z["ID"]] = z
    pruefe({k: len(v) for k, v in daten.items()} == VERGLEICH and
           daten["ifo fest"].keys() == daten["Programm fest"].keys() and
           daten["Vollbezug"].keys() == daten["Vorrang"].keys() ==
           daten["Vorrang Lohnindex"].keys() <= daten["Programm fest"].keys(), "Gemeinsame Profile")
    for k in VERGLEICH:
        h = list(daten[k].values())
        masse = sum(int(r["Gewicht"]) for r in h)
        netto = sum(int(r["Gewicht"])*int(r["Netto"]) for r in h)
        for p in PAKETE:
            v = [int(r[p+"_Vorteil"]) for r in h]
            saldo = sum(int(r["Gewicht"])*int(r[p+"_Staat"]) for r in h)
            for anteil in (0., .5, 1.):
                satz = max(0., -saldo*anteil/netto)
                ende = [x-satz*int(r["Netto"]) for r, x in zip(h, v)]
                mw = sum(int(r["Gewicht"])*x for r, x in zip(h, ende))/masse/100
                verlust = sum(int(r["Gewicht"]) for r, x in zip(h, ende) if x < -.0001)
                yield dict(lauf=k, partei=p, anzahl=len(h), anteil=anteil, netto=netto/masse/100,
                           nach=mw, negativ=100*verlust/masse, satz=100*satz,
                           staat=(saldo+satz*netto)/masse/100)


if __name__ == "__main__":
    import sys
    roh = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else sys.stdin.buffer.read()
    (ORT/"profile.csv").write_text(auszug(roh), encoding="utf8")
