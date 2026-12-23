"""Reproduzierbare Tabellen für die getrennten empirischen Gegenproben zu #81."""
import argparse
from math import fsum
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from programmauftrag.r1.konten import fordere
from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.modell import Modell
from programmauftrag.r2.kalibrierung import proben as p, verteilung as v


def kontrollen():
    def pruefe(quelle, feld, ziel, ist, toleranz):
        fordere(abs(ziel-ist) <= toleranz, f"{quelle} {feld} weicht ab")
        return dict(Quelle=quelle, Größe=feld, Publiziert=ziel, Rekonstruiert=round(ist, 4),
                    Abweichung=round(ist-ziel, 4), Prüftoleranz=toleranz)

    # Gesamtzeile abzüglich der ersten (nicht positiven) Klasse.
    for n, anzahl, zve, steuer in [(1, 25559198-513802, 646562482+1261404, 130807253-269815),
                                  (2, 15571427-111657, 846890941+647477, 187686757-199989)]:
        daten = [z for z in v.lesen("steuer") if z["Faktor"] == n]
        fordere(len(daten) == 23, "Steuerklassen")
        for feld, ziel in [("Fälle", anzahl), ("ZVE_Tausend", zve), ("Steuer_Tausend", steuer)]:
            yield pruefe("ESt 2018 Faktor "+str(n), feld, ziel, sum(z[feld] for z in daten),
                         0 if feld == "Fälle" else 4)
    for feld, ziel in [("Tausend", 40683), ("Allein", 17067), ("Ruhestand", 12344)]:
        yield pruefe("EVS 2018", feld, ziel, sum(z[feld] for z in v.EVS), 2)
    for feld, ziel in [("Nahrung_Getränke", 316), ("Verpflegung", 123), ("Konsum", 2704)]:
        ist = sum(z["Tausend"]*z[feld] for z in v.EVS)/sum(z["Tausend"] for z in v.EVS)
        yield pruefe("EVS 2018", feld, ziel, ist, 1)
    for feld, ziel in [("Brutto", 61100), ("Nettovermögen", 316500)]:
        yield pruefe("PHF 2021", feld, ziel, fsum(x.masse*x.euro for x in v.rand(feld)), 500)


def vergleich(name, a, b, matrix, eigen, quer):
    ziele = v.zielwerte(eigen, quer)
    for g, (mittel, median) in enumerate(v.pruefwerte(matrix, a, b)):
        z = v.PHF[g]
        m = z["Median_"+quer]
        yield dict(Verknüpfung=name, Merkmal=quer, Bis=z["Bis"], Quelle_Mittel=z[quer],
                   Ziel_Mittel=round(ziele[g], 3), Modell_Mittel=round(mittel, 3),
                   Fehler_Mittel=round(mittel-ziele[g], 3) or 0., Quelle_Median=m,
                   Modell_Median=round(median, 2), Fehler_Median=round(median-m, 2))


def spitze(name, a, b, matrix):
    def kennzahlen(punkte, grenze):
        gesamt = fsum(x.masse*x.euro for x in punkte)
        oben = fsum(x.masse*x.euro for x in punkte if x.von >= grenze)
        gini = fsum(x.masse*x.euro*((x.bis+x.von)/100-1) for x in punkte)/gesamt
        return p.anteil(oben, gesamt), round(gini, 5)

    for top in p.TOP:
        grenze = 100-top
        verm, gv = kennzahlen(a, grenze)
        brutto, ge = kennzahlen(b, grenze)
        beide = fsum(w for x, row in zip(a, matrix) if x.von >= grenze
                     for y, w in zip(b, row) if y.von >= grenze)
        yield dict(Verknüpfung=name, Obere_pct=top, Vermögensanteil_pct=verm,
                   Bruttoanteil_pct=brutto, Überschneidung_pct=p.anteil(beide, top/100),
                   Gini_Vermögen=gv, Gini_Brutto=ge)


def tabellen():
    w = Modell().w
    tab = dict(kontrollen=list(kontrollen()), ruecktest=list(p.ruecktest()),
               tarif=list(p.steuerprobe(w)), preise=list(p.warenkorb(w)),
               gewichte=[], abgleich=[], spitze=[], direkt=[], nachprobe=[], nachprobe_spitze=[])
    for name in [*v.SPITZEN, "unabhängig", "einseitig"]:
        a, b, matrix = v.rechnen(name) if name in v.SPITZEN else v.rechnen("mittel", name)
        for x, row in zip(a, matrix):
            for y, gewicht in zip(b, row):
                tab["gewichte"].append(dict(Verknüpfung=name, V_bis=x.bis, E_bis=y.bis,
                                            Nettovermögen=round(x.euro, 4), Brutto=round(y.euro, 4),
                                            Gewicht=format(gewicht, ".9g")))
        tab["abgleich"].extend(vergleich(name, a, b, matrix, "Brutto", "Brutto_nach_Vermögen"))
        tab["abgleich"].extend(vergleich(name, b, a, v.transponiere(matrix),
                                        "Nettovermögen", "Vermögen_nach_Brutto"))
        tab["spitze"].extend(spitze(name, a, b, matrix))
        varianten = ["Standard"]
        if name == "mittel":
            tab["gruppen"] = list(p.gruppen(a, b, matrix, w))
            varianten += ["ohne Ertrag", "hoher Ertrag", "Paar", "nur privat"]
            for grenze in (99.9, 99.999):
                stress = v.nachprobe(a, b, matrix, grenze)
                titel = "Ex post ab "+str(grenze)
                tab["nachprobe_spitze"].extend(spitze(titel, *stress))
                tab["nachprobe"].extend(p.verteilung(*stress, w, titel))
        for variante in varianten:
            tab["direkt"].extend(p.verteilung(a, b, matrix, w, name, variante))
    return tab


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    ort = v.ORT / "ergebnisse"
    if args.schreiben:
        ort.mkdir(exist_ok=True)
    for name, daten in tabellen().items():
        pfad = ort / (name+".csv")
        inhalt = csv_bytes(daten)
        if args.schreiben:
            pfad.write_bytes(inhalt)
        fordere(pfad.read_bytes() == inhalt, "Abweichung "+str(pfad))
    print("R2 · PHF, Steuerstatistik und EVS reproduziert. Spitzenanteile nur Szenarien.")


if __name__ == "__main__":
    main()
