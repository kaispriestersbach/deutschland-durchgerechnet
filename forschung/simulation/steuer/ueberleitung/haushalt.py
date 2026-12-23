"""Feste Verbindungen von Kernfamilien für die Haushaltssicht von EU-SILC."""
from collections import defaultdict
from math import fsum
from typing import NamedTuple

from ..bestand import FAMILIEN, MENSCHEN
from ..regeln import FELDER, fordere
from ..spitze.modell import MASSE, antragsmodell
from ..spitze.steuerfall import basis, kapital
from ..vergleich import referenzzeilen

# Mikrozensus 2025, Hauptwohnsitz, Millionen, normiert auf die Modellbevölkerung.
GROESSEN = tuple(x*MENSCHEN/82.739 for x in (17.327, 13.557, 4.828, 3.857, 1.557))
# Bartels/Jenderny, Tabelle B.2, oberstes Prozent, gleiche Rangfolge 2004–08.
MIT = (10.47, 11.81, 12.01, 12.72, 12.93)
OHNE = (10.04, 11.06, 11.31, 11.96, 12.43)
EINMAL = 1-fsum(OHNE)/fsum(MIT)


class Einheit(NamedTuple):
    id: str
    personen: int
    skala: float
    netto: float   # Euro vor der Reform, Befragungsbegriff
    anteil: float  # Wahrscheinlichkeit dieses Bezugszustands im Profil
    unten: float   # eindeutiger Beginn des Bezugsintervalls


class Haushalt(NamedTuple):
    a: Einheit
    b: Einheit  # zusätzliche erwachsene Person, sonst None
    w: float    # Millionen Haushalte

    @property
    def personen(self):
        return self.a.personen+int(self.b is not None)

    @property
    def einkommen(self):
        return self.a.netto+(self.b.netto if self.b else 0.)

    @property
    def wert(self):
        return self.einkommen/(self.a.skala+(.5 if self.b else 0.))


def verbindungen():
    """Wie viele Haushalte jeder Ausgangsgröße nehmen einen weiteren Erwachsenen auf?"""
    vorher = [fsum(w for (n, k, _), w in FAMILIEN.items() if min(5, n+k) == i)
              for i in range(1, 6)]
    neu = MASSE-fsum(GROESSEN)
    paare = [vorher[0]-GROESSEN[0]-neu]
    for i in range(1, 4):
        paare.append(vorher[i]+paare[-1]-GROESSEN[i])
    paare.append(neu-fsum(paare))
    fordere(all(0 < x < y for x, y in zip(paare, vorher)), "Haushaltsgrößen")
    return paare


def einmalig(daten, gewinn=1., verkauf=0.):
    """Der Steuerfall bleibt vollständig. Nur der Fragebogen lässt Verkäufe weg."""
    fordere(0 <= verkauf <= 1 and 0 <= gewinn <= 2, "Veräußerungsanteil")
    oben = [h for h in daten if h.spitze]
    betrag = fsum(h.w*basis(h.fall) for h in oben)
    basis_g = fsum(h.w*h.fall.erw[0].gewinn for h in oben)
    quote = gewinn*EINMAL*betrag/basis_g
    fordere(0 <= quote < 1, "Geschäftsverkäufe")
    return {h.id: (quote*h.fall.erw[0].gewinn+verkauf*max(0, kapital(h.fall)
                   -100000*len(h.fall.erw)))/100 for h in oben}


def einheiten(daten, abzug):
    for z in referenzzeilen(daten, antragsmodell()):
        f = z.h.fall
        # Der Rundfunkbeitrag ist eine Ausgabe. Tatsächliche Steuer bleibt abgezogen.
        netto = (z.netto-z.konto[FELDER.index("funk")])/100-abzug.get(z.h.id, 0)
        yield Einheit(z.h.id, len(f.erw)+len(f.alter), f.skala, netto, z.oben-z.unten, z.unten)


def aufteilung(daten, neutral=False):
    """Odds für gemeinsames Wohnen, so skaliert, dass alle fünf Größenklassen stimmen."""
    paare = verbindungen()
    gesamt = fsum(paare)
    gruppen = defaultdict(list)
    for h in daten:
        f = h.fall
        i = min(5, len(f.erw)+len(f.alter))
        # Fehlende eigene Wohnung und Anspruch für Volljährige sind lediglich Indizien.
        score = (16 if not f.wohnung else 1) if i == 1 else (3 if f.volljaehrig else 1)
        if neutral:
            score = 1
        gruppen[i].append((h, score))
    ergebnis = {}
    for i, sub in gruppen.items():
        ziel = paare[i-1]+(gesamt if i == 1 else 0.)
        l, u = 0., 100.
        for _ in range(55):
            c = (l+u)/2
            if fsum(h.w*c*t/(1+c*t) for h, t in sub) < ziel:
                l = c
            else:
                u = c
        for h, t in sub:
            w = h.w*u*t/(1+u*t)
            gast = w*gesamt/ziel if i == 1 else 0.
            ergebnis[h.id] = (w-gast, gast)
    return ergebnis


def zuordnen(a, b, stufen):
    """Kopplung auf zyklisch versetzten gewichteten Einkommensrängen. Beide Ränder erhalten."""
    a.sort(key=lambda t: t[0].netto/t[0].skala)
    b.sort(key=lambda t: t[0].netto)
    masse = fsum(w for _, w in b)
    fordere(stufen >= 1 and abs(masse-fsum(w for _, w in a)) < 1e-9, "Fehlende Teilmasse")
    for j in range(stufen):
        links = (j+.5)*masse/stufen
        i = 0
        while links >= b[i][1]:
            links -= b[i][1]
            i += 1
        rest = b[i][1]-links
        for eltern, anteil in a:
            while anteil > 0:
                w = min(rest, anteil)
                yield Haushalt(eltern, b[i][0], w/stufen)
                anteil -= w
                rest -= w
                if rest <= 0:
                    i = (i+1) % len(b)
                    rest = b[i][1]


def paare(daten, teile, neutral=False, stufen=4):
    mengen = aufteilung(daten, neutral)
    a, b = [], []
    for z in teile:
        x, y = mengen[z.id]
        a.append((z, z.anteil*x))
        if y:
            b.append((z, z.anteil*y))
    return {k: x+y for k, (x, y) in mengen.items()}, tuple(zuordnen(a, b, stufen))


def haushalte(daten, teile, fix, zusammen):
    gewichte = {h.id: h.w-fix.get(h.id, 0.) for h in daten}
    fordere(min(gewichte.values()) > 0, "Haushaltsgewicht")
    for z in teile:
        yield Haushalt(z, None, z.anteil*gewichte[z.id])
    yield from zusammen
