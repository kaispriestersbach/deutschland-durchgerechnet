from collections import Counter
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from machbarkeit.evs2023 import modell, quelle
from machbarkeit.evs2023.pruefen import studien


class EVS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten, cls.kontrollen = modell.auswerten()
        cls.profil = cls.daten["profile"]
        cls.basis = cls.daten["basis"][0]

    def test_quelle_und_umfang(self):
        with TemporaryDirectory() as d:
            pfad = Path(d) / "evs.xlsx"
            pfad.write_bytes(quelle.QUELLE.read_bytes() + b"!")
            with self.assertRaisesRegex(ValueError, "Quelldatei"):
                quelle.lesen(pfad)
        self.assertEqual(len(quelle.lesen()), 18)
        self.assertEqual({k: len(v) for k, v in self.daten.items()},
                         dict(basis=36, waren=191, gruppen=1475, profile=59, szenarien=150))

    def test_originalkonflikte(self):
        abw = [p for p in self.profil if p["quellenkonflikt"]]
        self.assertEqual([(p["basiszeile"], p["tausend"], p["tausend_csv"], p["nahrung_cent"])
                          for p in abw], [(12, 2341, 3241, 18345)])
        konflikt = [(w["zeile"], w["csv_zeile"], w["einheit"], w["einheit_csv"])
                    for w in self.daten["waren"] if w["einheit"] != w["einheit_csv"]]
        self.assertEqual(konflikt, [(166, 161, "g", "X")])
        with self.assertRaisesRegex(ValueError, "Hochrechnung"):
            modell.kontrolle([dict(p, tausend=p["tausend_csv"]) for p in self.profil], self.basis)

    def test_qualitaetszeichen(self):
        gruppen = self.daten["gruppen"]
        self.assertEqual(Counter(z["status"] for z in gruppen),
                         {"": 1247, "()": 134, "-": 59, "/": 35})
        for z in gruppen:
            self.assertEqual(z["cent"] is None, z["status"] in ("-", "/"))
            if z["status"] == "()":
                self.assertGreaterEqual(z["cent"], 0)

    def test_warengrenzen(self):
        waren = {w["zeile"]: w for w in self.daten["waren"]}
        self.assertEqual(len(waren), 191)
        self.assertEqual(Counter(w["reform"] for w in waren.values()),
                         {"Kandidat": 104, "offen": 61, "ausgeschlossen": 22, "Reformumfang offen": 4})
        self.assertEqual(waren[14]["anlage_2_nr"], "31")
        self.assertEqual(waren[167]["reform"], "Reformumfang offen")
        for i in [45, 58, 127, 163]:
            self.assertIsNone(waren[i]["satz_prozent"])
        for i in [165, 174, 193, 197]:
            self.assertEqual(waren[i]["reform"], "ausgeschlossen")
        self.assertTrue(all(p["beguenstigt_inland_cent"] is None for p in self.profil))

    def test_drei_zerlegungen(self):
        self.assertEqual(self.basis["n"], 9965)
        self.assertEqual([z["mittel_cent"] for z in self.kontrollen.values()],
                         [33376.5127, 33376.1397, 33376.8035])
        with self.assertRaisesRegex(ValueError, "doppelte Gruppe"):
            modell.kontrolle(self.profil + [self.profil[1]], self.basis)
        for p in self.profil:
            if p["tabelle"] == "63231-05" and p["spalte"] == "I":
                self.assertEqual((p["n"], p["nahrung_cent"]), (1628, 49266))

    def test_getrennte_rechenproben(self):
        s = self.daten["szenarien"]
        self.assertEqual(len({(z["tabelle"], z["zelle"], z["weitergabe_bp"]) for z in s}), 150)
        for z in s:
            self.assertEqual(z["ersparnis_cent"] + z["mehrerloes_cent"], z["ausfall_cent"])
            if z["weitergabe_bp"] == 0:
                self.assertEqual(z["ersparnis_cent"], 0)
        self.assertEqual([z["ersparnis_cent"] for z in s[:6]], [0, 54, 107, 0, 312, 624])

    def test_keine_studien_doppelt_oder_als_parameter(self):
        karten = json.loads((quelle.ORT / "studien.json").read_text(encoding="utf-8"))
        text = (quelle.ORT / "Preisstudien.md").read_text(encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Doppelzählung"):
            studien(karten + karten[:1], text)
        with self.assertRaisesRegex(ValueError, "Übernahme"):
            studien([dict(karten[0], parameter=0.7)] + karten[1:], text)
