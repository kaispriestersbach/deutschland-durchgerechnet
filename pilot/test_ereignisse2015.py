"""Zeitgrenzen, Quellen und Sperren im historischen F1-Register."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import ereignisse as e


class Ereignisse(TestCase):
    def test_bestand_und_sperre(self):
        a = e.audit()
        ids = [r["id"] for r in e.laden()]
        self.assertEqual(a["anzahl"], 7)
        self.assertEqual(a["vor_stichtag"], ["schiff", "milch"])
        self.assertEqual(a["spaeter"], ["franken", "ankaeufe", "abgas", "maut", "grenze"])
        self.assertCountEqual(ids, a["vor_stichtag"] + a["spaeter"])
        self.assertCountEqual(ids, [i for liste in a["achsen"].values() for i in liste])
        self.assertEqual(ids, a["offene_grenzen"])
        self.assertFalse(a["freigabe"])
        self.assertFalse(a["vollstaendigkeit_belegt"])
        self.assertEqual(a["register_sha256"], sha256(e.REGISTER.read_bytes()).hexdigest())

    def test_dokumentdatum_entscheidet_auch_am_stichtag(self):
        r = e.laden()[0]
        daten = [dict(r, id="a", datum="2016-01-31", belegt_am="2014-12-31"),
                 dict(r, id="b", datum="2015-01-01", belegt_am="2015-01-02")]
        with patch.object(e, "REGISTER") as datei:
            datei.read_bytes.return_value = json.dumps(daten).encode()
            a = e.audit()
            self.assertEqual(a["vor_stichtag"], ["a"])
            self.assertEqual(a["spaeter"], ["b"])
            self.assertEqual(a["offene_grenzen"], ["b", "a"])

    def test_zeitliche_und_formale_fehler(self):
        r = e.laden()[0]
        for feld, wert in (("datum", "2014-12-31"), ("datum", "2016-02-01"),
                           ("datum", "2015-02-29"), ("belegt_am", "2016-02-01"),
                           ("belegt_am", "20141231"), ("quelle", "https:///"),
                           ("quelle", "Datei"), ("kanal", "  "), ("achse", "unbekannt"),
                           ("grenze_cent", 0), ("grenze_cent", False), ("zielwert", 99)):
            with self.subTest(feld=feld, wert=wert), self.assertRaises(ValueError):
                e._lesen(json.dumps([{**r, feld: wert}]))

    def test_fehlende_und_doppelte_angaben(self):
        r = e.laden()[0]
        fehlt = dict(r)
        del fehlt["quelle"]
        doppelt = '[{"id": "ignoriert", ' + json.dumps(r)[1:] + ']'
        for daten in ("[]", "{}", doppelt, json.dumps([fehlt]), json.dumps([r, r])):
            with self.assertRaises(ValueError):
                e._lesen(daten)

    def test_wiederholung_und_abweichung(self):
        with TemporaryDirectory() as tmp:
            pfad = Path(tmp)
            a = e.laufen(pfad)
            self.assertEqual(e.laufen(pfad), a)
            self.assertEqual(json.loads((pfad/"audit.json").read_bytes()), a)
            veraendert = pfad/"register.json"
            veraendert.write_bytes(e.REGISTER.read_bytes()+b"\n")
            with patch.object(e, "REGISTER", veraendert), self.assertRaises(ValueError):
                e.laufen(pfad)
            self.assertEqual(json.loads((pfad/"audit.json").read_bytes()), a)
