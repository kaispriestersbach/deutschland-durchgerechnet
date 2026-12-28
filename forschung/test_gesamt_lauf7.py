"""Trennung von Kern und Zielen in Lauf 7."""
import csv
import unittest
from math import fsum

from forschung.simulation.ausgaben import modell as ausgaben
from forschung.simulation.deckung import modell as deckung
from forschung.simulation.finanzierung.rechnung import STANDARD
from forschung.simulation.gesamt.lauf7 import text
from forschung.simulation.gesamt.lauf7.modell import (KORREKTUR, KST_2025, ORT, ausgabenwahl,
                                                      deckungsfall, jahresmodell, kernpaket, teile)
from forschung.simulation.steuer.bandbreiten.modell import hauptlauf
from forschung.simulation.steuer.regeln import BLOECKE, Fall, Paket, Person, rechnen, sozial, veranlagen
from forschung.simulation.steuer.vergleich import PARTEIEN
from forschung.simulation.steuer.versicherung.beitraege import PaketSV, Regel
from forschung.simulation.steuer.versicherung.bestand import Mitglied

WURZEL = ORT.parents[3]


def lesen(name):
    with open(WURZEL/"forschung"/name, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


class Zuordnung(unittest.TestCase):
    def setUp(self):
        self.zeilen = lesen("simulation/gesamt/lauf7/zuordnung.csv")
        self.regeln = {(z["partei"], i) for z in self.zeilen for i in z["regeln"].split()}

    def test_kennungen(self):
        register = {(r["Programm"], r["ID"]) for name in ("regeln.csv", "konsens/register.csv")
                    for r in lesen("programmauftrag/r0/"+name)}
        self.assertEqual(self.regeln-register, set())
        # Bezifferte Annahmen dürfen nicht zugleich im Kern stehen.
        paare = [(z["partei"], z["bereich"], i) for z in self.zeilen for i in z["regeln"].split()]
        self.assertEqual(len(paare), len(set(paare))+1)     # Soli der Grünen in Tarif und Soli

    def test_alles_gebuchte_ist_zugeordnet(self):
        steuer = {(r["partei"], i) for r in lesen("simulation/steuer/zuordnung.csv")
                  for i in r["register"].split()}
        jahr = {(r["Partei"], i) for r in lesen("simulation/regeln.csv") for i in r["Bezug"].split()}
        # Erhalt des Splittings und reine Gegenproben buchen in Lauf 6 nichts.
        self.assertEqual((steuer | jahr)-self.regeln, {
            ("union", "union-42.3"), ("gruene", "gruene-8.1"), ("gruene", "gruene-8.2"),
            ("gruene", "gruene-8.3"), ("linke", "linke-25.7")})
        for p in PARTEIEN:
            aktiv = {r["posten"] for r in deckung.register()
                     if r["partei"] == p and r["status"] == "variante"}
            self.assertEqual(aktiv, set(teile(p, "deckung")))
            for jahr in (2026, 2029):
                self.assertEqual({z["posten"] for z in ausgaben.posten(p, jahr)}-set(teile(p, "ausgabe")), set())

    def test_ausgaben(self):
        for p in PARTEIEN:
            alle = ausgaben.posten(p, 2029)
            self.assertEqual(list(ausgabenwahl(p, "ziele")(alle)), alle)
        kern = {z["posten"]: z for z in ausgabenwahl("linke", "kern")(ausgaben.posten("linke", 2029))}
        voll = {z["posten"]: z for z in ausgaben.posten("linke", 2029)}
        self.assertEqual(kern.keys(), voll.keys())
        self.assertAlmostEqual(kern["pflege"]["mehr"], voll["pflege"]["mehr"]/2)
        self.assertEqual(list(ausgabenwahl("fdp", "kern")(ausgaben.posten("fdp", 2029))), [])
        with self.assertRaises(ValueError):
            list(ausgabenwahl("fdp", "kern")([dict(posten="neu")]))

    def test_kanaele_und_deckung(self):
        self.assertEqual(jahresmodell("union", "ziele"), KORREKTUR)
        for p in PARTEIEN:
            fehlt = set(KORREKTUR.kanaele)-set(jahresmodell(p, "kern").kanaele)
            self.assertEqual(fehlt, {"klima"} if p in ("union", "gruene") else set())
            self.assertEqual(deckungsfall(p, "ziele"), "teil")
            self.assertEqual(deckungsfall(p, "kern"), "teil" if p in ("union", "linke") else "null")

    def test_basis_2025(self):
        self.assertAlmostEqual(KST_2025, 429.5*(979.749/.2230)/(1078.843/.2248))
        self.assertAlmostEqual(KST_2025, 393.2, delta=.05)
        self.assertAlmostEqual(429.5/KST_2025, 1.03**3, delta=.001)
        self.assertEqual(STANDARD.kst_basis, 39.164161/.15)


class Kernpakete(unittest.TestCase):
    def setUp(self):
        self.haupt = {p: PaketSV(m) for p, m in hauptlauf().items()}
        self.kern = {p: kernpaket(p, m) for p, m in self.haupt.items()}

    def test_union(self):
        # Ohne Rente, Vermögen und Solidaritätszuschlag bleibt das Ausgangsrecht.
        f = Fall((Mitglied(lohn=4800000),), (5,))
        self.assertEqual(rechnen(f, self.kern["union"]), rechnen(f, PaketSV(Paket())))
        self.assertNotEqual(rechnen(f, self.haupt["union"]), rechnen(f, PaketSV(Paket())))
        # Hoher Lohn: nur der Solidaritätszuschlag entfällt.
        f = Fall((Mitglied(lohn=15000000),))
        a, b = (veranlagen(f, m)[0] for m in (PaketSV(Paket()), self.kern["union"]))
        self.assertLess(a["soli"], 0)
        self.assertEqual({k for k in a if a[k] != b[k]}, {"soli"})
        # Die Karenzzeit entfällt auch im Kern, die Freibeträge bleiben.
        arm = dict(erw=(Mitglied(lohn=600000),), warm=55000)
        reich = Fall(**arm, geld=3000000)
        self.assertGreater(rechnen(reich, PaketSV(Paket()))[1][0], 0)
        self.assertEqual(rechnen(reich, self.kern["union"])[1][0], 0)
        self.assertEqual(rechnen(Fall(**arm), self.kern["union"])[1], rechnen(Fall(**arm), PaketSV(Paket()))[1])

    def test_bsw_beitraege(self):
        a = Person(lohn=4800000)
        frei, kern = sozial(a, 1, "bsw", ""), sozial(a, 1, "bsw", "", kern=True)
        bisher = sozial(a, 1, "", "")
        # Nur 1,25 Prozentpunkte Zusatzbeitrag entfallen, kein Freibetrag.
        self.assertEqual(bisher[0]-kern[0], 4800000*125//10000)
        self.assertLess(frei[0], kern[0])
        self.assertEqual(sozial(a, 1, "bsw", ""), sozial(a, 1, "bsw", "", kern=False))
        hoch = Mitglied(gewinn=20000000, rv="ohne")
        m = self.haupt["bsw"].modell
        self.assertEqual(PaketSV(m, Regel(kern=True)).konto(hoch, 0).rv_selbst, 9660000*1860//10000)
        self.assertEqual(PaketSV(m, Regel()).konto(hoch, 0).rv_selbst, 12558000*1860//10000)

    def test_gruene_und_linke_familie(self):
        g, ref = self.kern["gruene"], Paket()
        self.assertEqual(g.uv_anrechnung(25500), 12750)
        self.assertEqual(self.kern["linke"].uv_anrechnung(35000), 35000)
        self.assertEqual(self.haupt["linke"].uv_anrechnung(35000), 17500)
        f = Fall((Mitglied(lohn=4800000),), (5,))
        a, b = (veranlagen(f, m)[0] for m in (PaketSV(ref), g))
        self.assertEqual(b["gutschrift"], 0)
        self.assertGreater(b["est"], a["est"])      # nur der höhere Pauschbetrag
        self.assertGreater(veranlagen(f, self.haupt["gruene"])[0]["gutschrift"], 0)
        self.assertEqual(g.kapital_sv_frei, -1)

    def test_afd_splitting_mit_altem_freibetrag(self):
        m = self.kern["afd"]
        self.assertEqual(m.kinderwerte(2, 1)[1], 960000)
        self.assertEqual(self.haupt["afd"].kinderwerte(2, 1)[1], 1200000)
        self.assertIn("familie", m.aktiv)

    def test_kein_zielsatz_im_kern(self):
        for p, m in self.kern.items():
            self.assertFalse(m.regel.ziel)
            self.assertTrue(set(m.aktiv) <= set(BLOECKE))
        a = Mitglied(lohn=4800000)
        self.assertEqual(self.kern["fdp"].konto(a, 1), PaketSV(Paket()).konto(a, 1))


class Ergebnisse(unittest.TestCase):
    def setUp(self):
        self.jahre = text.jahre()

    def test_umfang_und_konten(self):
        self.assertEqual(len(self.jahre), 7*2*4*3)
        for r in self.jahre.values():
            konten = ("haushalte", "versicherung", "betriebe", "ausland", "sonstige", "reserve", "saldo", "zins")
            self.assertAlmostEqual(fsum(float(r[k]) for k in konten), 0., delta=1e-4)
            self.assertAlmostEqual(float(r["umlage"]), float(r["luecke"]), delta=1e-5)

    def test_zweite_spalte_gleicht_lauf6_ohne_korrektur(self):
        # AfD, Grüne und SPD berühren keine der beiden korrigierten Eingaben.
        for r in lesen("simulation/gesamt/lauf6/ergebnisse/jahre.csv"):
            if r["partei"] in ("afd", "gruene", "spd") and r["weg"] in text.WEGE:
                neu = self.jahre[r["partei"], "ziele", r["jahr"], r["weg"]]
                for k in ("luecke", "nach", "gewinn"):
                    self.assertAlmostEqual(float(neu[k]), float(r[k]), delta=1e-5)

    def test_aussagen(self):
        def mehrheit(p, spalte, jahr):
            return [float(self.jahre[p, spalte, jahr, w]["gewinn"]) > 50 for w in text.WEGE]
        for jahr in ("2026", "2029"):
            for p in ("bsw", "linke"):
                for s in ("kern", "ziele"):
                    self.assertEqual(mehrheit(p, s, jahr), [True]*3)
            for p in ("union", "gruene", "spd"):
                self.assertEqual(mehrheit(p, "kern", jahr), [False]*3)
            self.assertEqual(mehrheit("gruene", "ziele", jahr), [True]*3)
            for p in ("afd", "fdp"):
                self.assertEqual(mehrheit(p, "kern", jahr), mehrheit(p, "ziele", jahr))
            self.assertEqual(mehrheit("union", "ziele", jahr), [False, False, True])
        self.assertEqual(mehrheit("spd", "ziele", "2026"), [True]*3)
        self.assertEqual(mehrheit("spd", "ziele", "2029"), [False, True, True])

    def test_bericht_folgt_tabellen(self):
        inhalt = (ORT/"README.md").read_text(encoding="utf-8")
        self.assertEqual(text.einsetzen(inhalt), inhalt)

    def test_gegenproben(self):
        proben = {(r["partei"], r["spalte"], r["jahr"], r["probe"], r["weg"]): r
                  for r in text.lesen("proben")}
        # Zurück auf alte Eingaben: Union und BSW treffen Lauf 6 genau.
        for r in lesen("simulation/gesamt/lauf6/ergebnisse/jahre.csv"):
            probe = {"union": "kst_alt", "fdp": "kst_alt", "bsw": "rente_alt"}.get(r["partei"])
            if probe and r["jahr"] in ("2026", "2029") and r["weg"] in text.WEGE:
                neu = proben[r["partei"], "ziele", r["jahr"], probe, r["weg"]]
                for k in ("luecke", "nach", "gewinn"):
                    self.assertAlmostEqual(float(neu[k]), float(r[k]), delta=1e-5)
        # Mehrheit der Linken in allen Proben.
        self.assertTrue(all(float(r["gewinn"]) > 80 for k, r in proben.items() if k[0] == "linke"))
        self.assertLess(float(proben["bsw", "kern", "2026", "gebunden", "schutz"]["gewinn"]), 50)
        # Entschiedene Grenzfälle: Nur zwei davon verschieben eine Mehrheit.
        wechsel = {(p, probe, jahr, w) for (p, s, jahr, probe, w), r in proben.items()
                   if s == "kern" and probe.startswith(("ohne_", "mit_"))
                   and (float(r["gewinn"]) > 50) != (float(self.jahre[p, s, jahr, w]["gewinn"]) > 50)}
        self.assertEqual(wechsel, {("afd", "ohne_splitting", "2026", "schutz"),
                                   ("afd", "ohne_splitting", "2029", "schutz"),
                                   ("spd", "mit_rente", "2026", "est")})

    def test_grenzfaelle(self):
        for p in ("spd", "gruene"):
            self.assertEqual(set(teile(p, "steuer")["sv"]), {"annahme"})
        for p in ("bsw", "linke"):
            self.assertIn("kern", teile(p, "steuer")["sv"])
        for p, b in (("afd", "familie"), ("bsw", "mini"), ("gruene", "mini")):
            self.assertIn("kern", teile(p, "steuer")[b])


if __name__ == "__main__":
    unittest.main()
