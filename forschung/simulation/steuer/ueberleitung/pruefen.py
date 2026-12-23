"""Vierter Lauf. Steuerfälle, Haushaltseinkommen und Erhebung getrennt abgleichen."""
import argparse
from math import fsum
from pathlib import Path

from ..bestand import ORT as STEUER
from ..bezug.kontrolle import vorgaben
from ..bezug.pruefen import LOKAL, ansicht
from ..bezug.vergleich import arme_familien
from ..kopplung import folge, sozialwirkung
from ..pruefen import tabelle, zuordnung
from ..regeln import fordere
from ..spitze.abgabe import abgaben
from ..spitze.kontrolle import abgleich
from ..spitze.modell import RASTER, antragsmodell, gemeinsam, population
from ..spitze.pruefen import haushalte, pruefe_faelle
from ..vergleich import ALLE, PARTEIEN, vergleich
from .abgleich import modell, pruefe_haushalte
from .sicht import beobachtet, kontrolle, steuerkonto, stufen
from .steuer import steuerklassen
from .vergleich import PROBEN, aenderung, bilanz, konten, varianten

ORT = Path(__file__).resolve().parent


def berechnen():
    zuordnung()
    q = antragsmodell()
    daten, hh, teile, abzug = modell()
    groessen = list(pruefe_haushalte(hh, daten, teile))
    erhebung, parameter = beobachtet(hh)
    sicht = [kontrolle(daten, hh, "neu", abzug), dict(kontrolle(daten, erhebung, "erhebung", abzug),
                                                       **parameter)]
    silc = list(stufen(hh, abzug, erhebung))
    fordere(abs(silc[-1]["anteil_modell"]-5.1) < 1e-6, "Erhebungsanteil")
    klassen = list(steuerklassen(daten))
    ziele = list(vorgaben(daten, q))
    fordere(len(ziele) == 52 and all(abs(z["wert"]-z["ziel"]) < 1e-7 for z in ziele), "Vorgaben")
    for j, t in enumerate(RASTER):
        fordere(abs(fsum(h.w for h in daten if h.rang == j)-fsum(h.w for h in daten)*t.masse) < 1e-8,
                "Unvollständiger Vermögensrand")
    phf = [dict(b, vorher=a["neu"]) for a, b in zip(abgleich(population(q), gemeinsam()),
                                                    abgleich(population(q), daten))]
    neu, zerlegung, staat, einzel = vergleich(daten, q)
    pruefe_faelle(daten, einzel)
    for r in staat:
        fordere(abs(r["haushalte"]+r["arbeitgeber"]+r["staat"]) < 1e-7, "Sektoren")
    k = konten(einzel)
    wechsel = list(aenderung(neu, daten, k, hh, erhebung))
    del hh, erhebung, teile
    proben = list(varianten(daten, neu, k))
    fordere(len(neu) == len(wechsel) == len(ALLE)*len(PARTEIEN)
            and len(proben) == len(PROBEN)*len(neu) and len(klassen) == 13, "Gruppenzahl")
    lasten = abgaben(daten)
    for r in einzel:
        r["abgabe_folge_euro"] = lasten[r["partei"]][r["id"]]
    return dict(aenderung=wechsel, bilanz=list(bilanz(wechsel)), vergleich=neu, silc=silc,
                haushalte=groessen, kontrolle=sicht, steuerklassen=klassen,
                steuerkonto=list(steuerkonto(daten, abzug)),
                kalibrierung=ziele, phf=phf, varianten=proben, zerlegung=zerlegung, staat=staat,
                familien=list(arme_familien(einzel, daten)), sozial=list(sozialwirkung(daten, neu, q)),
                folge=list(folge(daten, einzel)),
                bevoelkerung=[dict(r, einmalig_euro=abzug.get(r["id"], 0.)) for r in haushalte(daten, q)],
                faelle=einzel)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--ziel", type=Path,
                        default=STEUER.parents[2]/"output/forschung/simulation/steuer/ueberleitung")
    args = parser.parse_args()
    tabellen = berechnen()
    for k, z in tabellen.items():
        if k not in LOKAL:
            pfad = ORT/"ergebnisse"/(k+".csv")
            s = tabelle(z)
            if args.schreiben:
                pfad.parent.mkdir(exist_ok=True, parents=True)
                pfad.write_text(s, encoding="utf-8")
            fordere(pfad.read_text(encoding="utf-8") == s, "Neue Ergebnisse in "+k)
    if args.lokal:
        args.ziel.mkdir(exist_ok=True, parents=True)
        ansicht(tabellen, args.ziel, quelle=ORT)
    print("Überleitung und sieben Programme geprüft.", {k: len(v) for k, v in tabellen.items()})


if __name__ == "__main__":
    main()
