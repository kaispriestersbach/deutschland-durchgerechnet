"""Explorative Monatsrechnung für S2. Alle Beträge und Regeln sind erfunden."""
from dataclasses import asdict, dataclass
from functools import lru_cache
from itertools import product
from math import sqrt
from statistics import mean, stdev
from typing import NamedTuple

from .modell import B, ZIEL, brutto


@dataclass(frozen=True)
class Haushalt:
    name: str
    kind: bool
    zweit_cent: int
    zweit_stunden: int
    warm_cent: int
    sockel_cent: int


TYPEN = {
    "allein": Haushalt("Alleinlebend", False, 0, 0, 55000, 85000),
    "ein_elternteil": Haushalt("Alleinerziehend", True, 0, 0, 75000, 115000),
    "paar_teil": Haushalt("Zwei Eltern · 1.000 € Zweitverdienst", True, 100000, 96, 95000, 145000),
    "paar_voll": Haushalt("Zwei Eltern · 2.600 € Zweitverdienst", True, 260000, 160, 95000, 145000),
}
# Der letzte Fall behält denselben Modellanspruch wie der erste, ohne Auszahlung.
BEZUG = {"hoch": (80, True), "niedrig": (40, True), "kein": (80, False)}
TARIFE = ("stunden", "pauschale")
REGELN = dict(beitrag_prozent=20, steuer_prozent=20, frei_cent=80000,
              fahrt_cent=400, betreuung_cent_stunde=300, pauschale_cent=24000,
              bedarf_stunden=240, zweit_sorge_stunden=60, tage=31,
              schlaf_stunden_tag=8, sonstige_stunden_tag=3)


class Konto(NamedTuple):
    brutto_cent: int
    zweit_cent: int
    beitrag_cent: int
    steuer_cent: int
    anspruch_cent: int
    zahlung_cent: int
    verfuegbar_cent: int
    warm_cent: int
    wege_cent: int
    betreuung_cent: int
    budget_cent: int
    arbeit_min: int
    weg_min: int
    sorge_min: int
    extern_min: int
    rest_min: int
    zweit_arbeit_min: int
    zweit_weg_min: int
    zweit_sorge_min: int
    zweit_rest_min: int  # strukturell null bei nur einer erwachsenen Person


def zustand(jobs):
    if not isinstance(jobs, tuple):
        raise ValueError("Vollständiger Jobbestand erforderlich")
    return brutto(jobs), sum(j.zeit for j in jobs)


def anteil(cent, prozent):
    return (cent * prozent + 50) // 100


def konto(z, typ, bezug, tarif):
    """Erst je Person beide Jobs addieren, dann Abzüge, Zahlung und Kosten berechnen."""
    lohn, arbeit = z
    if (any(type(x) is not int or x < 0 for x in z) or typ not in TYPEN
            or bezug not in BEZUG or tarif not in TARIFE):
        raise ValueError("Ungültige Eingabe für die Kunstrechnung")
    h, r = TYPEN[typ], REGELN
    entzug, abruf = BEZUG[bezug]
    brutti = (lohn, h.zweit_cent)
    beitrag = sum(anteil(x, r["beitrag_prozent"]) for x in brutti)
    steuer = sum(anteil(max(0, x-r["frei_cent"]), r["steuer_prozent"]) for x in brutti)
    netto = sum(brutti) - beitrag - steuer
    anspruch = max(0, h.sockel_cent - anteil(netto, entzug))
    zahlung = anspruch if abruf else 0
    verfuegbar = netto + zahlung

    # Ein Wegpaar je angefangenen acht Stunden. 45 von 60 Minuten überschneiden
    # sich im Kunstfall mit Betreuungsbedarf. Die zweite Person übernimmt zuerst.
    weg, weg2 = (arbeit+7)//8, (h.zweit_stunden+7)//8
    wege_cent = (weg+weg2) * r["fahrt_cent"]
    bedarf = 60*r["bedarf_stunden"] if h.kind else 0
    sorge2 = 60*r["zweit_sorge_stunden"] if h.zweit_stunden and h.kind else 0
    extern = max(0, min(bedarf, 45*(arbeit+weg)) - sorge2)
    sorge = bedarf - sorge2 - extern
    zeit = 60*r["tage"]*(24-r["schlaf_stunden_tag"]-r["sonstige_stunden_tag"])
    rest = zeit - 60*(arbeit+weg) - sorge
    rest2 = zeit - 60*(h.zweit_stunden+weg2) - sorge2 if h.zweit_stunden else 0
    if min(rest, rest2, sorge) < 0:
        raise ValueError("Zeitkonto überbucht")
    kosten = (extern*r["betreuung_cent_stunde"]+30)//60
    if tarif == "pauschale" and h.kind:
        kosten = r["pauschale_cent"]
    budget = verfuegbar - h.warm_cent - wege_cent - kosten
    return Konto(lohn, h.zweit_cent, beitrag, steuer, anspruch, zahlung, verfuegbar,
                 h.warm_cent, wege_cent, kosten, budget, 60*arbeit, 60*weg, sorge,
                 extern, rest, 60*h.zweit_stunden, 60*weg2, sorge2, rest2)


