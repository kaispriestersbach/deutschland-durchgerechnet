"""F5 · Verfahrensproben mit ausdrücklich erfundenen Daten. Keine echte Hinterlegung."""
from copy import deepcopy
from datetime import date, datetime
import json
import unittest
from unittest.mock import patch

from pilot.f5 import h2, pruefen as f5


def zeit(s):
    return datetime.fromisoformat(s)


class Uebergabe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = f5.pruefe(f5.bericht())

    def test_bestand(self):
        self.assertEqual(self.d["dateien"], 64)
        self.assertEqual(set(self.d["historie"]), {"F1", "F2", "F3", "F6"})
        for r in self.d["historie"].values():
            self.assertEqual(r["soll_sha256"], r["ist_sha256"])
            self.assertFalse(r["extern_repliziert"])
        self.assertEqual(self.d["historie"]["F6"]["juliband"]["unter_oktober"], 105)
        self.assertIsNone(self.d["historie"]["F6"]["empirisch"])
        self.assertFalse(self.d["veroeffentlichung"])
        self.assertIn("F4", self.d["matrix"])
        for x in self.d["matrix"].values():
            self.assertFalse(x["freigabe"])
            self.assertIsNone(x["externes_votum"])

    def test_mutation(self):
        with patch.object(f5.Path, "read_bytes", return_value=b"{}"):
            with self.assertRaises(ValueError):
                f5.bestand()
        with self.assertRaises(ValueError):
            f5.pruefe({**self.d, "freigabe": True})

    def test_vergleich(self):
        d = json.loads(json.dumps(self.d))
        self.assertEqual(f5.vergleich(self.d, d)["abweichungen"], [])
        del d["historie"]["F2"]
        d["historie"]["F3"]["extern_repliziert"] = True
        self.assertEqual(f5.vergleich(self.d, d)["abweichungen"], ["F2", "F3", "Gesamtbericht"])

    def test_parteien(self):
        p = self.d["parteien"]
        self.assertEqual(len(p), 7)
        self.assertEqual(len({f["id"] for v in p.values() for f in v["felder"]}), 21)
        for v in p.values():
            self.assertEqual((v["verfahren"], len(v["felder"]), v["frist_kalendertage"]),
                             ("F5-K1", 3, 14))
            self.assertIsNone(v["versand"])
        sendezeit = date(2026, 3, 22)
        erfolg = dict.fromkeys(p, True)
        self.assertEqual(f5.frist(sendezeit, erfolg).isoformat(), "2026-04-05T23:59:00+02:00")
        for name in p:
            self.assertIsNone(f5.frist(sendezeit, {**erfolg, name: False}))
        with self.assertRaises(ValueError):
            f5.frist(sendezeit, {"X": True})

    def test_korrektur(self):
        self.assertFalse(f5.korrektur("Stellungnahme", ["F4"])["historie_aendern"])
        self.assertEqual(f5.korrektur("Fundstelle", ["F4"])["sperren"], ["F4"])
        self.assertEqual(set(f5.korrektur("Datenschutz", None)["sperren"]), set(f5.BEREICHE))
        self.assertFalse(f5.korrektur("Rechenfehler", ["F6", "F1"])["wiederfreigabe"])
        for teile in ([], ["F2"], ["F4", "X"]):
            with self.assertRaises(ValueError):
                f5.korrektur("Fundstelle", teile)

    def test_keine_abgabe(self):
        h = self.d["h2"]
        self.assertEqual(len(h["zellen"]), 9)
        self.assertIsNone(h["hinterlegung"])
        self.assertFalse(h["plan"]["abgegeben"])
        for z in h["zellen"]:
            for k in ("trend", "fortschreibung", "erstwert", "revision"):
                self.assertIsNone(z[k])


