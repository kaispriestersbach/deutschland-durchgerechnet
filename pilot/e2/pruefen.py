"""E2 · Nur synthetische Strukturkontrolle, keine Hochrechnung und kein Datenimport."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from forschung.p10.validierung import pruefstatus
from pilot.e1 import pruefen as e1
from pilot.e2.struktur import (ZELLEN, b4_kontrolle, fordere, gemeinsame_verteilung,
                               gruppe, jahre, kalibrieren, modell)

STAND = {
    "pilot/e2/plan.json": "cf446b0f00703f49b605951c21bc66e4322001ec508cc1790aea5c7214fae2f0",
    "pilot/e2/muster.json": "d0435e53fe11b8bb694cd96ffdff33855a815c8e892c401fb064d268e2e31253",
    "pilot/e2/pruefwerte.json": "737c5993787ffe7fc81c2f7afcb3c5e61210029e89dd9d336722bbae1cffe432",
    "forschung/p10/matrix.json": "9b2eb53c5819dc4f7f2ed984430e3f0ab22c30489cbcad5dac6c78aea16cb08a",
}


def lade(pfad):
    fordere(pfad in STAND, "Nur festgelegte Testdateien")
    datei = ROOT / pfad
    fordere(datei.resolve() == datei, "Keine Umleitung des Eingangs")
    roh = datei.read_bytes()
    fordere(sha256(roh).hexdigest() == STAND[pfad], f"Neue Fassung zuerst prüfen · {pfad}")
    return json.loads(roh)


def zugang(zweck):
    fordere(zweck in ("Strukturprobe", "E4-Kunstfälle"),
            "Nationale Summen und individuelle Verknüpfungen sind gesperrt")
    e1.zugang(json.loads(e1.lade("pilot/e1/protokoll.json")), "Ersatzweg")
    katalog = json.loads(e1.lade("forschung/p03/katalog.json"))
    fordere(katalog["historischer_stichtag"] == "2025-02-22", "P03-Stichtag")
    return {k: katalog["quellen"][k]["historisch"] for k in ("VE", "SOEP", "KIBS", "ZVE", "SILC")}


def _rechnung(zweck):
    status = zugang(zweck)
    plan = lade("pilot/e2/plan.json")
    p10 = lade("forschung/p10/matrix.json")
    struktur, = [t for t in p10["tests"] if t["id"] == "STRUKTUR"]
    fordere(struktur["freigabe"] is False and struktur["toleranz"] is None
            and struktur["mindestdifferenz"] is None and plan["empirische_toleranz"] is None,
            "Neue empirische Grenzen separat prüfen")
    muster = lade("pilot/e2/muster.json")
    jahre(plan, muster)
    verbuende = modell(muster)
    zellen, raender = kalibrieren(muster, plan["kalibrierung"])

    # Die Prüfverteilung gelangt erst nach der Gewichtung in den Vergleich.
    referenz = lade("pilot/e2/pruefwerte.json")
    jahre(plan, referenz)
    soll = referenz["gruppen"]
    for region, masse in plan["kalibrierung"].items():
        fordere(sum(soll[k]["masse"] for k in ZELLEN if k[0] == region) == masse,
                "Prüfrand unvereinbar")
    gruppen = {k: gruppe(zellen[k], soll[k], plan) for k in ZELLEN}
    return {"plan": plan, "p03_zeitstatus": status, "schluessel_muster": verbuende,
            "b4_getrennt_nach_monat": b4_kontrolle(), "raender": raender,
            "gruppen": gruppen, "gemeinsam": gemeinsame_verteilung(),
            "empirisch": pruefstatus(None, None, struktur["mindestdifferenz"], struktur["toleranz"]),
            "hochrechnung": False, "verknuepfung": False, "unabhaengige_pruefung": False,
            "sha256": STAND.copy()}, zellen


def bericht(zweck="Strukturprobe"):
    return _rechnung(zweck)[0]


def pruefe(daten):
    fordere(json.dumps(daten, sort_keys=True, allow_nan=False)
            == json.dumps(bericht(), sort_keys=True, allow_nan=False),
            "Abweichung bei Wiederholung oder fremdes Ausgabefeld")
    return daten


def fuer_e4():
    """Nur bestandene Kunstzellen als unverbundene Beträge und Haushaltsgewichte."""
    d, zellen = _rechnung("E4-Kunstfälle")
    pruefe(d)
    uebergabe = {}
    for k, g in d["gruppen"].items():
        werte = None
        if not g["sperrgruende"]:
            werte = [{"basis_cent": x, "gewicht": int(w)} for x, w in sorted(zellen[k])]
        uebergabe[k] = {"werte": werte, "sperrgruende": g["sperrgruende"],
                        "erwachsene": 1 if k[2] == "A" else 2, "kinder_unter_14": int(k[2] == "F")}
    return {"plan": d["plan"], "gruppen": uebergabe, "hochrechnung": False, "verknuepfung": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Technischen Prüfbericht ausgeben")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    else:
        for k, g in d["gruppen"].items():
            print(k, g["synthetischer_test"], ", ".join(g["sperrgruende"]))
        print("Nur synthetische Fälle. Gemeinsame Verteilung real nicht identifizierbar.")


if __name__ == "__main__":
    main()
