"""Prüft die Grenzen der P06-Diagramme an absichtlich fehlerhaften Varianten."""

import unittest

from p06.pruefen import (HERE, buchungsplan, diagramme, kapazitaet, lade, pruefe_buchungen,
                         pruefe_register, quellenliste)


class TestWirkungswege(unittest.TestCase):
    def setUp(self):
        self.daten = lade(HERE / "register.json")
        self.basis = lade(HERE.parent / "register.json")
        self.quellen = quellenliste()
        self.lohn = self.daten["faelle"]["L1"]
        self.kita = self.daten["faelle"]["K1"]

    def kontrolliere(self):
        pruefe_register(self.daten, self.basis, self.quellen)

    def test_tabellen_aus_register(self):
        self.kontrolliere()
        self.assertEqual(diagramme(self.daten, self.quellen),
                         (HERE / "diagramme.md").read_text(encoding="utf-8"))

    def test_zeit_laeuft_nicht_rueckwaerts(self):
        self.lohn["knoten"]["L3"]["zeit"] = "B"
        with self.assertRaisesRegex(ValueError, "Zeitfolge"):
            self.kontrolliere()

    def test_rueckwirkung_erst_in_folgeperiode(self):
        self.kita["knoten"]["Vergabe"]["zeit"] = "H"
        with self.assertRaisesRegex(ValueError, "Folgeperiode"):
            self.kontrolliere()

    def test_unbelegte_wirkung_gesperrt(self):
        p = self.lohn["pfade"][0]
        for wert in (0, 0.1):
            with self.subTest(wert=wert), self.assertRaisesRegex(ValueError, "Effektparameter"):
                p["parameter"] = wert
                self.kontrolliere()

    def test_quelle_und_gegenprobe_erforderlich(self):
        p = self.kita["pfade"][0]
        for feld, wert in (("quellen", ["Q99"]), ("gegenprobe", ""), ("sperrgrund", " ")):
            vorher = p[feld]
            p[feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                self.kontrolliere()
            p[feld] = vorher

    def test_gesamt_und_teile_gemeinsam_gesperrt(self):
        for fall, ziel in ((self.lohn, "L1"), (self.kita, "K1"), (self.kita, "S1")):
            plan = buchungsplan(fall)
            teile = buchungsplan(fall, gesamt=False)
            pruefe_buchungen(fall, plan)
            pruefe_buchungen(fall, teile)
            gesamt = next(x for x in plan if x["ziel"] == ziel)
            teil = next(x for x in teile if x["ziel"] == ziel)
            gesamt["wege"].extend(teil["wege"])
            with self.subTest(ziel=ziel), self.assertRaisesRegex(ValueError, "Gesamteffekt plus"):
                pruefe_buchungen(fall, plan)

    def test_zweite_buchung_auch_in_eigener_zeile_gesperrt(self):
        plan = buchungsplan(self.kita)
        plan.append(next(x for x in buchungsplan(self.kita, gesamt=False) if x["ziel"] == "S1"))
        with self.assertRaisesRegex(ValueError, "doppelte Buchung"):
            pruefe_buchungen(self.kita, plan)

    def test_vollstaendig_und_eindeutig(self):
        plan = buchungsplan(self.lohn)
        with self.assertRaisesRegex(ValueError, "Fehlende Buchung"):
            pruefe_buchungen(self.lohn, plan[1:])
        plan[0]["modul"] = "Fremdmodul"
        with self.assertRaisesRegex(ValueError, "Falsches Modul"):
            pruefe_buchungen(self.lohn, plan)

    def test_kapazitaet_im_verbund(self):
        self.assertEqual(kapazitaet(20, 12, 4), 8)
        self.assertEqual(kapazitaet(5, 12, 4), 1)
        self.assertEqual(kapazitaet(20, 2, 4), -2)
        for wert in (-1, 0.5, None, True):
            with self.subTest(wert=wert), self.assertRaises(ValueError):
                kapazitaet(20, wert, 4)


if __name__ == "__main__":
    unittest.main()
