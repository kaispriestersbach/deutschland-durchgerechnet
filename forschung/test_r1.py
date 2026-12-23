"""Handrechnungen gegen das R1-Zahlungsjournal. Alle Geldwerte sind Cent."""
import unittest

from programmauftrag.r1 import pruefen as p
from programmauftrag.r1.konten import INLAND, Journal, cent, dienst, teile
from programmauftrag.r1.modell import JAHRE, Lauf, PAKET, Rahmen, WEGE, rechnen, status


class Buchungen(unittest.TestCase):
    def test_rundung_und_restcent(self):
        self.assertEqual((cent(1, 2), cent(-1, 2)), (1, -1))
        self.assertEqual(teile(5, {"C": 1, "B": 1, "A": 1}), {"A": 2, "B": 2, "C": 1})
        self.assertEqual(teile(1, {"A": 1, "B": 2}), {"A": 0, "B": 1})
        with self.assertRaises(ValueError):
            teile(1, {"A": 0})

    def test_einmaligkeit_einheit_und_gegenkonto(self):
        j = Journal(2026, INLAND)
        j.buche(1, "Hilfe", "Bund", "Länder", 100)
        for ziel, betrag in [("Länder", 100), ("Bund", 1), ("X", 0), ("Kassen", -1),
                              ("Kassen", None), ("Kassen", 1.1)]:
            with self.assertRaises(ValueError):
                j.buche(1, "Hilfe", "Bund", ziel, betrag)
        self.assertEqual(j.auszug(INLAND)["Intern"], 100)
        self.assertEqual(j.auszug(INLAND)["Einnahmen"], 0)
        self.assertEqual(j.auszug(["Bund"])["Primärsaldo"], -100)

    def test_tilgung_ungerader_betrag(self):
        plan = list(dienst(2026, 12345, 300, 4))
        self.assertEqual(sum(r["Tilgung"] for r in plan), 12345)
        self.assertEqual(plan[-1]["Rest"], 0)
        self.assertEqual(plan[0]["Zins"], 370)
        with self.assertRaises(ValueError):
            list(dienst(2026, 1, 300, 0))

    def test_auslegung_oder_parameter_fehlt(self):
        for arg in (dict(regeln=("Währungswechsel",)), dict(regeln=("Rente", "Rente")),
                    dict(weg="Automatik"), dict(start=2035), dict(zins=-1),
                    dict(regeln=("Geburt",), start=2027), dict(kreditgrenze=-1)):
            with self.assertRaises(ValueError):
                Lauf(**arg)


