"""Künstliche 27-Monats-Kontraste, Kalibrierung ohne Zugriff auf die Zielperioden."""
import argparse
from dataclasses import dataclass
from hashlib import sha256
import json
from math import atan, isfinite, pi, sin, sqrt
from pathlib import Path
from random import Random

from .blindprobe import kodieren, sichern
from .blindverfahren import DRIFT, UEBERTRAGUNG
from .unsicherheit import grenzen, T

SEED = 27015
LAEUFE = 10000
ALPHA = .025
BLOECKE = 8
VOR = ((500, 400), (-800, -700), (600, 500))
# Effekte, differenzieller Trend, Trend im Parallelmarkt, Übertragung im Vergleichsband.
PLACEBOS = {"ruhig": (0, 300, 200, 0), "bruch": (0, -3500, 0, 0)}
ZIELE = {
    "null": (0, 0, 0, 0),
    "plus": (4000, 0, 0, 0),
    "minus": (-4000, 0, 0, 0),
    "trend": (4000, 800, 700, 0),
    "uebertragung": (4000, 0, 0, 3000),
    "gemeinsame_krise": (0, -3500, -3500, 0),
    "lokale_krise": (0, -3500, 0, 0),
    "falsche_kontrolle": (0, 0, -3500, 0),
    "zwilling": (-4000, 8000, 0, 0),
}
# (Kontrollmarkt abziehen?, relativer Faktor, feste Driftgrenze, maximale Übertragung)
REGELN = {
    "naiv": (False, 0, 0, 0),
    "weit": (False, 0, DRIFT[1], UEBERTRAGUNG[1]),
    "relativ_1": (False, 1, 0, UEBERTRAGUNG[1]),
    "relativ_2": (False, 2, 0, UEBERTRAGUNG[1]),
    "parallel_1": (True, 1, 0, UEBERTRAGUNG[1]),
    "parallel_2": (True, 2, 0, UEBERTRAGUNG[1]),
    "parallel_ohne_spill": (True, 1, 0, 0),
}


def zentral(t):
    """P(|T7| <= t) durch Integration von cos(theta)^6."""
    w = atan(t/sqrt(7))
    return (5*w/16 + 15*sin(2*w)/64 + 3*sin(4*w)/64 + sin(6*w)/192)/(5*pi/32)


def kritisch(anzahl):
    if type(anzahl) is not int or anzahl < 1:
        raise ValueError("Anzahl der Intervalle prüfen")
    lo, hi = 0., 100.
    for _ in range(60):
        x = (lo+hi)/2
        if zentral(x) < 1-ALPHA/anzahl:
            lo = x
        else:
            hi = x
    return hi


T_SIM = kritisch(1+len(VOR))


@dataclass(frozen=True)
class Messung:
    mittel: float
    fehler: float


def messen(paar):
    if len(paar) != 2 or any(len(v) != BLOECKE or any(
            type(x) not in (int, float) or not isfinite(x) for x in v) for v in paar):
        raise ValueError("Zwei vollständige Vektoren mit acht Branchen erforderlich")
    beobachtet, kontrolle = paar

    def messung(vektor):
        m = sum(vektor)/BLOECKE
        se = sqrt(sum((x-m)**2 for x in vektor)/(BLOECKE*(BLOECKE-1)))
        return Messung(m, se)

    return messung(beobachtet), messung([x-y for x, y in zip(beobachtet, kontrolle)])


def kalibrieren(vor):
    """Zwei Obergrenzen in Cent, ausschließlich aus drei früheren Vergleichsfenstern."""
    if len(vor) != len(VOR):
        raise ValueError("Unvollständige Kalibrierung")
    werte = [messen(paar) for paar in vor]
    return tuple(max(abs(v.mittel)+T_SIM*v.fehler for v in reihe) for reihe in zip(*werte))


def auswerten(paar, kalibrierung, *, placebo=False):
    if len(kalibrierung) != 2 or any(type(v) not in (float, int) or v < 0
                                   or not isfinite(v) for v in kalibrierung):
        raise ValueError("Unzulässige Obergrenzen")
    daten = messen(paar)
    ergebnis = {}
    for regel, (parallel, faktor, fix, spill) in REGELN.items():
        v = daten[int(parallel)]
        h = (T_SIM if faktor else T[7])*v.fehler
        grenze = fix+faktor*kalibrierung[int(parallel)]
        ergebnis[regel] = grenzen((v.mittel-h, v.mittel+h), (-grenze, grenze),
                                   (0, 0 if placebo else spill))
    return ergebnis


def rauschen(rng):
    # Die zwei Märkte teilen die Branchenkomponente. Hinzu kommt Messrauschen
    # im Parallelmarkt. Die Differenz ist innerhalb jedes Blocks gepaart.
    gemeinsam = [rng.gauss(0, 2400) for _ in range(BLOECKE)]
    return gemeinsam, [x+rng.gauss(0, 800) for x in gemeinsam]


