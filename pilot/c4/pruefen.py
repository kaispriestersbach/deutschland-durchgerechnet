"""C4 · Soll/Ist-Abgleich und transportables Prüfpaket der synthetischen Fälle."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))

from forschung.p10.validierung import verfuegbar
from pilot.c1 import pruefen as c1
from pilot.c1.rechnung import bilanz, buchen
from pilot.c4.varianten import (RAHMEN, SCHLUSS, b1_abgleich, gleich, handwert, matrix,
                                paarpruefung, regeln, struktur, zusammenfassung)

DATEIEN = (
    "forschung/p03/katalog.json", "forschung/p09/vertrag.json", "forschung/p10/matrix.json",
    "forschung/p10/validierung.py", "forschung/p12/entscheidung.json",
    "pilot/a2/register.json", "pilot/b1/faelle.py", "pilot/b1/kern.py",
    "pilot/b2/soll.py", "pilot/b2/pruefen.py", "pilot/b2/adapter.py",
    "pilot/b2/freigabeliste.json", "pilot/b4/faelle.json", "pilot/b4/faelle.py",
    "pilot/c1/rechnung.py", "pilot/c1/pruefen.py", "pilot/c2/varianten.json", "pilot/c2/pruefen.py",
    "pilot/c4/varianten.py", "pilot/c4/referenzen.json", "pilot/c4/pruefen.py",
    "pilot/c4/README.md", "pilot/test_c4.py",
)


def lade(pfad):
    return json.loads((ROOT / pfad).read_text(encoding="utf-8"))


def historisch(katalog, quelle, fassung, publiziert):
    """Erstverfügbarkeit aus der festgehaltenen Fassung hat Vorrang vor Datensatzangaben."""
    beleg = katalog["quellen"][quelle]
    gleich(katalog["historischer_stichtag"], SCHLUSS, "Wissensgrenze")
    gleich(fassung, beleg["welle"], "Fassung")
    gleich(publiziert, beleg["verfuegbar_ab"], "Publikationsdatum laut P03")
    if not verfuegbar(publiziert, SCHLUSS):
        raise ValueError("C4 · Fassung zu spät oder Erstverfügbarkeit unbekannt")


def sperre(name, grund, funktion, *argumente):
    try:
        funktion(*argumente)
    except ValueError as exc:
        if grund not in str(exc):
            raise
        return {"probe": name, "soll": "gesperrt", "ist": "gesperrt", "grund": str(exc)}
    raise ValueError(f"C4 · erwartete Sperre fehlt · {name}")


def sperrproben(plan):
    gemeinsam = dict(RAHMEN, donnerstag_zu=False)
    proben = []
    for feld, fremd in (("informationsschluss", "2025-02-23"), ("monat", "2027-02"),
                        ("montag", "2026-07-13"), ("ausgangsgruppe", "nur Weiterbeschäftigte"),
                        ("verdienst", "Netto in Cent je Monat"), ("index", 101),
                        ("donnerstag_zu", True)):
        grund = "gemeinsamer Schock" if feld == "donnerstag_zu" else feld
        proben.append(sperre(feld, grund, paarpruefung, gemeinsam, {**gemeinsam, feld: fremd}))
    proben.append(sperre("Basis mit Schließtag", "widersprüchliche Basisregeln",
                         regeln, "Basis", 100, True, True))
    journal = buchen(plan)
    doppelt = [z for z in journal if z[0] == "zuschuss"]
    proben.append(sperre("doppelter Zuschuss", "doppelte", bilanz, plan, journal + doppelt))
    proben.append(sperre("fehlende Gegenbuchung", "unvollständig", bilanz, plan, journal[:-1]))
    katalog = lade("forschung/p03/katalog.json")
    quellen = katalog["quellen"]
    historisch(katalog, "WG", quellen["WG"]["welle"], "2024-09-30")
    for quelle, stand, grund in (("SOEP", "2025-02-21", "Publikationsdatum"),
                                  ("SOEP", "2025-06-27", "zu spät"), ("VE", None, "unbekannt")):
        proben.append(sperre(f"{quelle} / {stand}", grund, historisch, katalog, quelle,
                             quellen[quelle]["welle"], stand))
    from pilot.c2 import pruefen as c2
    konflikt = c2.lade()
    konflikt["felder"]["spd-arbeit"]["dissens"] = "ungeklärt"
    proben.append(sperre("Simulierter Dissens", "ungeklärter Widerspruch",
                         c2.freigabe, konflikt, "spd-arbeit"))
    return proben


def c2_sperren():
    from pilot.c2 import pruefen as c2
    daten = c2.lade()
    c2.pruefe(daten)
    gleich(daten["informationsschluss"], SCHLUSS, "C2-Wissensstand")
    gleich(len(daten["felder"]), 21, "C2-Felder")
    pruefungen = []
    for feld in sorted(daten["felder"]):
        for zweck, grund in (("regel", "unabhängige Bewertungen"),
                             ("historisch", "Erstverfügbarkeit"),
                             ("saldo", "Finanzierung")):
            try:
                c2.freigabe(daten, feld, zweck=zweck)
            except ValueError as exc:
                if not str(exc).startswith("C2 ·") or grund not in str(exc):
                    raise
                pruefungen.append({"feld": feld, "zweck": zweck, "soll": "gesperrt",
                                    "ist": "gesperrt", "grund": str(exc)})
            else:
                raise ValueError(f"C4 · neue Freigabe erfordert eigenen Prüfstand · {feld}")
    return pruefungen


def finanzierung(ref, arme):
    reihen = []
    for arm, soll in ref["finanzierung_delta_cent"].items():
        delta = arme[arm]["delta_jahr"]
        ist = [delta[k] for k in ("haushalt_cent", "staat_cent", "fondsmitglied_cent", "buchkauf_cent")]
        gleich(ist, soll, f"C1 · H04 · {arm}")
        gleich(sum(ist), 0, "C1 · Jahresbilanz")
        reihen.append({"arm": arm, "soll": soll, "ist": ist})
    return {"profil": "H04", "jahr": 2026, "einheit": "Änderung in Cent zum Basisjahr",
            "konten": ["Haushalt", "Staat", "Fondsmitglied", "Buchhandel"], "arme": reihen}


def bericht():
    p10 = lade("forschung/p10/matrix.json")
    exakt = {x["id"]: [x["mindestdifferenz"], x["toleranz"]] for x in p10["tests"]
             if x["id"] in {"GELD", "ZEIT", "BILANZ"}}
    gleich(exakt, {"GELD": [0, 0], "ZEIT": [0, 0], "BILANZ": [0, 0]}, "P10-Toleranzen")
    ref = lade("pilot/c4/referenzen.json")
    basis, normal = matrix(ref)
    basis_zu, gemeinsam = matrix(ref, True)
    schwelle, spannen = zusammenfassung(normal)
    schwelle_zu, spannen_zu = zusammenfassung(gemeinsam)
    gleich(schwelle, schwelle_zu, "Stundenschwelle unter gemeinsamem Schock")
    plaene = b1_abgleich(basis, normal)
    konten = c1.pruefe(c1.bericht())
    gleich(konten["informationsschluss"], SCHLUSS, "C1-Wissensstand")
    arme = konten["paare"]["H04"]
    plan = arme["offen"]["monate"][6]["zahlungen_cent"]
    return {
        "fassung": "C4.1", "stand": "2026-12-20", "art": "synthetische Entwicklungsfälle",
        "rahmen": RAHMEN.copy(), "aussenpfad": konten["vertrag"]["aussenpfad"],
        "basis": basis, "soll_basis": handwert(ref, "Basis", 100, False, True, False),
        "matrix": normal, "bereiche": spannen, "schwelle_stunden": schwelle,
        "schock": gemeinsam, "schock_basis": basis_zu, "schock_bereiche": spannen_zu,
        "soll_schock_basis": handwert(ref, "Basis", 100, False, True, True),
        "struktur": struktur(ref, plaene), "finanzierung": finanzierung(ref, arme),
        "sperrproben": sperrproben(plan), "c2": c2_sperren(), "p10": exakt,
        "stichprobenunsicherheit": None, "wahrscheinlichkeiten": None, "netto_cent": None,
        "hochrechnung": False, "pilotfreigabe": False, "unabhaengige_pruefung": False,
        "sha256": {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in DATEIEN},
    }


def pruefe(daten):
    for feld in ("matrix", "schock"):
        gleich(len(daten[feld]), 80, feld + " · Fallzahl")
        for i, z in enumerate(daten[feld]):
            gleich(z["ist"], z["soll"], f"{feld} · Zeile {i+1}")
    gleich(daten["schwelle_stunden"], 90, "Lohnschwelle")
    neu = bericht()
    gleich(sorted(daten), sorted(neu), "Berichtsfelder")
    for feld in neu:
        gleich(daten[feld], neu[feld], f"Wiederholung · {feld}")
    return daten


def ausgabe(daten):
    return json.dumps(daten, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def paket(ziel, daten):
    """Nur die aufgelisteten Dateien, keine Verzeichnissuche und kein Überschreiben."""
    pruefe(daten)
    inhalt = {pfad: (ROOT / pfad).read_bytes() for pfad in DATEIEN}
    for name, roh in inhalt.items():
        gleich(sha256(roh).hexdigest(), daten["sha256"][name], name)
    inhalt["protokoll.json"] = ausgabe(daten).encode("utf-8")
    with ZipFile(ziel, "x") as archiv:
        for name, roh in sorted(inhalt.items()):
            archiv.writestr(ZipInfo(name), roh)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    option = parser.add_mutually_exclusive_group()
    option.add_argument("--json", action="store_true", help="Prüfprotokoll als JSON")
    option.add_argument("--paket", type=Path, help="Neues ZIP mit Code, Eingaben, Tests und Protokoll")
    option.add_argument("--vergleich", type=Path, help="Gespeichertes Protokoll vollständig nachrechnen")
    args = parser.parse_args()
    daten = pruefe(json.loads(args.vergleich.read_text(encoding="utf-8")) if args.vergleich else bericht())
    if args.paket:
        paket(args.paket, daten)
    if args.json:
        print(ausgabe(daten), end="")
    else:
        print(f"80 Paare je Außenlage · Schwelle {daten['schwelle_stunden']} Stunden · "
              f"{len(daten['sperrproben'])} Sperrproben und {len(daten['c2'])} C2-Sperren bestätigt.")
        print("Spannen ohne gemeinsamen Ausfall", daten["bereiche"])


if __name__ == "__main__":
    main()
