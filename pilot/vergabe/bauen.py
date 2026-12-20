"""Lokale Darstellung der G7-Modellfälle auf Basis der unveränderten Zuteilung."""
import json
from pathlib import Path
import sys

HIER = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(HIER.parents[1]))

from pilot.g7 import modell, pruefen

MODI = ("warteschlange", "los_fest", "agenten")


def muster():
    def lese(datei):
        return json.loads((HIER.parents[1] / datei).read_text(encoding="utf-8"))

    p, v = lese("pilot/g7/plan.json"), lese("forschung/p09/vertrag.json")
    pruefen.pruefe(pruefen.bericht())
    if (p["gruppen"] != {"direkt": list(range(10)), "diensttausch": list(range(10,20))}
            or p["diensttausch"]["gegenproben"] != [0,1,3,10] or p["los"] != 37
            or p["wiederholungen"] != {"erster_start": 0, "letzter_start": 99}):
        raise ValueError("Gruppe oder Losverfahren geändert")
    daten = {}
    for tausch in p["diensttausch"]["gegenproben"]:
        laeufe = []
        for start in range(100):
            regeln = []
            for typ in MODI:
                monate, zeiten = modell.lauf(v, p, typ, tausch, start)
                code = "".join({None: "-", 0: "J", 4: "M"}[t] for t in zeiten)
                for t, m in enumerate(monate):
                    n = code.count("J") + (code.count("M") if t >= 4 else 0)
                    if (n != m["vergabe"]["zugeteilt"]
                            or m["vergabe"]["entlastung_minuten"] != 300*(n - (4 if t >= 4 else 0))
                            or m["plaetze"] != (8 if t < 4 else 12)):
                        raise ValueError("Anzeigewerte prüfen")
                regeln.append(code)
            laeufe.append(regeln)
        daten[tausch] = laeufe
    return daten


def render():
    vorlage = (HIER / "vorlage.html").read_text(encoding="utf-8")
    stil = (HIER / "stil.css").read_text(encoding="utf-8")
    return vorlage.replace("/*CSS*/", stil).replace("/*DATEN*/", json.dumps(muster(), separators=(",", ":")))


if __name__ == "__main__":
    (HIER / "vergabe.html").write_text(render(), encoding="utf-8")
