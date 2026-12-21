"""Historische KiZ-Fallrechnungen. Offline ohne EUROMOD-Lizenzdateien."""
from decimal import Decimal as D
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import kizpruefung as k


class KizTest(TestCase):
    def test_quellenabweichung_2015(self):
        for paar, tab, bericht, neu in [(False, ".7675", ".7669", ".7664"),
                                        (True, ".8325", ".8330", ".8316")]:
            self.assertEqual(k.wohnquote(2015, paar), D(tab))
            self.assertEqual(k.berichtsquote(2015, paar), D(bericht))
            self.assertEqual(k.wohnquote(2016, paar), D(neu))
            self.assertEqual(k.berichtsquote(2016, paar), D(neu))

    def test_freibetrag(self):
        for euro, frei in [(0, 0), (100, 100), (860, 252), (1000, 280), (1300, 310),
                           (1500, 330), (1760, 330)]:
            self.assertEqual(k.freibetrag(100*euro), 100*frei)

    def test_stufen_und_strikte_grenze(self):
        for bereinigt, erwartung in [(81002, 16000), (82001, 16000), (82002, 15500),
                                     (97001, 8500), (97002, 8000), (97003, 0)]:
            x = k.pruefen(2016, False, 34000, 176000, bereinigt, 0)
            self.assertEqual(x["kiz"], erwartung)

    def test_mehrbedarf_nur_bei_deckung_ausnehmen(self):
        def rechnung(status):
            return k.pruefen(2016, False, 34000, 125000, 70000, 0, status=status)
        basis = rechnung("beantragt")
        for status in ("kein_antrag_kein_bezug", "alle_verzichten"):
            z = rechnung(status)
            self.assertEqual(z["grenze"], basis["grenze"])
            self.assertEqual(z["restbedarf_voll"], 7644)
            self.assertEqual(z["kiz"], 16000)
        self.assertEqual(basis["kiz"], 0)
        with self.assertRaises(ValueError):
            rechnung("unbekannt")

    def test_fall_12741_und_12742(self):
        for brutto, sv, st, soll in [(176000, 35948, 10525, 8500), (177000, 36153, 10733, 0),
                                    (177000, 36153, 11202, 8500)]:
            anrechnung = brutto-sv-st-k.freibetrag(brutto)
            x = k.pruefen(2016, False, 34000, brutto, anrechnung, 0)
            self.assertEqual((x["mehrbedarf"], x["grenze"], x["kiz"]), (14544, 97002, soll))

    def test_fall_13535_und_13536(self):
        for bereinigt, kiz in [(143373, 8500), (143952, 0)]:
            z = k.pruefen(2016, True, 66300, 275000, bereinigt, 0)
            self.assertEqual((z["grenze"], z["kiz"]), (143935, kiz))

    def test_isolierter_mehrbedarf(self):
        for jahr, _, teil in k.gruppen():
            self.assertEqual(len(teil), 795)
            warm, = {f.warm for f in teil.values() if f.typ == "ein_elternteil"}
            for alt, neu in (("original", "mehrbedarf"), ("wohnanteil", "beides")):
                vor = k.saetze(jahr, warm, alt)
                nach = k.saetze(jahr, warm, neu)
                self.assertEqual(nach[1], vor[1])
                self.assertEqual(k.runden((nach[0]-vor[0])*warm), 9576 if jahr == 2015 else 9696)

    def test_ausgabegrenze(self):
        f = k.b.panel()[12741][1]
        k.pruefe_grenze(f, "beides", 97002)
        with self.assertRaises(ValueError):
            k.pruefe_grenze(f, "beides", 97001)
