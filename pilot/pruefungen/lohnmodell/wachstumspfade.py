"""L.1. Gepaarte Varianten mit unveränderten Losen für Beschäftigung und Betrieb."""
from collections import Counter, defaultdict
from hashlib import sha256
import gzip
import json
from pathlib import Path
from random import Random
from statistics import mean, pstdev
from time import process_time, sleep

from . import lohnwachstum as w, lohnwechsel as alt, verbleib22
from .lohnwachstum import PLAN, k, g, REG

AUS = Path("output/forschung/lohnwachstum")


def signatur():
    return dict(k.signatur(),**{p.name:sha256(p.read_bytes()).hexdigest() for p in
           (Path(__file__),Path(w.__file__),PLAN,alt.ZIEL,verbleib22.ZIEL)})


def jahre(seed,p,tab,anzahl):
    rng = Random(f"wachstum/{seed}/{p.id}")
    for _ in range(0,anzahl,12):
        termin = rng.randrange(12)
        u,v = rng.random(),rng.random()
        yield termin,{a:w.quantil(t,v if a=="wechsel" else u) for a,t in tab.items()}


def messen(start,weg,z,y):
    # Stundenlohn am Anfang und Ende, inklusive bereits vorhandener Tarifsockel.
    a = weg[11][0] if weg[11] else None
    if y=="2015":
        band = "unten" if start.satz<850 else "nah"
        z[band][0 if not a else 1+(a.satz>=850)+(a.satz>=1000)] += 1
    elif weg[1] and weg[1][0].satz<1200:
        z["september"].append(weg[1][0].satz)
    if a and start.form in REG and all(t and t[0].form in REG for t in weg[:12]):
        art = "wechsel" if a.betrieb!=start.betrieb else "verbleib"
        z[art].append(100*(a.satz-start.satz)/start.satz)
        if art=="verbleib":
            z[start.form].append(z[art][-1])
            z["satz15"] += a.satz==1500 and y=="2015"
    if a and start.form=="kurz" and a.betrieb==start.betrieb and all(t[0].form=="kurz" for t in weg[:12] if t):
        z["mini"].append(100*(a.satz-start.satz)/start.satz)


def verteilung(v):
    v = sorted(v)
    n = len(v)
    def rate(test):
        return 100*sum(test(x) for x in v)/n
    return dict(n=n,mittel=mean(v),sd=pstdev(v),quantile=[v[int(p*(n-1))] for p in (.1,.5,.9)],
                minus=rate(lambda x:x<0),null=rate(lambda x:x==0),nahe=rate(lambda x:abs(x)<=2.5),
                plus20=rate(lambda x:x>=20),minus20=rate(lambda x:x<=-20))


def bilanz(z,y):
    a = {name:verteilung(z[name]) for name in ("verbleib","wechsel","voll","teil","mini")}
    if y=="2015":
        for band in ("unten","nah"):
            n = z[band]
            a[band] = dict(n=n,bedingt=[100*x/sum(n[1:]) for x in n[1:]])
        a["satz15"] = 100*z["satz15"]/a["verbleib"]["n"]
    else:
        a["september"] = mean(z["september"])/100
    return a


