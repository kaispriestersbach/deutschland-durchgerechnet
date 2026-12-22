"""Kleine synthetische Grenzfälle für R0. Kein Produktionsmodell und keine Schätzung."""
from decimal import Decimal
from typing import Optional


def wert(profil, regel):
    """Unbekannte Werte und Bandbreiten dürfen nicht still zu Einzelwerten werden."""
    text = profil[regel]["Wert"]
    if text == "?" or " bis " in text:
        raise ValueError(f"{regel} hat keinen einzelnen Zahlenwert")
    return Decimal(text.replace(",", "."))


def geburt(profil, beitraege):
    """Ein Elternkonto und eine Geburt. Rückzahlung und Gutschrift sind Alternativen."""
    if beitraege < 0:
        raise ValueError("Negative Vorleistung")
    if beitraege >= wert(profil, "afd-16.1"):
        return wert(profil, "afd-16.1"), 0
    return 0, wert(profil, "afd-16.2")


def wohnbestand(vorher, freiwillig, vollzogen):
    """Geschlossene Testkohorte mit stabilen IDs. Nur tatsächliche Ausreisen zählen."""
    if freiwillig & vollzogen or not (freiwillig | vollzogen) <= vorher:
        raise ValueError("Ausreise doppelt oder außerhalb der Testkohorte")
    return vorher - freiwillig - vollzogen


def mindestrente(profil, jahre, bisher, *, reihenfolge):
    """Angenommene Monatswerte. Höchste erreichte Stufe, keine Teiljahre."""
    stufen = [wert(profil, f"bsw-30.{i}") for i, grenze in enumerate((15, 30, 40), 1)
              if jahre >= grenze]
    minimum = max(stufen, default=0)
    plus = wert(profil, "bsw-30.4")
    if reihenfolge == "Zuschlag zuerst":
        return max(minimum, bisher + plus)
    if reihenfolge == "Untergrenze zuerst":
        return max(minimum, bisher) + plus
    raise ValueError("Reihenfolge der Rentenregeln fehlt")


def vermoegen(profil, betrag, *, variante):
    """Zwei bewusste Lesarten für einen Bewertungstermin. Keine Ertragsprognose."""
    grenzen = [25_000_000, 100_000_000, 1_000_000_000]
    saetze = [wert(profil, f"bsw-21.{i}") / 100 for i in (1, 2, 3)]
    if variante == "Gesamtwert":
        return betrag * max((s for g, s in zip(grenzen, saetze) if betrag >= g), default=0)
    if variante == "Stufen":
        return sum(max(0, min(betrag, oben) - unten) * s
                   for unten, oben, s in zip(grenzen, grenzen[1:] + [betrag], saetze))
    raise ValueError("Tarifvariante fehlt")


def erwerbsbasis(profil, preis, erwachsene, kinder, *, land_aktiv: Optional[bool]):
    """Ersterwerb, Selbstnutzung, genau ein Kauf. FDP-Variante mit einem Objektfreibetrag."""
    if land_aktiv is None:
        raise ValueError("Länderentscheidung offen")
    union = (erwachsene * wert(profil, "union-20.1") + kinder * wert(profil, "union-20.2")
             if land_aktiv else 0)
    fdp = wert(profil, "fdp-45.5") + kinder * wert(profil, "fdp-45.6")
    return max(0, preis - union), max(0, preis - fdp)


def investition(profil, maschinen, gebaeude):
    """Nur diese zwei Posten, vollständig begünstigte Maschinen, Erstattung ohne Verluste."""
    if min(maschinen, gebaeude) < 0:
        raise ValueError("Negative Investition")
    return {i: maschinen * wert(profil, i) / 100 for i in ("gruene-5.1", "spd-6.1")}


def kind_im_verein(profil, beitrag, *, erstes_jahr):
    """Variante mit Erstattung bis zum Beitrag. Keine Landes- oder Kommunalmittel."""
    if beitrag < 0:
        raise ValueError("Negativer Beitrag")
    bsw = min(beitrag, wert(profil, "bsw-33.1")) if erstes_jahr else 0
    return {"bsw": beitrag - bsw, "linke": wert(profil, "linke-26.1")}


def sprachfoerderung(profil, alter, *, foerderbedarf, bisheriger_beitrag):
    """BSW. Ein Kind vor Schuleintritt. None beim Beitrag steht für keinen Kitaplatz.

    Rückgabe als Testpflicht, zusätzliche Plätze und Ersparnis bei bisherigem Beitrag.
    Keine automatische Zuteilung eines Platzes oder Änderung der Sprachkenntnisse.
    """
    if alter < 0 or (bisheriger_beitrag is not None and bisheriger_beitrag < 0):
        raise ValueError("Negatives Alter oder negativer Beitrag")
    if alter < wert(profil, "bsw-32.3"):
        return False, 0, 0
    if not isinstance(foerderbedarf, bool):
        raise ValueError("Testergebnis offen")
    if not foerderbedarf:
        return True, 0, 0
    if bisheriger_beitrag is None:
        return True, 1, 0
    return True, 0, bisheriger_beitrag - wert(profil, "bsw-32.7")


def kurzstrecke(profil, kilometer, zugstunden):
    """Linke. Eine Verbindung kann beide Kriterien zugleich erfüllen."""
    if min(kilometer, zugstunden) < 0:
        raise ValueError("Negative Strecke oder Dauer")
    return kilometer < wert(profil, "linke-z037052.1") or zugstunden < wert(profil, "linke-z037052.2")


def sportbudget(profil, gewichte):
    """Union. Frei vorgegebene Verteilung des gesamten Budgets über die Wahlperiode."""
    q = profil["union-z061003.1"]
    if q["Zeit"] != "kommende Wahlperiode" or q["Einheit"] != "Milliarde EUR":
        raise ValueError("Bezugszeit oder Einheit geändert")
    gesamt = wert(profil, q["ID"]) * 10**9
    anteile = [Decimal(str(g)) for g in gewichte]
    if sum(anteile) <= 0 or min(anteile) < 0:
        raise ValueError("Ungültige Verteilung")
    return [gesamt * g / sum(anteile) for g in anteile]


def wartezeit_erfuellt(profil, anerkannte_monate):
    """Grüne. Annahme von zwölf anerkannten Monaten je Versicherungsjahr."""
    return anerkannte_monate >= 12 * wert(profil, "gruene-z097012.1")


def unterhaltsvorschuss(profil, vor_anrechnung, kindergeld):
    """Grüne. Ein Kind. Im Test bleibt der Anspruch mindestens null."""
    if min(vor_anrechnung, kindergeld) < 0:
        raise ValueError("Negative Leistung")
    return max(0, vor_anrechnung - kindergeld * wert(profil, "gruene-z083005.1") / 100)


def co2_preis(profil, jahr, *, angenommen=None):
    """SPD. Nur den beschriebenen Preis und die Obergrenze prüfen, keine Prognose."""
    if str(jahr) == profil["spd-z034003.1"]["Zeit"] and angenommen is None:
        return wert(profil, "spd-z034003.1")
    if (str(jahr) == profil["spd-z034003.2"]["Zeit"] and angenommen is not None
            and 0 <= angenommen <= wert(profil, "spd-z034003.2")):
        return angenommen
    raise ValueError("Preisannahme fehlt, überschreitet die Grenze oder passt nicht zum Jahr")
