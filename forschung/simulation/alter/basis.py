"""Jahreskohorten in Millionen, Geld in Euro 2025 oder Milliarden Euro 2025."""
import csv
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from ..migration.modell import PFADE, Test, profil, schritt, start

ORT = Path(__file__).resolve().parent
JAHRE = range(2026, 2046)


def lesen(name):
    with (ORT/(name+'.csv')).open(encoding='utf-8') as datei:
        return list(csv.DictReader(datei, delimiter=';'))


ALTER = {(int(r['v']), int(r['jahr'])): tuple(int(r[str(i)])/1e6 for i in range(101))
         for r in lesen('alter')}
RV = {int(r['jahr']): {k: float(v) for k, v in r.items()} for r in lesen('rv')}
REGELN = {r['partei']: r for r in lesen('regeln')}


@dataclass(frozen=True)
class Probe:
    variante: int = 2
    migration: bool = True
    kreis: float = 1.
    beamte: bool = True
    nur_einstellungen: bool = False
    pflegebasis: float = 1.
    frueh: float = .6
    risiko: float = 1.
    platzwachstum: float = .01  # jährliche Steigerung der verfügbaren Heimplätze
    pflege_lohn: float = 0.
    niveau: float = 0.
    rendite: float = .02
    mindest: bool = True
    praevention: bool = False
    entlastung: bool = True
    fonds: bool = True
    anhebung: bool = True
    auslauf: bool = False
    arbeit: float = 1.
    ueberleitung: bool = True
    steueranteil: float = .60
    wanderung_bis: int = 2045


@lru_cache(None)
def wanderung(name, auslauf=False, *, bis=2045):
    """Fortsetzung der Episoden aus #103. Nur Differenzen gehen in den Altersaufbau ein."""
    if auslauf:  # bisherige Vierjahresprobe
        bis = 2029
    p, t, b = PFADE[name], Test(), start()
    pfad = {}
    for j in JAHRE:
        if j > bis:
            p = PFADE["referenz"]
        b, _, _ = schritt(b, p, j, t, {})
        alter = [0.]*101
        arbeit = lohn = 0.
        jobs, loehne = [0.]*101, [0.]*101
        for (g, s), n in b.items():
            n /= 1e6
            dauer = j-(g.eintritt or 2025)
            erw, kind = n*(1-g.kinder), n*g.kinder
            alter[8+dauer] += kind
            chance, hoch = profil(g, s, j, p, t)
            for a, q in ((22, .25), (32, .5), (42, .25)):
                alter[a+dauer] += erw*q
                jobs[a+dauer] += erw*chance*q
                loehne[a+dauer] += erw*chance*(26+19*hoch)*q
            arbeit += erw*chance
            lohn += erw*chance*(26+19*hoch)
            if 8+dauer >= 20:
                jobs[8+dauer] += kind*.6
                loehne[8+dauer] += kind*.6*30
                arbeit += kind*.6
                lohn += kind*.6*30
        pfad[j] = alter, arbeit, lohn, jobs, loehne
    return pfad


def besetzung(a):
    if a < 20 or a > 66:
        return 0
    return .55 if a < 25 else .72 if a < 60 else .53 if a < 65 else .19


def erwerb(pop):
    return sum(n*besetzung(a) for a, n in enumerate(pop))


def rentenbestand(pop):
    return sum(pop[67:])+.65*sum(pop[65:67])+.18*sum(pop[60:65])


def kohorten(name, j, t):
    pop = ALTER[t.variante, j]
    if j > 2045:
        mengen, jobs, loehne = differenz(name, j, t)
        return tuple(x+y for x, y in zip(pop, mengen)), sum(jobs), sum(loehne)
    alt, jobs, lohn, _, _ = wanderung('referenz')[j]
    neu, stellen, brutto, _, _ = wanderung(name if t.migration else 'referenz', t.auslauf, bis=t.wanderung_bis)[j]
    return (tuple(x+y-z for x, y, z in zip(pop, neu, alt)), stellen-jobs, brutto-lohn)


@lru_cache(None)
def referenz(j):
    """B 2.4–6, B 3.3 und B 3.5. Nach 2040 eigener Abschluss der Umlage."""
    deflator = 1.02**(j-2025)
    if j <= 2040:
        z = RV[j]
        r = {k: v/deflator for k, v in z.items()
             if k not in ('jahr', 'niveau', 'satz', 'aequivalent', 'rentner')}
        r.update(satz=z['satz']/100, niveau=z['niveau'], aequivalent=z['aequivalent']/1000,
                 reserve=(z['einnahmen']-z['ausgaben'])/deflator)
        return r
    b = referenz(2040)
    wachstum = (1.03/1.02)**(j-2040)
    jung = erwerb(ALTER[2, j])/erwerb(ALTER[2, 2040])
    alt = rentenbestand(ALTER[2, j])/rentenbestand(ALTER[2, 2040])
    r = dict(b, reserve=0., aequivalent=b['aequivalent']*jung)
    for k in ('lohn', 'bbg', 'standard', 'sonst'):
        r[k] *= wachstum
    for k in ('renten', 'kv', 'halt', 'muetter'):
        r[k] *= wachstum*alt
    r['beitraege'] *= jung*wachstum
    r['ausgaben'] = r['renten']+r['kv']+(b['ausgaben']-b['renten']-b['kv'])*wachstum
    r['einnahmen'] = r['ausgaben']
    r['zuschuss'] = r['ausgaben']-sum(r[k] for k in ('beitraege', 'sonst', 'halt', 'muetter'))
    return r


# Lebende je 100.000 Geburten. Bis 110 mit der letzten beobachteten Abnahme.
LEBEN = [(float(r['maennlich'])+float(r['weiblich']))/2 for r in lesen('sterbetafel')]
for _ in range(10):
    LEBEN.append(LEBEN[-1]**2/LEBEN[-2])


@lru_cache(None)
def differenz(name, j, t):
    """Ab 2046 nur den bis 2045 entstandenen Unterschied altern lassen."""
    jahr = min(2045, j)
    neu = wanderung(name if t.migration else 'referenz', t.auslauf, bis=t.wanderung_bis)[jahr]
    alt = wanderung('referenz')[jahr]
    personen, jobs, lohn = [0.]*101, [0.]*101, [0.]*101
    for a in range(63):
        b = a+j-jahr
        s = LEBEN[b]/LEBEN[a]
        personen[b] = (neu[0][a]-alt[0][a])*s
        if a < 20 <= b:
            jobs[b] = personen[b]*.6
            lohn[b] = jobs[b]*30
        elif b < 67:
            jobs[b] = (neu[3][a]-alt[3][a])*s
            lohn[b] = (neu[4][a]-alt[4][a])*s
    return personen, jobs, lohn
