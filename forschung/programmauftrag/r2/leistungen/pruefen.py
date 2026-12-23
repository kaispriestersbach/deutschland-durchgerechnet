"""Veröffentlichte Monatsbeispiele und getrennte Gegenproben auf den ZEW-Fällen."""
import argparse
import csv
from pathlib import Path
import sys

ORT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ORT.parents[2]))

from programmauftrag.r1.konten import cent, fordere
from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.abgleich.tarife import IFO, ZEW, konto
from programmauftrag.r2.abgleich.transfers import Haushalt, anrechenbar, bedarf, frei
from programmauftrag.r2.abgleich.wohnen import (auswahl, eltern_minderung, kiz_zugang,
                                               sechs_monate, wg_lohn, wohngeld, zuschlag)
from programmauftrag.r2.familien.diagnose import diagnose, fall


def beispiele():
    for brutto, k, soll in [(100, 0, 100), (200, 0, 120), (400, 0, 160), (800, 0, 268),
                            (1000, 0, 328), (1200, 0, 348), (1500, 1, 378)]:
        yield "BMAS", 29, f"Freibetrag bei {brutto} brutto", soll, frei(brutto*100, k)/100
    h = Haushalt(1, (), 0)
    for brutto, netto, soll in [(165, 165, 52), (400, 400, 240), (800, 635, 367)]:
        z = konto(1200*brutto, 0, 1, 0, "", ZEW)
        arbeit, _, _ = anrechenbar(h, 1200*brutto, 0, z, "", ZEW, nettolohn=100*netto)
        yield "BMAS", 31, f"Anrechnung bei {brutto} brutto", soll, arbeit/100

    # Aus den Beispielen übernommene bereinigte Elternbeträge, keine Lohnrekonstruktion.
    for seite, alter, warm, brutto, arbeit, kind, soll in [
            (13, (8,), 800, 900, 0, (30000,), 162),
            (15, (8, 10, 12), 900, 3250, 1915, (), 736),
            (16, (8,), 800, 3300, 2100, (), 106)]:
        h = Haushalt(2, alter, warm*100)
        wert = zuschlag(h, brutto*100, arbeit*100, 0, 29700, kind)
        yield "FK", seite, "Kindeseinkommen" if kind else "Elterneinkommen", soll, wert/100

    h = Haushalt(2, (11, 16), 90000)
    for seite, brutto, arbeit, wg, saldo, status in [
            (10, 2700, 1600, 450, 389, "regulär"), (11, 1300, 700, 800, -161, "nein"),
            (12, 1800, 1030, 600, -31, "erweitert")]:
        kiz = zuschlag(h, brutto*100, arbeit*100, 0, 29700)
        offen = bedarf(h)-100*(arbeit+518)
        yield "FK", seite, "Deckung nach hypothetischem KiZ", saldo, (wg*100+kiz-offen)/100
        zugang = kiz_zugang(offen, wg*100, kiz, abzug=frei(brutto*100, 2), sgb_bezug_oder_antrag=False)
        yield "FK", seite, "Zugang", status, zugang

    # DA-KiZ. Nur der kindbezogene Zwischenschritt, ohne elterliche Einkommensminderung.
    for seite, geld, monat, soll in [(26, 17500, 1, 0), (27, 16100, 1, 17), (27, 16100, 2, 117)]:
        h = Haushalt(1, (17,), 0, geld=(39000+geld)*100)
        wert = zuschlag(h, 60000, 0, 0, 29700, (40000,), kindvermoegen=geld*100, monat=monat)
        yield "DA", seite, f"Kindesvermögen Monat {monat}", soll, wert/100
    for i, monate, soll in [(1, (1550, 2350, 1550, 1550, 860, 860), 1453.33),
                             (2, (0, 0, 1550, 1550, 1550, 1550), 1033.33)]:
        yield "DA", 42, f"Bemessungszeitraum {i}", soll, sechs_monate([100*x for x in monate])/100
    yield "DA", 44, "Minderung gemischte Einkünfte", 14.54, eltern_minderung(60000, 45000, 101768)/100
    yield "DA", 44, "Rente und Erwerb", 718, (89100-eltern_minderung(30000, 145000, 141200))/100
    h = Haushalt(2, (5, 8), 60000)
    yield "DA", 45, "Patchwork gesamt", 504, zuschlag(h, 153800, 153800, 0, 29700, (0, 10000))/100

    with (ORT/"wohngeld.csv").open(encoding="utf-8") as f:
        for z in csv.DictReader(f, delimiter=";"):
            i, n, stufe = int(z["Fall"]), int(z["Personen"]), int(z["Stufe"])
            y = int(z["Y"])
            if z["Lohn"]:
                lohn = wg_lohn(1200*int(z["Lohn"]), 123000, z["Steuer"] == "1")
                netto = cent(lohn, 12)+100*(int(z["Weitere"])-int(z["Freibetrag"]))
                yield "BMWSB", i+1, "Gesamteinkommen", y/100, netto/100
                y = netto
            wert = wohngeld(n, int(z["Kalt"])*100, y, IFO, stufe=stufe)
            yield "BMWSB", i+1, "Wohngeld", int(z["Wohngeld"]), wert/100


def gegenproben():
    for z in diagnose():
        n, k, brutto, p = z["Erwachsene"], z["Kinder"], z["Brutto"], z["Partei"]
        # In den Musterfällen ohne Vermögen oder Ausschluss entspricht BG der Bedarfslücke.
        d = dict(Abb=z["Abb"], Brutto=brutto, Partei=p, ZEW=z["Ziel"], Pfad=z["Pfad"],
                 Rest=z["Rest"], WG_Quote_fix_Effekt=z["Feste WG-Quote"],
                 BG_Standard_Effekt=z["Standardentzug"])
        aenderung = 0
        for name, partei, vorzeichen in (("Referenz", "", -1), ("Reform", p, 1)):
            _, (bg, wg, kiz) = fall(n, k, 100*brutto, partei, "Bedarf")
            # Bedingte Variante. Erwerbsabzug nach Ausgangsrecht als Prüfannahme.
            abzug = frei(cent(100*brutto, 12), k)
            status = kiz_zugang(bg, wg, kiz, abzug=abzug)
            d[name+"_Zugang"] = status
            d[name+"_Fehlbetrag_EUR"] = max(0, bg-wg-kiz)/100 if kiz else None
            if kiz_zugang(bg, wg, kiz, abzug=abzug, sgb_bezug_oder_antrag=False) == "erweitert":
                aenderung += vorzeichen*12*(wg+kiz-sum(auswahl(bg, wg, kiz)))
        d["Wahl_Effekt_EUR"] = aenderung/100
        d["Bei_Wahl_EUR"] = (round(100*z["Pfad"])+aenderung)/100
        yield d


def tabellen():
    tab = [dict(Quelle=q, Seite=s, Pruefung=t, Soll=a, Modell=b, Gleich=int(a == b))
           for q, s, t, a, b in beispiele()]
    return {"leistungsbeispiele": tab, "gegenproben": list(gegenproben())}


def pruefen(schreiben=False):
    for name, tab in tabellen().items():
        datei = ORT/(name+".csv")
        daten = csv_bytes(tab)
        if schreiben:
            datei.write_bytes(daten)
        fordere(datei.read_bytes() == daten, f"Tabelle veraltet {name}")
        print(f"R2 · {name} · {len(tab)} Zeilen")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    pruefen(parser.parse_args().schreiben)
