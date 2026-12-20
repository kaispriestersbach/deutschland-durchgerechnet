"""E3 · Getrennte Kunstfälle für Wohnkosten, Anträge und Zahlungen."""
import argparse
from decimal import Decimal
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.b2 import pruefen as b2
from pilot.b4.faelle import haushalte
from pilot.e1 import pruefen as e1
from pilot.e3.wohnung import bezug, fordere, wohnjahr


MONAT = {"leistungsmonat": "2025-02", "einkommen_ohne_beihilfe_cent": 130000,
         "wohnkosten_cent": 70000, "fahrt_cent": 4000, "betreuung_cent": 0,
         "grenze": "Nur eine Monatsleistung. Keine weiteren Ansprüche modelliert."}


def vergleichswerte():
    kontrollen = e1.bericht()
    fordere(kontrollen["national_freigegeben"] is False
            and kontrollen["freigabe_falldaten"] is False, "Rechte neu prüfen")
    refs = {r["feld"]: r for r in kontrollen["ersatz"]["wege"]["Referenz"]
            if r["schluessel"].startswith("S2-WG/")}
    quellen = json.loads((ROOT / "konzept/quellen.json").read_text(encoding="utf-8"))
    q15, q16 = [x["url"] for x in quellen[14:16]]
    fordere("Housing_cost_overburden_rate" in q15 and q16 == refs["haushalte"]["url"]
            and refs["haushalte"]["wert"] == 1173550 and refs["anspruch_eur"]["wert"] == 297,
            "Q15 und Q16 gegen E1 prüfen")
    return {"Q15": q15, "Q16": q16, "veroeffentlicht": refs["haushalte"]["datum"],
            "bestand_31_12_2023": {"alle_haushalte": refs["haushalte"]["wert"],
                                    "reine_anteil_prozent_rund": 98,
                                    "reine_mittlerer_monatsanspruch_euro": refs["anspruch_eur"]["wert"],
                                    "teilhaushalte_mittlerer_monatsanspruch_euro": 247},
            "ausgaben_2023_millionen_euro": "4317.1",
            "abgrenzung": "Veröffentlichte Werte für Deutschland. Jahresausgaben laut BMWSB."}


def pruefpunkte():
    gruppe, = [g for g in b2.pruefe(b2.lade()) if g["regel"] == "WG"]
    fordere(gruppe["entscheidung"] == "Nur Testpunkte bestätigt", "B2-Wohngeldprüfung gesperrt")
    faelle = {}
    for h in haushalte():
        if h["id"] not in {"H17", "H18"}:
            continue
        wg = h["wg"]
        fordere(h["rechtsdatum"] == gruppe["rechtsdatum"] and h["wissensgrenze"] == gruppe["wissensgrenze"]
                and wg["m_euro"] == 500, "Anderer Regelstand oder Mietwert")
        punkt, = [p for p in gruppe["faelle"] if p["eingabe"] == str(wg["y_euro"])]
        faelle[h["id"]] = {
            "monat": h["monat"], "rechtsdatum": h["rechtsdatum"], **wg,
            "formel_cent": int(Decimal(punkt["vergleichswert"]) * 100),
            "kosten_cent": h["kosten_cent"], "anspruch_cent": None, "zahlung_cent": None,
            "rest_cent": None, "ueberlastet": None,
            "grund": "Basisformel und Antrag reichen nicht. Ausschlüsse, Bescheid und Zahlung fehlen.",
            "naechster_schritt": "Anspruch und Zufluss separat belegen, verfügbares Einkommen und Jahreskosten prüfen.",
        }
    return faelle


