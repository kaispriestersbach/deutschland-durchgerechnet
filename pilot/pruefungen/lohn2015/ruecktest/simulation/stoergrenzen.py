"""Sensitivität des künstlichen Viergruppenvergleichs. Keine historischen Effektgrößen."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from random import Random

from . import ereignisse, kausaltest as k, schocktest as s, vergleichsgruppen as v

# Anteile in Basispunkten, jeweils Zielband und Vergleichsband in Markt 1 und 2.
BEISPIEL = (6000, 2000, 3000, 1000)
BETRAG = 5000
REGELN = ("zeit", "huelle")
WELTEN = ("plus", "krise", "null", "minus", "regionalbruch", "zwilling")
REST = 2000


def radius(anteile, betrag_cent, gemeinsam):
    """Scharfe symmetrische Hülle des Zusatztrends, in Cent nach außen gerundet."""
    if (len(anteile) != 4 or any(type(p) is not int or not 0 <= p <= 10000 for p in anteile)
            or type(gemeinsam) is not bool):
        raise ValueError("Vier exponierte Anteile in Basispunkten und Wirkungsannahme nötig")
    if betrag_cent is None:
        return None
    if type(betrag_cent) is not int or betrag_cent < 0:
        raise ValueError("Nichtnegative Grenze in Cent erforderlich")
    a, b, c, d = anteile
    faktor = abs(a-b-c+d) if gemeinsam else sum(anteile)
    return (faktor*betrag_cent+9999)//10000


def raster():
    zusatz = [radius(BEISPIEL, BETRAG, g) for g in (True, False)]
    return sorted({0, 500, 1500, 2000, 3500, *zusatz})


def rechnen(protokoll):
    """Identische Auswahl, Zielinnovationen und Vetos für alle Zusatzgrenzen."""
    struktur = s.UMGEBUNG["gesamt"]
    rng = Random(f"schock/{s.SEED}/ziel")
    buch = {m: {x: {w: k.Bilanz() for w in WELTEN} for x in raster()} for m in REGELN}
    for markt, ok, vor in protokoll:
        innovation = s.ziehen(rng, struktur, {m: vor for m in s.FAKTOR} if ok else None, s.VORWERT)
        if not ok:
            continue
        for w in WELTEN:
            ziel = s.beobachtung(innovation[markt], s.WELTEN[w])
            baender = s.intervalle(ziel, vor, struktur, markt)
            for m, reihen in buch.items():
                for x, welten in reihen.items():
                    band = k.grenzen(baender[m], (-REST-x, REST+x), v.UEBERTRAGUNG)
                    welten[w].addieren(band, s.WELTEN[w][0])
    return {m: [dict(zusatz_cent=x, gesamt_cent=REST+x,
                     welten={w: v.bilanz(b, len(protokoll)) for w, b in welten.items()})
                for x, welten in reihen.items()] for m, reihen in buch.items()}


def laufen(ordner, kurz=False):
    audit = ereignisse.audit()
    n = 20 if kurz else s.N
    ordner.mkdir(parents=True, exist_ok=True)
    plan = dict(n=n, anteile_bp=BEISPIEL, betrag_cent=BETRAG, zusatz_cent=raster(),
                rest_cent=REST, uebertragung_cent=v.UEBERTRAGUNG, regeln=REGELN,
                welten={w: s.WELTEN[w] for w in WELTEN}, struktur=s.UMGEBUNG["gesamt"],
                seed=s.SEED, register_sha256=audit["register_sha256"],
                code={**k.plan(kurz)["code"], **{p.name: sha256(p.read_bytes()).hexdigest()
                      for p in map(Path, (__file__, s.__file__, v.__file__, ereignisse.__file__))}})
    signatur = k.sichern(ordner/"plan.json", k.kodieren(plan))
    wahl = s.festlegen(n, s.UMGEBUNG["gesamt"])
    auswahl = k.sichern(ordner/"auswahl.json", k.kodieren(wahl))
    daten = dict(n=n, freigabe=False, empirisch=None, unabhaengig_verblindet=False,
                 plan_sha256=signatur, auswahl_sha256=auswahl, register=audit,
                 historischer_radius_cent=None, zugelassen=sum(ok for _, ok, _ in wahl),
                 gemeinsam_cent=radius(BEISPIEL, BETRAG, True),
                 verschieden_cent=radius(BEISPIEL, BETRAG, False), raster=rechnen(wahl))
    k.sichern(ordner/"ergebnis.json", (json.dumps(daten, indent=2, allow_nan=False)+"\n").encode())
    return daten


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--kurz", action="store_true")
    args = parser.parse_args()
    laufen(args.ausgabe, args.kurz)
