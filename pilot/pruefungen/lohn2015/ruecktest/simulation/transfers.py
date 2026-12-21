"""Standardhaushalte mit laufenden Löhnen, höchstens einem vierjährigen Kind."""
from decimal import Decimal, ROUND_HALF_UP, localcontext
from typing import NamedTuple

from .abgaben import KV_ZUSATZ, lohnsteuer, pflicht, pruefe, rund, sozial

# § 12 WoGG, Anlagen zu § 19. Spalten sind die Mietenstufen I bis VI.
HOECHST = {
    2015: ((292, 308, 330, 358, 385, 407), (352, 380, 402, 435, 468, 501),
           (424, 451, 479, 517, 556, 594)),
    2016: ((312, 351, 390, 434, 482, 522), (378, 425, 473, 526, 584, 633),
           (450, 506, 563, 626, 695, 753)),
}
# Untergrenzen für M und Y, dann a, b, c in Hundertmillionsteln.
WOHN = {
    2015: ((45, 205, 6300000, 79630, 9102), (55, 245, 5700000, 57610, 6431),
           (65, 265, 5500000, 51760, 3250)),
    2016: ((54, 396, 4000000, 63000, 13800), (67, 679, 3000000, 44000, 10300),
           (79, 906, 2000000, 38000, 8300)),
}
# Regelbedarf allein, je Partner, U6. KiZ-Wohnanteile in Basispunkten.
BEDARF = {2015: (39900, 36000, 23400), 2016: (40400, 36400, 23700)}
ANTEILE = {2015: (7675, 8325), 2016: (7664, 8316)}


