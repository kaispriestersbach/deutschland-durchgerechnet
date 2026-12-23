"""I.1. Konkurrierende Reaktionen und Bilanz auf identischen Pfaden."""
from collections import Counter, defaultdict
from hashlib import sha256
import gzip
import json
from math import log
from statistics import mean, median
from time import process_time, sleep

from . import interaktionspfade as i, stundenneu as h
from .stundenneu import d, e, f, g

ZIEL = i.AUS/"Ergebnisse.json"
ART = ("stabil","betrieb","form","zurueck","ohne","umwandlung","abgang","teilzeit")


def gewichte(plan,gleich):
    if plan["band_cent"]!=[350,550,650,750,850]:
        raise ValueError("Lohnklassen prüfen")
    a = {name+str(j):wert for name in ("bindet","frei") for j,wert in enumerate(plan[name])}
    if len(a)!=8 or min(a.values())<=0:
        raise ValueError("IAB-Gewichte")
    a["rest"] = mean(a.values())
    return dict.fromkeys(a,1.) if gleich else a


def kalibrieren(n,plan,fp,gleich=False,voll=True,iab=False):
    """Bedingte Wahrscheinlichkeiten so skalieren, dass die Juni-Ränder erhalten bleiben."""
    w = gewichte(plan,gleich)
    z = Counter(n)
    m = sum(z[k] for k in w)
    aktiv = sum(z["aktiv_"+k] for k in w)
    skala = sum(z["aktiv_"+k]*v for k,v in w.items())
    sv = plan["mini_regulaer"][0] if iab else fp["bossler"]["regulaer"][0]
    ab = fp["bossler"]["ohne"][0]
    stunden = [int(k[8:]) for k,a in n.items() if k.startswith("stunden_") for _ in range(a)]
    if not min(m,aktiv,skala,z["aktiv_voll"],len(stunden)):
        raise ValueError("Lernzellen fehlen")
    p = {k:[v*sv*m/skala,ab*m/aktiv] for k,v in w.items()}
    p["voll"] = [plan["voll_teil"][0]*z["basis_voll"]/z["aktiv_voll"] if voll else 0.,0.]
    if any(min(a)<0 or sum(a)>1 for a in p.values()):
        raise ValueError("Konkurrierende Wahrscheinlichkeiten")
    return dict(p=p,stunden=median(stunden),n_stunden=len(stunden))


def juni(n,r):
    z = Counter(n)
    a = {}
    for typ in ("bindet","frei","alle","voll"):
        keys = [k for k in r["p"] if (k!="voll" if typ=="alle" else k.startswith(typ))]
        basis = z["basis_voll"] if typ=="voll" else sum(z[k] for k in keys)
        if basis:
            sv,ab = [sum(z["aktiv_"+k]*r["p"][k][j] for k in keys)/basis for j in (0,1)]
            a[typ] = dict(n=basis,wechsel=sv,abgang=ab)
    a["normal_teil"] = z["normal_teil"]/z["basis_voll"]
    return a


def quote(r,k,t):
    if not k:
        return 0.,0.
    a,b = r["p"][k]
    return a*min(1.,t/6),b*min(1.,t/6)


def lernen(daten,y,regeln,ep,plan,stabil):
    """Nur Stunden und Stundenlohn im April bzw. Stunden im Oktober."""
    t = 4 if y=="2015" else 1
    zeilen = []
    for profil,z in daten.items():
        neu = []
        for vor,unten,form,cent,std,k,art,n in z["lernen"]["studie"][str(t)]:
            if stabil and art!="stabil":
                continue
            if y=="2015" and not stabil:
                # Gegenprobe mit allen aktuellen Jobs im Hintergrund, wie in E.
                vor = form
            rest = 1-sum(quote(regeln[profil],k,t)) if stabil else 1.
            neu.append([vor,unten,form,cent,std,n*rest])
        q = d.Verlauf(**ep["d"][y])
        ziele = (e.faktoren(ep["ohlert"]["niedrig"]) if y=="2015" else
                 dict(alle=-h.stunden2022(plan)["okt"],kurz=-ep["bossler"]["mini"]))
        for form,ziel in ziele.items():
            a = e.kontrast({str(t):neu},{t:1.},q,y,form)
            basis = sum(a.g.values()) if y=="2015" else 1.
            zeilen.append((a,ziel*basis,basis))
    return e.anpassen(zeilen,2)


