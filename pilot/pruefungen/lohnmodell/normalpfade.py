"""G.1. Beschäftigungsform zuerst, Lohnklasse bedingt auf einen Zieljob."""
from bisect import bisect_right
from collections import Counter, defaultdict
from functools import lru_cache
import gzip
from hashlib import sha256
from itertools import accumulate
import json
from pathlib import Path
from random import Random
from time import process_time, sleep

from . import wechselpfade as w
from .stundenpfade import b, m, r, z, d, start22, ORT

PLAN = ORT / "normal.json"
AUS = Path("output/forschung/wechselbasis")
ROH = AUS / "Pfade.json.gz"
FORMEN = ("voll", "teil", "kurz", "ohne")


def matrizen(plan, variante):
    """SOEP-Fälle, jährliche Anteile und nichtnegative Monatsmatrix."""
    if variante not in plan["varianten"] or plan["folge"][:3] != list(FORMEN[:3]):
        raise ValueError("Unbekannte Tabelle oder Reihenfolge")
    alle, tief = plan["t15"], plan["t21"]
    if (len(alle) != 8 or len(tief) != 3 or sum(map(sum, alle)) != 20861
            or sum(map(sum, tief)) != 3756 or any(len(row) != 8 or min(row)<0 for row in alle+tief)):
        raise ValueError("SOEP-Fallzahlen")
    rows = (tief if variante == "niedrig" else alle[:3]) + [list(map(sum, zip(*alle[3:])))]
    n = [row[:3] + [sum(row[3:])] for row in rows]
    jahr = [[a/sum(row) for a in row] for row in n]
    monat = b.monatlich([[100*x for x in row] for row in jahr], 12)
    if max(abs(x-y) for a,c in zip(b.potenz(monat,12), jahr) for x,y in zip(a,c)) > 1e-8:
        raise ValueError("Jahresquoten nicht reproduziert")
    return dict(n=n, jahr=jahr, monat=monat, zwei=b.potenz(monat,24))


def bedingt(matrix):
    """Nullspalte entfernen, Abgänge sind schon in den Formwechseln enthalten."""
    return [[a/sum(row[1:]) for a in row[1:]] for row in matrix]


