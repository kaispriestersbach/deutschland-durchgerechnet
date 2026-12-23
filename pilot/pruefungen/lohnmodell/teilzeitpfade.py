"""J.1. Normalverläufe mit getrennten Wechseln im Betrieb und über Betriebsgrenzen."""
from bisect import bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
import gzip
from itertools import accumulate
import json
from pathlib import Path
from random import Random
from time import process_time, sleep
from typing import NamedTuple

from . import interaktionspfade as i
from .interaktionspfade import g

PLAN = g.ORT/"teilzeit.json"
AUS = Path("output/forschung/teilzeit")
ROH = AUS/"Pfade.json.gz"
REG = ("voll","teil")
ART = ("intern","extern")


def anteile(plan):
    """Stellenwechsel je Zelle, davon externer Teil. Diagonale ohne Richtung."""
    s,h = plan["stellen"],plan["stunden"]
    n = {f:[sum(r[0] for r in h[f][k]) for k in ART] for f in REG}
    alle = sum(a[1] for a in n.values())/sum(map(sum,n.values()))
    ziel,abstand = {},{}
    for a,b,check in zip(REG,REG[::-1],s["a1"]):
        if abs(sum(s[a][b])/(sum(s[a][a])+sum(s[a][b]))-check)>.0005:
            raise ValueError("A.1 passt nicht zu A.2")
        def wechsel(f):
            return s[a][f][1]/sum(s[a][f])
        ext = n[b][1]/sum(n[b])
        ziel[a] = {a:wechsel(a)*alle,b:wechsel(b)*ext}
        intern = (wechsel(b)-ziel[a][b])/(1-ziel[a][b])
        # Zusätzliche Stundenänderung gegenüber vergleichbaren Stelleninhabern.
        def delta(k):
            return sum(x-y for _,x,y in h[b][k])/2
        abstand[b] = delta("extern")-intern*delta("intern")
    return ziel,abstand


def betrieb(mat,ziel):
    """Ermittle die monatliche gemeinsame Wahrscheinlichkeit für Form und Verbleib."""
    a = [r[:2] for r in mat[:2]]
    jahr = g.b.potenz(a,12)
    soll = [[jahr[u][v]*(1-ziel[f][b]) for v,b in enumerate(REG)] for u,f in enumerate(REG)]
    # Betriebswechsel als absorbierenden dritten Zustand ergänzen, dann Monatswurzel.
    p = g.b.monatlich([[100*x,100*y,100*(1-x-y)] for x,y in soll]+[[0,0,100]],12)
    if any(abs(x-y)>1e-8 for s,t in zip(soll,g.b.potenz(p,12)) for x,y in zip(s,t)):
        raise ValueError("Jahresziel")
    ext = {f:{b:1-p[u][v]/a[u][v] for v,b in enumerate(REG)} for u,f in enumerate(REG)}
    if any(not 0<=v<=1 for z in ext.values() for v in z.values()):
        raise ValueError("Unmögliche Betriebsanteile")
    return ext


def intern_jahr(mat,ext):
    bleibt = [[v*(1-ext.get(a,{}).get(b,.018)) if "ohne" not in (a,b) else 0
               for b,v in zip(g.FORMEN,row)] for a,row in zip(g.FORMEN,mat)]
    return g.b.potenz(bleibt,12)


def parameter(plan,mat,y,k):
    ziel,diff = anteile(plan)
    neu = [row[:] for row in mat]
    ext = betrieb(mat,ziel)
    if k=="iab":
        # Nur die Vollzeitzeile ändern. Engen IAB-Nenner durch alle Betriebsbleiber annähern.
        lo,hi = 0.,mat[0][1]
        for _ in range(45):
            neu[0][1] = (lo+hi)/2
            neu[0][0] = sum(mat[0][:2])-neu[0][1]
            a = intern_jahr(neu,ext)[0]
            if a[1]/sum(a)<plan["iab"]:
                lo = neu[0][1]
            else:
                hi = neu[0][1]
        if abs(a[1]/sum(a)-plan["iab"])>1e-8:
            raise ValueError("IAB-Ziel nicht erreichbar")
    if k=="I":
        ext = {}
    std = {}
    for a,b in zip(REG,REG[::-1]):
        niveau = plan["bestand"]["soep" if k=="soep" else y][b]
        q = ext.get(a,{}).get(b,.018)
        std[b] = [(niveau+(j-q)*(0 if k=="gleich" else diff[b]))*4.33 for j in (0,1)]
    return dict(ext=ext,monat=neu,jahr=g.b.potenz(neu,12),intern=intern_jahr(neu,ext),
                stunden=std if k not in ("I","nur_betrieb") else {})


