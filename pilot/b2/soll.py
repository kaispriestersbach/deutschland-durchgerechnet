"""Dezimale Sollrechnung aus den im Begleittext verlinkten Normen. Kein Modellimport."""
from decimal import Decimal as D, ROUND_HALF_UP

WAHL = "2025-02-22"
JULI = "2024-07-01"

# Regel, Rechtsdatum, Wissensgrenze, Prüfpunkt, unabhängige Eingaben.
GRUPPEN = [
    ("Mini", JULI, JULI, "538 EUR", "537.99 538 538.01"),
    ("Mini", WAHL, WAHL, "556 EUR", "555.99 556 556.01"),
    ("Midi", WAHL, WAHL, "über 556 bis 2000 EUR", "555.99 556 556.01 1999.99 2000 2000.01"),
    ("RV", WAHL, WAHL, "175 EUR Mindestbasis", "174 175 176 556"),
    ("RV", WAHL, WAHL, "Übergangsbereich", "556.01 1349.15 1350 1350.55 1500 1999.99 2000"),
    ("RV", WAHL, WAHL, "Regulär bis 8050 EUR", "2000.01 3200 8049.50 8050 8050.50"),
    ("AV", WAHL, WAHL, "Regulär bis 8050 EUR", "2000.01 3200 8049.50 8050 8050.50"),
    ("KV", WAHL, WAHL, "Regulär bis 5512,50 EUR", "3200 5511.50 5512.49 5512.50 5512.51 5513.50"),
    ("PV", WAHL, WAHL, "Kinderzahl bei 3200 EUR", "0 1 2 4 5 6"),
    ("ESt", JULI, JULI, "Ursprünglich 11604 EUR", "11784 15000"),
    ("ESt", JULI, WAHL, "Rückwirkend 11784 EUR", "11784 15000"),
    ("ESt", WAHL, WAHL, "12096 und 17443 EUR",
     "12095 12096 12097 12103 12104 15000 17442 17443 17444"),
    ("KG", JULI, JULI, "250 EUR je Kind", "0 1 2"),
    ("KG", WAHL, WAHL, "255 EUR je Kind", "0 1 2"),
    ("BG", "2023-06-30", "2023-06-30", "Bis 1000 EUR vor Wechsel", "520 1000"),
    ("BG", "2023-07-01", "2023-07-01", "Ab Juli neue Stufe", "520 1000"),
    ("BG", WAHL, WAHL, "100, 520, 1000 und 1200 EUR",
     "99 100 101 519 520 521 999 1000 1001 1199 1200 1201 1350 1500"),
    ("WG", WAHL, WAHL, "Y ab 396 EUR, M = 500 EUR", "396 397 604 734 900 997 1204"),
]


def cent(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def soll(regel, datum, wissen, wert):
    x = D(wert)
    if regel == "Mini":
        lohn_cent = {JULI: 1241, WAHL: 1282}[datum]
        return x <= (lohn_cent * 130 + 299) // 300
    if regel == "Midi":
        return 556 < x <= 2000
    if regel == "RV":
        if x <= 556:
            return cent(max(175, x) * D(".186")) - cent(x * D(".15"))
        if x <= 2000:
            basis = cent(2000 * (x - 556) / (2000 - 556))
            return cent(basis * D(".093"))
        return cent(min(x, 8050) * D(".093"))
    if regel == "AV":
        return cent(min(x, 8050) * D(".013"))
    if regel == "KV":
        basis = min(x, D("5512.50"))
        return cent(basis * D(".073")) + cent(basis * D(".0125"))
    if regel == "PV":
        satz = D(".024") if not x else D(".018") - min(x - 1, 4) * D(".0025")
        return cent(3200 * satz)
    if regel == "ESt":
        if datum == JULI:
            grenze, faktor = (11604, "922.98") if wissen == JULI else (11784, "954.80")
        else:
            grenze, faktor = 12096, "932.30"
        if x > 17443:
            z = (x - 17443) / 10000
            return D(int((D("176.64") * z + 2397) * z + D("1015.13")))
        y = max(D(0), x - grenze) / 10000
        return D(int((D(faktor) * y + 1400) * y))
    if regel == "KG":
        return x * (250 if datum == JULI else 255)
    if regel == "BG":
        frei = min(x, 100) + max(0, min(x, 1000) - 100) * D(".20")
        if datum >= "2023-07-01":
            frei += max(0, min(x, 1000) - 520) * D(".10")
        return frei + max(0, min(x, 1200) - 1000) * D(".10")
    if regel == "WG":
        # Ganzzahlige M und Y, daher höchstens zehn Nachkommastellen in allen Schritten.
        z1 = D(".04") + D(".0004797") * 500 + D(".00004080") * x
        return ((500 - z1 * x) * D("1.15")).quantize(D("1"), rounding=ROUND_HALF_UP)
    raise ValueError(regel)
