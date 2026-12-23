"""F.1. Einmalige, konkurrierende Übergänge aus einem Minijob zusätzlich zu E.1."""
from collections import Counter
import gzip
from hashlib import sha256
import json
from math import log
from statistics import mean
from time import sleep, process_time

from . import arbeitszeit as e, wechselpfade as w
from .stundenpfade import d, b, AUS, ROH, ORT

PLAN = ORT/"wechsel.json"
FORMEN = (*e.FORMEN,"ohne")
REGEL = "zwei"


def wahrscheinlichkeiten(lernen, plan, jahr, skala=1., abgang=1., umwandlung=1.):
    # Die regionale Steigung wird nur im unteren Band angesetzt. Der Anteil 0,432
    # standardisiert erst in der Auswertung auf die Studienpopulation.
    t = 6 if jahr=="2015" else 3
    verfuegbar = sum(len(z)>=t for _,z in lernen["kandidaten"])/lernen["n"]["unten"]
    if verfuegbar<=0:
        raise ValueError("Keine geeigneten Pfade im Lernlauf")
    p = plan["bossler"]
    r = p["regulaer"][0]*skala*umwandlung/verfuegbar
    o = p["ohne"][0]*skala*abgang/verfuegbar
    if min(r,o)<0 or r+o>1:
        raise ValueError("Unzulässige Übergangswahrscheinlichkeit")
    return dict(sv=r,ohne=o,bleibt=1-r-o,verfuegbar=verfuegbar)


def teilquote(plan, bestand=False):
    a=plan["iab"]
    def anzahl(f):
        return a[f][1]-(0 if bestand else a[f][0])
    return anzahl("teil")/(anzahl("teil")+anzahl("voll"))


def zieljobs(plan,jahr,lohn="teil_euro",bestand=False):
    """Erwartungswerte bei Umwandlung. Teilzeitanteil und Entgeltklassen gemeinsam erfüllen."""
    a,p = plan["annahmen"],plan["bossler"]
    floor = 8.5 if jahr=="2015" else 12.
    voll = 1-teilquote(plan,bestand)
    jobs=[]
    for weg in ("intern","extern"):
        anteil = p[weg][0]/p["regulaer"][0]
        u,m = plan["bonin"][weg]
        # Vollzeit liegt in der oberen Verdienstklasse.
        for gewicht,stunden in zip((u,m,1-u-m-voll,voll),
                                    [x/8.5 for x in a[lohn]]+[a["voll_stunden"]]):
            if gewicht<0 or floor*stunden <= (450 if jahr=="2015" else 520):
                raise ValueError("Unzulässiger Zieljob")
            jobs.append((anteil*gewicht,stunden,weg))
    if abs(sum(x for x,_,_ in jobs)-1)>1e-10:
        raise ValueError("Anteile der Zieljobs")
    return jobs


def matrix(zellen):
    m = {f:dict.fromkeys(FORMEN,0.) for f in e.FORMEN}
    for vor,nach,_,_,n in zellen:
        m[vor][nach]+=n/len(b.STARTS)
    if abs(sum(sum(row.values()) for row in m.values())-720)>1e-7:
        raise ValueError("Feste Ausgangsgruppe")
    return m


def t12(pfade, basis, vor, jahr, q, eta, p, jobs, anteil):
    """Euro auf fester Basis einschließlich Nullen, getrennt von Logwerten unter Verbleibenden."""
    m={k:v.copy() for k,v in vor.items()}
    auf,ab,zeit,anz = Counter(),Counter(),Counter(),Counter()
    for f,z in pfade["kandidaten"]:
        if f is None or len(z)<13:
            continue
        cent,h=z[12]
        j=e.job(jahr,"kurz",cent,h)
        alt,dh=e.Regel(q(13),eta["kurz"]).effekt(j,13)
        brutto = cent/100+alt
        neu_h=sum(x*y for x,y,_ in jobs)
        neu=neu_h*max(j.boden/100,cent/100/h)
        auf[f]+=p["sv"]*(neu-brutto)
        ab[f]-=p["ohne"]*brutto
        zeit[f]+=p["sv"]*(neu_h-h-dh)-p["ohne"]*(h+dh)
        anz[f]+=1
    for f,row in m.items():
        n=anz[f]/len(b.STARTS)
        row["kurz"]-=n*(p["sv"]+p["ohne"])
        row["teil"]+=n*p["sv"]*anteil
        row["voll"]+=n*p["sv"]*(1-anteil)
        row["ohne"]+=n*p["ohne"]
        if min(row.values()) < -1e-9 or abs(sum(row.values())-sum(vor[f].values()))>1e-8:
            raise ValueError("Unzulässige Übergangsmatrix")
    out={}
    for f,a in basis.items():
        def mittel(c):
            return (sum(c.values()) if f=="alle" else c[f])/a["n"]
        plus,minus=mittel(auf),mittel(ab)
        out[f]=dict(vorher=a["euro"],umwandlung=plus,abgang=minus,
                    euro=a["euro"]+plus+minus,stunden=a["stunden"]+mittel(zeit))
    return dict(matrix=m,werte=out)


