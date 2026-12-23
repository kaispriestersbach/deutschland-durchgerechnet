"""J.1. Die Reaktionsregeln aus I auf neuen regulären Erwerbsverläufen."""
from collections import Counter
import gzip
from hashlib import sha256
import json
from math import log
from statistics import mean
from time import process_time, sleep

from . import interaktion as m, teilzeitpfade as j
from .interaktion import d,e,f,g,h

ZIEL = j.AUS/"Ergebnisse.json"


def bilanz(daten):
    # Die Profile teilen Form- und Betriebslose. Fälle pro Profil ausweisen.
    c = Counter()
    for z in daten.values():
        for art,form,weg,wert,n in z["test"]["wechsel"]:
            c[art,form,weg,wert] += n/len(daten)
    result = {}
    for a in j.REG:
        basis = c["basis",a,"alle","n"]
        result[a] = dict(basis=basis)
        for k in ("jahr","durchgehend","direkt"):
            n = sum(c[k,a,w,"n"] for w in j.ART)
            row = dict(n=n,extern_anteil=c[k,a,"extern","n"]/n)
            for w in j.ART:
                t = c[k,a,w,"n"]
                row[w] = dict(n=t,stunden=c[k,a,w,"stunden"]/t if t else None,
                              rate=t/basis if k!="direkt" else None)
            result[a][k] = row
    return result


def rechnen(raw,ref,alt):
    plan,ip,ep,fp,hp = [json.loads(p.read_bytes()) for p in (j.PLAN,m.i.PLAN,e.PLAN,f.PLAN,h.PLAN)]
    if (raw["signatur"]!=j.signatur() or ip!=alt["plan"] or hp!=ref["plan"]
            or set(g.b.LERNEN)&set(g.b.STARTS) or ref["ziele"]!=alt["ziele"]):
        raise ValueError("Pfade und Vergleichslauf prüfen")
    out = dict(plan=plan,param=raw["param"],ziele=ref["ziele"],freigabe=False,
               empirisch_t12=None,kontrolle=[],ziel_extern=j.anteile(plan)[0])
    gew = d.gewichte(g.w.eingaben()[0])
    gew["april"] = {4:1.}
    for y,namen in d.FENSTER.items():
        q = d.Verlauf(**ep["d"][y])
        jobs = f.zieljobs(fp,y)
        erwartung = (sum(a*b for a,b,_ in jobs),sum(a*log(b) for a,b,_ in jobs))
        schritt = dict(eta={},regeln={},juni={},profile={},mittel={},mae={},zeitfehler={},wechsel={})
        out[y] = schritt
        varianten = list(raw[y])+["fix"]+(["altziel"] if y=="2015" else [])
        for k in varianten:
            uhr = process_time()
            key = "J" if k in ("fix","altziel") else k
            daten = raw[y][key]
            schritt["wechsel"][k] = bilanz(daten)
            regeln = {}
            for profil,z in daten.items():
                r = m.kalibrieren(z["lernen"]["n"],ip,fp) if y=="2015" else dict(p={})
                if y=="2015" and raw["param"][y][key]["stunden"]:
                    # Auch der zusätzliche interne Wechsel erhält das neue Stundenangebot.
                    r["stunden"] = (alt[y]["regeln"]["I"][profil]["stunden"] if k=="altziel"
                                    else raw["param"][y][key]["stunden"]["teil"][0])
                regeln[profil] = r
            schritt["regeln"][k] = regeln
            if y=="2015":
                schritt["juni"][k] = {p:m.juni(z["test"]["n"],regeln[p]) for p,z in daten.items()}
            eta = alt[y]["eta"]["I"] if k=="fix" else m.lernen(daten,y,regeln,ep,hp,y=="2015")
            schritt["eta"][k] = eta
            v = {}
            for profil,z in daten.items():
                a = m.auswerten(z["test"],y,q,gew,eta,regeln[profil],erwartung,False)
                v[profil] = a
                if k=="I":
                    out["kontrolle"].append(m.pruefen(a,alt[y]["profile"]["I"][profil]))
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
    pfade,referenz,alt = [p.read_bytes() for p in (j.ROH,h.ZIEL,m.ZIEL)]
    out = rechnen(json.loads(gzip.decompress(pfade)),json.loads(referenz),json.loads(alt))
    out["sha256"] = dict(pfade=sha256(pfade).hexdigest(),referenz=sha256(referenz).hexdigest(),
                         vorher=sha256(alt).hexdigest())
    ZIEL.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mae"])
