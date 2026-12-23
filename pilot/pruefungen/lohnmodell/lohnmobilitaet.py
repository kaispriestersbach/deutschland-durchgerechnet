"""M.1. Bedingte Jahresverteilungen ohne Zugriff auf künftige Erwerbsereignisse."""
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from random import Random
from time import process_time, sleep

from . import wachstumspfade as l
from .wachstumspfade import w, g, k, REG

PLAN = g.ORT/"lohnmobilitaet.json"
EINS = (1.,1.,1.)


def ziele(daten):
    return {name:[[x/sum(row[1:]) for x in row[1:]] for row in daten["bonin"][name][1:3]]
            for name in ("ein_jahr","vorher")}


def kanten(tab,lohn,grenzen):
    """Masse links jeder Schwelle nach Cent-Rundung. Keine Interpolation über Lücken."""
    cdf,v = tab
    def links(ziel):
        lo,hi = 0,len(v)
        while lo<hi:
            i = (hi+lo)//2
            if round(lohn*(1+v[i]/100))<ziel:
                lo = i+1
            else:
                hi = i
        return 0. if not lo else (1. if lo==len(v) else cdf[lo-1])
    return tuple(map(links,grenzen))


def massen(kante,gew):
    a,b = kante
    x,y,z = a*gew[0],(b-a)*gew[1],(1-b)*gew[2]
    s = x+y+z
    return (x/s,y/s,z/s)


def rang(u,kante,gew):
    """Gleicher Rang im gewichteten Angebot, innerhalb der Zielklasse unverändert."""
    if gew==EINS:
        return u
    x,y,_ = massen(kante,gew)
    a,b = kante
    if u<x:
        return u*a/x
    if u<x+y:
        return a+(u-x)*(b-a)/y
    return b+(u-x-y)*(1-b)/(1-x-y)


def anpassen(ziel,fest,zellen):
    """Iterative proportionale Anpassung. Zeilensummen je Ausgangslohn bleiben fest."""
    n = sum(zellen.values())
    rest = [(n+sum(fest))*p-q for p,q in zip(ziel,fest)]
    if not n or min(rest)<=0:
        raise ValueError("Jahresziel mit unveränderten übrigen Fällen nicht erreichbar")
    gew = EINS
    for _ in range(500):
        ist = [0.,0.,0.]
        for kante,zahl in zellen.items():
            werte = massen(kante[:2],gew)
            if len(kante)==3:
                werte = (0.,werte[0]+werte[1],werte[2])
            for j,p in enumerate(werte):
                ist[j] += zahl*p
        if max(abs(x-y) for x,y in zip(ist,rest))<1e-8:
            return dict(gew=gew,regulaer=n,fest=fest,erwartet=[(x+y)/(n+sum(fest)) for x,y in zip(ist,fest)])
        if min(ist)<=0:
            break
        a,b,c = [x*y/z for x,y,z in zip(gew,rest,ist)]
        gew = (1.,b/a,c/a)
    raise ValueError("Keine Lösung für Jahresmatrix")


def lernen(ps,markt,param,tab,grenzen,ziel):
    fest = [[0]*3 for _ in ziel]
    zellen = [Counter() for _ in ziel]
    achse = g.z.zeitachse(2015)[0][:12]
    uhr = process_time()
    for seed in g.b.LERNEN:
        umfeld = g.z.umfeld(seed,2015)
        for i,p in enumerate(ps):
            if i%100==0:
                sleep(.85*(process_time()-uhr))
                uhr = process_time()
            start = p.vor[-1][0]
            band = bisect_right(grenzen,start.satz)
            daten = list(k.lose(p,seed,achse))
            lose = list(l.jahre(seed,p,tab,12))
            weg = list(w.verlauf(p,markt,umfeld,daten,param,lose,"L"))
            if not weg[-1]:
                continue
            ende = weg[-1][0]
            if start.form in REG and all(t and t[0].form in REG for t in weg):
                art = "verbleib" if start.betrieb==ende.betrieb else "wechsel"
                zellen[band][kanten(tab[art],start.satz,grenzen)] += 1
            else:
                fest[band][bisect_right(grenzen,ende.satz)] += 1
    return [anpassen(*args) for args in zip(ziel,fest,zellen)]


