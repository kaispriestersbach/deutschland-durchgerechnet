"""Künstliche Branchen- und Regionalschocks über fünf 27-Monats-Fenster. Cent."""
import argparse
from collections import Counter
from dataclasses import asdict
from hashlib import sha256
import json
from math import isfinite, sqrt
from pathlib import Path
from random import Random
from statistics import NormalDist

from . import kausaltest as k, vergleichsgruppen as v

SEED = 215879
N = 5000
B = k.BLOECKE
FAKTOR = {"A": 1., "B": 1.4, "C": 1.8, "D": .5}
# Persistenz, regionale und gemeinsame Standardabweichung
UMGEBUNG = {"branche": (0., 0, 0), "kreuz": (0., 1600, 0),
            "serie": (.8, 1600, 0), "gesamt": (.8, 1600, 1200)}
BRANCHE = 800
VOR_GRENZE = 500
VORWERT = k.PLACEBOS["ruhig"][1]-k.PLACEBOS["ruhig"][2]
# Effekt, Übertragung, allgemeiner Resttrend, Zusatztrend erste vier Branchen/Regionen
WELTEN = {"null": (0, 0, 0, 0, 0), "plus": (4000, 0, 0, 0, 0),
          "minus": (-4000, 0, 0, 0, 0), "uebertragung": (4000, 3000, 0, 0, 0),
          "rand": (0, 0, 2000, 0, 0), "krise": (0, 0, 3500, 0, 0),
          "branchenbruch": (0, 0, 0, 7000, 0), "regionalbruch": (0, 0, 0, 0, 7000),
          "zwilling": (-4000, 0, 8000, 0, 0)}
REGELN = ("branche", "kreuz", "zeit", "huelle", "referenz")
Z = NormalDist().inv_cdf(1-k.ALPHA/2)


def ziehen(rng, struktur, vorher=None, lage=0):
    """C−P je Kandidat als Branchen- und Regionalmittel desselben additiven Felds."""
    rho, sigma_r, sigma_g = struktur
    gemeinsame = [rng.gauss(0, 1) for _ in range(2*B+1)]
    werte = {}
    for name, faktor in FAKTOR.items():
        z = [(x+rng.gauss(0, 1))/sqrt(2) for x in gemeinsame]
        b = [x*BRANCHE*faktor for x in z[:B]]
        r = [x*sigma_r*faktor for x in z[B:2*B]]
        g = z[-1]*sigma_g
        neu = ([x+sum(r)/B+g for x in b], [x+sum(b)/B+g for x in r])
        if vorher is None:
            werte[name] = neu
        else:
            werte[name] = tuple([rho*(x-lage)+sqrt(1-rho*rho)*y for x, y in zip(alt, frisch)]
                                for alt, frisch in zip(vorher[name], neu))
    return werte


def festlegen(n, struktur):
    """Nur Vorwerte. Die Rangbildung benötigt allein die Differenzen C−P."""
    if type(n) is not int or n < 1:
        raise ValueError("Positive Laufzahl erforderlich")
    rng = Random(f"schock/{SEED}/vor")
    protokoll = []
    for _ in range(n):
        fenster, werte = [], None
        for d, p in k.VOR:
            werte = ziehen(rng, struktur, werte)
            fenster.append(([d]*B, {m: [p-x for x in b] for m, (b, _) in werte.items()}))
        wahl = v.auswahl(v.AKTEN, fenster)["wahl"]["block"]
        probe = ziehen(rng, struktur, werte)
        if wahl is None:
            protokoll.append((None, False, None))
            continue
        vor = tuple([x+VORWERT for x in achse] for achse in probe[wahl])
        erlaubt = v.placebo((vor[0], [0]*B))
        protokoll.append((wahl, erlaubt, vor))
    return protokoll