def verlaeufe():
    ok = "alle_bedingungen_erfuellt"
    antrag = "2025-02-04"
    def entscheid(datum, cent=20000):
        return {"datum": datum, "cent": cent}

    def zahlung(datum):
        return {"datum": datum, "cent": 20000, "monat": "2025-02"}

    muster = {
        "sofort": (ok, antrag, entscheid("2025-02-10"), zahlung("2025-02-12")),
        "spaet": (ok, antrag, entscheid("2025-03-26"), zahlung("2025-04-04")),
        "kein_antrag": (ok, False),
        "ausstehend": (ok, antrag),
        "bewilligt": (ok, antrag, entscheid("2025-04-28")),
        "abgelehnt": ("unterkunft_ausgeschlossen", antrag, entscheid("2025-02-21", 0)),
        "ausbildung": ("ausbildung_ausgeschlossen", False),
        "konkurrenz_offen": ("anderes_verfahren", antrag),
        "beleg_fehlt": ("unklar", None, None, None, False),
    }
    faelle = {}
    rest = (MONAT["einkommen_ohne_beihilfe_cent"] - MONAT["wohnkosten_cent"]
            - MONAT["fahrt_cent"] - MONAT["betreuung_cent"])
    for name, argumente in muster.items():
        fall = bezug(MONAT["leistungsmonat"], "2025-04-30", 20000, *argumente)
        fall["rest_cent"] = {m: None if x is None else rest + x
                             for m, x in fall["zufluss_cent"].items()}
        faelle[name] = fall
    return faelle


def wohnkosten():
    # Einkommen einschließlich Beihilfe, Kosten vor Beihilfe, Beihilfe, Betreuung, Fahrt.
    eingaben = {
        "exakt": (1320000, 600000, 120000, 0, 60000),
        "ein_cent_mehr": (1320000, 600001, 120000, 0, 60000),
        "miete_steigt": (1320000, 720000, 120000, 0, 60000),
        "ohne_beihilfe": (1200000, 600000, 0, 0, 60000),
        "nenner_null": (120000, 600000, 120000, 0, 0),
        "negativ": (-10000, 600000, 0, 0, 0),
        "beihilfe_fehlt": (1320000, 600000, None, 0, 60000),
        "fahrt_fehlt": (1320000, 600000, 120000, 0, None),
        "einkommen_fehlt": (None, 600000, 120000, 0, 60000),
    }
    return {name: wohnjahr(*args) for name, args in eingaben.items()}


def bericht():
    v = verlaeufe()
    return {
        "fassung": "E3.1", "national_freigegeben": False, "rechtspruefung": False,
        "umfang": "Getrennte synthetische Fälle ohne Gewichte. Alle Rechenbeträge in Cent.",
        "referenzen": vergleichswerte(), "b4": pruefpunkte(), "verlaeufe": v,
        "monatsszenario": dict(MONAT),
        "wohnkosten": wohnkosten(), "wohnkosten_jahr": 2025,
        "nichtbezug": {"potenzial_cent": v["kein_antrag"]["potenzial_cent"],
                        "rest_februar_cent": {k: v[k]["rest_cent"]["2025-02"]
                                              for k in ("sofort", "spaet", "kein_antrag")},
                        "wahrscheinlichkeit": None,
                        "grund": "Keine Beobachtungen zu Bezug oder Motiven. Offene Anträge getrennt verfolgen."},
    }


def pruefe(daten):
    fordere(json.dumps(daten, sort_keys=True, allow_nan=False)
            == json.dumps(bericht(), sort_keys=True, allow_nan=False), "Abweichung oder zusätzliche Ausgabe")
    fordere([f["formel_cent"] for f in daten["b4"].values()] == [36300, 31400], "B2-Basisformel")
    fordere(daten["nichtbezug"]["rest_februar_cent"] ==
            {"sofort": 76000, "spaet": 56000, "kein_antrag": 56000}, "Zahlungszeitpunkt")
    jahr = daten["wohnkosten"]
    fordere(jahr["exakt"]["ueberlastet"] is False and jahr["ein_cent_mehr"]["ueberlastet"] is True
            and jahr["nenner_null"]["ueberlastet"] is None, "Q15-Grenzfall")
    return daten


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2))
    else:
        print("E3 · H17 und H18 nur Basisformel. Neun Zahlungsverläufe und neun Jahresbeispiele.")
        print("Februarrest in Cent", d["nichtbezug"]["rest_februar_cent"])
        print("Ohne Mikrodaten und ohne Hochrechnung. Anspruch und tatsächlicher Bezug bleiben offen.")
