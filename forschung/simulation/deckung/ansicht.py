"""Lokale Sicht auf die geprüften Aggregate ohne externe Abfragen."""
import json
from pathlib import Path
from .modell import ORT, PARTEIEN, lesen


def schreiben(ziel):
    daten = dict(parteien=PARTEIEN)
    for name in ("gruppen", "jahre", "robustheit", "register"):
        daten[name] = lesen(ORT/"ergebnisse"/(name+".csv"))
    js = json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    html = (ORT/"ansicht.html").read_text(encoding="utf-8").replace("__DATEN__", js)
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel/"index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    schreiben(Path("output/forschung/programmdeckung-80"))
