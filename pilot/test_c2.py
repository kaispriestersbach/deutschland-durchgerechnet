"""Prüfung der 21 Entwürfe, anonymen Regeln und rein synthetischen Sichtungsbögen."""

from copy import deepcopy
import unittest

from c2.bogen import TEXT, bogen, vergleich
from c2.pruefen import abdeckung, einstufung, freigabe, gegenprobe, lade, pruefe


class Entwurf(unittest.TestCase):
    def test_abdeckung(self):
        d = abdeckung(lade())
        self.assertEqual(d["gesamt"], {"berechenbar": 0, "teilweise berechenbar": 6, "offen": 15})
        for zeile in d["programme"].values():
            self.assertEqual(sum(zeile.values()), 3)
        for zeile in d["themen"].values():
            self.assertEqual(sum(zeile.values()), 7)
        self.assertEqual(d["programme"]["linke"]["teilweise berechenbar"], 3)
        self.assertEqual(d["themen"]["arbeit"]["teilweise berechenbar"], 4)

    def test_pruefpaar(self):
        ergebnis = pruefe(lade())
        self.assertEqual(ergebnis["spd-arbeit"]["cent_pro_stunde"], 1500)
        self.assertIsNone(ergebnis["union-arbeit"]["cent_pro_stunde"])
        for feld in ("union-arbeit", "fdp-arbeit", "afd-arbeit"):
            for nr in (0, 1):
                d = lade()
                d["felder"][feld]["varianten"][nr]["cent_pro_stunde"] = 1500
                with self.subTest(feld=feld, nr=nr), self.assertRaises(ValueError):
                    pruefe(d)

    def test_parteieinfluss(self):
        def bevorzugung(regel, name):
            urteil = einstufung(regel, name)
            if name == "X":
                urteil["freigabe"] = True
            return urteil

        regel = {"cent_pro_stunde": None, "teilwerte": {}, "thema": "arbeit", "code": "verfahrensziel"}
        with self.assertRaisesRegex(ValueError, "Parteiname"):
            gegenprobe(regel, ("A", "X"), bevorzugung)

    def test_jedes_feld_gesperrt(self):
        d = lade()
        for key in d["felder"]:
            for zweck, fehler in (("saldo", "Finanzierung"), ("regel", "Bewertungen"),
                                  ("historisch", "Erstverfügbarkeit")):
                with self.subTest(key=key, zweck=zweck), self.assertRaisesRegex(ValueError, fehler):
                    freigabe(d, key, zweck)
        d["felder"]["spd-arbeit"]["dissens"] = "ungeklärt"
        with self.assertRaisesRegex(ValueError, "Widerspruch"):
            freigabe(d, "spd-arbeit")

    def test_varianten_und_nachtrag(self):
        for feld, wert in (("freigabe", True), ("varianten", []), ("finanzierung", "geklärt")):
            d = lade()
            d["felder"]["linke-familie"][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                pruefe(d)
        d = lade()
        d["nachtraege"][1]["datum"] = "2025-02-22"
        with self.assertRaisesRegex(ValueError, "separat datieren"):
            pruefe(d)


class Sichtung(unittest.TestCase):
    @staticmethod
    def beispiel(rolle):
        d = bogen(rolle)
        d.update(kuerzel="test-" + rolle, abgegeben_am="2026-12-20T12:00:00+01:00")
        for feld in d["felder"].values():
            feld["bewertung"].update(dict.fromkeys((*TEXT, "teilregel"), "synthetische Eingabe"))
            feld["bewertung"].update(code="offen", seiten=[1], abdeckung="offen")
        return d

    def test_leerer_bogen(self):
        a = bogen("A")
        self.assertEqual(len(a["felder"]), 21)
        for feld in a["felder"].values():
            self.assertTrue(all(v is None for v in feld["bewertung"].values()))
        with self.assertRaises(ValueError):
            vergleich(a, bogen("B"))

    def test_dissens_und_uebereinstimmung(self):
        a, b = self.beispiel("A"), self.beispiel("B")
        b["felder"]["spd-arbeit"]["bewertung"]["code"] = "verfahrensziel"
        result = vergleich(a, b)
        self.assertEqual(result["felder"]["spd-arbeit"]["status"], "ungeklärt")
        self.assertEqual(result["felder"]["spd-arbeit"]["abweichungen"], ["code"])
        self.assertEqual(result["felder"]["union-arbeit"]["status"], "formal gleich")
        self.assertFalse(any(f["freigabe"] for f in result["felder"].values()))
        self.assertFalse(result["unabhaengigkeit_bestaetigt"])

    def test_pruefpersonen_und_nachweis(self):
        a, b = self.beispiel("A"), self.beispiel("B")
        for feld, wert in (("kuerzel", " Test-A "), ("abgegeben_am", "2026-01-01"), ("felder", {})):
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                vergleich(a, {**b, feld: wert})
        falsch = deepcopy(b)
        falsch["felder"]["fdp-wohnen"]["sha256"] = "neu"
        with self.assertRaisesRegex(ValueError, "Fassungsbezug"):
            vergleich(a, falsch)
        for code, wert in (("schweigen", None), ("verfahrensziel", 1500)):
            b["felder"]["union-arbeit"]["bewertung"].update(code=code, cent_pro_stunde=wert)
            with self.subTest(code=code), self.assertRaises(ValueError):
                vergleich(a, b)
