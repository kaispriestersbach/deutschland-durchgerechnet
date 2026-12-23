"""Reproduktion der engen Titelauswahl aus dem BMF-Soll 2025 in Tausend Euro."""
import csv
from hashlib import sha256
from pathlib import Path
import sys

from ..steuer.pruefen import tabelle
from ..steuer.regeln import fordere

ZIEL = Path(__file__).with_name("titel.csv")
SHA = "4ea460d3732f69532f6e41b614a4de737cdccfc7a80bc37a3d11218dc7836bc3"


def auszug(pfad):
    fordere(sha256(pfad.read_bytes()).hexdigest() == SHA, "Abweichende Quelldatei")
    with pfad.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter=";"):
            k, t = r["kapitel"], r["titel"]
            if r["einahmen-ausgaben"] != "A":
                continue
            if k == "2301" and t == "89611":
                gruppe = "zuschuss"
            elif k == "0212" and t in ("42201", "42801"):
                gruppe = "bundestag"
            elif r["kapitel-text"] == "Bundesministerium" and (
                    t in ("42201", "42801") or (k == "0512" and t in ("42211", "42811"))):
                gruppe = "ressort"
            else:
                continue
            yield dict(kapitel=k, titel=t, gruppe=gruppe, soll_tsd=int(r["soll "]),
                       seite=r["seite"], ressort=r["einzelplan-text"])


if __name__ == "__main__":
    fordere(tabelle(list(auszug(Path(sys.argv[1])))) == ZIEL.read_text(encoding="utf-8"),
            "Titelauszug weicht ab")