class Rechnung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = p.serie()
        cls.r, cls.b, _ = cls.d["Referenz"]
        cls.tab = p.auswerten(cls.d)

    def jahr(self, name, jahr=2026):
        return self.d[name][2].jahre[jahr]

    def test_wiederholbar_und_alle_fragen(self):
        p.kontrollen(self.d)
        self.assertEqual(len(self.d), 40)
        for k, z in self.tab.items():
            self.assertEqual(p.csv_bytes(z), (p.ORT / "ergebnisse" / (k+".csv")).read_bytes())

    def test_vergleichssperren(self):
        with self.assertRaises(ValueError):
            rechnen(Rahmen(True), Lauf(PAKET), self.b)
        with self.assertRaises(ValueError):
            rechnen(self.r, Lauf(PAKET), self.d["Offen"][2])
        with self.assertRaises(ValueError):
            rechnen(self.r, Lauf(PAKET))
        geaendert = Rahmen()
        geaendert.hh["H1"]["Lohn"] = None
        with self.assertRaises(ValueError):
            rechnen(geaendert)

    def test_nullfall_und_verschobener_beginn(self):
        for w in WEGE:
            v = rechnen(self.r, Lauf((), w), self.b)
            for y in JAHRE:
                self.assertEqual(v.jahre[y]["Journal"].zeilen, self.b.jahre[y]["Journal"].zeilen)
        self.assertEqual(self.jahr("Start 2027")["Journal"].zeilen, self.jahr("Referenz")["Journal"].zeilen)
        self.assertEqual(self.jahr("Start 2027", 2027)["Ergebnis"]["Bedarf"], 1332600)

    def test_indexierung_innerhalb_von_paaren(self):
        self.assertEqual(self.r.real(10210, 2026), 10000)
        for name, betrag in [("Offen", 617040), ("Ziel indexiert", 747740),
                             ("Basis indexiert", 530964), ("Beide indexiert", 661664)]:
            _, b, v = self.d[name]
            self.assertEqual(v.jahre[2029]["Ergebnis"]["Netto"]-b.jahre[2029]["Ergebnis"]["Netto"], betrag)

    def test_kassen_und_bestandsfortschreibung(self):
        self.assertEqual(self.jahr("Referenz")["Staat"]["Inland"]["Primärsaldo"], -1520600)
        for _, _, v in self.d.values():
            for y, t in v.jahre.items():
                for k, z in t["Staat"].items():
                    self.assertEqual(z["Kasse_Ende"] - z["Kasse_Anfang"], z["Kassenänderung"])
                    if y > 2026:
                        self.assertEqual(z["Kasse_Anfang"], v.jahre[y-1]["Staat"][k]["Kasse_Ende"])
                self.assertEqual(t["Ergebnis"]["Schuld_Anfang"]+t["Staat"]["Inland"]["Nettokredit"],
                                 t["Ergebnis"]["Schuld_Ende"])

    def test_oeffentlicher_auftrag_nur_einmal(self):
        t = self.jahr("Auftrag")
        self.assertEqual(t["Staat"]["EU"]["Delta"], -100000)
        self.assertEqual(t["Staat"]["Länder"]["Direkt"], -200000)
        self.assertEqual(t["Staat"]["Kommunen"]["Direkt"], -700000)
        self.assertEqual(t["Ergebnis"]["Bedarf"], 900000)
        self.assertEqual(t["Betriebe"]["B2"]["Umsatz"]-self.jahr("Referenz")["Betriebe"]["B2"]["Umsatz"],
                         1000000)
        self.assertEqual(self.jahr("Auftrag", 2027)["Ergebnis"]["Bedarf"], 0)

    def test_verteilung_und_wechselwirkung(self):
        self.assertEqual(self.jahr("Offen")["Ergebnis"]["Bedarf"], 1332600)
        for w, delta in zip(WEGE, [79560, -26571, -409967, 79560]):
            t = self.jahr(w)
            self.assertEqual(t["Haushalte"]["H1"]["Netto"]-2530440, delta)
            self.assertEqual(t["Haushalte"]["H3"]["Vorher"], 2130000)
        h3 = [z for z in self.tab["wechselwirkungen"] if z["Konto"] == "H3"]
        for z in h3:
            self.assertEqual((z["Summe"], z["Gemeinsam"], z["Wechselwirkung"]), (118440, 198000, 79560))
        self.assertEqual(self.jahr("Rentenfolge")["Haushalte"]["H3"]["Netto"], 2144400)

    def test_liquiditaet_trotz_staatsdeckung(self):
        self.assertEqual(status(self.d["Steuer"][2]), ("im Ausschnitt gedeckt", 0, 0))
        self.assertEqual(status(self.d["Kürzung"][2]), ("Liquidität fehlt", 0, 0))
        h7 = self.jahr("Kürzung")["Liquidität"]["H7"]
        self.assertEqual((h7["Fehlbetrag"], h7["Erster_Fehler"]), (276642, 12))
        begrenzt = rechnen(self.r, Lauf(("Geburt", "Auftrag", "Rente"), "Kürzung",
                                      vorbeitraege=2000000), self.b)
        self.assertGreater(begrenzt.jahre[2026]["Ergebnis"]["Lücke"], 0)
        for x in begrenzt.jahre[2026]["Haushalte"].values():
            self.assertLessEqual(x["Zusatzlast"], x["Leistung"])

    def test_kreditgrenze_und_folgelasten(self):
        self.assertEqual(status(self.d["Offen"][2]), ("Deckung offen", 2550840, 0))
        self.assertEqual(status(self.d["Kredit"][2]), ("Deckung offen", 1449541, 1292615))
        z = self.jahr("Kredit begrenzt")["Ergebnis"]
        self.assertEqual((z["Neu"], z["Lücke"]), (500000, 832600))
        self.assertEqual(self.jahr("Kredit", 2029)["Ergebnis"]["Zusatzschuld"], 1226940)
        for n in ("Kredit 1 %", "Kredit", "Kredit 5 %"):
            v = self.d[n][2]
            self.assertEqual(sum(a["Tilgung"] for a in v.plan), 2550840)
            self.assertEqual(max(a["Jahr"] for a in v.plan), 2033)
            self.assertEqual(sum(a["Tilgung"]+a["Zins"] for a in v.plan), sum(status(v)[1:]))

    def test_fehlende_liquiditaet_sperrt_rueckforderung(self):
        t = self.jahr("Kürzung mit Schutz")
        self.assertEqual(t["Ergebnis"]["Lücke"], 276642)
        self.assertEqual(t["Haushalte"]["H7"]["Zusatzlast"], 376060)
        self.assertEqual(t["Liquidität"]["H7"]["Ende"], 0)
        for jahr in JAHRE:
            z = self.jahr("Kürzung mit Schutz", jahr)
            self.assertEqual(z["Ergebnis"]["Lücke"], z["Ergebnis"]["Ausfall"])
            self.assertFalse(any(k["Fehlbetrag"] for k in z["Liquidität"].values()))

    def test_finanzaktiva(self):
        y = self.jahr("Fonds")
        self.assertEqual(y["Staat"]["Inland"]["Primärsaldo"], -1520600)
        self.assertEqual(y["Ergebnis"]["Bedarf"], 600000)
        self.assertEqual(y["Betriebe"]["B2"]["Operativ"], -6800)
        self.assertEqual(self.jahr("Fonds", 2027)["Ergebnis"]["Frei"], 208000)
        last = self.jahr("Fonds", 2029)["Ergebnis"]
        self.assertEqual((last["Forderung"], last["Anteile"]), (0, 200000))

    def test_lohn_und_transferentzug(self):
        for name, netto in [("Lohn", 0), ("Lohn Entzug 90", -72000)]:
            _, b, v = self.d[name]
            h = v.jahre[2026]["Haushalte"]["H1"]
            self.assertEqual(h["Lohn"], 1800000)
            self.assertEqual(h["Netto"] - b.jahre[2026]["Haushalte"]["H1"]["Netto"], netto)
            self.assertEqual(v.jahre[2026]["Ergebnis"]["Betriebssaldo"]
                             - b.jahre[2026]["Ergebnis"]["Betriebssaldo"], -264000)

    def test_ein_anspruch_und_ein_konto(self):
        sofort = self.jahr("Geburt sofort")["Haushalte"]["H2"]
        self.assertEqual((sofort["Erstattung"], sofort["Guthaben"]), (2000000, 0))
        guthaben = self.jahr("Geburt", 2029)["Haushalte"]["H2"]
        self.assertEqual((guthaben["Erstattung"], guthaben["Guthaben"]), (0, 156800))
        self.assertEqual(self.jahr("Geburt")["Staat"]["Kassen"]["Direkt"], 0)

    def test_kapital_und_vermoegen(self):
        self.assertEqual(self.jahr("Kapital")["Haushalte"]["H4"]["Einkommensteuer"], 2989560)
        self.assertEqual(self.jahr("Vermögen")["Haushalte"]["H4"]["Vermögensteuer"], 115000000)
        self.assertEqual(self.jahr("Vermögen gesamt")["Haushalte"]["H4"]["Vermögensteuer"], 240000000)
        self.assertEqual(status(self.d["Vermögen"][2])[0], "Liquidität fehlt")

    def test_energie_ohne_zweite_einnahme(self):
        z = self.jahr("Energie")["Ergebnis"]
        self.assertEqual((z["Bedarf"], z["CO2_Fehlbetrag"]), (9000, 1000))

    def test_kein_wegzug_aus_verfahren(self):
        self.assertEqual(self.jahr("Prüfung", 2028)["Journal"].zeilen,
                         self.jahr("Referenz", 2028)["Journal"].zeilen)
        self.assertEqual(self.jahr("Abreise", 2027)["Haushalte"]["H7"]["Monate"], 6)
        self.assertIsNone(self.jahr("Abreise", 2028)["Liquidität"]["H7"]["Ende"])
        self.assertTrue(all(x["Delta_Netto"] is None for x in self.tab["varianten"]
                            if x["Lauf"] == "Abreise" and x["Jahr"] >= 2027))
        self.assertEqual(self.jahr("Rechtsprüfung")["Ergebnis"]["Rechtsstand"], "Prüfung")

    def test_wohnungen_ohne_preisannahme(self):
        self.assertEqual(self.jahr("Wohnungen")["Ergebnis"]["Wohnungen"], 0)
        self.assertEqual(self.jahr("Konzern")["Ergebnis"]["Wohnungen"], 3001)
        self.assertEqual(status(self.d["Konzern"][2])[0], "Bewertung offen")

    def test_weiterarbeit_und_beitragsgrenze(self):
        self.assertEqual(self.jahr("Weiterarbeit")["Haushalte"]["H5"]["Tarifbasis"], 1921200)
        self.assertEqual(self.jahr("Grenze")["Staat"]["Kassen"]["Direkt"], 720000)
        self.assertEqual(self.jahr("Grenze")["Haushalte"]["H4"]["Beitrag"], 1080000)
        self.assertEqual(self.jahr("Übertrag")["Haushalte"]["H2"]["Freibetrag"], 2469600)

    def test_zustaendigkeit_bei_jobverlust(self):
        t = self.jahr("Versicherung", 2029)
        self.assertEqual(t["Haushalte"]["H6"]["ALG"], 577692)
        self.assertEqual(t["Staat"]["Kassen"]["Direkt"], 577692)
        self.assertEqual(t["Staat"]["Kommunen"]["Direkt"], -577692)
        self.assertEqual(t["Staat"]["Inland"]["Direkt"], 0)
        self.assertEqual(t["Haushalte"]["H6"]["Netto"], 1500000)

    def test_sonderfaelle_und_leerstellen_im_export(self):
        x = {(z["Lauf"], z["Jahr"]): z for z in self.tab["fallvergleich"]}
        self.assertEqual(len(x), 160)
        self.assertEqual(x["Versicherung", 2029]["Kommunen"], -577692)
        self.assertEqual(x["Versicherung", 2029]["Kassen"], 577692)
        self.assertEqual(x["Versicherung", 2029]["H6"], 0)
        self.assertIsNone(x["Abreise", 2027]["H7"])
        self.assertEqual(x["Abreise", 2027]["Monate_H7"], 6)
        self.assertIsNone(x["Konzern", 2026]["Inland"])
        self.assertIsNone(x["Rechtsprüfung", 2026]["H1"])