def mittel(konten):
    return {feld: sum(spalte)/len(konten)
            for feld, spalte in zip(Konto._fields, zip(*konten))}


def kontrast(serie):
    return dict(mittel=mean(serie), mcse=stdev(serie)/sqrt(len(serie)))


def vergleich(ohne, mit, n):
    """Die Reihenfolge ist Lauf, dann feste Profil-ID. Keine Auswahl nach Jobstatus."""
    differenzen = [b.budget_cent-a.budget_cent for a, b in zip(ohne, mit)]
    laufmittel = [sum(differenzen[i:i+n])/n for i in range(0, len(mit), n)]
    sortiert = sorted(differenzen)
    m = len(mit)
    ausgabe = dict(mit=mittel(mit), delta_cent=kontrast(laufmittel),
                   dezile_cent=[sortiert[(q*m-1)//10] for q in range(1, 10)],
                   mehr_prozent=100*sum(x > 0 for x in differenzen)/m,
                   gleich_prozent=100*differenzen.count(0)/m,
                   weniger_prozent=100*sum(x < 0 for x in differenzen)/m,
                   negativ_prozent=100*sum(x.budget_cent < 0 for x in mit)/m,
                   gegenlaeufig_prozent=100*sum(
                       (b.brutto_cent-a.brutto_cent)*delta < 0
                       for a, b, delta in zip(ohne, mit, differenzen))/m)
    return ausgabe, laufmittel


def auswerten(basis, laeufe, pfade):
    """Jede Zeile enthält einen vollständigen Satz gepaarter Monatszustände."""
    n = len(basis)
    keys = {"ohne", *pfade}
    if (not n or len(laeufe) < 2 or any(len(lauf) != n or any(set(z) != keys for z in lauf)
                                      for lauf in laeufe)):
        raise ValueError("Unvollständige Haushaltspaare")
    daten = [zeile for lauf in laeufe for zeile in lauf]
    varianten = {}
    for bezug, tarif in product(BEZUG, TARIFE):
        typen, serien = {}, {}
        for typ in TYPEN:
            # Gleiche Monatszustände teilen ein unveränderliches Konto, keine Gewichte.
            @lru_cache(maxsize=None)
            def rechnen(z):
                return konto(z, typ, bezug, tarif)

            ohne = [rechnen(z["ohne"]) for z in daten]
            typen[typ] = dict(basis=mittel([rechnen(z) for z in basis]),
                              ohne=mittel(ohne), pfade={})
            serien[typ] = {}
            for k in pfade:
                werte, serien[typ][k] = vergleich(ohne, [rechnen(z[k]) for z in daten], n)
                typen[typ]["pfade"][k] = werte
            rechnen.cache_clear()
        for typ, werte in typen.items():
            for k, pfad in werte["pfade"].items():
                pfad["abstand_zu_alleinerziehend_cent"] = kontrast([
                    a-b for a, b in zip(serien[typ][k], serien["ein_elternteil"][k])])
        varianten[bezug+"_"+tarif] = typen
    return dict(status="Kunsthaushalte", freigabe=False, empirisch=None, rechtsstand=None,
                basis=B, ziel=ZIEL, n=n, laeufe=len(laeufe), regeln=REGELN, bezug=BEZUG,
                typen={k: asdict(h) for k, h in TYPEN.items()}, varianten=varianten)
