"""Offline-Ansicht der drei unabhängigen Entwicklungsversuche."""
import argparse
import json
from pathlib import Path

from . import evidenz, schwellen
from .blinddaten import WELTEN
from .soziales import VARIANTEN
from .haushalte import TYPEN


def laden(pfad):
    d = json.loads(pfad.read_text(encoding="utf-8"))
    if d["freigabe"] is not False or d["empirisch"] is not None:
        raise ValueError(f"{pfad} ist keine synthetische Probe")
    return d


def inhalt(a, b, c, s):
    if (set(a["versuche"]) != set(WELTEN) or a["unabhaengig_verblindet"] is not False
            or a["zwillingspaare"] != 2000 or a["n"] != 16000
            or b["serie"]["budget"]["n"] != 10000 or b["raster"]["budget"]["n"] != 4240
            or b["schritte"]["n"] != 4224 or s["raster_cent"] != list(schwellen.RASTER)
            or s["rasterpunkte"] != 14448 or len(s["reihen"]) != 48
            or c["n"] != 36864 or set(c["haushalte"]) != set(TYPEN)
            or any(c[k] is not None for k in ("lebenszufriedenheit","tagebuch","armutsrisiko"))):
        raise ValueError("Vollständige Standardversuche erforderlich")
    for haushalt in c["haushalte"].values():
        for pfad in ("anhebung", "beides"):
            for name in VARIANTEN:
                v = haushalt[pfad]["varianten"][name]
                z = v["budget_nach_restzeit"]
                if (sum(sum(r.values()) for r in z.values()) != c["n"]
                        or {k:sum(r.values()) for k,r in z.items()} != v["budget_cent"]["anzahl"]):
                    raise ValueError("Gemeinsame Verteilung passt nicht zum Budget")
    return dict(a=a, b=b, c=c, s=s, e=evidenz.pruefen(evidenz.register()))


def schreiben(ziel, a=None):
    daten = inhalt(laden((a or ziel/"a")/"ergebnis.json"), laden(ziel/"b"/"ergebnis.json"),
                    laden(ziel/"c"/"ergebnis.json"), laden(ziel/"b"/"schwellen.json"))
    vorlage = Path(__file__).with_name("auswertung.html").read_text(encoding="utf-8")
    wert = json.dumps(daten, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    html = vorlage.replace("/*DATEN*/null", wert.replace("<", r"\u003c"))
    (ziel/"Auswertung.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ausgabe", type=Path, required=True)
    p.add_argument("--blindprobe", type=Path)
    args = p.parse_args()
    schreiben(args.ausgabe, args.blindprobe)
