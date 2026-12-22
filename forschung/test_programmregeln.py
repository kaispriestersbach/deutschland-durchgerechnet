"""R0 prüft Quellen, Fehlermodi und ausdrücklich synthetische Einzelfälle."""
from copy import deepcopy
import unittest

from programmauftrag.r0 import fallproben as f
from programmauftrag.r0 import pruefen as r


class Regeln(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = r.laden()
        cls.p = cls.d["parameter"]

    def test_quellen_und_matrix(self):
        self.assertEqual(len(r.pruefen(self.d)), 13882)
        self.assertEqual(len(r.matrix(self.d).splitlines()), 246)
        self.assertEqual(r.matrix(self.d), (r.ORT / "matrix.csv").read_text(encoding="utf-8"))

    def test_falsche_seite(self):
        data = deepcopy(self.d)
        data["regeln"]["afd-16.2"]["Textteil"] = "afd-148-014"
        with self.assertRaisesRegex(ValueError, "Textanker"):
            r.pruefen(data)

    def test_seitenwechsel(self):
        self.assertEqual(r.belege(self.d["regeln"]["union-30.2"], self.d["enden"]),
                         ["union-042-025", "union-043-001"])

    def test_kein_anderes_programm_als_bezug(self):
        data = deepcopy(self.d)
        data["regeln"]["afd-93.7"]["Bezug"] = "spd-47.2"
        with self.assertRaisesRegex(ValueError, "Mehrfachnennung"):
            r.pruefen(data)

    def test_keine_parameter_aus_suchvorschlag(self):
        data = deepcopy(self.d)
        data["regeln"]["fdp-z016009.1"]["Ankerstatus"] = "Suchvorschlag"
        with self.assertRaisesRegex(ValueError, "Parameterstatus"):
            r.pruefen(data)

    def test_ohne_einheit(self):
        data = deepcopy(self.d)
        data["parameter"]["fdp-8.1"]["Einheit"] = "?"
        with self.assertRaisesRegex(ValueError, "Einheit"):
            r.pruefen(data)

    def test_keine_null_oder_stille_interpolation(self):
        for i in ("spd-22.1", "linke-9.3"):
            with self.assertRaises(ValueError):
                f.wert(self.p, i)

    def test_geburt(self):
        self.assertEqual(f.geburt(self.p, 19999), (0, 20000))
        self.assertEqual(f.geburt(self.p, 20000), (20000, 0))

    def test_status_ist_keine_ausreise(self):
        kohorte = {"Verfahren", "Vollzug blockiert", "freiwillig", "vollzogen"}
        self.assertEqual(f.wohnbestand(kohorte, {"freiwillig"}, {"vollzogen"}),
                         {"Verfahren", "Vollzug blockiert"})
        with self.assertRaises(ValueError):
            f.wohnbestand(kohorte, {"vollzogen"}, {"vollzogen"})

    def test_rentenstufen(self):
        self.assertEqual([f.mindestrente(self.p, j, 900, reihenfolge="Zuschlag zuerst")
                          for j in (14, 15, 29, 30, 39, 40)], [1020, 1200, 1200, 1300, 1300, 1500])
        self.assertEqual(f.mindestrente(self.p, 40, 900, reihenfolge="Untergrenze zuerst"), 1620)
        with self.assertRaises(ValueError):
            f.mindestrente(self.p, 40, 900, reihenfolge=None)

    def test_tarifvarianten(self):
        for betrag, gesamt, stufen in ((24_999_999, 0, 0), (25_000_000, 250000, 0),
                                       (100_000_000, 2000000, 750000),
                                       (120_000_000, 2400000, 1150000),
                                       (1_000_000_000, 30000000, 18750000)):
            self.assertEqual(f.vermoegen(self.p, betrag, variante="Gesamtwert"), gesamt)
            self.assertEqual(f.vermoegen(self.p, betrag, variante="Stufen"), stufen)

    def test_land_und_freibetrag(self):
        self.assertEqual(f.erwerbsbasis(self.p, 800000, 2, 1, land_aktiv=True), (150000, 200000))
        self.assertEqual(f.erwerbsbasis(self.p, 800000, 2, 1, land_aktiv=False), (800000, 200000))
        self.assertEqual(f.erwerbsbasis(self.p, 400000, 2, 1, land_aktiv=True), (0, 0))
        with self.assertRaises(ValueError):
            f.erwerbsbasis(self.p, 800000, 2, 1, land_aktiv=None)

    def test_nur_maschinen_und_gebaeude(self):
        self.assertEqual(f.investition(self.p, 20000, 80000),
                         {"gruene-5.1": 2000, "spd-6.1": 2000})

    def test_sportverein(self):
        self.assertEqual(f.kind_im_verein(self.p, 80, erstes_jahr=True), {"bsw": 0, "linke": 0})
        self.assertEqual(f.kind_im_verein(self.p, 180, erstes_jahr=True), {"bsw": 30, "linke": 0})
        self.assertEqual(f.kind_im_verein(self.p, 180, erstes_jahr=False), {"bsw": 180, "linke": 0})

    def test_elterngeld(self):
        data = deepcopy(self.d)
        data["parameter"]["spd-31.2"]["Wert"] = "36"
        with self.assertRaisesRegex(ValueError, "Elterngeld"):
            r.pruefen(data)

    def test_jedes_feld_mit_offener_annahme(self):
        self.assertEqual({self.d["regeln"][i]["Feld"] for i in self.p}, set(self.d["felder"]))
        for p in self.p.values():
            self.assertTrue(p["Offene_Annahme"].strip() not in ("?", ""))

    def test_sprachtest_ist_keine_platzzuweisung(self):
        for alter, bedarf, beitrag, soll in [
            (2, None, None, (False, 0, 0)),
            (3, False, None, (True, 0, 0)),
            (3, True, None, (True, 1, 0)),
            (3, True, 0, (True, 0, 0)),
            (3, True, 120, (True, 0, 120)),
        ]:
            self.assertEqual(f.sprachfoerderung(self.p, alter, foerderbedarf=bedarf,
                                                bisheriger_beitrag=beitrag), soll)
        with self.assertRaisesRegex(ValueError, "Testergebnis offen"):
            f.sprachfoerderung(self.p, 3, foerderbedarf=None, bisheriger_beitrag=120)

    def test_gleiche_quote_nur_einmal_zaehlen(self):
        eintrag = self.d["regeln"]["linke-75.2"]
        self.assertEqual(eintrag["Bezug"], "linke-z054021.1")
        self.assertIn(eintrag["Bezug"], self.p)
        self.assertNotIn(eintrag["ID"], self.p)

    def test_pruefauftrag_ist_keine_beschlossene_aenderung(self):
        for i in ("fdp-12.3", "fdp-12.4", "gruene-72.1"):
            self.assertEqual(self.d["regeln"][i]["Art"], "Prüfung")
            self.assertEqual(self.p[i]["Operator"], "Option prüfen")
            self.assertEqual(self.p[i]["Wert"], "?")
        self.assertEqual(self.d["regeln"]["gruene-z119009.1"]["Art"], "Maßnahme")
        self.assertEqual(self.p["gruene-72.1"]["Paket"], self.p["gruene-z119009.1"]["Paket"])

    def test_jede_position_hat_genau_ein_profil(self):
        self.assertEqual(set(self.p), {i for i, x in self.d["regeln"].items() if x["Art"] in r.POSITIONEN})
        data = dict(self.d, parameter=self.p.copy())
        del data["parameter"]["fdp-z016009.1"]
        with self.assertRaisesRegex(ValueError, "Profil fehlt"):
            r.pruefen(data)

    def test_kontext_und_belege_bilden_partition(self):
        data = dict(self.d, kontext=self.d["kontext"].copy())
        zeile = data["kontext"].pop("afd-024-009")
        with self.assertRaisesRegex(ValueError, "Kontext fehlt"):
            r.pruefen(data)
        data["kontext"]["afd-024-009"] = zeile
        data["kontext"]["union-009-003"] = dict(zeile, Textteil="union-009-003")
        with self.assertRaisesRegex(ValueError, "überschneidet"):
            r.pruefen(data)

    def test_getrennte_satzteile_ohne_fremden_zwischenraum(self):
        for i, soll in [
            ("linke-z018002.1", ["linke-018-002", "linke-018-026"]),
            ("spd-z034003.2", ["spd-034-003", "spd-033-038"]),
        ]:
            self.assertEqual(r.belege(self.d["regeln"][i], self.d["enden"], self.d["zusatz"]), soll)

    def test_kurzfassung_mit_eigenen_eingriffen(self):
        for kurz, lang, seite in [("union-z009009.1", "union-45.1", "65"),
                                  ("union-z009003.1", "union-43.2", "64")]:
            self.assertEqual(self.d["regeln"][kurz]["PDF"], "9")
            self.assertEqual(self.d["regeln"][lang]["PDF"], seite)
            self.assertNotEqual(self.p[kurz]["Bezugsgröße"], self.p[lang]["Bezugsgröße"])

    def test_keine_verweiskette(self):
        data = deepcopy(self.d)
        data["regeln"]["afd-93.7"]["Bezug"] = "afd-93.6"
        with self.assertRaisesRegex(ValueError, "Mehrfachnennung"):
            r.pruefen(data)

    def test_kein_zahlenwert_aus_einem_modellvorschlag(self):
        data = deepcopy(self.d)
        data["parameter"]["fdp-z016009.1"]["Wert"] = "1000"
        with self.assertRaisesRegex(ValueError, "Unbelegter Modellwert"):
            r.pruefen(data)

    def test_bedingungen_digitaler_euro_sind_keine_einfuehrung(self):
        gruppe = [i for i, q in self.p.items()
                  if i.startswith("union-") and q["Paket"] == "Digitaler Euro"]
        self.assertEqual(len(gruppe), 5)
        self.assertEqual({self.d["regeln"][i]["Art"] for i in gruppe}, {"Prüfung"})
        self.assertEqual([i for i in gruppe if self.p[i]["Wert"] != "?"], ["union-z079013.4"])
        self.assertEqual(f.wert(self.p, "union-z079013.4"), 0)
        self.assertEqual(self.d["regeln"]["union-z079012.1"]["Bezug"], "union-56.3")

    def test_foerderdauer_und_hoehe_getrennt(self):
        dauer, hoehe = self.p["gruene-29.2"], self.p["gruene-29.4"]
        self.assertEqual(dauer["Paket"], hoehe["Paket"])
        self.assertEqual((dauer["Einheit"], hoehe["Einheit"]), ("Jahre", "EUR"))
        self.assertEqual((dauer["Wert"], hoehe["Wert"]), ("?", "?"))

    def test_kurzstrecken_grenzwerte_und_oder(self):
        for km, stunden, gilt in [(499, 5, True), (500, 4, True), (499, 4, True), (500, 5, False)]:
            self.assertIs(f.kurzstrecke(self.p, km, stunden), gilt)

    def test_sportbudget_ist_keine_jahresrate(self):
        self.assertEqual(f.sportbudget(self.p, [1, 2, 1, 0]), [250000000, 500000000, 250000000, 0])
        self.assertEqual(self.p["union-z061005.1"]["Zeit"], "täglich")
        self.assertEqual(self.d["regeln"]["union-z061005.1"]["Art"], "Ziel")
        with self.assertRaises(ValueError):
            f.sportbudget(self.p, [0, 0])

    def test_garantierente_nur_wartezeit(self):
        self.assertFalse(f.wartezeit_erfuellt(self.p, 359))
        self.assertTrue(f.wartezeit_erfuellt(self.p, 360))

    def test_kindergeld_anrechnung(self):
        self.assertEqual(f.unterhaltsvorschuss(self.p, 350, 250), 225)
        self.assertEqual(f.unterhaltsvorschuss(self.p, 100, 250), 0)
        self.assertEqual(self.p["linke-25.6"]["Wert"], "?")

    def test_obergrenze_ist_kein_preis(self):
        self.assertEqual(f.co2_preis(self.p, 2025), 55)
        self.assertEqual(f.co2_preis(self.p, 2026, angenommen=60), 60)
        self.assertEqual(f.co2_preis(self.p, 2026, angenommen=65), 65)
        for jahr, annahme in [(2026, None), (2026, 66), (2027, 65)]:
            with self.assertRaises(ValueError):
                f.co2_preis(self.p, jahr, angenommen=annahme)
