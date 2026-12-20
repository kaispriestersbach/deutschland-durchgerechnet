"""G5 · Technischer Modellvergleich mit gesperrter empirischer Kopplung."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.g1.pruefen import PFADE, aussenpfad, gleich
from pilot.g5.modell import GRENZE, STRUKTUREN, TOLERANZ, fordere, lauf


FELDER = ("nachfrage", "preise", "investitionen", "aussenhandel", "beschaeftigung", "reallohn")
# Technische Zuordnung für spätere Prüfungen. Keine externen Werte in der Rechnung.
KANDIDATEN = {
    "G1": (None, "Importpreisindex", "Investitionsindex", "Exportnachfrageindex",
           "Altersgruppen", None),
    "G2": ("verfügbares Einkommen", None, None, None, "Übergang in Rente", "Erwerbslohn"),
    "G3": (None, None, None, None, "Zeit und Belastung nur als Messgrößen", None),
    "G4": ("Energieausgaben", "Energiepreisindex", "Ersatzzeitpunkt", "Importanteil offen",
           "Erreichbarkeit ohne Erwerbseffekt", None),
    "G5": ("Konsum", "Warenkorb", "Ersatzgüter", "Importe und Exporte", "Stunden",
           "Stundenlohn in Preisen 2025"),
    "G6": ("Exportnachfrage", "Importpreise", "Finanzierungskosten", "Partnerreaktion",
           None, None),
    "G7": ("Anmeldungen", None, "Plätze mit Vorlauf, kein Geldwert", None, "Diensttausch ohne Erwerbseffekt", None),
}


def pfad(name):
    quelle = aussenpfad("W2", name)
    ergebnis = {v: lauf(quelle, aussenpfad("W2", name), v) for v in STRUKTUREN}
    for j in quelle["jahre"]:
        referenz = ergebnis["statisch"][j]["basis"]
        for zeilen in ergebnis.values():
            paar = zeilen[j]
            fordere(paar["basis"]["zahlungen_cent"] == referenz["zahlungen_cent"],
                    "Verschobene Ausgangslage")
            if j == "2025":
                fordere(gleich(paar["basis"], paar["reform"]), "Vorwirkung")
    return {"aussenpfad": quelle, "varianten": ergebnis}


def bericht():
    return {
        "fassung": "G5.1", "stand": "2026-12-20",
        "einheit": "Nominale Cent je Kunstjahr. Bestände am Jahreswechsel.",
        "parameter": {v: {"konsum_prozent": q, "zusatzkapazitaet_cent_2025": k}
                      for v, (q, k) in STRUKTUREN.items()},
        "toleranz_cent": TOLERANZ, "max_schritte": GRENZE,
        "pfade": {p: pfad(p) for p in PFADE},
        "module": {k: {"freigabe": False, "pruefbedarf": dict(zip(FELDER, werte))}
                   for k, werte in KANDIDATEN.items()},
        "sperren": ["Nur interne Jahreskonten, keine empirische Nachfragefunktion.",
                    "G1 liefert ausschließlich den technischen Außenvertrag.",
                    "Keine freigegebenen Eingänge aus G2 bis G7. Keine Nachbuchung.",
                    "Strukturbruch ohne belegte Übertragbarkeit. Unabhängiges Votum offen."],
        "freigabe": False, "kopplung": False, "bip": None, "votum": None,
    }


def pruefe(daten):
    fordere(gleich(daten, bericht()), "Abweichung vom Vergleich oder geänderte Sperre")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, ensure_ascii=False, allow_nan=False))
    else:
        print("G5.1 · Kunstrechnung, externe Kopplung gesperrt.")
        for p, fall in d["pfade"].items():
            for v, jahre in fall["varianten"].items():
                print(p, v, "Konsumänderung 2045 in Cent", jahre["2045"]["differenz"]["konsum_cent"])


if __name__ == "__main__":
    main()