def sammeln(ps,markt,y,seeds,monate,params,test,tab):
    achse,vor = g.z.zeitachse(int(y))
    if not test:
        achse = achse[:vor+(6 if y=="2015" else 1)]
    sammlung = {k:(defaultdict(Counter),Counter(),Counter(),defaultdict(list,
                unten=[0]*4,nah=[0]*4,satz15=0)) for k in params}
    uhr = process_time()
    grenze = 850 if y=="2015" else 1200
    for seed in seeds:
        umfeld = g.z.umfeld(seed,int(y))
        for idx,p in enumerate(ps):
            if idx%42==0:
                sleep(.85*(process_time()-uhr))
                uhr = process_time()
            start = w.startjob(p.vor[-1][0],markt.cent)
            daten = list(k.lose(p,seed,achse))
            lose = list(jahre(seed,p,tab,len(achse)))
            for name,param in params.items():
                gruppen,fest,n,z = sammlung[name]
                weg = list(w.verlauf(p,markt,umfeld,daten,param,lose,name))
                basis = weg[g.r.BASIS] if y=="2015" else (start,)
                typ,bis = k.i.zusatz(basis,weg,vor,n) if y=="2015" else ("",0)
                if bis>=6:
                    n["aktiv_"+typ] += 1
                def zelle(a):
                    return (a[0].form,a[0].brutto,a[0].zeit) if a else ("ohne",0,0)
                if test:
                    messen(start,weg,z,y)
                    if start.satz<grenze:
                        fest[(start.form,*zelle(weg[vor+12]),typ if bis>=13 else "",
                             k.i.art(start,weg[:vor+13]))] += 1
                if not basis:
                    continue
                for t in monate:
                    ende = vor+t-1
                    a = weg[ende]
                    if not a:
                        continue
                    if y=="2022":
                        v = weg[t-2] if t>1 else basis
                        if not v or v[0].betrieb!=a[0].betrieb or not 1045<=v[0].satz<1300:
                            continue
                        ab = t-1
                    else:
                        v,ab = basis,g.r.BASIS+1
                        if v[0].satz>1000:
                            continue
                    gruppen[t][(v[0].form,v[0].satz<grenze,*zelle(a),typ if t<=bis else "",
                                k.i.art(v[0],weg[ab:ende+1]))] += 1
    def zeilen(c):
        return [[*row,v] for row,v in sorted(c.items())]
    for name,(gruppen,fest,n,z) in sammlung.items():
        yield name,dict(n=dict(n),t12=zeilen(fest),normal=bilanz(z,y) if test else {},
                        studie={str(t):zeilen(c) for t,c in gruppen.items()})


def pfad(y,profil,art,name):
    return AUS/f"{y}-{profil}-{art}-{name}.json.gz"


def simulation():
    plan,ref,probe = [json.loads(p.read_bytes()) for p in (PLAN,alt.ZIEL,verbleib22.ZIEL)]
    dp,tr,daten,_ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,tr["september_cent"])
    if any(h.zulage for p in ps for h in p.vor[-1]) or ref["plan"]!=json.loads(k.PLAN.read_bytes()):
        raise ValueError("Ausgangspunkt prüfen")
    tab = w.tabellen(plan)
    out = dict(signatur=signatur(),dateien={},varianten={})
    for y,namen in g.d.FENSTER.items():
        teil = ps if y=="2015" else g.start22(ps,cent)
        monate = sorted({t for n in namen for t in g.d.gewichte(dp)[n]})
        param = ref["param"][y]
        jp = param["ref"]
        for profil in g.z.c.PROFILE:
            markt = g.Markt(daten[profil],teil,jp["monat"],int if y=="2015" else cent)
            basis = k.vorbereiten(jp,param["gruppen"]["beide"],markt,param["lohn"][profil]["K"]["r"])
            params = {name:basis for name in plan["varianten"] if name!="betrieb"}
            if y=="2022":
                params["betrieb"] = k.vorbereiten(jp,probe["band"],markt,probe["lohn"][profil]["r"])
            out["varianten"][y] = list(params)
            for art,seeds in (("lernen",g.b.LERNEN),("test",g.b.STARTS)):
                fenster = monate if art=="test" else [4 if y=="2015" else 1]
                for name,v in sammeln(teil,markt,y,seeds,fenster,params,art=="test",tab):
                    datei = pfad(y,profil,art,name)
                    roh = gzip.compress(json.dumps(v,separators=(",",":")).encode(),compresslevel=2,mtime=0)
                    datei.write_bytes(roh)
                    out["dateien"][datei.name] = sha256(roh).hexdigest()
                print(y,profil,art,flush=True)
            markt.angebot.cache_clear()
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    (AUS/"Pfade.json").write_text(json.dumps(simulation(),indent=2)+"\n")
