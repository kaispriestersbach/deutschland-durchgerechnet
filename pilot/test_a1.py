"""A1 · Schutz der vorab festgehaltenen Prüfgrößen und Sperren."""

from copy import deepcopy
import unittest

from a1.pruefen import (FORSCHUNG, HERE, abgleichen, lade, pruefe_plan, pruefe_sperren,
                        zeitlich_passend)


class A1(unittest.TestCase):
    def setUp(self):
        self.plan = lade(HERE / "plan.json")
        self.soll = lade(HERE / "referenzen.json")

    def test_entwurf(self):
        pruefe_plan(self.plan)
        for key in ("L1", "K1"):
            abgleichen(key + "-Muster", self.soll[key])

    def test_zeitstaende(self):
        for modus, tag, erlaubt in [
            ("wahl", "2025-02-22", True), ("wahl", "2025-02-23", False), ("wahl", None, False),
            ("aktualisiert", "2025-02-23", True), ("aktualisiert", "2026-12-20", False),
            ("L22O", "2022-09-30", True), ("L22O", "2022-10-01", False),
            ("KITA", "2021-01-01", False), ("unbekannt", "2021-01-01", False),
        ]:
            with self.subTest(modus=modus, tag=tag):
                self.assertIs(zeitlich_passend(modus, tag), erlaubt)

    def test_keine_stille_freigabe(self):
        for feld, wert in (("pilotfreigabe", True), ("startbeschluss", "Weiter"),
                           ("pruefdaten_eingesehen", True), ("sha256", {})):
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                pruefe_plan({**self.plan, feld: wert})

    def test_pruefdefinition(self):
        for key in ("L1", "K1"):
            for feld, wert in (("ziel", "2026-01"), ("empirische_toleranz", 0), ("toleranz", 1),
                               ("mindestvorteil", 0), ("reserviert", ""), ("pruefdatenkennung", "bekannt")):
                plan = deepcopy(self.plan)
                plan["protokolle"][key][feld] = wert
                with self.subTest(key=key, feld=feld), self.assertRaises(ValueError):
                    pruefe_plan(plan)

    def test_phase_null(self):
        p04 = lade(FORSCHUNG / "p04/versionen.json")["fassungen"][-1]
        p10 = lade(FORSCHUNG / "p10/matrix.json")
        p12 = lade(FORSCHUNG / "p12/entscheidung.json")
        for daten in [*p04["protokolle"].values(), *p10["tests"], *p12["aussagen"]]:
            vorher = daten["freigabe"]
            daten["freigabe"] = True
            with self.subTest(fall=daten.get("id", daten.get("einheit"))), self.assertRaises(ValueError):
                pruefe_sperren(p04, p10, p12)
            daten["freigabe"] = vorher

    def test_je_wirkung_gesperrt(self):
        kategorien = [
            lade(FORSCHUNG / "p07/messblaetter.json")["messblaetter"],
            lade(FORSCHUNG / "p10/matrix.json")["tests"],
            lade(FORSCHUNG / "p12/entscheidung.json")["aussagen"],
        ]
        for gruppe in kategorien:
            for fall in gruppe:
                with self.subTest(kennung=fall["id"]), self.assertRaisesRegex(ValueError, "gesperrt"):
                    abgleichen(fall["id"], 0)

    def test_kein_ausgleich_zwischen_fehlern(self):
        lohn = self.soll["L1"]
        lohn["basis"]["brutto_cent"] += 1
        lohn["varianten"][0]["brutto_cent"] += 1
        with self.assertRaisesRegex(ValueError, "Handsoll"):
            abgleichen("L1-Muster", lohn)

    def test_minuten_ausfall_und_doppelzaehlung(self):
        for feld, wert in (("luecke", 0), ("passend", 0), ("mittwoch_stattdessen", [])):
            zeit = deepcopy(self.soll["K1"])
            zeit["varianten"][-1][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                abgleichen("K1-Muster", zeit)
        for gruppe, feld, wert in (("doppelhilfe", "personenminuten", 240),
                                  ("kapazitaet", "netto_plaetze", 12),
                                  ("kapazitaet", "besetzbar", 20)):
            zeit = deepcopy(self.soll["K1"])
            zeit[gruppe][feld] = wert
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                abgleichen("K1-Muster", zeit)

    def test_einheit_vorzeichen_und_zusatzwirkung(self):
        for key, feld, wert in (("L1", "einheit", "Euro"), ("K1", "wege_in_bedarf", 1),
                                ("K1", "mehrarbeit", 10), ("L1", "netto", 0)):
            with self.subTest(feld=feld), self.assertRaises(ValueError):
                abgleichen(key + "-Muster", {**self.soll[key], feld: wert})
        self.soll["K1"]["varianten"][4]["differenz"] = 255
        with self.assertRaises(ValueError):
            abgleichen("K1-Muster", self.soll["K1"])
