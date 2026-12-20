"""Reproduzierbarer Ausschnitt des Statistischen Berichts, keine eigene Projektion."""
import csv
from decimal import Decimal
from hashlib import sha256
from io import BytesIO, StringIO
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile


XLSX_SHA = "063e9ec2ba1ec355355da15c7933113a62a0d03e36a08f5cf7e58e21305b89d1"
CSV_SHA = "619e291c4bd2e881140cd6a6e3790ef881f746f35b864f02bb756779669aa6f6"
QUELLE = ("https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/"
          "Bevoelkerungsvorausberechnung/annahmen_ergebnisse_16te_kBv.html")
VARIANTEN = ("W1", "W2", "W3")
FELDER = ("variante", "jahr", "gesamt", "unter20", "20bis66", "ab67",
          "geboren", "gestorben", "wanderung")
ALTER = ("Insgesamt", "unter 20", "20 - 66", "67 und älter")


def fordere(ok, grund):
    if not ok:
        raise ValueError("G1 · " + grund)


def auszug(datei):
    """Diese Version verwendet csv-12421-b03 und csv-12421-01, Geschlecht insgesamt."""
    original = Path(datei).read_bytes()
    fordere(sha256(original).hexdigest() == XLSX_SHA, "Arbeitsmappe hat anderen Stand")
    resultate = {(w, j): {} for w in VARIANTEN for j in range(2024, 2046)}
    with ZipFile(BytesIO(original)) as archiv:
        strings = ["".join(el.itertext()) for el in
                   ElementTree.fromstring(archiv.read("xl/sharedStrings.xml"))]

        def zeilen(blatt):
            baum = ElementTree.fromstring(archiv.read(f"xl/worksheets/sheet{blatt}.xml"))
            for zeile in baum.findall(".//{*}row"):
                werte = []
                for zelle in zeile:
                    v = zelle.find("{*}v")
                    if v is not None:
                        s = strings[int(v.text)] if zelle.get("t") == "s" else v.text
                        werte.append(s.strip())
                if len(werte) >= 6 and werte[2] in ["G2-L2-" + w for w in VARIANTEN]:
                    key = (werte[2][-2:], int(werte[3]))
                    if key in resultate:
                        yield resultate[key], werte[4], werte[5:]

        def personen(zahl):
            # Zehntel Tausend, einschließlich binärer Darstellungsreste im XLSX.
            return round(Decimal(zahl) * 10) * 100

        for ziel, gruppe, werte in zeilen(19):
            if gruppe in ALTER:
                ziel[FELDER[2 + ALTER.index(gruppe)]] = personen(werte[0])
        for ziel, gruppe, werte in zeilen(25):
            if gruppe == "i":
                ziel.update(geboren=personen(werte[0]), gestorben=personen(werte[1]),
                            wanderung=personen(werte[3]))
    ausgabe = StringIO()
    writer = csv.DictWriter(ausgabe, fieldnames=FELDER, lineterminator="\n")
    writer.writeheader()
    for (w, j), daten in resultate.items():
        fordere(set(daten) == set(FELDER[2:]), "Unvollständige Quelle")
        writer.writerow(dict(daten, variante=w, jahr=j))
    return ausgabe.getvalue()


def lese(datei=None):
    csv_text = Path(__file__).with_name("q30.csv").read_text(encoding="utf-8")
    fordere(sha256(csv_text.encode()).hexdigest() == CSV_SHA, "Q30-Ausschnitt verändert")
    if datei is not None:
        fordere(auszug(datei) == csv_text, "Q30-Abgleich abweichend")
    daten = {w: {} for w in VARIANTEN}
    for r in csv.DictReader(StringIO(csv_text)):
        daten[r["variante"]][r["jahr"]] = {k: int(r[k]) for k in FELDER[2:]}
    return daten
