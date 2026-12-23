"""Interne Prüfung des statischen Vergleichs. Geldbeträge in den Regeln in Cent."""
from dataclasses import replace
import unittest
from unittest.mock import patch

from forschung.simulation.steuer.bestand import FAMILIEN, MENSCHEN, bestand, lesen
from forschung.simulation.steuer.diagnosen import erwartung
from forschung.simulation.steuer.regeln import (
    BLOECKE, IFO, PROGRAMM, Fall, Paket, Person, Haushalt, auszahlen, frei, rechnen,
    sozial, tarif, unterhalt, veranlagen, wohngeld, wohngeld_sechs, zuschlag,
)
from forschung.simulation.steuer.vergleich import (
    ALLE, DEZILE, NULL, PARTEIEN, TYPEN, lauf, raenge, referenzzeilen, vergleich,
)


class Regeln2025(unittest.TestCase):
    def test_tarifstufen_und_abrundung(self):
        for x, steuer in [(12096, 0), (17443, 1015), (30000, 4303), (68480, 17849),
                          (100000, 31088), (300000, 115753)]:
            self.assertEqual(tarif(x*100+99, "", IFO), steuer*100)
        self.assertEqual(tarif(1680000, "linke", PROGRAMM), 0)
        self.assertLess(tarif(8000000, "linke", PROGRAMM), tarif(8000000, "linke", IFO))
        self.assertEqual(tarif(120000000, "linke", PROGRAMM)
                         -tarif(100000000, "linke", PROGRAMM), 15000000)

    def test_beitrag_und_uebergang(self):
        self.assertEqual(sozial(Person(lohn=4800000), 1, "", ""), (1005600, 928800, 1005600, 0))
        mini = Person(lohn=667200)
        self.assertEqual(sozial(mini, 1, "", ""), (0, 0, 186816, 667200))
        self.assertGreater(sozial(mini, 1, "linke", "linke")[0], 0)
        midi = Person(lohn=720000)
        self.assertTrue(0 < sozial(midi, 1, "", "")[0] < 720000*.2095)
        self.assertEqual(sozial(midi, 1, "", "spd")[0], 0)
        oben = Person(lohn=2400000)
        self.assertEqual(sozial(oben, 1, "", "")[0], 502800)
        self.assertEqual(sozial(replace(oben, lohn=2399999), 1, "", "")[0], 502800)

    def test_ehegatten_und_betreuung(self):
        a, b = Person(lohn=8200000), Person(lohn=1000000)
        ehe = Fall((a, b), (4, 8), True, betreuung=800000)
        konto, _ = veranlagen(ehe, NULL)
        self.assertEqual(konto["kg"], 2*12*25500)
        self.assertGreater(konto["est"], veranlagen(replace(ehe, ehe=False), NULL)[0]["est"])
        self.assertEqual(konto, veranlagen(replace(ehe, erw=(b, a), betreuung=600000), NULL)[0])
        self.assertLessEqual(veranlagen(ehe, Paket("union"))[0]["gutschrift"], 360000)
        self.assertEqual(veranlagen(Fall((Person(),), (3,)), Paket("spd"))[0]["gutschrift"], 0)

    def test_kapital_und_kinder_bei_getrennten_eltern(self):
        klein = Fall((Person(kapital=210000),))
        gross = Fall((Person(lohn=15000000, kapital=210000),))
        self.assertEqual(veranlagen(klein, NULL)[0]["abgeltung"], 0)
        self.assertEqual(veranlagen(gross, NULL)[0]["abgeltung"], -27500)
        self.assertEqual(veranlagen(gross, Paket("spd"))[0]["abgeltung"], 0)
        ein = replace(gross, alter=(8,))
        self.assertEqual(veranlagen(ein, NULL)[0]["kg"], 306000)
        self.assertEqual(unterhalt(replace(ein, vorschuss=True), NULL, 306000), (29900,))

    def test_bedarf_freibetrag_und_kiz(self):
        self.assertEqual(frei(80000, 0), 26800)
        h = Haushalt(1, (4,), 55000)
        self.assertEqual(zuschlag(h, 60000, 0, 0, 29700, (30000,)), 16200)
        self.assertEqual(zuschlag(h, 59999, 0, 0, 29700), 0)
        f = Fall((Person(),))
        self.assertEqual(rechnen(f, NULL)[1], (12*(56300+55000), 0, 0, 0))
        # Einmal angerechnetes Kindergeld und Sofortzuschlag.
        f = replace(f, alter=(4,))
        self.assertEqual(rechnen(f, NULL)[1][0], 12*(56300+20268+35700+55000-25500+2500))
        self.assertEqual(rechnen(f, Paket("linke", PROGRAMM))[1][0]
                         -rechnen(f, Paket("linke", IFO))[1][0], 12*35000)

    def test_wohngeld_neun_ministeriumsbeispiele(self):
        beispiele = lesen("simulation/steuer/wohngeld.csv")
        self.assertEqual(len(beispiele), 9)
        for z in beispiele:
            n, stufe, kalt, y, wg = (int(z[k]) for k in ("Personen", "Stufe", "Kalt", "Y", "Wohngeld"))
            betrag = (wohngeld_sechs(kalt*100, y, stufe, "") if n == 6 else
                      wohngeld(n, kalt*100, y, IFO, stufe=stufe))
            self.assertEqual(betrag, wg*100, z["Fall"])

    def test_vorrang_karenz_und_funk(self):
        f = Fall((Person(rente=960000),), warm=49000)
        self.assertEqual(rechnen(f, NULL)[1][0], 0)
        self.assertTrue(all(rechnen(f, Paket("afd", IFO))[1][1:3]))
        self.assertFalse(all(rechnen(f, Paket("afd", PROGRAMM))[1][1:3]))
        f = Fall((Person(),), geld=1600000)
        self.assertGreater(rechnen(f, Paket("union", IFO))[1][0], 0)
        self.assertEqual(rechnen(f, Paket("union", PROGRAMM))[1][0], 0)
        self.assertEqual(auszahlen(f, NULL, rechnen(f, NULL), (True,)*4)[0][-1], 0)
        self.assertEqual(auszahlen(f, NULL, rechnen(f, NULL), (False,)*4)[0][-1], -22032)

    def test_kapitalbeitraege_deckel_und_freibetragsuebertrag(self):
        m = Paket("gruene", PROGRAMM)
        alternative = replace(m, kapital_sv_frei=100000)
        for lohn, kapital, differenz in ((3200000, 100000, 0), (3200000, 200000, 10950),
                                          (6615000, 200000, 0)):
            f = Fall((Person(lohn=lohn, kapital=kapital),))
            self.assertEqual(veranlagen(f, m)[0]["sv"]-veranlagen(f, alternative)[0]["sv"],
                             differenz)
        f = Fall((Person(lohn=8700000, kapital=750000), Person(kapital=300000)), ehe=True)
        for option in (replace(m, neue_ehen=True), Paket("linke", PROGRAMM)):
            self.assertEqual(veranlagen(f, option), veranlagen(replace(f, erw=f.erw[::-1]), option))

    def test_einkommensgrenze_und_alternative_gewichtung(self):
        rows = lesen("simulation/steuer/ergebnisse/gewichtung.csv")
        self.assertEqual(len(rows), len(PARTEIEN)*3)
        for p in PARTEIEN:
            self.assertEqual({r["variante"] for r in rows if r["partei"] == p},
                             {"ohne_silc", "standard", "tiefe"})
        sozial = lesen("simulation/steuer/ergebnisse/sozial.csv")
        self.assertEqual(len(sozial), 8)
        self.assertEqual(sozial[0]["arm"], sozial[0]["arm_fix"])
        self.assertLess(abs(float(sozial[0]["schwelle_monat"])-17334/12), 2)
        for r in sozial:
            self.assertTrue(0 < float(r["gini"]) < 1)
            for k in ("arm", "arm_fix", "kinder"):
                self.assertTrue(0 <= float(r[k]) <= 100)

    def test_alle_bloecke_aus_und_ungueltige_faelle(self):
        f = Fall((Person(lohn=690000), Person(gewinn=3100000)), (3, 5), True)
        for p in PARTEIEN:
            self.assertEqual(rechnen(f, Paket(p, PROGRAMM, ())), rechnen(f, NULL))
            self.assertEqual(erwartung(f, Paket(p, PROGRAMM, ())), erwartung(f, NULL))
        for konstruktor in (lambda: Fall((), ()), lambda: Fall((Person(),), (19,)),
                            lambda: Paket("xyz"), lambda: Paket(aktiv=(*BLOECKE, "?")),
                            lambda: Person(gewinn=1, lohn=2)):
            with self.assertRaises(ValueError):
                konstruktor()


