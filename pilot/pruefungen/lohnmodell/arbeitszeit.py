"""E.1. Stundenreaktion je aktueller Beschäftigungsform, Gruppierung vor dem Eingriff."""
from collections import Counter
from dataclasses import dataclass
import gzip
from hashlib import sha256
import json
from statistics import mean

from . import stundenpfade as s
from .regel import Angebot, Regel

FORMEN = ("kurz", "teil", "voll")
GRUPPEN = dict(alle=FORMEN, sv=("teil", "voll"), **{f:(f,) for f in FORMEN})
PLAN = s.ORT/"arbeitszeit.json"


def job(jahr, form, cent, h, alt=False):
    return Angebot(cent, h, form=="kurz", 850 if jahr=="2015" else 1200,
                   45000 if jahr=="2015" or alt else 52000)


@dataclass
class Kontrast:
    # g ist die gewichtete Lohnlücke nach aktueller Form, in Logpunkten.
    g: dict
    deckel: dict

    def mini(self, faktor):
        return self.g["kurz"]*faktor + sum(w*max(0., d-faktor) for d,w in self.deckel.items())

    def effekt(self, eta):
        lohn = sum(self.g.values())
        zeit = -self.mini(eta["kurz"])-sum(self.g[k]*eta[k] for k in ("teil","voll"))
        return dict(lohn=lohn, zeit=zeit, monat=lohn+zeit)


def kontrast(daten, gewicht, q, jahr, gruppe, alt=False):
    """Erst je Monat die Ausgangsbänder kontrastieren, dann Kalendergewichte anwenden."""
    g, deckel = dict.fromkeys(FORMEN, 0.), Counter()
    for t, anteil in gewicht.items():
        z = [a for a in daten[str(t)] if a[0] in GRUPPEN[gruppe]]
        n = Counter()
        for _, unten, _, _, _, anzahl in z:
            n[unten] += anzahl
        if not n[True] or not n[False]:
            raise ValueError("Leere Vergleichsgruppe")
        for _, unten, f, cent, h, anzahl in z:
            l, d = job(jahr,f,cent,h,alt).luecken()
            w = (100 if unten else -100)*anteil*q(t)*anzahl/n[unten]*l
            g[f] += w
            if d > 0:
                deckel[d/l] += w
    return Kontrast(g, deckel)


def faktoren(tabelle):
    # Interaktionskoeffizient plus Referenz, kein Quotient der Interaktionen.
    def wert(art, i):
        z = tabelle[art]
        return z[0] + (z[i] if i else 0.)
    return {f:-wert("zeit", i)/wert("lohn", i) for i,f in enumerate(("voll","teil","kurz"))}


def anpassen(daten, modus, relation=None):
    """Je Minijobwert die regulären Faktoren per beschränkter Kleinste-Quadrate-Lösung."""
    if modus not in (1,2,3) or not daten:
        raise ValueError("Ungültige Stundenschätzung")
    # daten = (Kontrast, Ziel für Rückgang, Skala). 2015 Skala = Lohnanstieg.
    if any(w <= 0 for _,_,w in daten):
        raise ValueError("Lohnanstieg fehlt")
    x = [k.g["teil"]/w for k,_,w in daten]
    y = [k.g["voll"]/w for k,_,w in daten]
    def dot(a,b):
        return sum(i*j for i,j in zip(a,b))
    def clip(a):
        return min(1., max(0.,a))
    xx, yy, xy = dot(x,x), dot(y,y), dot(x,y)
    def loesen(m):
        z = [(ziel-k.mini(m))/w for k,ziel,w in daten]
        xz, yz = dot(x,z), dot(y,z)
        if modus == 1:
            paare = [(m,m)]
        elif modus == 2 or relation is not None:
            r = 1. if modus == 2 else relation
            v = min(clip((r*xz+yz)/(r*r*xx+2*r*xy+yy)), 1./r if r>0 else 1.)
            paare = [(r*v,v)]
        else:
            det = xx*yy-xy*xy
            if det <= 1e-14:
                raise ValueError("Teilzeit und Vollzeit nicht trennbar")
            paare = [(a,clip((yz-a*xy)/yy)) for a in (0.,1.)]
            paare += [(clip((xz-a*xy)/xx),a) for a in (0.,1.)]
            t, v = (xz*yy-yz*xy)/det, (yz*xx-xz*xy)/det
            if 0 <= t <= 1 and 0 <= v <= 1:
                paare.append((t,v))
        return min((sum((a*t+b*v-c)**2 for a,b,c in zip(x,y,z)), m,t,v) for t,v in paare)
    lo, hi = 0., 1.
    for _ in range(3):
        schritt = (hi-lo)/100
        _, m,t,v = min(loesen(min(1.,lo+i*schritt)) for i in range(101))
        lo, hi = max(0.,m-schritt), min(1.,m+schritt)
    return dict(kurz=m, teil=t, voll=v)


