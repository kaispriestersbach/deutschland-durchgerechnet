"""F4 · Referenzen, vorläufige Auslegungen, getrennte Ebenen und Ausgabesperren."""
from copy import deepcopy
from itertools import combinations
from unittest import TestCase
from unittest.mock import patch

from pilot.f4 import pruefen as f


class Quellen(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = f.bericht()

    def test_quellen_und_zeitstand(self):
        r = f.a2.lade()
        self.assertEqual(len(self.d["felder"]), 21)
        self.assertEqual(len(self.d["programme"]), 7)
        self.assertEqual(sum(len(x["fundstellen"]) for x in self.d["felder"].values()), 49)
        for quelle in r["felder"]:
            row = self.d["felder"][quelle["id"]]
            self.assertTrue(row["programmbefund"].startswith(quelle["instrument"]))
            self.assertEqual(row["stichtag"], "2025-02-22")
            pdf = self.d["programme"][row["programm"]]
            self.assertIsNone(pdf["erstverfuegbarkeit_datei"])
            self.assertEqual(row["fundstellen"], [
                {**s, "url": pdf["url"] + "#page=" + str(s["seite"])} for s in quelle["fundstellen"]])
            self.assertFalse(row["freigabe"])
            self.assertIsNone(row["wirkung"])
            self.assertEqual(row["finanzstatus"], "offen")
            self.assertIn("Vorläufig", row["pruefstatus"])

    def test_ebenen(self):
        for row in self.d["felder"].values():
            text = [row[k] for k in ("programmbefund", "institutionen", "kapazitaet",
                                      "einigung", "pruefannahme")]
            self.assertTrue(all(x.strip() for x in text))
            self.assertEqual(len(set(text)), 5)
            self.assertIn("Kapazität offen", row["kapazitaet"])
            self.assertIn("Hypothetische Variante", row["einigung"])
            self.assertNotIn("2025-05-05", " ".join(text))
            self.assertNotIn("13,90", " ".join(text))

    def test_teilregeln(self):
        self.assertEqual(self.d["abdeckung"]["gesamt"], {
            "berechenbar": 0, "teilweise berechenbar": 6, "offen": 15})
        for thema, n in [("arbeit", 4), ("familie", 1), ("wohnen", 1)]:
            self.assertEqual(self.d["abdeckung"]["themen"][thema]["teilweise berechenbar"], n)
        feld = self.d["felder"]
        self.assertEqual(feld["afd-arbeit"]["code"], "schweigen")
        self.assertEqual(feld["union-arbeit"]["code"], "verfahrensziel")
        self.assertNotIn("15 Euro", feld["union-arbeit"]["programmbefund"])
        self.assertIn("15 Euro", feld["spd-arbeit"]["programmbefund"])
        self.assertNotIn("Januar", feld["spd-arbeit"]["programmbefund"])
        self.assertIn("Januar", feld["spd-arbeit"]["pruefannahme"])
        self.assertIn("Frist", feld["linke-wohnen"]["programmbefund"])
        self.assertIn("Schlüssel", feld["linke-familie"]["grenze"])

    def test_alle_paare_gesperrt(self):
        for paar in combinations(self.d["programme"], 2):
            rows = {k: v for k, v in self.d["felder"].items() if v["programm"] in paar}
            self.assertEqual(len(rows), 6)
            a = f.vergleich(rows)
            self.assertFalse(a["freigabe"])
            self.assertIn(f.DECKUNG, a["gruende"])
            self.assertEqual(a, f.vergleich(dict(reversed(list(rows.items())))))

    def test_isolierte_paketfehler(self):
        # Ausschließlich im Arbeitsspeicher gleich gesetzte Prüffelder. Keine Voten.
        rows = {k: deepcopy(v) for k, v in self.d["felder"].items() if v["programm"] in ("union", "spd")}
        for row in rows.values():
            row.update(code="bestimmt", zielgruppe="Kunstgruppe", zeitraum="Testmonat",
                       abdeckung="berechenbar", finanzstatus="belegt", finanzierung="Testkonto")
        self.assertEqual(f.paketpruefung(rows), [])
        self.assertFalse(f.vergleich(rows)["freigabe"])
        for feld, wert, grund in [("zielgruppe", "andere Gruppe", f.UMFANG),
                                   ("zeitraum", "anderer Monat", f.UMFANG),
                                   ("finanzstatus", "offen", f.DECKUNG),
                                   ("finanzierung", " ", f.DECKUNG)]:
            mit_fehler = deepcopy(rows)
            mit_fehler["spd-wohnen"][feld] = wert
            self.assertEqual(f.paketpruefung(mit_fehler), [grund])
            self.assertFalse(f.vergleich(mit_fehler)["freigabe"])
        del rows["spd-arbeit"]
        self.assertIn("Mindestens ein Thema fehlt.", f.paketpruefung(rows))

    def test_quellentausch_und_erfundene_ergebnisse(self):
        for pfad, wert in [(("felder", "spd-arbeit", "wirkung"), 0),
                           (("felder", "fdp-arbeit", "programmbefund"), "15 Euro"),
                           (("felder", "linke-familie", "einigung"), "beschlossen"),
                           (("felder", "afd-arbeit", "fundstellen", 0, "seite"), 15),
                           (("felder", "gruene-wohnen", "freigabe"), True),
                           (("felder", "bsw-arbeit", "finanzstatus"), "belegt"),
                           (("programme", "union", "erstverfuegbarkeit_datei"), "2025-01-01"),
                           (("vergleich", "freigabe"), True),
                           (("eigenbeispiel", "programm"), "spd"),
                           (("rangliste",), []), (("freigabe",), 0)]:
            d = deepcopy(self.d)
            ziel = d
            for key in pfad[:-1]:
                ziel = ziel[key]
            ziel[pfad[-1]] = wert
            with self.subTest(pfad=pfad), self.assertRaises(ValueError):
                f.pruefe(d)

    def test_widerspruch_und_belegwechsel(self):
        for datei in f.STAND:
            with patch.dict(f.STAND, {datei: "0" * 64}), self.assertRaises(ValueError):
                f.bericht()
        c = f.c2.lade()
        c["felder"]["union-arbeit"]["varianten"][0]["cent_pro_stunde"] = 1500
        with patch.object(f.c2, "lade", return_value=c), self.assertRaises(ValueError):
            f.bericht()
        c = f.c2.lade()
        c["felder"]["linke-arbeit"]["dissens"] = "ungeklärt"
        with patch.object(f.c2, "lade", return_value=c), self.assertRaises(ValueError):
            f.bericht()

    def test_einzelrechnung_trotz_sperre(self):
        bericht = f.pruefe(self.d)
        self.assertFalse(bericht["vergleich"]["freigabe"])
        beispiel = bericht["eigenbeispiel"]
        self.assertIn("60 Euro mehr", beispiel["ergebnis"])
        self.assertIn("Fiktiver", beispiel["titel"])
        self.assertEqual(beispiel, f.eigenbeispiel())
        self.assertTrue(all("17,85" not in str(feld) for feld in bericht["felder"].values()))
