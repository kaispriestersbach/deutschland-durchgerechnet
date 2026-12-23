"""Steuerklassen 2022 und gemeinsame Verteilung vor der ersten Parteirechnung."""
from collections import defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from math import fsum, sqrt
from statistics import NormalDist

from ..bestand import FAMILIEN, normieren, reihe
from ..bezug.familien import (GRUND, RAND, TIEFE, TYPZIELE, VOLUMEN, antragsmodell,
                              merkmale, population)
from ..bezug.gewichte import kalibrieren
from ..regeln import fordere
from ..vergleich import referenzzeilen
from .steuerfall import (INDEX, UNTEN, basis, ertrag, kapital, mit_kapital, obere, pareto, quelle)

PHF23 = quelle("phf2023")
MASSE = fsum(FAMILIEN.values())
P = (.2, .2, .2, .2, .1, .1)
VORGABEN = {**GRUND, **TYPZIELE, **RAND, **TIEFE, **VOLUMEN}
OHNE_TIEFE = [k for k in VORGABEN if k not in TIEFE]


@dataclass(frozen=True)
class Punkt:
    gruppe: int
    masse: float
    netto: float
    finanz: int  # Cent


def raster():
    """PHF Tabelle 1 und 2. Intervallmittel, offener Rand ab P95."""
    for g, r in enumerate(PHF23):
        mu = r["Vermögen"]
        if g == 0:
            teile = [(4*mu-2*3950, .05), (0., .05), (3950., .10)]
        elif g < 5:
            links = (7100, 49300, 196100, 473500)[g-1]
            rechts = (19100, 103200, 326200, 588800)[g-1]
            a = (links+rechts)/2
            teile = [(a, P[g]/2), (2*mu-a, P[g]/2)]
        else:
            a = (779500+1227900)/2
            teile = [(a, .05)]+[(x, .05*p) for x, p in pareto(1227900, 2*mu-a, (1., .2, .02, .002, 0.))]
        # Finanzmittel je Vermögensband fest. Dämpfung für Schulden und Sachvermögen.
        faktor = [sqrt(max(0, v)+1000) if g < 5 else v**.85 for v, _ in teile]
        norm = fsum(f*w for f, (_, w) in zip(faktor, teile))/P[g]
        for (x, p), f in zip(teile, faktor):
            yield Punkt(g, p, x, round(r["Finanzquote"]*r["Finanz"]*f/norm))


RASTER = tuple(raster())


def ziele(feld, attribut):
    """Getrennt gerundete PHF-Aggregate auf dieselbe Randverteilung normieren."""
    total = fsum(p*(r["Finanzquote"]*r["Finanz"]/100 if attribut == "finanz" else r["Vermögen"])
                 for p, r in zip(P, PHF23))
    quer = fsum(p*r[feld] for r, p in zip(PHF23, P))
    return [r[feld]*total/quer for r in PHF23]


WZ = ziele("Vermögen_nach_Brutto", "netto")
FZ = ziele("Finanz_nach_Brutto", "finanz")


def grundlage(daten, zusatz=(), extra=None, beweglich=False, reserve=None):
    q = antragsmodell()
    zeilen = []
    for h in daten:
        x = merkmale(h, q)
        zeilen.append((*x[:-3], x[-1], *(extra(h) if extra else ())))
    ziel = [VORGABEN[k] for k in OHNE_TIEFE]+list(zusatz)
    neu = kalibrieren(daten, zeilen, ziel, nur_freie=True, begrenzen=beweglich, reserve=reserve)
    fordere(len({h.id for h in neu}) == len(neu), "Doppelte ID")
    for v, spalte in zip(ziel, zip(*zeilen)):
        fordere(abs(fsum(h.w*x for h, x in zip(neu, spalte))-v) < 1e-6, "Kalibrierfehler")
    return neu


@lru_cache(None)
def einkommen(index=INDEX, konstant=False):
    """Erster Zwischenschritt mit bisherigem Kapitalansatz. Haushalte unten neu gewichten."""
    return vorbereiten(list(obere(index, konstant)), {n: round(100*index*v) for n, v in UNTEN.items()})