def teilziel(std,satz,r):
    # Der Teilzeitjob muss kürzer sein und oberhalb der Minijobgrenze bleiben.
    neu = min(std-1,129,max(r["stunden"],int(45000/satz)+1))
    if neu*satz<=45000:
        raise ValueError("Teilzeit nicht erreichbar")
    return neu


def optionen(z,y,t,q,eta,r,jobs,alt=False):
    """Ereignis, Anteil, Loglohn, Logstunden, Euro und Stunden relativ zum Hintergrund."""
    form,cent,std,k,art = z
    if form=="ohne":
        yield art,1.,0.,0.,0.,0.
        return
    a,b = quote(r,k,t)
    j = e.job(y,form,cent,std,alt)
    gap,deckel = j.luecken()
    zeit = max(gap*eta[form],deckel)
    w = q(t)
    euro,dh = e.Regel(w,eta[form]).effekt(j,t)
    yield art,1-a-b,w*gap,-w*zeit,euro,dh
    if b:
        yield "abgang",b,None,None,-cent/100,-std
    if a:
        satz = max(j.boden,cent/std)
        if k=="voll":
            neu = teilziel(std,satz,r)
            yield "teilzeit",a,gap,log(neu/std),(satz*neu-cent)/100,neu-std
        else:
            neu,dl = jobs
            yield "umwandlung",a,gap,dl-log(std),(satz*neu-cent)/100,neu-std


def studie(rows,y,t,q,eta,r,jobs,alt):
    # Unteres und oberes Band getrennt normieren. Beiträge sind additiv in Logpunkten.
    c = defaultdict(Counter)
    for vor,unten,form,cent,std,k,art,n in rows:
        teil = c[vor,unten]
        for weg,p,w,s,_,_ in optionen((form,cent,std,k,art),y,t,q,eta,r,jobs,alt):
            if weg=="abgang":
                continue
            teil["n"] += n*p
            teil["lohn"] += n*p*w
            teil[weg] += n*p*s
            if weg=="stabil":
                teil["bleibt"] += n*p
                teil["bleibt_lohn"] += n*p*w
    out = {}
    for name,formen in e.GRUPPEN.items():
        v = Counter()
        for unten in (True,False):
            a = Counter()
            for f0 in formen:
                a.update(c[f0,unten])
            faktor = 100 if unten else -100
            for k in ("lohn",*ART):
                v[k] += faktor*a[k]/a["n"]
            v["stabil_zeit"] += faktor*a["stabil"]/a["bleibt"]
            v["stabil_lohn"] += faktor*a["bleibt_lohn"]/a["bleibt"]
        v["zeit"] = sum(v[k] for k in ART)
        v["monat"] = v["lohn"]+v["zeit"]
        out[name] = dict(v)
    return out


def kohorte(rows,y,q,eta,r,jobs,alt):
    out = defaultdict(Counter)
    for vor,form,cent,std,k,art,n in rows:
        for weg,p,_,_,euro,dh in optionen((form,cent,std,k,art),y,13,q,eta,r,jobs,alt):
            for name in (vor,"alle"):
                a = out[name]
                a[weg,"n"] += n*p
                a[weg,"euro"] += n*p*euro
                a[weg,"stunden"] += n*p*dh
    result = {}
    for name,a in out.items():
        n = sum(a[k,"n"] for k in ART)
        anteile = {k:{x:a[k,x]/(len(g.b.STARTS) if x=="n" else n)
                      for x in ("n","euro","stunden")} for k in ART}
        result[name] = dict(anteile=anteile,**{x:sum(z[x] for z in anteile.values())
                                               for x in ("n","euro","stunden")})
    return result


def auswerten(test,y,q,gew,eta,r,jobs,alt):
    namen = list(d.FENSTER[y])+(["april"] if y=="2015" else [])
    monate = {t:studie(test["studie"][str(t)],y,t,q,eta,r,jobs,alt)
              for t in sorted({t for n in namen for t in gew[n]})}
    fenster = {}
    for n in namen:
        fenster[n] = {f0:{k:sum(u*monate[t][f0][k] for t,u in gew[n].items())
                          for k in next(iter(monate.values()))[f0]} for f0 in e.GRUPPEN}
    return dict(fenster=fenster,t12=kohorte(test["t12"],y,q,eta,r,jobs,alt))


def pruefen(v,ref):
    diff = [abs(b[k]-ref["t12"][name][k]) for name,b in v["t12"].items() for k in ("euro","stunden")]
    diff += [abs(b[k]-ref["fenster"][n][name][k]) for n,z in v["fenster"].items()
             for name,b in z.items() for k in ("lohn","zeit","monat")]
    if max(diff)>1e-8:
        raise ValueError(("Referenz abweichend",max(diff)))
    return max(diff)