def schaetzen(jahr, pfade, q, plan, oktober):
    l = {p:{f:kontrast(z["lernen"]["studie"], {4 if jahr=="2015" else 1:1.}, q, jahr, f)
            for f in (*FORMEN, "alle")} for p,z in pfade.items()}
    def fit(modus, spalte="niedrig", mini=None):
        r = faktoren(plan["ohlert"][spalte])
        if jahr == "2015":
            a = [(k[f], r[f]*sum(k[f].g.values()), sum(k[f].g.values()))
                 for k in l.values() for f in FORMEN]
            return anpassen(a,modus)
        ziele = {"alle":-oktober, "kurz":-(plan["bossler"]["mini"] if mini is None else mini)}
        a = [(k[f],ziel,1.) for k in l.values() for f,ziel in ziele.items()]
        return anpassen(a,modus,r["teil"]/r["voll"])
    regeln = dict(eins=fit(1), zwei=fit(2), E=fit(3), breite_spalte=fit(3,"alle"))
    if jahr == "2022":
        for v in plan["bossler"]["alternativen"]:
            regeln["mini_"+str(-v)] = fit(3, mini=v)
    return regeln


def kohorte(zeilen, jahr, eta, q, alt=False):
    geld, zeit, n = Counter(), Counter(), Counter()
    regeln = {f:Regel(q(13),eta[f]) for f in FORMEN}
    for vor,f,cent,h,zahl in zeilen:
        euro, std = (0.,0.) if f=="ohne" else regeln[f].effekt(job(jahr,f,cent,h,alt),13)
        for k in (vor,"alle"):
            n[k] += zahl
            geld[k] += zahl*euro
            zeit[k] += zahl*std
    return {k:dict(n=n[k],euro=geld[k]/n[k],stunden=zeit[k]/n[k]) for k in n}


def bilanz(out, ziele):
    mittel, fehler, mae = {}, {}, {}
    for name,p in out.items():
        mittel[name], fehler[name] = {}, {}
        for regel, gruppen in p["bonin"].items():
            mittel[name][regel] = {f:{art:mean(z[regel][f][art] for z in p.values())
                                     for art in ("lohn","zeit","monat")} for f in gruppen}
            fehler[name][regel] = {k:mean(abs(z[regel]["alle"][k]-ziel) for z in p.values())
                                   for k,ziel in ziele[name].items()}
    for regel in fehler["okt"]:
        je = {jahr:mean(fehler[name][regel]["monat"] for name in namen)
              for jahr,namen in s.d.FENSTER.items()}
        mae[regel] = dict(je, gesamt=mean(je.values()),
                          stunden_2022=mean(fehler[k][regel]["zeit"] for k in s.d.FENSTER["2022"]))
    return dict(mittel=mittel, fehler=fehler, mae=mae)


def auswerten(roh, plan):
    dp, alt, _, _ = s.eingaben()
    if roh["referenz"] != s.D_DATEIEN or roh["quelle"] != sha256(s.ORT.joinpath("stundenpfade.py").read_bytes()).hexdigest():
        raise ValueError("Gruppen neu erzeugen")
    basis = json.loads(s.r.DATEN.read_bytes())
    ref = s.z.c.pruefwerte(alt, basis, s.z.t.studie())
    ziele = {k:ref[n] for k,n in zip(("welle15","welle16","okt","nov","dez"),
                                    ("juni15","juni16","okt","nov","dez"))}
    kalender = s.d.gewichte(dp)
    fenster, parameter, t12, april = {}, {}, {}, {}
    for jahr, namen in s.d.FENSTER.items():
        q = s.d.Verlauf(**plan["d"][jahr])
        regeln = schaetzen(jahr, roh[jahr], q, plan, ziele["okt"]["zeit"])
        regeln["D"] = dict.fromkeys(FORMEN, dp["c_eta"])
        parameter[jahr] = regeln
        if jahr == "2022":
            regeln["transfer"] = parameter["2015"]["E"]
            regeln["grenze450"] = regeln["E"]
        else:
            for k in ("transfer","grenze450", *("mini_"+str(-v) for v in plan["bossler"]["alternativen"])):
                regeln[k] = regeln["E"]
        t12[jahr] = {}
        for profil,z in roh[jahr].items():
            test = z["test"]
            t12[jahr][profil] = {k:kohorte(test["t12"],jahr,e,q,k=="grenze450") for k,e in regeln.items()}
            if jahr == "2015":
                a = {f:kontrast(test["studie"],{4:1.},q,jahr,f) for f in FORMEN}
                april[profil] = {k:{f:-v.effekt(e)["zeit"]/sum(v.g.values()) for f,v in a.items()}
                                 for k,e in regeln.items()}
            for name in namen:
                def gruppen(alt):
                    return {f:kontrast(test["studie"],kalender[name],q,jahr,f,alt) for f in GRUPPEN}
                normal = gruppen(False)
                fix = gruppen(True) if jahr == "2022" else normal
                fenster.setdefault(name,{})[profil] = {
                    k:{f:z.effekt(e) for f,z in (fix if k=="grenze450" else normal).items()}
                    for k,e in regeln.items()}
    return dict(plan=plan, parameter=parameter, fenster=fenster, t12=t12, ziele=ziele, april=april,
                vergleich_2016=basis["zeit"]["vertrag_2016"], freigabe=False, empirisch_t12=None,
                **bilanz(fenster,ziele))


if __name__ == "__main__":
    raw = s.ROH.read_bytes()
    out = auswerten(json.loads(gzip.decompress(raw)), json.loads(PLAN.read_bytes()))
    out["gruppen_sha256"] = sha256(raw).hexdigest()
    (s.AUS/"Ergebnisse.json").write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    for k in ("D","eins","zwei","E","transfer"):
        print(k,out["mae"][k])
