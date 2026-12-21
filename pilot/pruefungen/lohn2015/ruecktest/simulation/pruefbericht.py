"""Erzeuge eine eigenständige Offline-Ansicht der vier Prüfberichte."""
import argparse
import json
from pathlib import Path

from .unsicherheit import FAELLE, METHODEN, WIRKUNGEN


def erstellen(ordner):
    def lesen(name):
        daten = json.loads((ordner/name).read_text(encoding="utf-8"))
        if daten["freigabe"] is not False or daten["empirisch"] is not None:
            raise ValueError(f"{name} · ausschließlich technische Prüfungen zugelassen")
        return daten

    s = lesen("statistik.json")
    h = lesen("haushalte.json")
    g = lesen("gettsim/bericht.json")
    w = lesen("wohngeld.json")
    if not h["extern"] or not w["tabelle_2015"]:
        raise ValueError("Für die Gesamtansicht fehlen externe Vergleiche")
    if (set(s["versuche"]) != set(FAELLE)
            or any(set(f) != set(map(str, WIRKUNGEN)) for f in s["versuche"].values())
            or any(set(m) != set(METHODEN) for f in s["versuche"].values() for m in f.values())):
        raise ValueError("Unvollständiger Methodenvergleich")
    if set(g["vergleich"]) != {"2015-12-01", "2016-01-01"}:
        raise ValueError("Fehlender oder unerwarteter Rechtsstand")
    for ergebnisse in g["vergleich"].values():
        if set(ergebnisse) != {"ESt", "KG", "WG", "Mini", "Midi", "BG", "KV", "PV", "RV", "AV"}:
            raise ValueError("Unvollständiger Komponentenvergleich")
        for z in ergebnisse.values():
            if z["n"] <= 0 or z["n"] != sum(z[k] for k in ("gleich", "erst_nach_rundung", "basis_unter_10", "abweichung")):
                raise ValueError("Befundzahlen unvollständig")
    vorlage = Path(__file__).with_name("pruefbericht.html").read_text(encoding="utf-8")
    daten = json.dumps([s, h, g, w], ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    ziel = ordner/"Pruefbericht.html"
    ziel.write_text(vorlage.replace("/*DATEN*/", daten), encoding="utf-8")
    return ziel


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path)
    print(erstellen(parser.parse_args().ordner))
