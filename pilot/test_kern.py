"""Q.1 – technische Strukturtests mit konstruierten Ereignissen."""
from dataclasses import replace
from unittest import TestCase

from pilot.pruefungen.lohnmodell import kernlauf as lauf
from pilot.pruefungen.lohnmodell.kern import (
    Ereignis, Politik, Regeln, Stelle, Zustand, monat, verlauf,
)

ALT = lauf.WELTEN[2022]["basis"]
NEU = lauf.WELTEN[2022]["paket"]
START = Zustand(Stelle("A", 1050, 160))
LOS = Ereignis(Stelle("B", 1300, 100), .5, .5, .5, .5, .5, .5)


class Monatskern(TestCase):
    def test_lohn_alle_richtungen_bei_verbleib(self):
        for eta, euro in ((0, 1920), (1, 1680), (2, 1470)):
            r = Regeln(eta=eta)
            a = monat(START, ALT, ALT, LOS, r)
            b = monat(START, ALT, NEU, LOS, r)
            self.assertEqual(a.brutto, 168000)
            self.assertEqual(b.brutto, euro * 100)
            self.assertEqual(b.stelle.lohn, 1200)
            self.assertEqual(monat(b, NEU, NEU, LOS, r).stelle, b.stelle)

    def test_verlust_suche_rueckkehr_und_folgeentscheidung(self):
        r = Regeln(trennung=.3, einstieg=.25, wechsel=.1)
        band = (replace(LOS, abgang=.02, kontakt=.01), LOS, replace(LOS, kontakt=.01),
                replace(LOS, kontakt=.01, angebot=Stelle("C", 1500, 100)))
        def weg(p):
            return list(verlauf(START, ALT, ((e, p) for e in band), r))
        a, b = weg(ALT), weg(NEU)
        self.assertEqual([x.brutto for x in a], [168000]*4)
        self.assertEqual(b[:2], [Zustand(None), Zustand(None, 2)])
        self.assertEqual(b[2], Zustand(LOS.angebot))
        self.assertEqual(b[3], Zustand(band[3].angebot))
        self.assertEqual(a[3].stelle.betrieb, "A")

    def test_lange_suche_und_einstellungsreaktion(self):
        e = replace(LOS, angebot=START.stelle, kontakt=.2, freigabe=.5)
        r = Regeln(einstieg=.25, suchdauer=.1)
        self.assertEqual(monat(Zustand(None, 6), ALT, NEU, e, r), Zustand(None, 7))
        for effekt, basis, reform in ((1, True, False), (0, True, True), (-1, False, True)):
            regeln = replace(r, freigabe=.45 if effekt < 0 else .55, einstellung=effekt)
            a, b = [monat(Zustand(None), ALT, p, e, regeln) for p in (ALT, NEU)]
            self.assertEqual((bool(a.stelle), bool(b.stelle)), (basis, reform))
            if b.stelle:
                self.assertEqual(b.stelle.lohn, 1200)

    def test_zusaetzliche_beschaeftigung_trotz_gleichem_abgangslos(self):
        r = Regeln(abgang_voll=.1, trennung=-.5)
        e = replace(LOS, abgang=.05)
        self.assertIsNone(monat(START, ALT, ALT, e, r).stelle)
        self.assertIsNotNone(monat(START, ALT, NEU, e, r).stelle)

    def test_grenze_wirkt_ueber_form_erst_im_folgemonat(self):
        start = Zustand(Stelle("A", 1200, 40))
        r = Regeln(abgang_kurz=.6)
        a, b = [monat(start, ALT, p, LOS, r) for p in (ALT, NEU)]
        self.assertEqual(a, b)
        self.assertEqual(a.stelle.form(ALT), "teil")
        self.assertEqual(b.stelle.form(NEU), "kurz")
        self.assertIsNotNone(monat(a, ALT, ALT, LOS, r).stelle)
        self.assertIsNone(monat(b, NEU, NEU, LOS, r).stelle)

    def test_minijob_stunden_und_umwandlung(self):
        mini = Zustand(Stelle("A", 1050, 42))
        lohn = lauf.WELTEN[2022]["lohn"]
        halten = monat(mini, ALT, lohn, LOS, Regeln(mini_halten=1))
        wechsel = monat(mini, ALT, lohn, LOS, Regeln())
        paket = monat(mini, ALT, NEU, LOS, Regeln(mini_halten=1))
        self.assertEqual((halten.brutto, wechsel.brutto, paket.brutto), (45000, 50400, 50400))
        self.assertEqual(wechsel.stelle.form(lohn), "teil")
        self.assertEqual(paket.stelle.form(NEU), "kurz")

    def test_betrieb_bestimmt_moeglichen_wechsel(self):
        r = Regeln(wechsel=1)
        e = replace(LOS, angebot=Stelle("A", 1400, 160))
        self.assertEqual(monat(START, ALT, ALT, e, r).stelle, START.stelle)
        andere = Zustand(replace(START.stelle, betrieb="B"))
        self.assertEqual(monat(andere, ALT, ALT, e, r), Zustand(e.angebot))

    def test_ungueltige_eingaben(self):
        for konstruktor in (lambda: Regeln(eta=-1), lambda: Regeln(wechsel=1.1),
                            lambda: Regeln(trennung=float("nan")), lambda: Zustand(None, 0),
                            lambda: Politik(-1, 45000), lambda: Stelle("A", 0, 100)):
            with self.assertRaises(ValueError):
                konstruktor()


