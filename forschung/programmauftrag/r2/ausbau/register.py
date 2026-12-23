"""Explizite Abgrenzung des Rechnungsumfangs, keine Nullwerte für offene Regeln."""
from collections import Counter
import csv
import json
from pathlib import Path
import re

from ...r1.konten import fordere
from ..modell import PARTEIEN

ORT = Path(__file__).resolve().parent
KERN = ("ST", "SO", "VE")
SUCHE = re.compile(
    r"kindergeld|kinderzuschlag|kindergrund|kinderfreibetr|kinderbonus|elterngeld|"
    r"unterhaltsvorschuss|wohngeld|klimageld|klimadividende|klimabonus|bürgergeld|"
    r"\bALG\b|arbeitslos|sozialhilfe|beitragsbemess|geldleistung|weiterbildungsgeld|rentenbeiträge|rentenversicherung|mindestrente|grundfreibetrag|pauschbetrag|transferentzug|grundsicherung|"
    r"steuergutschrift|sparerfreibetrag|familiensplitting|ehegattensplitting|bafög|"
    r"sozialgeld|kinderexistenz|steuer(?!ung|n?d|bar|t |n? wir)|sozialabgaben|"
    r"CO₂.*(?:auszahl|zurückgeb|rückerstatt)", re.I)


# Treffer des Verbs „steuern“ ohne Abgabenbezug in benachbarten Feldern.
VERB = set("""fdp-z045007.1 gruene-z035004.1 gruene-z039002.1 gruene-z053014.1
linke-z030038.1 union-z078004.1 K-afd-066-001.4 fdp-z022010.1 gruene-z088001.1
K-spd-029-021.2 K-spd-055-015.1""".split())


def lesen(pfad):
    with pfad.open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def zuordnung():
    d = {}
    for z in lesen(ORT / "bausteine.csv"):
        for nr in z["Regeln"].split():
            fordere(nr not in d, "Regel doppelt zugeordnet "+nr)
            d[nr] = z["Modul"], z["Stand"], z["Umsetzung_oder_Grenze"]
    return d


def rest(z):
    if z["Art"] in ("Ziel", "Prüfung"):
        return "Ziel oder Prüfung", "Kein eigenständiger Betrag oder noch keine Festlegung."
    if z["Art"] in ("Ablehnung", "Erhalt"):
        return "Position", "Keine zusätzliche Zahlung im betrachteten Pfad. Referenz prüfen."
    if z["Feld"] not in KERN:
        return "Schnittstelle", "Separates Feld. Ohne Anschlussdaten keine Buchung im Haushaltsvergleich."
    return "Offen", "Erst nach Klärung der ausgewiesenen Annahme mit der Haushaltsrechnung verbinden."


def register():
    prog = json.loads((ORT.parents[3]/"pilot/a2/register.json").read_text(encoding="utf-8"))["programme"]
    alle = lesen(ORT.parents[1]/"r0/konsens/register.csv")
    d = zuordnung()
    alt = {z["Regel"] for z in lesen(ORT.parent/"ergebnisse/quellen.csv")}
    fordere(alt <= d.keys(), "R2-Beleg ohne Entscheidung")
    aus = {}
    for z in alle:
        nr, p, feld = z["ID"], z["Programm"], z["Feld"]
        if feld not in (*KERN, "FA") and nr not in d and (nr in VERB or not SUCHE.search(z["Lesart"])):
            continue
        fordere(nr not in aus and p in PARTEIEN, nr)
        if nr in d:
            modul, stand, grund = d[nr]
        else:
            stand, grund = rest(z)
            modul = feld
        aus[nr] = dict(ID=nr, Partei=p, Feld=feld, Art=z["Art"], Lesart=z["Lesart"],
                       Wert=z["Wert"], Einheit=z["Einheit"], Modul=modul, Stand=stand,
                       Umsetzung_oder_Grenze=grund, Offen=z["Offene_Annahme"],
                       Modelltest=z["Modelltest"], R2_bisher=nr in alt, Textteil=z["Textteil"],
                       Quelle=prog[p]["url"]+"#page="+z["PDF"])
    fordere(d.keys() <= aus.keys(), "Verwaiste Regel")
    fordere(Counter(z["Feld"] for z in aus.values() if z["Feld"] in KERN)
            == {"ST": 236, "VE": 76, "SO": 163}, "Änderung in R0 prüfen")
    return aus


def parameter(reg, w):
    # Die alten Parameter kommen wie bisher aus dem konsolidierten Register.
    return {**w, **{nr: int(z["Wert"]) for nr, z in reg.items() if z["Wert"].isdigit()}}
