"""F1 · Feste Ausgangsgruppen, gepaarte Unterschiede und bekannte Gegenwelten."""
from collections import Counter
from dataclasses import replace
from itertools import product
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation import gruppen as g, modell as m


class Gruppen(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bericht = g.gruppenversuch(17, 3, 3)
        cls.gruppen = cls.bericht["gruppen"]

    def test_vollstaendig_gekreuzt(self):
        panel = tuple(g.profile(3))
        self.assertEqual(len(panel), len({p.person.id for p in panel}))
        self.assertEqual(set(Counter(p.paar for p in panel).values()), {6})
        self.assertEqual(Counter((p.form, p.jobs) for p in panel),
                         dict.fromkeys(product(m.FORMEN, (1, 2)), 24))
        for p in panel:
            self.assertEqual(m.zuteilung(p.person)[0], "betroffen")
            self.assertEqual(len(p.person.vor[-1]), p.jobs)
            if p.form == "kurz":
                self.assertLessEqual(m.brutto(p.person.vor[-1]), 45000)

    def test_nebenjob_aendert_keine_lose_fuer_den_hauptjob(self):
        a, b = tuple(g.profile(2))[:2]
        for seed in range(10):
            umfeld = m.schocks(seed, 2)
            def folge(p):
                # Neue Betriebskennungen enthalten die jeweilige Profil-ID.
                return [replace(jobs[0], betrieb=jobs[0].betrieb.replace(p.person.id, "Profil"))
                        if jobs else None
                        for jobs in m.verlauf(p.person, seed, m.STRESS, umfeld, paar=p.paar)]
            self.assertEqual(folge(a), folge(b))

    def test_austritt_und_nebenjob(self):
        jobs = (m.Job("H", "A", "teil", 800, 100), m.Job("N", "B", "kurz", 960, 12))
        self.assertEqual(g.differenz(jobs, ()), (-91520, -112, -100, -100, 0, 0, 100))
        self.assertEqual(g.differenz(jobs[:1], jobs), (11520, 12, 0, 100, 100, 0, 0))
        self.assertEqual(g.differenz((), ()), (0, 0, 0, 0, 0, 100, 0))

    def test_ausgangsnenner_und_aggregation(self):
        gesamt = self.gruppen["alle_0"]
        self.assertEqual(gesamt["n"], 144)
        for k, pfad in gesamt["pfade"].items():
            for auswahl in (("kurz_0", "teil_0", "voll_0"), ("alle_1", "alle_2")):
                teile = [self.gruppen[x] for x in auswahl]
                self.assertEqual(sum(t["n"] for t in teile), gesamt["n"])
                for feld in g.FELDER:
                    self.assertAlmostEqual(sum(t["n"]*t["pfade"][k][feld]["mittel"]
                                               for t in teile)/gesamt["n"], pfad[feld]["mittel"])

    def test_mechanik_und_verteilung(self):
        for z in self.gruppen.values():
            regel = z["pfade"]["anhebung"]
            for feld in ("stunden", "beschaeftigt_pp", "mehr_jobs_pp", "verlust_prozent"):
                self.assertEqual(regel[feld]["mittel"], 0)
            for werte in z["pfade"].values():
                self.assertAlmostEqual(sum(werte[f]["mittel"] for f in g.FELDER[-3:]), 100)
            self.assertEqual(z["pfade"]["zeit"]["beschaeftigt_pp"]["mittel"], 0)
            self.assertEqual(z["pfade"]["austritt"]["beschaeftigt_pp"],
                             z["pfade"]["beides"]["beschaeftigt_pp"])

    def test_wechselwirkung(self):
        for z in self.gruppen.values():
            a = {k: v["brutto_cent"]["mittel"] for k, v in z["pfade"].items()}
            self.assertAlmostEqual(z["wechselwirkung_cent"]["mittel"],
                                   a["beides"] - a["zeit"] - a["austritt"] + a["anhebung"])

    def test_familien_ohne_festen_abschlag(self):
        f = g.familien([1000, 3000], [-3000, -1000])
        self.assertEqual(f["mittel_cent"]["50"]["mittel"], 0)
        self.assertEqual(f["abstand_cent"]["75-25"], dict(mittel=-2000, mcse=0))
        self.assertEqual(f["abstand_cent"]["25-75"], dict(mittel=2000, mcse=0))
        for q in g.MISCHUNGEN:
            self.assertEqual(f["abstand_cent"][f"{q}-{q}"], dict(mittel=0, mcse=0))
        self.assertEqual(g.mischen(100, 0, 0), 100)
        self.assertEqual(g.mischen(100, 0, 100), 0)

    def test_gesperrte_faelle(self):
        for ungueltig in (-1, 101, False):
            with self.assertRaises(ValueError):
                g.mischen(1, 2, ungueltig)
        with self.assertRaises(ValueError):
            g.familien([1, 2], [1])
        with self.assertRaises(ValueError):
            g.auswerten([{}, {}], 2)
        with self.assertRaises(ValueError):
            g.gruppenversuch(wiederholungen=1)

    def test_nullpunkt_aus_mittelwerten(self):
        self.assertEqual(g.nullpunkt(20, -30), 40)
        self.assertEqual(g.nullpunkt(-30, 20), 60)
        self.assertEqual(g.nullpunkt(0, -30), 0)
        self.assertEqual(g.nullpunkt(20, 0), 100)
        for werte in [(0, 0), (2, 2), (1, 2), (-2, -1)]:
            self.assertIsNone(g.nullpunkt(*werte))
        for z in self.gruppen.values():
            q = z["nullpunkt_prozent"]
            if q is not None:
                a, b = [z["pfade"][k]["brutto_cent"]["mittel"] for k in ("anhebung", "beides")]
                self.assertAlmostEqual((100-q)*a + q*b, 0)

    def test_gegenwelten(self):
        a = g.gegenproben()
        self.assertEqual(a["gruppe_a_cent"] - a["gruppe_b_cent"], 5000)
        self.assertEqual(a["gemeinsam_cent"], 0)
        self.assertEqual(a["regional_cent"]["monat"], -3500)
        self.assertEqual(a["regional_cent"]["regionaler_median"], 0)
        self.assertNotEqual(a["wirkung_lokale_reform_cent"], a["wirkung_lokale_krise_cent"])

    def test_gepaarte_kontraste(self):
        for name, werte in self.bericht["kontraste_cent"].items():
            a, b = name.split("-")
            for k, kennzahl in werte.items():
                self.assertAlmostEqual(kennzahl["mittel"],
                    self.gruppen[a]["pfade"][k]["brutto_cent"]["mittel"]
                    - self.gruppen[b]["pfade"][k]["brutto_cent"]["mittel"])

    def test_reproduzierbar_und_gesperrt(self):
        self.assertEqual(self.bericht, g.gruppenversuch(17, 3, 3))
        self.assertFalse(self.bericht["freigabe"])
        self.assertIsNone(self.bericht["empirisch"])
