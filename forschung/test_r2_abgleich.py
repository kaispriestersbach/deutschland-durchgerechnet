"""Rechtsstände, externe Kontrollfälle, Überschneidungen und feste Population."""
import unittest
from dataclasses import replace

from programmauftrag.r2.abgleich import pruefen as pr
from programmauftrag.r2.abgleich.tarife import ZEW, IFO, PROGRAMM, konto, referenz, tarif, ecken
from programmauftrag.r2.abgleich.transfers import Haushalt, anspruch, bedarf, frei
from programmauftrag.r2.abgleich.wohnen import zuschlag, vorrang


class Abgleich(unittest.TestCase):
    def test_jahresformeln(self):
        for x, juli, januar in [(12096, 71, 0), (17443, 1130, 1015), (30000, 4446, 4303),
                                (60000, 14680, 14415), (100000, 31397, 31088),
                                (300000, 116063, 115753)]:
            self.assertEqual(referenz(x, ZEW), juli)
            self.assertEqual(referenz(x, IFO), januar)
            self.assertEqual(tarif(100*x+99, "", PROGRAMM), januar*100)
        with self.assertRaises(ValueError):
            tarif(50000, "abc", IFO)

    def test_stetige_zonen(self):
        for quelle in (ZEW, IFO, PROGRAMM):
            for p in pr.PARTEIEN:
                zonen, stufen = ecken(p, quelle)
                self.assertEqual(tarif(100*zonen[0][0], p, quelle), 0)
                for x, satz in zonen+stufen:
                    werte = [tarif(100*(x+d), p, quelle) for d in (-1, 0, 1)]
                    self.assertEqual(werte, sorted(werte))
                    self.assertLessEqual(werte[-1]-werte[0], 200)
                self.assertEqual(tarif(100*(x+100), p, quelle)-werte[1], satz)

    def test_unterschiedliche_fassungen(self):
        self.assertEqual(ecken("linke", PROGRAMM)[0][-1], (85000, 5300))
        for q in (ZEW, IFO):
            self.assertEqual(ecken("linke", q)[0][-1], (70000, 5300))
        self.assertEqual(ecken("afd", IFO)[0][-1], (71384, 4100))
        self.assertEqual(ecken("afd", PROGRAMM)[0][-1], (71384, 4200))
        for p in ("spd", "gruene", "linke"):
            self.assertEqual(konto(0, 0, 1, 1, p, PROGRAMM)["Gutschrift"], 0)

    def test_amtliche_beispiele(self):
        self.assertEqual(sum(bool(z["Anspruch_Cent"]) for z in pr.bmas()), 6)
        self.assertEqual(len(list(pr.bmas())), 7)
        self.assertEqual(len(list(pr.bmwsb())), 8)
        h = Haushalt(2, (8,), 80000)
        self.assertEqual(zuschlag(h, 330000, 210000, 0, 29700), 10600)
        self.assertEqual(zuschlag(h, 89999, 0, 0, 29700), 0)
        self.assertEqual(zuschlag(h, 90000, 0, 0, 29700), 29700)

    def test_hinzuverdienst(self):
        self.assertEqual([frei(x*100, 0) for x in (100, 520, 900, 1000, 1200, 1500)],
                         [10000, 18400, 29800, 32800, 34800, 34800])
        self.assertEqual(frei(150000, 1), 37800)
        self.assertEqual(frei(52000, 0, "union", IFO), 13000)
        self.assertEqual(frei(210000, 0, "fdp", IFO), 66300)
        self.assertEqual(frei(210000, 0, "fdp", ZEW), 52500)

    def test_karenz_und_kinderalter(self):
        h = Haushalt(1, (4,), 56800, geld=5500000)
        z = konto(0, 0, 1, 1, "", PROGRAMM)
        self.assertEqual(anspruch(h, 0, 0, z), 169068-25500)
        self.assertEqual(anspruch(replace(h, geld=h.geld+1), 0, 0, z), 0)
        self.assertEqual(anspruch(replace(h, karenz=False), 0, 0, z), 0)
        self.assertEqual(anspruch(replace(h, geld=3000000, karenz=False), 0, 0, z), 143568)
        self.assertEqual(bedarf(replace(h, alter=(7,))), 56300+39000+6756+56800)

    def test_kein_doppelbezug(self):
        h = Haushalt(2, (7, 9), 87000)
        for q in (ZEW, IFO, PROGRAMM):
            for p in ("", *pr.PARTEIEN):
                for lohn in (0, 2000000, 4000000, 6000000):
                    z = konto(lohn, 0, 2, 2, p, q)
                    bg, wg, kiz = vorrang(h, lohn, 0, z, p, q, 73000)
                    self.assertFalse(bg and (wg or kiz))
                    if p == "fdp":
                        self.assertEqual(wg, 0)
                        if q != ZEW:
                            self.assertEqual(kiz, 0)

    def test_zielwerte_bleiben_getrennt(self):
        zeilen = list(pr.beispiele())
        self.assertEqual(len(zeilen), 175)
        self.assertEqual(sum(z["ZEW_EUR"] is None for z in zeilen), 7)
        self.assertTrue(all(z["Fehler_EUR"] is None for z in zeilen if z["ZEW_EUR"] is None))
        ma = [z["MAE_EUR"] for z in pr.fehler(zeilen)
              if z["Partei"] == z["Bereich"] == "Alle"]
        self.assertEqual(ma, [724.74, 547.17, 356.43])

    def test_deckung_und_konten(self):
        tab = pr.tabellen()
        for p in pr.PARTEIEN:
            laeufe = {}
            for z in tab["profile"]:
                if z["Partei"] != p:
                    continue
                laeufe.setdefault(z["Lauf"], set()).add(z["ID"])
                self.assertEqual(z["Vorteil"]+z["Staat"]+z["Handel"], 0)
                if z["Bezug_alt"] is None:
                    self.assertIsNone(z["Anspruch_alt_Monat"])
                else:
                    self.assertEqual(z["Bezug_neu"]-z["Bezug_alt"],
                                     z["Grundzahlung"]+z["Wohngeld"]+z["KiZ"])
            self.assertEqual(len(laeufe["Programm fest"]), 172)
            self.assertEqual(len(laeufe["Vorrang"]), 96)
            self.assertLess(laeufe["Vorrang"], laeufe["Programm fest"])
            for name, ids in laeufe.items():
                self.assertEqual(ids, laeufe["Programm fest" if name.endswith("fest") else "Vorrang"])
        self.assertEqual(len(tab["ifo"]), 147)
        self.assertTrue(all(z["Abstand_EUR"] is None for z in tab["ifo"] if not z["Gewicht"]))
