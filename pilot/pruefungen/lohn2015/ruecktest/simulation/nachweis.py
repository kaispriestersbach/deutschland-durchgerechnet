"""Interaktive Teststärkekurven für die vier künstlichen Normalmodelle."""
import argparse
import json
from pathlib import Path

from . import vorhersagbarkeit as v


def kurven():
    daten = {}
    for name in v.DESIGNS:
        innen, gesamt = v.streuung(name)
        daten[name] = {}
        for regel, q in v.KRITISCH.items():
            p = v.teststaerke(q, innen, gesamt)
            soll = v.soll(q, innen, gesamt)
            sperren = v.sperren(v.FAELLE[name], "block_t")
            daten[name][regel] = dict(
                alarm=soll["fehlalarm_soll"],
                mindestbetrag=None if sperren else soll["mde_soll_cent"]/100,
                rmse=gesamt/100, werte=[p(i*100) for i in range(101)])
    return daten


def schreiben(ziel):
    vorlage = Path(__file__).with_name("nachweis_vorlage.html").read_text(encoding="utf-8")
    daten = json.dumps(kurven(), allow_nan=False)
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(vorlage.replace("/*KURVEN*/", daten), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ziel", type=Path)
    schreiben(parser.parse_args().ziel)
