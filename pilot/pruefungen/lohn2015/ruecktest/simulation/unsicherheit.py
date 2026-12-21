"""Intervallvergleich mit bekannter Wahrheit. Alle Beträge in Cent, keine Echtdaten."""
import argparse
from dataclasses import asdict, dataclass
import json
from math import isfinite, sqrt
from pathlib import Path
from random import Random
from statistics import mean, stdev

from .vergleich import intervall

GEWICHTE = (24, 30, 36) * 8
METHODEN = ("bootstrap", "region_t", "block_t")
WIRKUNGEN = (-2500, 0, 2500)
# Zweiseitige 97,5-Prozent-Intervalle, Quantile bei 0,9875.
T = {23: 2.397875064657098, 7: 2.841244248588199}


@dataclass(frozen=True)
class Plan:
    basis: str = "regional"
    gemeinsam: bool = False
    tausch: bool = False
    ausfall: bool = False
    drift: int = 0
    uebertragung: int = 0


FAELLE = {
    "regional": Plan(),
    "betrieb": Plan("betrieb"),
    "branche": Plan("branche"),
    "gemeinsam": Plan(gemeinsam=True),
    "messfehler": Plan(tausch=True),
    "ausfall": Plan(ausfall=True),
    "trend": Plan(drift=-1500, uebertragung=2000),
    "kombiniert": Plan("branche", True, True, True, -1500, 2000),
}


def grenzen(intervall_cent, drift, uebertragung):
    """Hülle über alle Kombinationen der beiden geschlossenen Annahmebereiche."""
    if any(x is None for x in (intervall_cent, drift, uebertragung)):
        return None
    for paar in (intervall_cent, drift, uebertragung):
        if (len(paar) != 2 or not all(type(v) in (float, int) and isfinite(v) for v in paar)
                or paar[1] < paar[0]):
            raise ValueError("Unzulässige Grenzen")
    lo = intervall_cent[0]-drift[1]+uebertragung[0]
    hi = intervall_cent[1]-drift[0]+uebertragung[1]
    richtung = "positiv" if lo > 0 else "negativ" if hi < 0 else None
    return dict(unten_cent=lo, oben_cent=hi, richtung=richtung)


def sperren(plan, methode):
    """Nur bekannte Strukturfehler im Versuch. Keine Prüfung anhand der Zielwerte."""
    if methode not in METHODEN or plan.basis not in ("regional", "betrieb", "branche"):
        raise ValueError("Unbekannte Gruppierung oder Methode")
    gruende = []
    if plan.basis == "branche" and methode != "block_t":
        gruende.append("Abhängigkeit zwischen Regionen derselben Branche")
    if plan.gemeinsam:
        gruende.append("Gemeinsame Störung über alle Gruppen")
    if plan.tausch:
        gruende.append("Fehlerhafte Gruppenzuordnung")
    if plan.ausfall:
        gruende.append("Selektiver Ausfall nach unbeobachteter Änderung")
    if plan.drift or plan.uebertragung:
        gruende.append("Trendunterschied oder Übertragung auf die Vergleichsgruppe")
    return gruende


def wirkungsbereich(plan, methode, intervall_cent, drift, uebertragung):
    """Sperrt die synthetische Richtungsdiagnose bei bekannten Strukturfehlern."""
    gruende = sperren(plan, methode)
    if gruende:
        return None
    return grenzen(intervall_cent, drift, uebertragung)


def intervalle(y, ziehungen, rng):
    """24 beobachtete Regionalkontraste, drei pro Branchenblock, feste Ausgangsgewichte."""
    if len(y) != len(GEWICHTE) or not all(isfinite(x) for x in y):
        raise ValueError("24 vollständige Regionalkontraste erforderlich")
    teile = [(x*n, n) for x, n in zip(y, GEWICHTE)]
    gesamt = sum(GEWICHTE)
    wert = sum(z for z, _ in teile)/gesamt
    # Linearisierter Standardfehler des gewichteten Mittels mit G/(G−1).
    se = sqrt(24/23*sum((z-wert*n)**2 for z, n in teile))/gesamt
    bloecke = [sum(z for z, _ in teile[i:i+3])/90 for i in range(0, 24, 3)]
    hb = T[7]*stdev(bloecke)/sqrt(8)
    return wert, dict(bootstrap=intervall(teile, ziehungen, rng),
                      region_t=(wert-T[23]*se, wert+T[23]*se), block_t=(wert-hb, wert+hb))


def transformation(plan, wahr, schock):
    """Gleiche Verschiebung und positiver Faktor in jeder Region. Siehe Unsicherheit.md."""
    faktor = .6 if plan.tausch else 1.
    selektion = 4000/3 if plan.ausfall else 0
    lage = wahr + plan.drift - plan.uebertragung + selektion
    if plan.gemeinsam:
        lage += schock
    return faktor, faktor*lage


