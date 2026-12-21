"""Erkennbarkeit und Prognosefehler im künstlichen Acht-Block-Versuch, Geld in Cent."""
import argparse
from bisect import bisect_left
import json
from math import ceil, erf, exp, floor, gamma, isfinite, log, sqrt
from pathlib import Path
from random import Random
from statistics import NormalDist

from .unsicherheit import FAELLE, GEWICHTE, T, sperren

ALPHA = .025
ZIEL = .8
TEST = 2500
DESIGNS = ("regional", "betrieb", "branche", "gemeinsam")
# Quantile t(7) bei 0,9875 und 0,99. Beide Verfahren vollständig berichten.
KRITISCH = {"standard": T[7], "strenger": 2.9979515668685277}
KURVEN = len(DESIGNS)*(4*len(KRITISCH)+2)
NORMAL = NormalDist()


def streuung(name):
    """Standardfehler ohne und mit dem für alle Blöcke gemeinsamen Schock."""
    if name not in DESIGNS:
        raise ValueError("Keine begründete Normalrechnung für diesen Fall")
    plan = FAELLE[name]
    gewichte = GEWICHTE[:3]
    region = 4000**2 + (3000**2/6 if plan.basis in ("betrieb", "branche") else 0)
    block = region*sum(w*w for w in gewichte)/sum(gewichte)**2
    if plan.basis == "branche":
        block += 3000**2
    return sqrt(block/8), sqrt(block/8 + (1200**2 if plan.gemeinsam else 0))


def teststaerke(kritisch, innen, gesamt, schritte=400):
    """Unabhängige Integration über die Chi(7)-Dichte mittels Simpson-Regel."""
    if schritte < 40 or schritte % 2:
        raise ValueError("Gerade Anzahl von Teilintervallen erforderlich")
    h = 14/schritte
    norm = h/3/(2**2.5*gamma(3.5))
    quadratur = []
    for i in range(schritte+1):
        x = i*h
        faktor = 1 if i in (0, schritte) else (4 if i % 2 else 2)
        quadratur.append((kritisch*innen*x/sqrt(7), norm*faktor*x**6*exp(-x*x/2)))

    def staerke(d):
        return sum(w*NORMAL.cdf((d-b)/gesamt) for b, w in quadratur)

    return staerke


def soll(kritisch, innen, gesamt, schritte=400):
    staerke = teststaerke(kritisch, innen, gesamt, schritte)
    lo, hi = 0., 20*gesamt
    for _ in range(42):
        mitte = (lo+hi)/2
        if staerke(mitte) < ZIEL:
            lo = mitte
        else:
            hi = mitte
    return dict(fehlalarm_soll=2*staerke(0), staerke_soll=staerke(TEST), mde_soll_cent=hi)


def anteil(k, n, eps):
    p = k/n
    return dict(anteil=p, unten=max(0., p-eps), oben=min(1., p+eps), mcse=sqrt(p*(1-p)/n))


def quantil(sortiert, p):
    if not 0 < p <= 1:
        raise ValueError("Quantil außerhalb des auswertbaren Bereichs")
    return sortiert[ceil(len(sortiert)*p)-1]


def entscheidung(gruende, alarm_oben, mde_oben, breite_oben):
    """Nur eine bedingte Planungsgrenze. Ein ganzzahliger Cent muss die Schwellen übersteigen."""
    if (any(type(x) not in (int, float) or not isfinite(x) or x < 0
            for x in (alarm_oben, mde_oben, breite_oben)) or alarm_oben > 1):
        raise ValueError("Unvollständige oder ungültige Entscheidungsgrenzen")
    sperre = list(gruende)
    if alarm_oben > ALPHA:
        sperre.append("Obergrenze der simulierten Fehlalarmquote über 2,5 %")
    grenze = None if sperre else floor(max(mde_oben, breite_oben))+1
    return dict(sperrgruende=sperre, planungsgrenze_cent=grenze)


