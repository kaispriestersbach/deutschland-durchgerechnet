"""B4 · Prüfbericht und kontrollierter Export der künstlichen Fälle."""
import argparse
import csv
import io
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.b1.pruefen import pruefe as a1_abgleich
from pilot.b2 import pruefen as b2
from pilot.b4.faelle import FINGERABDRUCK, fordere, haushalte


def _felder(wert, pfad=""):
    if isinstance(wert, (dict, list)) and wert:
        for k, v in (wert.items() if isinstance(wert, dict) else enumerate(wert)):
            yield from _felder(v, pfad + "/" + str(k))
    else:
        yield pfad, wert


def _fehlt(h, pfad):
    if pfad in ("/muster/neu_luecke", "/muster_eingaben/neu_mittwoch"):
        return "Mittwoch unbekannt", "Öffnung und Ersatz prüfen, bis dahin Grenzen verwenden."
    if pfad.startswith("/kosten"):
        return "Kostenbeleg unvollständig", "Fahrt- oder Betreuungskosten des Monats klären."
    if pfad == "/kg_ansprueche":
        return "Keine vorgegebene Anspruchszahl", "Zuordnung und zeitlich passende Regel prüfen."
    if pfad == "/netto_cent":
        return "Nur einzelne B2-Regeln geprüft", "Vollständige Abzüge und Leistungsbezug prüfen."
    if pfad == "/budget_cent":
        return "Verfügbares Einkommen ungeklärt", "Netto, Transfers und Kosten gemeinsam prüfen."
    if pfad == "/zufriedenheit":
        return "Keine Selbstauskunft S1", "Lebenszufriedenheit eigenständig erheben."
    if pfad == "/brutto_cent" and h["status"] == "unbekannt":
        return "Beschäftigungsstatus unbekannt", "Verbleib und alle Jobbelege nachfordern."
    if pfad == "/brutto_cent" and h["status"] == "selbststaendig":
        return "Nur selbstständige Tätigkeit", "Gewinn außerhalb der L1-Ausgangsgruppe belassen."
    if pfad == "/brutto_cent" or pfad.startswith("/jobs/"):
        return "Zweiter Job ohne Abrechnung", "Fehlende Abrechnung des Verdienstmonats prüfen."
    raise ValueError(f"{h['id']} · Fehlwert ohne Begründung {pfad}")


def _export(h):
    werte = dict(h, netto_cent=None, budget_cent=None, zufriedenheit=None)
    offen = {}
    for pfad, wert in _felder(werte):
        if wert is None:
            grund, schritt = _fehlt(h, pfad)
            offen[pfad] = {"grund": grund, "naechster_schritt": schritt}
    return {"werte": werte, "offen": offen}


def _sperren(faelle):
    archiv = {(g["rechtsdatum"], g["wissensgrenze"], g["regel"], p["eingabe"]): (g, p)
              for g in b2.pruefe(b2.lade()) for p in g["faelle"]}
    sperren = []
    for h in faelle:
        for q in h["b2"]:
            g, p = archiv[h["rechtsdatum"], h["wissensgrenze"], q["regel"], q["eingabe"]]
            if g["entscheidung"].startswith("Gesperrt"):
                sperren.append({"id": h["id"], "regel": g["regel"], "gruppe": g["grenze"],
                                "grund": g["entscheidung"], "abweichung_euro": p["abweichung"],
                                "naechster_schritt": "Zwischenrundung und gesamte Gruppe neu prüfen."})
    return sperren


def bericht(daten=None):
    ergebnis = {"fassung": "B4.1", "sha256_fallbestand": FINGERABDRUCK,
                "art": "Synthetische Entwicklungsfälle ohne Hochrechnung",
                "freigabe": False, "externe_pruefung": False, "fehler": [],
                "gesperrt": ["Netto", "Budget", "Zufriedenheit", "empirische Wirkungen"],
                "haushalte": []}
    try:
        faelle = haushalte(daten)
        a1_abgleich()
        p10 = subprocess.run([sys.executable, "-B", str(ROOT / "forschung/p10/pruefen.py")],
                             capture_output=True, text=True)
        if p10.returncode:
            raise ValueError("P10 · " + (p10.stderr.strip() or "Prüfung fehlgeschlagen"))
        ergebnis["p10"] = p10.stdout.strip()
        ergebnis["b2_punkte"] = sum(len(h["b2"]) for h in faelle)
        ergebnis["b2_sperren"] = _sperren(faelle)
        ergebnis["haushalte"] = [_export(h) for h in faelle]
    except (ValueError, KeyError, TypeError, OSError) as exc:
        ergebnis["fehler"].append(str(exc))
    return ergebnis


def als_csv(daten):
    fordere(not daten["fehler"] and len(daten["haushalte"]) == 24, "Kein Teilauszug")
    ausgabe = io.StringIO(newline="")
    writer = csv.writer(ausgabe, lineterminator="\n")
    writer.writerow(["fassung", "id", "feldpfad", "status", "wert_json", "grund", "naechster_schritt"])
    for fall in daten["haushalte"]:
        werte = fall["werte"]
        for pfad, wert in _felder(werte):
            offen = fall["offen"].get(pfad)
            fordere((wert is None) == bool(offen), "Fehlstatus ohne Grund oder umgekehrt")
            writer.writerow([daten["fassung"], werte["id"], pfad,
                             "offen" if offen else "vorhanden", json.dumps(wert, ensure_ascii=False),
                             offen["grund"] if offen else "", offen["naechster_schritt"] if offen else ""])
    return ausgabe.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modus = parser.add_mutually_exclusive_group()
    modus.add_argument("--json", action="store_true")
    modus.add_argument("--csv", action="store_true")
    args = parser.parse_args()
    daten = bericht()
    if args.json:
        print(json.dumps(daten, ensure_ascii=False, allow_nan=False, sort_keys=True, indent=2))
    elif daten["fehler"]:
        print(*daten["fehler"], file=sys.stderr)
    elif args.csv:
        sys.stdout.write(als_csv(daten))
    else:
        print("B4.1 · 24 künstliche Haushalte, 0 Fehler. Keine Hochrechnung.")
        print(daten["p10"])
        print(daten["b2_punkte"], "B2-Zuordnungen. Gesperrt bleiben", ", ".join(daten["gesperrt"]))
        for s in daten["b2_sperren"]:
            print(s["id"], s["regel"], s["gruppe"], "gesperrt · Punktabweichung",
                  s["abweichung_euro"], "Euro")
    return int(bool(daten["fehler"]))


if __name__ == "__main__":
    raise SystemExit(main())
