"""K.1. Jahresübergänge und gemeinsame Verteilung von Betriebs- und Lohnwechsel."""
from collections import defaultdict
from statistics import mean, NormalDist

from . import teilzeitpfade as j
from .teilzeitpfade import g, REG

PLAN = g.ORT/"lohnwechsel.json"


def anteile(ps):
    def unten(f):
        return mean(g.r.unter(p.vor[-1][0]) for p in ps if p.vor[-1][0].form==f)
    return [unten(f) for f in g.FORMEN[:3]]


def baender(plan,ref,w,iab=True):
    """Je Form das gemeinsame Jahresziel erhalten. Restzellen monatlich gemeinsam."""
    ziel = ref["jahr"]
    ext = ref["ext"]
    # Bonin 4.7 ist ein Probit-Index. Gleicher Abstand auf der latenten Skala.
    ab = []
    norm = NormalDist()
    for a,u in enumerate(w):
        lo,hi = -9.,9.
        for _ in range(50):
            x = (lo+hi)/2
            unten = norm.cdf(x-plan["verbleib"]["probit"])
            if u*unten+(1-u)*norm.cdf(x)<ziel[a][3]:
                lo = x
            else:
                hi = x
        ab.append(unten)
    m = [[r[:] for r in ref["monat"]] for _ in range(2)]
    for _ in range(200):
        tief,nah = [g.b.potenz(b,12) for b in m]
        intern = j.intern_jahr(m[0],ext)[0]
        fehler = []
        for a,u in enumerate(w):
            for b in range(4):
                if a==b:
                    continue
                rest = ziel[a][b]-u*tief[a][b]-(1-u)*nah[a][b]
                if b==3:
                    d = ab[a]-tief[a][b]
                elif iab and (a,b)==(0,1):
                    d = plan["iab"]["voll_teil"]-intern[1]/sum(intern)
                elif iab and a==2 and b<2:
                    d = plan["iab"]["mini_regulaer"]*ziel[2][b]/sum(ziel[2][:2])-tief[2][b]
                else:
                    d = rest
                # Gemeinsamer Schritt, wo kein zusätzlicher Messpunkt vorliegt.
                fehler.extend((abs(rest),abs(d)))
                for mat,delta in zip(m,(d,(rest-u*d)/(1-u))):
                    mat[a][b] += delta/12
                    mat[a][a] -= delta/12
        if max(fehler)<1e-11:
            break
    if max(fehler)>1e-9 or any(min(r)<0 or abs(sum(r)-1)>1e-9 for mat in m for r in mat):
        raise ValueError(("Unvereinbare Jahresziele",m,max(fehler)))
    return {k:dict(monat=b,jahr=g.b.potenz(b,12),intern=j.intern_jahr(b,ext))
            for k,b in zip(("unten","nah"),m)}


def verteilung(cdf,q,r):
    """Mischung aus unabhängigen Losen und Auswahl aus dem obersten q-Anteil."""
    extern = [(1-r)*p+r*max(0.,(p-1+q)/q) for p in cdf]
    intern = [(p-q*e)/(1-q) for p,e in zip(cdf,extern)]
    return intern,extern


def wahrscheinlichkeiten(cdf):
    return [b-a for a,b in zip([0.]+cdf,cdf+[1.])]


def erwartung(ps,markt,baender,ext,tarif):
    """Erwartete Jahresänderung bei durchgehend regulärer Beschäftigung.

    Drei Summen je Zustand genügen. Beim neuen Angebot ist der Zielwert unabhängig
    vom individuellen Startlohn innerhalb der Klasse. Der Tarif greift erst am Ende.
    """
    s = defaultdict(lambda:[0.,0.,0.])
    for p in ps:
        h = p.vor[-1][0]
        if h.form in REG:
            band = "unten" if g.r.unter(h) else "nah"
            z = s[band,h.form,markt.basis.klasse(h),False,h.tarif if tarif else 0]
            z[0] += 1
            z[1] += 1/markt.cent(h.satz)
            z[2] += markt.cent(max(h.satz,h.tarif if tarif else 0))/markt.cent(h.satz)
    mittel = {(f,l,t):mean(markt.cent(max(markt.angebot(l,f,u)[0],t)) for u in range(828))
              for t in {k[-1] for k in s} for f in REG for l in range(1,len(markt.lohn))}
    def rechnen(r):
        stand = s
        kanten = {}
        for _ in range(12):
            neu = defaultdict(lambda:[0.,0.,0.])
            for key,(n,inv,rel) in stand.items():
                if key not in kanten:
                    band,a,alt,schon,t = key
                    kanten[key] = []
                    for b,p in zip(REG,baender[band]["monat"][REG.index(a)]):
                        q = ext[a][b]
                        for fremd,cdf in enumerate(verteilung(markt.lohn[alt],q,r)):
                            sockel = 0 if fremd else t
                            for l,v in enumerate(wahrscheinlichkeiten(cdf),1):
                                rate = p*(q if fremd else 1-q)*v
                                bleibt = .988 if not fremd and a==b and l==alt else 0.
                                ziel = band,b,l,bool(schon or fremd),sockel
                                kanten[key].append((ziel,rate,bleibt,(1-bleibt)*mittel[b,l,sockel]))
                for ziel,rate,bleibt,angebot in kanten[key]:
                    z = neu[ziel]
                    z[0] += rate*n
                    z[1] += rate*inv
                    z[2] += rate*(bleibt*rel+angebot*inv)
            stand = neu
        def wachstum(fremd):
            v = [z for k,z in stand.items() if k[3]==fremd]
            return 100*(sum(z[2] for z in v)/sum(z[0] for z in v)-1)
        a,b = wachstum(False),wachstum(True)
        return dict(r=r,verbleib=a,wechsel=b,abstand=b-a)
    return rechnen


def anpassen(rechnen,ziel):
    lo,hi = 0.,1.
    for _ in range(27):
        v = rechnen((lo+hi)/2)
        if v["abstand"]<ziel:
            lo = v["r"]
        else:
            hi = v["r"]
    if abs(v["abstand"]-ziel)>1e-5:
        raise ValueError(("Lohnziel nicht erreichbar",ziel,v))
    return v
