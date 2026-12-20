"""Reine Prüfvektoren im Speicher. Keine Antworten oder Ergebnisse von Teilnehmenden."""

from copy import deepcopy
import unittest

from d1.pruefen import FRAGEN, HERE, auswerten, eindeutig, lade, pruefplan, vorlage


class D1(unittest.TestCase):
    def setUp(self):
        self.plan = pruefplan()
        self.leer = lade(HERE / "erhebung.json")

    def runde(self, nr):
        r = vorlage(self.plan, nr)
        r.update(monat="2027-01", personen=5, betreuungsverantwortung_vertreten=True,
                 neue_gruppe=True, summen_geprueft=True)
        for antwort in r["antworten"].values():
            antwort.update(richtig=4, hilfe=1, falsch=0, ausgelassen=0, nacharbeit=False)
        return r

    def ausgabe(self, *runden):
        return auswerten({**self.leer, "runden": list(runden)}, self.plan)

    def test_leerstand_und_vorlage(self):
        self.assertEqual(self.leer["runden"], [])
        self.assertIsNone(self.ausgabe()["ziel_erreicht"])
        self.assertFalse(self.ausgabe()["freigabe"])
        with self.assertRaises(ValueError):
            self.ausgabe(vorlage(self.plan, 1))

    def test_zwei_runden_ohne_freigabe(self):
        eins, zwei = self.runde(1), self.runde(2)
        self.assertIsNone(self.ausgabe(eins)["ziel_erreicht"])
        bericht = self.ausgabe(eins, zwei)
        self.assertTrue(bericht["ziel_erreicht"])
        self.assertFalse(bericht["freigabe"])
        self.assertEqual(bericht["runden"][1]["richtig_ohne_hilfe"], dict.fromkeys(FRAGEN, 4))

    def test_drei_von_fuenf_in_jeder_aufgabe(self):
        for key in FRAGEN:
            with self.subTest(key=key):
                eins, zwei = self.runde(1), self.runde(2)
                for antwort in zwei["antworten"].values():
                    antwort.update(richtig=5, hilfe=0)
                fehler = zwei["antworten"][key]
                fehler.update(richtig=3, hilfe=1, ausgelassen=1)
                with self.assertRaisesRegex(ValueError, "Nacharbeit"):
                    self.ausgabe(eins, zwei)
                fehler["nacharbeit"] = True
                bericht = self.ausgabe(eins, zwei)
                self.assertFalse(bericht["ziel_erreicht"])
                self.assertTrue(bericht["retest"])
                self.assertEqual(bericht["runden"][-1]["unter_ziel"], [key])
                self.assertIn(key, bericht["nacharbeit"])
                self.assertFalse(bericht["freigabe"])

    def test_wiederholung_nur_nach_aenderung(self):
        eins, zwei, drei = (self.runde(i) for i in (1, 2, 3))
        zwei["antworten"]["verfahren"].update(richtig=3, falsch=1, muster=["satz"], nacharbeit=True)
        with self.assertRaisesRegex(ValueError, "Korrekturen"):
            self.ausgabe(eins, zwei, drei)
        drei["umgesetzt"] = ["verfahren"]
        with self.assertRaisesRegex(ValueError, "Prüfmaterial"):
            self.ausgabe(eins, zwei, drei)
        alt = self.plan["staende"]["D1-01"]
        self.plan["staende"]["probe"] = {**alt, "karte_sha256": "a" * 64}
        drei["material"] = self.plan["aktuell"] = "probe"
        bericht = self.ausgabe(eins, zwei, drei)
        self.assertTrue(bericht["ziel_erreicht"])
        self.assertFalse(bericht["freigabe"])
        self.assertEqual(bericht["runden"][1]["unter_ziel"], ["verfahren"])

    def test_aenderung_nach_erster_runde(self):
        eins, zwei = self.runde(1), self.runde(2)
        eins["antworten"]["spanne"].update(richtig=3, falsch=1, muster=["wahrscheinlichkeit"],
                                           nacharbeit=True)
        zwei["umgesetzt"] = ["spanne"]
        with self.assertRaisesRegex(ValueError, "Prüfmaterial"):
            self.ausgabe(eins, zwei)
        self.assertIsNone(self.ausgabe(eins)["ziel_erreicht"])

    def test_falsche_eingaben(self):
        eins = self.runde(1)
        for key, wert in (("personen", 4), ("personen", 5.0), ("neue_gruppe", 1),
                          ("betreuungsverantwortung_vertreten", False), ("monat", "2027-13"),
                          ("material", "unbekannt"), ("nummer", 2), ("antworten", {}),
                          ("kommentar", "Text"), ("person", 1)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.ausgabe({**eins, key: wert})
        for key, wert in (("hilfe", True), ("richtig", 3.5), ("falsch", -1), ("ausgelassen", 1),
                          ("muster", ["satz"]), ("zitat", "Text")):
            runde = deepcopy(eins)
            runde["antworten"]["brutto"][key] = wert
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.ausgabe(runde)
        with self.assertRaisesRegex(ValueError, "Doppelter"):
            eindeutig([("zeit", 1), ("zeit", 2)])

    def test_folge_und_auswertung(self):
        eins, zwei = self.runde(1), self.runde(2)
        with self.assertRaises(ValueError):
            self.ausgabe(eins, {**zwei, "monat": "2026-12"})
        with self.assertRaises(ValueError):
            auswerten({**self.leer, "freigabe": True}, self.plan)
        with self.assertRaises(ValueError):
            auswerten({**self.leer, "leitfaden_sha256": "b" * 64}, self.plan)
