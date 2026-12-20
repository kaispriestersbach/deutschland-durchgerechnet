"""Nachrechnung veröffentlichter Tabellenwerte, keine Schätzung aus Individualdaten."""
from decimal import Decimal as D
from itertools import product
import json
from statistics import NormalDist

# Schmitz, Tab. 3 und 4, Spalten 1–3 gemäß Kopf und Kontrollzeile.
# Anteil Teilnahme, Zufriedenheit bei Berechtigung und bei lokal induzierter Teilnahme.
# Jeweils gedruckter Koeffizient und robuster Standardfehler.
TABELLEN = {
    "Mütter": (3, ("0.167", "0.025"), ("0.088", "0.040"), ("0.528", "0.222")),
    "Väter": (4, ("0.171", "0.027"), ("0.038", "0.043"), ("0.221", "0.218")),
}


def rundung(wert):
    x = D(wert)
    if not x.is_finite():
        raise ValueError("Keine endliche Zahl")
    schritt = D(1).scaleb(x.as_tuple().exponent) / 2
    return x - schritt, x + schritt


def pruefe_quotient(zaehler, nenner, schaetzer):
    unten, oben = rundung(nenner)
    if unten <= 0 <= oben:
        return None
    r = [x / y for x, y in product(rundung(zaehler), (unten, oben))]
    a, b = rundung(schaetzer)
    return {"rundungsbereich": [round(float(min(r)), 6), round(float(max(r)), 6)],
            "vereinbar": max(min(r), a) <= min(max(r), b)}


def unsicherheit(paar):
    wert, fehler = map(D, paar)
    if not (wert.is_finite() and fehler.is_finite() and fehler > 0):
        raise ValueError("Schätzer und positiver Standardfehler erforderlich")
    halb = D(str(NormalDist().inv_cdf(0.975))) * fehler
    return [round(float(wert - halb), 4), round(float(wert + halb), 4)]


def bericht():
    return {gruppe: {
        "tabelle": nr, "spalten": [1, 2, 3],
        "zuordnung": "Nach Tabellenkopf und Kontrollzeile, widersprüchliche Anmerkung offen",
        "quotient": pruefe_quotient(berechtigung[0], teilnahme[0], lokal[0]),
        "berechtigung_95_punkte": unsicherheit(berechtigung),
        "teilnahme_lokal_95_punkte": unsicherheit(lokal),
        "parameter": None,
    } for gruppe, (nr, teilnahme, berechtigung, lokal) in TABELLEN.items()}


if __name__ == "__main__":
    print(json.dumps(bericht(), ensure_ascii=False, indent=2))
