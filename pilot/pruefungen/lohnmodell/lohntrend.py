"""N.1. Zeitgenössischer nominaler Lohnpfad für August 2022 bis Oktober 2023."""
from bisect import bisect_right
from dataclasses import replace
from functools import lru_cache
from math import exp
from random import Random
from statistics import mean

from .mobilpfade import g, w, b

PLAN = g.ORT/"lohntrend.json"


def ziel(plan,art):
    """Erwartete kumulierte Änderung in Prozent, Monat 0 ist Juli 2022."""
    if art not in plan["varianten"]:
        raise ValueError(art)
    q = plan["tarif"]["fach"]
    m0,m1 = plan["stunden"]["median"]
    drift = (m1/m0)/(q[4]/q[0])
    d = mean(plan["vorlauf"]["log"])
    bach = plan["bachmann"]
    def index(t):
        j,r = divmod(t,3)
        f = q[j+1]/q[1]
        return f*(q[j+2]/q[j+1])**(r/3) if r else f
    def faktor(t,band):
        if art=="tarif":
            return index(t)
        if art=="soep":
            soll = 1+(bach["beobachtet"][band]-bach["netto"][band])/100
            return index(t)*(soll/index(12))**(t/12)
        n = 0 if band or art=="ohne" else t/3 if art=="vier" else min(1,t/3)
        return index(t)*drift**(t/12)*exp(n*d)
    return [[100*(faktor(t,i)-1) for t in range(16)] for i in range(2)]


def verteilung(tab,breite,starr=False):
    """Verschiebung nach Ausgangslohn. Erwartung nach Sockel, vor Cent-Rundung."""
    cdf,v = tab
    grenzen = [0.]+cdf+[1.]
    x = [r*breite for r in v]
    suffix = [0.]*(len(x)+1)
    for i in reversed(range(len(x))):
        suffix[i] = suffix[i+1]+x[i]*(grenzen[i+1]-grenzen[i])

    @lru_cache(maxsize=6000)
    def lage(s,soll):
        if s<1045 or soll<0:
            raise ValueError("Ausgangspunkt oder Zuwachs")
        boden = 0. if starr else 100*(1045/s-1)
        lo,hi = boden-x[-1],soll-x[0]
        for _ in range(45):
            a = (lo+hi)/2
            j = bisect_right(x,boden-a)
            mu = boden*grenzen[j]+suffix[j]+a*(1-grenzen[j])
            if mu<soll:
                lo = a
            else:
                hi = a
        return (lo+hi)/2

    def ziehen(s,soll,u):
        wert = x[bisect_right(cdf,u)]+lage(s,soll)
        return max(0.,wert) if starr else wert
    return ziehen


def kalender(reihe):
    # Genau ein möglicher Lohntermin im ersten Block. Im zweiten Block
    # folgt nur der bis Oktober beobachtbare Teil des Folgejahrs.
    jahresrate = reihe[12]
    if jahresrate<=0 or any(a>b for a,b in zip(reihe,reihe[1:])):
        raise ValueError("Zeitprofil")
    erstes = [x/jahresrate for x in reihe[1:13]]
    zweites = [100*((100+x)/(100+jahresrate)-1)/jahresrate for x in reihe[13:16]]
    if zweites[-1]>1:
        raise ValueError("Folgequartal")
    return erstes,zweites


def regel(plan,tab,art):
    z = ziel(plan,art)
    termine = [kalender(row) for row in z]
    if art=="gleich":
        termine = [([i/12 for i in range(1,13)],zweites) for _,zweites in termine]
    r = plan["rwi"]
    praemie = r["wechsel"]["mittel"]-r["verbleib"]["mittel"]
    breite = .5 if art=="halb" else 1.
    intern = verteilung(tab["verbleib"],breite,starr=art=="starr")
    extern = verteilung(tab["wechsel"],breite)

    def angebot(s,block,los):
        u,v,t = los
        i = int(s>=1200)
        rate = z[i][12]
        zeit = bisect_right(termine[i][block],t)
        return zeit,dict(verbleib=intern(s,rate,u),wechsel=extern(s,rate+praemie,v))
    return angebot


def lose(p,seed,n):
    # Ranglose aus L.1 und M.1 bleiben identisch, Termin benötigt höhere Auflösung.
    rng = Random(f"trendzeit/{seed}/{p.id}")
    return [(u,v,rng.random()) for _,u,v in b.lose(seed,p,n)]


def ohne_tarif(p):
    jobs = p.vor[-1]
    if not jobs[0].tarif:
        return p
    h = replace(jobs[0],tarif=0)
    return replace(p,vor=p.vor[:-1]+((h,*jobs[1:]),))


def verlauf(p,markt,umfeld,daten,param,jahre,angebot,art):
    """Erwerbsereignisse wie bisher. Keine Übertragung der alten Lohngewichte."""
    person = p if art=="sockel" else ohne_tarif(p)
    angebote = []
    pfad = w.verlauf(person,markt,umfeld,daten,param,angebote,"L" if art=="mini" else "mini")
    s = markt.cent(person.vor[-1][0].satz)
    for i in range(len(daten)):
        if i%12==0:
            angebote.append(angebot(s,i//12,jahre[i//12]))
        a = next(pfad)
        if a:
            s = a[0].satz
        yield a
