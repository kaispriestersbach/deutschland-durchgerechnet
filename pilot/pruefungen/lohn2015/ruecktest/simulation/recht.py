"""Rechtsstände als getrennte, gepaarte Standardfälle des Gruppenversuchs."""
from collections import Counter
from dataclasses import replace
from functools import lru_cache
from math import sqrt
from statistics import mean, stdev

from .haushalte import TYPEN
from .modell import NACH
from .transfers import Monat, Offen, haushalt

STICHTAGE = ("2015-01", "2015-09", "2015-10", "2015-12", "2016-01")
KALT = {"allein": 45000, "ein_elternteil": 62000, "paar_teil": 80000, "paar_voll": 80000}
STUFE = 3
MIETEN = {"basis": 0, "guenstig": 20000}


def speichere(verlaeufe):
    """Pro Monat dieselbe Reihenfolge wie im Gruppenpanel, Jobgrenzen erhalten."""
    return {m: {k: tuple(j.brutto for j in v[NACH.index(m)]) for k, v in verlaeufe.items()}
            for m in STICHTAGE}


def auswerten(laeufe, pfade, n):
    if (len(laeufe) < 2 or not n or any(len(lauf) != n for lauf in laeufe)
            or any(set(row) != set(STICHTAGE) or any(set(z) != {"ohne", *pfade}
                   for z in row.values()) for lauf in laeufe for row in lauf)):
        raise ValueError("Unvollständige Abrechnungspaare")
    ergebnisse = {}
    for monat in STICHTAGE:
        jahr, nr = map(int, monat.split("-"))
        werte = ergebnisse[monat] = {}
        # Nur gleiche Jobkombinationen komprimieren. Häufigkeiten bleiben unverändert.
        keys = ["ohne", *pfade]
        counts = [Counter(tuple(row[monat][k] for k in keys) for row in lauf) for lauf in laeufe]
        for name, vorlage in TYPEN.items():
            werte[name] = {}
            for variante, rabatt in MIETEN.items():
                typ = replace(vorlage, warm_cent=vorlage.warm_cent-rabatt)
                kalt = KALT[name]-rabatt
                werte[name][variante] = abrechnen(counts, keys, pfade, n, jahr, nr, typ, kalt)
    return dict(status="Historische Standardfälle auf Kunstprofilen", empirisch=None,
                freigabe=False, n=n, laeufe=len(laeufe), stufe=STUFE,
                mietabschlag_cent=MIETEN, monate=ergebnisse)


def abrechnen(counts, keys, pfade, n, jahr, nr, typ, kalt):
    @lru_cache(maxsize=None)
    def konto(jobs):
        return haushalt(jahr, nr, jobs, typ, kalt, STUFE)

    summen = {k: [0]*len(Monat._fields) for k in keys}
    serien = {k: [] for k in pfade}
    ausfall = []
    for lauf in counts:
        fehlt = 0
        saldo = dict.fromkeys(keys, 0)
        for kombi, gewicht in lauf.items():
            try:
                konten = [konto(jobs) for jobs in kombi]
            except Offen:
                # Gemeinsame Teilmenge für alle Pfade, auch die Referenz.
                fehlt += gewicht
                continue
            for k, werte_k in zip(keys, konten):
                saldo[k] += gewicht*werte_k.budget
                for i, wert in enumerate(werte_k):
                    summen[k][i] += gewicht*wert
        ausfall.append(fehlt)
        for k in pfade:
            serien[k].append((saldo[k]-saldo["ohne"])/(n-fehlt) if fehlt < n else None)
    konto.cache_clear()
    anzahl = n*len(counts)-sum(ausfall)
    mittel = {k: {f: z/anzahl for f, z in zip(Monat._fields, v)}
              for k, v in summen.items()} if anzahl else None
    # Das gepoolte Mittel gewichtet Läufe nach ihren gültigen Paarzahlen.
    # Standardfehler des Quotienten über unabhängige Läufe (Linearisierung).
    differenzen = {}
    for k, serie in serien.items():
        if None in serie:
            differenzen[k] = None
            continue
        delta = mittel[k]["budget"]-mittel["ohne"]["budget"]
        reste = [(v-delta)*(n-f) for v, f in zip(serie, ausfall)]
        differenzen[k] = dict(mittel=delta,
            mcse=stdev(reste)/sqrt(len(serie))/(n-mean(ausfall)))
    return dict(kalt_cent=kalt, warm_cent=typ.warm_cent, paare=anzahl, ausgeschlossen=sum(ausfall),
                       ausfall_je_lauf=ausfall, mittel_cent=mittel,
                       budget_delta_cent=differenzen,
                       gesamtwirkung_cent=None if sum(ausfall) else differenzen)
