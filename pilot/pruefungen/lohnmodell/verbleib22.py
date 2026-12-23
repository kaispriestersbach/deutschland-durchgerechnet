"""K.1. Nachträgliche Gegenprobe zum Dreimonatsverbleib 2022."""
from collections import Counter
import json
from math import log
from statistics import mean

from . import lohnwechsel as k
from .lohnwechsel import l, d, e, f, g, h, m

ZIEL = l.AUS/"Verbleib22.json"


def differenz(ps,band,ext):
    werte = []
    for unten,name in ((True,"unten"),(False,"nah")):
        n = Counter(p.vor[-1][0].form for p in ps if g.r.unter(p.vor[-1][0])==unten)
        bleibt = [[x*(1-ext.get(a,{}).get(b,.018)) for b,x in zip(g.FORMEN[:3],row)]
                  for a,row in zip(g.FORMEN[:3],band[name]["monat"])]
        werte.append(sum(n[a]*sum(row) for a,row in zip(g.FORMEN,g.b.potenz(bleibt,3)))/sum(n.values()))
    return werte[0]-werte[1]


def angleichen(ps,plan,ref,w):
    ziel = mean(plan["betrieb22"]["vorher"])
    lo,hi = -.3,.15
    for _ in range(24):
        x = (lo+hi)/2
        p = dict(plan,verbleib=dict(probit=x))
        band = l.b.baender(p,ref,w)
        ist = differenz(ps,band,ref["ext"])
        if ist>ziel:
            hi = x
        else:
            lo = x
    if abs(ist-ziel)>1e-7:
        raise ValueError("Verbleib unerreichbar")
    return dict(ziel=ziel,ist=ist,probit=x,band=band)


def rechnen():
    y = "2022"
    quelle = json.loads(k.ZIEL.read_bytes())
    plan = json.loads(l.PLAN.read_bytes())
    if quelle["plan"]!=plan:
        raise ValueError("Hauptrechnung prüfen")
    dp,alt,daten,_ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,alt["september_cent"])
    ps = g.start22(ps,cent)
    if any(not 1045<=cent(p.vor[-1][0].satz)<1300 for p in ps):
        raise ValueError("Ausgangsband")
    param = quelle["param"][y]
    ref = param["ref"]
    out = angleichen(ps,plan,ref,quelle["gewichte"])
    out["haupt"] = differenz(ps,param["gruppen"]["beide"],ref["ext"])
    out["lohn"] = {}
    t = {}
    for profil in g.z.c.PROFILE:
        markt = g.Markt(daten[profil],ps,ref["monat"],cent)
        fn = l.b.erwartung(ps,markt,out["band"],ref["ext"],True)
        v = l.b.anpassen(fn,plan["lohn"]["wechsel"]-plan["lohn"]["verbleib"])
        out["lohn"][profil] = v
        regel = dict(probe=l.vorbereiten(ref,out["band"],markt,v["r"]))
        t[profil] = {name:l.sammeln(ps,markt,y,seeds,monate,regel,name=="test")["probe"]
                     for name,seeds,monate in (("lernen",g.b.LERNEN,[1]),("test",g.b.STARTS,[1,2,3]))}
        markt.angebot.cache_clear()
    ep,fp,hp = [json.loads(p.read_bytes()) for p in (e.PLAN,f.PLAN,h.PLAN)]
    regeln = quelle[y]["regeln"]["K"]
    eta = m.lernen(t,y,regeln,ep,hp,False)
    q = d.Verlauf(**ep["d"][y])
    jobs = f.zieljobs(fp,y)
    ziel = sum(a*b for a,b,_ in jobs),sum(a*log(b) for a,b,_ in jobs)
    v = {p:m.auswerten(z["test"],y,q,d.gewichte(dp),eta,regeln[p],ziel,False) for p,z in t.items()}
    for p,r in v.items():
        k.niveau(t[p]["test"]["t12"],r)
    fehler = mean(abs(a["fenster"][n]["alle"]["monat"]-quelle["ziele"][n]["monat"])
                  for a in v.values() for n in d.FENSTER[y])
    out.update(eta=eta,profile=v,mittel=h.mittel(list(v.values())),mae=fehler,
               wechsel={p:k.bilanz(z["test"]) for p,z in t.items()},freigabe=False)
    return out


if __name__=="__main__":
    z = rechnen()
    ZIEL.write_text(json.dumps(z,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(z["probit"],z["haupt"],z["ist"],z["mae"],z["mittel"]["t12"]["alle"]["euro"])
