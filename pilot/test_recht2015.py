"""Rechtsstände 2015/16. Amtliche Anker und isolierte Grenzfälle."""
from dataclasses import replace
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import abgaben as a, gruppen, recht, transfers as t
from pilot.pruefungen.lohn2015.ruecktest.simulation.haushalte import TYPEN


class Abgaben(TestCase):
    def test_bmf_prueftabellen_15000_und_30000(self):
        for jahr, alt, klein, gross in [
                (2015, True, (501, 259), (3888, 3534)),
                (2015, False, (480, 140), (3866, 3342)),
                (2016, False, (433, 103), (3758, 3238))]:
            for brutto, soll in [(1500000, klein), (3000000, gross)]:
                for klasse in (1, 2, 4):
                    self.assertEqual(a.jahresabzug(jahr, brutto, klasse, klasse == 2, alt=alt)[0],
                                     100*soll[int(klasse == 2)])
        self.assertEqual(a.jahresabzug(2016, 500000, 6, False), (57400, 0))

    def test_tarif_zve_und_splitting(self):
        for jahr, frei, soll in [(2015, 8472, [237, 1321, 5536, 16938, 119216]),
                                  (2016, 8652, [206, 1275, 5468, 16805, 118972])]:
            self.assertEqual(a.einkommensteuer(jahr, frei*100), 0)
            for x, betrag in zip((10000, 15000, 30000, 60000, 300000), soll):
                self.assertEqual(a.einkommensteuer(jahr, x*100+99), betrag*100)
                self.assertEqual(a.einkommensteuer(jahr, 2*x*100+199, splitting=True), betrag*200)

    def test_dezemberkorrektur_und_soli(self):
        self.assertEqual(a.lohnsteuer(2015, 11, 125000, 1, False), (4175, 0))
        self.assertEqual(a.lohnsteuer(2015, 12, 125000, 1, False), (2075, 0))
        self.assertEqual(a.lohnsteuer(2015, 12, 125000, 2, True), (0, 0))
        self.assertEqual(a.lohnsteuer(2016, 1, 125000, 1, False), (3608, 0))
        self.assertEqual(a.lohnsteuer(2016, 1, 250000, 1, False), (31316, 1722))
        self.assertLess(a.lohnsteuer(2016, 1, 250000, 4, True)[1], 1722)

    def test_drv_beispiel_8_und_16(self):
        self.assertEqual(a.grundlage(2015, 55000), 46849)
        self.assertEqual(a.sozial(2015, 55000, False, zusatz=80), (3200, 571, 3617, 581))
        self.assertEqual(a.grundlage(2015, 72000, teil=35000), 33283)
        self.assertEqual(a.grundlage(2015, 72000, teil=37000), 35185)
        self.assertEqual(a.grundlage(2016, 55000), 46721)

    def test_minijob_grenzen_und_beitragsdeckel(self):
        self.assertEqual(a.sozial(2015, 45000, False), (0, 0, 1665, 0))
        self.assertEqual(a.sozial(2015, 10000, True).rv, 1773)
        self.assertEqual(a.sozial(2015, 10000, True, hauptjob=True).rv, 370)
        self.assertEqual(sum(a.sozial(2015, 45000, True, befreit=True)), 0)
        self.assertGreater(a.sozial(2015, 45001, False).kv, 0)
        for jahr, (kv, rv) in a.GRENZEN.items():
            self.assertEqual(a.grundlage(jahr, 85000), 85000)
            self.assertEqual(a.sozial(jahr, rv, True), a.sozial(jahr, 900000, True))
            self.assertEqual(a.sozial(jahr, kv, True).kv, a.sozial(jahr, rv, True).kv)

    def test_unbekannte_merkmale(self):
        for jahr, betrag in [(2014, 100), (2017, 100), (2016, None), (2016, -1), (2015, True)]:
            with self.assertRaises(ValueError):
                a.einkommensteuer(jahr, betrag)
        for args in [(2016, 13, 125000, 1, False), (2015, 1, 125000, 3, True),
                     (2015, 1, 45001, 6, True)]:
            with self.assertRaises(ValueError):
                a.lohnsteuer(*args)


