"""Reproduktion der Fallanalyse und Prüfung mit ausschließlich synthetischen Testdaten."""
import argparse
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
import sys

ORT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ORT.parents[2]))

from programmauftrag.r1.konten import fordere
from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.familien.diagnose import bilanz, diagnose, ifo_bruecke
from programmauftrag.r2.familien.empirisch import auswerten

PROBEN = {
    "SOEP41": ("soep_probe.csv", "baebf10754b8703ae0c22245a26120d0bbf17a17b2d467af8eb324066eaa5a55"),
    "PASS18": ("pass_probe.csv", "51746d2fdf902ee60b93eb00c719bf12d84d8313712c8e679de25bd3b53134e9"),
}


def tabellen():
    faelle = list(diagnose())
    offen = sorted((z for z in faelle if z["Rest"] is not None
                    and (abs(z["Rest"]) >= 500 or z["Vorzeichenwechsel"])),
                   key=lambda z: -abs(z["Rest"]))
    with (ORT/"befunde.csv").open(encoding="utf-8") as f:
        notizen = list(csv.DictReader(f, delimiter=";"))
    def schluessel(z):
        return z["Abb"], int(z["Brutto"]), z["Partei"]
    fragen = {schluessel(z): z for z in notizen}
    fordere(len(fragen) == len(notizen) and fragen.keys() == set(map(schluessel, offen)),
            "Auffällige Fälle und Befunde weichen ab")
    offen = [dict(**z, **{k: fragen[schluessel(z)][k]
                          for k in ("Prüfpunkt", "Beobachtung", "Offen")}) for z in offen]
    tab = dict(faelle=faelle, bilanz=list(bilanz(faelle)), ifo=list(ifo_bruecke()),
               auffaellig=offen)
    for studie, (name, pruefwert) in PROBEN.items():
        daten = (ORT/name).read_text(encoding="utf-8")
        fordere(sha256(daten.encode()).hexdigest() == pruefwert, "Synthetische Eingabe verändert")
        status, ergebnis = auswerten(StringIO(daten), studie)
        fordere(sum(z["N"] for z in status) == 5 and len(ergebnis) == 36, "Schnittstellentest")
    return tab


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, zeilen in tabellen().items():
        pfad = ORT/"ergebnisse"/(name+".csv")
        daten = csv_bytes(zeilen)
        if args.schreiben:
            pfad.parent.mkdir(exist_ok=True)
            pfad.write_bytes(daten)
        fordere(pfad.read_bytes() == daten, f"Veraltete Fallanalyse {name}")
        print(f"R2 Familien · {name} · {len(zeilen)} Kombinationen")
    print("Zwei synthetische Schnittstellentests. Keine empirische Freigabe.")


if __name__ == "__main__":
    main()
