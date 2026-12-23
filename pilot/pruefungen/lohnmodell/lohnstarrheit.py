"""O.1. Richtung und Höhe des jährlichen nominalen Stundenlohns bei Verbleib."""
from bisect import bisect_right
from functools import lru_cache
from itertools import accumulate
from math import expm1
from statistics import mean

from . import lohntrend as t
from .lohntrend import b,w


def verteilung(daten,art,tab):
    """Negative und positive Änderung getrennt, in Prozent. Null ist ein eigener Zustand."""
    jahre = [row for y,row in daten["de"].items() if art!="hoch" or 1990<=int(y)<=1992]
    h = [mean(row[j]/sum(row) for row in jahre) for j in range(101)]
    minus,plus = sum(h[:50]),sum(h[51:])
    if art=="grund":
        minus,plus = [mean(daten["us"][k])/100 for k in ("minus","plus")]
    elif art not in ("O","hoch","breit"):
        raise ValueError(art)
    if min(minus,plus,1-minus-plus)<=0:
        raise ValueError("Anteile")
    # Logklassen in relative Änderungen umrechnen. Die Nullklasse bleibt separat.
    paare = [(100*expm1((j-50+(.5 if j<50 else -.5))/100),a)
             for j,a in enumerate(h) if j!=50 and a>0]
    if art=="breit":
        c,x = tab["verbleib"]
        paare = [(r,v-u) for r,u,v in zip(x,[0.]+c,c+[1.]) if r]
    def teil(neg):
        werte,masse = zip(*[(x,a) for x,a in paare if (x<0)==neg])
        total = sum(masse)
        p = [a/total for a in masse]
        return list(accumulate(p))[:-1],werte,p
    return (minus,1-minus-plus,plus),teil(True),teil(False)


def spaet(verteilung):
    """Fester Trend wie N.1. Die negative Seite ist durch den Juli-Mindestlohn begrenzt."""
    (d,_,p),(cd,xd,wd),(cp,xp,wp) = verteilung
    up = sum(x*a for x,a in zip(xp,wp))

    @lru_cache(maxsize=6000)
    def faktor(s,ziel):
        if s<1045 or ziel<=0:
            raise ValueError("Startlohn oder Wachstum")
        unten = 100*(1045/s-1)
        down = sum(max(unten,x)*a for x,a in zip(xd,wd))
        return unten,(ziel-d*down)/(p*up)

    def ziehen(s,ziel,u):
        unten,f = faktor(s,ziel)
        if u<d:
            return max(unten,xd[bisect_right(cd,u/d)])
        if u<1-p:
            return 0.
        return f*xp[bisect_right(cp,(u-1+p)/p)]
    return ziehen


def frueh(verteilung,tab,grenzen):
    """Gleiche Klassenwechsel wie M.1. Nur Angebote innerhalb der Startklasse ersetzen."""
    (d,n,_),(cd,xd,_),(cp,xp,_) = verteilung
    alt = b.verteilung(tab,grenzen)

    @lru_cache(maxsize=12000)
    def raum(s,gew):
        i = bisect_right(grenzen,s)
        a,bis = (300,*grenzen)[i],grenzen[i]-1
        m = b.massen(b.kanten(tab["verbleib"],s,grenzen),gew)
        links = sum(m[:i])
        rechts = links+m[i]
        # Unvermeidliche Bandabstiege und -aufstiege gehen vor den Sollquoten.
        minus = links if s==a else min(rechts,max(links,d))
        null = rechts if s==bis else min(rechts,minus+n)
        return a,bis,links,minus,null,rechts

    def ziehen(s,los,gew):
        termin,angebot = alt(s,los,gew)
        if s is None or s>=grenzen[-1]:
            return termin,angebot
        a,bis,lo,u0,u1,hi = raum(s,tuple(gew[int(s>=grenzen[0])]))
        u = los[1]
        if lo<=u<hi:
            if u<u0:
                x = xd[bisect_right(cd,(u-lo)/(u0-lo))]
                wert = max(a,min(s-1,round(s*(1+x/100))))
            elif u<u1:
                wert = s
            else:
                x = xp[bisect_right(cp,(u-u1)/(hi-u1))]
                wert = min(bis,max(s+1,round(s*(1+x/100))))
            angebot["verbleib"] = 100*(wert/s-1)
        return termin,angebot
    return ziehen


def angebot22(v,plan,tab):
    basis = t.regel(plan,tab,"N")
    ziele = t.ziel(plan,"N")
    neu = spaet(v)

    def angebot(s,block,los):
        monat,werte = basis(s,block,los)
        werte["verbleib"] = neu(s,ziele[int(s>=1200)][12],los[0])
        return monat,werte
    return angebot
