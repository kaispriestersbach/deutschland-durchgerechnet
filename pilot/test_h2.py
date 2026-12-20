"""H2 · Technische Verfahrensproben, keine beobachteten Zielquartale."""
from copy import deepcopy
from datetime import datetime
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pilot.f5.h2 import testabgabe as probe
from pilot.h2 import archiv, auswertung, pruefen as h


class H2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = h.pruefe(h.bericht())
        cls.p = cls.d["h2"]["plan"]

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.ziel = Path(self.temp.name) / "probe"
        self.paket = probe(self.p, archiv.kunstreihe(self.p), datetime.fromisoformat("2028-12-01T10:00+01:00"))

    def test_ausstehend(self):
        self.assertFalse(self.d["prognose_abgegeben"])
        self.assertIsNone(self.d["reale_auswertung"])
        self.assertEqual(len(self.d["h2"]["zellen"]), 9)
        for z in self.d["h2"]["zellen"]:
            for k in ("erstwert", "revision", "fortschreibung", "trend"):
                self.assertIsNone(z[k])
        for k in auswertung.TESTS:
            self.assertIsNone(self.d["grenzen"][k]["toleranz"])
        with self.assertRaises(ValueError):
            h.bericht("Echtabgabe")
        with self.assertRaises(ValueError):
            h.pruefe({**self.d, "freigabe": True})

    def test_vorlage(self):
        v = archiv.anlegen(self.d, self.ziel, "vorlage", "revision")
        self.assertEqual(v["dateien"], 19)
        self.assertIsNone(v["zeitbeglaubigung"])
        self.assertEqual(v, archiv.abgleich(self.d, self.ziel))
        for name in ("02-trend", "02-fortschreibung"):
            daten = json.loads((self.ziel / (name+".json")).read_bytes())
            self.assertEqual(daten["inhalt"]["Vollzeit"]["2029-Q1"], [None]*3)
        with self.assertRaises(ValueError):
            archiv.weiter(self.d, self.ziel)

    def test_ablauf(self):
        v = archiv.anlegen(self.d, self.ziel, "probe", "eingang")
        for nr, stufe in enumerate(archiv.STUFEN[1:], 2):
            unveraendert = {p.name: p.read_bytes() for p in self.ziel.iterdir()}
            alt = v["letzte_sha256"]
            v = archiv.weiter(self.d, self.ziel)
            self.assertEqual(v["bis"], stufe)
            m = json.loads((self.ziel / f"{nr:02d}-bestand.json").read_bytes())
            self.assertEqual(m["vorgaenger_sha256"], alt)
            for name, roh in unveraendert.items():
                self.assertEqual((self.ziel/name).read_bytes(), roh)
        self.assertEqual(archiv.abgleich(self.d, self.ziel, v["letzte_sha256"]), v)
        with self.assertRaises(ValueError):
            archiv.abgleich(self.d, self.ziel, alt)
        with self.assertRaises(ValueError):
            archiv.weiter(self.d, self.ziel)

    def test_ueberschreiben_und_manipulation(self):
        archiv.anlegen(self.d, self.ziel, "probe", "abgabe")
        with self.assertRaises(FileExistsError):
            archiv.anlegen(self.d, self.ziel, "probe", "abgabe")
        with self.assertRaises(ValueError):
            archiv.pfad(h.ROOT / "probe")
        (self.ziel / "02-trend.json").write_text("{}")
        with self.assertRaises(ValueError):
            archiv.weiter(self.d, self.ziel)
        self.assertFalse((self.ziel / "03-bestand.json").exists())

    def test_unerwartete_datei(self):
        archiv.anlegen(self.d, self.ziel, "probe", "eingang")
        (self.ziel / "ungueltig").write_text("...")
        with self.assertRaises(ValueError):
            archiv.abgleich(self.d, self.ziel)

    def test_zeitgrenzen(self):
        for stamp in ("2028-12-15T23:00:00+00:00", "2028-11-30T20:00:00+01:00", "2028-12-10T12:00"):
            with self.assertRaises(ValueError):
                probe(self.p, archiv.kunstreihe(self.p), datetime.fromisoformat(stamp))
        for feld, x in (("basis","2022 = 100"), ("methodenbruch", True), ("art", "real")):
            daten = archiv.kunstreihe(self.p)
            daten[feld] = x
            with self.assertRaises(ValueError):
                probe(self.p, daten, datetime.fromisoformat("2028-12-05T13:00+01:00"))

    def test_masse_und_nacharbeit(self):
        _, d = archiv.berechne(self.p, self.paket, "pruefstichtag")
        a = d["Vollzeit"]
        self.assertEqual(a["guete"]["trend"]["mae"], 0)
        self.assertEqual(a["guete"]["fortschreibung"]["trefferrate"], 1)
        self.assertEqual(a["nacharbeit"], [])
        self.assertFalse(a["freigabe"])
        b = d["Teilzeit"]
        self.assertEqual(b["guete"]["trend"]["bias"], 0)
        self.assertEqual(b["guete"]["trend"]["mae"], 2)
        self.assertAlmostEqual(b["guete"]["trend"]["winkler"], 40)
        self.assertEqual(b["guete"]["trend"]["trefferrate"], 1/3)
        self.assertEqual([x["kriterium"] for x in b["nacharbeit"]], ["MAE","DECKUNG","BREITE"])
        self.assertTrue(all(x["neuer_test"] == "NEU-1" for x in b["nacharbeit"]))
        self.assertEqual(len(d["Geringfügige Beschäftigung"]["nacharbeit"]), 4)
        echt = auswertung.bewerte(a["guete"], self.d["grenzen"], self.p["niveau"])
        self.assertTrue(all(x["status"] == "gesperrt" for x in echt.values()))

    def test_fehlendes_quartal(self):
        werte = archiv.kunstwerte(self.p, "pruefstichtag")
        ist = {g: {q: z["wert"] for q, z in werte[g].items()} for g in werte}
        ist["Vollzeit"]["2029-Q2"] = None
        a = auswertung.je_gruppe(self.p, self.paket["prognosen"], ist, archiv.TESTGRENZEN)
        self.assertIsNone(a["Vollzeit"]["guete"])
        self.assertEqual(a["Vollzeit"]["ausstehend"], ["2029-Q2"])
        self.assertIsNotNone(a["Teilzeit"]["guete"])
        self.assertIsNone(auswertung.revision(self.p, a, a)["Vollzeit"])
        ist["Vollzeit"]["2029-Q4"] = 999
        with self.assertRaises(ValueError):
            auswertung.je_gruppe(self.p, self.paket["prognosen"], ist, archiv.TESTGRENZEN)

    def test_revision(self):
        lauf, a = archiv.berechne(self.p, self.paket, "pruefstichtag")
        original = deepcopy(a)
        _, b = archiv.berechne(self.p, self.paket, "revision", lauf)
        diff = auswertung.revision(self.p, a, b)
        self.assertEqual(a, original)
        for g in self.p["gruppen"]:
            self.assertEqual(diff[g]["zellen"]["2029-Q2"], {"revision": -1, "fehleraenderung": 1})
        b["Vollzeit"]["zellen"]["trend"]["2029-Q2"]["punkt"] += 1
        with self.assertRaises(ValueError):
            auswertung.revision(self.p, a, b)

    def test_keine_wiederverwendung(self):
        with self.assertRaises(ValueError):
            h.nachtest(self.p, self.p["quartale"])
        self.assertFalse(self.d["nachtest"]["unbenutzt_bestaetigt"])


if __name__ == "__main__":
    unittest.main()
