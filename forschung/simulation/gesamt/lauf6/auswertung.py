"""Jahres- und Vierjahresergebnisse auf unveränderten Familiengewichten."""
from math import fsum

from ...finanzierung.rechnung import nahe
from ...steuer.regeln import fordere
from .rechnung import VOLL

CENT = .005


def mittel(w, ix, x):
    return fsum(w[i]*x[i] for i in ix)/fsum(w[i] for i in ix)


def gruppe(w, ix, vor, nach):
    """Erst Vorzeichen und Übergang zählen, dann nach Kernfamilien mitteln."""
    masse = fsum(w[i] for i in ix)
    plus = minus = kippt = gewinn = verlust = 0.
    halb = masse/2
    median = None
    for i in sorted(ix, key=nach.__getitem__):
        x, v = nach[i], w[i]
        halb -= v
        if median is None and halb <= 1e-10:
            median = x
        if x >= CENT:
            plus += v
        elif x <= -CENT:
            minus += v
            if vor[i] >= CENT:
                kippt += v
        if x > 0:
            gewinn += v*x
        else:
            verlust += v*x
    start = mittel(w, ix, vor)
    ende = (gewinn+verlust)/masse
    fordere(ende <= start+1e-6 and 0 <= kippt <= minus, "Richtung Umlage")
    return dict(mio=masse, vor=start, last=start-ende, nach=ende, median=median,
                gewinn=100*plus/masse, verlust=100*minus/masse,
                gleich=max(0., 100*(1-(plus+minus)/masse)), kippt=100*kippt/masse,
                gewinn_mrd=gewinn/1000, verlust_mrd=verlust/1000)


def stabil(w, ids, einzeln, mittelwerte):
    """Schnittmengen auf denselben Familien, getrennt von Spannweiten der Mittel."""
    tief = list(map(min, *(einzeln[k] for k in VOLL)))
    hoch = list(map(max, *(einzeln[k] for k in VOLL)))
    for g, ix in ids.items():
        werte = [mittelwerte[k, g]["nach"] for k in VOLL]
        masse = fsum(w[i] for i in ix)
        plus = minus = beides = 0.
        for i in ix:
            if tief[i] >= CENT:
                plus += w[i]
            elif hoch[i] <= -CENT:
                minus += w[i]
            elif tief[i] <= -CENT and hoch[i] >= CENT:
                beides += w[i]
        if g == "Gesamt":
            nahe(max(werte), min(werte), "Aufkommensgleichheit")
        yield dict(gruppe=g, minimum=min(werte), maximum=max(werte),
                   wechsel=int(min(werte) <= -CENT and max(werte) >= CENT),
                   immer_plus=100*plus/masse, immer_minus=100*minus/masse,
                   beide_zeichen=100*beides/masse,
                   mit_null=max(0., 100*(1-(plus+minus+beides)/masse)))
