"""Offline-Runden mit rein technischen Fragensummen."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from pilot.moderation import bogen as b


class Moderation(TestCase):
    def setUp(self):
        self.plan = b.d1.pruefplan()
        self.leer = b.d1.lade(b.d1.HERE / "erhebung.json")

    def eingabe(self, serie):
        kon = b.kontext(self.plan, serie)
        form = b.d1.vorlage(self.plan, kon["nummer"])
        form.update(monat="2027-01", personen=5, betreuungsverantwortung_vertreten=True,
                    neue_gruppe=True, summen_geprueft=True, umgesetzt=kon["nacharbeit"].copy())
        for a in form["antworten"].values():
            a.update(richtig=4, hilfe=1, falsch=0, ausgelassen=0, nacharbeit=False)
        return {"bezug": deepcopy(kon), "runde": form}

    def test_leere_seite(self):
        html = b.seite(self.plan, self.leer)
        self.assertIn('default-src \'none\'', html)
        self.assertIn(self.plan["leitfaden_sha256"], html)
        for text in ("__PLAN__", "localStorage", "sessionStorage", "fetch(", "https://"):
            self.assertNotIn(text, html)

    def test_getrennte_runden(self):
        eins, bericht = b.uebernehmen(self.plan, self.leer, self.eingabe(self.leer))
        self.assertEqual(self.leer["runden"], [])
        self.assertIsNone(bericht["ziel_erreicht"])
        self.assertNotIn('"antworten":', b.seite(self.plan, eins))
        zwei, bericht = b.uebernehmen(self.plan, eins, self.eingabe(eins))
        self.assertEqual(len(eins["runden"]), 1)
        self.assertEqual(len(zwei["runden"]), 2)
        self.assertTrue(bericht["ziel_erreicht"])
        self.assertFalse(bericht["freigabe"])

    def test_veraenderte_vorserie(self):
        eins, _ = b.uebernehmen(self.plan, self.leer, self.eingabe(self.leer))
        z = self.eingabe(eins)
        eins["runden"][0]["antworten"]["zeit"].update(hilfe=0, ausgelassen=1)
        with self.assertRaisesRegex(ValueError, "Andere Serie"):
            b.uebernehmen(self.plan, eins, z)
        with self.assertRaises(ValueError):
            b.uebernehmen(self.plan, self.leer, z)

    def test_keine_einzelangaben_oder_abweichender_bezug(self):
        for ziel, feld, wert in [("runde", "notiz", "Test"), ("bezug", "nummer", True),
                                 ("runde", "material", "D1-99"), ("runde", "monat", "0000-01"),
                                 ("runde", "summen_geprueft", False)]:
            x = self.eingabe(self.leer)
            x[ziel][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                b.uebernehmen(self.plan, self.leer, x)

    def test_unter_ziel_und_nacharbeit(self):
        for key in ("verfahren", "eltern_kind"):
            self.setUp()
            x = self.eingabe(self.leer)
            x["runde"]["antworten"][key].update(richtig=3, ausgelassen=1, nacharbeit=True)
            eins, _ = b.uebernehmen(self.plan, self.leer, x)
            with self.assertRaisesRegex(ValueError, "Nacharbeit"):
                b.seite(self.plan, eins)
            neu = dict(self.plan["staende"]["D1-01"])
            neu["karte_sha256" if key == "verfahren" else "html_sha256"] = "0"*64
            self.plan["staende"]["D1-02"] = neu
            self.plan["aktuell"] = "D1-02"
            zwei = self.eingabe(eins)
            self.assertEqual(zwei["runde"]["umgesetzt"], [key])
            _, status = b.uebernehmen(self.plan, eins, zwei)
            self.assertTrue(status["ziel_erreicht"])
            self.assertFalse(status["freigabe"])
            zwei["runde"]["umgesetzt"] = []
            with self.assertRaises(ValueError):
                b.uebernehmen(self.plan, eins, zwei)

    def test_keine_ablage_im_repository(self):
        with self.assertRaises(ValueError):
            b.extern(b.ROOT / "output" / "bericht.json")
        with TemporaryDirectory() as d:
            ziel = Path(d) / "link"
            ziel.symlink_to(b.ROOT)
            with self.assertRaises(ValueError):
                b.extern(ziel / "bericht.json")
