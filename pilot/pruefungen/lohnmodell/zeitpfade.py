"""Neuberechnung der beiden Reformen. Monatsweise Wirkungen bei voller Anhebung."""
from collections import defaultdict
from hashlib import sha256
import json
from math import expm1
from pathlib import Path
from random import Random

from . import vergleich as c
from .pfade import angebot, eintragen, start22, b, m, r, t
from .regel import Regel, Kontrast, antwort

AUSGABE = Path("output/forschung/tempo")
ORT = Path(__file__).resolve().parent


def eingaben():
    plan = json.loads((ORT/"tempo.json").read_bytes())
    for name, soll in plan["sha256"].items():
        if sha256((ORT/name).read_bytes()).hexdigest() != soll:
            raise ValueError("Stand C geändert: "+name)
    alt = t.l.lesen(ORT/"plan.json", c.PLAN)
    if sha256(Path(t.__file__).read_bytes()).hexdigest() != alt["transfer_sha256"]:
        raise ValueError("Stand B geändert")
    _, daten, paar = t.eingaben()
    return plan, alt, daten, paar


def zeitachse(jahr):
    if jahr == 2022:
        return t.MONATE, 2
    if jahr != 2015:
        raise ValueError("Reformjahr")
    return r.MONATE+("2016-07", "2016-08"), r.MONATE.index(m.T)


def umfeld(start, jahr):
    if jahr == 2022:
        return m.schocks(start, 24)
    u = r.umgebung(start, 24)
    rng = Random(f"zeitprofil/{start}")
    for region in range(24):
        for monat in ("2016-07", "2016-08"):
            u[region, monat] = rng.choice((-3, 0, 0, 3))
    return u


def lauf(ps, markt, jahr, starts, cent, paar, regel):
    monate, vorlauf = zeitachse(jahr)
    boden, grenze = (850, 45000) if jahr == 2015 else (1200, 52000)
    fenster = defaultdict(Kontrast)
    # Zweite Messung bei gleichem Betrieb von Verdienst- zu Interviewmonat.
    versatz = defaultdict(Kontrast)
    reihen = []
    for start in starts:
        u = umfeld(start, jahr)
        euro = [[0., 0., 0., 0] for _ in monate[vorlauf:]]
        n = 0
        for p in ps:
            h = p.vor[-1][0]
            ziel = r.unter(h)
            n += ziel
            zeitraum = monate[:5] if jahr == 2022 and not ziel else monate
            pfad = list(m.verlauf(p, start, m.OHNE, u, monate=zeitraum, markt=markt))
            basis = pfad[r.BASIS] if jahr == 2015 else (h,)
            alt = paar[int(basis[0].form == "kurz")] if basis and r.unter(basis[0]) else (0., 0.)
            for i, jobs in enumerate(pfad[vorlauf:]):
                if not jobs:
                    continue
                j = angebot(jobs, cent, boden, grenze)
                if ziel:
                    geld, zeit = regel.effekt(j, i+1)
                    euro[i][0] += geld
                    euro[i][1] += zeit
                    euro[i][2] += j.brutto*expm1(sum(alt))/100
                    euro[i][3] += 1
                if jahr == 2022:
                    if i >= 3:
                        continue
                    vor = pfad[i-1] if i else basis
                    if not vor or vor[0].betrieb != jobs[0].betrieb or not 1045 <= cent(vor[0].satz) < 1300:
                        continue
                else:
                    vor = basis
                    if not vor or vor[0].brutto > 1000*vor[0].zeit:
                        continue
                    if i+vorlauf+1 < len(pfad):
                        folge = pfad[i+vorlauf+1]
                        if folge and folge[0].betrieb == jobs[0].betrieb:
                            eintragen(versatz, f"{i+1}_geld", vor[0], j)
                            eintragen(versatz, f"{i+1}_zeit", vor[0], angebot(folge, cent, boden, grenze))
                eintragen(fenster, str(i+1), vor[0], j, True)
        if n != 720:
            raise ValueError("Ausgangskohorte")
        reihen.append(dict(start=start, monat=[[x/n for x in z] for z in euro]))
    def kompakt(z):
        return {k: dict(n=v.n, voll=antwort(v.komponenten(), regel, 1), B=v.vorher(paar))
                for k, v in z.items()}
    return dict(studie=kompakt(fenster), versatz=kompakt(versatz), kohorte=reihen)


def speichern(name, obj):
    AUSGABE.mkdir(parents=True, exist_ok=True)
    (AUSGABE/name).write_text(json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2)+"\n",
                             encoding="utf-8")


def simulation():
    plan, alt, daten, paar = eingaben()
    ps = b.aufbau(list(m.panel(2015, 24)), daten)
    _, cent = c.abbildung(ps, alt["september_cent"])
    out = dict(plan=plan, spalten=["Euro bei q=1", "Stunden bei q=1", "Euro B", "Anteil beschäftigt"])
    for jahr in (2015, 2022):
        teil = ps if jahr == 2015 else start22(ps, cent)
        out[str(jahr)] = {}
        for profil in c.PROFILE:
            markt = b.Markt(daten[profil], teil)
            out[str(jahr)][profil] = {key: lauf(teil, markt, jahr, starts, int if jahr==2015 else cent,
                                                  paar, Regel(1., plan["c_eta"]))
                                      for key, starts in (("lernen", b.LERNEN), ("test", b.STARTS))}
            print(jahr, profil, flush=True)
    return out


if __name__ == "__main__":
    speichern("Pfade.json", simulation())
