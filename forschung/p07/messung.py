"""Synthetische Messproben, ohne Mikrodaten und ohne Modellparameter."""

from math import ceil, isfinite
from statistics import NormalDist

from p04.messung import minuten


def personenzeit(vorher, nachher):
    """Ersparte Hilfezeit am gleichen Wochentag, pro Person über alle Kinder.

    Je Personenkennung eine Liste von Zeitfenstern. [] bestätigt keine Hilfe.
    Fehlender Eintrag oder None bleibt unbekannt. Keine automatische freie Zeit.
    """
    ergebnis = {}
    for person in sorted(vorher.keys() | nachher.keys()):
        alt, neu = vorher.get(person), nachher.get(person)
        a = minuten(alt) if alt is not None else None
        b = minuten(neu) if neu is not None else None
        ergebnis[person] = None if a is None or b is None else len(a) - len(b)
    return ergebnis


def tageskonto(aktivitaeten):
    """Nur 24-Stunden-Tage. Keine automatische Zuteilung von Restzeiten."""
    if set(aktivitaeten) != {f"Z{i}" for i in range(1, 7)}:
        raise ValueError("Je einmal Z1 bis Z6 erforderlich")
    erfasst = set()
    konto = {}
    for art, zeiten in aktivitaeten.items():
        if zeiten is None:
            raise ValueError("Fehlende Hauptaktivität")
        belegt = minuten(zeiten)
        if erfasst & belegt:
            raise ValueError("Doppelte Hauptaktivität")
        erfasst.update(belegt)
        konto[art] = len(belegt)
    if len(erfasst) != 1440:
        raise ValueError("Unvollständiger Tag")
    return konto


def entbehrung(kriterien):
    """S7 erst nach Alters- und Haushaltszuordnung. Fehlende Kriterien begrenzen."""
    if len(kriterien) != 13 or any(x is not None and type(x) is not bool for x in kriterien):
        raise ValueError("13 Kriterien mit True, False oder None nötig")
    sicher = sum(x is True for x in kriterien)
    moeglich = sicher + sum(x is None for x in kriterien)
    if sicher >= 7:
        return True
    if moeglich < 7:
        return False
    return None


def orientierung(halbbreite, streuung):
    """95-%-Normalapproximation des Stichprobenumfangs für unabhängige Werte."""
    for x in (halbbreite, streuung):
        if type(x) not in (int, float) or not isfinite(x) or x <= 0:
            raise ValueError("Positive endliche Präzision und Streuung angeben")
    return ceil((NormalDist().inv_cdf(0.975) * streuung / halbbreite) ** 2)
