"""F1 · Handrechnungen, Falsifikationen und Schutz vor unzulässigen Schlüssen."""
import csv
import json
from dataclasses import replace
from fractions import Fraction
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from pilot.pruefungen.lohn2015.ruecktest.simulation import modell as m
from pilot.pruefungen.lohn2015.ruecktest.simulation import vergleich as v
from pilot.pruefungen.lohn2015.ruecktest.simulation import versuch as s
from pilot.pruefungen.lohn2015.ruecktest.simulation.__main__ import export


def person(*jobs):
    return m.Person("P", 1, "A", (jobs,) * 12)


H = m.Job("H", "A", "teil", 800, 100)
N = m.Job("N", "B", "kurz", 750, 12, 125)


class Biografien(TestCase):
    def test_kalender(self):
        self.assertEqual((len(m.VOR), len(m.NACH)), (12, 27))
        self.assertEqual((m.VOR[0], m.VOR[5], m.VOR[-1]), ("2012-11", "2013-04", "2013-10"))
        self.assertEqual((m.NACH[14], m.NACH[-1]), ("2015-01", "2016-01"))

    def test_nebenjob_schicht_und_summe(self):
        p = person(H, N)
        self.assertEqual(m.zuteilung(p), ("betroffen", (1, "A", "kurz")))
        self.assertEqual(m.brutto(p.vor[-1]), 89125)
        self.assertEqual(m.brutto(m.referenz(p, m.T, True)), 95325)
        self.assertEqual(m.brutto(()), 0)
        with self.assertRaises(ValueError):
            person(H, H)

    def test_gleichstand_verdienst_dann_kennung(self):
        n = replace(N, satz=800)
        self.assertEqual(m.zuteilung(person(n, H))[1][-1], "teil")
        n = replace(n, id="A", zeit=100, zulage=0)
        self.assertEqual(m.zuteilung(person(H, n))[1][-1], "kurz")

    def test_offen_und_ausnahme(self):
        unklar = replace(N, recht="offen")
        self.assertEqual(m.zuteilung(person(H, unklar))[0], "betroffen")
        self.assertEqual(m.zuteilung(person(replace(H, satz=850), unklar))[0], "offen")
        for code in ("offen", "sonderpfad"):
            with self.assertRaises(ValueError):
                m.abrechnung(replace(N, recht=code), m.T, m.MECHANISCH)
        frei = replace(N, recht="ausgenommen")
        self.assertEqual(m.abrechnung(frei, m.T, m.MECHANISCH), frei)
        self.assertEqual(m.zuteilung(person(frei))[0], "ausgenommen")

    def test_mittel_ohne_rundung(self):
        for satz, arm in [(892, "vergleich"), (893, "ausserhalb")]:
            p = person(replace(H, satz=satz))
            self.assertEqual(m.zuteilung(p, "eng")[0], arm)
        p = person(replace(H, satz=849))
        vor = p.vor[:9] + ((replace(H, satz=851),),) + p.vor[-2:]
        self.assertEqual(m.zuteilung(replace(p, vor=vor), modus="mittel")[0], "betroffen")

    def test_einfuehrung_und_tarif(self):
        self.assertEqual(m.abrechnung(H, "2014-12", m.REAKTION), H)
        for tarif, r0, r1 in [(0, 800, 850), (830, 830, 850), (860, 860, 860)]:
            p = person(replace(H, tarif=tarif))
            self.assertEqual(m.zuteilung(p)[0], "betroffen")
            self.assertEqual([m.referenz(p, m.T, b)[0].satz for b in (False, True)], [r0, r1])

    def test_einhaltung_stunden_und_zuschlag(self):
        self.assertEqual(m.abrechnung(H, m.T, m.Regel(kuerzung=8)).brutto, 78200)
        self.assertEqual(m.abrechnung(H, m.T, m.REAKTION, 90), H)
        self.assertEqual(m.abrechnung(H, m.T, m.REAKTION, 89).brutto, 80750)
        self.assertEqual(m.abrechnung(replace(H, satz=900), m.T, m.STRESS).satz, 920)
        self.assertEqual(m.abrechnung(replace(H, satz=935), m.T, m.STRESS).satz, 935)
        with self.assertRaises(ValueError):
            m.Regel(einhaltung=101)

    def test_identische_regel_gleicher_pfad_und_keine_vorwegnahme(self):
        umfeld = m.schocks(8, 2)
        for p in list(m.panel(42, 2))[:15]:
            def pfad(regel):
                return list(m.verlauf(p, 8, regel, umfeld))
            self.assertEqual(pfad(m.OHNE), pfad(replace(m.STRESS, aktiv=False)))
            self.assertEqual(pfad(m.OHNE)[:14], pfad(m.STRESS)[:14])
            for j0, j1 in zip(pfad(m.OHNE), pfad(m.MECHANISCH)):
                self.assertEqual([(j.id, j.zeit) for j in j0], [(j.id, j.zeit) for j in j1])
                self.assertGreaterEqual(m.brutto(j1), m.brutto(j0))


