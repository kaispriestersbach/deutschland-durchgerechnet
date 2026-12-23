"""Dritter Lauf 2025. Aktualisierte Spitze und gemeinsame Verteilung."""
import argparse
from pathlib import Path

from ..bestand import ORT as STEUER
from ..bezug.kontrolle import vorgaben, werte
from ..bezug.pruefen import ansicht, LOKAL, profile
from ..bezug.vergleich import arme_familien
from ..kopplung import folge, sozialwirkung
from ..pruefen import tabelle, zuordnung
from ..regeln import FELDER, fordere
from ..vergleich import ALLE, PARTEIEN, vergleich
from .abgabe import abgaben, verteilung
from .kontrolle import abgleich, gruppeneffekt, kontrolle, kreuztabelle, rand, silc, steuerklassen
from .modell import RASTER, antragsmodell, befragung, gemeinsam, population
from .vergleich import PROBEN, proben, schritte

ORT = Path(__file__).resolve().parent


def haushalte(daten, q):
    for h, row in zip(daten, profile(daten, q)):
        yield dict(**row, brutto=h.fall.brutto/100, vermoegen=RASTER[h.rang].netto,
                   punkt=h.rang, steuerklasse=h.zelle if h.spitze else "")


def pruefe_faelle(daten, einzel):
    profile = {h.id: h.w for h in daten}
    for p in PARTEIEN:
        massen = dict.fromkeys(profile, 0.)
        for r in einzel:
            if r["partei"] == p:
                massen[r["id"]] += r["mio"]
                fordere(abs(sum(r[k] for k in FELDER)-r["saldo"]) < 1e-6 and
                        0 <= r["plus"]+r["minus"] <= 100.0000001, "Einzelrechnung")
        fordere(all(massen[i] > 0 and abs(w-massen[i]) < 1e-9 for i, w in profile.items()),
                "Abweichende Profile oder Gewichte bei "+p)


def berechnen():
    zuordnung()
    q = antragsmodell()
    alt, daten = population(q), gemeinsam()
    ziele = list(vorgaben(daten, q))
    fordere(len(ziele) == 52 and all(abs(z["wert"]-z["ziel"]) < 1e-7 for z in ziele), "Vorgaben")
    phf = list(abgleich(alt, daten))
    klassen = list(steuerklassen(daten))
    for j, t in enumerate(RASTER):
        fordere(abs(sum(h.w for h in daten if h.rang == j)-sum(h.w for h in daten)*t.masse) < 1e-8,
                "Unvollständiger Vermögensrand")
    vorher, _, _, alt_einzel = vergleich(alt, q)
    neu, teile, staat, einzel = vergleich(daten, q)
    pruefe_faelle(daten, einzel)
    for r in staat:
        fordere(abs(r["haushalte"]+r["arbeitgeber"]+r["staat"]) < 1e-7, "Sektoren")
    aenderung = list(schritte(neu, vorher))
    sozial = list(sozialwirkung(daten, neu, q))
    arm = list(arme_familien(einzel, daten))
    vergleiche = [kontrolle(alt, True), kontrolle(daten, False)]
    for z, d in zip(vergleiche, (alt, daten)):
        gruppen, konto = werte(d, q, 0)
        z.update(luecke_kinder=gruppen["Kinder"]["luecke"],
                 gs_monat=konto["Grundsicherung je Person"])
    abgabe = list(verteilung(daten))
    lasten = abgaben(daten)
    for r in einzel:
        r["abgabe_folge_euro"] = lasten[r["partei"]][r["id"]]
    jahre = list(folge(daten, einzel))
    for r in jahre:
        p = r["partei"]
        betrag = next((t["mrd"] for t in abgabe if t["partei"] == p and t["variante"] == "mittel"), 0.)
        fordere(abs(r["vermoegen"]*neu[0]["gewicht"]/1000+betrag) < 1e-6, "Vermögenskonto")
    anders = befragung()
    fordere([h.id for h in anders] == [h.id for h in daten], "Andere Fälle in Befragung")
    liste = list(vorgaben(anders, q))
    fordere(all(abs(z["wert"]-z["ziel"]) < 1e-7 for z in liste), "Ziele in Gegenprobe")
    list(abgleich(alt, anders))
    grenzen = [r for name, d in (("vorher", alt), ("neu", daten), ("befragung", anders))
               for r in silc(d, name)]
    alternativ, _, _, andere = vergleich(anders, q)
    pruefe_faelle(anders, andere)
    tabelle_proben = list(proben(neu))
    fordere(len(neu) == len(aenderung) == len(ALLE)*len(PARTEIEN)
            and len(tabelle_proben) == len(PROBEN)*len(neu) and len(klassen) == 13, "Gruppenzahl")
    return dict(aenderung=aenderung, vergleich=neu, befragung=alternativ, silc=grenzen,
                kreuztabelle=list(kreuztabelle(alt, daten, anders)), zerlegung=teile, staat=staat, sozial=sozial,
                familien=arm, kalibrierung=ziele, phf=phf, steuerklassen=klassen,
                kontrolle=vergleiche, spitze=list(rand(alt, daten)),
                wirkung=list(gruppeneffekt(alt, daten, alt_einzel, einzel)),
                varianten=tabelle_proben, abgabe=abgabe, folge=jahre,
                bevoelkerung=list(haushalte(daten, q)), faelle=einzel)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--ziel", type=Path, default=STEUER.parents[2]/"output/forschung/simulation/steuer/spitze")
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
    print("Gemeinsame Verteilung geprüft.", {k: len(v) for k, v in tabellen.items()})


if __name__ == "__main__":
    main()
