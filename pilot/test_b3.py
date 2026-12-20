"""B3 · Zulässige Zeitstände, Übertragungsgrenzen und Mehrfachzählung."""

from unittest import TestCase

from b3.pruefen import belege, lade, parameter, pruefe, sicht


class Evidenz(TestCase):
    def test_quellenstaende(self):
        d = lade()
        self.assertEqual(sicht(d), {"lohn": ["HL", "Q25", "Q26", "Q35a"],
                                    "betreuung": ["KR", "Q27", "Q39"]})
        aktuell = sicht(d, "aktuell")
        self.assertEqual(aktuell["lohn"], ["BA", "HL", "Q25", "Q26", "Q35a", "Q37"])
        self.assertEqual(aktuell["betreuung"], ["KR", "N03", "Q27", "Q38", "Q39"])
        self.assertEqual(belege()["Q35a"]["links"], ["https://docs.iza.org/dp17575.pdf"])
        self.assertEqual(belege()["Q26"]["jahr"], "2016")
        with self.assertRaises(ValueError):
            sicht(d, "offen")

    def test_jede_wirkung_gesperrt(self):
        d = lade()
        for fall, karte in d["karten"].items():
            for befund in karte["befunde"]:
                if befund["weg"]:
                    with self.subTest(fall=fall, befund=befund), self.assertRaisesRegex(ValueError, "gesperrt"):
                        parameter(d, fall, [befund["weg"]])
                for wert in (0, 0.1):
                    befund["parameter"] = wert
                    with self.assertRaisesRegex(ValueError, "Wirkung"):
                        pruefe(d)
                befund["parameter"] = None

    def test_doppelte_vermittlung(self):
        for fall, pfade in (("lohn", ["L22", "L18"]), ("lohn", ["L19", "L22"]),
                            ("betreuung", ["K20", "K19"]), ("betreuung", ["K18", "K20"]),
                            ("betreuung", ["K21", "K22"]), ("betreuung", ["K14", "K14"])):
            with self.subTest(pfade=pfade), self.assertRaisesRegex(ValueError, "Doppelzählung"):
                parameter(lade(), fall, pfade)
        with self.assertRaisesRegex(ValueError, "Fremder"):
            parameter(lade(), "lohn", ["K19"])

    def test_kritische_aenderung(self):
        for feld, wert in (("quelle", "Q38"), ("status", "geprüft"), ("grenze", ""), ("weg", "K20")):
            d = lade()
            d["karten"]["lohn"]["befunde"][0][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                sicht(d)

    def test_keine_zeichnung(self):
        d = lade()
        d["voten"]["A"] = "KI"
        with self.assertRaisesRegex(ValueError, "Voten"):
            pruefe(d)
        with self.assertRaisesRegex(ValueError, "Voten"):
            pruefe({**lade(), "freigabe": True})