def ziehen(seed, laeufe, ziehungen):
    # Der erste und vierte Fall verwenden die Zufallsfolgen von vergleich.praezision.
    rng = Random(f"test/{seed}")
    extra = Random(f"betrieb/{seed}")
    boot = {name: Random(f"boot/{seed}") for name in ("regional", "betrieb", "branche")}
    for _ in range(laeufe):
        gemeinsam = rng.gauss(0, 1200)
        regional = [rng.gauss(0, 4000) for _ in GEWICHTE]
        betrieb = [x+sum(extra.gauss(0, 3000) for _ in range(6))/6 for x in regional]
        branchen = [extra.gauss(0, 3000) for _ in range(8)]
        branche = [x+branchen[i//3] for i, x in enumerate(betrieb)]
        daten = dict(regional=regional, betrieb=betrieb, branche=branche)
        yield gemeinsam, {k: intervalle(y, ziehungen, boot[k]) for k, y in daten.items()}


def quote(zahl, n):
    p = zahl/n
    return p, sqrt(p*(1-p)/n)


def bilanz(werte, wahr, plan, methode):
    n = len(werte)
    deckung, mc_deckung = quote(sum(lo <= wahr <= hi for _, lo, hi in werte), n)
    ablehnung, mc_test = quote(sum(lo > 0 or hi < 0 for _, lo, hi in werte), n)
    verkehrt = None
    if wahr:
        verkehrt = sum(hi < 0 if wahr > 0 else lo > 0 for _, lo, hi in werte)/n
    fehler = [x-wahr for x, _, _ in werte]
    return dict(n=n, abdeckung=deckung, mcse_abdeckung=mc_deckung, ablehnung=ablehnung,
                mcse_ablehnung=mc_test, falsche_richtung=verkehrt,
                halbbreite_cent=mean((hi-lo)/2 for _, lo, hi in werte),
                bias_cent=mean(fehler), mcse_bias_cent=stdev(fehler)/sqrt(n),
                sperrgruende=sperren(plan, methode), freigabe=False)


def vergleich(seed=2015, laeufe=2000, ziehungen=9999):
    if (any(type(x) is not int for x in (seed, laeufe, ziehungen))
            or laeufe < 2 or ziehungen < 80):
        raise ValueError("Ganzzahliger Plan mit mindestens zwei Läufen und 80 Ziehungen nötig")
    lose = list(ziehen(seed, laeufe, ziehungen))
    versuche = {}
    for name, plan in FAELLE.items():
        versuche[name] = {}
        for wahr in WIRKUNGEN:
            reihen = {k: [] for k in METHODEN}
            for schock, daten in lose:
                wert, bereiche = daten[plan.basis]
                # Positive affine Transformationen kommutieren mit allen drei Intervallen.
                a, b = transformation(plan, wahr, schock)
                for k, (lo, hi) in bereiche.items():
                    reihen[k].append((a*wert+b, a*lo+b, a*hi+b))
            resultate = versuche[name][str(wahr)] = {}
            for k, werte in reihen.items():
                bericht = resultate[k] = bilanz(werte, wahr, plan, k)
                paar = [int(a <= wahr <= b)-int(c <= wahr <= d)
                        for (_, a, b), (_, c, d) in zip(werte, reihen["bootstrap"])]
                bericht["mehrabdeckung"] = mean(paar)
                bericht["mcse_mehrabdeckung"] = stdev(paar)/sqrt(laeufe)
    return dict(seed=seed, laeufe=laeufe, ziehungen=ziehungen, abdeckung_soll=.975,
                regionen=24, branchen=8, betriebe_je_region=6, gewichte=GEWICHTE,
                plaene={k: asdict(p) for k, p in FAELLE.items()}, versuche=versuche,
                sensitivitaet=dict(eng=grenzen((1000, 2000), (-500, 500), (0, 500)),
                                   weit=grenzen((1000, 2000), (-2000, 2000), (0, 1500)),
                                   offen=grenzen((1000, 2000), None, (0, 500)),
                                   gemeinsam=wirkungsbereich(FAELLE["gemeinsam"], "block_t",
                                                              (1000, 2000), (0, 0), (0, 0))),
                empirisch=None, freigabe=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, help="JSON-Datei, sonst Standardausgabe")
    parser.add_argument("--kurz", action="store_true", help="Nur technischer Test mit 20 Läufen")
    parser.add_argument("--seed", type=int, default=2015)
    args = parser.parse_args()
    daten = vergleich(args.seed, 20, 99) if args.kurz else vergleich(args.seed)
    text = json.dumps(daten, indent=2, ensure_ascii=False, allow_nan=False)
    if args.ausgabe:
        args.ausgabe.parent.mkdir(parents=True, exist_ok=True)
        args.ausgabe.write_text(text+"\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
