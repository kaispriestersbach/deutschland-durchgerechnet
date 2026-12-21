"""Entwicklungsversuch. Modellabgabe, Prüfdatenerzeugung und Auflösung getrennt."""
from collections import Counter
from dataclasses import asdict
from fractions import Fraction
from hashlib import sha256
import json
from random import Random
from statistics import median, mean

from .modell import (BAND, B, T, VOR, NACH, OHNE, MECHANISCH, REAKTION, STRESS,
                     brutto, panel, referenz, schocks, verlauf)
from .vergleich import ausfall, intervall, kontrast, regional, schichten

REGELN = {"ohne": OHNE, "boden": MECHANISCH, "reaktion": REAKTION, "stress": STRESS}


def mittel(ids, werte):
    if not ids or any(werte.get(i) is None for i in ids):
        return None
    return Fraction(sum(werte[i] for i in ids), len(ids))


def betroffene(zellen):
    return [i for a, _ in zellen.values() for i in a]


def zustand(jobs):
    return [brutto(jobs), sum(j.zeit for j in jobs), len(jobs),
            jobs[0].betrieb if jobs else None, jobs[0].form if jobs else None]


def abgabe(personen, seed, regionen):
    """Eingang sind nur Ausgangspersonen, künstliche Parameter und Startwert."""
    umfeld = schocks(seed, regionen)
    pfade = {k: {} for k in REGELN}
    for p in personen:
        vor = [zustand(jobs) for jobs in p.vor]
        for k, regel in REGELN.items():
            pfade[k][p.id] = vor + [zustand(jobs) for jobs in verlauf(p, seed, regel, umfeld)]
    beginn = (VOR + NACH).index(T)
    if any(pfad[i][:beginn] != pfade["ohne"][i][:beginn] for pfad in pfade.values() for i in pfad):
        raise ArithmeticError("Vorzeitiger Eingriff")
    ziele = {k: {i: reihe[-1][0] for i, reihe in pfad.items()} for k, pfad in pfade.items()}
    for reform in (False, True):
        ziele["R" + str(int(reform))] = {
            p.id: brutto(referenz(p, NACH[-1], reform)) for p in personen}
    return pfade, ziele


def pruefwelt(personen, seed):
    """Separater Endpunktgenerator mit eigener Zufallsfolge, ohne Modellprognosen."""
    rng = Random(f"ziel/{seed}")
    region = {r: rng.randint(-7, 7) for r in sorted({p.region for p in personen})}
    ohne, mit = {}, {}
    for p in personen:
        # Nur für das künstliche Ausgangspanel mit regulärem Hauptjob und teurerem Nebenjob.
        h, *neben = p.vor[-1]
        zeit = h.zeit + region[p.region] + rng.randint(-4, 4)
        satz = max(h.satz + 12, h.tarif)
        rest = h.zulage + brutto(neben)
        aus = rng.random()
        ohne[p.id] = 0 if aus < 0.08 else satz * zeit + rest
        if aus < 0.08 + 0.015 * (satz < 850):
            mit[p.id] = 0
        elif satz < 850:
            mit[p.id] = 850 * (zeit - 3) + rest
        else:
            mit[p.id] = (satz + 12 * (satz < 935)) * zeit + rest
    return ohne, mit


def aufloesen(zellen, basis, ohne, mit):
    """C = Wirkung + Drift − Wirkung im Vergleich, exakt in rationalen Cent."""
    ids = betroffene(zellen)
    c = kontrast(zellen, basis, mit)
    d = kontrast(zellen, basis, ohne)
    if c is None or d is None:
        return None
    s = sum(Fraction(len(a), len(ids)) * (mittel(b, mit) - mittel(b, ohne))
            for a, b in zellen.values())
    effekt = mittel(ids, mit) - mittel(ids, ohne)
    if c - d + s != effekt:
        raise ArithmeticError("Gewichte oder Vorzeichen prüfen")
    return dict(kontrast=c, drift=d, uebertragung=s, wirkung=effekt, fehler=c - effekt)