def beobachtung(rauschpaar, effekt, drift, parallel, spill):
    a, b = rauschpaar
    return [x+(effekt+drift-spill) for x in a], [y+parallel for y in b]


@dataclass
class Bilanz:
    n: int = 0
    positiv: int = 0
    negativ: int = 0
    falsch: int = 0
    deckung: int = 0
    breite: float = 0.

    def addieren(self, band, wahr):
        self.n += 1
        self.positiv += band["richtung"] == "positiv"
        self.negativ += band["richtung"] == "negativ"
        self.falsch += ((band["richtung"] == "positiv" and wahr <= 0)
                        or (band["richtung"] == "negativ" and wahr >= 0))
        self.deckung += band["unten_cent"] <= wahr <= band["oben_cent"]
        self.breite += band["oben_cent"]-band["unten_cent"]

    def bericht(self):
        def anteil(k):
            p = k/self.n
            return dict(anzahl=k, anteil=p, mcse=sqrt(p*(1-p)/self.n))

        klar = self.positiv+self.negativ
        return dict(n=self.n, positiv=self.positiv, negativ=self.negativ,
                    richtig=anteil(klar-self.falsch), falsch=anteil(self.falsch),
                    offen=anteil(self.n-klar), abdeckung=anteil(self.deckung),
                    fehler_unter_entscheidungen=self.falsch/klar if klar else None,
                    mittlere_breite_cent=self.breite/self.n)


def plan(kurz):
    pfad = Path(__file__).parent
    return dict(seed=SEED, n=20 if kurz else LAEUFE, niveau=ALPHA, vor_cent=VOR,
                monate_je_fenster=27, ziel_cent=ZIELE, placebo_cent=PLACEBOS,
                regeln=REGELN, t_simultan=T_SIM, t_einzeln=T[7], bloecke=BLOECKE,
                empirisch=None, freigabe=False, unabhaengig_verblindet=False,
                code={f: sha256((pfad/f).read_bytes()).hexdigest() for f in
                      ("kausaltest.py", "blindverfahren.py", "blindprobe.py", "unsicherheit.py")})


def simulieren(n):
    if type(n) is not int or n < 1:
        raise ValueError("Ungültige Laufzahl")
    vor, placebo, ziel = [Random(f"trends/{SEED}/{i}") for i in ("vor", "placebo", "ziel")]
    gruppen = {"placebos": PLACEBOS, "ziele": ZIELE}
    bilanzen = {g: {w: {m: Bilanz() for m in REGELN} for w in welten}
                for g, welten in gruppen.items()}
    grenzen_cent = [[], []]
    for _ in range(n):
        fenster = [beobachtung(rauschen(vor), 0, d, p, 0) for d, p in VOR]
        kal = kalibrieren(fenster)
        for werte, wert in zip(grenzen_cent, kal):
            werte.append(wert)
        for g, rng in (("placebos", placebo), ("ziele", ziel)):
            fehler = rauschen(rng)
            messungen = {}
            for w, werte in gruppen[g].items():
                paar = beobachtung(fehler, *werte)
                messungen[w] = auswerten(paar, kal, placebo=g == "placebos")
            if g == "ziele" and messungen["plus"] != messungen["zwilling"]:
                raise ValueError("Gleiche Daten müssen zu identischen Ergebnissen führen")
            for w, m in messungen.items():
                for regel, band in m.items():
                    bilanzen[g][w][regel].addieren(band, gruppen[g][w][0])
    ergebnis = {g: {w: {m: b.bericht() for m, b in regeln.items()}
                    for w, regeln in welten.items()} for g, welten in bilanzen.items()}
    ergebnis["kalibrierung_cent"] = {}
    for name, werte in zip(("roh", "parallel"), grenzen_cent):
        werte.sort()
        ergebnis["kalibrierung_cent"][name] = dict(mittel=sum(werte)/n,
            p05=werte[(5*n-1)//100], median=werte[(50*n-1)//100], p95=werte[(95*n-1)//100])
    return ergebnis


def laufen(ordner, kurz=False):
    ordner.mkdir(exist_ok=True, parents=True)
    vorgabe = plan(kurz)
    pruefwert = sichern(ordner/"plan.json", kodieren(vorgabe))
    ergebnis = dict(plan_sha256=pruefwert, n=vorgabe["n"], freigabe=False,
                    empirisch=None, **simulieren(vorgabe["n"]))
    sichern(ordner/"ergebnis.json", (json.dumps(ergebnis, indent=2, allow_nan=False)+"\n").encode())
    return ergebnis


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ausgabe", type=Path, required=True)
    p.add_argument("--kurz", action="store_true")
    args = p.parse_args()
    laufen(args.ausgabe, args.kurz)
