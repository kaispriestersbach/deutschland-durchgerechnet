"""Erwartete Zahlungen im Modell. Keine beobachteten Anträge oder Bescheide."""
from typing import NamedTuple

from .abgaben import rund

LEISTUNGEN = ("alg2", "wohngeld", "kinderzuschlag")
# Orientierung an Tabelle 2, Bruckmeier und Wiemers (SOEP 2013). Siehe Bezug.md.
QUOTEN = dict(alg2=569, wohngeld=134, kinderzuschlag=118)
ANKER_CENT = dict(alg2=63100, wohngeld=8800, kinderzuschlag=24200)
SZENARIEN = {
    "voll": dict(name="Vollständiger Bezug", promille=dict.fromkeys(LEISTUNGEN, 1000)),
    "konstant": dict(name="Feste Quoten nach Leistung", promille=QUOTEN),
    "betrag": dict(name="Bezug steigt mit dem Anspruch", promille=QUOTEN, anker_cent=ANKER_CENT),
    "hoch": dict(name="Höherer Bezug", promille=dict(alg2=660, wohngeld=500, kinderzuschlag=500)),
    "kein": dict(name="Kein Bezug der drei Leistungen", promille=dict.fromkeys(LEISTUNGEN, 0)),
}


class Erwartung(NamedTuple):
    # Geld in Tausendstel Cent, Wahrscheinlichkeiten in Promille.
    alg2: int
    wohngeld: int
    kinderzuschlag: int
    p_alg2: int
    p_wohngeld: int
    p_kinderzuschlag: int
    unter_bedarf: int
    luecke: int


def quote(szenario, leistung, cent):
    if szenario not in SZENARIEN or leistung not in LEISTUNGEN or type(cent) is not int or cent < 0:
        raise ValueError("Szenario, Leistung oder Betrag ungültig")
    if not cent:
        return 0
    regel = SZENARIEN[szenario]
    q = regel["promille"][leistung]
    if "anker_cent" not in regel:
        return q
    # Im Stresstest sind die Chancen proportional zur Höhe des Modellanspruchs.
    return rund(1000*q*cent, q*cent+(1000-q)*regel["anker_cent"][leistung])


def erwartung(konto, szenario):
    """Gemeinsame Zugangsschwelle, bei Doppelanspruch KiZ nur mit Wohngeld."""
    a, w, k = (getattr(konto, f) for f in LEISTUNGEN)
    if a and (w or k):
        raise ValueError("Unvereinbare Leistungswege")
    pa, pw, pk = (quote(szenario, f, getattr(konto, f)) for f in LEISTUNGEN)
    if w and k:
        pk = min(pk, pw)
    # Nichtlineare Kennzahlen je möglichem Zahlungszustand vor der Mittelung.
    ohne = konto.bedarf-konto.netto-konto.kindergeld
    gemeinsam = min(pw, pk)
    zustaende = ((1000-pa-max(pw, pk), 0), (pa, a), (pw-gemeinsam, w),
                 (pk-gemeinsam, k), (gemeinsam, w+k))
    unter = sum(p for p, zahlung in zustaende if zahlung < ohne)
    luecke = sum(p*max(0, ohne-zahlung) for p, zahlung in zustaende)
    return Erwartung(pa*a, pw*w, pk*k, pa, pw, pk, unter, luecke)


def statistik(summen, faelle, n, voll):
    """Quote unter Berechtigten getrennt vom mittleren Geldfluss über alle Paare."""
    bezahlt = {}
    werte = {}
    for i, f in enumerate(LEISTUNGEN):
        bezahlt[f] = summen[i]/(1000*n)
        werte[f] = dict(berechtigte=faelle[i], bezug_erwartet=summen[i+3]/1000,
                        quote_prozent=summen[i+3]/(10*faelle[i]) if faelle[i] else None)
    ausfall = sum(voll[f]-bezahlt[f] for f in LEISTUNGEN)
    mittel = dict(voll, **bezahlt, verfuegbar=voll["verfuegbar"]-ausfall, budget=voll["budget"]-ausfall)
    return mittel, dict(leistungen=werte, nicht_bezogen_cent=ausfall,
                        unter_bedarf_prozent=summen[6]/(10*n), luecke_cent=summen[7]/(1000*n))
