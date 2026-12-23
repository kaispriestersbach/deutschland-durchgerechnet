"""Einmalige Sensitivität der Gewichte nach der Versicherungsaufteilung."""
from collections import defaultdict
from dataclasses import replace
from math import fsum

from ...steuer.bezug.familien import merkmale
from ...steuer.bezug.gewichte import kalibrieren
from ...steuer.bezug.kontrolle import vorgaben
from ...steuer.regeln import Paket, fordere
from ...steuer.spitze.modell import OHNE_TIEFE, VORGABEN, verbinden
from ...steuer.ueberleitung.abgleich import ANKER, SILC, pruefe_haushalte, verteilung
from ...steuer.ueberleitung.haushalt import haushalte
from ...steuer.ueberleitung.steuer import NETTO, roh, steuerklassen
from ...steuer.versicherung.beitraege import PaketSV
from ...steuer.versicherung.bestand import JAEG, basis, kontrolle


def versicherung(h):
    """Nicht redundante Statusindikatoren. Zahl und Summe der freiwilligen Basen."""
    def werte(a):
        selbst = bool(a.gewinn)
        frei = selbst and a.kv == "frei"
        return (frei, selbst and a.kv == "privat", a.lohn > JAEG and a.kv == "frei",
                bool(a.lohn) and a.kv == "privat", bool(a.rente) and a.kv == "frei",
                *(a.rv == k for k in ("kunst", "grv", "regel", "werk", "land")),
                basis(a)/1000 if frei else 0.)
    return tuple(map(sum, zip(*(werte(a) for a in h.fall.erw))))


def stamm(h):
    return h.id.rsplit(":", 1)[0]


def gegenprobe(daten, wohnungen, teile, teil, q):
    """Sperre alte Haushaltsverbindungen und Steuerfälle, passe nur freie Gewichte an."""
    # Gebundene Paare und die ursprünglichen SILC-Merkmale bleiben aus Lauf 4.
    paare = [z for z in wohnungen if z.b is not None]
    fix = defaultdict(float)
    for z in paare:
        fix[z.a.id] += z.w
        fix[z.b.id] += z.w
    alt = {h.id: h for h in daten}
    reserve = {h.id: h.w*(fix[stamm(h)]/alt[stamm(h)].w) for h in teil if not h.spitze}
    anteile = defaultdict(lambda: [0.]*len(ANKER))
    for z in teile:
        for i, p in enumerate(ANKER):
            if z.netto > SILC[p][0]*NETTO*z.skala:
                anteile[z.id][i] += z.personen*z.anteil
    # Dieselben Nebenbedingungen und dieselben Bruttogrenzen wie im Ausgangsmodell.
    phf, zusatz = verbinden(*roh(), abgleich=lambda _, ziele, fn: (ziele, fn))
    sv = PaketSV(Paket())
    x = []
    for h in teil:
        k = stamm(h)
        m = merkmale(h, q, basis=sv)
        x.append((*m[:-3], m[-1], *zusatz(alt[k]), *anteile[k], *versicherung(h)))
    ziele = [VORGABEN[k] for k in OHNE_TIEFE]+phf
    start = len(ziele)
    ziele.extend(fsum(h.w*v for h, v in zip(teil, sp)) for sp in list(zip(*x))[start:])
    neu = kalibrieren(teil, x, ziele, nur_freie=True, reserve=reserve)
    for sp, ziel in zip(zip(*x), ziele):
        fordere(abs(fsum(v*h.w for v, h in zip(sp, neu))-ziel) < 1e-6, "Gewichtsprobe")
    massen = defaultdict(float)
    for h, a in zip(neu, teil):
        fordere(h.id == a.id and (not a.spitze or h.w == a.w), "Gesicherte Spitze")
        massen[stamm(h)] += h.w
    fall = [replace(h, w=massen[h.id]) for h in daten]
    gemeinsam = list(haushalte(fall, teile, fix, paare))
    fordere(len(list(pruefe_haushalte(gemeinsam, fall, teile))) == 5
            and len(list(verteilung(gemeinsam, "probe", ANKER))) == 6
            and len(list(steuerklassen(fall))) == 13 and len(list(kontrolle(neu))) == 14,
            "Gebundene Randverteilungen")
    vorher = list(vorgaben(teil, q, basis=sv))
    nachher = list(vorgaben(neu, q, basis=sv))
    fordere(len(vorher) == len(nachher) == 52 and
            all(abs(r["wert"]-r["ziel"]) < 1e-7 for r in nachher), "Rekalibrierung")
    pruefung = [dict(merkmal=r["merkmal"], ziel=r["ziel"], haupt=a["wert"], probe=r["wert"])
                for a, r in zip(vorher, nachher)]
    return neu, pruefung