class Job(NamedTuple):
    betrieb: str
    form: str
    satz: int
    zeit: int
    tarif: int = 0
    zulage: int = 0

    @property
    def brutto(self):
        return self.satz*self.zeit+self.zulage


def lose(p,seed,achse):
    """Dieselbe Reihenfolge und dieselben Lose wie in G.1 für alle Varianten."""
    rng = Random(f"person/{seed}/{p.id}")
    status = Random(f"form/{seed}/{p.id}")
    for _ in p.vor[-1]:
        rng.randrange(100)
    for monat in achse:
        ab,ein,firm,neu,zweit,ende = (rng.randrange(10000) for _ in range(6))
        form,satz = rng.randrange(3),rng.randrange(775,1051)
        rng.randrange(4)
        zeit = rng.randint(-3,3)
        rund = rng.randrange(100)
        rng.randrange(100)
        yield monat,status.random(),ab,ein,firm,neu,zweit,ende,(satz-775)*3+form,zeit,rund


def angebot(satz,form,ziel,rund):
    # Abstand zur Monatsgrenze sichern. Das Los vermeidet systematische Rundung.
    h = int(ziel)+(rund+.5 < 100*(ziel-int(ziel)))
    if form=="teil":
        return min(129,max(h,45000//satz+1))
    return max(130,h)


def verlauf(p,markt,umfeld,daten,param):
    h = p.vor[-1][0]
    neben = len(p.vor[-1])>1
    ext,std,cdf = param
    for monat,u,ab,ein,firm,neu,zweit,ende,los,zeit,rund in daten:
        a = h.form if h else "ohne"
        b = g.FORMEN[bisect_right(cdf[a],u)]
        if b=="ohne":
            h,neben = None,False
            yield ()
            continue
        alt = markt.basis.klasse(h)
        klasse = 1+bisect_right(markt.lohn[alt],((ab if h else ein)+.5)/10000)
        extern = not h or (firm+.5)<10000*ext.get(a,{}).get(b,.018)
        if extern or a!=b or klasse!=alt or neu<120:
            s,t = markt.angebot(klasse,b,los)
            if std and a!=b and a in REG and b in REG:
                t = angebot(markt.cent(s),b,std[b][extern],rund)
            h = Job(p.id+monat,b,s,t) if extern else Job(h.betrieb,b,s,t,h.tarif)
        if a!="ohne":
            neben = ende>=700 if neben else zweit<140
        s = max(h.satz,h.tarif) if monat>=g.m.T else h.satz
        j = Job(h.betrieb,b,s,h.zeit+zeit+umfeld[p.region,monat])
        yield (j,None) if neben else (j,)


def messen(start,weg,z):
    """Erstes Jahr. Direktwechsel zwischen zwei Monaten und Jahresendpunkte getrennt."""
    a = start
    for jobs in weg[:12]:
        b = jobs[0] if jobs else None
        if a and b and a.form in REG and b.form in REG and a.form!=b.form:
            k = ART[a.betrieb!=b.betrieb]
            z["direkt",a.form,k,"n"] += 1
            z["direkt",a.form,k,"stunden"] += b.zeit
        a = b
    if start.form not in REG:
        return
    z["basis",start.form,"alle","n"] += 1
    if a and a.form in REG and a.form!=start.form:
        k = ART[start.betrieb!=a.betrieb]
        for name in ("jahr","durchgehend"):
            if name=="durchgehend" and any(not j or j[0].form not in REG for j in weg[:12]):
                continue
            z[name,start.form,k,"n"] += 1
            z[name,start.form,k,"stunden"] += a.zeit


def sammeln(ps,markt,y,seeds,monate,params,test):
    achse,vor = g.z.zeitachse(int(y))
    listen = {k:(p["ext"],p["stunden"],{a:list(accumulate(row))[:-1]
              for a,row in zip(g.FORMEN,p["monat"])}) for k,p in params.items()}
    sammlung = {k:(defaultdict(Counter),Counter(),Counter(),Counter()) for k in params}
    uhr = process_time()
    for seed in seeds:
        umfeld = g.z.umfeld(seed,int(y))
        for idx,p in enumerate(ps):
            if idx%42==0:
                sleep(.85*(process_time()-uhr))
                uhr = process_time()
            start = p.vor[-1][0]
            daten = list(lose(p,seed,achse))
            for name,param in listen.items():
                gruppen,fest,n,z = sammlung[name]
                weg = list(verlauf(p,markt,umfeld,daten,param))
                basis = weg[g.r.BASIS] if y=="2015" else p.vor[-1]
                k,bis = i.zusatz(basis,weg,vor,n) if y=="2015" else ("",0)
                if bis>=6:
                    n["aktiv_"+k] += 1
                def zelle(a):
                    if not a:
                        return ("ohne",0,0)
                    j = a[0]
                    return (j.form,markt.cent(j.satz)*j.zeit+j.zulage,j.zeit)
                if test:
                    messen(start,weg,z)
                    if g.r.unter(start):
                        fest[(start.form,*zelle(weg[vor+12]),k if bis>=13 else "",
                             i.art(start,weg[:vor+13]))] += 1
                if not basis:
                    continue
                for t in monate:
                    ende = vor+t-1
                    a = weg[ende]
                    if not a:
                        continue
                    if y=="2022":
                        v = weg[t-2] if t>1 else basis
                        if not v or v[0].betrieb!=a[0].betrieb or not 1045<=markt.cent(v[0].satz)<1300:
                            continue
                        ab = t-1
                    else:
                        v,ab = basis,g.r.BASIS+1
                        if v[0].brutto>1000*v[0].zeit:
                            continue
                    gruppen[t][(v[0].form,g.r.unter(v[0]),*zelle(a),k if t<=bis else "",
                                i.art(v[0],weg[ab:ende+1]))] += 1
    def zeilen(c):
        return [[*row,v] for row,v in sorted(c.items())]
    return {k:dict(n=dict(n),t12=zeilen(fest),wechsel=zeilen(z),
                   studie={str(t):zeilen(c) for t,c in gruppen.items()})
            for k,(gruppen,fest,n,z) in sammlung.items()}


def signatur():
    return {p.name:sha256(p.read_bytes()).hexdigest() for p in
            (Path(__file__),PLAN,g.PLAN,g.ORT/"normalpfade.py",g.ORT/"interaktionspfade.py")}


def simulation():
    plan = json.loads(PLAN.read_bytes())
    dp,alt,daten,_ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,alt["september_cent"])
    if any(j.zulage for p in ps for j in p.vor[-1]):
        raise ValueError("Neue Zulagen behandeln")
    mat = g.matrizen(json.loads(g.PLAN.read_bytes()),"niedrig")["monat"]
    out = dict(signatur=signatur(),param={})
    for y,namen in g.d.FENSTER.items():
        teil = ps if y=="2015" else g.start22(ps,cent)
        monate = sorted({t for n in namen for t in g.d.gewichte(dp)[n]})
        varianten = ["I","nur_betrieb","gleich","J","iab" if y=="2015" else "soep"]
        param = {k:parameter(plan,mat,y,k) for k in varianten}
        out["param"][y] = param
        out[y] = {k:{} for k in param}
        for profil in g.z.c.PROFILE:
            markt = g.Markt(daten[profil],teil,mat,int if y=="2015" else cent)
            for k in param:
                out[y][k][profil] = {}
            for name,seeds in (("lernen",g.b.LERNEN),("test",g.b.STARTS)):
                fenster = monate if name=="test" else [4 if y=="2015" else 1]
                a = sammeln(teil,markt,y,seeds,fenster,param,name=="test")
                for k,v in a.items():
                    out[y][k][profil][name] = v
                print(y,profil,name,flush=True)
            markt.angebot.cache_clear()
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    ROH.write_bytes(gzip.compress(json.dumps(simulation(),separators=(",",":")).encode(),
                                  compresslevel=2,mtime=0))
