"""O.1. Gepaarte Pfade mit den Auswertungsfenstern aus M.1 und N.1."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from time import process_time, sleep
import gzip
import json

from . import trend as n, lohnstarrheit as o, abbildungen
from .trendpfade import g, k, l, w, m, t as trend
from .lohntrend import b

AUS = Path("output/forschung/lohnstarrheit")


def signatur():
    return dict(n.p.signatur(),**{f.name:sha256(f.read_bytes()).hexdigest() for f in
           (n.ZIEL,Path(__file__),Path(o.__file__),abbildungen.PLAN,abbildungen.WERTE)})


def pfad(y,p,art,name):
    if name=="N":
        return n.p.pfad(y,p,art,name)
    return AUS/f"{y}-{p}-{art}-{name}.json.gz"


def sammeln(ps,markt,y,seeds,monate,param,test,tab,regeln,plan,zwei,profile):
    achse,vor = g.z.zeitachse(int(y))
    if not test:
        achse = achse[:vor+(6 if y=="2015" else 1)]
    grenzen = plan["grenzen"][y]
    ziehen = {key:(o.frueh(v,tab,grenzen) if y=="2015" else o.angebot22(v,plan,tab))
              for key,v in profile.items()}
    def neu():
        z = defaultdict(list,unten=[0]*4,nah=[0]*4,satz15=0,dauer=defaultdict(Counter))
        for t in ("12","24"):
            z[t] = [[0]*4,[0]*4]
        return defaultdict(Counter),Counter(),Counter(),z
    sammlung = {key:neu() for key in profile}
    gew = b.gewichte(regeln,"M")
    zusatz = (grenzen,b.gewichte(zwei,'M'))
    uhr = process_time()
    grenze = grenzen[0]
    for seed in seeds:
        umfeld = g.z.umfeld(seed,int(y))
        for idx,p in enumerate(ps):
            if idx%42==0:
                sleep(.85*(process_time()-uhr))
                uhr = process_time()
            start = w.startjob(p.vor[-1][0],markt.cent)
            daten = list(k.lose(p,seed,achse))
            lose = b.lose(seed,p,len(achse)) if y=="2015" else trend.lose(p,seed,len(achse))
            for name,(gruppen,fest,n,z) in sammlung.items():
                if y=="2015":
                    weg = list(b.verlauf(p,markt,umfeld,daten,param,lose,gew,ziehen[name],zusatz))
                else:
                    weg = list(trend.verlauf(p,markt,umfeld,daten,param,lose,ziehen[name],"N"))
                basis = weg[g.r.BASIS] if y=="2015" else (start,)
                typ,bis = k.i.zusatz(basis,weg,vor,n) if y=="2015" else ("",0)
                if bis>=6:
                    n["aktiv_"+typ] += 1
                def zelle(a):
                    return (a[0].form,a[0].brutto,a[0].zeit) if a else ("ohne",0,0)
                if test:
                    l.messen(start,weg,z,y)
                    m.p.messen(z,start,weg,grenzen)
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
        yield name,dict(n=dict(n),t12=zeilen(fest),normal=m.p.bilanz(z,y) if test else {},
                        studie={str(t):zeilen(c) for t,c in gruppen.items()})


def simulation():
    config,datenbild,altpfade = [json.loads(p.read_bytes()) for p in (abbildungen.PLAN,abbildungen.WERTE,n.p.AUS/"Pfade.json")]
    if n.p.signatur()!=altpfade["signatur"]:
        raise ValueError("Pfade N.1")
    plan,ref,alt,vor = [json.loads(p.read_bytes()) for p in (n.p.PLAN,l.alt.ZIEL,m.p.VORHER,m.ZIEL)]
    dp,tr,daten,_ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,tr["september_cent"])
    if vor["signatur"]!=m.p.signatur() or plan["grenzen"]!=vor["plan"]["grenzen"]:
        raise ValueError("Referenz oder Bandgrenzen")
    tab = w.tabellen(alt["plan"])
    plan["rwi"] = alt["plan"]["rwi"]
    profile = {k:o.verteilung(datenbild,k,tab) for k in config["varianten"]}
    out = dict(signatur=signatur(),dateien={},varianten={},plan=config,anteile={k:v[0] for k,v in profile.items()})
    for y in ("2015","2022"):
        teil = ps if y=="2015" else g.start22(ps,cent)
        monate = sorted({t for n in g.d.FENSTER[y] for t in g.d.gewichte(dp)[n]})
        param = ref["param"][y]
        jp = param["ref"]
        out["varianten"][y] = ["N",*profile]
        for profil in g.z.c.PROFILE:
            markt = g.Markt(daten[profil],teil,jp["monat"],int if y=="2015" else cent)
            basis = k.vorbereiten(jp,param["gruppen"]["beide"],markt,param["lohn"][profil]["K"]["r"])
            for art,seeds in (("lernen",g.b.LERNEN),("test",g.b.STARTS)):
                test = art=="test"
                fenster = monate if test else [4 if y=="2015" else 1]
                def speichern(paare):
                    for name,v in paare:
                        datei = pfad(y,profil,art,name)
                        roh = gzip.compress(json.dumps(v,separators=(",",":")).encode(),compresslevel=2,mtime=0)
                        datei.write_bytes(roh)
                        out["dateien"][datei.name] = sha256(roh).hexdigest()
                vorher = pfad(y,profil,art,"N").name
                out["dateien"][vorher] = altpfade["dateien"][vorher]
                speichern(sammeln(teil,markt,y,seeds,fenster,basis,test,tab,vor["anpassung"][profil],
                                  plan,vor["zweijahr"][profil],profile))
                print(y,profil,art,flush=True)
            markt.angebot.cache_clear()
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    (AUS/"Pfade.json").write_text(json.dumps(simulation(),indent=2)+"\n")
