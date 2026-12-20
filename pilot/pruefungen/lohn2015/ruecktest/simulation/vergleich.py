"""Auswertung beobachtbarer Monatsbeträge, ohne Zugriff auf die Modellpfade."""
from collections import defaultdict
from fractions import Fraction
from math import ceil, sqrt
from random import Random
from statistics import mean, stdev

from .modell import zuteilung


def schichten(personen, band="nah", modus="B"):
    zellen = defaultdict(lambda: [[], []])
    for p in personen:
        arm, zelle = zuteilung(p, band, modus)
        if arm in ("betroffen", "vergleich"):
            zellen[zelle][int(arm == "vergleich")].append(p.id)
    return {k: v for k, v in zellen.items() if v[0]}


def regional(zellen, basis, ziel):
    """Je Region gewichteter Zähler und ursprünglicher Nenner, nie vollständige Fälle filtern."""
    summen = defaultdict(Fraction)
    n = defaultdict(int)
    for (r, _, _), (a, b) in zellen.items():
        if not b or any(basis.get(i) is None or ziel.get(i) is None for i in a + b):
            return None
        summen[r] += sum(ziel[i] - basis[i] for i in a)
        summen[r] -= Fraction(len(a), len(b)) * sum(ziel[i] - basis[i] for i in b)
        n[r] += len(a)
    return [(summen[r], n[r]) for r in sorted(n)] or None


def kontrast(zellen, basis, ziel):
    teile = regional(zellen, basis, ziel)
    if not teile:
        return None
    return sum(s for s, _ in teile) / sum(n for _, n in teile)


def ausfall(zellen, basis, ziel):
    """Kippgerade bei konstantem angenommenem fehlenden Mittel je Arm."""
    zeilen = []
    for k, (a, b) in sorted(zellen.items()):
        for name, ids in (("betroffen", a), ("vergleich", b)):
            zeilen.append(dict(schicht=k, arm=name, n=len(ids),
                               null=sum(ziel.get(i) == 0 for i in ids),
                               fehlt=sum(ziel.get(i) is None for i in ids)))
    n = sum(len(a) for a, _ in zellen.values())
    leer = sum(len(a) for a, b in zellen.values() if not b)
    result = dict(zellen=zeilen, ohne_vergleich=leer, anteil=leer / n if n else None,
                  kontrast_cent=kontrast(zellen, basis, ziel), szenario=None)
    if leer or not n:
        return result
    null = {i: ziel.get(i) or 0 for paar in zellen.values() for arm in paar for i in arm}
    c = kontrast(zellen, basis, null)
    if c is None:
        return result
    anteile = [sum(Fraction(len(paar[0]), n * len(paar[g])) *
                   sum(ziel.get(i) is None for i in paar[g]) for paar in zellen.values())
               for g in (0, 1)]
    a, b = anteile
    result["szenario"] = dict(achse_cent=c, faktor_betroffen=a, faktor_vergleich=-b,
                              kippwert_betroffen_bei_vergleich_null_cent=-c/a if a and c <= 0 else None,
                              kippwert_vergleich_bei_betroffen_null_cent=c/b if b and c >= 0 else None)
    return result


def intervall(teile, wiederholungen, rng):
    """Ganze Regionen mit Zurücklegen. Empirische inverse Verteilungsfunktion."""
    if not teile or len(teile) < 2:
        return None
    if wiederholungen < 80 or any(n <= 0 for _, n in teile):
        raise ValueError("Bootstrap-Plan prüfen")
    werte = []
    daten = [(float(s), n) for s, n in teile]
    for _ in range(wiederholungen):
        zaehler, nenner = 0.0, 0
        for s, n in rng.choices(daten, k=len(daten)):
            zaehler += s
            nenner += n
        werte.append(zaehler / nenner)
    werte.sort()
    return tuple(werte[ceil(q * wiederholungen / 80) - 1] for q in (1, 79))


def praezision(seed, regionen=24, laeufe=2000, ziehungen=399, schritt=2500, gemeinsam=0):
    """Eigenständiger Belastungstest an erfundenen regionalen Differenzen in Cent."""
    if laeufe < 2 or regionen < 2 or schritt <= 0 or gemeinsam < 0:
        raise ValueError("Unzulässige Versuchsgröße")
    rng, boot = Random(f"test/{seed}"), Random(f"boot/{seed}")
    fehler, breiten = [], []
    treffer = {d: 0 for d in (-schritt, 0, schritt)}
    for _ in range(laeufe):
        schock = rng.gauss(0, gemeinsam)
        teile = []
        for r in range(regionen):
            n = 6 * (4 + r % 3)
            diff = rng.gauss(0, 4000) + schock
            teile.append((diff * n, n))
        lo, hi = intervall(teile, ziehungen, boot)
        fehler.append(sum(s for s, _ in teile) / sum(n for _, n in teile))
        breiten.append((hi - lo) / 2)
        # Konstante Verschiebung aller regionalen Differenzen verschiebt beide Quantile.
        for d in treffer:
            treffer[d] += int(lo + d > 0 or hi + d < 0)

    def rate(zahl):
        p = zahl / laeufe
        return dict(anteil=p, mcse=sqrt(p * (1 - p) / laeufe))

    return dict(laeufe=laeufe, ziehungen=ziehungen, regionen=regionen,
                gemeinsame_streuung_cent=gemeinsam, testschritt_cent=schritt,
                verzerrung_cent=mean(fehler), mcse_mittel_cent=stdev(fehler) / sqrt(laeufe),
                halbbreite_cent=mean(breiten), mcse_halbbreite_cent=stdev(breiten) / sqrt(laeufe),
                innerhalb_testschritt=rate(sum(b <= schritt for b in breiten)),
                abdeckung=rate(laeufe - treffer[0]),
                ablehnung_je_wirkung_cent={str(d): rate(k) for d, k in treffer.items()})
