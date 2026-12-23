"""L.1. Reformwirkungen und Kontrollen der individuellen Lohnänderung."""
from hashlib import sha256
import gzip
import json
from math import log
from statistics import mean
from time import process_time, sleep

from . import wachstumspfade as l
from .lohnwechsel import d,e,f,g,h,m,niveau

ZIEL = l.AUS/"Ergebnisse.json"


def lesen(raw,y,key,pfadfunktion=l.pfad):
    def teil(p,a):
        pfad = pfadfunktion(y,p,a,key)
        b = pfad.read_bytes()
        if sha256(b).hexdigest()!=raw["dateien"][pfad.name]:
            raise ValueError(pfad)
        return json.loads(gzip.decompress(b))
    return {p:{a:teil(p,a) for a in ("lernen","test")} for p in g.z.c.PROFILE}


def zielwerte(plan):
    ziel = {}
    for typ,tab in l.w.tabellen(plan).items():
        ziel[typ] = l.verteilung([l.w.quantil(tab,(i+.5)/50000) for i in range(50000)])
    zeilen = g.w.eingaben()[2]["bonin"]["ein_jahr"]
    for name,row in zip(("unten","nah"),zeilen[1:3]):
        ziel[name] = [100*x/sum(row[1:]) for x in row[1:]]
    return ziel


def luecke(zeilen,jahr):
    """Rechnerischer Fehlbetrag bei beobachteten Stunden im Pfad ohne Reform."""
    grenze = {"2015":850,"2022":1200}[jahr]
    n = sum(row[-1] for row in zeilen)
    if n != 720*len(g.b.STARTS):
        raise ValueError("Nenner der Lohnlücke")
    betraege = [(grenze*t-c,k) for _,_,c,t,_,_,k in zeilen]
    return dict(unten=100*sum(k for b,k in betraege if b>0)/n,
                ohne=100*sum(k for _,_,_,t,_,_,k in zeilen if not t)/n,
                luecke=sum(max(0,b)*k for b,k in betraege)/100/n)


def rechnen(raw,ref,alt):
    plan = json.loads(l.PLAN.read_bytes())
    if raw["signatur"]!=l.signatur() or json.loads(l.k.PLAN.read_bytes())!=alt["plan"]:
        raise ValueError("Pfade und Vergleichslauf prüfen")
    out = dict(plan=plan,signatur=raw["signatur"],ziele=ref["ziele"],freigabe=False,
               empirisch_t12=None,kontrolle=[],zielverteilung=zielwerte(plan))
    return auswerten(raw,ref,alt,out,l.pfad,"K","L",alt["param"])


def auswerten(raw,ref,alt,out,pfadfunktion,vorher,neu,param):
    """Gemeinsame Stundenkalibrierung, Reformkontraste und Referenzprüfung ab L.1."""
    ip,ep,fp,hp = [json.loads(p.read_bytes()) for p in (m.i.PLAN,e.PLAN,f.PLAN,h.PLAN)]
    if hp!=ref["plan"] or set(g.b.LERNEN)&set(g.b.STARTS) or ref["ziele"]!=alt["ziele"]:
        raise ValueError("Vergleichslauf prüfen")
    gew = d.gewichte(g.w.eingaben()[0])
    gew["april"] = {4:1.}
    for y,namen in d.FENSTER.items():
        q = d.Verlauf(**ep["d"][y])
        jobs = f.zieljobs(fp,y)
        erwartung = (sum(a*b for a,b,_ in jobs),sum(a*log(b) for a,b,_ in jobs))
        schritt = dict(eta={},regeln={},juni={},profile={},mittel={},mae={},zeitfehler={},normal={})
        out[y] = schritt
        varianten = list(raw["varianten"][y])+["fix"]
        for k in varianten:
            uhr = process_time()
            key = neu if k=="fix" else k
            daten = lesen(raw,y,key,pfadfunktion)
            schritt["normal"][k] = {p:z["test"]["normal"] for p,z in daten.items()}
            for profil,z in daten.items():
                schritt["normal"][k][profil]["t12"] = luecke(z["test"]["t12"],y)
            regeln = {}
            for profil,z in daten.items():
                r = m.kalibrieren(z["lernen"]["n"],ip,fp) if y=="2015" else dict(p={})
                if y=="2015":
                    r["stunden"] = param[y]["ref"]["stunden"]["teil"][0]
                regeln[profil] = r
            schritt["regeln"][k] = regeln
            if y=="2015":
                schritt["juni"][k] = {p:m.juni(z["test"]["n"],regeln[p]) for p,z in daten.items()}
            eta = alt[y]["eta"][vorher] if k=="fix" else m.lernen(daten,y,regeln,ep,hp,y=="2015")
            schritt["eta"][k] = eta
            v = {}
            for profil,z in daten.items():
                a = m.auswerten(z["test"],y,q,gew,eta,regeln[profil],erwartung,False)
                niveau(z["test"]["t12"],a)
                v[profil] = a
                if k==vorher:
                    out["kontrolle"].append(m.pruefen(a,alt[y]["profile"][vorher][profil]))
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
    pfade,referenz,alt = [p.read_bytes() for p in (l.AUS/"Pfade.json",h.ZIEL,l.alt.ZIEL)]
    out = rechnen(json.loads(pfade),json.loads(referenz),json.loads(alt))
    out["sha256"] = dict(pfade=sha256(pfade).hexdigest(),referenz=sha256(referenz).hexdigest(),
                         vorher=sha256(alt).hexdigest())
    ZIEL.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mae"])
