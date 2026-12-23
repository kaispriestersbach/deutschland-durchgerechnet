"""Spitzenfälle der Grund- und Splittingtabelle 2022, Geld im Fall in Cent."""
from dataclasses import replace
from math import fsum

from ..bestand import Profil, lesen
from ..regeln import Fall, Person, fordere, sozial

INDEX = 100/86  # Nominallohnindex 2025/2022, auch für Gewinne nur eine Annahme
UNTEN = {1: 125000, 2: 200000}


def quelle(name):
    return [{k: int(v) for k, v in r.items()} for r in lesen("simulation/steuer/spitze/"+name+".csv")]


STEUER = quelle("steuer2022")


def klasse(r):
    return str(r["Faktor"])+"-"+str(r["Ab"])


def pareto(grenze, mittel, reste):
    """Exakte Intervallmittel eines Pareto-Rands. Restmasse p und Einkommensanteil p**(1 - 1/alpha)."""
    fordere(0 < grenze < mittel, "Offene Steuerklasse")
    exponent = grenze/mittel
    for a, b in zip(reste, reste[1:]):
        yield (mittel*(a**exponent-b**exponent)/(a-b), a-b)


def stuetzstellen(r, konstant):
    n, lo = r["Faktor"], r["Ab"]
    mu = r["ZVE"]/r["Fälle"]
    if konstant:
        return [(mu, 1.)]
    hi = next((v["Ab"] for v in STEUER if v["Faktor"] == n and v["Ab"] > lo), None)
    if not hi:
        return list(pareto(lo, mu, (1., .10, .01, .001, 0.)))
    p = (mu-lo)/(hi-lo)
    fordere(0 < p < 1, "Klassenmittel")
    return [((lo+mu)/2, 1-p), ((mu+hi)/2, p)]


def abzug(n, k):
    return (426000+24000*(k-1) if n == 1 and k else 0)+480000*n*k


def basis(f):
    """Vergleichsgröße zum zvE nach dem Kinderfreibetrag, ohne Abgeltungsteuer."""
    k = len(f.alter)+f.volljaehrig
    return sum(a.lohn+a.gewinn-sozial(a, k, "", "")[1]-3600-(123000 if a.lohn else 0)
               for a in f.erw)-abzug(len(f.erw), k)


def fall(n, k, ziel, lohn):
    x = ziel+abzug(n, k)
    for _ in range(24):
        zweit = min(x//3, 7200000) if n == 2 else 0
        a = Person(lohn=x-zweit) if lohn else Person(gewinn=x-zweit)
        paar = (a, Person(lohn=zweit)) if n == 2 else (a,)
        f = Fall(paar, (8, 12)[:k], n == 2, 125000)
        diff = ziel-basis(f)
        if diff == 0:
            return f
        x += diff
    raise ValueError("Rückrechnung zvE")


def obere(index=INDEX, konstant=False):
    """Lohnanteil in der Klasse als Anteilsziel über beide Erwachsenen, einschließlich Zweitlohn."""
    for r in STEUER:
        n = r["Faktor"]
        kinder = (.95, .03, .02) if n == 1 else (.56, .20, .24)
        yield from aufteilen(r, index, konstant, r["Lohn"]/r["Summe"], kinder)


def aufteilen(r, index, konstant, lohn, kindergewichte):
    """Einen Klassenbetrag erhalten und auf Lohn- und Gewinnfälle verteilen."""
    n = r["Faktor"]
    for j, (betrag, teil) in enumerate(stuetzstellen(r, konstant)):
        ziel = round(betrag*index*100)
        for k, kinder in enumerate(kindergewichte):
            a, b = (fall(n, k, ziel, mode) for mode in (True, False))
            # Fälle nur mit Lohn und Gewinnfälle mit etwaigem Zweitlohn.
            plus = a.brutto*(1-lohn)
            minus = b.brutto*lohn-sum(t.lohn for t in b.erw)
            p = minus/(plus+minus)
            fordere(0 < p < 1, "Unmögliche Lohnquote")
            for t, (f, quote) in enumerate(((a, p), (b, 1-p))):
                w = r["Fälle"]/1e6*teil*kinder*quote
                yield Profil(f"S{klasse(r)}-{j}-{k}-{t}", f, w, klasse(r), ziel,
                             4800*n+1200*k, 53000*n, spitze=True)


def kapital(f):
    return sum(a.kapital for a in f.erw)


def ertrag(h, x):
    # Bei der Spitze wie bisher Zuordnung zum ersten Erwachsenen. Sonst hälftig bei Paaren.
    f = h.fall
    anteil = x//2 if len(f.erw) == 2 and not h.spitze else 0
    erw = tuple(replace(a, kapital=y) for a, y in zip(f.erw, (x-anteil, anteil)))
    return replace(h, fall=replace(f, erw=erw))


def mit_kapital(daten, index=INDEX, bindung=True, niveau=1.):
    """Pro Steuerklasse identische Trefferzahl und Bemessungssumme, frei auf Finanzränge verteilt."""
    for r in STEUER:
        gruppe = [h for h in daten if h.zelle == klasse(r)]
        ziel = r["Kapitalfälle"]/1e6
        # Konkave Wahrscheinlichkeit. Die Steuerbasis verteilt sich auf die Bezieher.
        faktoren = [(h.fall.geld/1e7)**.5 if bindung else 1. for h in gruppe]
        l, u = 0., 1/min(faktoren)
        for _ in range(55):
            c = (l+u)/2
            if fsum(h.w*min(1., c*t) for h, t in zip(gruppe, faktoren)) < ziel:
                l = c
            else:
                u = c
        q = [min(1., u*t) for t in faktoren]
        norm = fsum(h.w*p*t*t for h, p, t in zip(gruppe, q, faktoren))
        betrag = r["Steuer32d"]*index*niveau*4*100/1e6/norm
        for h, p, t in zip(gruppe, q, faktoren):
            if p < 1-1e-12:
                yield replace(h, w=h.w*(1-p))
            x = round(betrag*t*t)+100000*r["Faktor"]
            yield ertrag(replace(h, id=h.id+"K", w=h.w*p), x)
