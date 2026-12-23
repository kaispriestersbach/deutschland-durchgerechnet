"""H.1 – Neuschätzung der Stunden auf G.1, getrennt vom Verdienstvergleich."""
from collections import Counter
from dataclasses import dataclass
import gzip
from hashlib import sha256
import json
from math import log
from statistics import mean
from time import process_time, sleep

from . import stundenlernen as l, wechsel as f
from .wechsel import e, d
from .stundenlernen import g

PLAN = g.ORT/"stundenneu.json"
ZIEL = l.AUS/"Ergebnisse.json"


@dataclass
class Zeile:
    direkt: e.Kontrast
    lohn: float = 0.
    stunden: float = 0.

    def effekt(self, eta):
        a = self.direkt.effekt(eta)
        w, h = a["lohn"]+self.lohn, a["zeit"]+self.stunden
        return dict(lohn=w,zeit=h,monat=w+h)


def monat(z, y, t, gruppe, q, p, jobs):
    """Erwartete Abgänge aus dem Nenner entfernen, umgewandelte Jobs ersetzen."""
    if y=="2022" and (p["sv"] or p["ohne"]):
        raise ValueError("Keine Transferregel für 2022")
    if y=="2022" or "kurz" not in e.GRUPPEN[gruppe] or not (p["sv"] or p["ohne"]):
        return Zeile(e.kontrast(z["studie"],{t:1.},q,y,gruppe))
    sv, ab = (p[k]*min(1.,t/6) for k in ("sv","ohne"))
    kandidaten = Counter(tuple(path[t-1]) for _,path in z["kandidaten"] if len(path)>=t)
    zeilen = Counter()
    for vor,unten,form,cent,h,n in z["studie"][str(t)]:
        if vor in e.GRUPPEN[gruppe]:
            zeilen[vor,unten,form,cent,h] += n
    n = sum(v for k,v in zeilen.items() if k[1])-ab*sum(kandidaten.values())
    if n<=0 or sv+ab>1 or min(sv,ab)<0:
        raise ValueError("Unzulässige Übergänge")
    w = h = 0.
    for (cent,std),zahl in kandidaten.items():
        key = ("kurz",True,"kurz",cent,std)
        if zeilen[key]<zahl:
            raise ValueError("Kandidaten fehlen in der unteren Gruppe")
        zeilen[key] -= (sv+ab)*zahl
        w += 100*sv*zahl*e.job(y,"kurz",cent,std).luecken()[0]/n
        h += 100*sv*zahl*sum(a*log(neu/std) for a,neu,_ in jobs)/n
    # Umgewandelte Beschäftigte zählen weiterhin im Nenner. Null Lohnlücke,
    # da ihr ganzer Beitrag in w und h steht.
    daten = [[*k,v] for k,v in zeilen.items()]
    daten.append(["kurz",True,"teil",85000,100,sv*sum(kandidaten.values())])
    return Zeile(e.kontrast({str(t):daten},{t:1.},q,y,gruppe),w,h)


def anteil(t, anker):
    a,b = anker
    if not 1<=a<b:
        raise ValueError("Zeitanker")
    return min(1.,max(0.,(t-a)/(b-a)))


def buendeln(reihe,gew,anker=None):
    """Bei zwei Zeitstufen tragen die beiden linearen Spalten frühes und spätes Gewicht."""
    v = Zeile(e.Kontrast(dict.fromkeys(e.FORMEN,0.),Counter()))
    for t,u in gew.items():
        a = reihe[t]
        v.lohn += u*a.lohn
        v.stunden += u*a.stunden
        for k,r in a.direkt.deckel.items():
            v.direkt.deckel[k] += u*r
        x = a.direkt.g
        if anker is not None:
            b = anteil(t,anker)
            reg = x["teil"]+x["voll"]
            x = dict(kurz=x["kurz"],teil=(1-b)*reg,voll=b*reg)
        for k,r in x.items():
            v.direkt.g[k] += u*r
    return v


def reihen(pfade,y,gew,q,regeln,jobs,lernen):
    namen = list(d.FENSTER[y]) + (["april"] if y=="2015" else [])
    if lernen and y=="2022":
        namen = ["okt"]
    monate = sorted({t for n in namen for t in gew[n]})
    formen = e.GRUPPEN if not lernen or y=="2015" else ["alle","kurz"]
    return {profil:{k:{t:monat(z,y,t,k,q,regeln[profil],jobs) for t in monate}
                    for k in formen} for profil,z in pfade.items()}


