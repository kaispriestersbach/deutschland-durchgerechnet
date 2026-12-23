"""Feste Fälle je Lauf, Wirkung gegenüber dem zugehörigen Ausgangszustand."""
from math import fsum

from ..bestand import lesen
from ..bezug.vergleich import gruppenlauf, index
from ..regeln import FELDER, fordere
from .modell import MASSE, antragsmodell, einkommen, gemeinsam
from .steuerfall import mit_kapital, obere

PROBEN = {
    "locker": dict(rho=.40),
    "eng": dict(rho=.75),
    "halb": dict(niveau=.5),
    "mehr": dict(niveau=1.5),
    "mittel": dict(konstant=True),
    "index": dict(index=1.10),
    "fein": dict(stufen=512),
}


def uebergang():
    """§ 32d ersetzen, unterhalb der Klassen noch keine Änderung."""
    unten = tuple(h for h in einkommen() if not h.spitze)
    return unten+tuple(mit_kapital(list(obere()), bindung=False))


def schritte(neu, original):
    """Erneute Rechnung des letzten Laufs, dann in ausgewiesener Reihenfolge umstellen."""
    q = antragsmodell()
    vorher = index(lesen("simulation/steuer/bezug/ergebnisse/vergleich.csv"))
    alt = index(original)
    steuer = index(gruppenlauf(einkommen(), q))
    ertraege = index(gruppenlauf(uebergang(), q))
    vermoegen = index(gruppenlauf(gemeinsam(bindung=False), q))
    for r in neu:
        i = r["partei"], r["gruppe"]
        a, b = alt[i], vorher[i]
        for k in ("netto", "gewicht", "saldo", "staat", *FELDER):
            fordere(abs(a[k]-float(b[k])) < 1e-6, "Voriger Lauf verändert "+str((i, k)))
        fordere(float(b["ifo"]) == r["ifo"], "Vergleichswert verändert")
        x, y = a["saldo"], r["saldo"]
        s, t, v = (z[i]["saldo"] for z in (steuer, ertraege, vermoegen))
        delta = {k: r[k]-a[k] for k in FELDER}
        fordere(abs(fsum(delta.values())-(y-x)) < 1e-6, "Kontensumme")
        yield dict(partei=i[0], gruppe=i[1], vorher=x, neu=y, ifo=r["ifo"],
                   abstand_alt=x-r["ifo"], abstand_neu=y-r["ifo"],
                   naeher=abs(x-r["ifo"])-abs(y-r["ifo"]), aenderung=y-x,
                   einkommen=s-x, kapital=t-s, vermoegen=v-t, kopplung=y-v,
                   netto_alt=a["netto"], netto_neu=r["netto"], netto_ifo=r["netto_ifo"],
                   nachbau_alt=float(b["nachbau"]), nachbau_neu=r["nachbau"],
                   auslegung=r["auslegung"], rest=r["rest_nachbau"],
                   staat_alt=a["staat"]*a["gewicht"]/1000, staat_neu=r["staat"]*r["gewicht"]/1000,
                   **delta)


def proben(neu):
    basis = index(neu)
    for name, kw in PROBEN.items():
        d = gemeinsam(**kw)
        maximum = max(h.w for h in d)
        effektiv = MASSE**2/fsum(h.w*h.w for h in d)
        for r in gruppenlauf(d, antragsmodell()):
            i = r["partei"], r["gruppe"]
            z = basis[i]
            yield dict(partei=i[0], gruppe=i[1], variante=name, saldo=r["saldo"], ifo=z["ifo"],
                       abstand=r["saldo"]-z["ifo"], aenderung=r["saldo"]-z["saldo"],
                       staat=r["gewicht"]*r["staat"]/1000, max_mio=maximum,
                       effektiv=effektiv)