def vorbereiten(spitze, grenzen):
    """Gemeinsame Vorstufe vor Austausch der Kapitalerträge und PHF-Kopplung."""
    rest = dict(FAMILIEN)
    for h in spitze:
        rest[h.gruppe] -= h.w
    unten = [h for h in population(antragsmodell()) if not h.spitze
             and basis(h.fall) < grenzen[1+int(h.fall.ehe)]]
    unten = normieren(unten, rest)
    # Weiter 10 % Gewinnfälle mit Kapital in Höhe eines Drittels des Erwerbsbruttos.
    gewicht = fsum(h.w for h in spitze)
    anteil = .10*gewicht/fsum(h.w for h in spitze if h.fall.erw[0].gewinn)
    oben = []
    for h in spitze:
        p = anteil if h.fall.erw[0].gewinn else 0
        oben.append(replace(h, w=h.w*(1-p)))
        if p:
            oben.append(ertrag(replace(h, w=h.w*p, id=h.id+"K"), h.fall.brutto//3))
    return grundlage(unten+oben)


def rangwerte(daten):
    total = fsum(h.w for h in daten)
    kum = 0.
    zellen = defaultdict(list)
    for h in daten:
        zellen[h.fall.brutto].append(h)
    for _, gruppe in sorted(zellen.items()):
        gewicht = fsum(h.w for h in gruppe)
        for h in gruppe:
            yield h, (kum+gewicht/2)/total
        kum += gewicht


BERUFE = {"gewinn": 1003000, "rente": 335800}


def status(f):
    a = max(f.erw, key=lambda a: a.brutto)
    if a.gewinn:
        return "gewinn"
    return "rente" if a.rente > a.lohn else "andere"


def zuweisen(daten, rho=.60, stufen=256):
    """Gewichtete Rangkopplung, vor dem gemeinsamen Abgleich. Grenzen exakt schneiden."""
    fordere(0 <= rho < 1 and stufen >= 1, "Ungültige Kopplung")
    normal = NormalDist()
    def wert(x):
        return normal.inv_cdf(max(1e-10, min(1-1e-10, x)))
    roh = []
    for i, (h, rang) in enumerate(rangwerte(daten), 1):
        m = stufen if h.spitze else 2
        f = h.fall
        bonus = {"gewinn": .5, "rente": .3}.get(status(f), 0)+.3*bool(kapital(f))
        for j in range(m):
            u = (j+reihe(i, 71))/m
            score = rho*wert(rang)+sqrt(1-rho*rho)*wert(u)+bonus
            roh.append((score, h.id, j, h))
    pos, links = 0, RASTER[0].masse*MASSE
    oben = defaultdict(float)
    nummer = 0
    for _, _, j, h in sorted(roh):
        w = h.w/(stufen if h.spitze else 2)
        while w > 0:
            if links < 1e-12 and pos+1 < len(RASTER):
                pos += 1
                links = RASTER[pos].masse*MASSE
            teil = min(w, links) if pos < len(RASTER)-1 else w
            if h.spitze:
                oben[h, pos] += teil
            else:
                nummer += 1
                geld = round(RASTER[pos].finanz*(.25+1.50*reihe(nummer, 73)))
                f = replace(h.fall, geld=geld)
                yield replace(h, id=f"{h.id}.{j}.{pos}", w=teil, rang=pos, fall=f)
            w -= teil
            links -= teil
    fordere(abs(links) < 1e-8, "Rest der Vermögensverteilung")
    for (h, pos), w in oben.items():
        f = replace(h.fall, geld=RASTER[pos].finanz)
        yield replace(h, id=f"{h.id}.{pos}", w=w, rang=pos, fall=f)


def untere_ertraege(daten, bindung):
    """Aktive Fälle beibehalten, den Umfang der laufenden Erträge unten bewahren."""
    if not bindung:
        return daten
    a = fsum(h.w*kapital(h.fall) for h in daten)
    roh = [sqrt(kapital(h.fall)*h.fall.geld) for h in daten]
    norm = a/fsum(h.w*x for h, x in zip(daten, roh))
    return [ertrag(h, round(min(.12*h.fall.geld, norm*x))) for h, x in zip(daten, roh)]


def grenzen(daten):
    """Vorgewichtete Bruttogrenzen. Die Bandmassen werden anschließend exakt vorgegeben."""
    auswahl = [z["Bis"]/100 for z in PHF23[:-1]]
    cuts = []
    for h, x in rangwerte(daten):
        if x > auswahl[len(cuts)]:
            cuts.append(h.fall.brutto)
            if len(cuts) == 5:
                return cuts
    raise ValueError("Keine Einkommensgrenzen")


def verbinden(daten, ziel_kapital, silc=None, *, abgleich=grundlage):
    cuts = grenzen(daten)
    fix = {h.id for h in daten if h.spitze}
    # Oberste Punkte können ausschließlich vom festen Steuerblock belegt sein.
    punkte = sorted({h.rang for h in daten if silc is not None or not h.spitze})
    werte = [p*MASSE for p in P[:-1]]
    werte += [RASTER[i].masse*MASSE for i in punkte[1:]]
    werte += [p*v*MASSE/1e3 for p, v in zip(P[:-1], WZ)]
    werte += [p*v*MASSE/1e3 for p, v in zip(P[:-1], FZ)]
    werte += [p*MASSE*r["Finanzquote"]*r["Finanz"]/1e5 for p, r in zip(P, PHF23)]
    werte += [ziel_kapital, 0., 0.]

    if silc is not None:
        werte += [0.]*5

    def zusatz(h):
        g = sum(h.fall.brutto >= t for t in cuts)
        return (*(int(g == i) for i in range(5)),
                *(int(h.rang == j) for j in punkte[1:]),
                *(RASTER[h.rang].netto/1e3*(g == i) for i in range(5)),
                *(h.fall.geld/1e5*(g == i) for i in range(5)),
                *(h.fall.geld/1e5*(RASTER[h.rang].gruppe == i) for i in range(6)),
                0 if h.id in fix else kapital(h.fall)/1e5,
                *((RASTER[h.rang].netto-mu)/1e6*(status(h.fall) == k) for k, mu in BERUFE.items()),
                *(silc[h.id] if silc is not None else ()))
    if silc is None:
        return abgleich(daten, werte, zusatz)
    # Nur die Gewichtssperre lösen. Fälle und Steuerregeln bleiben dieselben.
    frei = [replace(h, spitze=False) for h in daten]
    neu = grundlage(frei, werte, zusatz, beweglich=True)
    return tuple(replace(h, spitze=z.spitze) for h, z in zip(neu, daten))


@lru_cache(None)
def gemeinsam(index=INDEX, konstant=False, rho=.60, bindung=True, niveau=1., stufen=256):
    fordere(niveau > 0 and index > 0, "Ungültige Fortschreibung")
    vor = einkommen(index, konstant)
    rest = [h for h in vor if not h.spitze]
    ziel = fsum(h.w*kapital(h.fall)/1e5 for h in rest)
    profile = list(zuweisen(rest+list(obere(index, konstant)), rho, stufen))
    unten = untere_ertraege([h for h in profile if not h.spitze], bindung)
    oben = list(mit_kapital([h for h in profile if h.spitze], index, bindung, niveau))
    return verbinden(unten+oben, ziel)


@lru_cache(None)
def befragung():
    """EU-SILC 2025, ilc_di01. Oberen Steuerblock in diesem Gegenlauf mit gewichten."""
    daten = gemeinsam()
    ziel = fsum(h.w*kapital(h.fall)/1e5 for h in daten if not h.spitze)
    x = defaultdict(lambda: [0.]*5)
    for z in referenzzeilen(daten, antragsmodell()):
        f = z.h.fall
        v = z.netto/(100*f.skala)
        n = (len(f.erw)+len(f.alter))*z.w/z.h.w
        for j, (cut, p, q) in enumerate(((54971, .10, .239), (111693, .01, .051))):
            x[z.h.id][2*j] += n*((v > cut)-p)
            x[z.h.id][2*j+1] += n*((v > cut)-q)*v/1e5
        x[z.h.id][4] += n*((v > 67391)-.05)
    return verbinden(daten, ziel, x)