class Struktur(TestCase):
    def test_vorlauf_zeitpunkt_und_keine_voraussicht(self):
        for jahr, welten in lauf.WELTEN.items():
            n = lauf.VORLAUF[jahr]
            start = Stelle("A", 700 if jahr == 2015 else 1050, 160)
            band = (LOS,) * (n + 13)
            a = lauf.pfadpaar(jahr, start, band, Regeln(), welten)
            self.assertEqual(a["basis"][:n], a["paket"][:n])
            self.assertNotEqual(a["basis"][n], a["paket"][n])
            self.assertEqual(len(a["basis"]), 27 if jahr == 2015 else 15)
            b = lauf.pfadpaar(jahr, start, band[:-5], Regeln(), welten)
            self.assertEqual(a["paket"][:-5], b["paket"])

    def test_identitaet_reihenfolge_und_kuerzeres_band(self):
        pool = (START.stelle, LOS.angebot)
        band = lauf.lose(2022, 11, "p", pool)
        self.assertEqual(lauf.lose(2022, 11, "p", pool, 2), band[:5])
        welten = dict(lauf.WELTEN[2022], placebo=ALT)
        a = lauf.pfadpaar(2022, START.stelle, band, lauf.BEISPIEL, welten)
        b = lauf.pfadpaar(2022, START.stelle, band, lauf.BEISPIEL,
                          dict(reversed(list(welten.items()))))
        self.assertEqual(a, b)
        self.assertEqual(a["basis"], a["placebo"])
        self.assertEqual(a["paket"], list(verlauf(START, ALT,
                         ((e, ALT if i < 2 else NEU) for i, e in enumerate(band)), lauf.BEISPIEL)))

    def test_auswahl_und_monatsbilanzen(self):
        for jahr, welten in lauf.WELTEN.items():
            stellen, gruppe = lauf.ausgang(jahr)
            self.assertEqual((len(stellen), len(gruppe)), (1584, 720))
            laufdaten = lauf.rechnen(jahr, stellen, gruppe, lauf.BEISPIEL, (11,), welten)
            for monate in laufdaten.values():
                offen = saldo = 0
                self.assertEqual(len(monate), 13)
                for z in monate:
                    self.assertEqual(z["plus"] + z["minus"] + z["gleich"], 720)
                    self.assertEqual(z["beide_job"] + z["beide_ohne"] + z["nur_basis_job"]
                                     + z["nur_variante_job"], 720)
                    saldo += z["variante_ein"] - z["variante_aus"] - z["basis_ein"] + z["basis_aus"]
                    self.assertEqual(saldo, z["nur_variante_job"] - z["nur_basis_job"])
                    offen += z["einseitiger_abgang"] - z["rueckkehr"]
                    self.assertEqual(offen, z["noch_ohne"])
                    self.assertAlmostEqual(z["delta_euro"], z["variante_euro"] - z["basis_euro"])
            if jahr == 2022:
                for t, z in enumerate(laufdaten["paket"]):
                    self.assertAlmostEqual(z["delta_euro"], z["interaktion_euro"] +
                        laufdaten["lohn"][t]["delta_euro"] + laufdaten["grenze"][t]["delta_euro"])
