"""Ergänzung zu E.1. Verlauf der einzelnen Minijobs, Stichproben ohne Mehrfachjobs."""
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
from time import process_time, sleep

from . import stundenpfade as s

AUS = Path("output/forschung/wechsel")
ROH = AUS/"Minijobs.json.gz"
BINDUNG = {
    "arbeitszeit.py":"052b26506fcac4eeef84764fc94078c449548c95c19ee7b3e179883fb198ea5d",
    "arbeitszeit.json":"3f859a9ea201b5011a771109add6325f6c634c00efb8f7fd2db63c64ef96099c",
    "stundenpfade.py":"149e956b157afc6b486a643f45cbb25b14f6bb7a598eb1f130d4c38c3a224c39"
}


def eingaben():
    for datei, soll in BINDUNG.items():
        if sha256((s.ORT/datei).read_bytes()).hexdigest() != soll:
            raise ValueError("Stand E geändert: "+datei)
    return s.eingaben()


def mini(jobs):
    return len(jobs)==1 and jobs[0].form=="kurz"


def teilpfad(pfad, basis, vorlauf, cent, jahr):
    """Der Zusatz endet beim nächsten Wechsel oder zweiten Job im Hintergrundpfad."""
    j = basis[0]
    grenze = 850 if jahr==2015 else 1200
    start = pfad[vorlauf-1]
    if not mini(start) or start[0].betrieb!=j.betrieb or cent(start[0].satz)>=grenze:
        return []
    out = []
    for jobs in pfad[vorlauf:]:
        if not mini(jobs) or jobs[0].betrieb!=j.betrieb:
            break
        h = jobs[0]
        if not out and cent(h.satz)>=grenze:
            break
        out.append([cent(h.satz)*h.zeit+h.zulage,h.zeit])
    return out


def simulieren(ps,markt,jahr,starts,cent,lernen):
    monate, vorlauf = s.z.zeitachse(jahr)
    ende = 6 if jahr==2015 else 3
    anzahl = Counter()
    ziele = Counter()
    kandidaten = []
    for seed in starts:
        umfeld = s.z.umfeld(seed,jahr)
        for i,p in enumerate(ps):
            if i%100==0:
                if i:
                    sleep(.65*(process_time()-uhr))
                uhr = process_time()
            h = p.vor[-1]
            if jahr==2022 and not mini(h):
                continue
            weg = s.m.verlauf(p,seed,s.m.OHNE,umfeld,monate=monate,markt=markt)
            pfad = []
            if jahr==2015:
                pfad = [next(weg) for _ in range(s.r.BASIS+1)]
                basis = pfad[-1]
            else:
                basis = h
            if not mini(basis):
                continue
            band = "unten" if s.r.unter(basis[0]) else "oben"
            anzahl[band] += 1
            bis = ende if lernen or band=="oben" else (19 if jahr==2015 else 13)
            pfad.extend(next(weg) for _ in range(vorlauf+bis-len(pfad)))
            ziel = pfad[vorlauf+ende-1]
            ziele[band,ziel[0].form if ziel else "ohne"] += 1
            if band=="unten":
                z = teilpfad(pfad,basis,vorlauf,cent,jahr)
                if z:
                    kandidaten.append([h[0].form if s.r.unter(h[0]) else None,z])
    return dict(n=dict(anzahl), ziel={k:{f:ziele[k,f] for f in ("kurz","teil","voll","ohne")}
                                      for k in anzahl}, kandidaten=kandidaten)


def simulation():
    _,alt,daten,_=eingaben()
    ps=s.b.aufbau(list(s.m.panel(2015,24)),daten)
    _,cent=s.z.c.abbildung(ps,alt["september_cent"])
    out=dict(quelle=sha256(Path(__file__).read_bytes()).hexdigest(),
             spalten=["Form der festen Ausgangsgruppe oder null","Monatsfolge ab Eingriff in Cent und Stunden"])
    for jahr in (2015,2022):
        teil=ps if jahr==2015 else s.start22(ps,cent)
        out[str(jahr)]={}
        for profil in s.z.c.PROFILE:
            markt=s.b.Markt(daten[profil],teil)
            out[str(jahr)][profil]={k:simulieren(teil,markt,jahr,starts,int if jahr==2015 else cent,k=="lernen")
                                   for k,starts in (("lernen",s.b.LERNEN),("test",s.b.STARTS))}
            print(jahr,profil,flush=True)
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    ROH.write_bytes(gzip.compress(json.dumps(simulation(),separators=(",",":")).encode(),mtime=0))