class BestandUndAbgleich(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.daten = bestand()
        cls.zeilen = list(raenge(list(referenzzeilen(cls.daten))))

    def test_bevoelkerung_und_dezile(self):
        for gruppe, ziel in FAMILIEN.items():
            self.assertAlmostEqual(sum(h.w for h in self.daten if h.gruppe == gruppe), ziel)
        self.assertEqual({z.h.id for z in self.zeilen}, {h.id for h in self.daten})
        for d in DEZILE:
            self.assertAlmostEqual(sum(z.w*(len(z.h.fall.erw)+len(z.h.fall.alter))
                                       for z in self.zeilen if z.dezil == d), MENSCHEN/10)
        self.assertTrue(any(z.h.spitze and z.dezil == "D10" for z in self.zeilen))

    def test_nullfall_auch_bei_antragsgrenzen(self):
        for r in lauf(self.zeilen, NULL):
            self.assertTrue(all(v == 0 for v in r.values()))

    def test_andere_ifo_werte_verschieben_nur_den_vergleich(self):
        def aendern(datei):
            daten = lesen(datei)
            for r in daten:
                if "statisch" in r:
                    r["statisch"] = str(100+int(r["statisch"]))
                    r["angepasst"] = "-999999"
                if "Staat_fix" in r:
                    r["Staat_fix"] = "500"
            return daten
        with patch("forschung.simulation.steuer.vergleich.lesen", side_effect=aendern):
            gruppen, zerlegung, budget, einzel = vergleich(self.daten)
        for r, alt in zip(gruppen, lesen("simulation/steuer/ergebnisse/vergleich.csv")):
            self.assertEqual((r["partei"], r["gruppe"]), (alt["partei"], alt["gruppe"]))
            for feld in ("saldo", "nachbau", "netto"):
                self.assertAlmostEqual(r[feld], float(alt[feld]), delta=.000002)
            self.assertAlmostEqual(r["unterschied"], float(alt["unterschied"])-100, delta=.000002)
        self.assertEqual(len(gruppen), len(PARTEIEN)*len(ALLE))
        self.assertEqual(len(zerlegung), len(PARTEIEN)*(len(TYPEN)+1))
        self.assertEqual(len(einzel), len(self.zeilen)*len(PARTEIEN))
        for r, alt in zip(budget, lesen("simulation/steuer/ergebnisse/staat.csv")):
            self.assertAlmostEqual(r["staat"], float(alt["staat"]), delta=.000002)
            self.assertAlmostEqual(r["differenz"], r["staat"]-500)
            self.assertAlmostEqual(r["staat"]+r["arbeitgeber"]+r["haushalte"], 0)

    def test_jahreslauf_ohne_importierte_steuerbetraege(self):
        tab = {r["partei"]: r for r in lesen("simulation/steuer/ergebnisse/vergleich.csv")
               if r["gruppe"] == "Gesamt"}
        folge = lesen("simulation/steuer/ergebnisse/folge.csv")
        self.assertEqual(len(folge), 7*4*4)
        for r in folge:
            self.assertEqual(r["steuer"], tab[r["partei"]]["saldo"])
            self.assertAlmostEqual(float(r["vor"])-float(r["umlage"]), float(r["nach"]), places=5)
            if r["weg"] == "kredit":
                self.assertEqual(float(r["umlage"]), 0)
