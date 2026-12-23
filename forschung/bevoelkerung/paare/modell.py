"""Verteilungsvergleich auf Haushaltsebene, Lohnaufteilung ohne Änderung der Bruttosumme."""
import csv
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

from bevoelkerung.jahr2025.modell import anteile, faktoren, skalieren
from bevoelkerung.modell import wert
from programmauftrag.r1.konten import fordere

ORT = Path(__file__).resolve().parent
# Bedingt auf mindestens eine erwerbstätige Person. Ohne Kinder 2025 in Tausend,
# mit minderjährigen Kindern 2022 in Prozent (nur gemischtgeschlechtliche Paare).
QUOTEN = {"Paar": Fraction(4651, 4651+2122), "PaarMitKind": Fraction(66, 66+26+3)}
VARIANTEN = ("Ein Lohn", "Paarmodell", "Quote 2025", "Nach Lohnanteil", "Gleich geteilt", "Ohne kleine Zweitlöhne")


def lesen(name):
    with (ORT/(name+".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def verteilung(daten):
    # Prüfwerte bleiben außerhalb des Modells. Sensitivität zum unterstellten Mietwert.
    tab = lesen("mikrozensus")
    mieten = dict(anteile(daten))
    index = faktoren()["CP041"]
    for typ in ("Alle", "Allein"):
        haushalte = [f.h for f in daten if typ == "Alle" or f.h.typ == typ]
        basis = sum(h.gewicht for h in haushalte)
        amt = sum(int(z[typ]) for z in tab)
        for variante in ("Netto", "Ohne bekannten Mietwert"):
            werte = []
            for h in haushalte:
                miete = mieten[h.typ, h.ab][1]
                x = h.netto if variante == "Netto" else h.netto-skalieren(miete or 0, index)
                werte.append((x, h.gewicht))
            a = b = 0
            for i, z in enumerate(tab):
                ab = int(z["Ab"]) if i else None
                bis = int(tab[i+1]["Ab"]) if i+1 < len(tab) else None
                w = sum(g for x, g in werte if (ab is None or ab <= x) and (bis is None or x < bis))
                a += int(z[typ])
                b += w
                yield dict(Gruppe=typ, Variante=variante, Ab=ab, Unter=bis, Tausend=int(z[typ]), Gewicht=w,
                           Amt_pct=round(100*int(z[typ])/amt, 3), Modell_pct=round(100*w/basis, 3),
                           Kumuliert_Amt_pct=round(100*a/amt, 3), Kumuliert_Modell_pct=round(100*b/basis, 3),
                           Differenz_kumuliert_pp=round(100*(b/basis-a/amt), 3))
            fordere(b == basis, "Unvollständige Verteilung")


def anteil(f, tab):
    for typ in (f.gruppe, f.h.typ):
        if (typ, f.h.ab) not in tab:
            continue
        a, b = tab[typ, f.h.ab]
        if a is not None and b is not None and a+b > 0:
            return typ, Fraction(b, a+b)
    raise ValueError(f.h.id)


def zellquoten(daten, tab):
    """Probe mit höherer Doppelerwerbsquote bei höherem EVS-Partneranteil."""
    for typ, ziel in QUOTEN.items():
        faelle = [f for f in daten if f.h.typ == typ and f.h.erwerb]
        minimum = {f.h.id: 2*anteil(f, tab)[1] for f in faelle}
        mittel = sum(f.h.gewicht*minimum[f.h.id] for f in faelle)/sum(f.h.gewicht for f in faelle)
        fordere(mittel <= ziel < 1 and max(minimum.values()) <= 1, "Unmögliche Erwerbsquote")
        for i, x in minimum.items():
            yield i, x+(1-x)*(ziel-mittel)/(1-mittel)


def aufteilen(daten, variante):
    fordere(variante in VARIANTEN, "Unbekannte Aufteilung")
    tab = {(z["Typ"], int(z["Ab"])): (wert(z["Haupt"]), wert(z["Partner"])) for z in lesen("loehne")}
    variabel = dict(zellquoten(daten, tab)) if variante == "Nach Lohnanteil" else {}
    for f in daten:
        h = f.h
        if h.typ not in QUOTEN or not h.erwerb or variante == "Ein Lohn":
            yield f, h.id, 0, ""
            continue
        quelle, r = anteil(f, tab)
        q = Fraction(688, 688+252) if variante == "Quote 2025" else variabel.get(h.id, QUOTEN[h.typ])
        doppelt = skalieren(h.gewicht, q)
        fordere(doppelt > 0, "Teilgewicht zu klein")
        # r ist ein Anteil an der gesamten Lohnsumme einschließlich Einverdienern.
        # Die modellierten Doppelverdiener tragen den gesamten Partnerlohn.
        lohn = h.erwerb*1200
        zweit = lohn//2 if variante == "Gleich geteilt" else skalieren(lohn, r*h.gewicht/doppelt)
        fordere(0 < zweit < lohn, "Aufteilung außerhalb der Lohnsumme")
        if variante == "Ohne kleine Zweitlöhne" and min(zweit, lohn-zweit) <= 556*1200:
            doppelt = 0
        for suffix, w, betrag in [("A", h.gewicht-doppelt, 0), ("B", doppelt, zweit)]:
            if w:
                teil = replace(f, h=replace(h, gewicht=w, id=h.id+"-"+suffix))
                yield teil, h.id, betrag, quelle