class Markt:
    def __init__(self, lohn, personen, monat, cent):
        self.basis = b.Markt(lohn, personen)
        self.form = {f:list(accumulate(row))[:-1] for f,row in zip(FORMEN,monat)}
        self.lohn = [list(accumulate(row))[:-1] for row in bedingt(self.basis.matrix)]
        self.cent = cent
        self.pool = defaultdict(list)
        for p in personen:
            j = p.vor[-1][0]
            self.pool[self.basis.klasse(j),j.form].append((j.satz,j.zeit))
            self.pool[0,j.form].append((j.satz,j.zeit))

    @lru_cache(maxsize=24000)
    def angebot(self, klasse, form, los):
        u = (los+.5)/828
        pool = self.pool.get((klasse,form))
        if pool and not (klasse==2 and self.basis.grenzen[1]==1050 and u>=.75):
            if klasse==2 and self.basis.grenzen[1]==1050:
                u /= .75
            satz, std = pool[int(u*len(pool))]
        else:
            # Nur die Lohnhöhe aus der alten Regel übernehmen, nie automatisch 160 Stunden.
            _, satz, _ = self.basis.angebot(klasse,tuple(m.FORMEN)[los%3],775+los//3)
            breit = self.pool[0,form]
            std = breit[(los*317 % 828)*len(breit)//828][1]
        deckel = 45000//self.cent(satz)
        return satz, min(std,deckel) if form=="kurz" else max(std,deckel+1)


def verlauf(person, seed, markt, umfeld, monate):
    """Gleicher Strom für Arbeitgeber, Nebenjob, Angebotslose und Schocks wie in F."""
    rng = Random(f"person/{seed}/{person.id}")
    status = Random(f"form/{seed}/{person.id}")
    h,*neben = person.vor[-1]
    for _ in range(1+len(neben)):
        rng.randrange(100)
    for monat in monate:
        ab, ein, betrieb, neu, zweit, ende = (rng.randrange(10000) for _ in range(6))
        losform = rng.randrange(3)
        angebot = rng.randrange(775,1051)
        rng.randrange(4)
        zeit = rng.randint(-3,3)
        rng.randrange(100)
        rng.randrange(100)
        vorher = h.form if h else "ohne"
        form = FORMEN[bisect_right(markt.form[vorher], status.random())]
        if form=="ohne":
            h,neben = None,[]
            yield ()
            continue
        alt = markt.basis.klasse(h)
        klasse = 1+bisect_right(markt.lohn[alt], ((ab if h else ein)+.5)/10000)
        extern = not h or betrieb < 180
        if extern or vorher != form or klasse != alt or neu < 120:
            satz,std = markt.angebot(klasse,form,(angebot-775)*3+losform)
            h = (m.Job("H"+monat,person.id+monat,form,satz,std) if extern else
                 m.replace(h,form=form,satz=satz,zeit=std))
        if vorher!="ohne":
            if neben and ende<700:
                neben = []
            elif not neben and zweit<140:
                neben = [m.Job("N"+monat,person.id+"N"+monat,"kurz",angebot,12)]
        satz = max(h.satz,h.tarif) if monat>=m.T else h.satz
        yield (m.replace(h,satz=satz,zeit=h.zeit+zeit+umfeld[person.region,monat]),*neben)


def sammeln(ps, markt, jahr, starts, kalender, lernen):
    mon, vor = z.zeitachse(jahr)
    ende = 6 if jahr==2015 else 3
    cent = markt.cent
    fenster, gruppe = defaultdict(Counter), Counter()
    n, ziel, kandidaten = Counter(), Counter(), []
    kontrolle = {t:Counter() for t in (12,24) if t<=len(mon) and not lernen}
    uhr = process_time()
    for seed in starts:
        umfeld = z.umfeld(seed,jahr)
        for i,p in enumerate(ps):
            if i%140==0:
                sleep(.55*(process_time()-uhr))
                uhr = process_time()
            h = p.vor[-1][0]
            unten = r.unter(h)
            pfad = list(verlauf(p,seed,markt,umfeld,mon[:vor+ende] if lernen else mon))
            basis = pfad[r.BASIS] if jahr==2015 else p.vor[-1]
            for t,c in kontrolle.items():
                a = pfad[t-1]
                c[h.form,a[0].form if a else "ohne"] += 1
            if unten and not lernen:
                a = pfad[vor+12]
                f = a[0] if a else None
                nach = (f.form,cent(f.satz)*f.zeit+f.zulage,f.zeit) if f else ("ohne",0,0)
                gruppe[(h.form,*nach)] += 1
            if not basis:
                continue
            if w.mini(basis):
                band = "unten" if r.unter(basis[0]) else "oben"
                n[band] += 1
                a = pfad[vor+ende-1]
                ziel[band,a[0].form if a else "ohne"] += 1
                if band=="unten":
                    folge = w.teilpfad(pfad,basis,vor,cent,jahr)
                    if folge:
                        kandidaten.append([h.form if unten else None,folge])
            if lernen:
                continue
            for t in kalender:
                a = pfad[vor+t-1]
                if not a:
                    continue
                j = a[0]
                if jahr==2022:
                    v = pfad[t-2] if t>1 else basis
                    if not v or v[0].betrieb!=j.betrieb or not 1045<=cent(v[0].satz)<1300:
                        continue
                else:
                    v = basis
                    if v[0].brutto>1000*v[0].zeit:
                        continue
                fenster[t][v[0].form,r.unter(v[0]),j.form,cent(j.satz)*j.zeit+j.zulage,j.zeit] += 1
    def zeilen(c):
        return [[*k,anz] for k,anz in sorted(c.items())]
    return dict(n=dict(n),ziel={k:{f:ziel[k,f] for f in FORMEN} for k in n},kandidaten=kandidaten,
                studie={str(t):zeilen(c) for t,c in fenster.items()},t12=zeilen(gruppe),
                kontrolle={str(t):{f:[c[f,g] for g in FORMEN] for f in FORMEN[:3]}
                           for t,c in kontrolle.items()})


def simulation():
    plan = json.loads(PLAN.read_bytes())
    dp, alt, daten, _ = w.eingaben()
    ps = b.aufbau(list(m.panel(2015,24)),daten)
    _,cent = z.c.abbildung(ps,alt["september_cent"])
    out = dict(plan=plan, quelle=sha256(Path(__file__).read_bytes()).hexdigest())
    for name in plan["varianten"]:
        mat = matrizen(plan,name)
        out[name] = dict(matrizen=mat)
        for y,namen in d.FENSTER.items():
            jahr = int(y)
            teil = ps if jahr==2015 else start22(ps,cent)
            kalender = sorted({t for k in namen for t in d.gewichte(dp)[k]})
            out[name][y] = {}
            for profil in z.c.PROFILE:
                markt = Markt(daten[profil],teil,mat["monat"],int if jahr==2015 else cent)
                out[name][y][profil] = {k:sammeln(teil,markt,jahr,seeds,kalender,k=="lernen")
                                        for k,seeds in (("lernen",b.LERNEN),("test",b.STARTS))}
                markt.angebot.cache_clear()
                print(name,y,profil,flush=True)
    return out


if __name__=="__main__":
    AUS.mkdir(parents=True,exist_ok=True)
    ROH.write_bytes(gzip.compress(json.dumps(simulation(),separators=(",",":")).encode(),
                                  compresslevel=4,mtime=0))
