"""L.1. Empirische Verteilungen jährlicher Stundenlohnänderungen."""
from bisect import bisect_right
from itertools import accumulate
from math import sqrt

from . import lohnwechselpfade as k
from .lohnwechselpfade import g, REG, Job

PLAN = g.ORT/"lohnwachstum.json"


def anteil(wdn):
    return sum(a*p for a,p in zip(wdn["anteile"],wdn["wahrscheinlichkeit"]))/100


def verteilung(daten,p=1.,faktor=1.):
    """Erhalte Mittel und gewünschte Streuung auch bei zusätzlicher Masse in null."""
    pixel = daten["pixel"]
    if len(pixel)!=39 or min(pixel)<0 or not 0<p<=1 or faktor<0:
        raise ValueError("Histogramm oder Änderungsquote")
    punkte = [(i+(u+.5)/50,w) for i,w in enumerate(pixel) if w for u in range(50)]
    gewicht = sum(a for x,a in punkte)
    mu = sum(a*x for x,a in punkte)/gewicht
    sd = sqrt(sum(a*(x-mu)**2 for x,a in punkte)/gewicht)
    ziel = daten["mittel"]/p
    streuung = sqrt(((faktor*daten["sd"])**2+daten["mittel"]**2)/p-ziel**2)
    # Bei einer zusätzlichen Nullmasse kann die lineare Skalierung unter
    # -100 % fallen. Gebundene Punkte beim erneuten Zentrieren fixieren.
    werte = []
    rest = [(x,p*a/gewicht) for x,a in punkte]
    while rest:
        neu = [(ziel+streuung*(x-mu)/sd,w) for x,w in rest]
        if neu[0][0]>=-99:
            werte.extend(neu)
            break
        _,w = rest.pop(0)
        werte.append((-99.,w))
        masse = sum(a for x,a in rest)
        mu = sum(a*x for x,a in rest)/masse
        sd = sqrt(sum(a*(x-mu)**2 for x,a in rest)/masse)
        ziel = (daten["mittel"]+99*(p-masse))/masse
        streuung = sqrt(((faktor*daten["sd"])**2+daten["mittel"]**2-99**2*(p-masse))/masse-ziel**2)
    if p<1:
        werte.append((0.,1-p))
    werte.sort()
    grenze = list(accumulate(a for x,a in werte))[:-1]
    return grenze,[x for x,a in werte]


def tabellen(plan):
    r = plan["rwi"]
    return dict(verbleib=verteilung(r["verbleib"]),wechsel=verteilung(r["wechsel"]),
                wdn=verteilung(r["verbleib"],anteil(plan["wdn"])),
                halb=verteilung(r["verbleib"],faktor=.5),
                mittel=([],[r["verbleib"]["mittel"]]))


def quantil(tab,u):
    return tab[1][bisect_right(tab[0],u)]


def startjob(job,cent):
    return Job(job.betrieb,job.form,cent(job.satz),job.zeit,cent(job.tarif) if job.tarif else 0)


def verlauf(p,markt,umfeld,daten,param,lose,modus):
    """Alle ausgegebenen Löhne in Cent des Reformjahrs. Reihenfolge wie in K."""
    if modus=="K":
        for tag in k.verlauf(p,markt,umfeld,daten,param):
            yield (startjob(tag[0],markt.cent),*tag[1:]) if tag else ()
        return
    ext,std,tab,wage = param
    cent = markt.cent
    boden,schwelle = cent(300),cent(850)
    grenzen = [cent(w) for w in markt.basis.grenzen]
    h = startjob(p.vor[-1][0],cent)
    neben = len(p.vor[-1])>1
    for idx,(monat,u,ab,ein,firm,neu,zweit,ende,los,zeit,rund) in enumerate(daten):
        if idx%12==0:
            termin,wachstum = lose[idx//12]
            if h:
                start = max(h.satz,h.tarif) if idx and daten[idx-1][0]>=g.m.T else h.satz
                cdf = tab["unten" if start<schwelle else "nah"]
            gewechselt = False
        a = h.form if h else "ohne"
        b = g.FORMEN[bisect_right(cdf[a],u)]
        if b=="ohne":
            h,neben = None,False
            yield ()
            continue
        extern = not h or (firm+.5)<10000*ext.get(a,{}).get(b,.018)
        reg = a in REG and b in REG
        intern = not extern and (reg or (a==b=="kurz" and modus=="mini"))
        # In einem laufenden regulären Jahresblock ist der Betriebswechsel
        # ein neues Jahresziel. Kein zweiter Bonus auf eine vorherige Erhöhung.
        if intern or (extern and reg and modus!="intern"):
            s = h.satz
            if extern:
                s = max(boden,round(start*(1+wachstum["wechsel"]/100)))
                gewechselt = True
            elif not gewechselt and idx%12==termin:
                art = modus if modus in ("halb","wdn","mittel") else "verbleib"
                s = max(boden,round(start*(1+wachstum[art]/100)))
            t = h.zeit
            if a!=b:
                t = k.angebot(max(s,350),b,std[b][extern],rund)
            elif extern or neu<120:
                _,t = markt.angebot(1+bisect_right(grenzen,s),b,los)
            if b=="kurz":
                t = min(t,45000//s)
            else:
                if b=="teil":
                    s = max(s,350)
                    t = min(t,129)
                t = max(t,45000//s+1)
            h = Job(p.id+monat if extern else h.betrieb,b,s,t,0 if extern else h.tarif)
        else:
            alt = 1+bisect_right(grenzen,h.satz) if h else 0
            c = wage[a,b][alt][extern] if reg else markt.lohn[alt]
            klasse = 1+bisect_right(c,((ab if h else ein)+.5)/10000)
            if extern or a!=b or klasse!=alt or neu<120:
                s,t = markt.angebot(klasse,b,los)
                s = cent(s)
                if reg and a!=b:
                    t = k.angebot(s,b,std[b][extern],rund)
                h = Job(p.id+monat if extern else h.betrieb,b,s,t,0 if extern else h.tarif)
                start = s
                gewechselt = True
        if a!="ohne":
            neben = ende>=700 if neben else zweit<140
        s = max(h.satz,h.tarif) if monat>=g.m.T else h.satz
        j = Job(h.betrieb,b,s,max(1,h.zeit+zeit+umfeld[p.region,monat]))
        yield (j,None) if neben else (j,)
