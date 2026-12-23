"""Neuer Bezugslauf 2025 mit getrennt reproduzierbarem Vorher-Nachher-Vergleich."""
import argparse
import csv
import io
import json
from pathlib import Path

from ..bestand import ORT as STEUER, referenz
from ..kopplung import folge, sozialwirkung
from ..pruefen import ausgabe, tabelle, zuordnung
from ..regeln import FELDER, HILFEN, fordere
from ..vergleich import ALLE, NULL, PARTEIEN, vergleich
from .familien import antragsmodell, population
from .kontrolle import bezug, kontrolle, vorgaben
from .vergleich import arme_familien, einfluss, sensitivitaet, veraenderung

ORT = Path(__file__).resolve().parent
LOKAL = ("bevoelkerung", "faelle")


def profile(daten, modell):
    for h in daten:
        hilfen = referenz(h.fall)[1]
        zeile = ausgabe(h)
        for k, betrag, q in zip(HILFEN, hilfen, modell.quoten(h.fall, NULL, hilfen)):
            zeile[k+"_anspruch"] = betrag/100
            zeile[k+"_quote"] = q*100
        yield zeile


def berechnen():
    zuordnung()
    modell = antragsmodell()
    daten = population(modell)
    neu, teile, staat, einzel = vergleich(daten, modell)
    aenderung = list(veraenderung(neu, daten, modell))
    arm = list(arme_familien(einzel, daten))
    sozial = list(sozialwirkung(daten, neu, modell))
    jahre = list(folge(daten, einzel))
    abgleich = list(kontrolle(daten, modell, sozial))
    ziele = list(vorgaben(daten, modell))
    zahlungen = list(bezug(daten, modell))
    fordere(len(ziele) == 52 and all(abs(z["wert"]-z["ziel"]) < 1e-7 for z in ziele), "Kalibrierung")
    fordere(len(neu) == len(aenderung) == len(ALLE)*len(PARTEIEN) and len(arm) == 21,
            "Unvollständige Gruppen")
    ids = {h.id for h in daten}
    for p in PARTEIEN:
        fordere({r["id"] for r in einzel if r["partei"] == p} == ids, "Fehlende Profile")
    for r in einzel:
        fordere(abs(sum(r[k] for k in FELDER)-r["saldo"]) < 1e-6 and
                0 <= r["plus"]+r["minus"] <= 100.0000001, "Einzelrechnung")
    for r in staat:
        fordere(abs(r["haushalte"]+r["arbeitgeber"]+r["staat"]) < 1e-7, "Sektoren")
    mittel = {(r["partei"], r["leistung"]): r["zahlung"] for r in zahlungen
              if r["stand"] == "neu" and r["gruppe"] == "Alle"}
    for r in neu:
        if r["gruppe"] == "Gesamt":
            for k in HILFEN:
                differenz = mittel[r["partei"], k]-mittel["referenz", k]
                fordere(abs(differenz-r[k]*r["gewicht"]/1000) < 1e-7, "Abgleich Anträge")
    tests = list(sensitivitaet(daten, modell, neu))
    fordere(len(tests) == 11*len(neu), "Gegenproben")
    return dict(aenderung=aenderung, vergleich=neu, zerlegung=teile, staat=staat, sozial=sozial,
                familien=arm, bezug=zahlungen, kontrolle=abgleich, kalibrierung=ziele,
                varianten=tests, einfluss=list(einfluss(einzel)), folge=jahre,
                bevoelkerung=list(profile(daten, modell)), faelle=einzel)


def ansicht(tabellen, ziel, quelle=ORT):
    daten = {"parteien": PARTEIEN, "anzahl": len(tabellen["bevoelkerung"])}
    for k, zeilen in tabellen.items():
        if k in LOKAL:
            feld = "mio" if k == "faelle" else "gewicht_mio"
            zeilen = [dict(r, **{feld: format(r[feld], ".14g")}) for r in zeilen]
        s = tabelle(zeilen)
        (ziel/(k+".csv")).write_text(s, encoding="utf-8")
        if k not in LOKAL:
            daten[k] = list(csv.DictReader(io.StringIO(s), delimiter=";"))
    (ziel/"Methode.md").write_bytes((quelle/"Methode.md").read_bytes())
    (ziel/"Steuerregeln.md").write_bytes((STEUER/"Methode.md").read_bytes())
    vorlage = (quelle/"ansicht.html").read_text(encoding="utf-8")
    fordere(vorlage.count("/*DATEN*/") == 1, "Ansicht")
    html = vorlage.replace("/*DATEN*/", json.dumps(daten, ensure_ascii=False, allow_nan=False,
                                                   separators=(",", ":")).replace("<", "\\u003c"))
    (ziel/"index.html").write_text(html, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--ziel", type=Path, default=STEUER.parents[2]/"output/forschung/simulation/steuer/bezug")
    args = parser.parse_args()
    tabellen = berechnen()
    for k, z in tabellen.items():
        if k not in LOKAL:
            pfad = ORT/"ergebnisse"/(k+".csv")
            s = tabelle(z)
            if args.schreiben:
                pfad.parent.mkdir(exist_ok=True)
                pfad.write_text(s, encoding="utf-8")
            fordere(pfad.read_text(encoding="utf-8") == s, "Neue Ergebnisse in "+k)
    if args.lokal:
        args.ziel.mkdir(exist_ok=True, parents=True)
        ansicht(tabellen, args.ziel)
    print("Leistungsbezug geprüft.", {k: len(v) for k, v in tabellen.items()})


if __name__ == "__main__":
    main()
