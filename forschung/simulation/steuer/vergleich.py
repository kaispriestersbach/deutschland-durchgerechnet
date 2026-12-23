"""Vergleiche auf unveränderten Fällen. Der ifo-Vergleich kommt erst nach der Simulation."""
from collections import defaultdict
from dataclasses import dataclass, replace
from math import exp, fsum

from .bestand import lesen, referenz, schwellen
from .regeln import FELDER, IFO, PROGRAMM, Paket, auszahlen, fordere, rechnen

PARTEIEN = dict(afd="AfD", bsw="BSW", union="CDU/CSU", fdp="FDP",
                gruene="Grüne", linke="Die Linke", spd="SPD")
TYPEN = ("Single", "Eineltern12", "Eineltern3", "Paar", "Familie12", "Familie3")
DEZILE = tuple(f"D{i}" for i in range(1, 11))
ALLE = ("Gesamt", *TYPEN, *DEZILE)
NULL = Paket()


@dataclass(frozen=True)
class Zeile:
    h: object
    w: float
    unten: float
    oben: float
    konto: tuple
    ag: int
    netto: int
    dezil: str = ""


def teilen(h, m, rechnung, modus, unten=0., oben=1., bezugsmodell=None):
    """Erwartungswerte exakt über gemeinsamen Antragsrang integrieren."""
    if bezugsmodell is not None:
        for a, b, bezug in bezugsmodell(h.fall, m, rechnung[1]):
            if min(b, oben) > max(a, unten):
                konto, ag = auszahlen(h.fall, m, rechnung, bezug)
                yield max(a, unten), min(b, oben), konto, ag
        return
    q = schwellen(rechnung[1], modus)
    grenzen = sorted({unten, oben, *(x for x in q if unten < x < oben)})
    for a, b in zip(grenzen, grenzen[1:]):
        konto, ag = auszahlen(h.fall, m, rechnung, tuple(a < x for x in q))
        yield a, b, konto, ag


def referenzzeilen(daten, bezugsmodell=None):
    for h in daten:
        for a, b, konto, ag in teilen(h, NULL, referenz(h.fall), "standard", bezugsmodell=bezugsmodell):
            netto = h.fall.brutto+sum(konto)
            # Restschuld bei Nichtbezug bleibt sichtbar, keine künstliche Nullgrenze.
            yield Zeile(h, h.w*(b-a), a, b, konto, ag, netto)


def raenge(zeilen, personen=True, *, summieren=fsum):
    """Äquivalenznetto vor Reform, bei Bindung proportional teilen."""
    gruppen = defaultdict(list)
    for z in zeilen:
        gruppen[round(z.netto/z.h.fall.skala, 6)].append(z)
    def anzahl(z):
        f = z.h.fall
        return z.w*(len(f.erw)+len(f.alter) if personen else 1)
    dezil = summieren(map(anzahl, zeilen))/10
    a = 0.
    for _, g in sorted(gruppen.items()):
        b = a+summieren(map(anzahl, g))/dezil
        # Auch sehr kleine Gewichte behalten, wenn der kumulierte Rang schon
        # auf die nächste Grenze rundet. Alle Fälle dieser Bindung bleiben zusammen.
        if b-a <= 1e-12:
            for z in g:
                yield replace(z, dezil=DEZILE[min(9, int(a))])
            a = b
            continue
        for j, d in enumerate(DEZILE):
            teil = min(b, j+1)-max(a, j)
            if teil > 1e-12:
                for z in g:
                    yield replace(z, dezil=d, w=z.w*teil/(b-a))
        a = b


def norm(zeilen, netto):
    """Nur Gegenprobe. Gewichte je Typ auf ifo-Ausgangsnetto kippen, ohne Parteien."""
    gewichte = {}
    for typ in TYPEN:
        sub = [(i, z.w, z.netto/100) for i, z in enumerate(zeilen) if z.h.fall.typ == typ]
        ziel = netto[typ]
        masse = fsum(w for _, w, _ in sub)
        l, r = -20., 20.
        for _ in range(60):
            b = (l+r)/2
            # Hebel sehr hoher Beträge begrenzen.
            roh = [(i, w*exp(b*min(x/ziel, 2)), x) for i, w, x in sub]
            n = fsum(w for _, w, _ in roh)
            mw = fsum(w*x for _, w, x in roh)/n
            if mw < ziel:
                l = b
            else:
                r = b
        fordere(abs(mw-ziel) < .001, "Typmittel unerreichbar")
        gewichte.update({i: w*masse/n for i, w, _ in roh})
    return [gewichte[i] for i in range(len(zeilen))]


def lauf(zeilen, m, verteilung=None, bezugsmodell=None):
    """Kein ifo-Ergebnis in dieser Rechnung. Budgetgegenkonto Arbeitgeber separat."""
    cache = {}
    for z in zeilen:
        h = z.h
        if h.id not in cache:
            cache[h.id] = rechnen(h.fall, m)
        delta = [0.]*len(FELDER)
        plus = minus = 0.
        for a, b, konto, ag in teilen(h, m, cache[h.id], "standard", z.unten, z.oben, bezugsmodell):
            q = (b-a)/(z.oben-z.unten)
            diff = sum(konto)-sum(z.konto)
            fordere(z.netto+diff >= -22032, f"Lücke über Rundfunkbeitrag {h.id}")
            if verteilung is not None:
                # Schwellenwerte am tatsächlich ausgezahlten Betrag prüfen.
                f = h.fall
                verteilung.append((dict(w=z.w*q, personen=len(f.erw)+len(f.alter), kinder=len(f.alter),
                                        skala=f.skala, netto=z.netto/100), diff/100))
            plus += q*(diff > 0)
            minus += q*(diff < 0)
            for i, (x, y) in enumerate(zip(konto, z.konto)):
                delta[i] += q*(x-y)/100
        ag_delta = (ag-z.ag)/100
        yield dict(zip(FELDER, delta), saldo=sum(delta), ag=ag_delta,
                   staat=ag_delta-sum(delta), plus=100*plus, minus=100*minus)


