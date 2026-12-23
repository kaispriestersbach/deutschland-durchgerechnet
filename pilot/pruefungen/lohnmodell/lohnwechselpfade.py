"""K.1. Beschäftigung nach Ausgangslohn und bedingte Lohnangebote."""
from bisect import bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
import gzip
from itertools import accumulate
import json
from pathlib import Path
from time import process_time, sleep

from . import lohnwechselbasis as b
from .lohnwechselbasis import PLAN, j, g, REG
from .teilzeitpfade import Job, angebot, i, lose

AUS = Path("output/forschung/lohnwechsel")
ROH = AUS/"Pfade.json.gz"


def vorbereiten(ref,band,markt,r):
    cdf = {k:{f:list(accumulate(row))[:-1] for f,row in zip(g.FORMEN,v["monat"])}
           for k,v in band.items()}
    wage = {(a,z):[b.verteilung(row,ref["ext"][a][z],r) for row in markt.lohn]
            for a in REG for z in REG}
    return ref["ext"],ref["stunden"],cdf,wage


def messen(start,weg,z,cent):
    a = weg[11][0] if weg[11] else None
    band = "unten" if g.r.unter(start) else "nah"
    z["form",band,start.form,a.form if a else "ohne"] += 1
    if cent(start.satz)>=1045:
        for t in (1,2,3):
            vorher = (start,) if t==1 else weg[t-2]
            nach = weg[t+1]
            if vorher and 1045<=cent(vorher[0].satz)<1300:
                gruppe = "unten" if cent(vorher[0].satz)<1200 else "nah"
                z["betrieb",gruppe,str(t),"n"] += 1
                if nach and nach[0].betrieb==vorher[0].betrieb:
                    z["betrieb",gruppe,str(t),"bleibt"] += 1
    if start.form in REG and all(t and t[0].form in REG for t in weg[:12]):
        art = "wechsel" if a.betrieb!=start.betrieb else "verbleib"
        wachstum = 100*(cent(a.satz)/cent(start.satz)-1)
        z["lohn",band,art,"n"] += 1
        z["lohn",band,art,"summe"] += wachstum
        z["lohn",band,art,"verlust"] += wachstum<0
    if start.form=="voll" and a and start.betrieb==a.betrieb:
        z["intern",band,"voll",a.form] += 1


def verlauf(p,markt,umfeld,daten,param):
    h = p.vor[-1][0]
    neben = len(p.vor[-1])>1
    ext,std,tab,wage = param
    cdf = tab["unten" if g.r.unter(h) else "nah"]
    for idx,(monat,u,ab,ein,firm,neu,zweit,ende,los,zeit,rund) in enumerate(daten):
        # Bei einer Lücke das zuletzt bekannte Jahresband weiterführen.
        if idx and idx%12==0 and h:
            cdf = tab["unten" if letzter.satz<850 else "nah"]
        a = h.form if h else "ohne"
        b = g.FORMEN[bisect_right(cdf[a],u)]
        if b=="ohne":
            h,neben = None,False
            yield ()
            continue
        alt = markt.basis.klasse(h)
        extern = not h or (firm+.5)<10000*ext.get(a,{}).get(b,.018)
        lohn = wage[a,b][alt][extern] if a in REG and b in REG else markt.lohn[alt]
        klasse = 1+bisect_right(lohn,((ab if h else ein)+.5)/10000)
        if extern or a!=b or klasse!=alt or neu<120:
            s,t = markt.angebot(klasse,b,los)
            if std and a!=b and a in REG and b in REG:
                t = angebot(markt.cent(s),b,std[b][extern],rund)
            h = Job(p.id+monat,b,s,t) if extern else Job(h.betrieb,b,s,t,h.tarif)
        if a!="ohne":
            neben = ende>=700 if neben else zweit<140
        s = max(h.satz,h.tarif) if monat>=g.m.T else h.satz
        letzter = Job(h.betrieb,b,s,h.zeit+zeit+umfeld[p.region,monat])
        yield (letzter,None) if neben else (letzter,)


def sammeln(ps,markt,y,seeds,monate,params,test):
    achse,vor = g.z.zeitachse(int(y))
    if not test:
        achse = achse[:vor+(6 if y=="2015" else 1)]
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
            for name,param in params.items():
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
                    messen(start,weg,z,markt.cent)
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
    return dict(j.signatur(),**{p.name:sha256(p.read_bytes()).hexdigest() for p in
            (Path(__file__),Path(b.__file__),PLAN,g.ORT/"pfade.py",Path(g.b.__file__),
             Path(g.b.__file__).with_name("bevoelkerung.json"))})


def simulation():
    plan,normal,jp = [json.loads(p.read_bytes()) for p in (PLAN,g.PLAN,j.PLAN)]
    dp,alt,daten,_ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,alt["september_cent"])
    if any(h.zulage for p in ps for h in p.vor[-1]):
        raise ValueError("Neue Zulagen behandeln")
    mat = g.matrizen(normal,"niedrig")["monat"]
    w = b.anteile(ps)
    out = dict(signatur=signatur(),param={},gewichte=w)
    for y,namen in g.d.FENSTER.items():
        teil = ps if y=="2015" else g.start22(ps,cent)
        monate = sorted({t for n in namen for t in g.d.gewichte(dp)[n]})
        ref = j.parameter(jp,mat,y,"J")
        gruppen = dict(gleich=dict.fromkeys(("unten","nah"),ref),
                       beide=b.baender(plan,ref,w),ab=b.baender(plan,ref,w,False))
        key = {k:("gleich" if k in ("J","lohn") else "ab" if k=="ohne_iab" else "beide")
               for k in plan["varianten"]}
        out["param"][y] = dict(ref=ref,gruppen=gruppen,key=key,lohn={})
        out[y] = {k:{} for k in key}
        for profil in g.z.c.PROFILE:
            markt = g.Markt(daten[profil],teil,mat,int if y=="2015" else cent)
            funk = {a:b.erwartung(teil,markt,v,ref["ext"],g.z.zeitachse(int(y))[0][11]>=g.m.T)
                    for a,v in gruppen.items()}
            lohn = plan["lohn"]
            params = {}
            aus = out["param"][y]["lohn"][profil] = {}
            for k,a in key.items():
                ziel = lohn["bereinigt"] if k=="bereinigt" else lohn["wechsel"]-lohn["verbleib"]
                z = funk[a](0.) if k in ("J","form") else b.anpassen(funk[a],ziel)
                aus[k] = z
                params[k] = vorbereiten(ref,gruppen[a],markt,z["r"])
                out[y][k][profil] = {}
            for name,seeds in (("lernen",g.b.LERNEN),("test",g.b.STARTS)):
                fenster = monate if name=="test" else [4 if y=="2015" else 1]
                a = sammeln(teil,markt,y,seeds,fenster,params,name=="test")
                for k,v in a.items():
                    out[y][k][profil][name] = v
                print(y,profil,name,flush=True)
            markt.angebot.cache_clear()
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    ROH.write_bytes(gzip.compress(json.dumps(simulation(),separators=(",",":")).encode(),
                                  compresslevel=2,mtime=0))
