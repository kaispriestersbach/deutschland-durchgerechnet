"""Entropiegewichtung mit festen Strukturgruppen und festgehaltenen Spitzenfällen."""
from collections import defaultdict
from dataclasses import replace
from math import exp, fsum

from ..bestand import FAMILIEN
from ..regeln import fordere


def loesen(matrix, seite):
    """Gauß-Elimination mit Spaltenpivot im jeweils aktiven Gleichungssystem."""
    n = len(seite)
    a = [list(zeile)+[wert] for zeile, wert in zip(matrix, seite)]
    for i in range(n):
        k = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[k], a[i] = a[i], a[k]
        fordere(abs(a[i][i]) > 1e-14, "Lineare Abhängigkeit der Vorgaben")
        for j in range(i+1, n):
            faktor = a[j][i]/a[i][i]
            for k in range(i, n+1):
                a[j][k] -= faktor*a[i][k]
    x = [0.]*n
    for i in reversed(range(n)):
        x[i] = (a[i][-1]-fsum(a[i][j]*x[j] for j in range(i+1, n)))/a[i][i]
    return x


def kalibrieren(profile, merkmale, ziele, *, nur_freie=False, begrenzen=False, reserve=None):
    """Newton-Schritte im Dualproblem. Strukturgewichte in jedem Schritt normieren."""
    n = len(ziele)
    fordere(len(merkmale) == len(profile) and all(len(x) == n for x in merkmale), "Vorgaben")
    # Bereits mit anderen Einheiten verbundene Profilteile bleiben fest.
    if reserve is not None:
        fest = [reserve.get(h.id, 0.) for h in profile]
        fordere(all(0 <= v < h.w and not (v and h.spitze) for h, v in zip(profile, fest)),
                "Unzulässige Gewichtsreserve")
        ziele = [z-fsum(w*x for w, x in zip(fest, sp)) for z, sp in zip(ziele, zip(*merkmale))]
    rest, gruppen = dict(FAMILIEN), defaultdict(list)
    for i, h in enumerate(profile):
        if h.spitze:
            rest[h.gruppe] -= h.w
        else:
            gruppen[h.gruppe].append(i)
            if reserve is not None:
                rest[h.gruppe] -= fest[i]
    fordere(gruppen.keys() == rest.keys() and min(rest.values()) > 0, "Fehlende Familienzelle")
    # Beträge und Anzahlen auf vergleichbare Einheiten bringen.
    skalen = [max(1., max(map(abs, sp))) for sp in zip(*merkmale)]
    x = [tuple((j, v/skalen[j]) for j, v in enumerate(row) if v) for row in merkmale]
    ziel = [v/d for v, d in zip(ziele, skalen)]
    toleranz = [max(1., v)/d for v, d in zip(ziele, skalen)]

    def schritt(w, hesse=False):
        g = ziel.copy()
        a = [[0.]*n for _ in range(n)]
        for i, skalar in enumerate(w):
            for j, y in x[i]:
                g[j] -= skalar*y
        if hesse:
            for gruppe, ids in gruppen.items():
                mittel = [0.]*n
                for i in ids:
                    for j, y in x[i]:
                        t = w[i]*y
                        mittel[j] += t
                        for k, z in x[i]:
                            a[j][k] += t*z
                for j, t in enumerate(mittel):
                    for k, z in enumerate(mittel):
                        a[j][k] -= t*z/rest[gruppe]
        return max(abs(v/d) for v, d in zip(g, toleranz)), a, g

    w = [h.w for h in profile]
    if reserve is not None:
        w = [v-u for v, u in zip(w, fest)]
    for _ in range(45):
        fehler, hesse, g = schritt(w, True)
        if fehler < 1e-10:
            fordere(min(w) > 0, "Gewicht ist nicht positiv")
            if reserve is not None:
                w = [v+u for v, u in zip(w, fest)]
            return tuple(replace(h, w=v) for h, v in zip(profile, w))
        richtung = loesen(hesse, g)
        neigung = [fsum(richtung[j]*v for j, v in row) for row in x]
        # Fixe Fälle werden nicht bewegt. Bei weit aufgefächerten Spitzen
        # dürfen ihre hohen Einkommen die Schrittweite nicht verkleinern.
        aktiv = (neigung[i] for ids in gruppen.values() for i in ids) if nur_freie else neigung
        # Beim Lösen der Steuerklassen dürfen verschwindend kleine
        # Milliardeneinkommen alle anderen Schritte nicht blockieren.
        skala = max(1., max(aktiv)) if begrenzen else max(map(abs, aktiv))
        schrittweite = min(1., 5/skala)
        for _ in range(25):
            neu = w.copy()
            for gruppe, ids in gruppen.items():
                for i in ids:
                    exponent = neigung[i]*schrittweite
                    neu[i] *= exp(max(-24., exponent) if begrenzen else exponent)
                faktor = rest[gruppe]/fsum(neu[i] for i in ids)
                for i in ids:
                    neu[i] *= faktor
            if schritt(neu)[0] < fehler:
                w = neu
                break
            schrittweite /= 2
        else:
            raise ValueError(f"Ziele unverträglich, Fehler {fehler:g}")
    raise ValueError(f"Keine Konvergenz, Fehler {fehler:g}")
