"""Offline-Ansicht der geprüften Aggregattabellen."""
import argparse
import json
from pathlib import Path

from .pruefen import ERGEBNIS, ORT, PARTEIEN, lesen


def schreiben(ziel):
    daten = dict(parteien=PARTEIEN)
    for name in ("gruppen", "jahre", "wechsel", "annahmen"):
        zeilen = lesen(ERGEBNIS/(name+".csv"))
        if name == "annahmen":
            zeilen = [z for z in zeilen if z["annahme"] in ("haupt", "nachbau", "flach", "konzentriert", "halbe_basis")]
        daten[name] = zeilen
    js = json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = (ORT/"ansicht.html").read_text(encoding="utf-8").replace("__DATEN__", js)
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel/"index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ziel", type=Path, default=Path("output/forschung/finanzierung-80"))
    schreiben(parser.parse_args().ziel)