def gewichte(regeln,modus):
    potenzen = dict(L=(0,0),unten=(1,0),halb=(.5,.5),M=(1,1))[modus]
    return [tuple(x**e for x in r["gew"]) for r,e in zip(regeln,potenzen)]+[EINS]


def lose(seed,p,n):
    # Exakt dieselbe Ziehfolge wie in L.1, vor der Quantiltransformation.
    rng = Random(f"wachstum/{seed}/{p.id}")
    return [(rng.randrange(12),rng.random(),rng.random()) for _ in range(0,n,12)]


def verteilung(tab,grenzen):
    @lru_cache(maxsize=24000)
    def schnitt(art,s):
        return kanten(tab[art],s,grenzen)
    def ziehen(lohn,los,gew):
        monat,u,v = los
        a = gew[bisect_right(grenzen,lohn)] if lohn else EINS
        return monat,{art:w.quantil(tab[art],r if a==EINS else rang(r,schnitt(art,lohn),a))
                      for art,r in (("verbleib",u),("wechsel",v))}
    return ziehen


def verlauf(p,markt,umfeld,daten,param,jahre,gew,ziehen,gedaechtnis=None):
    # L.1 liest das Jahreslos erst am Blockanfang. Nur der letzte bekannte
    # Verdienst liegt dann vor. Beide Angebote entstehen vor dem ersten Wechsel.
    angebote = []
    pfad = w.verlauf(p,markt,umfeld,daten,param,angebote,"L")
    s = markt.cent(p.vor[-1][0].satz)
    vorjahr = None
    for i in range(len(daten)):
        if i%12==0:
            regel = gew
            if gedaechtnis and vorjahr is not None:
                grenze,korrektur = gedaechtnis
                f = korrektur[bisect_right(grenze,vorjahr)]
                regel = [tuple(x*y for x,y in zip(row,f)) for row in gew]
            angebote.append(ziehen(s,jahre[i//12],regel))
            vorjahr = s
        monat = next(pfad)
        s = monat[0].satz if monat else None
        yield monat


def zweijahr(ps,markt,param,tab,grenzen,ziel,regeln):
    """Ergänzende Korrektur nach Vorjahresband. Jahr eins bleibt identisch."""
    fest = [[0]*3 for _ in ziel]
    zellen = [Counter() for _ in ziel]
    achse = g.z.zeitachse(2015)[0][:24]
    ziehen = verteilung(tab,grenzen)
    gew = gewichte(regeln,"M")
    uhr = process_time()
    for seed in g.b.LERNEN:
        umfeld = g.z.umfeld(seed,2015)
        for i,p in enumerate(ps):
            if i%80==0:
                sleep(.85*(process_time()-uhr))
                uhr = process_time()
            band = bisect_right(grenzen,p.vor[-1][0].satz)
            daten = list(k.lose(p,seed,achse))
            weg = list(verlauf(p,markt,umfeld,daten,param,lose(seed,p,24),gew,ziehen))
            if not weg[-1]:
                continue
            ende = weg[-1][0]
            if all(t and t[0].form in REG for t in weg[11:]):
                start = weg[11][0]
                art = "verbleib" if start.betrieb==ende.betrieb else "wechsel"
                a = gew[bisect_right(grenzen,start.satz)]
                x,y,_ = massen(kanten(tab[art],start.satz,grenzen),a)
                # Einzelne alte Tarifsockel von 8,60 Euro sind ab 2015 bindend.
                # Die ersten beiden Rohklassen fallen dann in dieselbe Zielklasse.
                if ende.tarif>=grenzen[1]:
                    fest[band][2] += 1
                elif ende.tarif>=grenzen[0]:
                    # Die Korrektur wirkt vor dem Sockel. Solche Zeilen werden
                    # bei der Erwartungsbildung explizit zusammengefasst.
                    zellen[band][x,x+y,True] += 1
                else:
                    zellen[band][x,x+y] += 1
            else:
                fest[band][bisect_right(grenzen,ende.satz)] += 1
    return [anpassen(*args) for args in zip(ziel,fest,zellen)]
