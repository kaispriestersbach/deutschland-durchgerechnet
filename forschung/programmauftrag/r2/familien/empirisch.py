"""Interne Prüfung eines harmonisierten Haushaltsquerschnitts. Keine Rohdatenexporte."""
import csv
from collections import defaultdict
from decimal import Decimal
from math import isfinite

from ...r1.konten import fordere
from ..abgleich.tarife import konto, ZEW
from ..abgleich.transfers import Haushalt
from ..abgleich.wohnen import vorrang

FELDER = ("Studie", "ID", "Jahr", "Monat", "Gewicht", "Struktur", "Erwachsene",
          "Kinder", "Alter", "Löhne", "Brutto", "Netto", "Kalt", "Heizung", "Stufe",
          "Karenz", "Geld", "Rest", "Kindeseinkommen", "BG", "WG", "KiZ")
STUDIEN = ("SOEP41", "PASS18")
ZIELE = ("BG", "WG", "KiZ")
PROBEN = ("Beobachtete Stufe", "Unbekannt I", "Unbekannt III", "Unbekannt VII")


def betrag(x):
    d = Decimal(x)
    fordere(d.is_finite() and 0 <= d <= 10**10 and d*100 == int(d*100), "Betrag")
    return int(100*d)


def kinderliste(x, k, konvertieren):
    werte = tuple(map(konvertieren, x.split("|"))) if x else ()
    fordere(len(werte) == k, "Anzahl Kinder")
    return werte


def prognose(z, stufe):
    """Nur Merkmale vor Leistungsbezug verwenden, keine Zielzahlung als Input."""
    n, k = int(z["Erwachsene"]), int(z["Kinder"])
    alter = kinderliste(z["Alter"], k, int)
    eink = kinderliste(z["Kindeseinkommen"], k, betrag)
    kalt = betrag(z["Kalt"])
    brutto, netto = betrag(z["Brutto"]), betrag(z["Netto"])
    fordere(n in (1, 2) and 0 <= k <= 3 and n+k <= 5 and z["Karenz"] in ("0", "1")
            and 0 <= netto <= brutto and int(z["Löhne"]) == int(brutto > 0), "Struktur")
    h = Haushalt(n, alter, kalt+betrag(z["Heizung"]), betrag(z["Rest"]),
                 betrag(z["Geld"]), z["Karenz"] == "1")
    steuer = konto(12*brutto, 0, n, k, "", ZEW, halb=n == 1 and k > 0)
    return vorrang(h, 12*brutto, 0, steuer, "", ZEW, kalt, kindeseinkommen=eink,
                   nettolohn=netto, stufe=stufe)


def ausschluss(z):
    if z["Jahr"] != "2024" or not 1 <= int(z["Monat"]) <= 11:
        return "Zeit"
    if z["Struktur"] != "einfach":
        return "Struktur"
    if z["Löhne"] not in ("0", "1"):
        return "Verdiener"
    if any(not z[key] for key in ("Erwachsene", "Kinder", "Brutto", "Netto", "Kalt",
                                    "Heizung", "Rest")):
        return "Merkmal fehlt"
    if int(z["Kinder"]) and (not z["Alter"] or not z["Kindeseinkommen"]):
        return "Kindangabe fehlt"
    if not z["Geld"] or not z["Karenz"]:
        return "Vermögen oder Karenz fehlt"
    if not z["Stufe"]:
        return "Mietstufe fehlt"
    return "einbezogen"


def kennzahlen(studie, probe, typ, leistung, paare):
    n = len(paare)
    x = [(w, m, y) for w, m, y in paare if y is not None]
    gesamt = sum(w for w, _, _ in paare)
    masse = sum(w for w, _, _ in x)
    def mittel(f, faktor=1):
        return round(faktor*sum(w*f(m, y) for w, m, y in x)/masse, 4) if x else None
    return dict(Studie=studie, Variante=probe, Typ=typ, Leistung=leistung, N=n,
                Beobachtet=len(x), Gewicht_bekannt_pct=round(100*masse/gesamt, 4),
                N_eff=round(masse**2/sum(w*w for w, _, _ in x), 2) if x else None,
                Modell_EUR=mittel(lambda m, y: m, .01), Bezug_EUR=mittel(lambda m, y: y, .01),
                Bias_EUR=mittel(lambda m, y: m-y, .01), MAE_EUR=mittel(lambda m, y: abs(m-y), .01),
                Beide_pct=mittel(lambda m, y: m > 0 and y > 0, 100),
                Nur_Modell_pct=mittel(lambda m, y: m > 0 and y == 0, 100),
                Nur_Bezug_pct=mittel(lambda m, y: m == 0 and y > 0, 100),
                Keines_pct=mittel(lambda m, y: m == y == 0, 100))


