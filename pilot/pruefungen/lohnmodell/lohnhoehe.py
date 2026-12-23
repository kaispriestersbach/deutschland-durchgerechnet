"""P.1. Bedingte Beträge der jährlichen Änderungen im selben Betrieb."""
from bisect import bisect_right
from collections import Counter
import json
from math import log
from pathlib import Path
from statistics import mean, median

from . import abbildungen, lohnstarrheit as o, lohntrend

PLAN = Path(__file__).with_suffix(".json")
WERTE = PLAN.with_name("kuerzungen.json")


def spanien(pdf):
    konfig = json.loads(PLAN.read_bytes())
    elemente = abbildungen.lesen(pdf,konfig["es"],63)
    # 40 negative und 40 positive Balken. Die separate Nullsäule bleibt außen vor.
    balken = sorted((a["rect"] for a in elemente if a["type"]=="f"
                     and round(a["fill"][0],3)==.494),key=lambda r:r.x0)
    if len(balken)!=80 or abs(balken[39].x1-balken[40].x0)<1:
        raise ValueError("Panel A")
    return [round(r.height,5) for r in balken[:40]]


def abwaerts(v,art):
    if art=="spanien":
        return [(.25+.5*(39-i),a) for i,a in enumerate(json.loads(WERTE.read_bytes()))]
    _,x,w = v[1]
    return [(-r,a) for r,a in zip(x,w)]


def kuerzung(s,boden,profil,mindestens=0):
    """Erwarteter Betrag in Prozent unter den bis zum Sockel möglichen Kürzungen."""
    raum = 100*(s-boden)/s
    if raum<0:
        raise ValueError("Lohn unter Sockel")
    if mindestens>raum:
        raise ValueError("Leere Zielklasse")
    auswahl = [(x,w) for x,w in profil if mindestens<=x<=raum]
    if not auswahl:
        return raum
    return sum(x*w for x,w in auswahl)/sum(w for _,w in auswahl)


def vorgabe(y,art,plan,config):
    q = config[y]
    if y=="2015":
        if art=="alternativ":
            return q["kanten"],[q["konstante"]+d for d in q["differenzen"]]
        return plan["grenzen"][y],[q["basis"]+q["abstand"],q["basis"]]
    name = q["alternative" if art=="alternativ" else "haupt"]
    return plan["grenzen"][y],[z[12] for z in lohntrend.ziel(plan,name)]


def wert(s,e,f,frueh):
    """Centgenaue Richtung und frühe Zielklasse des ursprünglichen Angebots erhalten."""
    if e==s:
        return s
    if frueh:
        i = bisect_right((850,1000),e)
        lo,hi = (300,850,1000)[i],(849,999,None)[i]
    else:
        lo,hi = 1045,None
    x = s+round((e-s)*f)
    if e<s:
        x = min(s-1,x)
    else:
        x = max(s+1,x)
    return max(lo,min(hi,x) if hi else x)


def loesen(funktion,ziel):
    """Monotone, gerundete Beträge. Bei Unvereinbarkeit Restfehler ausweisen."""
    lo,hi = 0.,1.
    while funktion(hi)<ziel and hi<8:
        hi *= 2
    for _ in range(24):
        m = (lo+hi)/2
        if funktion(m)<ziel:
            lo = m
        else:
            hi = m
    return min((lo,hi,1.),key=lambda x:(abs(funktion(x)-ziel),abs(x-1)))


def aenderung(s,e,frueh):
    return 100*(log(e/s) if frueh else e/s-1)


def ziel_minus(s,e,frueh,profil,klasse):
    if not frueh:
        return kuerzung(s,1045,profil)
    if klasse and s>=850:
        if e>=850:
            return kuerzung(s,850,profil)
        return kuerzung(s,300,profil,100*(s-849)/s)
    return kuerzung(s,300,profil)


def lernen(paare,y,kanten,ziele,profil,klasse=True):
    """Erste zwölf Monate O.1. 2015 bleiben auch andere Erwerbspfade im SOEP-Mittel."""
    frueh = y=="2015"
    ergebnis = []
    for i,ziel in enumerate(ziele):
        daten = [(s,e,reg) for s,e,reg in paare if bisect_right(kanten,s)==i and (frueh or reg)]
        minus = Counter((s,e) for s,e,r in daten if r and e<s)
        plus = Counter((s,e) for s,e,r in daten if r and e>s)
        fest = sum(aenderung(s,e,frueh) for s,e,r in daten if not r)
        soll = sum(ziel_minus(s,e,frueh,profil,klasse)*n
                   for (s,e),n in minus.items())/sum(minus.values())
        def rueckgang(f):
            return sum(100*(s-wert(s,e,f,frueh))/s*n for (s,e),n in minus.items())/sum(minus.values())
        fm = loesen(rueckgang,soll)
        basis = fest+sum(aenderung(s,wert(s,e,fm,frueh),frueh)*n for (s,e),n in minus.items())
        def netto(f):
            return (basis+sum(aenderung(s,wert(s,e,f,frueh),frueh)*n
                              for (s,e),n in plus.items()))/len(daten)
        fp = loesen(netto,ziel)
        ergebnis.append(dict(bis=kanten[i],n=len(daten),kuerzung=soll,ist_minus=rueckgang(fm),
                             ziel=ziel,ist=netto(fp),minus=fm,plus=fp))
    return ergebnis


def angebot(alt,regeln,frueh):
    def ziehen(s,*args):
        t,a = alt(s,*args)
        if s is not None:
            for r in regeln:
                if s<r["bis"]:
                    e = max(300 if frueh else 1045,round(s*(1+a["verbleib"]/100)))
                    x = wert(s,e,r["minus" if e<s else "plus"],frueh)
                    a["verbleib"] = 100*(x/s-1)
                    break
        return t,a
    return ziehen


def bilanz(paare,kanten,frueh):
    out = []
    for i,kante in enumerate(kanten):
        alle = [(s,e,r) for s,e,r in paare if bisect_right(kanten,s)==i]
        stamm = [(s,e) for s,e,r in alle if r]
        def teil(positiv):
            a = [(s,e) for s,e in stamm if e!=s and (e>s)==positiv]
            raten = [100*(e/s-1) for s,e in a]
            return dict(n=len(a),prozent=mean(raten),median=median(raten),
                        verdoppelt=sum(e>=2*s for s,e in a),
                        euro=mean((e-s)/100 for s,e in a))
        out.append(dict(bis=kante,n=len(stamm),plus=teil(True),minus=teil(False),
                        null=sum(s==e for s,e in stamm),
                        abstieg=sum(s>=850>e for s,e in stamm) if frueh else None,
                        kante=sum(s>=850 and e==849 for s,e in stamm) if frueh else None,
                        mittel=mean(aenderung(s,e,frueh) for s,e,r in alle if frueh or r)))
    return out


if __name__=="__main__":
    from sys import argv
    WERTE.write_text(json.dumps(spanien(Path(argv[1])))+"\n")
