"""F1 · Monatsbezug und getrennte Rechenschritte an erfundenen Fällen."""
import json
from datetime import date
from fractions import Fraction
from pathlib import Path

if __package__:
    from . import kunstprobe
else:
    import kunstprobe


def folgemonat(monat):
    jahr, nummer = map(int, monat.split("-"))
    date(jahr, nummer, 1)
    return f"{jahr + (nummer == 12):04d}-{nummer % 12 + 1:02d}"


def historische_eingabe(b, originalende, verfuegbar, schluss):
    """Prüft nur zwei notwendige Zeitbedingungen, keine Zugriffsrechte."""
    if not originalende or not verfuegbar:
        return False
    return (date.fromisoformat(originalende) < date.fromisoformat(folgemonat(b) + "-01")
            and date.fromisoformat(verfuegbar) <= date.fromisoformat(schluss))


def monatsbrutto(jobs, *, vollstaendig, ohne_verdienst=False):
    """Bekannte Centbeträge aller abhängigen Jobs. Ein leerer Bestand braucht einen Beleg."""
    if not vollstaendig or any(x is None for x in jobs):
        return None
    if any(type(x) is not int or x < 0 for x in jobs):
        raise ValueError("Ungeklärter Betrag")
    if ohne_verdienst and any(jobs):
        raise ValueError("Widersprüchlicher Nullbeleg")
    if not jobs and not ohne_verdienst:
        return None
    return sum(jobs)


def abgabe(lohn_cent, stunden, grenze_cent):
    """Ein regulärer Kunstjob mit festen Stunden, keine Folgewerte als Eingaben."""
    return lohn_cent * stunden, max(lohn_cent, grenze_cent) * stunden


def gegenbeispiel():
    # Dieselbe Beschäftigungsmeldung für 1. Januar bis 29. Februar 2016.
    tage = (date(2016, 3, 1) - date(2016, 1, 1)).days
    pfade = ((100000, 120000), (120000, 100000))
    tag = [Fraction(sum(pfad), tage) for pfad in pfade]
    if tag[0] != tag[1] or pfade[0][0] == pfade[1][0]:
        raise ArithmeticError("Die Gegenprobe braucht gleiche Tages- und verschiedene Monatswerte")
    return {"tage": tage, "zeitraumentgelt_cent": sum(pfade[0]),
            "januar_cent": [p[0] for p in pfade], "aus_tageswert_bestimmbar": False}


def bericht():
    plan = json.loads((Path(__file__).resolve().parents[3] / "f1" / "plan.json")
                      .read_text(encoding="utf-8"))
    b, schluss = plan["b_kandidat"], plan["rechtsschluss"]
    r0, r1 = abgabe(800, 100, plan["grenze_cent"])
    ziel = monatsbrutto([850 * 92], vollstaendig=True)
    if (r0, r1, ziel) != (80000, 85000, 78200):
        raise ArithmeticError("Abweichung vom Eröffnungsbeispiel")
    if (historische_eingabe(b, "2013-12-31", "2014-12-01", schluss)
            or historische_eingabe(b, "2013-10-31", "2015-05-11", schluss)
            or monatsbrutto([78200, None], vollstaendig=False) is not None
            or monatsbrutto([], vollstaendig=True, ohne_verdienst=True) != 0):
        raise ArithmeticError("Zeit- oder Vollständigkeitsprüfung fehlgeschlagen")
    return {"benoetigter_interviewmonat": {
                m: folgemonat(m) for m in ("2013-09", b, plan["ziel"])},
            "kunstfall_cent": {"r0": r0, "r1": r1, "ziel": ziel,
                               "fehler_r1": r1 - ziel, "aenderung": ziel - r0},
            "kunstmeldung": gegenbeispiel(), "empirisch": None, "freigabe": False}


if __name__ == "__main__":
    kunstprobe.main()
    print(json.dumps(bericht(), ensure_ascii=False, indent=2))
