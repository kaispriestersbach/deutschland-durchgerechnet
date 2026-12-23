"""M.1. Gepaarte Pfade mit Kalibrierung nur auf den Lernstarts von 2015."""
from collections import Counter, defaultdict
from hashlib import sha256
import gzip
import json
from pathlib import Path
from time import process_time, sleep

from . import lohnmobilitaet as b
from .lohnmobilitaet import l, w, g, k, PLAN, bisect_right

AUS = Path("output/forschung/lohnmobilitaet")
VORHER = l.AUS/"Ergebnisse.json"


def signatur():
    return dict(l.signatur(),**{('L.1' if p==VORHER else p.name):sha256(p.read_bytes()).hexdigest() for p in
           (Path(__file__),Path(b.__file__),PLAN,VORHER)})


def messen(z,start,weg,grenzen):
    """Jahresendpunkte sowie durchgehender Verbleib, Rückkehr und Unterbrechung."""
    band = bisect_right(grenzen,start.satz)
    def gruppe(t):
        return 1+bisect_right(grenzen,t[0].satz) if t else 0
    for t in (12,24):
        if len(weg)<t:
            continue
        ende = gruppe(weg[t-1])
        z[str(t)][band][ende] += 1
        if band==0:
            status = "aus" if not ende else "auf" if ende>1 else "durch"
            if ende==1:
                if any(not a for a in weg[:t]):
                    status = "luecke"
                elif any(gruppe(a)>1 for a in weg[:t]):
                    status = "zurueck"
            z["dauer"][str(t)][status] += 1
    if start.form in b.REG and all(a and a[0].form in b.REG for a in weg[:12]):
        ende = weg[11][0]
        art = "verbleib" if start.betrieb==ende.betrieb else "wechsel"
        z[art+str(band)].append(100*(ende.satz/start.satz-1))


def bilanz(z,y):
    mob = {key:z[key] for key in ("12","24","dauer") if key!="24" or y=="2015"}
    for i in ("0","1"):
        for art in ("verbleib","wechsel"):
            mob[art+i] = l.verteilung(z[art+i])
    return dict(l.bilanz(z,y),mobil=mob)


def sammeln(ps,markt,y,seeds,monate,param,test,tab,regeln,plan,zwei):
    achse,vor = g.z.zeitachse(int(y))
    if not test:
        achse = achse[:vor+(6 if y=="2015" else 1)]
    grenzen = plan["grenzen"][y]
    ziehen = b.verteilung(tab,grenzen)
    def neu():
        z = defaultdict(list,unten=[0]*4,nah=[0]*4,satz15=0,dauer=defaultdict(Counter))
        for t in ("12","24"):
            z[t] = [[0]*4,[0]*4]
        return defaultdict(Counter),Counter(),Counter(),z
    sammlung = {key:neu() for key in plan["varianten"]}
    gew = {key:b.gewichte(regeln,"M" if key=="dauer" else key) for key in sammlung}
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
            lose = b.lose(seed,p,len(achse))
            for name,(gruppen,fest,n,z) in sammlung.items():
                weg = list(b.verlauf(p,markt,umfeld,daten,param,lose,gew[name],ziehen,
                                     zusatz if name=='dauer' else None))
                basis = weg[g.r.BASIS] if y=="2015" else (start,)
                typ,bis = k.i.zusatz(basis,weg,vor,n) if y=="2015" else ("",0)
                if bis>=6:
                    n["aktiv_"+typ] += 1
                def zelle(a):
                    return (a[0].form,a[0].brutto,a[0].zeit) if a else ("ohne",0,0)
                if test:
                    l.messen(start,weg,z,y)
                    messen(z,start,weg,grenzen)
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
    plan,ref,alt = [json.loads(p.read_bytes()) for p in (PLAN,l.alt.ZIEL,VORHER)]
    dp,tr,daten,_ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,tr["september_cent"])
    if alt["signatur"]!=l.signatur() or plan["grenzen"]["2022"]!=list(map(cent,plan["grenzen"]["2015"])):
        raise ValueError("Referenz oder Bandgrenzen")
    tab = w.tabellen(alt["plan"])
    out = dict(signatur=signatur(),dateien={},varianten={},anpassung={},zweijahr={},ziele=b.ziele(daten))
    for y in ("2015","2022"):
        teil = ps if y=="2015" else g.start22(ps,cent)
        monate = sorted({t for n in g.d.FENSTER[y] for t in g.d.gewichte(dp)[n]})
        param = ref["param"][y]
        jp = param["ref"]
        out["varianten"][y] = list(plan["varianten"])
        for profil in g.z.c.PROFILE:
            markt = g.Markt(daten[profil],teil,jp["monat"],int if y=="2015" else cent)
            basis = k.vorbereiten(jp,param["gruppen"]["beide"],markt,param["lohn"][profil]["K"]["r"])
            if y=="2015":
                out["anpassung"][profil] = b.lernen(ps,markt,basis,tab,plan["grenzen"][y],out["ziele"]["ein_jahr"])
                out["zweijahr"][profil] = b.zweijahr(ps,markt,basis,tab,plan["grenzen"][y],
                                                  out["ziele"]["vorher"],out["anpassung"][profil])
                print(profil,out["zweijahr"][profil],flush=True)
            regeln = out["anpassung"][profil]
            for art,seeds in (("lernen",g.b.LERNEN),("test",g.b.STARTS)):
                fenster = monate if art=="test" else [4 if y=="2015" else 1]
                for name,v in sammeln(teil,markt,y,seeds,fenster,basis,art=="test",tab,regeln,plan,out["zweijahr"][profil]):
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