def verfahren(name, kritisch, fehler, skalen, eps):
    innen, gesamt = streuung(name)
    n = len(fehler)
    breiten = [kritisch*innen*s for s in skalen]
    # Ausschluss der Null in der richtigen Richtung bei d > H − E bzw. d > H + E.
    plus = sorted(h-e for h, e in zip(breiten, fehler))
    minus = sorted(h+e for h, e in zip(breiten, fehler))
    alarm = anteil(sum(abs(e) > h for h, e in zip(breiten, fehler)), n, eps)
    breiten.sort()

    def mde(p):
        return max(quantil(plus, p), quantil(minus, p))

    band = [mde(ZIEL-eps), mde(ZIEL+eps)]
    breite = quantil(breiten, 1-ALPHA+eps)
    pos = anteil(bisect_left(plus, TEST), n, eps)
    neg = anteil(bisect_left(minus, TEST), n, eps)
    referenz = soll(kritisch, innen, gesamt)
    gruende = sperren(FAELLE[name], "block_t")
    if (not band[0] <= referenz["mde_soll_cent"] <= band[1]
            or not alarm["unten"] <= referenz["fehlalarm_soll"] <= alarm["oben"]
            or any(not x["unten"] <= referenz["staerke_soll"] <= x["oben"] for x in (pos, neg))):
        gruende.append("Mathematische Gegenprobe außerhalb der Simulationsgrenzen")
    status = entscheidung(gruende, alarm["oben"], band[1], breite)
    return dict(kritisch=kritisch, fehlalarm=alarm, mde_cent=mde(ZIEL), mde_band_cent=band,
                teststaerke_plus=pos, teststaerke_minus=neg,
                halbbreite_q975_cent=quantil(breiten, 1-ALPHA), halbbreite_q975_oben_cent=breite,
                **referenz, **status)


def prognose(sd, vorher, nachher, eps):
    """Unabhängige Wiederholung bei gleicher Wirkung. Beide Vorhersagen vor dem neuen Schock."""
    n = len(nachher)
    optimal = [sd*x for x in nachher]
    fortschreibung = [sd*(x-y) for x, y in zip(nachher, vorher)]
    return dict(oracle_rmse_cent=sd, fortschreibung_rmse_cent=sd*sqrt(2),
                oracle_halbbreite_cent=sd*NORMAL.inv_cdf(1-ALPHA/2),
                oracle_treffer=anteil(sum(abs(x) <= TEST for x in optimal), n, eps),
                fortschreibung_treffer=anteil(sum(abs(x) <= TEST for x in fortschreibung), n, eps),
                oracle_treffer_soll=erf(TEST/(sd*sqrt(2))),
                fortschreibung_treffer_soll=erf(TEST/(2*sd)))


def vergleich(seed=2015, laeufe=300000):
    if type(seed) is not int or type(laeufe) is not int or laeufe < 10000:
        raise ValueError("Ganzzahliger Startwert und mindestens 10.000 Läufe nötig")
    eps = sqrt(log(2*KURVEN/.05)/(2*laeufe))
    rng = Random(f"grenzen/{seed}")
    vorher = [rng.gauss(0, 1) for _ in range(laeufe)]
    nachher = [rng.gauss(0, 1) for _ in range(laeufe)]
    skalen = [sqrt(rng.gammavariate(3.5, 2)/7) for _ in range(laeufe)]
    faelle = {}
    for name in DESIGNS:
        innen, sd = streuung(name)
        fehler = [sd*x for x in vorher]
        tests = {k: verfahren(name, c, fehler, skalen, eps) for k, c in KRITISCH.items()}
        faelle[name] = dict(se_innen_cent=innen, se_gesamt_cent=sd, verfahren=tests,
                            prognose=prognose(sd, vorher, nachher, eps))
    offen = {k: sperren(v, "block_t") for k, v in FAELLE.items() if k not in DESIGNS}
    return dict(seed=seed, laeufe=laeufe, alpha_max=ALPHA, teststaerke_min=ZIEL, test_cent=TEST,
                mc_abdeckung=.95, kurven=KURVEN, mc_radius=eps, faelle=faelle, ausgeschlossen=offen,
                relevanzgrenze_cent=None, empirisch=None, freigabe=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, help="JSON-Datei, sonst Standardausgabe")
    parser.add_argument("--kurz", action="store_true", help="Technische Probe mit 10.000 Läufen")
    parser.add_argument("--seed", type=int, default=2015)
    args = parser.parse_args()
    daten = vergleich(args.seed, 10000) if args.kurz else vergleich(args.seed)
    text = json.dumps(daten, indent=2, ensure_ascii=False, allow_nan=False)
    if args.ausgabe:
        args.ausgabe.parent.mkdir(parents=True, exist_ok=True)
        args.ausgabe.write_text(text+"\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