def wohngeld(jahr, n, stufe, kalt, einkommen):
    """Bruttokaltmiete und bereits bereinigtes monatliches Gesamteinkommen in Cent."""
    pruefe(jahr, n, stufe, kalt, einkommen)
    if not (1 <= n <= 3 and 1 <= stufe <= 6):
        raise ValueError("Haushaltsgröße oder Mietenstufe nicht unterstützt")
    m = min(kalt, HOECHST[jahr][n-1][stufe-1]*100)
    m_min, y_min, a, b, c = WOHN[jahr][n-1]
    def wert(cent, grenze):
        if jahr == 2015:
            return Decimal(max(grenze, ((cent+999)//1000)*10-5))
        return max(Decimal(grenze), Decimal(cent)/100)

    with localcontext() as ctx:
        ctx.prec = 32
        ctx.rounding = ROUND_HALF_UP
        m, y = wert(m, m_min), wert(einkommen, y_min)
        z1 = ((a+b*m+c*y)/10**8).quantize(Decimal("1e-10"))
        z2 = (z1*y).quantize(Decimal("1e-10"))
        z3 = m-z2
        z4 = (z3*(108 if jahr == 2015 else 115)/100).quantize(Decimal("1e-10"))
        euro = int(z4.to_integral_value())
        return euro*100 if euro >= 10 else 0


def kindergeld(jahr, monat):
    """Ein erstes Kind. Anspruch, angenommener Zufluss, Anrechnung im SGB II."""
    pruefe(jahr, monat)
    if not 1 <= monat <= 12:
        raise ValueError("Unbekannter Monat")
    if jahr == 2016:
        return 19000, 19000, 19000
    return 18800, (18400 if monat < 9 else 18800) + (3200 if monat == 10 else 0), 18400


def freibetrag(brutto, kind, kosten=0):
    """§ 11b Abs. 2 und 3 SGB II. Kosten sind die belegte Summe nach Abs. 1 Nr. 3–5."""
    if any(type(x) is not int or x < 0 for x in (brutto, kosten)) or type(kind) is not bool:
        raise ValueError("Angaben zum Freibetrag fehlen")
    grund = max(10000, kosten) if brutto > 40000 else 10000
    stufe1 = max(0, min(brutto, 100000)-10000)
    stufe2 = max(0, min(brutto, 150000 if kind else 120000)-100000)
    return min(brutto, grund+rund(2*stufe1+stufe2, 10))


class Offen(ValueError):
    """Die Rechtsabbildung reicht für diesen Jobbestand nicht aus."""


class Person(NamedTuple):
    brutto: int
    beitraege: int
    steuer: int
    soli: int
    netto: int
    anrechenbar: int
    wogg_jahr: int


def person(jahr, monat, jobs, klasse, kind):
    """Regelmäßige Monatsentgelte je Arbeitgeber. Gewerbliche Minijobs mit RV-Befreiung."""
    if not isinstance(jobs, tuple) or any(type(x) is not int or x <= 0 for x in jobs):
        raise ValueError("Vollständige Liste positiver Jobentgelte erforderlich")
    if len(jobs) > 2 or (len(jobs) == 2 and min(jobs) > 45000):
        raise Offen("Weitere reguläre Jobs benötigen eine eigene Abrechnung")
    brutto = sum(jobs)
    zusammen = len(jobs) == 2 and max(jobs) <= 45000 < brutto
    if zusammen:
        regulaer = brutto
        sv = sum(sum(pflicht(jahr, x, brutto, kind, KV_ZUSATZ[jahr])) for x in jobs)
        loehne = [(jobs[0], klasse), (jobs[1], 6)]
    else:
        regulaer = max(jobs) if brutto > 45000 else 0
        sv = sum(sozial(jahr, regulaer, kind))
        loehne = [(regulaer, klasse)]
    mini = brutto-regulaer
    lst, soli = map(sum, zip(*(lohnsteuer(jahr, monat, x, k, kind) for x, k in loehne)))
    netto = brutto-sv-lst-soli
    anrechnung = max(0, netto-freibetrag(brutto, kind))
    # Neuantrag mit konstant erwartetem Monatslohn. Steuerzahlung im BWZ als
    # Szenario aus laufender Lohnsteuer, ohne Sondereffekt der Dezemberkorrektur.
    steuerpflicht = any(lohnsteuer(jahr, 1, x, k, kind)[0] > 0 for x, k in loehne)
    abzug = (20 + 10*steuerpflicht) if regulaer else (6 if jahr == 2015 else 0)
    einkuenfte = max(0, 12*regulaer-100000) + 12*mini
    return Person(brutto, sv, lst, soli, netto, anrechnung, rund(einkuenfte*(100-abzug), 100))


def kinderzuschlag(jahr, monat, paar, brutto, bereinigt, elternbedarf, warm):
    """Höhenprüfung für ein Kind ohne eigenes Einkommen, vor Bedarfsdeckung."""
    pruefe(jahr, monat, brutto, bereinigt, elternbedarf, warm)
    if type(paar) is not bool or not 1 <= monat <= 12:
        raise ValueError("Haushalt oder Monat unklar")
    grenze = elternbedarf+rund(warm*ANTEILE[jahr][int(paar)], 10000)
    maximum = 16000 if jahr == 2016 and monat >= 7 else 14000
    if brutto < (90000 if paar else 60000) or bereinigt > grenze+maximum:
        return 0
    return maximum-500*(max(0, bereinigt-grenze)//1000)


class Monat(NamedTuple):
    brutto: int
    beitraege: int
    steuer: int
    soli: int
    netto: int
    kindergeld: int
    bedarf: int
    anrechenbar: int
    wohngeld: int
    kinderzuschlag: int
    alg2: int
    verfuegbar: int
    budget: int


def haushalt(jahr, monat, jobs, typ, kalt, stufe):
    """Annahme vollständiger Beantragung. Keine anderen Einkünfte, keine Sonderbedarfe."""
    pruefe(jahr, monat, kalt, stufe)
    if kalt > typ.warm_cent or not kalt:
        raise ValueError("Bruttokaltmiete fehlt oder liegt über Warmmiete")
    paar, kind = bool(typ.zweit_cent), typ.kind
    personen = [person(jahr, monat, jobs, 4 if paar else 2 if kind else 1, kind)]
    if paar:
        personen.append(person(jahr, monat, (typ.zweit_cent,), 4, kind))
    gesamt = Person(*(sum(x) for x in zip(*personen)))
    allein, partner, u6 = BEDARF[jahr]
    mehr = rund(allein*36, 100) if kind and not paar else 0
    eltern = 2*partner if paar else allein+mehr
    bedarf = eltern + int(kind)*u6 + typ.warm_cent
    _, geld, kg_sgb = kindergeld(jahr, monat) if kind else (0, 0, 0)
    angerechnet = gesamt.anrechenbar+kg_sgb
    luecke = max(0, bedarf-angerechnet)
    frei = 0
    if kind and not paar:
        frei = 132000 if jahr == 2016 else (60000 if jobs else 0)
    y = rund(max(0, gesamt.wogg_jahr-frei), 12)
    wg = wohngeld(jahr, len(personen)+int(kind), stufe, kalt, y)
    kiz = kinderzuschlag(jahr, monat, paar, gesamt.brutto, gesamt.anrechenbar,
                         eltern, typ.warm_cent) if kind else 0
    # Keine Verzichtserklärung zum Mehrbedarf, keine gemischten Haushalte.
    if wg+kiz < luecke:
        wg = kiz = 0
        alg = luecke
    else:
        alg = 0
    verfuegbar = gesamt.netto+geld+wg+kiz+alg
    return Monat(*gesamt[:5], geld, bedarf, angerechnet, wg, kiz, alg,
                 verfuegbar, verfuegbar-typ.warm_cent)