def stunden2022(plan):
    a = plan["stunden_2022"]
    return {k:a[k]-a["sep"] for k in d.FENSTER["2022"]}


def schaetzen(daten,y,gew,plan,ep):
    """Nur Stunden bzw. Aprilverhältnisse. Keine Verdienstziele."""
    def konstant(eta):
        return dict(frueh=eta,spaet=eta)
    if y=="2022":
        def oktober(mini):
            ziele = {"alle":stunden2022(plan)["okt"],"kurz":mini}
            return konstant(e.anpassen([(r[k][1].direkt,-wert,1.) for r in daten.values()
                                         for k,wert in ziele.items()],2))
        a,b = ep["bossler"]["alternativen"]
        return dict(H=oktober(ep["bossler"]["mini"]),schwach=oktober(a),stark=oktober(b))
    def april(modus,spalte="niedrig"):
        ziele = e.faktoren(ep["ohlert"][spalte])
        zeilen = []
        for r in daten.values():
            for k,wert in ziele.items():
                a = r[k][4]
                lohn = sum(a.direkt.g.values())+a.lohn
                zeilen.append((a.direkt,wert*lohn+a.stunden,lohn))
        return konstant(e.anpassen(zeilen,modus))
    def soep(mass, variabel):
        zeilen = []
        for r in daten.values():
            for name,gruppen in plan[mass].items():
                for k,(wert,se) in gruppen.items():
                    a = buendeln(r[k],gew[name],plan["anker"] if variabel else None)
                    zeilen.append((a.direkt,a.stunden-wert,se))
        if not variabel:
            return konstant(e.anpassen(zeilen,2))
        eta = e.anpassen(zeilen,3)
        def stufe(k):
            return dict(kurz=eta["kurz"],teil=eta[k],voll=eta[k])
        return dict(frueh=stufe("teil"),spaet=stufe("voll"))
    return dict(H=april(2),drei=april(3),breit=april(2,"alle"),
                konstant=soep("vertrag",False),vertrag=soep("vertrag",True),real=soep("real",True))


def faktor(eta,t,anker):
    a = anteil(t,anker)
    return {k:(1-a)*eta["frueh"][k]+a*eta["spaet"][k] for k in e.FORMEN}


def fenster(r,gew,eta,anker):
    def gruppe(reihe):
        werte = [(u,reihe[t].effekt(faktor(eta,t,anker))) for t,u in gew.items()]
        return {k:sum(u*a[k] for u,a in werte) for k in ("lohn","zeit","monat")}
    return {k:gruppe(reihe) for k,reihe in r.items()}


def pruefe_g(v,alt):
    fehler = [abs(v["fenster"][n]["alle"][k]-x) for n,a in alt["fenster"].items()
              for k,x in a.items()]
    fehler.extend(abs(v["t12"][gruppe][k]-x) for gruppe,a in alt["t12"]["werte"].items()
                  for k,x in a.items())
    if max(fehler)>1e-8:
        raise ValueError(("G.1 nicht reproduziert",max(fehler)))
    return max(fehler)


def auswerten(test,r,y,gew,eta,anker,q,p,jobs,anteil):
    a = faktor(eta,13,anker)
    basis = e.kohorte(test["t12"],y,a,q)
    t12 = f.t12(test,basis,f.matrix(test["t12"]),y,q,a,p,jobs,anteil)
    namen = list(d.FENSTER[y]) + (["april"] if y=="2015" else [])
    return dict(fenster={n:fenster(r,gew[n],eta,anker) for n in namen},t12=t12["werte"])


def mittel(zeilen):
    if isinstance(zeilen[0],dict):
        return {k:mittel([z[k] for z in zeilen]) for k in zeilen[0]}
    return mean(zeilen)


def fehler(werte,y,out):
    """Ungewichtete absolute Abstände, vor Mittelung der beiden Profile."""
    zeilen = [v["fenster"] for v in werte.values()]
    if y=="2022":
        ziel = stunden2022(out["plan"])
        return dict(gesamt=mean(abs(z[n]["alle"]["zeit"]-v) for z in zeilen for n,v in ziel.items()),
                    folge=mean(abs(z[n]["alle"]["zeit"]-ziel[n]) for z in zeilen for n in ("nov","dez")),
                    mini=mean(abs(z["okt"]["kurz"]["zeit"]-out["mini"]) for z in zeilen))
    a = {mass:mean(abs(z[n][k]["zeit"]-wert) for z in zeilen for n,gruppen in out["plan"][mass].items()
                   for k,(wert,_) in gruppen.items()) for mass in ("vertrag","real")}
    a["april"] = mean(abs(-z["april"][k]["zeit"]/z["april"][k]["lohn"]-wert)
                      for z in zeilen for k,wert in out["april"].items())
    return a


