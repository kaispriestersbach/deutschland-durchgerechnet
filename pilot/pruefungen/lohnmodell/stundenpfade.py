"""Reaktion E. Gleiche Pfade wie D, mit Ausgangsform und Form im jeweiligen Monat."""
from collections import Counter, defaultdict
from hashlib import sha256
import gzip
import json
from pathlib import Path

from . import zeitpfade as z, tempo as d
from .pfade import angebot, start22, b, m, r

ORT = Path(__file__).parent
AUS = Path("output/forschung/arbeitszeit")
ROH = AUS/"Gruppen.json.gz"
D_DATEIEN = {
    "tempo.json": "85867a197880de5d0b18a9020008596b418a96c5542ce2d4b4619d97f30c34b4",
    "tempo.py": "d3f2574ea1d161dfd4664aa2a7bbf63d873f3f2d44139ef4ccf50d0bbf05c78b",
    "zeitpfade.py": "b0a74838875264e2d7b14f060da45a3448399915771a37284201accbf12f1971"
}


def eingaben():
    for name, wert in D_DATEIEN.items():
        if sha256((ORT/name).read_bytes()).hexdigest() != wert:
            raise ValueError("Referenz D.1 geändert: "+name)
    return z.eingaben()


def lauf(ps, markt, jahr, starts, cent, kalender, test):
    monate, vorlauf = z.zeitachse(jahr)
    boden, grenze = (850, 45000) if jahr == 2015 else (1200, 52000)
    fenster = defaultdict(Counter)
    gruppe = Counter()
    for start in starts:
        umfeld = z.umfeld(start, jahr)
        for p in ps:
            h = p.vor[-1][0]
            ziel = r.unter(h)
            ende = max(kalender)
            if test and ziel:
                ende = max(ende, 13)
            pfad = list(m.verlauf(p, start, m.OHNE, umfeld, monate=monate[:vorlauf+ende], markt=markt))
            basis = pfad[r.BASIS] if jahr == 2015 else (h,)
            if test and ziel:
                jobs = pfad[vorlauf+12]
                j = angebot(jobs, cent, boden, grenze)
                nach = (jobs[0].form, j.brutto, j.stunden) if j else ("ohne", 0, 0)
                gruppe[(h.form, *nach)] += 1
            for t in kalender:
                jobs = pfad[vorlauf+t-1]
                if not jobs:
                    continue
                if jahr == 2022:
                    vor = pfad[t-2] if t > 1 else basis
                    if not vor or vor[0].betrieb != jobs[0].betrieb or not 1045 <= cent(vor[0].satz) < 1300:
                        continue
                else:
                    vor = basis
                    if not vor or vor[0].brutto > 1000*vor[0].zeit:
                        continue
                j = angebot(jobs, cent, boden, grenze)
                key = (vor[0].form, r.unter(vor[0]), jobs[0].form, j.brutto, j.stunden)
                fenster[t][key] += 1
    if test and sum(gruppe.values()) != 720*len(starts):
        raise ValueError("Nenner")
    def zeilen(c):
        return [[*k,n] for k,n in sorted(c.items())]
    return dict(studie={str(t):zeilen(c) for t,c in fenster.items()}, t12=zeilen(gruppe))


def simulation():
    plan, alt, daten, _ = eingaben()
    ps = b.aufbau(list(m.panel(2015, 24)), daten)
    _, cent = z.c.abbildung(ps, alt["september_cent"])
    out = dict(referenz=D_DATEIEN, quelle=sha256(Path(__file__).read_bytes()).hexdigest(),
               studie=["Form vorher","unter Grenze","Form jetzt","Cent","Stunden","Anzahl"],
               t12=["Form zu Beginn","Form jetzt","Cent","Stunden","Anzahl"])
    for jahr in (2015, 2022):
        teil = ps if jahr == 2015 else start22(ps, cent)
        kalender = sorted({t for k in d.FENSTER[str(jahr)] for t in d.gewichte(plan)[k]})
        out[str(jahr)] = {}
        for profil in z.c.PROFILE:
            markt = b.Markt(daten[profil], teil)
            out[str(jahr)][profil] = {
                k: lauf(teil, markt, jahr, starts, int if jahr == 2015 else cent, kalender, k=="test")
                for k, starts in (("lernen", b.LERNEN), ("test", b.STARTS))}
            print(jahr, profil, flush=True)
    return out


if __name__ == "__main__":
    AUS.mkdir(parents=True, exist_ok=True)
    ROH.write_bytes(gzip.compress(json.dumps(simulation(), separators=(",",":")).encode(), mtime=0))
