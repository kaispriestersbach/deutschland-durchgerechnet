from fractions import Fraction
from unittest import TestCase

from pilot.pruefungen.lohn2015.ruecktest.simulation.betriebssicht import vergleich


class Betriebssicht(TestCase):
    def test_auswahl_und_nebenjobs_getrennt(self):
        pfade = vergleich()
        for v in pfade.values():
            self.assertEqual(v["sichtbar"] + v["andernorts"] + v["ohne_job"], 720)
            self.assertLessEqual(v["unvollstaendig"], v["sichtbar"])
        self.assertEqual([pfade["reaktion"][k] for k in
                          ("sichtbar", "unvollstaendig", "andernorts", "ohne_job")],
                         [325, 47, 351, 44])

        def differenz(mittel):
            return round(mittel(pfade["reaktion"]) - mittel(pfade["ohne"]))

        self.assertEqual(differenz(lambda v: Fraction(v["gesamt_cent"], 720)), -679)
        self.assertEqual(differenz(lambda v: Fraction(
            v["sichtbar_cent"] + v["neben_cent"], v["sichtbar"])), 600)
        self.assertEqual(differenz(lambda v: Fraction(v["sichtbar_cent"], v["sichtbar"])), 578)
