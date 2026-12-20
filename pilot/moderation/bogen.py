"""Übernahme gemeinsam geprüfter Fragensummen ohne Speicherung von Einzelprofilen."""
import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
from pilot.d1 import pruefen as d1


def extern(pfad):
    ort = pfad.resolve()
    d1.fordere(ort != ROOT and ROOT not in ort.parents, "Geschützten Ort außerhalb des Projekts wählen")
    return ort


def kontext(plan, serie):
    bericht = d1.auswerten(serie, plan)
    korrekturen = bericht["nacharbeit"]
    runden = serie["runden"]
    for runde in runden:
        date.fromisoformat(runde["monat"] + "-01")
    if korrekturen:
        vorher = plan["staende"][runden[-1]["material"]]
        aktuell = plan["staende"][plan["aktuell"]]
        for frage in korrekturen:
            feld = "karte_sha256" if frage == "verfahren" else "html_sha256"
            d1.fordere(vorher[feld] != aktuell[feld], "Nacharbeit vor neuer Runde versionieren")
    # Keine alten Antworten in den Bogen aufnehmen.
    serienbytes = json.dumps(serie, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return {"stand": plan["aktuell"], "material": plan["staende"][plan["aktuell"]],
            "nummer": len(runden) + 1, "leitfaden": plan["leitfaden_sha256"],
            "vorher_sha256": sha256(serienbytes).hexdigest(),
            "nacharbeit": list(korrekturen), "fragen": plan["fragen"],
            "personen": d1.ANZAHL, "ziel": d1.ZIEL,
            "fruehestens": runden[-1]["monat"] if runden else None}


def seite(plan, serie):
    daten = json.dumps(kontext(plan, serie), ensure_ascii=False).replace("<", r"\u003c")
    return (HERE / "vorlage.html").read_text(encoding="utf-8").replace("__PLAN__", daten)


def uebernehmen(plan, serie, daten):
    kon = kontext(plan, serie)
    d1.struktur(daten, ("bezug", "runde"))
    d1.fordere(json.dumps(daten["bezug"], sort_keys=True) == json.dumps(kon, sort_keys=True),
               "Andere Serie oder anderer Plan")
    runde = daten["runde"]
    d1.struktur(runde, d1.vorlage(plan, kon["nummer"]))
    d1.fordere(runde["material"] == kon["stand"], "Andere Materialfassung")
    neu = dict(serie, runden=serie["runden"] + [runde])
    ergebnis = d1.auswerten(neu, plan)
    date.fromisoformat(runde["monat"] + "-01")
    return neu, ergebnis


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bisher", type=Path, help="Letzte extern gesicherte Serie")
    modus = parser.add_mutually_exclusive_group(required=True)
    modus.add_argument("--bogen", type=Path, help="Neuer lokaler HTML-Bogen")
    modus.add_argument("--uebernehmen", type=Path, help="Exportierte Rundensummen")
    parser.add_argument("--ziel", type=Path, help="Neue externe Gesamtdatei")
    args = parser.parse_args()
    if bool(args.uebernehmen) != bool(args.ziel):
        parser.error("--uebernehmen und --ziel gemeinsam angeben")
    plan = d1.pruefplan()
    serie = d1.lade(extern(args.bisher) if args.bisher else d1.HERE / "erhebung.json")
    if args.bogen:
        text = seite(plan, serie)
        with extern(args.bogen).open("x", encoding="utf-8") as datei:
            datei.write(text)
    else:
        neu, bericht = uebernehmen(plan, serie, d1.lade(extern(args.uebernehmen)))
        with extern(args.ziel).open("x", encoding="utf-8") as datei:
            json.dump(neu, datei, ensure_ascii=False, indent=2)
            datei.write("\n")
        print(bericht["status"], "· Keine Freigabe.")


if __name__ == "__main__":
    main()
