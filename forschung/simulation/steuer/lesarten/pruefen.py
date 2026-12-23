"""Statische Regelvergleiche nachrechnen und mit dem vierten Lauf abgleichen."""
import argparse
import json
from itertools import permutations
from math import fsum
from pathlib import Path

from ..bestand import ORT as STEUER, lesen
from ..pruefen import tabelle
from ..regeln import FELDER, fordere
from ..spitze.modell import antragsmodell
from ..ueberleitung.abgleich import modell
from ..vergleich import ALLE, PARTEIEN, lauf, raenge, referenzzeilen, summen
from .modell import PROBEN, REGELN, mehrbetrag, szenarien

ORT = Path(__file__).resolve().parent


def rechnen():
    q = antragsmodell()
    daten = modell()[0]
    fordere(len(daten) == len({h.id for h in daten}) == 20097, "Bevölkerung aus Lauf 4")
    zeilen = list(raenge(list(referenzzeilen(daten, q))))
    ergebnis = {}
    for p in REGELN:
        for art, name, m in szenarien(p):
            werte = list(lauf(zeilen, m, bezugsmodell=q))
            if m.probe == "vorschuss":
                for z, r in zip(zeilen, werte):
                    extra = mehrbetrag(z.h.fall, m)
                    r["uv"] += extra
                    r["saldo"] += extra
                    r["staat"] -= extra
            # Nur Mittelwerte, keine Gewinn- oder Verlustquoten aus Erwartungswerten.
            gruppen = summen(zeilen, werte)
            for g, r in gruppen.items():
                fordere(abs(fsum(r[k] for k in FELDER)-r["saldo"]) < 1e-6 and
                        abs(r["saldo"]+r["staat"]-r["ag"]) < 1e-6, "Konten "+name+g)
                ergebnis[p, g, name] = (art, r)
    return ergebnis


def zuordnung(regeln, wert):
    """Marginale Beiträge über alle Reihenfolgen mitteln (Shapley)."""
    anteile = {k: [] for k in regeln}
    for weg in permutations(regeln):
        vorher = wert("basis")
        for i, k in enumerate(weg):
            jetzt = wert("+".join(v for v in regeln if v in weg[:i+1]))
            anteile[k].append(jetzt-vorher)
            vorher = jetzt
    return {k: fsum(v)/len(v) for k, v in anteile.items()}


def vergleichen(ergebnis):
    # Erst hier kommen veröffentlichte Vergleichswerte und alte Rechenergebnisse hinzu.
    alt = {(r["partei"], r["gruppe"]): r
           for r in lesen("simulation/steuer/ueberleitung/ergebnisse/vergleich.csv")}
    studie = {(r["Partei"], r["Gruppe"]): int(r["statisch"])
              for r in lesen("simulation/gruppen.csv")}
    varianten, bilanzen, beitraege = [], [], []
    for p, regeln in REGELN.items():
        for g in ALLE:
            ref, ifo = alt[p, g], studie[p, g]
            basis = ergebnis[p, g, "basis"][1]
            def wert(name):
                return ergebnis[p, g, name][1]["saldo"]
            start, ende = wert("basis"), wert("+".join(regeln))
            fordere(all(abs(basis[k]-float(ref[k])) <= 1e-6
                        for k in ("gewicht", "netto", "saldo", "ag", "staat", *FELDER))
                    and abs(ende-float(ref["nachbau"])) <= 1e-6 and ifo == int(ref["ifo"]),
                    "Abweichung zu Lauf 4 "+p+g)
            for art, name, _ in szenarien(p):
                typ, r = ergebnis[p, g, name]
                fordere(art == typ and all(r[k] == basis[k] for k in ("gewicht", "netto")),
                        "Geänderte Gruppe")
                delta = r["saldo"]-start
                varianten.append(dict(
                    partei=p, gruppe=g, art=art, variante=name, gewicht=r["gewicht"],
                    netto_vor=r["netto"], ifo=ifo, basis=start, saldo=r["saldo"],
                    abstand_vor=start-ifo, abstand=r["saldo"]-ifo, verschiebung=delta,
                    naeher=abs(start-ifo)-abs(r["saldo"]-ifo),
                    **{"delta_"+k: r[k]-basis[k] for k in FELDER}))
            einzel = fsum(wert(k)-start for k in regeln)
            zugeteilt = zuordnung(regeln, wert)
            fordere(abs(fsum(zugeteilt.values())-(ende-start)) < 1e-6, "Zerlegung")
            bilanzen.append(dict(partei=p, gruppe=g, ifo=ifo, basis=start, nachbau=ende,
                                 abstand_vor=start-ifo, abstand_nach=ende-ifo, einzelsumme=einzel,
                                 wechselwirkung=ende-start-einzel, gemeinsam=ende-start,
                                 naeher=abs(start-ifo)-abs(ende-ifo)))
            for k, beitrag in zugeteilt.items():
                beitraege.append(dict(partei=p, gruppe=g, regel=k, allein=wert(k)-start,
                                      zuletzt=ende-wert("+".join(v for v in regeln if k != v)),
                                      mittel=beitrag))
    fordere(len(varianten) == len(ergebnis), "Vollständigkeit")
    return dict(varianten=varianten, bilanz=bilanzen, beitraege=beitraege)


def ansicht(tabellen, ziel):
    ziel.mkdir(exist_ok=True, parents=True)
    for k, r in tabellen.items():
        (ziel/(k+".csv")).write_text(tabelle(r), encoding="utf-8")
    (ziel/"Methode.md").write_text((ORT/"Methode.md").read_text(encoding="utf-8"), encoding="utf-8")
    bericht = (ORT/"README.md").read_text(encoding="utf-8").split("## Reproduktion")[0]
    bericht = bericht.replace("(ergebnisse/", "(").replace(
        " · [Sieben Parteien im vierten Lauf](../ueberleitung/README.md)", "")
    (ziel/"Ergebnisse.md").write_text(bericht.rstrip()+"\n", encoding="utf-8")
    daten = dict(tabellen, regeln=REGELN, proben=PROBEN, parteien={p: PARTEIEN[p] for p in REGELN})
    html = (ORT/"ansicht.html").read_text(encoding="utf-8")
    fordere(html.count("/*DATEN*/") == 1, "Datenplatzhalter")
    (ziel/"index.html").write_text(html.replace("/*DATEN*/", json.dumps(daten)), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--ziel", type=Path,
                        default=STEUER.parents[2]/"output/forschung/simulation/steuer/lesarten")
    args = parser.parse_args()
    tabellen = vergleichen(rechnen())
    for name, werte in tabellen.items():
        datei = ORT/"ergebnisse"/(name+".csv")
        s = tabelle(werte)
        if args.schreiben:
            datei.parent.mkdir(exist_ok=True, parents=True)
            datei.write_text(s, encoding="utf-8")
        fordere(datei.read_text(encoding="utf-8") == s, "Neue Ergebnisse in "+name)
    if args.lokal:
        ansicht(tabellen, args.ziel)
    print("Einzelregeln und Kombinationen geprüft.", {k: len(v) for k, v in tabellen.items()})


if __name__ == "__main__":
    main()
