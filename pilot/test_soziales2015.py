"""Direkt berechenbare soziale Größen und Grenzen des synthetischen Versuchs."""
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import gruppen, soziales as s, transfers


class Handproben(TestCase):
    def test_budget_kosten_und_zeit_getrennt(self):
        def fall(v):
            return s.ziel("ein_elternteil", (160000,), 100, v)
        # 1.202,95 € netto, 190 € KG, 141 € WG, 140 € KiZ bei 550 € warm.
        self.assertEqual(fall("guenstig").budget_cent, 112395)
        self.assertEqual(fall("kein_bezug").budget_cent, 120295+19000-75000)
        a = fall("basis")
        self.assertEqual(a.budget_cent-fall("stunden").budget_cent, 5200+25425)
        self.assertEqual(a.budget_cent-fall("pauschale").budget_cent, 5200+24000)
        self.assertEqual(a[1:], fall("pauschale")[1:])
        self.assertEqual(a.arbeit_min+a.weg_min+a.sorge_min+a.rest_min, 31*13*60)
        self.assertEqual(a.sorge_min+a.extern_min, 240*60)

    def test_ausstieg_wiedereintritt_und_monatsgrenzen(self):
        job = (100000,)
        loehne = [(), (), job, (), job] + [job]*7 + [()]
        konten = [s.abrechnung("allein", m, x) for m, x in zip(s.MONATE, loehne)]
        a = s.sicherheit(loehne, konten)
        self.assertEqual(a[:5], (4, 2, 2, 2, 100000))
        self.assertEqual(a.monate_unter_bedarf, 0)
        self.assertGreaterEqual(a.monate_unter_bedarf_ohne_bezug, 4)
        self.assertEqual(a.tiefstes_budget_cent, 39900)
        self.assertEqual(s.einbruch([0, 20, 30, 21, 17]), 9)
        self.assertEqual(s.einbruch([0, 0, 10]), 0)

    def test_ausfall_ist_keine_null(self):
        with self.assertRaises(ValueError):
            s.sicherheit([()]*12, [None]*12)
        with self.assertRaises(ValueError):
            s.sicherheit([None]*13, [None]*13)
        with self.assertRaises(transfers.Offen):
            s.ziel("allein", (50000, 70000), 120, "basis")
        with self.assertRaises(ValueError):
            s.ziel("allein", (), 0, "ungeregelt")

    def test_paarung_und_fehler_ueber_laeufe(self):
        a = s.Ziel(100, 0, 0, 0, 0, 30)
        b = a._replace(budget_cent=-1, rest_min=60)
        t = s.gemeinsam([(a, b), (a, a), (b, a)])
        self.assertEqual(t["weniger"]["mehr"], 1)
        self.assertEqual(t["gleich"]["gleich"], 1)
        self.assertEqual(t["mehr"]["weniger"], 1)
        z = s.statistik([1]*4, [1, 3, 5, 7], 2)
        self.assertEqual(z["delta"], 3)
        self.assertAlmostEqual(z["mcse"], 2)
        self.assertEqual(z["dezile_delta"][4], 2)
        with self.assertRaises(ValueError):
            s.statistik([1, 2], [1], 2)


class Panel(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bericht = s.versuch(17, 2, 2)

    def test_grenzen_und_wiederholung(self):
        r = self.bericht
        self.assertEqual(r, s.versuch(17, 2, 2))
        self.assertEqual((r["profile"], r["n"]), (96, 192))
        self.assertFalse(r["freigabe"])
        for feld in ("empirisch", "lebenszufriedenheit", "armutsrisiko", "tagebuch"):
            self.assertIsNone(r[feld])

    def test_identische_referenz_zum_rechtsmodul(self):
        ref = gruppen.gruppenversuch(17, 2, 2, mit_recht=True)["recht"]["monate"]["2016-01"]
        for typ, pfade in self.bericht["haushalte"].items():
            for pfad, bericht in pfade.items():
                for v in ("basis", "guenstig", "kein_bezug"):
                    r = ref[typ]["basis" if v == "kein_bezug" else v]
                    if v == "kein_bezug":
                        r = r["bezugsvarianten"]["kein"]
                    d = bericht["varianten"][v]["budget_cent"]
                    self.assertAlmostEqual(d["delta"], r["budget_delta_cent"][pfad]["mittel"])
                    self.assertAlmostEqual(d["mcse"], r["budget_delta_cent"][pfad]["mcse"])

    def test_vollstaendige_aufteilung(self):
        n = self.bericht["n"]
        for pfade in self.bericht["haushalte"].values():
            for k, bericht in pfade.items():
                gruppenwerte = bericht["ausgangsgruppen"].values()
                self.assertEqual(sum(g["n"] for g in gruppenwerte), n)
                for v in bericht["varianten"].values():
                    matrix = v["budget_nach_restzeit"]
                    self.assertEqual(sum(sum(row.values()) for row in matrix.values()), n)
                    for i in s.RICHTUNG:
                        self.assertEqual(sum(matrix[i].values()), v["budget_cent"]["anzahl"][i])
                for i in s.RICHTUNG:
                    for j in s.RICHTUNG:
                        z = bericht["varianten"]["basis"]["budget_nach_restzeit"]
                        self.assertEqual(sum(m[i][j] for m in bericht["basis_nach_jobstatus"].values()),
                                         z[i][j])
                        self.assertEqual(sum(g["budget_nach_restzeit"][i][j] for g in gruppenwerte),
                                         z[i][j])
                if k == "anhebung":
                    for f in ("arbeit_min", "weg_min", "sorge_min", "rest_min"):
                        self.assertEqual(bericht["ziel"][f]["anzahl"]["gleich"], n)
