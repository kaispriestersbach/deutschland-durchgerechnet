"""Lokale, eigenständige Ansicht aus den überprüften Ergebnistabellen."""
import argparse
import json
import re
from pathlib import Path

from ...finanzierung.pruefen import lesen
from ...steuer.regeln import fordere
from ...steuer.vergleich import PARTEIEN

ORT = Path(__file__).resolve().parent
ZIEL = ORT.parents[3]/"output/forschung/simulation/gesamt/lauf6"


# Nur als Datei mitgeliefert, nicht in die Ansicht eingebettet.
NUR_DATEI = ("annahmen", "bausteine", "gewichte")
TABELLEN = ("annahmen", "bausteine", "gewichte", "gruppen", "jahre", "proben", "stabil", "vierjahre")


def export(ziel):
    ziel.mkdir(exist_ok=True, parents=True)
    inhalt = {"parteien": PARTEIEN}
    def wert(x):
        return float(x) if re.fullmatch(r"-?\d+(?:\.\d+)?(?:e[+-]?\d+)?", x) else x
    for tabelle in TABELLEN:
        pfad = ORT/"ergebnisse"/(tabelle+".csv")
        (ziel/pfad.name).write_bytes(pfad.read_bytes())
        if pfad.stem in NUR_DATEI:
            continue
        zeilen = lesen(pfad)
        inhalt[pfad.stem] = [list(zeilen[0])]+[[wert(v) for v in r.values()] for r in zeilen]
    for datei, name in (("Methode.md", "Methode.md"), ("README.md", "Ergebnisse.md")):
        s = (ORT/datei).read_text(encoding="utf-8").split("## Reproduktion")[0]
        s = re.sub(r"\[([^\]]+)\]\(\.\./[^)]+\)", r"\1", s)
        (ziel/name).write_text(s.replace("(README.md)", "(Ergebnisse.md)").replace("(ergebnisse/", "(").rstrip()+"\n", encoding="utf-8")
    vorlage = (ORT/"ansicht.html").read_text(encoding="utf-8")
    fordere(vorlage.count("/*DATEN*/") == 1, "Platzhalter")
    js = json.dumps(inhalt, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    (ziel/"index.html").write_text(vorlage.replace("/*DATEN*/", js.replace("<", "\\u003c")),
                                    encoding="utf-8")
    return ziel/"index.html"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ziel", type=Path, default=ZIEL)
    print(export(parser.parse_args().ziel))