def gegenproben(z, basis):
    """Unabhängig berechenbare Sollwerte, auch wenn Vortrends parallel wären."""
    gruppe = set(betroffene(z))
    result = {}
    for titel, effekt, drift, uebertragung in (
        ("null", 0, 0, 0), ("positiv", 2500, 0, 0), ("negativ", -2500, 0, 0),
        ("scheinwirkung", 0, 2500, 0), ("verdeckt", 2500, 0, 2500),
        ("vorzeichenwechsel", 2500, -1500, 2000),
    ):
        ohne = {i: x + 500 + (drift if i in gruppe else 0) for i, x in basis.items()}
        mit = {i: x + (effekt if i in gruppe else uebertragung) for i, x in ohne.items()}
        werte = aufloesen(z, basis, ohne, mit)
        if (werte["kontrast"] != effekt + drift - uebertragung
                or werte["wirkung"] != effekt or werte["drift"] != drift
                or werte["uebertragung"] != uebertragung):
            raise ArithmeticError("Kunstprobe fehlgeschlagen: " + titel)
        result[titel] = werte
    return result


def sozial(pfad, ids):
    start = len(VOR) - 1
    werte = [pfad[i][-1] for i in ids]
    brutto_cent = sorted(w[0] for w in werte)
    ereignisse = Counter()
    for i in ids:
        for alt, neu in zip(pfad[i][start:], pfad[i][start+1:]):
            if alt[2] and not neu[2]:
                ereignisse["austritt"] += 1
            if not alt[2] and neu[2]:
                ereignisse["wiedereintritt"] += 1
            if neu[2] and alt[2] and neu[3] != alt[3]:
                ereignisse["direktwechsel"] += 1
            if neu[2] > 1 and alt[2] == 1:
                ereignisse["nebenjob_beginn"] += 1
    return dict(n=len(ids), stunden=mean(w[1] for w in werte),
                beschaeftigt=sum(bool(w[2]) for w in werte), mehrere=sum(w[2] > 1 for w in werte),
                anderer_betrieb=sum(bool(pfad[i][-1][2]) and pfad[i][-1][3] != pfad[i][start][3]
                                    for i in ids),
                rueckgang=sum(pfad[i][-1][0] < pfad[i][start][0] for i in ids),
                null=brutto_cent.count(0), median_cent=median(brutto_cent),
                p10_cent=brutto_cent[(len(ids)-1)//10], p90_cent=brutto_cent[(9*len(ids)-1)//10],
                ereignisse=dict(ereignisse), lebenszufriedenheit=None, arbeitsdruck=None)


def fehlervergleich(zellen, ziel, wirkung, ziele):
    ids = betroffene(zellen)
    m = {k: mittel(ids, v) for k, v in ziele.items()}
    a = mittel(ids, ziel)
    if a is None:
        return None
    ergebnis = {}
    for k in ("R1", "boden", "reaktion", "stress"):
        b = m[k] - m["R0" if k == "R1" else "ohne"]
        gruppenfehler = sum(len(g) * abs(mittel(g, ziele[k]) - mittel(g, ziel))
                            for g, _ in zellen.values()) / len(ids)
        ergebnis[k] = dict(niveau=m[k], wirkung=b, fehler_a=m[k]-a, fehler_b=b-wirkung,
                           abs_a=abs(m[k]-a), abs_b=abs(b-wirkung),
                           absolut_je_schicht_gewichtet=gruppenfehler)
    return dict(ziel_a=a, ziel_b=wirkung, R0=m["R0"], ohne=m["ohne"], modelle=ergebnis)


def vorpruefung(personen, vor, zellen, seed, ziehungen):
    placebo = schichten(personen, modus="placebo")
    trend = {}
    for m in VOR:
        werte = vor[m]
        trend[m] = dict(betroffen=mittel(betroffene(zellen), werte),
                        vergleich=sum(len(a) * mittel(b, werte) for a, b in zellen.values())
                        / len(betroffene(zellen)),
                        aenderungsabstand=kontrast(zellen, vor[VOR[0]], werte),
                        intervall=intervall(regional(zellen, vor[VOR[0]], werte),
                                            ziehungen, Random(seed)))
    return dict(verlauf=trend, placebo=kontrast(placebo, vor[VOR[0]], vor[VOR[5]]),
                n_placebo=len(betroffene(placebo)))


def versuch(seed=2015, regionen=24, ziehungen=9999):
    if type(regionen) is not int or regionen < 2:
        raise ValueError("Mindestens zwei Kunstregionen für die Rechenprobe")
    personen = list(panel(seed, regionen))
    vor = {m: {p.id: brutto(p.vor[t]) for p in personen} for t, m in enumerate(VOR)}
    basis = vor[B]
    gruppen = {k: schichten(personen, k) for k in BAND}
    z = gruppen["nah"]
    ids = betroffene(z)
    pfade, ziele = abgabe(personen, seed, regionen)
    beleg = sha256(json.dumps(ziele, sort_keys=True).encode()).hexdigest()
    # Erst jetzt Prüfwerte konstruieren. Keine personelle Verblindung.
    ohne, mit = pruefwelt(personen, seed)
    band = {k: aufloesen(g, basis, ohne, mit) for k, g in gruppen.items()}
    mittel3 = schichten(personen, modus="mittel")
    luecken = {i: (None if y == 0 else y) for i, y in mit.items()}
    verbleib = {k: ([i for i in a if mit[i]], [i for i in b if mit[i]])
                for k, (a, b) in z.items() if any(mit[i] for i in a)}
    ergebnis = dict(
        status="Nur synthetisch", freigabe=False, empirisch=None, delta_cent=None, urteil=None,
        seed=seed, regionen=regionen, ziehungen=ziehungen,
        regeln={k: asdict(v) for k, v in REGELN.items()}, abgabe_sha256=beleg,
        monate=VOR + NACH, n=len(personen), betroffen=len(ids), schichten=len(z),
        abgleich_cent=fehlervergleich(z, mit, band["nah"]["wirkung"], ziele),
        gegenproben_cent=gegenproben(z, basis),
        band_cent=band, intervall_kontrast_cent=intervall(regional(z, basis, mit),
                                                         ziehungen, Random(seed)),
        vorpruefung_cent=vorpruefung(personen, vor, z, seed, ziehungen),
        drei_monate=dict(n=len(betroffene(mittel3)), kontrast_cent=kontrast(mittel3, basis, mit)),
        nur_verbleibende=dict(n=len(betroffene(verbleib)), kontrast_cent=kontrast(verbleib, basis, mit)),
        ausfall=ausfall(z, basis, luecken),
        sozial={k: sozial(v, ids) for k, v in pfade.items()})
    return ergebnis, pfade, ids


def wiederholen(seed=2015, regionen=24, laeufe=32):
    """Simulationsfehler bei festem Ausgangspanel. Keine Unsicherheit über Parameter."""
    from math import sqrt
    from statistics import stdev
    if laeufe < 2:
        raise ValueError("Für Streuung mindestens zwei Läufe")
    personen = list(panel(seed, regionen))
    ids = set(betroffene(schichten(personen)))
    zielgruppe = [p for p in personen if p.id in ids]
    werte = {k: [] for k in REGELN}
    for nr in range(laeufe):
        start = seed + nr
        umfeld = schocks(start, regionen)
        for k, regel in REGELN.items():
            summen = 0
            for p in zielgruppe:
                *_, ziel = verlauf(p, start, regel, umfeld)
                summen += brutto(ziel)
            werte[k].append(summen / len(ids))

    def bilanz(x):
        return dict(mittel_cent=mean(x), streuung_cent=stdev(x), mcse_cent=stdev(x)/sqrt(laeufe))

    return dict(seed=seed, regionen=regionen, laeufe=laeufe,
                modelle={k: dict(niveau=bilanz(v), wirkung=bilanz(
                    [x-y for x, y in zip(v, werte["ohne"])])) for k, v in werte.items()})
