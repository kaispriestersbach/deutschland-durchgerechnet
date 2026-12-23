"""P11 · Reproduzierbare Gegenbeispiele und Inhaltsabgleich ohne Freigabepfad."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parent))

from p01.pruefung import zeitlich_zulaessig
from p04.messung import monatsbrutto
from p06.pruefen import kapazitaet
from p09.modell import abrechnen, lauf, vergleich


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"P11 · {grund}")


def lade(pfad):
    return json.loads((HERE.parent / pfad).read_text(encoding="utf-8"))


def pruefe_kohorte(faelle):
    fordere(set(faelle) == {"weiter", "ohne", "unbekannt"}, "Ausgangsgruppe verkleinert")
    fordere(faelle["weiter"] == 150000 and faelle["ohne"] == 0
            and faelle["unbekannt"] is None, "Ausfall und Nullverdienst verwechselt")


def pruefe_verbund(orte, ergebnis, probe):
    grenze = kapazitaet(probe["zusagen"], probe["besetzbar"], probe["verluste"])
    fordere(orte == ((0, 4), (12, 0)) and ergebnis["netto_plaetze"] == grenze
            == probe["obergrenze"] == 8 and ergebnis["dritte"] == 1200,
            "Abgänge oder Betreuungszeit Dritter fehlen")


def studienhinweis(karte, blatt):
    fordere(karte["id"] == "Q27" and "Eltern" in karte["population"]
            and karte["ziel"].startswith("S1,") and karte["parameter"] is None,
            "Ursprünglicher Befund oder Sperre fehlt")
    fordere(blatt["id"] == "S1" and blatt["einheit"] == "erwachsene Person"
            and blatt["wirkung"] == "gesperrt", "Zielgruppe oder Aussage unzulässig")
    return {k: karte[k] for k in ("id", "population", "ziel", "schaetzer",
                                  "unsicherheit", "uebertragung")}


def zeitfenster(datum, schluss):
    if not datum:
        return "ungeklärt"
    return "historisch" if zeitlich_zulaessig(datum, schluss) else "Gegenprüfung"


def blindprobe(auftrag):
    # Die Zuordnung wird vor der Auswertung abgetrennt.
    regel = auftrag["regel"]
    vorher, nachher, minuten = regel
    return (regel, "nur Rechentest", abrechnen(minuten, nachher) - abrechnen(minuten, vorher))


def namenswechsel(namen, regel, auswerten=blindprobe):
    fordere(len(set(namen)) == len(namen) == 7, "Programmauswahl unvollständig")
    # Jede identische Karte erhält einmal jeden Namen und einmal keinen.
    for name in [None] + namen:
        wert = auswerten({"name": name, "regel": regel})
        fordere(wert == ((1350, 1500, 6000), "nur Rechentest", 15000),
                "Regel, Evidenzstatus oder Ergebnis abweichend")


def gegenproben():
    pruefe_kohorte({"weiter": monatsbrutto([150000], vollstaendig=True),
                    "ohne": monatsbrutto([], vollstaendig=True, ohne_verdienst=True),
                    "unbekannt": monatsbrutto([], vollstaendig=False)})
    vertrag = lade("p09/vertrag.json")
    orte = tuple(lauf(vertrag, arm, "bestand")[6]["bestand"] for arm in ("basis", "reform"))
    pruefe_verbund(orte, vergleich(vertrag, "bestand"), lade("p06/register.json")["kapazitaetsprobe"])

    karte, = [k for k in lade("p05/betreuung.json") if k["id"] == "Q27"]
    blaetter = {b["id"]: b for b in lade("p07/messblaetter.json")["messblaetter"]}
    hinweis = studienhinweis(karte, blaetter["S1"])
    fordere(all(hinweis.values()), "Unvollständiger Studienhinweis")
    for ziel in ("K1", "K3"):
        try:
            studienhinweis(karte, blaetter[ziel])
        except ValueError:
            continue
        raise ValueError(f"P11 · Übernahme auf {ziel} nicht gesperrt")

    auftrag = lade("p01/register.json")
    datum = lade("p03/katalog.json")["quellen"]["SOEP"]["verfuegbar_ab"]
    schluss = auftrag["historischer_stichtag"]
    fordere(datum == "2025-06-27" and schluss == "2025-02-22"
            and zeitfenster(datum, schluss) == "Gegenprüfung", "Spätere Quelle im Wahlvergleich")
    g = vertrag["gemeinsam"]
    namenswechsel(auftrag["programme"], (g["stundenlohn_cent"],
                  vertrag["regeln"]["reform"]["untergrenze_cent"], g["bezahlte_minuten"]))
    return hinweis


# Explizite Liste. Keine Suche nach beliebigen Dateien im Arbeitsverzeichnis.
UNTERLAGEN = {
    "p01": ("L", "protokoll.md pruefung.py register.json streitfaelle.md"),
    "p02": ("T", "modelle.json probe.py requirements.txt"),
    "p03": ("Z", "katalog.json pruefen.py"),
    "p04": ("A", "betreuung.md lohn.md messung.py pruefen.py technik.json versionen.json"),
    "p05": ("A/B", "betreuung.json datenbanken.json lohn.json pruefen.py suche.py "
                    "volltext.md volltext.py websuche.json weitere.json zuordnung.json"),
    "p06": ("A", "diagramme.md pruefen.py register.json"),
    "p07": ("A/Z", "beispiel.json diagnose.py messblaetter.json messung.py planung.md planung.py pruefen.py"),
    "p08": ("A", "pruefen.py umsetzung.json"),
    "p09": ("T", "modell.py pruefen.py vergleich.py vertrag.json"),
    "p10": ("A/T", "matrix.json pruefen.py validierung.py"),
    "p11": ("T", "pruefen.py votum.md export.py"),
}
TESTS = "04 05 05_volltext 06 07 07_planung 08 09 09_ausgabe 10 11 11_export"


def auswahl():
    # Versionierter Auszug. Niemals ganze Arbeitsordner oder lokale Läufe exportieren.
    yield "forschung/p11/zusatz.txt", "T"
    for zeile in (HERE / "zusatz.txt").read_text(encoding="utf-8").splitlines():
        rolle, pfad = zeile.split()
        fordere(rolle in ("A", "Z", "T", "L") and ".." not in Path(pfad).parts and
                (pfad in ("demo.html", "assets/demo.css", "assets/projekt.css", "pilot/a2/register.json")
                 or pfad.startswith(("forschung/machbarkeit/", "forschung/programmauftrag/",
                                     "forschung/test_", "forschung/p11/"))), "Paketpfad")
        yield pfad, rolle
    for name in ("Entwicklungsplan.md", "Konzept.md", "Entwicklungsplan-0.3.md",
                 "Entwicklungsplan-0.3.1.md", "Konzept-0.3.md", "Phase-0.md", "quellen.json"):
        yield "konzept/" + name, "L"
    yield "forschung/register.json", "L"
    yield "forschung/testdaten.py", "T"
    for paket, (rollen, dateien) in UNTERLAGEN.items():
        for name in ["README.md"] + dateien.split():
            yield f"forschung/{paket}/{name}", rollen
    for test in TESTS.split():
        yield f"forschung/test_p{test}.py", "T"


def kanonisch(wert):
    return json.dumps(wert, sort_keys=True, ensure_ascii=False,
                      allow_nan=False, separators=(",", ":")).encode("utf-8")


def manifest(root=ROOT):
    dateien = {}
    for pfad, rollen in sorted(auswahl()):
        datei = root / pfad
        fordere(datei.resolve() == datei and datei.is_file() and datei.stat().st_size,
                f"Unterlage fehlt, ist leer oder verlinkt · {pfad}")
        dateien[pfad] = {"rolle": rollen, "sha256": sha256(datei.read_bytes()).hexdigest()}
    daten = {"fassung": 5, "stand": "2026-12-23", "status": "ungeprüft",
             "externes_votum": None, "freigabe": False, "dateien": dateien}
    return {**daten, "paket_sha256": sha256(kanonisch(daten)).hexdigest()}


def abgleichen(ist, soll):
    fordere(kanonisch(ist) == kanonisch(soll),
            "Paket weicht ab. Änderungen und Prüfstatus vor neuer Übergabe klären.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modus = parser.add_mutually_exclusive_group()
    modus.add_argument("--einfrieren", action="store_true")
    modus.add_argument("--gegenproben", action="store_true")
    args = parser.parse_args()
    hinweis = gegenproben()
    if args.gegenproben:
        print(json.dumps(hinweis, ensure_ascii=False, indent=2))
    else:
        paket = manifest()
        ziel = HERE / "paket.json"
        if args.einfrieren:
            fordere(not ziel.is_symlink(), "Verlinktes Manifest")
            if ziel.exists():
                alt = lade("p11/paket.json")
                fordere(alt.get("freigabe") is False and alt.get("externes_votum", False) is None
                        and alt.get("status") == "ungeprüft", "Fachvotum oder Statusänderung nicht überschreiben")
            ziel.write_text(json.dumps(paket, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        fordere(ziel.is_file() and not ziel.is_symlink(), "Manifest fehlt oder ist verlinkt")
        abgleichen(lade("p11/paket.json"), paket)
        print(f'{len(paket["dateien"])} Dateien · {paket["paket_sha256"]}')
    print("P11 · 5 technische Gegenproben bestanden. Fachlich ungeprüft.")


if __name__ == "__main__":
    main()