def beobachtung(paar, welt):
    effekt, spill, trend, branche, region = welt
    lage = effekt-spill+trend
    return tuple([x+lage+anderer/2+(eigen if i < B//2 else 0) for i, x in enumerate(achse)]
                 for achse, eigen, anderer in ((paar[0], branche, region), (paar[1], region, branche)))


def momente(paar):
    if (len(paar) != 2 or any(len(a) != B or not all(isfinite(x) for x in a) for a in paar)
            or abs(sum(paar[0])-sum(paar[1])) > 1e-6):
        raise ValueError("Acht vollständige Mittel je Achse mit gleicher Gesamtsumme erwartet")
    m = sum(paar[0])/B
    return m, *(sum((x-m)**2 for x in a)/(B*(B-1)) for a in paar)


def intervalle(ziel, vor, struktur, markt):
    """Intervalle für den erwarteten Kontrast vor der Erweiterung um Drift und Übertragung."""
    rho, sigma_r, sigma_g = struktur
    mittel, vb, vr = momente(ziel)
    m0 = momente(vor)[0]

    def band(m, h):
        return m-h, m+h

    def bereinigt(a, sigma):
        residuen = tuple([x-a*y for x, y in zip(z, v0)] for z, v0 in zip(ziel, vor))
        lage, b, r = momente(residuen)
        return band(lage, a*VOR_GRENZE+k.T[7]*sqrt(b+r+(1-a*a)*sigma**2))

    # Nur die Referenz kennt die Varianzkomponenten und den wahren Placebotrend.
    sd = sqrt((1-rho*rho)*(FAKTOR[markt]**2*(BRANCHE**2+sigma_r**2)/B+sigma_g**2))
    breit = [bereinigt(a, 1200) for a in (0., .8)]
    return dict(branche=band(mittel, k.T[7]*sqrt(vb)), kreuz=band(mittel, k.T[7]*sqrt(vb+vr)),
                zeit=bereinigt(rho, 0), huelle=(min(a for a, _ in breit), max(b for _, b in breit)),
                referenz=band(mittel-rho*(m0-VORWERT), Z*sd))


def pruefen(protokoll, struktur):
    rng = Random(f"schock/{SEED}/ziel")
    buch = {m: {g: {w: k.Bilanz() for w in WELTEN} for g in v.GRENZEN} for m in REGELN}
    kontrast = {m: k.Bilanz() for m in REGELN}
    for markt, ok, vor in protokoll:
        # Gleiche Zielinnovationen auch bei unterschiedlicher Wahl oder Veto.
        neu = ziehen(rng, struktur, {m: vor for m in FAKTOR} if ok else None, VORWERT)
        if not ok:
            continue
        paar = neu[markt]
        for w, daten in WELTEN.items():
            beobachtet = beobachtung(paar, daten)
            for m, band in intervalle(beobachtet, vor, struktur, markt).items():
                if w == "null":
                    kontrast[m].addieren(k.grenzen(band, (0, 0), (0, 0)), 0)
                for g, drift in v.GRENZEN.items():
                    buch[m][g][w].addieren(k.grenzen(band, drift, v.UEBERTRAGUNG), daten[0])
    n = len(protokoll)
    return dict(wahl=dict(Counter(m or "keine" for m, _, _ in protokoll)),
                zugelassen=sum(ok for _, ok, _ in protokoll),
                kontrast_null={m: v.bilanz(b, n) for m, b in kontrast.items()},
                wirkung={m: {g: {w: v.bilanz(b, n) for w, b in welten.items()}
                             for g, welten in regeln.items()} for m, regeln in buch.items()})


def laufen(ordner, kurz=False):
    ordner.mkdir(parents=True, exist_ok=True)
    n = 20 if kurz else N
    plan = dict(seed=SEED, n=n, vor_cent=k.VOR, monate=27, sektoren=B, regionen=B,
                umgebungen=UMGEBUNG, sd_branche_cent=BRANCHE, faktoren=FAKTOR, welten=WELTEN,
                regeln=REGELN, t=k.T[7], z=Z, alpha=k.ALPHA, vorwert_cent=VORWERT,
                vor_grenze_cent=VOR_GRENZE, veto_cent=v.TOLERANZ, drift_cent=v.GRENZEN,
                uebertragung_cent=v.UEBERTRAGUNG, akten={i: asdict(a) for i, a in v.AKTEN.items()},
                code={**k.plan(kurz)["code"], **{p.name: sha256(p.read_bytes()).hexdigest()
                      for p in (Path(__file__), Path(v.__file__))}})
    signatur = k.sichern(ordner/"plan.json", k.kodieren(plan))
    wahl = {u: festlegen(n, s) for u, s in UMGEBUNG.items()}
    wahl_hash = k.sichern(ordner/"auswahl.json", k.kodieren(wahl))
    ergebnis = dict(n=n, freigabe=False, empirisch=None, unabhaengig_verblindet=False,
                    plan_sha256=signatur, auswahl_sha256=wahl_hash,
                    umgebungen={u: pruefen(wahl[u], s) for u, s in UMGEBUNG.items()})
    k.sichern(ordner/"ergebnis.json", (json.dumps(ergebnis, indent=2, allow_nan=False)+"\n").encode())
    return ergebnis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--kurz", action="store_true")
    args = parser.parse_args()
    laufen(args.ausgabe, args.kurz)