def szenarien(z, grenzen):
    """Offene Vermögensprüfung getrennt ausweisen, ohne beobachtete Fälle zu ersetzen."""
    stufen = [(PROBEN[0], int(z["Stufe"]))] if z["Stufe"] else list(zip(PROBEN[1:], (1, 3, 7)))
    varianten = [("", z)]
    if not z["Geld"] or not z["Karenz"]:
        if not grenzen:
            return
        varianten = [
            ("Offen günstig · ", dict(z, Geld=z["Geld"] or "0", Karenz=z["Karenz"] or "1")),
            ("Offen streng · ", dict(z, Geld=z["Geld"] or "200000", Karenz=z["Karenz"] or "0")),
        ]
    for name, fall in varianten:
        for probe, stufe in stufen:
            yield name+probe, prognose(fall, stufe)


def auswerten(datei, studie, grenzen=False):
    """Genau eine Studie je Aufruf. Fehler ohne Inhalte geschützter Zeilen melden."""
    fordere(studie in STUDIEN, "Studie")
    reader = csv.DictReader(datei, delimiter=";")
    fordere(tuple(reader.fieldnames or ()) == FELDER, "Eingabeschema")
    ids, gruppen, bilanz = set(), defaultdict(list), defaultdict(list)
    for z in reader:
        try:
            fordere(None not in z and None not in z.values() and z["Studie"] == studie
                    and z["ID"].strip() and z["ID"].strip() not in ids, "Schlüssel")
            ids.add(z["ID"].strip())
            w = float(z["Gewicht"])
            fordere(isfinite(w) and 0 < w < 1e10, "Gewicht")
            grund = ausschluss(z)
            bilanz[grund].append(w)
            if grund not in ("einbezogen", "Mietstufe fehlt", "Vermögen oder Karenz fehlt"):
                continue
            typ = ("Single" if z["Erwachsene"] == "1" else "Paar")
            if int(z["Kinder"]):
                typ = ("AE" if typ == "Single" else "Paar")+("3" if int(z["Kinder"]) == 3 else "12")
            ziel = [betrag(z[k]) if z[k] else None for k in ZIELE]
            for probe, m in szenarien(z, grenzen):
                for k, ist, soll in zip((*ZIELE, "Summe"), (*m, sum(m)),
                                        (*ziel, sum(ziel) if None not in ziel else None)):
                    for t in (typ, "Alle"):
                        gruppen[probe, t, k].append((w, ist, soll))
        except (ValueError, ArithmeticError, TypeError):
            raise ValueError("Format, Dublette oder unplausible Eingabe im Querschnitt") from None
    fordere(ids, "Keine Haushalte")
    return ([dict(Studie=studie, Auswahl=k, N=len(v), Gewicht=round(sum(v), 4))
             for k, v in sorted(bilanz.items())],
            [kennzahlen(studie, *key, paare) for key, paare in sorted(gruppen.items())])


# Schon auf das Interview reduzierte Signale. Statuscodes im gelieferten Release prüfen.
BEZUG = {
    "SOEP41": {"BG": ("boh_63_7", "boh_63_8"), "WG": ("boh_63_15", "boh_63_16"),
               "KiZ": ("boh_63_3", "boh_63_4")},
    "PASS18": {"BG": ("alg2abez", "AL20817"), "WG": ("HW1800", "HW1900"),
               "KiZ": ("HEK1630", "HEK1640")},
}


def zahlungen(zeile, studie, codes):
    """Übernahme aus dem lokalen Join. codes enthält je Leistung das Paar (Ja, Nein)."""
    aus = {}
    for key, (indikator, feld) in BEZUG[studie].items():
        ja, nein = codes[key]
        fordere(ja != nein and ja and nein, "Statuscodes")
        status, wert = (zeile[k].strip() for k in (indikator, feld))
        fehlt = not wert or wert.startswith("-")
        if status == nein:
            fordere(fehlt or betrag(wert) == 0, "Widersprüchliche Zahlung")
            aus[key] = "0"
        elif status == ja:
            aus[key] = wert if not fehlt and betrag(wert) > 0 else ""
        else:
            fordere(not status or status.startswith("-"), "Unbekannter Statuscode")
            aus[key] = ""
    return aus


def main():
    """Nur für die geschlossene Analyseumgebung. Keine Dateiausgabe, kein Netz."""
    import argparse
    import sys
    from ...r1.pruefen import csv_bytes

    parser = argparse.ArgumentParser()
    parser.add_argument("studie", choices=STUDIEN)
    parser.add_argument("--grenzen", action="store_true", help="Fehlendes Vermögen oder Karenz variieren")
    args = parser.parse_args()
    try:
        ergebnis = auswerten(sys.stdin, args.studie, args.grenzen)
    except (ValueError, csv.Error, UnicodeError):
        parser.error("Eingabedaten, Dubletten oder Schema prüfen.")
    for tabelle in ergebnis:
        if tabelle:
            print(csv_bytes(tabelle).decode("utf-8"))


if __name__ == "__main__":
    main()
