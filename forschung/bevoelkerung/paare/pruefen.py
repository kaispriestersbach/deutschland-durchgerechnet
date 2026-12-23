"""Vergleich ganzer Ausgangsprofile sowie äußerer Grenzen bei unbekannten Leistungen."""
import argparse
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from bevoelkerung.jahr2025 import pruefen as jahr
from bevoelkerung.paare.modell import ORT, VARIANTEN, aufteilen, verteilung
from bevoelkerung.steuer import pruefen as pr
from programmauftrag.r1.konten import fordere
from programmauftrag.r1.pruefen import csv_bytes


def vollstaendig(lauf, eltern, weg):
    offen = lauf.keys()-jahr.ids(lauf, weg)
    return set(eltern.values())-{eltern[i] for i in offen}


def bereiche(daten, lauf):
    """Einkommensverteilung der im Transfervergleich enthaltenen Haushalte."""
    nutzbar = jahr.ids(lauf, "Vorrang")
    grenzen = [None, 2000, 3000, 4000, 5000, None]
    for a, b in zip(grenzen, grenzen[1:]):
        gruppe = [f.h for f in daten if (a is None or f.h.netto >= a) and (b is None or f.h.netto < b)]
        w = sum(h.gewicht for h in gruppe)
        inner = sum(h.gewicht for h in gruppe if h.id in nutzbar)
        yield dict(Ab=a, Unter=b, Gewicht=w, Auswertbar=inner, Abdeckung_pct=round(100*inner/w, 3),
                   Anteil_im_Vergleich_pct=round(100*inner/sum(f.h.gewicht for f in daten if f.h.id in nutzbar), 3))


def tabellen():
    daten = jahr.staende()["2025"]
    m = pr.Modell()
    m.w = pr.parameter(pr.register(), m.w)
    t = dict(verteilung=list(verteilung(daten)), profile=[], vergleich=[], grenzen=[], transfer=[])
    cache, laeufe, eltern = {}, {}, {}
    for name in VARIANTEN:
        lauf, ids = {}, {}
        for f, ursprung, zweit, quelle in aufteilen(daten, name):
            h = f.h
            # R2 rechnet je Haushalt vor Gewichtung. Doppelrechnungen identischer Löhne vermeiden.
            key = ursprung, zweit
            if key not in cache:
                cache[key] = pr.bewerten(f, m, kdu=jahr.KDU_25, zweit=zweit)
            status, z = cache[key]
            lauf[h.id] = (f, status, {k: dict(a, ID=h.id, Gewicht=h.gewicht) for k, a in z.items()})
            ids[h.id] = ursprung
            if name == "Paarmodell":
                lohn = h.erwerb*1200 if h.erwerb is not None else None
                t["profile"].append(dict(ID=h.id, Elternprofil=ursprung, Typ=h.typ, Ab=h.ab,
                    Gruppe=f.gruppe, Quelle=quelle, Gewicht=h.gewicht, Status=status,
                    Lohn1=None if lohn is None else lohn-zweit, Lohn2=zweit if quelle else None))
                for (p, weg), a in z.items():
                    if weg != pr.FEST and status != "Fehlwert relevant":
                        t["transfer"].append(dict(ID=h.id, Partei=p, Weg=weg, Gewicht=h.gewicht,
                            **{k: a[k] for k in ("Bezug_alt", "Bezug_neu", "Grundzahlung", "Wohngeld",
                                                 "KiZ", "Vorteil", "Staat", "Handel")}))
        laeufe[name], eltern[name] = lauf, ids
    t["abdeckung"] = list(bereiche(daten, laeufe["Ein Lohn"]))
    for weg in jahr.WEGE:
        gemeinsam = set.intersection(*(vollstaendig(lauf, eltern[name], weg) for name, lauf in laeufe.items()))
        for name, lauf in laeufe.items():
            wahl = jahr.ids(lauf, weg)
            fest = {i for i in lauf if eltern[name][i] in gemeinsam}
            fordere(fest == wahl, "Auswahl hat sich geändert, nur ganze gemeinsame Profile vergleichen")
            for p in pr.PARTEIEN:
                for tabelle, auswahl in (("vergleich", fest), ("grenzen", jahr.ids(lauf, weg, True))):
                    if tabelle == "grenzen" and weg == pr.FEST:
                        continue
                    z = jahr.ergebnis(lauf, auswahl, name, weg, p, tabelle == "grenzen")
                    z["Elternprofile"] = len({eltern[name][i] for i in auswahl})
                    t[tabelle].append(z)
    return t


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, rows in tabellen().items():
        ziel = ORT/"ergebnisse"/(name+".csv")
        if args.schreiben:
            ziel.parent.mkdir(exist_ok=True)
            ziel.write_bytes(csv_bytes(rows))
        fordere(ziel.read_bytes() == csv_bytes(rows), f"Abweichung bei {name}")
        print(name, len(rows))