def rechnen(raw,ref):
    ip,ep,fp,hp = [json.loads(p.read_bytes()) for p in (i.PLAN,e.PLAN,f.PLAN,h.PLAN)]
    if (raw["quelle"]!=sha256((g.ORT/"interaktionspfade.py").read_bytes()).hexdigest()
            or ref["sha256"]["g"]!=raw["g"] or ref["sha256"]["lernen"]!=raw["h"]
            or hp!=ref["plan"] or set(g.b.LERNEN)&set(g.b.STARTS)):
        raise ValueError("Pfade und Vergleichslauf prüfen")
    out = dict(plan=ip,ziele=ref["ziele"],freigabe=False,empirisch_t12=None,kontrolle=[])
    gew = d.gewichte(g.w.eingaben()[0])
    gew["april"] = {4:1.}
    for y,namen in d.FENSTER.items():
        daten = raw[y]
        q = d.Verlauf(**ep["d"][y])
        jobs = f.zieljobs(fp,y)
        erwartung = (sum(a*b for a,b,_ in jobs),sum(a*log(b) for a,b,_ in jobs))
        schritt = dict(eta={},regeln={},juni={},profile={},mittel={},mae={},zeitfehler={})
        out[y] = schritt
        varianten = (["G","H","I","nur_minijob","gleich","iab","kurze_kuerzung","ziel","H_wechsel",
                      "I_alt","nur_grenze"] if y=="2015" else ["G","H","I","stabil","grenze450","nur_grenze"])
        for k in varianten:
            uhr = process_time()
            regeln = {}
            for profil,z in daten.items():
                r = (kalibrieren(z["lernen"]["n"],ip,fp,gleich=k in ("G","H","gleich","I_alt"),
                                 voll=k not in ("G","H","nur_minijob","I_alt"),iab=k=="iab")
                     if y=="2015" else dict(p={}))
                if k=="kurze_kuerzung":
                    r["stunden"] = 120
                regeln[profil] = r
            schritt["regeln"][k] = regeln
            if y=="2015":
                schritt["juni"][k] = {profil:juni(z["test"]["n"],regeln[profil]) for profil,z in daten.items()}
            if k in ("G","H","H_wechsel"):
                eta = ref[y]["eta"][k[0]]["frueh"]
            elif k=="nur_grenze":
                eta = dict(schritt["eta"]["I"],kurz=0.)
            elif k in ("grenze450","I_alt"):
                eta = schritt["eta"]["I"]
            else:
                eta = lernen(daten,y,regeln,ep,hp,(y=="2015" and k!="ziel") or k=="stabil")
            schritt["eta"][k] = eta
            v = {}
            for profil,z in daten.items():
                v[profil] = auswerten(z["test"],y,q,gew,eta,regeln[profil],erwartung,k=="grenze450")
                if k in ("G","H"):
                    out["kontrolle"].append(pruefen(v[profil],ref[y]["profile"][k][profil]))
                sleep(.8*(process_time()-uhr))
                uhr = process_time()
            schritt["profile"][k] = v
            schritt["mittel"][k] = h.mittel(list(v.values()))
            schritt["mae"][k] = mean(abs(a["fenster"][n]["alle"]["monat"]-ref["ziele"][n]["monat"])
                                     for a in v.values() for n in namen)
            schritt["zeitfehler"][k] = h.fehler(v,y,ref)
            print(y,k,round(schritt["mae"][k],4),flush=True)
    out["mae"] = {k:mean(out[y]["mae"][k] for y in d.FENSTER) for k in ("G","H","I")}
    a = out["2015"]["mittel"]
    out["kreuz"] = {gruppe:{feld:sum(s*a[k]["t12"][gruppe][feld] for s,k in
                                    [(1,"I"),(-1,"I_alt"),(-1,"H_wechsel"),(1,"H")])
                             for feld in ("euro","stunden")} for gruppe in a["I"]["t12"]}
    return out


if __name__=="__main__":
    pfade,referenz = i.ROH.read_bytes(),h.ZIEL.read_bytes()
    out = rechnen(json.loads(gzip.decompress(pfade)),json.loads(referenz))
    out["sha256"] = dict(pfade=sha256(pfade).hexdigest(),referenz=sha256(referenz).hexdigest())
    ZIEL.write_text(json.dumps(out,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    print(out["mae"])
