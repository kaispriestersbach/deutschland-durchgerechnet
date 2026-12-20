"""F1 · Reine Kunstprobe zu Abschnitt 7. Keine Dateien oder Personendaten einlesen."""
from typing import Optional, Tuple


def fehler(kontrast: int, drift: int, uebertragung: int,
           modell: int, referenz: int) -> Tuple[int, int, int]:
    """Alle Argumente in Cent je Ausgangsperson und Monat."""
    wirkung = kontrast - drift + uebertragung
    return wirkung, abs(modell - wirkung), abs(referenz - wirkung)


def demo_urteil(faelle: Tuple[Tuple[int, int, int], ...],
                toleranz: Optional[int], mindestvorteil: Optional[int],
                *, geeignet: bool) -> str:
    """Nur für eine vollständige endliche Liste erfundener Szenarien."""
    if not geeignet or not faelle or toleranz is None or mindestvorteil is None:
        return "nicht prüfbar"
    if min(toleranz, mindestvorteil) < 0:
        raise ValueError("Negative Prüfgrenze")
    passt = [m <= toleranz and r - m >= mindestvorteil for _, m, r in faelle]
    if all(passt):
        return "erfüllt"
    return "unentschieden" if any(passt) else "verfehlt"


def main() -> None:
    print("Nur erfundene Beispiele. Keine Prüfung der Reformwirkung.")
    szenarien = ((0, 0), (0, 1000), (-500, 1000))
    faelle = tuple(fehler(2500, d, s, 2500, 4500) for d, s in szenarien)
    if faelle != ((2500, 0, 2000), (3500, 1000, 1000), (4000, 1500, 500)):
        raise ArithmeticError("Abweichung von der Tabelle in Abschnitt 7")
    print("Werte in Cent. Drift | Übertragung | Wirkung | Modellfehler | Referenzfehler")
    for (d, s), (w, m, r) in zip(szenarien, faelle):
        print(d, s, w, m, r, sep=" | ")
    # Reine Testgrenzen für Verzweigungen. Keine fachlichen Schwellen.
    for daten, tol, vorteil, ok, erwartet in (
        (faelle, None, 0, True, "nicht prüfbar"),
        (faelle, 1000, None, True, "nicht prüfbar"),
        (faelle, 1000, 0, False, "nicht prüfbar"),
        ((), 1000, 0, True, "nicht prüfbar"),
        (faelle[:2], 1000, 0, True, "erfüllt"),
        (faelle, 1000, 0, True, "unentschieden"),
        (faelle[1:], 1000, 1, True, "verfehlt"),
    ):
        if demo_urteil(daten, tol, vorteil, geeignet=ok) != erwartet:
            raise ArithmeticError("Abweichung von der Entscheidungsregel")
    print("Tabelle und sieben Entscheidungsfälle geprüft. Empirische Freigabe offen.")


if __name__ == "__main__":
    main()
