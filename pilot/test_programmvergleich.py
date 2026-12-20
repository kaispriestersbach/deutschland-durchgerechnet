from copy import deepcopy
import unittest

from pilot.programmvergleich.bauen import HIER, bericht, render, beleg, zeige


class Programme(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = bericht()

    def test_vollstaendig(self):
        html = render(self.d)
        self.assertEqual(html, (HIER / "programme.html").read_text(encoding="utf-8"))
        self.assertEqual(html.count("<article "), 21)
        self.assertEqual(html.count('target="_blank"'), 49)
        self.assertEqual(html.count('data-umfang="teilweise berechenbar"'), 6)
        self.assertEqual(html.count('data-umfang="offen"'), 15)
        self.assertEqual(html.count("Einigungsvariante"), 21)
        for key in self.d["felder"]:
            self.assertEqual(html.count(f'id="titel-{key}"'), 1)
        self.assertNotIn("<script src", html)
        self.assertNotIn("<!--", html)

    def test_kein_auto_update(self):
        for name in ("freigabe", "wirkung", "stichtag"):
            d = deepcopy(self.d)
            d["felder"]["spd-arbeit"][name] = True
            with self.assertRaises(ValueError):
                render(d)
        d = deepcopy(self.d)
        d["vergleich"]["freigabe"] = True
        with self.assertRaises(ValueError):
            render(d)

    def test_quelle_und_auszeichnung(self):
        d = deepcopy(self.d)
        f = d["felder"]["union-arbeit"]
        f["programmbefund"] = "<em>Quelle & Text</em>"
        self.assertIn("&lt;em&gt;Quelle &amp; Text&lt;/em&gt;", zeige(d, "union", "arbeit"))
        q = f["fundstellen"][0]
        with self.assertRaises(ValueError):
            beleg(q, d["programme"]["spd"]["url"])
        q["seite"] += 1
        with self.assertRaises(ValueError):
            render(d)