def hintergrund(zeilen, jahr, plan, q, eta, ergebnis):
    """Separater Endpunktvergleich. Nur reguläre Zieljobs aus anfänglichen Minijobs
    anteilig durch den Mix der verbliebenen Minijobs ersetzen, in beiden Welten.
    Zusätzliche Reformübergänge bleiben als absoluter Zuschlag bestehen.
    """
    a = plan["sauer"]["jahr"]
    b2 = plan["sauer"]["zwei_jahre"]/a-1
    dauer = 27 if jahr=="2015" else 15
    ziel = a*(1-b2**(dauer/12))/(1-b2)
    n, euro, std = Counter(), Counter(), Counter()
    for vor,f,cent,h,zahl in zeilen:
        if vor!="kurz":
            continue
        typ="sv" if f in ("teil","voll") else f
        n[typ]+=zahl
        if f!="ohne":
            x,y=e.Regel(q(13),eta[f]).effekt(e.job(jahr,f,cent,h),13)
            euro[typ]+=x*zahl
            std[typ]+=y*zahl
    anteil=n["sv"]/sum(n.values())
    abzug=n["sv"]-ziel*sum(n.values())
    if not 0<=abzug<=n["sv"] or not n["kurz"]:
        raise ValueError("Keine Umschichtung möglich")
    neu=ergebnis["matrix"]["kurz"].copy()
    for vor,f,_,_,zahl in zeilen:
        if vor=="kurz" and f in ("teil","voll"):
            neu[f]-=zahl*abzug/n["sv"]/len(b.STARTS)
    neu["kurz"]+=abzug/len(b.STARTS)
    def zusatz(c):
        return abzug*(c["kurz"]/n["kurz"]-c["sv"]/n["sv"])/(720*len(b.STARTS))
    return dict(monatsabstand=dauer,sv_alt=anteil,sv_szenario=ziel,reihe_neu=neu,
                euro=ergebnis["werte"]["alle"]["euro"]+zusatz(euro),
                stunden=ergebnis["werte"]["alle"]["stunden"]+zusatz(std))


def schnitt(pfade,jahr,plan,p,anteil):
    """Endzustand unter anfänglichen einzelnen Minijobs, auf den Studienanteil standardisiert."""
    t=6 if jahr=="2015" else 3
    n=pfade["n"]
    a=sum(len(z)>=t for _,z in pfade["kandidaten"])/n["unten"]
    r,o=a*p["sv"],a*p["ohne"]
    wgt=plan["bossler"]["betroffen"] if jahr=="2015" else None
    delta=dict(kurz=-r-o,teil=r*anteil,voll=r*(1-anteil),ohne=o)
    vorher={f:pfade["ziel"]["unten"][f]/n["unten"] for f in FORMEN}
    return dict(vorher=vorher,nachher={f:vorher[f]+delta[f] for f in FORMEN},
                delta_unten=delta, standardisiert={f:wgt*x for f,x in delta.items()} if wgt else None,
                aktiv=a)


def basiswerte(zeilen, jahr, q, eta, kalender):
    # Summen in Logpunkten für alle unteren Jobs je Monat. Kontrollband unverändert.
    out={}
    for t in kalender:
        n,w,h=0,0.,0.
        for _,unten,f,cent,zeit,anz in zeilen[str(t)]:
            if unten:
                g,deckel=e.job(jahr,f,cent,zeit).luecken()
                n+=anz
                w+=anz*100*q(t)*g
                h-=anz*100*q(t)*max(g*eta[f],deckel)
        out[t]=(n,w,h)
    return out


def aenderung(pfade,jahr,q,eta,p,jobs,t,basis):
    # Paarweise verbleibende Beschäftigte. Bei 2022 zählt nur derselbe Betrieb.
    n,w,h=basis
    if not p["sv"]+p["ohne"]:
        return 0.,0.
    if jahr=="2022" and t!=1:
        raise ValueError("Für Transferszenarien 2022 nur Juligruppe bis Oktober")
    intern=[(x,y) for x,y,weg in jobs if jahr=="2015" or weg=="intern"]
    r=p["sv"]*sum(x for x,_ in intern)
    raus=p["sv"]+p["ohne"]
    n1,w1,h1=n,w,h
    for _,z in pfade["kandidaten"]:
        if len(z)<t:
            continue
        cent,std=z[t-1]
        g,deckel=e.job(jahr,"kurz",cent,std).luecken()
        # Ersetze den erwarteten E-Beitrag, addiere die Anhebung nie doppelt.
        n1-=raus-r
        w1+=100*(r-raus*q(t))*g
        h1+=100*(raus*q(t)*max(eta["kurz"]*g,deckel)+
                 p["sv"]*sum(x*log(y/std) for x,y in intern))
    if n1<=0:
        raise ValueError("Keine Beschäftigung")
    return w1/n1-w/n,h1/n1-h/n


