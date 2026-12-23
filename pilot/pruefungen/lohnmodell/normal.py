"""G.1. Reformvergleich bei neuem Hintergrund. E.1 und F.1 bleiben reproduzierbar."""
from collections import Counter
import gzip
from hashlib import sha256
import json
from statistics import mean
from time import process_time, sleep

from . import normalpfade as g, wechsel as f
from .wechsel import e, d, b


def bisher(ps, daten):
    """Erwartete Statusanteile der alten Angebotsregel, über alle 828 Lose integriert."""
    markt = b.Markt(daten,ps)
    formen = g.FORMEN[:3]
    zustand = [(0,"ohne")] + [(k,x) for k in range(1,len(markt.cdf)) for x in formen]
    pool = {k:Counter(markt.angebot(k,x,w)[0] for x in g.m.FORMEN for w in range(775,1051))
            for k in range(1,len(markt.cdf))}
    mobil = g.m.Mobilitaet()
    neu = 1-(1-mobil.wechsel/10000)*(1-mobil.formwechsel/10000)
    monat = []
    for i,vor in zustand:
        cdf = markt.cdf[i]
        row = [cdf[0]/10000]
        for j,nach in zustand[1:]:
            p = (cdf[j]-cdf[j-1])/10000
            q = neu if i==j else 1.
            row.append(p*((1-q)*(vor==nach)+q*pool[j][nach]/828))
        monat.append(row)
    aus = {}
    for t in (12,24):
        mat = b.potenz(monat,t)
        aus[str(t)] = {}
        for form in formen:
            start = Counter(markt.klasse(p.vor[-1][0]) for p in ps if p.vor[-1][0].form==form)
            aus[str(t)][form] = [sum(start[i]*mat[a][j] for a,(i,x) in enumerate(zustand)
                                      if x==form for j,(_,y) in enumerate(zustand) if y==ziel)
                                    /sum(start.values()) for ziel in g.FORMEN]
    return aus


def auswerten(z,jahr,gew,eta,q,plan,alt):
    test = z["test"]
    zeilen = test["t12"]
    basis = e.kohorte(zeilen,jahr,eta,q)
    vor = f.matrix(zeilen)
    namen = d.FENSTER[jahr]
    ref = f.basiswerte(test["studie"],jahr,q,eta,{t for n in namen for t in gew[n]})
    direkt = {n:e.kontrast(test["studie"],gew[n],q,jahr,"alle").effekt(eta) for n in namen}
    anteil = f.teilquote(plan)
    jobs = f.zieljobs(plan,jahr)
    p = f.wahrscheinlichkeiten(z["lernen"],plan,jahr,skala=float(jahr=="2015"))
    regeln = {"G":p, "ohne_zusatz":dict(sv=0.,ohne=0.)}
    if jahr=="2015":
        regeln.update(sofort=p, fest=alt["p"])
    out = dict(kontrolle=test["kontrolle"],matrix_ohne=vor,varianten={})
    for k,regel in regeln.items():
        fenster = {}
        for name in namen:
            lohn,zeit = direkt[name]["lohn"],direkt[name]["zeit"]
            for t,u in gew[name].items():
                a = t/6 if jahr=="2015" and t<6 and k!="sofort" else 1.
                pt = dict(sv=regel["sv"]*a,ohne=regel["ohne"]*a)
                x,y = f.aenderung(test,jahr,q,eta,pt,jobs,t,ref[t])
                lohn += u*x
                zeit += u*y
            fenster[name] = dict(lohn=lohn,zeit=zeit,monat=lohn+zeit)
        out["varianten"][k] = dict(p=regel,fenster=fenster,
            schnitt=f.schnitt(test,jahr,plan,regel,anteil),
            t12=f.t12(test,basis,vor,jahr,q,eta,regel,jobs,anteil))
    out["varianten"]["F"] = {k:alt[k] for k in ("fenster","t12","p")}
    return out


def bilanz(out,ziele,k):
    mittel,fehler,betrag = {},{},{}
    for y,namen in d.FENSTER.items():
        regel = k if y=="2015" or k=="F" else "G"
        werte = [z["varianten"][regel] for z in out[y].values()]
        for n in namen:
            mittel[n] = {a:mean(v["fenster"][n][a] for v in werte) for a in ("lohn","zeit","monat")}
        fehler[y] = mean(abs(v["fenster"][n]["monat"]-ziele[n]["monat"]) for v in werte for n in namen)
        betrag[y] = mean(v["t12"]["werte"]["alle"]["euro"] for v in werte)
    fehler["gesamt"] = mean(fehler.values())
    return dict(mittel=mittel,mae=fehler,euro=betrag)


def rechnen(roh,alt):
    plan = json.loads(g.PLAN.read_bytes())
    if roh["plan"]!=plan or roh["quelle"]!=sha256((g.ORT/"normalpfade.py").read_bytes()).hexdigest():
        raise ValueError("G-Pfade neu erzeugen")
    if alt["plan"]!=json.loads(f.PLAN.read_bytes()) or alt["regel"]!="zwei":
        raise ValueError("F.1 prüfen")
    dp,_,daten,_ = g.w.eingaben()
    gew = d.gewichte(dp)
    ps = b.aufbau(list(g.m.panel(2015,24)),daten)
    out = dict(plan=plan,ziele=alt["ziele"],freigabe=False,empirisch_t12=None,
               alt={k:bisher(ps,daten[k]) for k in g.z.c.PROFILE})
    q = json.loads(e.PLAN.read_bytes())["d"]
    out["tempo"] = q
    for name in plan["varianten"]:
        neu = dict(matrizen=roh[name]["matrizen"])
        for jahr in d.FENSTER:
            neu[jahr] = {}
            for profil,z in roh[name][jahr].items():
                start = process_time()
                vorher = alt[jahr][profil]["varianten"]["gestaffelt" if jahr=="2015" else "F"]
                neu[jahr][profil] = auswerten(z,jahr,gew,plan["eta"][jahr],
                                              d.Verlauf(**q[jahr]),alt["plan"],vorher)
                sleep(.55*(process_time()-start))
        neu["bilanz"] = {k:bilanz(neu,alt["ziele"],k) for k in ("F","G","fest","sofort","ohne_zusatz")}
        out[name] = neu
    return out


if __name__=="__main__":
    raw = g.ROH.read_bytes()
    ref = (g.w.AUS/"Ergebnisse.json").read_bytes()
    out = rechnen(json.loads(gzip.decompress(raw)), json.loads(ref))
    out["sha256"] = dict(pfade=sha256(raw).hexdigest(),f=sha256(ref).hexdigest())
    (g.AUS/"Ergebnisse.json").write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    for name in out["plan"]["varianten"]:
        print(name,out[name]["bilanz"]["G"])
