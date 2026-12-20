"""Prüft die Arbeitsunterlagen. Eine Prüfung erteilt keine fachliche Freigabe."""

from datetime import date
import json
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent


def zeitlich_zulaessig(verfuegbar_ab, informationsschluss):
    """Prüft die Veröffentlichung der konkreten Fassung, auch bei Rückwirkung."""
    if not verfuegbar_ab:
        return False
    return date.fromisoformat(verfuegbar_ab) <= date.fromisoformat(informationsschluss)


def pruefe_rollen(rollen):
    """Prüft strukturelle Konflikte einer konkreten Besetzung anhand der Kürzel."""
    if set(rollen) != set("LABDTZU"):
        raise ValueError("P01 · Rollen unvollständig")
    # Abgleich innerhalb dieses Vorgangs. U und L sind jeweils unabhängig
    # von den übrigen Rollen. Die drei Sichtungsrollen sind einzeln zu besetzen.
    for gruppe in ("LUABD", "LUT", "LUZ"):
        besetzt = [rollen[k] for k in gruppe if rollen[k]]
        if len(set(besetzt)) != len(besetzt):
            raise ValueError(f"P01 · Rollenkonflikt in {gruppe}")


def pruefe():
    auftrag = json.loads((HERE / "register.json").read_text(encoding="utf-8"))
    basis = json.loads((HERE.parent / "register.json").read_text(encoding="utf-8"))
    tag = auftrag["historischer_stichtag"]
    if tag != basis["historischer_stichtag"] or tag != "2025-02-22":
        raise ValueError("P01 · falscher historischer Informationsschluss")
    if set(auftrag["programme"]) != {"AfD", "BSW", "CDU/CSU", "Die Linke", "FDP", "Grüne", "SPD"}:
        raise ValueError("P01 · Programmauswahl prüfen")
    if len(auftrag["programme"]) != 7 or sorted(auftrag["themen"]) != ["Arbeit", "Familie", "Wohnen"]:
        raise ValueError("P01 · sieben Programme mit je drei Themen erwartet")
    rollen = auftrag["rollen"]
    besetzung = {k: v["besetzung"] for k, v in rollen.items()}
    pruefe_rollen(besetzung)
    for k, eintrag in rollen.items():
        ersatz = eintrag["vertretung"]
        if ersatz:
            if ersatz == besetzung[k]:
                raise ValueError(f"P01 · Selbstvertretung bei {k}")
            pruefe_rollen({**besetzung, k: ersatz})
    if auftrag["status"] == "Entwurf" and (auftrag["entscheidungen"] or auftrag["auftrag_abgezeichnet"]):
        raise ValueError("P01 · Entwurf und echte Entscheidungen getrennt halten")

    # Datenherkunft siehe README. Gleiches Bezugsjahr, andere Informationsstände.
    for quelle, schluss, erwartet in [
        (auftrag["auswahl_veroeffentlicht"], tag, False),
        (None, tag, False),
        (tag, tag, True),
        ("2024-12-05", "2024-07-01", False),
        ("2024-12-05", tag, True),
    ]:
        if zeitlich_zulaessig(quelle, schluss) != erwartet:
            raise ValueError(f"P01 · Zeitprüfung {quelle} zum {schluss} fehlgeschlagen")

    # Unabhängig nachrechenbare Größen aus den beiden konstruierten Streitfällen.
    monat_cent = 100 * (1500 - 1350)
    if [monat_cent * n for n in (0, 3, 12)] != [0, 45000, 180000]:
        raise ValueError("P01 · Zeitvarianten des Lohnbeispiels")
    normal = NormalDist()
    halbbreite90 = normal.inv_cdf(0.95)
    if not (halbbreite90 * 0.03 < 0.10 < halbbreite90 * 0.12):
        raise ValueError("P01 · Äquivalenzgegenprobe")
    if round(normal.inv_cdf(0.975) * 0.12, 3) != 0.235 or round(halbbreite90 * 0.12, 3) != 0.197:
        raise ValueError("P01 · Intervalle des Nullbefunds")
    print(f"P01 · 21 Themenfelder vorgesehen, {sum(not p for p in besetzung.values())} Rollen vakant. "
          "Zeitgrenzen und zwei Übungsfälle geprüft.")


if __name__ == "__main__":
    pruefe()