def rechnen(pfade,lernen,alt,plan):
    gp,ep,fp = [json.loads(o.read_bytes()) for o in (g.PLAN,e.PLAN,f.PLAN)]
    if (gp!=alt["plan"] or gp!=pfade["plan"] or ep["d"]!=alt["tempo"]
            or lernen["starts"]!=list(g.b.LERNEN) or set(g.b.LERNEN)&set(g.b.STARTS)
            or lernen["quelle"]!=pfade["quelle"]
            or lernen["quelle"]!=sha256((g.ORT/"normalpfade.py").read_bytes()).hexdigest()):
        raise ValueError("Parameter oder Pfade inkonsistent")
    gew = d.gewichte(g.w.eingaben()[0])
    gew["april"] = {4:1.}
    out = dict(plan=plan,ziele=alt["ziele"],freigabe=False,empirisch_t12=None,
               april=e.faktoren(ep["ohlert"]["niedrig"]),mini=ep["bossler"]["mini"],
               starts=dict(lernen=lernen["starts"],test=list(g.b.STARTS)),kontrolle=[])
    for y,namen in d.FENSTER.items():
        start = process_time()
        q = d.Verlauf(**ep["d"][y])
        jobs = f.zieljobs(fp,y)
        p = {k:f.wahrscheinlichkeiten(z,fp,y,skala=float(y=="2015")) for k,z in lernen[y].items()}
        lern = reihen(lernen[y],y,gew,q,p,jobs,True)
        eta = schaetzen(lern,y,gew,plan,ep)
        if y=="2015":
            # Nur die normalen Pfade aktualisieren, Lernmessung wie in E.
            daten = {profil:dict(lernen=z) for profil,z in lernen[y].items()}
            nur = e.schaetzen(y,daten,q,ep,None)["zwei"]
            eta["pfade"] = dict(frueh=nur,spaet=nur)
        eta["G"] = dict(frueh=gp["eta"][y],spaet=gp["eta"][y])
        test = {k:z["test"] for k,z in pfade["niedrig"][y].items()}
        reihe = reihen(test,y,gew,q,p,jobs,False)
        stufe = dict(eta=eta,profile={},mittel={},mae={},p=p,zeitfehler={})
        out[y] = stufe
        for k,a in eta.items():
            werte = {profil:auswerten(z,reihe[profil],y,gew,a,plan["anker"],q,p[profil],jobs,
                                      f.teilquote(fp)) for profil,z in test.items()}
            if k=="G":
                for profil,v in werte.items():
                    ref = alt["niedrig"][y][profil]["varianten"]["G"]
                    if p[profil]!=ref["p"]:
                        raise ValueError("Andere Statuswechsel als G")
                    out["kontrolle"].append(pruefe_g(v,ref))
            stufe["profile"][k] = werte
            stufe["mittel"][k] = mittel(list(werte.values()))
            stufe["zeitfehler"][k] = fehler(werte,y,out)
            stufe["mae"][k] = mean(abs(v["fenster"][n]["alle"]["monat"]-alt["ziele"][n]["monat"])
                                   for v in werte.values() for n in namen)
            print(y,k,round(stufe["mae"][k],4),flush=True)
            sleep(.6*(process_time()-start))
            start = process_time()
    out["mae"] = {k:mean(out[y]["mae"][k] for y in d.FENSTER) for k in ("G","H")}
    return out


if __name__=="__main__":
    raw, train, ref = g.ROH.read_bytes(), l.ROH.read_bytes(), (g.AUS/"Ergebnisse.json").read_bytes()
    lernen, alt = json.loads(gzip.decompress(train)), json.loads(ref)
    if lernen["g"]!=sha256(raw).hexdigest() or lernen["g"]!=alt["sha256"]["pfade"]:
        raise ValueError("G.1 und Lernpfade neu erzeugen")
    out = rechnen(json.loads(gzip.decompress(raw)),lernen,alt,json.loads(PLAN.read_bytes()))
    out["sha256"] = dict(g=lernen["g"],lernen=sha256(train).hexdigest(),referenz=sha256(ref).hexdigest())
    ZIEL.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mae"])
