"""Diagnostik für aggregierte, ungewichtete Häufigkeiten eines binären Merkmals."""

import argparse
import json
from itertools import combinations, product
from pathlib import Path


ACHSEN = ("gruppe", "sprache", "modus", "welle")
ZAEHLER = ("berechtigt", "erreicht", "gueltig", "positiv")


def ausfall(zelle):
    """Alle Unbekannten entweder negativ oder positiv, keine Annahme über Ausfall."""
    n, erreicht, gueltig, positiv = (zelle.get(k) for k in ZAEHLER)
    if not (all(type(v) is int for v in (n, erreicht, gueltig, positiv))
            and n >= erreicht >= gueltig >= positiv >= 0):
        raise ValueError("Erwartet ganze Zahlen mit berechtigt ≥ erreicht ≥ gültig ≥ positiv ≥ 0")
    return {
        "nicht_erreicht": n - erreicht,
        "ohne_gueltige_antwort": erreicht - gueltig,
        "ausfallquote": (n - gueltig) / n if n else None,
        "anteil_antwortende": positiv / gueltig if gueltig else None,
        "grenzen": [positiv / n, (positiv + n - gueltig) / n] if n else None,
    }


def diagnose(daten):
    """Jeweils eine Dimension variieren, alle anderen konstant halten."""
    if not isinstance(daten, dict) or not isinstance(daten.get("raster"), dict):
        raise ValueError("Raster mit Gruppen, Sprachen, Modi und Wellen erforderlich")
    if not isinstance(daten.get("zellen"), list):
        raise ValueError("Liste der gelieferten Zellen erforderlich")
    raster = daten["raster"]
    if set(raster) != set(ACHSEN):
        raise ValueError("Unvollständige Dimensionen")
    for achse in ACHSEN:
        stufen = raster[achse]
        if (not isinstance(stufen, list) or not stufen
                or not all(isinstance(s, str) and s.strip() for s in stufen)
                or len(set(stufen)) != len(stufen)):
            raise ValueError(f"Stufen für {achse} vorab eindeutig bestimmen")
    belegt = {}
    for z in daten["zellen"]:
        if not isinstance(z, dict) or set(z) != set(ACHSEN + ZAEHLER):
            raise ValueError("Genau vier Dimensionen und vier Häufigkeiten erforderlich")
        if any(z[a] not in raster[a] for a in ACHSEN):
            raise ValueError("Zelle außerhalb des Rasters")
        key = tuple(z[a] for a in ACHSEN)
        if key in belegt:
            raise ValueError("Doppelte Zelle")
        belegt[key] = {**z, **ausfall(z)}

    fehlend = [dict(zip(ACHSEN, key)) for key in product(*(raster[a] for a in ACHSEN))
               if key not in belegt]
    vergleiche = []
    for achse in ACHSEN:
        andere = tuple(a for a in ACHSEN if a != achse)
        for werte in product(*(raster[a] for a in andere)):
            fest = dict(zip(andere, werte))
            for links, rechts in combinations(raster[achse], 2):
                zeilen = [belegt.get(tuple(stufe if a == achse else fest[a] for a in ACHSEN))
                          for stufe in (links, rechts)]
                zeile = {"achse": achse, **fest, "links": links, "rechts": rechts}
                vergleiche.append(zeile)
                if any(z is None or not z["berechtigt"] for z in zeilen):
                    zeile["hindernis"] = "Kein gemeinsamer Vergleichsbereich"
                    continue
                a, b = zeilen
                zeile["ausfall_differenz"] = a["ausfallquote"] - b["ausfallquote"]
                unten = a["grenzen"][0] - b["grenzen"][1]
                oben = a["grenzen"][1] - b["grenzen"][0]
                zeile["grenzen_differenz"] = [unten, oben]
                zeile["null_moeglich"] = unten <= 0 <= oben
                if not a["gueltig"] or not b["gueltig"]:
                    zeile["hindernis"] = "Vollständiger Antwortausfall"
                else:
                    zeile["differenz_antwortende"] = a["anteil_antwortende"] - b["anteil_antwortende"]

    return {
        "status": "Deskriptive Diagnose. Gruppenvergleich und Wirkung gesperrt.",
        "zellen": list(belegt.values()),
        "nicht_geliefert": fehlend,
        "nur_eine_stufe": [a for a in ACHSEN if len(raster[a]) == 1],
        "gegenueberstellungen": vergleiche,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datei", nargs="?", type=Path,
                        default=Path(__file__).with_name("beispiel.json"))
    args = parser.parse_args()
    try:
        ergebnis = diagnose(json.loads(args.datei.read_text(encoding="utf-8")))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(ergebnis, indent=2, ensure_ascii=False))