class Ablauf(unittest.TestCase):
    def setUp(self):
        self.p = json.loads((f5.ROOT / "forschung/p10/matrix.json").read_bytes())["prognose"]
        self.daten = {"art": "Kunstreihe", "basis": h2.BASIS, "tabelle": self.p["tabelle"],
                      "methodenbruch": False, "verfuegbar": zeit("2028-11-29T18:00+01:00"),
                      "archiviert": zeit("2028-11-30T20:00+01:00"),
                      "reihen": {g: {f"{j}-{q[-2:]}": j - 1900 for j in range(2008, 2029)
                                     for q in self.p["quartale"]} for g in self.p["gruppen"]}}
        self.abgabe = zeit("2028-12-15T22:59:59+00:00")
        self.paket = h2.testabgabe(self.p, self.daten, self.abgabe)
        self.sha = h2.kennung(self.paket)
        self.erster = zeit("2030-03-31T12:00+02:00")
        self.spaeter = zeit("2030-09-30T12:00+02:00")

    def werte(self, stufe="pruefstichtag"):
        revision = stufe == "revision"
        return {g: {q: {"art": "Kunstreihe", "basis": h2.BASIS, "tabelle": self.p["tabelle"],
                        "gruppe": g, "quartal": q, "stufe": stufe, "wert": 130 if revision else 129,
                        "bekannt": self.spaeter if revision else zeit("2029-12-01T10:00+01:00")}
                    for q in self.p["quartale"]} for g in self.p["gruppen"]}

    def test_fristen(self):
        for s in ("2028-11-30T22:59:59+00:00", "2028-12-15T23:00:00+00:00", "2028-12-13T23:30"):
            with self.assertRaises(ValueError):
                h2.testabgabe(self.p, self.daten, zeit(s))
        for stufe, s in (("pruefstichtag", "2030-03-30T23:59+01:00"),
                         ("pruefstichtag", "2030-03-31T22:00+00:00"),
                         ("revision", "2030-04-30T12:00+02:00")):
            with self.assertRaises(ValueError):
                h2.termin(self.p, stufe, zeit(s))

    def test_datenstand(self):
        for feld, x in (("basis", "2020 = 100"), ("methodenbruch", None), ("art", "Echt"),
                        ("verfuegbar", zeit("2028-12-01T00:00+01:00"))):
            with self.assertRaises(ValueError):
                h2.testabgabe(self.p, {**self.daten, feld: x}, self.abgabe)
        self.daten["reihen"]["Vollzeit"]["2029-Q1"] = 100
        with self.assertRaises(ValueError):
            h2.testabgabe(self.p, self.daten, self.abgabe)

    def test_beide_pruefungen(self):
        a = h2.testvergleich(self.p, self.paket, self.sha, "pruefstichtag", self.erster, self.werte())
        b = h2.testvergleich(self.p, self.paket, self.sha, "revision", self.spaeter,
                             self.werte("revision"), a, h2.kennung(a))
        self.assertEqual(b["erstlauf_sha256"], h2.kennung(a))
        self.assertEqual(a["auswertung"]["Vollzeit"]["trend"]["mae"], 0)
        self.assertEqual(b["auswertung"]["Vollzeit"]["trend"]["mae"], 1)
        self.assertEqual(a["auswertung"]["Teilzeit"]["mae_gewinn"], 1)
        self.assertFalse(b["freigabe"])
        with self.assertRaises(ValueError):
            h2.testvergleich(self.p, self.paket, self.sha, "revision", self.spaeter,
                             self.werte("revision"), {**a, "zellen": {}}, h2.kennung(a))

    def test_keine_mischung(self):
        for feld, x in (("bekannt", self.spaeter), ("stufe", "revision"), ("gruppe", "Teilzeit"),
                        ("bekannt", zeit("2029-01-02T10:00+01:00")), ("quartal", "2029-Q2")):
            z = self.werte()
            z["Vollzeit"]["2029-Q1"][feld] = x
            with self.assertRaises(ValueError):
                h2.testvergleich(self.p, self.paket, self.sha, "pruefstichtag", self.erster, z)
        with self.assertRaises(ValueError):
            h2.testvergleich(self.p, self.paket, self.sha, "revision", self.spaeter, self.werte("revision"))
        neu = deepcopy(self.paket)
        neu["prognosen"]["Vollzeit"]["2029-Q1"]["trend"][0] += 1
        with self.assertRaises(ValueError):
            h2.testvergleich(self.p, neu, self.sha, "pruefstichtag", self.erster, self.werte())


if __name__ == "__main__":
    unittest.main()
