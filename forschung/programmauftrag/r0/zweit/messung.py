"""Vergleich auf Textteilebene. Anker sind keine Wirkungen oder Haushaltsfälle."""
from collections import Counter


def fund(a, b):
    if a and b:
        return "Beide"
    return "Nur A" if a else "Nur B" if b else "Keine"


def unterschied(a, b):
    if not a or not b:
        return fund(a, b)
    if Counter(a) == Counter(b):
        return "Codes gleich"
    if len(a) != len(b):
        return "Anzahl"
    art = Counter(t[0] for t in a) != Counter(t[0] for t in b)
    feld = Counter(t[1:] for t in a) != Counter(t[1:] for t in b)
    if art and feld:
        return "Art und Feld"
    if art:
        return "Art"
    if feld:
        return "Feld"
    return "Zuordnung"


def prozent(zaehler, nenner):
    if not nenner:
        return "–"
    return f"{100 * zaehler / nenner:.2f}".replace(".", ",")


def messung(paare):
    ergebnis = Counter()
    for a, b in paare:
        ergebnis[fund(a, b)] += 1
        if a and b:
            ergebnis[unterschied(a, b)] += 1
    beide, links, rechts, keine = (ergebnis[k] for k in ("Beide", "Nur A", "Nur B", "Keine"))
    pos = beide + links + rechts
    n = pos + keine
    # Cohen-Kappa mit der vollständigen binären 2x2-Tafel. Keine Rundung vorab.
    zufall = (beide + links) * (beide + rechts) + (keine + links) * (keine + rechts)
    kappa = ((beide + keine) * n - zufall) / (n*n - zufall) if n*n != zufall else None
    return [n, beide, links, rechts, keine, prozent(beide + keine, n),
            prozent(beide, pos), "–" if kappa is None else f"{kappa:.3f}".replace(".", ","),
            *[ergebnis[k] for k in ("Codes gleich", "Anzahl", "Art", "Feld", "Art und Feld", "Zuordnung")]]


KOPF = ["Textteile", "Beide", "Nur_A", "Nur_B", "Keine", "Gleich_position_Prozent",
        "Gemeinsam_unter_positiven_Prozent", "Kappa_position", "Codes_gleich",
        "Anzahl_anders", "Art_anders", "Feld_anders", "Art_und_Feld_anders", "Zuordnung_anders"]
