"""Simulationspfade ohne Reform, mit getrennten Nennern für Studie und T+12."""
from collections import defaultdict
from dataclasses import replace
from statistics import mean

from ..lohn2022 import transfer as t
from .regel import Angebot, Kontrast

b, m, r = t.b, t.m, t.r
PROFILE = ("bonin", "burauel")
ALTER = {"juni15": 6, "juni16": 18, "okt": 1, "nov": 2, "dez": 3}


def abbildung(ps, soll):
    """Anker aus September für die untere Juli-Gruppe. Kein späterer Ergebniswert."""
    loehne = [p.vor[-1][0].satz for p in ps if r.unter(p.vor[-1][0])]
    def cent(w, a):
        if w >= 850:
            return t.cent(w, "band")
        return 1045 + int(155*((w-300)/550)**a)
    lo, hi = .1, 10.
    for _ in range(40):
        a = (lo+hi)/2
        if mean(cent(w, a) for w in loehne) > soll:
            lo = a
        else:
            hi = a
    return a, lambda w: cent(w, a)


def angebot(jobs, cent, boden, grenze):
    if not jobs:
        return None
    h = jobs[0]
    return Angebot(cent(h.satz)*h.zeit+h.zulage, h.zeit, h.form == "kurz", boden, grenze)


def eintragen(z, name, vor, nach, auch_form=False):
    oben = not r.unter(vor)
    kurz = vor.form == "kurz"
    z[name].add(oben, kurz, nach)
    if auch_form:
        z[name+("_mini" if kurz else "_sv")].add(oben, kurz, nach)


def pfad15(ps, markt, starts, ausgabe):
    z = defaultdict(Kontrast)
    for start in starts:
        u = r.umgebung(start, 24)
        for p in ps:
            pfad = list(m.verlauf(p, start, m.OHNE, u, monate=r.MONATE, markt=markt))
            basis = pfad[r.BASIS]
            vor = basis[0] if basis else None
            if ausgabe is not None and r.unter(p.vor[-1][0]):
                ausgabe[start].append((vor, angebot(pfad[r.JAN], int, 850, 45000)))
            if not vor or vor.brutto > 1000*vor.zeit:
                continue
            for name, ende in (("juni15", r.BASIS+12), ("juni16", r.BASIS+24)):
                if pfad[ende]:
                    eintragen(z, name, vor, angebot(pfad[ende], int, 850, 45000), True)
    return z


def start22(ps, cent):
    def begrenze(j):
        if j.form == "kurz":
            return replace(j, zeit=min(j.zeit, 45000//cent(j.satz)))
        return j
    return [replace(p, vor=p.vor[:-1]+(tuple(map(begrenze, p.vor[-1])),)) for p in ps]


def pfad22(ps, markt, starts, cent, ausgabe):
    z = defaultdict(Kontrast)
    september = []
    for start in starts:
        u = m.schocks(start, 24)
        for p in ps:
            juli = p.vor[-1]
            ziel = ausgabe is not None and r.unter(juli[0])
            monate = t.MONATE if ziel else t.MONATE[:5]
            pfad = [juli]+list(m.verlauf(p, start, m.OHNE, u, monate=monate, markt=markt))
            if ziel:
                ausgabe[start].append((juli[0], angebot(pfad[15], cent, 1200, 52000)))
            if pfad[2] and cent(pfad[2][0].satz) < 1200:
                september.append(cent(pfad[2][0].satz)/100)
            for i, name in enumerate(("okt", "nov", "dez")):
                vor, nach = pfad[i], pfad[i+3]
                if not vor or not nach or vor[0].betrieb != nach[0].betrieb:
                    continue
                if not 1045 <= cent(vor[0].satz) < 1300:
                    continue
                j = angebot(nach, cent, 1200, 52000)
                eintragen(z, name, vor[0], j, True)
                eintragen(z, name+"_450", vor[0], replace(j, grenze=45000))
    return z, mean(september)


def sammlung(ps, daten, starts, cent, jahr, mit_ziel=False):
    if jahr == 2022:
        ps = start22(ps, cent)
    elif jahr != 2015:
        raise ValueError("Reformjahr")
    out = {}
    for profil in PROFILE:
        markt = b.Markt(daten[profil], ps)
        ziel = defaultdict(list) if mit_ziel else None
        if jahr == 2015:
            z, sep = pfad15(ps, markt, starts, ziel), None
        else:
            z, sep = pfad22(ps, markt, starts, cent, ziel)
        out[profil] = (z, ziel, sep)
    return out