def varianten(jahr,plan):
    z=plan["bossler"]
    if jahr=="2022":
        return {"F":dict(skala=0.),"halb":dict(skala=.5),"transfer":{}}
    return {"F":{}, "gestaffelt":{}, "nur_sv":dict(abgang=0.), "nur_abgang":dict(umwandlung=0.),
            "tief":dict(lohn="tief"),"hoch":dict(lohn="hoch"),"bestand":dict(bestand=True),
            "gedaempft":dict(skala=z["betroffen"]),
            "mehr_abgang":dict(abgang=1+z["ohne"][1]/z["ohne"][0]),
            "weniger_abgang":dict(abgang=1-z["ohne"][1]/z["ohne"][0])}


def rechnen(roh,gruppen,alt,plan):
    dp,*_=w.eingaben()
    if roh["quelle"]!=sha256((ORT/"wechselpfade.py").read_bytes()).hexdigest():
        raise ValueError("Minijobpfade neu erzeugen")
    if alt["plan"]!=json.loads(e.PLAN.read_bytes()):
        raise ValueError("E.1 neu auswerten")
    gew=d.gewichte(dp)
    out=dict(plan=plan,regel=REGEL,ziele=alt["ziele"],freigabe=False,empirisch_t12=None)
    for jahr,namen in d.FENSTER.items():
        q=d.Verlauf(**alt["plan"]["d"][jahr])
        eta=alt["parameter"][jahr][REGEL]
        out[jahr]={}
        for profil,z in roh[jahr].items():
            beginn=process_time()
            test=gruppen[jahr][profil]["test"]
            vor=matrix(test["t12"])
            basis=alt["t12"][jahr][profil][REGEL]
            daten=z["test"]
            out[jahr][profil]=dict(n=daten["n"],matrix_alt=vor,varianten={})
            monate={t for name in namen for t in gew[name]}
            ref=basiswerte(test["studie"],jahr,q,eta,monate)
            for k,opts in varianten(jahr,plan).items():
                jobs=zieljobs(plan,jahr,opts.pop("lohn","teil_euro"),opts.pop("bestand",False))
                anteil=teilquote(plan,k=="bestand")
                p=wahrscheinlichkeiten(z["lernen"],plan,jahr,**opts)
                ergebnis=dict(p=p,schnitt=schnitt(daten,jahr,plan,p,anteil),
                              t12=t12(daten,basis,vor,jahr,q,eta,p,jobs,anteil),fenster={})
                if k=="F":
                    ergebnis["hintergrund"]=hintergrund(test["t12"],jahr,plan,q,eta,ergebnis["t12"])
                for name in namen:
                    if jahr=="2022" and k!="F" and name!="okt":
                        continue
                    a=alt["fenster"][name][profil][REGEL]["alle"]
                    v=[]
                    for t,u in gew[name].items():
                        pt = p
                        if k=="gestaffelt" and t<6:
                            pt=dict(sv=p["sv"]*t/6,ohne=p["ohne"]*t/6)
                        v.append((u,aenderung(daten,jahr,q,eta,pt,jobs,t,ref[t])))
                    lohn=a["lohn"]+sum(u*x for u,(x,_) in v)
                    zeit=a["zeit"]+sum(u*y for u,(_,y) in v)
                    ergebnis["fenster"][name]=dict(lohn=lohn,zeit=zeit,monat=lohn+zeit,vorher=a["monat"])
                out[jahr][profil]["varianten"][k]=ergebnis
            sleep(.5*(process_time()-beginn))
    out["mittel"]={}
    for jahr,namen in d.FENSTER.items():
        for name in namen:
            werte=[z["varianten"]["F"]["fenster"][name] for z in out[jahr].values()]
            out["mittel"][name]={g:mean(x[g] for x in werte) for g in werte[0]}
    out["mae"]={}
    for g in ("vorher","monat"):
        je={j:mean(abs(z["varianten"]["F"]["fenster"][n][g]-alt["ziele"][n]["monat"])
                   for n in namen for z in out[j].values()) for j,namen in d.FENSTER.items()}
        out["mae"][g]=dict(je,gesamt=mean(je.values()))
    return out


def main():
    raw=w.ROH.read_bytes()
    gruppen=ROH.read_bytes()
    referenz=(AUS/"Ergebnisse.json").read_bytes()
    alt=json.loads(referenz)
    if sha256(gruppen).hexdigest()!=alt["gruppen_sha256"]:
        raise ValueError("E.1-Pfade und Auswertung passen nicht zusammen")
    out=rechnen(json.loads(gzip.decompress(raw)),json.loads(gzip.decompress(gruppen)),alt,
                json.loads(PLAN.read_bytes()))
    out["sha256"]=dict(minijobs=sha256(raw).hexdigest(),referenz=sha256(referenz).hexdigest())
    (w.AUS/"Ergebnisse.json").write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mittel"],out["mae"])


if __name__=="__main__":
    main()
