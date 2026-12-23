"""Replizierbare Fortschreibung. Die Einkommensklasse ab bleibt die Herkunftszelle."""
from collections import Counter
import csv
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

from bevoelkerung.modell import wert
from bevoelkerung.steuer.modell import fein
from programmauftrag.r1.konten import cent, fordere, teile

ORT = Path(__file__).resolve().parent
TYP = {"Allein": "A1_NCH", "Alleinerziehend": "A1_CH", "Paar": "CPL_NCH",
       "PaarMitKind": "CPL_CH", "Sonstige": "OTH"}
KDU_25 = {(1, 0): 419, (2, 0): 559, (1, 1): 620, (1, 2): 722,
          (2, 1): 776, (2, 2): 895, (2, 3): 1123}


def lesen(name):
    with (ORT/(name+".csv")).open(encoding="utf-8") as datei:
        return list(csv.DictReader(datei, delimiter=";"))


def faktoren():
    r = {(z["Quelle"], z["Code"]): Fraction(z["Ziel"])/Fraction(z["Basis"])
         for z in lesen("eurostat")}
    haushalte = r["typ", "TOTAL"]
    out = {k: v/haushalte if q in ("bilanz", "konten") else v
           for (q, k), v in r.items() if q != "haus"}
    out.update(Haus=r["haus", "TOTAL"], Lohn=Fraction(1000, 799),
               GRV=Fraction(3932+4079, 3103+3203), Grund=Fraction(563, 416))
    return out


def skalieren(x, faktor):
    return None if x is None else cent(x*faktor.numerator, faktor.denominator)


def familienfaktor(kinder):
    n = int(kinder.rstrip("+")) if kinder.rstrip("+").isdigit() else 0
    n = max(1, n)
    return Fraction(n*255, min(n, 2)*194 + (200 if n >= 3 else 0) + max(0, n-3)*225)


def frei(h):
    return h.oeffentlich-(h.kindergeld_mittel or 0)-(h.algii or 0)


def anteile(daten):
    # GRV proportional aus dem noch nicht aufgeschlüsselten Teil der öffentlichen Zahlungen.
    summen, masse = Counter(), Counter()
    for f in daten:
        h = f.h
        key = h.typ, h.ab
        summen[key] += frei(h)*h.gewicht
        masse[key] += h.gewicht
    for z in lesen("evs"):
        key = z["Typ"], int(z["Ab"])
        rente = wert(z["GRV"])
        quote = Fraction(0)
        if rente is not None and summen[key]:
            quote = min(Fraction(1), Fraction(rente*masse[key], summen[key]))
        yield key, (quote, wert(z["Mietwert"]))


def betraege(h, r, zerlegung, *, lohn="Lohn", bestandswechsel=True):
    quote, miete = zerlegung[h.typ, h.ab]
    grv = skalieren(frei(h), quote)
    kg = skalieren(h.kindergeld_mittel, familienfaktor(h.kinder))
    grund = skalieren(h.algii, r["Grund"])
    oeff = (kg or 0)+(grund or 0)+skalieren(grv, r["GRV"])+skalieren(frei(h)-grv, r["D62"])
    kapital = h.vermoegenseinkommen
    if kapital is not None:
        # Der unterstellte Nettomietwert kann auch negativ sein.
        kapital = skalieren(miete or 0, r["CP041"])+skalieren(kapital-(miete or 0), r["D4"])
    erwerb = skalieren(h.erwerb, r[lohn])
    rest = h.brutto-h.oeffentlich-(h.erwerb or 0)-(h.vermoegenseinkommen or 0)
    brutto = (erwerb or 0)+(kapital or 0)+oeff+skalieren(rest, r["CP00"])
    netto = cent(h.netto*brutto, h.brutto)
    wohnen = skalieren(h.wohnen, r["CP04"])
    nahrung = skalieren(h.nahrung, r["CP01"])
    konsum = wohnen+nahrung+skalieren(h.konsum-h.nahrung-h.wohnen, r["CP00"])
    bestand = {}
    if bestandswechsel:
        bestand = dict(geld=skalieren(h.geld, r["F"]), immobilien=skalieren(h.immobilien, r["Haus"]),
                       schulden=skalieren(h.schulden, r["F4"]))
    return replace(h, brutto=brutto, netto=netto, erwerb=erwerb, vermoegenseinkommen=kapital,
                   oeffentlich=oeff, algii=grund, kindergeld_mittel=kg, konsum=konsum,
                   wohnen=wohnen, nahrung=nahrung, teilkorb_cent=skalieren(h.teilkorb_cent, r["CP01"]),
                   **bestand)


def gewichten(daten, r):
    # Typwachstum auf EVS-Basis, keine Ausweitung auf die LFS-Gesamtzahl.
    roh = {f.h.id: skalieren(f.h.gewicht*10**9, r[TYP[f.h.typ]]) for f in daten}
    w = teile(sum(f.h.gewicht for f in daten), roh)
    return [replace(f, h=replace(f.h, gewicht=w[f.h.id])) for f in daten]


def staende():
    basis = list(fein())
    fordere(len({f.h.id for f in basis}) == len(basis), "Doppelte Profile")
    r, z = faktoren(), dict(anteile(basis))

    def neu(**kwargs):
        return [replace(f, h=betraege(f.h, r, z, **kwargs)) for f in basis]

    betrag = neu()
    return {"2018": basis, "Ströme": neu(bestandswechsel=False), "Bestände": betrag,
            "Unterkunft": betrag, "2025": gewichten(betrag, r),
            "Lohnsumme": gewichten(neu(lohn="D11"), r)}
