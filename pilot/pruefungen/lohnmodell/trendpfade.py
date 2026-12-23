"""N.1. Gepaarte Reformverläufe mit M.1 als laufender Referenz."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import mean
from time import process_time, sleep
import gzip
import json

from . import mobilitaet as m, lohntrend as t
from .mobilpfade import g, k, l, w

AUS = Path("output/forschung/lohntrend")
PLAN = t.PLAN


def signatur():
    return dict(m.p.signatur(),**{key:sha256(f.read_bytes()).hexdigest() for key,f in
             (("M.1",m.ZIEL),("trendpfade",Path(__file__)),("lohntrend",Path(t.__file__)),("plan",PLAN))})


def pfad(y,p,art,name):
    if y=="2015" and name=="N":
        name = "dauer"
    return AUS/f"{y}-{p}-{art}-{name}.json.gz"


def diagnostik(z,start,weg):
    if start.form not in t.b.REG:
        return
    band = str(int(start.satz>=1200))
    for j in (2,3,5,9,12,15):
        if not all(a and a[0].form in t.b.REG and a[0].betrieb==start.betrieb for a in weg[:j]):
            break
        s = weg[j-1][0].satz
        z[band+"_"+str(j)].append(100*(s/start.satz-1))
        if j==12:
            z["boden"+band].append(100*(s==1045))


def sammeln(ps,markt,seeds,monate,param,test,tab,plan):
    achse,vor = g.z.zeitachse(2022)
    if not test:
        achse = achse[:vor+1]
    def neu():
        z = defaultdict(list,satz15=0,dauer=defaultdict(Counter))
        z["12"] = [[0]*4,[0]*4]
        return defaultdict(Counter),Counter(),z,defaultdict(list)
    regeln = {key:t.regel(plan,tab,key) for key in plan["varianten"]}
    sammlung = {key:neu() for key in regeln}
    uhr = process_time()
    for seed in seeds:
        umfeld = g.z.umfeld(seed,2022)
        for idx,p in enumerate(ps):
            if idx%42==0:
                sleep(.85*(process_time()-uhr))
                uhr = process_time()
            start = w.startjob(p.vor[-1][0],markt.cent)
            daten = list(k.lose(p,seed,achse))
            lose = t.lose(p,seed,len(achse))
            for name,(gruppen,fest,z,diag) in sammlung.items():
                weg = list(t.verlauf(p,markt,umfeld,daten,param,lose,regeln[name],name))
                if test:
                    l.messen(start,weg,z,"2022")
                    m.p.messen(z,start,weg,plan["grenzen"]["2022"])
                    diagnostik(diag,start,weg)
                    if start.satz<1200:
                        a = weg[vor+12]
                        end = (a[0].form,a[0].brutto,a[0].zeit) if a else ("ohne",0,0)
                        fest[(start.form,*end,"",k.i.art(start,weg[:vor+13]))] += 1
                for j in monate:
                    ende = vor+j-1
                    a = weg[ende]
                    v = weg[j-2] if j>1 else (start,)
                    if not a or not v or v[0].betrieb!=a[0].betrieb or not 1045<=v[0].satz<1300:
                        continue
                    art = k.i.art(v[0],weg[j-1:ende+1])
                    gruppen[j][v[0].form,v[0].satz<1200,a[0].form,a[0].brutto,a[0].zeit,"",art] += 1
    def zeilen(c):
        return [[*row,v] for row,v in sorted(c.items())]
    for name,(gruppen,fest,z,diag) in sammlung.items():
        normal = m.p.bilanz(z,"2022") if test else {}
        if test:
            normal["trend"] = {key:dict(n=len(v),mittel=mean(v)) for key,v in diag.items()}
        yield name,dict(n={},t12=zeilen(fest),normal=normal,studie={str(j):zeilen(c) for j,c in gruppen.items()})


def simulation():
    plan,ref,alt,vor = [json.loads(p.read_bytes()) for p in (PLAN,l.alt.ZIEL,m.p.VORHER,m.ZIEL)]
    dp,tr,daten,_ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,tr["september_cent"])
    if vor["signatur"]!=m.p.signatur() or plan["grenzen"]!=vor["plan"]["grenzen"]:
        raise ValueError("Referenz oder Bandgrenzen")
    tab = w.tabellen(alt["plan"])
    plan["rwi"] = alt["plan"]["rwi"]
    out = dict(signatur=signatur(),dateien={},varianten={},tarif=sum(bool(p.vor[-1][0].tarif) for p in ps))
    for y in ("2015","2022"):
        teil = ps if y=="2015" else g.start22(ps,cent)
        monate = sorted({t for n in g.d.FENSTER[y] for t in g.d.gewichte(dp)[n]})
        param = ref["param"][y]
        jp = param["ref"]
        out["varianten"][y] = ["dauer"]+(list(plan["varianten"]) if y=="2022" else ["N"])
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
                speichern(m.p.sammeln(teil,markt,y,seeds,fenster,basis,test,tab,vor["anpassung"][profil],
                                      dict(plan,varianten=["dauer"]),vor["zweijahr"][profil]))
                if y=="2022":
                    speichern(sammeln(teil,markt,seeds,fenster,basis,test,tab,plan))
                print(y,profil,art,flush=True)
            markt.angebot.cache_clear()
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    (AUS/"Pfade.json").write_text(json.dumps(simulation(),indent=2)+"\n")
