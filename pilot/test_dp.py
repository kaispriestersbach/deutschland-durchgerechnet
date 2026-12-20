"""D-P · Nur technische Negativ- und Strukturtests mit flüchtigen Attrappen."""
from copy import deepcopy
from hashlib import sha256
from io import BytesIO
import json
import unittest
from zipfile import ZipFile

from dp.pruefen import (KANDIDAT, TEILE, auswerten, eindeutig, fortsetzung, paketbindung,
                        stand, version, vorlage)


def attrappe(d1=True):
    info = {"quellstand": "1" * 40, "dp_freigabe": True, "d1_abgeschlossen": d1}
    bestand = json.dumps(info).encode()
    ziel = BytesIO()
    with ZipFile(ziel, "w") as archiv:
        archiv.writestr("pilot/d2/bestand.json", bestand)
    paket = ziel.getvalue()
    return dict(revision=info["quellstand"], paket_sha256=sha256(paket).hexdigest(),
                bestand_sha256=sha256(bestand).hexdigest(), d2_freigabe=True,
                datum="2000-01-01", leitung="Test-L", mitwirkende=["Test-T"],
                beleg="Test"), paket


class Dp(unittest.TestCase):
    def setUp(self):
        self.anker, self.paket = attrappe()
        self.a = vorlage()
        self.a["uebergabe"] = deepcopy(self.anker)
        self.a["pruefende"] = [
            dict(kennung=k, unabhaengig=True, konflikte="geklärt", datum="2000-01-01",
                 fachgebiet="Test", erklaerung="Test", interessenpruefung="Test")
            for k in ("Test-U", "Test-V")]

    def eintrag(self, art, id_, von="Test-U", **felder):
        zeile = dict(id=id_, von=von, art=art, teil="L1", datum="2000-01-02", beleg="Test",
                     version=version(self.anker), **felder)
        self.a["protokoll"].append(zeile)
        return zeile

    def befund(self, id_="B", schwere="kritisch"):
        return self.eintrag("befund", id_, aussage="Test", folgen="Test", fundstelle="Test",
                            soll="0", ist="1", schritte="Test", abhilfe="Test",
                            verantwortlich="Test-T", nachpruefung="Test", schwere=schwere,
                            frist="2000-01-09", folgeteile=["C3"])

    def retest(self, von="Test-V", id_="N", ergebnis="bestätigt"):
        return self.eintrag("nachpruefung", id_, von, bezug="B", korrektur="Test",
                            methode="Test", soll="0", ist="0", ergebnis=ergebnis)

    def votum(self, id_, urteil):
        return self.eintrag("votum", id_, begruendung="Test", reichweite="Test",
                            ausgeschlossen="Test", unsicherheit="Test", wiederpruefung="Test",
                            urteil=urteil)

    def status(self):
        return auswerten(self.a, self.anker)

    def test_auftrag_bleibt_offen(self):
        d = stand()
        self.assertEqual(len(d["auftrag"]["tage"]), 8)
        self.assertIsNone(d["implementierungsvotum"])
        self.assertIsNone(d["auftrag"]["geleistete_prueftage"])
        self.assertFalse(d["d2"]["dp_freigabe"])
        self.assertFalse(d["freigabe"])
        self.assertEqual(self.status()["ohne_votum"], list(TEILE))

    def test_keine_verwechslung_der_stufen(self):
        self.a["art"] = "P11"
        with self.assertRaisesRegex(ValueError, "Designvotum"):
            self.status()
        with self.assertRaises(ValueError):
            version(dict(self.anker, revision=KANDIDAT))
        with self.assertRaises(ValueError):
            version(dict(self.anker, d2_freigabe=False))

    def test_d2_bindung(self):
        paketbindung(self.anker, self.paket)
        with self.assertRaisesRegex(ValueError, "Paketkennung"):
            paketbindung(self.anker, self.paket + b"X")
        with self.assertRaisesRegex(ValueError, "Bestandskennung"):
            paketbindung(dict(self.anker, bestand_sha256="b"*64), self.paket)
        with self.assertRaisesRegex(ValueError, "D2-Übergabe"):
            paketbindung(*attrappe(False))
        self.a["uebergabe"]["beleg"] = "anderer Beleg"
        with self.assertRaisesRegex(ValueError, "Übergabebeleg"):
            self.status()

    def test_unabhaengigkeit(self):
        for delta in [{"kennung": "Test-T"}, {"kennung": "Test-L"}, {"kennung": "Test-V"},
                      {"unabhaengig": False}, {"konflikte": "ungeklärt"}, {"erklaerung": ""}]:
            a = deepcopy(self.a)
            a["pruefende"][0].update(delta)
            with self.assertRaises(ValueError):
                auswerten(a, self.anker)

    def test_auflage_folgen_und_schwere(self):
        self.befund("H", "hinweis")
        self.befund()
        d = self.status()
        self.assertEqual(d["offene_auflagen"], ["B", "H"])
        self.assertEqual(d["teile"]["C3"]["offene_befunde"], ["B", "H"])
        self.retest(ergebnis="gescheitert")
        self.assertEqual(self.status()["offene_auflagen"], ["B", "H"])
        self.retest(id_="N2")
        self.assertEqual(self.status()["offene_auflagen"], ["H"])
        self.assertFalse(self.status()["freigabe"])

    def test_fremde_fassung(self):
        self.befund()
        self.retest()["version"] = "andere Version"
        with self.assertRaisesRegex(ValueError, "Fremde Prüffassung"):
            self.status()

    def test_eigene_kritische_nachpruefung(self):
        self.befund()
        self.retest("Test-U")
        with self.assertRaisesRegex(ValueError, "andere unbeteiligte"):
            self.status()

    def test_gegenstimme_und_auflagen_bleiben(self):
        self.eintrag("probe", "P", herleitung="Test", soll="0", ist="0", fundstelle="Test",
                     ergebnis="bestätigt")
        self.votum("V1", "empfohlen")
        self.eintrag("gegenstimme", "G", "Test-T", bezug="V1", wortlaut="Test")
        alt = deepcopy(self.a)
        self.votum("V2", "gesperrt")
        fortsetzung(alt, self.a)
        self.assertEqual(self.status()["teile"]["L1"]["voten"], ["V1", "V2"])
        self.assertEqual(self.status()["gegenstimmen"], ["G"])
        self.a["protokoll"][2]["wortlaut"] = "geändert"
        with self.assertRaisesRegex(ValueError, "verändert"):
            fortsetzung(alt, self.a)

    def test_formale_sperren(self):
        self.votum("V", "empfohlen")
        with self.assertRaisesRegex(ValueError, "Probe fehlt"):
            self.status()
        with self.assertRaisesRegex(ValueError, "Doppelter"):
            eindeutig([("k", 1), ("k", 2)])

    def test_zeitliche_ordnung(self):
        self.befund()
        self.retest()["datum"] = "2000-01-01"
        with self.assertRaisesRegex(ValueError, "Zeitfolge"):
            self.status()
