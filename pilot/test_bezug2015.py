"""Erwartete Zahlungen aus Modellansprüchen. Keine empirische Bezugsquote."""
from dataclasses import replace
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import bezug, gruppen, recht, transfers
from pilot.pruefungen.lohn2015.ruecktest.simulation.haushalte import TYPEN


class Bezug(TestCase):
    def test_betrag_anker_und_monotonie(self):
        for f, anker in bezug.ANKER_CENT.items():
            anteile = [bezug.quote("betrag", f, x) for x in (0, anker//2, anker, 2*anker)]
            self.assertEqual(anteile[0], 0)
            self.assertEqual(anteile[2], bezug.QUOTEN[f])
            self.assertTrue(all(x < y for x, y in zip(anteile, anteile[1:])))
            self.assertLessEqual(anteile[-1], 1000)
            self.assertEqual(bezug.quote("konstant", f, 1), anteile[2])

    def test_doppelanspruch_und_kindergeld(self):
        typ = replace(TYPEN["ein_elternteil"], warm_cent=55000)
        konto = transfers.haushalt(2016, 1, (160000,), typ, 42000, 3)
        z = bezug.erwartung(konto, "konstant")
        self.assertEqual((z.alg2, z.wohngeld, z.kinderzuschlag), (0, 14100*134, 14000*118))
        self.assertEqual((z.p_wohngeld, z.p_kinderzuschlag), (134, 118))
        self.assertEqual(konto.kindergeld, 19000)
        self.assertEqual(z.unter_bedarf, 0)
        self.assertEqual(z.luecke, 0)
        self.assertEqual(bezug.erwartung(konto, "kein").alg2, 0)

    def test_zahlungszustaende_vor_mittelung(self):
        konto = transfers.haushalt(2016, 1, (), TYPEN["allein"], 45000, 3)
        z = bezug.erwartung(konto, "konstant")
        self.assertEqual((z.unter_bedarf, z.luecke), (431, 431*95400))
        self.assertEqual(bezug.erwartung(konto, "voll").luecke, 0)
        self.assertEqual(bezug.erwartung(konto, "kein").unter_bedarf, 1000)
        # Künstlicher Grenzfall. Nur beide Leistungen zusammen decken die Lücke.
        fall = konto._replace(alg2=0, wohngeld=5000, kinderzuschlag=14000, netto=konto.bedarf-6000)
        z = bezug.erwartung(fall, "konstant")
        self.assertEqual((z.unter_bedarf, z.luecke), (882, 866*6000+16*1000))
        klein = bezug.erwartung(fall._replace(wohngeld=1000), "betrag")
        self.assertEqual(klein.p_wohngeld, klein.p_kinderzuschlag)
        solo = bezug.erwartung(fall._replace(wohngeld=0), "betrag")
        self.assertGreater(solo.p_kinderzuschlag, klein.p_kinderzuschlag)

    def test_ungueltige_angaben(self):
        for args in [("voll", "alg2", -1), ("offen", "alg2", 0), ("voll", "kindergeld", 1),
                     ("hoch", "alg2", True), ("konstant", "wohngeld", None)]:
            with self.assertRaises(ValueError):
                bezug.quote(*args)
        konto = transfers.haushalt(2016, 1, (), TYPEN["allein"], 45000, 3)
        with self.assertRaises(ValueError):
            bezug.erwartung(konto._replace(wohngeld=12300), "voll")


class Panel(TestCase):
    def test_sperre_und_gleiche_paare(self):
        def row(jobs):
            return {m: {"ohne": (), "test": jobs} for m in recht.STICHTAGE}
        gut, offen = row(()), row((50000, 80000))
        for lauf in ([gut, offen], [offen, offen], [gut, gut]):
            r = recht.auswerten([lauf, lauf], ["test"], 2)
            v = r["monate"]["2016-01"]["allein"]["basis"]
            for z in [v, *v["bezugsvarianten"].values()]:
                self.assertEqual(z["gesamtwirkung_cent"] is None, offen in lauf)
                if gut in lauf:
                    self.assertEqual(z["budget_delta_cent"]["test"], dict(mittel=0, mcse=0))
                    f = z["bezugsstatistik"]["test"]["leistungen"]
                    self.assertEqual(f["alg2"]["berechtigte"], v["paare"])
                    self.assertIsNone(f["wohngeld"]["quote_prozent"])
                else:
                    self.assertIsNone(z["bezugsstatistik"])
                    self.assertIsNone(z["mittel_cent"])

    def test_alle_szenarien_und_budgets(self):
        r = gruppen.gruppenversuch(17, 2, 2, mit_recht=True)["recht"]
        self.assertFalse(r["freigabe"])
        self.assertIsNone(r["empirisch"])
        for monat in r["monate"].values():
            for typ in monat.values():
                for v in typ.values():
                    for id, z in dict(voll=v, **v["bezugsvarianten"]).items():
                        for pfad, x in z["mittel_cent"].items():
                            voll = v["mittel_cent"][pfad]
                            stat = z["bezugsstatistik"][pfad]
                            self.assertAlmostEqual(x["budget"]+stat["nicht_bezogen_cent"], voll["budget"])
                            self.assertAlmostEqual(x["budget"], x["verfuegbar"]-v["warm_cent"])
                            self.assertEqual(x["kindergeld"], voll["kindergeld"])
                            self.assertAlmostEqual(x["verfuegbar"], x["netto"]+x["kindergeld"]
                                                   +sum(x[f] for f in bezug.LEISTUNGEN))
                            self.assertTrue(0 <= stat["unter_bedarf_prozent"] <= 100)
                            self.assertGreaterEqual(stat["luecke_cent"], 0)
                            for f, info in stat["leistungen"].items():
                                self.assertLessEqual(info["bezug_erwartet"], info["berechtigte"])
                                self.assertEqual(info["quote_prozent"] is None, not info["berechtigte"])
                                self.assertTrue(0 <= x[f] <= voll[f])
                                if id == "kein":
                                    self.assertEqual(x[f], 0)
                                elif id == "konstant":
                                    self.assertAlmostEqual(x[f], voll[f]*bezug.QUOTEN[f]/1000)
