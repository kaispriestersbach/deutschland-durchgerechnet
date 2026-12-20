"""Vollständige Cent-Suche für die Reform in den acht G5-Reaktionsfällen."""
from unittest import TestCase
from pilot.h1 import pruefen as h1


def alle(quote, engpass, produktivitaet, export, transfer=100000):
    # Positive Beträge in Cent. Ganzzahlige Division mit halbem Nenner als Zuschlag.
    def netto(c):
        lokal = c - (c+2)//5
        menge = min(lokal, 20000) if engpass else lokal
        lohn = (50*(800000 + 26000*export + menge) + produktivitaet//2)//produktivitaet
        return lohn - (lohn+2)//5 - (lohn+5)//10

    alt = netto(0)
    # Der Lohnzuwachs ist höchstens 50/98*c + 1 Cent. Abzüge fallen nicht.
    # c <= 0,8*(100000 + 50/98*c + 1) + 0,5. Daher reicht 140000.
    return [c for c in range(140001)
            if c == (quote*(transfer + netto(c) - alt) + 50)//100]


class Rundung(TestCase):
    def test_vollstaendig(self):
        probe = h1.bericht()["probe"]["pfade"]
        for pfad, prod, export in (("konstant",100,100), ("bruch",98,90)):
            for typ,q in (("festpreis",60), ("engpass",60), ("niedrig",40), ("hoch",80)):
                treffer = alle(q, typ == "engpass", prod, export)
                self.assertEqual(treffer, probe[pfad]["2030"]["G5"][typ]["fixpunkte_cent"])
                if pfad == "konstant" and typ == "festpreis":
                    self.assertEqual(treffer, [72115, 72116])
                else:
                    self.assertEqual(len(treffer), 1)

    def test_vor_dem_transfer(self):
        basis = h1.bericht()["probe"]["pfade"]["konstant"]["2025"]["G5"]
        for typ,q in (("festpreis",60), ("engpass",60), ("niedrig",40), ("hoch",80)):
            treffer = alle(q, typ == "engpass", 100, 100, transfer=0)
            self.assertEqual(treffer, basis[typ]["fixpunkte_cent"])
            self.assertEqual(treffer, [0] if q == 40 else [0,1])
            self.assertEqual(basis[typ]["wert"]["konsum_cent"], 0)
