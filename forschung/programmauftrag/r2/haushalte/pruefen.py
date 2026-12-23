"""Vergleiche der #92-Profile mit denselben R2-Parametern reproduzieren."""
import argparse
from collections import defaultdict
from dataclasses import replace
import json
from fractions import Fraction
from pathlib import Path
import sys

ORT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ORT.parents[2]))

from bevoelkerung.modell import dezile, haushalte
from programmauftrag.r1.konten import fordere, teile
from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.modell import PARTEIEN, Modell
from programmauftrag.r2.haushalte.modell import PROBEN, mehrnetto, vergleich


def gruppen(hh):
    """Feste Ausgangsränge der ganzen Struktur, erst danach die Lücken ausweisen."""
    g = defaultdict(dict)
    for h in hh:
        status = "offen" if h.algii is None else "Bezug" if h.algii else "kein Bezug"
        for key in [("Gesamt", "Alle"), ("Typ", h.typ), ("ALGII", status),
                    ("Kinder", h.kinder), ("Nettoklasse", h.ab)]:
            g[key][h.id] = h.gewicht
    for feld in ("Einkommen", "Vermögen"):
        daten = hh if feld == "Einkommen" else [replace(h, netto=h.bestand) for h in hh]
        for d, h in dezile(daten):
            gruppe = g[feld, (d+1)//2]
            gruppe[h.id] = gruppe.get(h.id, 0)+h.gewicht
    return g


def prozent(a, b):
    return round(float(100*a/b), 4) if b else None


def auswertung(rows, g, variante, p, feld="Vorteil"):
    """Geldanteile und Anteile am Gewicht haben unterschiedliche Nenner."""
    def summe(gewichte):
        plus = minus = n = gewinn = last = netto = 0
        for i, m in gewichte.items():
            z = rows[i]
            x = z[feld]
            if x is None:
                continue
            n += m
            netto += m*z["Netto"]
            plus += m*(x > 0)
            minus += m*(x < 0)
            gewinn += m*max(0, x)
            last += m*max(0, -x)
        return n, netto, plus, minus, gewinn, last

    alle = g["Gesamt", "Alle"]
    fordere(rows.keys() == alle.keys() and all(z["Gewicht"] == alle[i] and z["Partei"] == p
            for i, z in rows.items()), "Population oder Partei vertauscht")
    *_, pos, neg = summe(alle)
    for (achse, gruppe), gewichte in g.items():
        n, netto, plus, minus, gewinn, last = summe(gewichte)
        gesamt = sum(gewichte.values())
        yield dict(Variante=variante, Partei=p, Achse=achse, Gruppe=gruppe,
                   Gewicht=gesamt, Auswertbar=n, Deckung_pct=prozent(n, gesamt),
                   Gewinn_pct=prozent(plus, n), Gleich_pct=prozent(n-plus-minus, n),
                   Verlust_pct=prozent(minus, n), Saldo_EUR=round(float((gewinn-last)/(100*n)), 2) if n else None,
                   Netto_pct=prozent(gewinn-last, netto),
                   Gewinn_EUR=round(float(gewinn/(100*n)), 2) if n else None,
                   Last_EUR=round(float(last/(100*n)), 2) if n else None,
                   Anteil_Gewinn_pct=prozent(gewinn, pos) if n else None,
                   Anteil_Last_pct=prozent(last, neg) if n else None)


def finanzierung(rows):
    """Wie in R1 bis 10 % von Erwerb und Kapital. Cent im ganzen Teilgewicht."""
    basis = {i: (z["Lohn"]+z["Kapital"])*z["Gewicht"] for i, z in rows.items()
             if z["Vorteil"] is not None}
    staat = sum(rows[i]["Staat"]*rows[i]["Gewicht"] for i in basis)
    betrag = min(max(0, -staat), sum(basis.values())//10)
    abgabe = teile(betrag, basis)
    fordere(sum(abgabe.values()) == betrag, "Fehlende Finanzierung")
    for i, z in rows.items():
        # Mittlere Last je Profil. Nur der gewichtete Betrag muss auf ganze Cent aufgehen.
        if i not in basis:
            z.update(Umlage=None, Finanziert=None)
            continue
        z["Umlage"] = Fraction(abgabe[i], z["Gewicht"])
        z["Finanziert"] = z["Vorteil"]-z["Umlage"]
    return staat, betrag


def tabellen():
    m = Modell()
    w = m.w
    tab = dict(profile=[], gruppen=[], varianten=[], transfer=[], konten=[])
    basis, proben = {}, {}
    populationen = {}
    for name, v in PROBEN.items():
        if v.struktur not in populationen:
            hh = list(haushalte(v.struktur))
            populationen[v.struktur] = hh, gruppen(hh)
        hh, g = populationen[v.struktur]
        for p in PARTEIEN:
            rows = {h.id: vergleich(h, p, w, v) for h in hh}
            if name in ("Basis", "Antrag bei Bezug"):
                for h in hh:
                    z = rows[h.id]
                    for feld, q in [("Mehrnetto_alt", ""), ("Mehrnetto_neu", p)]:
                        z[feld] = mehrnetto(h, z, q, w, v, m.r.s)
            if name == "Basis":
                basis[p] = rows
                staat, betrag = finanzierung(rows)
                ok = [z for z in rows.values() if not z["Lücke"]]
                n = sum(z["Gewicht"] for z in ok)
                handel = sum(z["Handel"]*z["Gewicht"] for z in ok)
                haushalt = sum(z["Vorteil"]*z["Gewicht"] for z in ok)
                fordere(haushalt+handel+staat == 0, "Bilanz")
                tab["konten"].append(dict(Partei=p, Gewicht=n, Haushalt=round(haushalt/n/100, 4),
                    Handel=round(handel/n/100, 4), Staat=round(staat/n/100, 4),
                    Umlage=round(betrag/n/100, 4), Staat_danach=round((staat+betrag)/n/100, 4)))

                tab["profile"].extend(rows.values())
            if name == "Antrag bei Bezug":
                tab["transfer"].extend(rows.values())
            # Paarweiser Vergleich mit identischer Bezugsgruppe. Eine neue
            # Zuordnung verändert Kennungen und Gewichte und erlaubt kein Paaren.
            if v.struktur == PROBEN["Basis"].struktur:
                for i, z in rows.items():
                    probe = proben.setdefault((i, p), dict(ID=i, Partei=p))
                    probe[name] = z["Vorteil"]
                    z["Gegenprobe"] = basis[p][i]["Vorteil"] if z["Vorteil"] is not None else None
                if name == "Antrag bei Bezug":
                    tab["gruppen"].extend(auswertung(rows, g, "Basis mit Bezugsdaten", p, "Gegenprobe"))
            gesamt, *gruppenwerte = auswertung(rows, g, name, p)
            tab["gruppen"].extend([gesamt, *gruppenwerte])
            if name == "Basis":
                tab["gruppen"].extend(auswertung(rows, g, "Umlage", p, "Finanziert"))
            paar = [z for z in rows.values() if z.get("Gegenprobe") is not None]
            gewicht = sum(z["Gewicht"] for z in paar)
            wechsel = sum(z["Gewicht"] for z in paar if z["Gegenprobe"]*z["Vorteil"] < 0)
            vorher = sum(z["Gewicht"]*z["Gegenprobe"] for z in paar)
            tab["varianten"].append(dict(gesamt,
                Basis_gleiches_Gewicht_EUR=round(vorher/(100*gewicht), 2) if gewicht else None,
                Vorzeichenwechsel_pct=prozent(wechsel, gewicht)))
    for name in ("profile", "transfer"):
        for z in tab[name]:
            z.pop("Gegenprobe", None)
            for k in ("Umlage", "Finanziert"):
                if z.get(k) is not None:
                    z[k] = round(float(z[k]), 6)
    tab["wahl"] = list(proben.values())
    return tab


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    args = parser.parse_args()
    tab = tabellen()
    for name, daten in tab.items():
        pfad = ORT / "ergebnisse" / (name+".csv")
        inhalt = csv_bytes(daten)
        if args.schreiben:
            pfad.parent.mkdir(exist_ok=True)
            pfad.write_bytes(inhalt)
        fordere(pfad.read_bytes() == inhalt, "Abweichung "+str(pfad))
    if args.lokal:
        ziel = ORT.parents[3] / "output/forschung/verteilung-81/index.html"
        ziel.parent.mkdir(parents=True, exist_ok=True)
        html = (ORT / "ansicht.html").read_text(encoding="utf-8")
        ziel.write_text(html.replace("__DATEN__", json.dumps(tab).replace("<", "\\u003c")), encoding="utf-8")
        print(ziel)
    print("R2 ·", len(tab["profile"]), "Profilvergleiche und", len(tab["varianten"]),
          "Variantenzeilen geprüft. Keine Hochrechnung.")


if __name__ == "__main__":
    main()
