"""K.1. Paare mit und ohne Reform sowie getrennte Kontrollen der Normalverläufe."""
from collections import Counter
import gzip
from hashlib import sha256
import json
from math import log
from statistics import mean
from time import process_time, sleep

from . import interaktion as m, teilzeit as t, lohnwechselpfade as l
from .interaktion import d,e,f,g,h

ZIEL = l.AUS/"Ergebnisse.json"


def bilanz(z):
    c = Counter({tuple(row):n for *row,n in z["wechsel"]})
    out = {}
    for band in ("unten","nah","alle"):
        gruppen = ("unten","nah") if band=="alle" else (band,)
        def total(k,a,b):
            return sum(c[k,u,a,b] for u in gruppen)
        def lohn(a):
            n = total("lohn",a,"n")
            return dict(n=n,mittel=total("lohn",a,"summe")/n,verlust=total("lohn",a,"verlust")/n)
        form = {a:[total("form",a,b) for b in g.FORMEN] for a in g.FORMEN[:3]}
        intern = [total("intern","voll",b) for b in g.FORMEN[:3]]
        w,v = lohn("wechsel"),lohn("verbleib")
        betrieb = [total("betrieb",str(t),"bleibt")/total("betrieb",str(t),"n")
                   for t in (1,2,3) if total("betrieb",str(t),"n")]
        out[band] = dict(form=form,intern=intern,wechsel=w,verbleib=v,
                         abstand=w["mittel"]-v["mittel"],betrieb=betrieb)
    return out


def niveau(rows,ergebnis):
    for a,z in ergebnis["t12"].items():
        ohne = sum(cent*n for vor,_,cent,*_,n in rows if a in (vor,"alle"))/100
        z["ohne_reform"] = ohne/(z["n"]*len(g.b.STARTS))
        z["mit_reform"] = z["ohne_reform"]+z["euro"]


def rechnen(raw,ref,alt):
    plan,ip,ep,fp,hp = [json.loads(p.read_bytes()) for p in (l.PLAN,m.i.PLAN,e.PLAN,f.PLAN,h.PLAN)]
    if (raw["signatur"]!=l.signatur() or json.loads(t.j.PLAN.read_bytes())!=alt["plan"] or hp!=ref["plan"]
            or set(g.b.LERNEN)&set(g.b.STARTS) or ref["ziele"]!=alt["ziele"]):
        raise ValueError("Pfade und Vergleichslauf prüfen")
    out = dict(plan=plan,param=raw["param"],ziele=ref["ziele"],freigabe=False,
               empirisch_t12=None,kontrolle=[],gewichte=raw["gewichte"])
    gew = d.gewichte(g.w.eingaben()[0])
    gew["april"] = {4:1.}
    for y,namen in d.FENSTER.items():
        q = d.Verlauf(**ep["d"][y])
        jobs = f.zieljobs(fp,y)
        erwartung = (sum(a*b for a,b,_ in jobs),sum(a*log(b) for a,b,_ in jobs))
        schritt = dict(eta={},regeln={},juni={},profile={},mittel={},mae={},zeitfehler={},wechsel={})
        out[y] = schritt
        varianten = list(raw[y])+["fix"]
        for k in varianten:
            uhr = process_time()
            key = "K" if k=="fix" else k
            daten = raw[y][key]
            schritt["wechsel"][k] = {p:bilanz(z["test"]) for p,z in daten.items()}
            regeln = {}
            for profil,z in daten.items():
                r = m.kalibrieren(z["lernen"]["n"],ip,fp) if y=="2015" else dict(p={})
                if y=="2015":
                    r["stunden"] = raw["param"][y]["ref"]["stunden"]["teil"][0]
                regeln[profil] = r
            schritt["regeln"][k] = regeln
            if y=="2015":
                schritt["juni"][k] = {p:m.juni(z["test"]["n"],regeln[p]) for p,z in daten.items()}
            eta = alt[y]["eta"]["J"] if k=="fix" else m.lernen(daten,y,regeln,ep,hp,y=="2015")
            schritt["eta"][k] = eta
            v = {}
            for profil,z in daten.items():
                a = m.auswerten(z["test"],y,q,gew,eta,regeln[profil],erwartung,False)
                niveau(z["test"]["t12"],a)
                v[profil] = a
                if k=="J":
                    out["kontrolle"].append(m.pruefen(a,alt[y]["profile"]["J"][profil]))
                if abs(a["t12"]["alle"]["n"]-720)>1e-8:
                    raise ValueError("Nenner")
                sleep(.85*(process_time()-uhr))
                uhr = process_time()
            schritt["profile"][k] = v
            schritt["mittel"][k] = h.mittel(list(v.values()))
            schritt["mae"][k] = mean(abs(a["fenster"][n]["alle"]["monat"]-ref["ziele"][n]["monat"])
                                     for a in v.values() for n in namen)
            schritt["zeitfehler"][k] = h.fehler(v,y,ref)
            print(y,k,round(schritt["mae"][k],5),flush=True)
    out["mae"] = {k:mean(out[y]["mae"][k] for y in d.FENSTER)
                  for k in out["2015"]["mae"] if k in out["2022"]["mae"]}
    return out


if __name__=="__main__":
    pfade,referenz,alt = [p.read_bytes() for p in (l.ROH,h.ZIEL,t.ZIEL)]
    out = rechnen(json.loads(gzip.decompress(pfade)),json.loads(referenz),json.loads(alt))
    out["sha256"] = dict(pfade=sha256(pfade).hexdigest(),referenz=sha256(referenz).hexdigest(),
                         vorher=sha256(alt).hexdigest())
    ZIEL.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mae"])
