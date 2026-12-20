"""Vertragstests für die Bibliothek, die Eingangsgrenze und den CLI-Export."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from jsonschema import Draft202012Validator
from pydantic import ValidationError

from beispiele_erzeugen import MODELLE, schema
from dd_a4 import Lauf, exportieren, laden, pruefe_schluessel, rechnen
from dd_a4.kern import BEISPIEL, PROJEKT
from dd_a4.yaml_io import lesen


class Leerlauf(unittest.TestCase):
    def test_wiederholung(self):
        ergebnis = rechnen(laden())
        self.assertEqual(exportieren(ergebnis), exportieren(rechnen(laden())))
        for zeile, ziel in ((ergebnis.L1, 135000), (ergebnis.K1, 600)):
            self.assertEqual((zeile.basis, zeile.reform, zeile.differenz), (ziel, ziel, 0))
        self.assertIsNone(ergebnis.fehlend.wert)
        self.assertIsNone(ergebnis.nachweis.lauf.zufallsstart)
        self.assertFalse(ergebnis.nachweis.pilotfreigabe)

    def test_vertraege(self):
        werte = {}
        for name, modell in MODELLE.items():
            with self.subTest(name=name):
                spec = json.loads((PROJEKT / f"schemas/v1/{name}.json").read_text(encoding="utf-8"))
                self.assertEqual(spec, schema(name))
                Draft202012Validator.check_schema(spec)
                daten = lesen(PROJEKT / f"beispiele/v1/{name}.yaml")
                Draft202012Validator(spec).validate(daten)
                werte[name] = modell.model_validate(daten)
        self.assertEqual(werte["massnahme"], werte["lauf"].massnahme)
        self.assertEqual(werte["lauf"], werte["nachweis"].lauf)
        self.assertEqual(werte["nachweis"], werte["ergebnis"].nachweis)
        self.assertEqual(werte["fehlender_wert"], werte["ergebnis"].fehlend)
        self.assertEqual(exportieren(werte["ergebnis"]), exportieren(rechnen(laden())))

    def test_abweichung_beider_seiten(self):
        with patch("dd_a4.kern._werte", return_value={"L1": 135001, "K1": 600}):
            with self.assertRaisesRegex(ValueError, "Handwerte"):
                rechnen(laden())

    def test_manipulierte_eingaben(self):
        lauf = laden()
        for arm in (lauf.basis, lauf.reform):
            arm.angebot[0][0][0] -= 1  # Unveränderte Lücke, aber andere Öffnung
        with self.assertRaisesRegex(ValueError, "Nachweise"):
            rechnen(lauf)
        lauf = laden()
        arm = lauf.basis.model_copy(update={"cent_pro_stunde": True})
        with self.assertRaises(ValidationError):
            rechnen(lauf.model_copy(update={"basis": arm, "reform": arm}))

    def test_mutation_nach_der_rechnung(self):
        lauf = laden()
        ergebnis = rechnen(lauf)
        lauf.basis.bedarf.clear()
        self.assertEqual(ergebnis.nachweis.lauf.basis.bedarf[0], [[480, 900]])
        falsch = ergebnis.L1.model_copy(update={"basis": 1, "reform": 1})
        with self.assertRaisesRegex(ValueError, "Nachweis"):
            exportieren(ergebnis.model_copy(update={"L1": falsch}))
        ergebnis.nachweis.dateien_sha256.clear()
        with self.assertRaisesRegex(ValueError, "Nachweis"):
            exportieren(ergebnis)

    def test_quelle_und_freigabe(self):
        lauf = laden()
        for pfad in ("pilot/a1/referenzen.json", "forschung/p12/entscheidung.json",
                     "forschung/p09/vertrag.json", "forschung/p10/matrix.json"):
            with self.subTest(pfad=pfad), patch.dict("dd_a4.kern.QUELLEN", {pfad: "0" * 64}):
                with self.assertRaisesRegex(ValueError, "Prüfstand"):
                    rechnen(lauf)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as ort:
            ziel = Path(ort) / "ergebnis.json"
            cmd = [sys.executable, "-m", "dd_a4", str(BEISPIEL)]
            erstes = subprocess.run(cmd, cwd=PROJEKT, capture_output=True, check=True)
            subprocess.run([*cmd, "--ausgabe", ziel], cwd=PROJEKT, capture_output=True, check=True)
            self.assertEqual(erstes.stdout, ziel.read_bytes())
            fehler = subprocess.run([*cmd, "--ausgabe", ziel], cwd=PROJEKT, capture_output=True)
            self.assertNotEqual(fehler.returncode, 0)
            self.assertEqual(ziel.read_bytes(), erstes.stdout)
            self.assertEqual(fehler.stdout, b"")


class Eingaben(unittest.TestCase):
    def test_nur_oeffentlicher_fall(self):
        with self.assertRaisesRegex(ValueError, "geschützten"):
            laden("privat.yaml")

    def test_yaml_strikt(self):
        with tempfile.TemporaryDirectory() as ort:
            pfad = Path(ort) / "daten.yaml"
            for text in ("a: 1\na: 2", "a: {b: 1, b: 2}", "a: &anker 1\nb: *anker",
                         "a: {<<: {b: 1}}", "a: !!str 3", "a: yes", "a: 0123", "a: 1.0",
                         "a: 8:30", "a: ", "a: 1\n---\na: 1", "a: 2026-01-01"):
                with self.subTest(text=text), self.assertRaises(ValueError):
                    pfad.write_text(text, encoding="utf-8")
                    lesen(pfad)

    def test_einheiten_quellen_und_bezuege(self):
        for pfad, wert in [
            (("basis", "satz_einheit"), "Euro/Stunde"), (("reform", "zeit_einheit"), "Stunden"),
            (("reform", "bezahlte_minuten"), "6000"), (("basis", "cent_pro_stunde"), True),
            (("basis", "bedarf", 0), None), (("basis", "angebot", 0), [[900, 900]]),
            (("personen", 1, "id"), "P1"), (("personen", 0, "haushalt"), "H2"),
            (("jobs", 0, "person"), "P2"), (("basis", "kind"), "P1"), (("basis", "job"), "J2"),
            (("massnahme", "wirkungsparameter"), 0), (("massnahme", "quelle"), ""),
            (("massnahme", "pruefstatus"), "freigegeben"), (("tatsachendaten",), {}),
            (("informationsschluss",), "2026-01-01"), (("preisjahr",), 2024),
        ]:
            daten = laden().model_dump()
            ziel = daten
            for key in pfad[:-1]:
                ziel = ziel[key]
            ziel[pfad[-1]] = wert
            with self.subTest(pfad=pfad, wert=wert), self.assertRaises(ValidationError):
                Lauf.model_validate(daten)
        daten = laden().model_dump()
        del daten["massnahme"]["quelle"]
        with self.assertRaisesRegex(ValidationError, "quelle"):
            Lauf.model_validate(daten)

    def test_schluessel_mehrere_haushalte(self):
        tabellen = [["rot", "blau"],
                    [{"id": "p", "haushalt": "rot"}, {"id": "r", "haushalt": "blau"}],
                    [{"id": "a", "person": "p"}, {"id": "b", "person": "p"}]]
        pruefe_schluessel(*tabellen)
        for nr in range(3):
            variante = deepcopy(tabellen)
            variante[nr].append(variante[nr][0])
            with self.subTest(nr=nr), self.assertRaisesRegex(ValueError, "Doppelter"):
                pruefe_schluessel(*variante)
        for nr, feld in [(1, "haushalt"), (2, "person")]:
            for falsch in (None, " ", "fehlend", 1):
                variante = deepcopy(tabellen)
                variante[nr][0][feld] = falsch
                with self.subTest(feld=feld, falsch=falsch), self.assertRaises(ValueError):
                    pruefe_schluessel(*variante)
