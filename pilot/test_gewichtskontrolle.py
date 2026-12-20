"""E2 · zweiter Rechenweg über SQLite, nur für die in E2.1 fixierten Kunstzellen."""
import json
from pathlib import Path
import sqlite3
import unittest

from pilot.e2.pruefen import bericht, pruefe


class Gegenrechnung(unittest.TestCase):
    def setUp(self):
        muster = json.loads(Path(__file__).with_name("e2").joinpath("muster.json").read_text())
        self.d = pruefe(bericht())["gruppen"]
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE probe(zelle TEXT, w INTEGER, betrag INTEGER)")
        self.db.executemany("INSERT INTO probe VALUES(?,?,?)",
                            [(k, w, x) for k, zeilen in muster["gruppen"].items() for _, w, x in zeilen])

    def test_skalierung_und_fallzahl(self):
        # E2.1 hat 25 Einheiten in N und 10 in S. Die Zielmassen sind 50 und 10.
        for k, werte in self.d.items():
            n, masse, n_eff, belegt = self.db.execute("""
                SELECT count(*), coalesce(sum(w), 0) * CASE substr(zelle,1,1) WHEN 'N' THEN 2 ELSE 1 END,
                       1.0*sum(w)*sum(w)/sum(w*w), count(betrag)
                FROM probe WHERE zelle = ?""", (k,)).fetchone()
            self.assertEqual((n, masse, n_eff, belegt),
                             tuple(werte[x] for x in ("n", "masse_test", "n_eff", "n_belegt")))
            self.assertFalse(werte["hochrechnung"])

    def test_rang_ohne_gewichtsexpansion(self):
        # Die Skalierung ist innerhalb der Zelle konstant und kürzt sich heraus.
        for k, werte in self.d.items():
            if not werte["quantile"]:
                self.assertEqual(werte["synthetischer_test"], "gesperrt")
                continue
            ersatzwege = {"vollstaendig": "NULL"}
            if k == "N-F-T":
                ersatzwege.update(unten="min(betrag)", oben="max(betrag)")
            self.assertEqual(set(ersatzwege), set(werte["quantile"]))
            for typ, ersatz in ersatzwege.items():
                for i, prozent in enumerate((10, 50, 90)):
                    wert, = self.db.execute(f"""
                        WITH v AS (
                            SELECT w, coalesce(betrag, (SELECT {ersatz} FROM probe WHERE zelle=:k LIMIT 1)) x
                            FROM probe WHERE zelle=:k
                        )
                        SELECT min(x) FROM v AS a WHERE 100*(SELECT sum(w) FROM v WHERE x <= a.x)
                            >= :p*(SELECT sum(w) FROM v WHERE x IS NOT NULL)
                    """, {"k": k, "p": prozent}).fetchone()
                    self.assertEqual(wert, werte["quantile"][typ]["ist_cent"][i])
