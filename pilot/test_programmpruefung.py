"""Ausschließlich erfundene Voten. Keine Partei erhält eine Auslegung."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pilot.programmpruefung import pruefen as p, sichtung as s


def beispiel(rolle, teil):
    d = s.vorlage(rolle, teil)
    d.update(kuerzel="Test-" + rolle, abgegeben_am="2026-12-20T12:00:00+01:00")
    for f in d["felder"].values():
        w = f["bewertung"]
        w.update(dict.fromkeys((*s.TEXT, "teilregel"), "Nicht öffentliches Beispiel"))
        w.update(code="offen", seiten=[1], abdeckung="offen")
    return d


def spruch(datei):
    d, _ = s.lesen(datei)
    d.update(kuerzel="Test-D", abgegeben_am="2026-12-20T11:30:00+00:00")
    for fall in d["faelle"].values():
        fall["spruch"] = dict.fromkeys(p.SPRUCHE, "Testkommentar")
        fall["spruch"]["urteil"] = "B"
    return d


class Programmpruefung(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ort = Path(tmp.name)
        self.a, self.b = [beispiel(r, "a2") for r in "AB"]
        self.k = next(iter(self.b["felder"]))
        self.w = self.b["felder"][self.k]["bewertung"]
        self.w["begruendung"] = "Geänderte Lesart"

    def sichern(self, *daten):
        pfade = []
        for d in daten:
            pfad = self.ort / f"abgabe-{len(list(self.ort.iterdir()))}.json"
            s.schreiben(pfad, d)
            pfade.append(pfad)
        return pfade

    def test_leere_vorlagen(self):
        ziel = self.ort / "vorlagen"
        p.exportieren(ziel)
        with self.assertRaises(FileExistsError):
            p.exportieren(ziel)
        with self.assertRaises(ValueError):
            p.exportieren(s.ROOT / "keine-ablage")
        for r in "AB":
            vor, _ = s.lesen(ziel / r / "a2.json")
            nach, _ = s.lesen(ziel / r / "wohnen.json")
            self.assertEqual(len(vor["felder"]), 14)
            self.assertEqual(len(nach["felder"]), 7)
            self.assertEqual({**vor["felder"], **nach["felder"]}, s.bogen(r)["felder"])
            self.assertTrue(all(x is None for e in vor["felder"].values()
                                for x in e["bewertung"].values()))
            with self.assertRaises(ValueError):
                s.pruefe(vor, r, "a2")

    def test_abgleich_mit_gesamtbogen(self):
        rest = [beispiel(r, "wohnen") for r in "AB"]
        a, b, delta = s.abgleich(self.a, self.b, "a2", rest)
        self.assertEqual(len(a["felder"]), 21)
        self.assertEqual(delta, s.abgleich(a, b, "gesamt")[2])
        self.assertEqual(delta[self.k]["abweichungen"], ["begruendung"])
        self.assertEqual(len(self.a["felder"]), 14)
        with self.assertRaises(ValueError):
            s.abgleich(a, b, "gesamt", rest)

    def test_wechsel_und_zeitfolge(self):
        for k, v in [("kuerzel", "Dritte Person"), ("abgegeben_am", "2026-12-20T10:59:59+00:00")]:
            x = beispiel("A", "wohnen")
            x[k] = v
            with self.assertRaises(ValueError):
                s.abgleich(self.a, self.b, "a2", [x, beispiel("B", "wohnen")])
        self.b["kuerzel"] = "ＴＥＳＴ-A"
        with self.assertRaises(ValueError):
            s.abgleich(self.a, self.b, "a2")

    def test_quelle_und_feldmenge(self):
        for name in ("sha256", "url"):
            falsch = deepcopy(self.a)
            falsch["felder"][self.k][name] += "2"
            with self.assertRaises(ValueError):
                s.pruefe(falsch, "A", "a2")
        del self.a["felder"][self.k]
        with self.assertRaises(ValueError):
            s.pruefe(self.a, "A", "a2")

    def test_widerspruch_in_der_kodierung(self):
        for update in ({"seiten": [True]}, {"seiten": [1, 1]}, {"seiten": []},
                       {"suchweg": ["fremder Text"]}, {"code": "schweigen"},
                       {"code": "schweigen", "suchweg": "Suche", "abdeckung": "berechenbar"},
                       {"code": "verfahrensziel", "cent_pro_stunde": 1400},
                       {"code": "bestimmt", "cent_pro_stunde": True}):
            falsch = deepcopy(self.b)
            falsch["felder"][self.k]["bewertung"].update(update)
            with self.subTest(update=update), self.assertRaises(ValueError):
                s.pruefe(falsch, "B", "a2")
        self.w.update(code="schweigen", seiten=[], suchweg="gesamtes Dokument durchsucht")
        s.pruefe(self.b, "B", "a2")

    def test_doppelte_angaben(self):
        pfad = self.ort / "mehrdeutig"
        pfad.write_text('{"code":"schweigen","code":"offen"}')
        with self.assertRaises(ValueError):
            s.lesen(pfad)

    def test_keine_antworten_im_bericht(self):
        paare = self.sichern(self.a, self.b)
        bericht = p.auswertung("a2", paare)
        self.assertEqual(bericht["noch_nicht_geprüft"], 7)
        self.assertEqual(bericht["ungeklärt"], [self.k])
        self.assertFalse(bericht["unabhaengigkeit_bestaetigt"])
        for text in ("Nicht öffentlich", "Geänderte Lesart", "Test-A", "Test-B"):
            self.assertNotIn(text, json.dumps(bericht, ensure_ascii=False))
        with self.assertRaises(ValueError):
            p.auswertung("a2", self.sichern(self.a, beispiel("B", "a2")), auftrag=self.ort / "leer")

    def test_spruch_ohne_freigabe(self):
        paare = self.sichern(self.a, self.b)
        pfad = self.ort / "auftrag"
        p.auswertung("a2", paare, auftrag=pfad)
        d = spruch(pfad)
        self.assertEqual(set(d["faelle"]), {self.k})
        for wahl, offen in [("A", []), ("B", []), ("ungeklärt", [self.k]), (None, [self.k])]:
            fall = d["faelle"][self.k]
            fall["spruch"]["urteil"] = wahl
            if wahl is None:
                fall["spruch"] = dict.fromkeys(p.SPRUCHE)
            b = p.auswertung("a2", paare, entscheid=self.sichern(d)[0])
            self.assertEqual(b["ungeklärt"], offen)
            self.assertFalse(b["freigegeben"])
            self.assertFalse(b["saldovergleich"])

    def test_nachtraegliche_aenderung_und_falsche_rolle(self):
        paare = self.sichern(self.a, self.b)
        auftrag = self.ort / "auftrag"
        p.auswertung("a2", paare, auftrag=auftrag)
        d = spruch(auftrag)
        for wert in [{"rolle": "A"}, {"kuerzel": "test-a"}, {"abgegeben_am": "2026-12-20T10:59:59+00:00"},
                     {"faelle": {}}, {"originale_sha256": {}}]:
            with self.assertRaises(ValueError):
                p.auswertung("a2", paare, entscheid=self.sichern(dict(d, **wert))[0])
        fall = d["faelle"][self.k]
        fall["spruch"]["gegenstimme"] = None
        with self.assertRaises(ValueError):
            p.auswertung("a2", paare, entscheid=self.sichern(d)[0])
        fall["spruch"]["gegenstimme"] = "bleibt"
        fall["A"]["bewertung"]["seiten"] = [True]
        with self.assertRaises(ValueError):
            p.auswertung("a2", paare, entscheid=self.sichern(d)[0])
        paare[0].write_bytes(paare[0].read_bytes() + b"\n")
        with self.assertRaises(ValueError):
            p.auswertung("a2", paare, entscheid=self.sichern(spruch(auftrag))[0])

    def test_a2_einmal_anrechnen(self):
        paare = self.sichern(self.a, self.b)
        a2 = self.ort / "a2"
        p.auswertung("a2", paare, auftrag=a2)
        alt = self.sichern(spruch(a2))[0]
        a, b = [beispiel(r, "wohnen") for r in "AB"]
        key = next(iter(b["felder"]))
        b["felder"][key]["bewertung"]["kontext"] = "anderer Kontext"
        neue = self.sichern(a, b)
        c2 = self.ort / "c2"
        vor = p.auswertung("a2", paare, neue, auftrag=c2, a2_spruch=alt)
        self.assertEqual(vor["ungeklärt"], [key])
        self.assertEqual(vor["stimmen_je_rolle"], 21)
        d = spruch(c2)
        self.assertEqual(set(d["faelle"]), {key})
        self.assertIn("D-a2", d["originale_sha256"])
        ergebnis = p.auswertung("a2", paare, neue, entscheid=self.sichern(d)[0], a2_spruch=alt)
        self.assertEqual(ergebnis["ungeklärt"], [])
        self.assertEqual(len(ergebnis["abweichungen"]), 2)
        self.assertEqual(len(ergebnis["dateien_sha256"]), 6)
        self.assertEqual(ergebnis["freigegeben"], [])