class Leistungen(TestCase):
    def test_wohngeld_verwaltungsvorschrift_und_rundung(self):
        self.assertEqual(t.wohngeld(2016, 2, 3, 39487, 83739), 17500)
        self.assertEqual(t.wohngeld(2015, 2, 3, 39487, 83739), 12200)
        self.assertEqual(t.wohngeld(2015, 2, 3, 39001, 83001),
                         t.wohngeld(2015, 2, 3, 40000, 84000))
        self.assertEqual(t.wohngeld(2016, 2, 3, 47300, 67900),
                         t.wohngeld(2016, 2, 3, 90000, 0))
        self.assertEqual(t.wohngeld(2016, 1, 3, 39000, 300000), 0)
        with self.assertRaises(ValueError):
            t.wohngeld(2016, 2, 7, 30000, 83739)

    def test_kindergeld_nachzahlung(self):
        self.assertEqual(t.kindergeld(2015, 1), (18800, 18400, 18400))
        self.assertEqual(t.kindergeld(2015, 9), (18800, 18800, 18400))
        self.assertEqual(t.kindergeld(2015, 10), (18800, 22000, 18400))
        self.assertEqual(sum(t.kindergeld(2015, m)[1] for m in range(1, 13)), 12*18800)
        self.assertEqual(t.kindergeld(2016, 1), (19000,)*3)

    def test_sgb_ii_freibetraege(self):
        self.assertEqual([t.freibetrag(x, True) for x in
                          (0, 5000, 10000, 45000, 100000, 120000, 170000)],
                         [0, 5000, 10000, 17000, 28000, 30000, 33000])
        self.assertEqual(t.freibetrag(170000, False), 30000)
        self.assertEqual(t.freibetrag(40000, True, 16000), 16000)
        self.assertEqual(t.freibetrag(40001, True, 16000), 22000)

    def test_kiz_stufen_und_hoechsteinkommen(self):
        def kiz(m, b, netto):
            return t.kinderzuschlag(2016, m, True, b, netto, 72800, 100000)
        self.assertEqual(kiz(1, 89999, 60000), 0)
        self.assertEqual(kiz(1, 90000, 60000), 14000)
        self.assertEqual(kiz(7, 90000, 60000), 16000)
        self.assertEqual(kiz(1, 210000, 156959), 14000)
        self.assertEqual(kiz(1, 210000, 156960), 13500)
        self.assertEqual(kiz(1, 230000, 169961), 0)

    def test_zwei_minijobs_und_nebenjob(self):
        def ab(*jobs):
            return t.person(2015, 1, jobs, 1, False)
        self.assertEqual(ab(33000, 12000).netto, 45000)
        self.assertGreater(ab(33001, 12000).steuer, 0)
        self.assertGreater(ab(33001, 12000).beitraege, 0)
        self.assertEqual(ab(60000, 12000).netto, ab(60000).netto+12000)
        self.assertEqual(ab(60000, 12000).anrechenbar, ab(60000, 12000).netto-22400)
        with self.assertRaises(t.Offen):
            ab(60000, 70000)
        with self.assertRaises(ValueError):
            t.person(2016, 1, None, 1, False)

    def test_bedarf_und_konkurrenz(self):
        h = replace(TYPEN["ein_elternteil"], warm_cent=55000)
        alt = t.haushalt(2015, 1, (160000,), h, 42000, 3)
        neu = t.haushalt(2016, 1, (160000,), h, 42000, 3)
        self.assertEqual((alt.bedarf, alt.wohngeld, alt.kinderzuschlag, alt.alg2),
                         (132664, 0, 0, 28532))
        self.assertEqual((neu.bedarf, neu.wohngeld, neu.kinderzuschlag, neu.alg2),
                         (133644, 14100, 14000, 0))
        self.assertEqual(t.haushalt(2016, 1, (), h, 42000, 3).budget, 78644)
        self.assertEqual(t.haushalt(2016, 1, (), TYPEN["allein"], 45000, 3).budget, 40400)


class Kopplung(TestCase):
    def test_alle_ausgangsprofile(self):
        g = gruppen.gruppenversuch(17, 2, 2, mit_recht=True)
        r = g.pop("recht")
        self.assertEqual(g, gruppen.gruppenversuch(17, 2, 2))
        self.assertIsNone(r["empirisch"])
        self.assertFalse(r["freigabe"])
        for monat, gruppenwerte in r["monate"].items():
            for typ, varianten in gruppenwerte.items():
                for v in varianten.values():
                    self.assertEqual((v["paare"], v["ausgeschlossen"]), (192, 0))
                    for k, x in v["mittel_cent"].items():
                        self.assertAlmostEqual(x["verfuegbar"], x["netto"]+x["kindergeld"]
                                               +x["alg2"]+x["kinderzuschlag"]+x["wohngeld"])
                        self.assertAlmostEqual(x["budget"], x["verfuegbar"]-v["warm_cent"])
                        if monat == "2016-01" and k != "ohne":
                            self.assertAlmostEqual(x["brutto"]-v["mittel_cent"]["ohne"]["brutto"],
                                g["gruppen"]["alle_0"]["pfade"][k]["brutto_cent"]["mittel"])

    def test_keine_null_im_ausfall(self):
        row = {m: {"ohne": (), "test": (50000, 80000)} for m in recht.STICHTAGE}
        r = recht.auswerten([[row], [row]], ["test"], 1)
        v = r["monate"]["2015-01"]["allein"]["basis"]
        self.assertEqual(v["ausgeschlossen"], 2)
        self.assertIsNone(v["gesamtwirkung_cent"])
        self.assertIsNone(v["mittel_cent"])
        with self.assertRaises(ValueError):
            recht.auswerten([[], [row]], ["test"], 1)
