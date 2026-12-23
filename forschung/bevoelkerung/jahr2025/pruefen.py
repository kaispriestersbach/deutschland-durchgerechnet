"""Steuer- und Transfervergleich bei identischen Regeln und wechselnder Datenbasis."""
import argparse
from dataclasses import asdict
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from bevoelkerung.jahr2025.modell import KDU_25, ORT, TYP, faktoren, staende
from bevoelkerung.steuer import pruefen as pr
from programmauftrag.r1.konten import fordere
from programmauftrag.r1.pruefen import csv_bytes

WEGE = (pr.FEST,) + pr.WEGE
POSTEN = ("Tarif", "Kapitalsteuer", "Soli", "Gutschrift", "Beiträge", "Kindergeld", "Klimageld",
          "Grundzahlung", "Wohngeld", "KiZ", "Preis", "Vermögensteuer")
SCHRITTE = ("2018", "Ströme", "Bestände", "Unterkunft", "2025")


def kontrollen(alt, neu):
    r = faktoren()
    for feld, anker in [("brutto", None), ("netto", "B6N"), ("erwerb", "D11"),
                        ("oeffentlich", None), ("vermoegenseinkommen", None), ("konsum", None),
                        ("wohnen", "CP04"), ("nahrung", "CP01"), ("geld", "F"),
                        ("immobilien", "Haus"), ("schulden", "F4"), ("bestand", None)]:
        def mittel(daten):
            paare = [(f.h.gewicht, getattr(f.h, feld)) for f in daten if getattr(f.h, feld) is not None]
            masse = sum(w for w, x in paare)
            return masse, sum(w*x for w, x in paare)/masse
        w, a = mittel(alt)
        v, b = mittel(neu)
        yield dict(Feld=feld, Gewicht_alt=w, Gewicht_neu=v, Alt=round(a, 2), Neu=round(b, 2),
                   Wachstum_pct=round(100*(b/a-1), 3), Reihe=anker,
                   Reihe_pct=round(float(100*(r[anker]-1)), 3) if anker else None)


def struktur(alt, neu):
    r = faktoren()
    for typ, code in TYP.items():
        a, b = [sum(f.h.gewicht for f in daten if f.h.typ == typ) for daten in (alt, neu)]
        yield dict(Typ=typ, Reihe=code, Faktor=round(float(r[code]), 6), Alt=a, Neu=b,
                   Alt_pct=round(100*a/sum(f.h.gewicht for f in alt), 3),
                   Neu_pct=round(100*b/sum(f.h.gewicht for f in neu), 3))


def auswerten(daten, m, kdu):
    return {f.h.id: (f, *pr.bewerten(f, m, kdu=kdu)) for f in daten}


def ids(lauf, weg, offen=False):
    partei = next(iter(pr.PARTEIEN))
    return {i for i, (f, status, z) in lauf.items()
            if (partei, weg) in z and
            (weg == pr.FEST or offen or status != "Fehlwert relevant")}


def ergebnis(lauf, auswahl, name, weg, p, offen=False):
    rows = [(f, z[p, weg]) for i, (f, status, z) in lauf.items() if i in auswahl]
    stufe = "Mit offenen Fällen" if offen else name
    z = pr.zusammenfassung(rows, stufe, weg, p, [])
    z["Stufe"] = name
    z["Anteil_pct"] = round(100*z["Gewicht"]/sum(f.h.gewicht for f, _, _ in lauf.values()), 3)
    if not offen:
        def mittel(felder):
            if rows[0][1][felder[0]] is None:
                return None
            betrag = sum(f.h.gewicht*sum(a[k] for k in felder) for f, a in rows)
            return round(betrag/(100*z["Gewicht"]), 2)

        z["Steuern_inkl_Gutschrift"] = mittel(("Tarif", "Kapitalsteuer", "Soli", "Gutschrift"))
        z["Bedarfsleistungen"] = mittel(("Grundzahlung", "Wohngeld", "KiZ"))
        for feld in POSTEN+("Staat", "Handel", "Bezug_alt", "Bezug_neu"):
            z[feld] = mittel((feld,))
        for f, a in rows:
            fordere(sum(a[k] or 0 for k in POSTEN) == a["Vorteil"] == -a["Staat"]-a["Handel"], f.h.id)
    return z


def tabellen():
    daten = staende()
    m = pr.Modell()
    m.w = pr.parameter(pr.register(), m.w)
    laeufe = {name: auswerten(faelle, m, KDU_25 if name in ("Unterkunft", "2025", "Lohnsumme") else pr.KDU)
              for name, faelle in daten.items()}
    alt, neu = laeufe["2018"], laeufe["2025"]
    t = dict(haushalte=[], struktur=list(struktur(daten["2018"], daten["2025"])),
             kontrolle=list(kontrollen(daten["2018"], daten["2025"])),
             vergleich=[], grenzen=[], zerlegung=[], lohnprobe=[], transfer=[])
    for i, (f, status, z) in neu.items():
        t["haushalte"].append(dict(Ursprung=f.quelle, Untergruppe=f.gruppe,
                                   Status_alt=alt[i][1], Status_neu=status, **asdict(f.h)))
        for (p, weg), a in z.items():
            if weg != pr.FEST and status != "Fehlwert relevant":
                t["transfer"].append(dict(ID=i, Partei=p, Weg=weg, Gewicht=f.h.gewicht,
                    **{k: a[k] for k in ("Bezug_alt", "Bezug_neu", "Grundzahlung", "Wohngeld", "KiZ",
                                         "Vorteil", "Staat", "Handel")}))
    for weg in WEGE:
        gemeinsam = set.intersection(*(ids(laeufe[k], weg) for k in SCHRITTE))
        probe = ids(neu, weg) & ids(laeufe["Lohnsumme"], weg)
        for p in pr.PARTEIEN:
            for name in ("2018", "2025"):
                lauf = laeufe[name]
                t["vergleich"].append(ergebnis(lauf, ids(lauf, weg), name, weg, p))
            if weg != pr.FEST:
                # Dieselben Fälle einschließlich derer mit unsicherem Zahlbetrag.
                breit = ids(alt, weg, True)
                for name in ("2018", "Unterkunft", "2025"):
                    fordere(breit == ids(laeufe[name], weg, True), "Andere Grundgesamtheit für die Grenzen")
                    t["grenzen"].append(ergebnis(laeufe[name], breit, name, weg, p, True))
            for name in SCHRITTE:
                t["zerlegung"].append(ergebnis(laeufe[name], gemeinsam, name, weg, p))
            for name in ("2025", "Lohnsumme"):
                t["lohnprobe"].append(ergebnis(laeufe[name], probe, name, weg, p))
    return t


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, rows in tabellen().items():
        ziel = ORT/"ergebnisse"/(name+".csv")
        if args.schreiben:
            ziel.parent.mkdir(exist_ok=True)
            ziel.write_bytes(csv_bytes(rows))
        fordere(ziel.read_bytes() == csv_bytes(rows), f"Abweichung bei {name}")
        print(name, len(rows))