class Pruefverfahren(TestCase):
    def setUp(self):
        self.z = {(0, "A", "voll"): (["a"], ["b", "c"]),
                  (1, "B", "teil"): (["d", "e"], ["f"])}
        self.basis = dict.fromkeys("abcdef", 100)
        self.ziel = dict(a=110, b=110, c=120, d=90, e=100, f=120)

    def test_ungleiche_zellen(self):
        # (10 − 15) / 3 + 2 (−5 − 20) / 3
        self.assertEqual(v.kontrast(self.z, self.basis, self.ziel), Fraction(-55, 3))
        self.assertEqual(v.regional(self.z, self.basis, self.ziel), [(-5, 1), (-50, 2)])

    def test_luecke_in_jedem_arm_und_belegte_null(self):
        ziel = dict(self.ziel, a=None, f=None)
        test = v.ausfall(self.z, self.basis, ziel)
        self.assertIsNone(test["kontrast_cent"])
        t = test["szenario"]
        self.assertEqual((t["faktor_betroffen"], t["faktor_vergleich"]),
                         (Fraction(1, 3), Fraction(-2, 3)))
        self.assertEqual(t["achse_cent"] + 110*t["faktor_betroffen"] + 120*t["faktor_vergleich"],
                         Fraction(-55, 3))
        self.assertIsNotNone(v.kontrast(self.z, self.basis, dict(ziel, a=0, f=0)))
        self.assertIsNone(v.kontrast(self.z, self.basis, {}))

    def test_fehlende_vergleichszelle(self):
        self.z[1, "B", "teil"] = (["d", "e"], [])
        a = v.ausfall(self.z, self.basis, self.ziel)
        self.assertIsNone(a["kontrast_cent"])
        self.assertIsNone(a["szenario"])
        self.assertEqual((a["ohne_vergleich"], a["anteil"]), (2, 2/3))

    def test_fehlende_daten_sperren_wirkung(self):
        self.assertIsNone(s.aufloesen(self.z, self.basis, dict(self.ziel, c=None), self.ziel))
        self.assertIsNone(s.fehlervergleich(self.z, {}, 0, {}))

    def test_bootstrap_gewichtet_und_sperre(self):
        self.assertIsNone(v.intervall([(5, 1)], 9999, Random(5)))
        self.assertEqual(v.intervall([(10, 1), (60, 2)], 999, Random(1)), (10, 30))
        with self.assertRaises(ValueError):
            v.intervall([(1, 0), (1, 2)], 999, Random(2))

    def test_verdeckte_und_vorgetaeuschte_effekte(self):
        g = s.gegenproben(self.z, dict.fromkeys("abcdef", 100000))
        self.assertEqual(g["verdeckt"]["kontrast"], 0)
        self.assertEqual(g["scheinwirkung"]["wirkung"], 0)
        self.assertEqual(g["vorzeichenwechsel"]["kontrast"], -1000)
        self.assertEqual(g["vorzeichenwechsel"]["wirkung"], 2500)

    def test_simulationsfehler_und_gemeinsamer_schock(self):
        def probe(g):
            return v.praezision(15, 6, 40, 99, gemeinsam=g)
        x, y = probe(0), probe(100000)
        self.assertEqual(x, probe(0))
        self.assertAlmostEqual(x["halbbreite_cent"], y["halbbreite_cent"])
        self.assertGreater(x["abdeckung"]["anteil"], y["abdeckung"]["anteil"])
        self.assertAlmostEqual(x["abdeckung"]["anteil"] + x["ablehnung_je_wirkung_cent"]["0"]["anteil"], 1)


class Gesamtlauf(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.e, cls.pfade, cls.ids = s.versuch(2015, 3, 99)

    def test_feste_gruppen_ereignisse_und_sperren(self):
        e = self.e
        self.assertEqual((e["n"], e["betroffen"], e["schichten"]), (198, 90, 18))
        self.assertEqual(e["drei_monate"]["n"], 72)
        self.assertEqual(e["vorpruefung_cent"]["n_placebo"], 72)
        for k, pfad in self.pfade.items():
            sozial = e["sozial"][k]
            self.assertEqual(sozial["n"], len(self.ids))
            self.assertEqual(sozial["beschaeftigt"] + sozial["null"], len(self.ids))
            self.assertEqual(set(sozial["ereignisse"]),
                             {"austritt", "wiedereintritt", "direktwechsel", "nebenjob_beginn"})
            self.assertTrue(all(len(x) == 39 for x in pfad.values()))
            self.assertIsNone(sozial["lebenszufriedenheit"])
        self.assertIsNone(e["empirisch"])
        self.assertIsNone(e["delta_cent"])
        self.assertIsNone(e["urteil"])
        self.assertFalse(e["freigabe"])

    def test_andere_pruefwerte_aendern_keine_abgabe(self):
        original = s.pruefwelt
        def anders(personen, seed):
            return original(personen, seed+1)
        with patch.object(s, "pruefwelt", anders):
            e, _, ids = s.versuch(2015, 3, 99)
        self.assertEqual(ids, self.ids)
        self.assertEqual(e["abgabe_sha256"], self.e["abgabe_sha256"])
        self.assertNotEqual(e["abgleich_cent"]["ziel_a"], self.e["abgleich_cent"]["ziel_a"])

    def test_wiederholung(self):
        d = s.wiederholen(42, 2, 3)["modelle"]
        self.assertEqual(d["ohne"]["wirkung"]["mcse_cent"], 0)
        self.assertGreater(d["boden"]["wirkung"]["mittel_cent"], 0)

    def test_offline_export(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            export(root, self.e, self.pfade, self.ids)
            self.assertNotIn("/*DATEN*/", (root/"Simulation.html").read_text(encoding="utf-8"))
            with (root/"Kunstverlaeufe.csv").open(encoding="utf-8") as f:
                self.assertEqual(sum(1 for _ in csv.reader(f)), 1 + 198*39*4)
            self.assertIsNone(json.loads((root/"Bericht.json").read_bytes())["empirisch"])
