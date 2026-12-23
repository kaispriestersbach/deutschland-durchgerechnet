"""Erweiterte Verteilung mit gleicher Ausgangspopulation und gepaarten Gegenproben."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

ORT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ORT.parents[2]))

from bevoelkerung.modell import dezile, haushalte
from programmauftrag.r1.konten import fordere
from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.modell import PARTEIEN, Modell
from programmauftrag.r2.haushalte.pruefen import auswertung, finanzierung, gruppen, prozent
from programmauftrag.r2.ausbau.ereignisse import proben
from programmauftrag.r2.ausbau.register import KERN, register, parameter
from programmauftrag.r2.ausbau.regeln import Lauf, rechnen, klimabudget

LAEUFE = {
    "Eng": Lauf(), "Referenzumbau": Lauf(-1), "A": Lauf(1), "B": Lauf(2),
    "Transfer eng": Lauf(0, "Bezug"), "Transfer A": Lauf(1, "Bezug"),
    "Transfer B": Lauf(2, "Bezug"), "Vollbezug A": Lauf(1, "alle"),
    **{k: Lauf(1, "fest", k) for k in (
        "Zwei Löhne", "Neuehe", "Kinderabzug", "Kein Kindergeld", "Kein Klima", "Kapital",
        "Vermögenstest", "Soli", "Satz", "Waren", "Ohne Ertrag", "Keine Weitergabe",
        "Gutschrift", "Stufentarif", "Geteilt", "CO₂-Rückgabe")},
    **{k: Lauf(1, "Bezug", k) for k in ("Vorschuss", "Zuschlag", "Anrechnung")},
}


def reichweite(reg):
    for p in PARTEIEN:
        for name, felder in [("Kern", KERN), ("Gesamtsuche", None)]:
            c = Counter(z["Stand"] for z in reg.values()
                        if z["Partei"] == p and (not felder or z["Feld"] in felder))
            yield dict(Partei=p, Umfang=name, Anzahl=sum(c.values()),
                       **{k: c[k] for k in sorted({z["Stand"] for z in reg.values()})})


def tabellen(details=None):
    m, reg = Modell(), register()
    m.w = parameter(reg, m.w)
    hh = list(haushalte())
    g = gruppen(hh)
    schwelle = min(h.netto for d, h in dezile(hh) if d == 10)
    tab = dict(regeln=list(reg.values()), abdeckung=list(reichweite(reg)), ereignisse=proben(reg, m.w),
               gruppen=[], varianten=[], profile=[], zerlegung=[], klima=[])
    for p in PARTEIEN:
        profile, bonus = {}, {}
        for name, v in LAEUFE.items():
            zusatz = bonus if name == "CO₂-Rückgabe" else {}
            rows = {h.id: rechnen(h, p, m, v, h.netto >= schwelle, zusatz.get(h.id, 0)) for h in hh}
            if name == "A" and p in ("fdp", "gruene", "linke", "union"):
                bonus, budget = klimabudget(hh, rows, p)
                tab["klima"].append(budget)
            ok = [z for z in rows.values() if not z["Lücke"]]
            if details is not None:
                for z in ok:
                    details.setdefault(z["ID"], {}).setdefault(p, {})[name] = {
                        k: z[k] for k in ("Tarif", "Kapitalsteuer", "Soli", "Gutschrift", "Vermögensteuer",
                            "Beiträge", "Kindergeld", "Klimageld", "Grundzahlung", "Vorschuss",
                            "Erwerbsgutschrift", "Kinderzuschlag", "Preis") if z[k]}
            staat, umlage = finanzierung(rows)
            n = sum(z["Gewicht"] for z in ok)

            def mittel(key):
                return round(sum(z["Gewicht"]*z[key] for z in ok)/(100*n), 2)

            if name == "Eng":
                tab["gruppen"].extend(auswertung(rows, g, "Bisher", p, "Bisher"))
                profile = {i: {k: z[k] for k in ("ID", "Partei", "Typ", "Kinder", "Gewicht",
                            "Netto", "Vermögen", "ALGII", "Lücke", "Bisher")} for i, z in rows.items()}
            if name == "A":
                tab["gruppen"].extend(auswertung(rows, g, "Umlage A", p, "Finanziert"))
            for i, z in rows.items():
                fordere(name not in profile[i], "Profilfeld überschrieben")
                profile[i][name] = z["Vorteil"]
                if name == "A":
                    x = z["Finanziert"]
                    profile[i]["Umlage A"] = round(float(x), 6) if x is not None else None
                if name == "Transfer A":
                    profile[i]["Transferlücke"] = z["Lücke"]
                    z["Ohne"] = profile[i]["A"] if not z["Lücke"] else None
            if name == "Transfer A":
                tab["gruppen"].extend(auswertung(rows, g, "A auf Transfergruppe", p, "Ohne"))
            werte = list(auswertung(rows, g, name, p))
            tab["gruppen"].extend(werte)
            bezug = "Transfer A" if v.antrag != "fest" else "A"
            if not v.probe and name != "Vollbezug A":
                bezug = {"Referenzumbau": "Bisher", "Eng": "Referenzumbau",
                         "Transfer eng": "Eng", "Transfer A": "A", "Transfer B": "B"}.get(name, "Eng")
            # Eng steht schon vor dem Referenzumbau in der Ansicht. Vergleich später ergänzen.
            tab["varianten"].append(dict(werte[0], Vergleich=bezug, Bisher_EUR=mittel("Bisher"),
                Haushalt_EUR=mittel("Vorteil"), Handel_EUR=mittel("Handel"),
                Staat_EUR=round(staat/(100*n), 2), Umlage_EUR=round(umlage/(100*n), 2),
                Staat_danach_EUR=round((staat+umlage)/(100*n), 2)))
            if name in ("Eng", "A", "B", "Transfer A", "Vollbezug A", "CO₂-Rückgabe"):
                for z in ok:
                    tab["zerlegung"].append(dict(Variante=name,
                        **{k: x for k, x in z.items() if k not in ("Ohne", "Umlage", "Finanziert")}))
        for t in tab["varianten"]:
            if t["Partei"] != p:
                continue
            neu, alt = t["Variante"], t["Vergleich"]
            paar = [z for z in profile.values() if z[neu] is not None and z[alt] is not None]
            n = sum(z["Gewicht"] for z in paar)
            fordere(n == t["Auswertbar"], "Ungepaarter Vergleich")
            delta = sum(z["Gewicht"]*(z[neu]-z[alt]) for z in paar)
            t.update(Differenz_EUR=round(delta/(100*n), 2),
                     Plus_zu_Minus_pct=prozent(sum(z["Gewicht"] for z in paar if z[alt] > 0 > z[neu]), n),
                     Minus_zu_Plus_pct=prozent(sum(z["Gewicht"] for z in paar if z[alt] < 0 < z[neu]), n))
        tab["profile"].extend(profile.values())
    return tab


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    args = parser.parse_args()
    details = {} if args.lokal else None
    tab = tabellen(details)
    for name, daten in tab.items():
        pfad = ORT / "ergebnisse" / (name+".csv")
        inhalt = csv_bytes(daten)
        if args.schreiben:
            pfad.parent.mkdir(exist_ok=True)
            pfad.write_bytes(inhalt)
        fordere(pfad.read_bytes() == inhalt, "Abweichung "+str(pfad))
    if args.lokal:
        ziel = ORT.parents[3]/"output/forschung/steuerregeln-81/index.html"
        ziel.parent.mkdir(parents=True, exist_ok=True)
        daten = dict(gruppen=tab["gruppen"], profile=tab["profile"], details=details)
        html = (ORT/"ansicht.html").read_text(encoding="utf-8")
        ziel.write_text(html.replace("__DATEN__", json.dumps(daten).replace("<", "\\u003c")), encoding="utf-8")
        print(ziel)
    print("R2 ·", len(tab["regeln"]), "Registerpositionen und", len(tab["varianten"]),
          "Variantenzeilen geprüft. Keine Hochrechnung.")


if __name__ == "__main__":
    main()
