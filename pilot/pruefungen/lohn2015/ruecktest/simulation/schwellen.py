"""Interne Prüfung von Budgetänderungen. Nur synthetische Standardfälle."""
import argparse
import json
from dataclasses import replace
from itertools import product
from pathlib import Path

from . import bezug, recht, transfers
from .haushalte import TYPEN

MONATE = ((2015, 1), (2016, 1), (2016, 7))
NEBEN = (0, 20000)
RASTER = range(0, 300001, 1000)


def weg(konto):
    return "+".join(f for f in bezug.LEISTUNGEN if getattr(konto, f)) or "ohne"


def pruefe(konto, warm):
    if (konto.netto != konto.brutto-konto.steuer-konto.soli-konto.beitraege
            or konto.budget != konto.verfuegbar-warm
            or konto.verfuegbar != konto.netto+konto.kindergeld+sum(
                getattr(konto, f) for f in bezug.LEISTUNGEN)
            or konto.alg2 and (konto.wohngeld or konto.kinderzuschlag)
            or konto.alg2 and konto.alg2 != konto.bedarf-konto.anrechenbar
            or konto.anrechenbar+konto.alg2+konto.wohngeld+konto.kinderzuschlag < konto.bedarf):
        raise ValueError("Haushaltskonto widersprüchlich")


def budget(konto, szenario):
    """Erwartungswert in Tausendstel Cent. Kein Rundungsverlust beim Differenzieren."""
    z = bezug.erwartung(konto, szenario)
    return 1000*(konto.budget-konto.alg2-konto.wohngeld-konto.kinderzuschlag) + (
        z.alg2+z.wohngeld+z.kinderzuschlag)


def sprung(x, a, b):
    delta = {f: getattr(b, f)-getattr(a, f) for f in a._fields}
    return dict(ab_cent=x, bis_cent=x+delta["brutto"], von=weg(a), nach=weg(b),
                delta_cent=delta, erwartete_aenderung_millicent={
                    s: budget(b, s)-budget(a, s) for s in bezug.SZENARIEN})


def reihe(jahr, monat, name, miete, neben):
    if (jahr, monat) not in MONATE or neben not in NEBEN:
        raise ValueError("Ungeplante Konstellation")
    rabatt = recht.MIETEN[miete]
    typ = replace(TYPEN[name], warm_cent=TYPEN[name].warm_cent-rabatt)

    def konto(x):
        jobs = tuple(v for v in (x, neben) if v)
        k = transfers.haushalt(jahr, monat, jobs, typ, recht.KALT[name]-rabatt, recht.STUFE)
        pruefe(k, typ.warm_cent)
        return k

    werte = [konto(x) for x in RASTER]
    # Alle Centpaare in Rasterintervallen mit unterschiedlichen Leistungswegen.
    wechsel = []
    for x, a, b in zip(RASTER, werte, werte[1:]):
        if weg(a) != weg(b):
            for y in range(x, x+RASTER.step):
                neu = konto(y+1)
                if weg(a) != weg(neu):
                    wechsel.append(sprung(y, a, neu))
                a = neu
    grenzen = {45000-neben, 45000, 85000, 100000, 120000, 150000}
    paare = [sprung(x, a, b) for x, a, b in zip(RASTER, werte, werte[1:])]
    salden = {}
    for s in bezug.SZENARIEN:
        def diff(p):
            return p["erwartete_aenderung_millicent"][s]
        salden[s] = dict(rueckgang=sum(diff(p)<0 for p in paare),
                          konstant=sum(diff(p)==0 for p in paare),
                          anstieg=sum(diff(p)>0 for p in paare),
                          minimum=min(paare, key=diff)["ab_cent"])
    return dict(monat=f"{jahr}-{monat:02d}", typ=name, miete=miete,
                neben_cent=neben, warm_cent=typ.warm_cent, wechsel=wechsel,
                grenzpaare=[sprung(y, konto(y), konto(y+1))
                             for x in sorted(grenzen) for y in (x-1, x)],
                bilanz=salden, werte_cent=[list(k) for k in werte],
                budget_millicent={s: [budget(k,s) for k in werte] for s in bezug.SZENARIEN})


def versuch():
    reihen = [reihe(*zeit, name, m, n)
              for zeit, name, m, n in product(MONATE, TYPEN, recht.MIETEN, NEBEN)]
    return dict(freigabe=False, empirisch=None, spalten=transfers.Monat._fields,
                raster_cent=list(RASTER), reihen=reihen,
                rasterpunkte=len(reihen)*len(RASTER),
                wechsel=sum(len(r["wechsel"]) for r in reihen))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ausgabe", required=True, type=Path)
    ziel = p.parse_args().ausgabe
    ziel.mkdir(exist_ok=True, parents=True)
    (ziel/"schwellen.json").write_text(json.dumps(versuch(), ensure_ascii=False), encoding="utf-8")
