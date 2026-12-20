"""B3 · Karten mit Originalbefunden verknüpfen, keine Übertragung auf den Modellhaushalt."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FORSCHUNG = ROOT / "forschung"


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"B3 · {grund}")


def lesen(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"))


def lade():
    return lesen(HERE / "karten.json")


def belege():
    daten = lesen(HERE / "ergaenzungen.json")
    for datei in ("lohn", "betreuung", "weitere"):
        for q in lesen(FORSCHUNG / f"p05/{datei}.json"):
            if q["id"] in {"Q25", "Q26", "Q27", "Q37", "Q38", "Q39", "N03"}:
                daten[q["id"]] = q
            if q["id"] == "Q35":
                # Die spätere Publikation samt Schätzern bleibt aus der Wahlansicht heraus.
                daten["Q35a"] = dict(q, id="Q35a", jahr="2024", links=[q["links"][-1]],
                    fundstelle="IZA DP 17575, Dezember 2024, Tabelle B1, Spalten 1–3",
                    fallzahl="65.609.448 Beobachtungen zu 9.166.856 Beschäftigten",
                    schaetzer="Wachstum Monatsbrutto Oktober/Juli minus September/Juni, 0,0489 − 0,0035 = 0,0454.",
                    unsicherheit="Kovarianz der beiden Tabellenzeilen fehlt für eigene Differenzbildung der Varianz.",
                    gegenprobe="Derselbe Kontrast für Stunden −0,0111. Keine unabhängige zweite Stichprobe.",
                    uebertragung="Kurzfristiger Kontrast bei Verbleib. Keine L1-Messung mit Abgängen.",
                    finanzierung="Für diese Arbeitsfassung separat zu prüfen.",
                    ueberschneidung="Verdiensterhebung 2022, keine getrennte Zählung weiterer Fassungen.")
    # Für Q26 stammen Zahlen und Design aus dem IAB-Papier, nicht aus dem Artikel.
    daten["Q26"].update(jahr="2016", links=[daten["Q26"]["links"][1]])
    return daten


def pruefe(daten):
    fordere(daten["voten"] == dict.fromkeys("ABDUL") and daten["freigabe"] is False,
            "Unabhängige Voten oder Beschluss fehlen")
    fordere(daten["historischer_stichtag"] == "2025-02-22", "Informationsschluss")
    fordere(set(daten["karten"]) == {"lohn", "betreuung"}, "Kartenpaar")
    quellen = belege()
    verwendet = set()
    for fall, karte in daten["karten"].items():
        for b in karte["befunde"]:
            fordere(b["status"] == "gesperrt" and b["parameter"] is None, "Wirkung gesperrt")
            fordere(b["grenze"].strip() and b["quelle"] in quellen, "Beleg oder Grenze fehlt")
            verwendet.add(b["quelle"])
            q = quellen[b["quelle"]]
            for feld in ("population", "vergleich", "zeitraum", "design", "ziel", "schaetzer",
                         "unsicherheit", "risiken", "uebertragung", "gegenprobe", "fundstelle",
                         "links", "finanzierung", "fallzahl", "ueberschneidung"):
                fordere(q[feld] and q["parameter"] is None, f"Beleg prüfen · {feld}")
    fordere(verwendet == set(quellen), "Unvollständige Evidenz")
    fordere(json.dumps(daten, sort_keys=True) == json.dumps(lade(), sort_keys=True), "Abweichung zur Fassung")
    for datei, erwartet in lesen(HERE / "belegstand.json").items():
        fordere(sha256((ROOT / datei).read_bytes()).hexdigest() == erwartet, f"Fassung prüfen · {datei}")


def sicht(daten, modus="wahl"):
    pruefe(daten)
    fordere(modus in ("wahl", "aktuell"), "Unbekannter Zeitstand")
    quellen = belege()
    # Eine Jahresangabe im Stichtagsjahr reicht für die damalige Verfügbarkeit nicht.
    grenze = 2024 if modus == "wahl" else 2026
    return {fall: sorted({b["quelle"] for b in karte["befunde"]
                         if int(quellen[b["quelle"]]["jahr"]) <= grenze})
            for fall, karte in daten["karten"].items()}


def parameter(daten, fall, pfade):
    """Einen Buchungsversuch gegen P06 prüfen. Kein Zahlenpfad ist freigegeben."""
    pruefe(daten)
    fordere(fall in daten["karten"] and type(pfade) is list and pfade, "Fall oder Wege fehlen")
    modell = daten["karten"][fall]["modellfall"]
    faelle = lesen(FORSCHUNG / "p06/register.json")["faelle"]
    wege = {p["id"]: p for p in faelle[modell]["pfade"]}
    fordere(all(p in wege for p in pfade), "Fremder Pfad")
    fordere(len(set(pfade)) == len(pfade), "Doppelzählung desselben Pfades")
    for p in pfade:
        if wege[p]["art"] == "Gesamt":
            fordere(len(pfade) == 1, "Doppelzählung von Gesamtwirkung und weiteren Pfaden")
    raise ValueError("B3 · Übertragung auf den Modellfall gesperrt")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stand", choices=("wahl", "aktuell"), default="wahl")
    args = parser.parse_args()
    print(json.dumps({"quellen": sicht(lade(), args.stand), "stand": args.stand,
                      "parameter": None, "freigabe": False}, ensure_ascii=False, indent=2))