def summen(zeilen, werte, gewichte=None):
    konten = {g: defaultdict(float) for g in ALLE}
    fordere(len(zeilen) == len(werte), "Fehlender Fall")
    for i, (z, r) in enumerate(zip(zeilen, werte)):
        w = z.w if gewichte is None else gewichte[i]
        for gruppe in ("Gesamt", z.h.fall.typ, z.dezil):
            konto = konten[gruppe]
            konto["gewicht"] += w
            konto["netto"] += z.netto*w/100
            for k, v in r.items():
                konto[k] += v*w
    return {g: {k: v if k == "gewicht" else v/d["gewicht"] for k, v in d.items()}
            for g, d in konten.items()}


def vergleich(daten, bezugsmodell=None, *, haupt=None):
    """Zwei eigene Lesarten, dann Tabelle 1 und 3–9 nur als Maßstab."""
    zeilen = list(raenge(list(referenzzeilen(daten, bezugsmodell))))
    modell, einzel, tabelle, zerlegung, budget = {}, [], [], [], []
    for p in PARTEIEN:
        for lesart in (PROGRAMM, IFO):
            m = haupt[p] if haupt is not None and lesart == PROGRAMM else Paket(p, lesart)
            fordere(m.partei == p and m.leseart == lesart, "Falsches Reformpaket")
            werte = list(lauf(zeilen, m, bezugsmodell=bezugsmodell))
            modell[p, lesart] = summen(zeilen, werte)
            if lesart == IFO:
                studienwerte = werte
            else:
                eigene = werte
        for z, r, s in zip(zeilen, eigene, studienwerte):
            einzel.append(dict(partei=p, id=z.h.id, u_von=z.unten, u_bis=z.oben, typ=z.h.fall.typ,
                               dezil=z.dezil, mio=z.w, netto=z.netto/100, nachbau=s["saldo"], **r))
    ifo = {(r["Partei"], r["Gruppe"]): int(r["statisch"]) for r in lesen("simulation/gruppen.csv")}
    netto = {r["Gruppe"]: int(r["Netto"]) for r in lesen("simulation/gruppen.csv")}
    staat = {r["Partei"]: float(r["Staat_fix"]) for r in lesen("simulation/impulse.csv")}
    standard = norm(zeilen, netto)
    for p in PARTEIEN:
        nachbau = modell[p, IFO]
        eigen = modell[p, PROGRAMM]
        std = summen(zeilen, [dict(saldo=r["nachbau"]) for r in einzel if r["partei"] == p], standard)
        masse = eigen["Gesamt"]["gewicht"]
        for g in ALLE:
            a = eigen[g]
            tabelle.append(dict(partei=p, gruppe=g, **a, netto_ifo=netto[g],
                                ifo=ifo[p, g], nachbau=nachbau[g]["saldo"],
                                unterschied=a["saldo"]-ifo[p, g],
                                auslegung=a["saldo"]-nachbau[g]["saldo"],
                                rest_nachbau=nachbau[g]["saldo"]-ifo[p, g],
                                prozent=100*a["saldo"]/a["netto"]))
        for g in TYPEN:
            w = eigen[g]["gewicht"]/masse
            zerlegung.append(dict(partei=p, gruppe=g, anteil=w,
                                   auslegung=w*(eigen[g]["saldo"]-nachbau[g]["saldo"]),
                                   einkommen=w*(nachbau[g]["saldo"]-std[g]["saldo"]),
                                   rest=w*(std[g]["saldo"]-ifo[p, g]),
                                   innerhalb=w*(eigen[g]["saldo"]-ifo[p, g]),
                                   standard=std[g]["saldo"]))
        zeilen_p = [r for r in zerlegung if r["partei"] == p]
        teile = {k: sum(r[k] for r in zeilen_p) for k in ("auslegung", "einkommen", "rest")}
        mix = sum(eigen[t]["gewicht"]/masse*ifo[p, t] for t in TYPEN)-ifo[p, "Gesamt"]
        fordere(abs(sum(teile.values())+mix-eigen["Gesamt"]["saldo"]+ifo[p, "Gesamt"]) < 1e-6,
                "Unvollständige Zerlegung")
        zerlegung.append(dict(partei=p, gruppe="Gesamt", anteil=1., **teile,
                               innerhalb=sum(teile.values()), standard=std["Gesamt"]["saldo"], mix=mix))
        for art, zeile in ((PROGRAMM, eigen["Gesamt"]), (IFO, nachbau["Gesamt"])):
            saldo = zeile["staat"]*masse/1000
            budget.append(dict(partei=p, lesart=art, haushalte=zeile["saldo"]*masse/1000,
                               arbeitgeber=-zeile["ag"]*masse/1000, staat=saldo,
                               ifo=staat[p], differenz=saldo-staat[p]))
    return tabelle, zerlegung, budget, einzel
