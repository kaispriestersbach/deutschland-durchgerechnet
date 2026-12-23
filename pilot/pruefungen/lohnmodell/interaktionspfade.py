"""I.1 ergänzt G um Ausgangsstunden, Betrieb und durchgehende Beschäftigungsform."""
from collections import Counter, defaultdict
from hashlib import sha256
import gzip
import json
from pathlib import Path
from time import process_time, sleep

from . import normalpfade as g, stundenlernen as l

AUS = Path("output/forschung/interaktion")
ROH = AUS/"Pfade.json.gz"
PLAN = g.ORT/"interaktion.json"


def klasse(j):
    """IAB Tabelle 7. Grenzbindung bei unveränderten Stunden im Juni 2014."""
    if j.brutto<350*j.zeit or not g.r.unter(j):
        return "rest"
    band = sum(j.brutto>=x*j.zeit for x in (550,650,750))
    return ("bindet" if j.zeit*850>45000 else "frei")+str(band)


def art(start,folge):
    if not folge[-1]:
        return "ohne"
    if folge[-1][0].form!=start.form:
        return "form"
    if folge[-1][0].betrieb!=start.betrieb:
        return "betrieb"
    if any(not a or a[0].form!=start.form or a[0].betrieb!=start.betrieb for a in folge):
        return "zurueck"
    return "stabil"


def zusatz(basis,pfad,vor,n):
    if len(basis)!=1 or not g.r.unter(basis[0]):
        return "",0
    j = basis[0]
    if j.form=="kurz":
        k = klasse(j)
        n[k] += 1
        return k,len(g.w.teilpfad(pfad,basis,vor,int,2015))
    if j.form!="voll" or j.brutto<350*j.zeit:
        return "",0
    ziel = pfad[vor+5]
    if len(ziel)==1 and ziel[0].betrieb==j.betrieb:
        n["basis_voll"] += 1
        if ziel[0].form=="teil":
            n["normal_teil"] += 1
            if 53<=ziel[0].zeit<130:
                n["stunden_"+str(ziel[0].zeit)] += 1
    # Keine Auswahl nach dem späteren Verbleib. Der Impuls endet beim ersten Wechsel.
    for i in range(g.r.BASIS+1,len(pfad)):
        a = pfad[i]
        if len(a)!=1 or a[0].betrieb!=j.betrieb or a[0].form!="voll":
            return "voll",max(0,i-vor)
    return "voll",len(pfad)-vor


def sammeln(ps,markt,y,starts,monate,ref):
    jahr = int(y)
    achse,vor = g.z.zeitachse(jahr)
    gruppen,fest,n = defaultdict(Counter),Counter(),Counter()
    uhr = process_time()
    for seed in starts:
        umfeld = g.z.umfeld(seed,jahr)
        for i,p in enumerate(ps):
            if i%90==0:
                sleep(.9*(process_time()-uhr))
                uhr = process_time()
            start = p.vor[-1][0]
            weg = list(g.verlauf(p,seed,markt,umfeld,achse))
            basis = weg[g.r.BASIS] if jahr==2015 else p.vor[-1]
            k,bis = zusatz(basis,weg,vor,n) if jahr==2015 else ("",0)
            if bis>=6:
                n["aktiv_"+k] += 1
            def zelle(a):
                if not a:
                    return ("ohne",0,0)
                j = a[0]
                return (j.form,markt.cent(j.satz)*j.zeit+j.zulage,j.zeit)
            if g.r.unter(start) and "t12" in ref:
                fest[(start.form,*zelle(weg[vor+12]),k if bis>=13 else "",art(start,weg[:vor+13]))] += 1
            if not basis:
                continue
            for t in monate:
                ende = vor+t-1
                a = weg[ende]
                if not a:
                    continue
                if jahr==2022:
                    v = weg[t-2] if t>1 else basis
                    if not v or v[0].betrieb!=a[0].betrieb or not 1045<=markt.cent(v[0].satz)<1300:
                        continue
                    ab = t-1
                else:
                    v,ab = basis,g.r.BASIS+1
                    if v[0].brutto>1000*v[0].zeit:
                        continue
                gruppen[t][(v[0].form,g.r.unter(v[0]),*zelle(a),k if t<=bis else "",
                            art(v[0],weg[ab:ende+1]))] += 1
    def kontrolliert(c,soll):
        simple = Counter()
        for row,v in c.items():
            simple[row[:-2]] += v
        if simple!={tuple(r[:-1]):r[-1] for r in soll}:
            raise ValueError("Abweichende G-Pfade")
        return [[*row,v] for row,v in sorted(c.items())]
    return dict(n=dict(n),t12=kontrolliert(fest,ref.get("t12",[])),
                studie={str(t):kontrolliert(c,ref["studie"][str(t)]) for t,c in gruppen.items()})


def simulation():
    raw,train = g.ROH.read_bytes(),l.ROH.read_bytes()
    ref,lern = [json.loads(gzip.decompress(x)) for x in (raw,train)]
    if (sha256(raw).hexdigest()!=lern["g"] or ref["plan"]!=json.loads(g.PLAN.read_bytes())
            or ref["quelle"]!=sha256((g.ORT/"normalpfade.py").read_bytes()).hexdigest()):
        raise ValueError("G und H prüfen")
    dp, alt, daten, _ = g.w.eingaben()
    ps = g.b.aufbau(list(g.m.panel(2015,24)),daten)
    _,cent = g.z.c.abbildung(ps,alt["september_cent"])
    mat = g.matrizen(ref["plan"],"niedrig")["monat"]
    out = dict(g=lern["g"],h=sha256(train).hexdigest(),quelle=sha256(Path(__file__).read_bytes()).hexdigest())
    for y,namen in g.d.FENSTER.items():
        teil = ps if y=="2015" else g.start22(ps,cent)
        monate = sorted({t for n in namen for t in g.d.gewichte(dp)[n]} | ({6} if y=="2015" else set()))
        out[y] = {}
        for profil in g.z.c.PROFILE:
            markt = g.Markt(daten[profil],teil,mat,int if y=="2015" else cent)
            out[y][profil] = {}
            for k,seeds,vergleich in (("lernen",g.b.LERNEN,lern[y][profil]),
                                      ("test",g.b.STARTS,ref["niedrig"][y][profil]["test"])):
                out[y][profil][k] = sammeln(teil,markt,y,seeds,monate,vergleich)
                print(y,profil,k,flush=True)
            markt.angebot.cache_clear()
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    ROH.write_bytes(gzip.compress(json.dumps(simulation(),separators=(",",":")).encode(),
                                  compresslevel=3,mtime=0))
