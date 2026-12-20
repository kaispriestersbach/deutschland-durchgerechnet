"""D1 · Ausschließlich Summen je Frage prüfen, niemals automatisch freigeben."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FRAGEN = ("brutto", "zeit", "annahme", "offen", "eltern_kind", "spanne", "verfahren")
KATEGORIEN = ("richtig", "hilfe", "falsch", "ausgelassen")
ANZAHL = 5
ZIEL = 4


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"D1 · {grund}")


def eindeutig(paare):
    daten = dict(paare)
    fordere(len(paare) == len(daten), "Doppelter Schlüssel")
    return daten


def lade(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"), object_pairs_hook=eindeutig)


def struktur(objekt, namen):
    fordere(isinstance(objekt, dict) and set(objekt) == set(namen),
            "Nur die vorgesehenen Aggregatfelder zulässig")


def pruefplan():
    plan = lade(HERE / "plan.json")
    struktur(plan["fragen"], FRAGEN)
    stand = plan["staende"][plan["aktuell"]]
    for kennung, eintrag in plan["staende"].items():
        fordere(re.fullmatch(r"D1-[0-9]{2,}", kennung) and all(
            re.fullmatch(r"[a-f0-9]{64}", eintrag[k])
            for k in ("html_sha256", "karte_sha256", "daten_sha256")), "Unbekannte Materialfassung")
    for pfad, soll in [
        (HERE / "leitfaden.md", plan["leitfaden_sha256"]),
        (HERE / "karte.md", stand["karte_sha256"]),
        (HERE.parent / "c3/vergleich.html", stand["html_sha256"]),
        (HERE.parent / "c3/daten.json", stand["daten_sha256"]),
    ]:
        fordere(sha256(pfad.read_bytes()).hexdigest() == soll, "Prüfmaterial geändert, neu versionieren")
    daten = lade(HERE.parent / "c3/daten.json")
    fordere(stand["oberflaeche"] == daten["fassung"], "Falsche C3-Fassung")
    a = {v["stunden"]: v for v in daten["varianten"] if v["paket"] == "A" and v["geschlossen"] is False}
    fordere(a[100]["brutto_cent"] == 150000 and a[100]["entlastung_minuten"] == 300
            and {h: v["differenz_cent"] for h, v in a.items()}
            == {85: -7500, 90: 0, 95: 7500, 100: 15000, 110: 30000},
            "Lösungsschlüssel und Szenarien abgleichen")
    fordere({"Q27", "Q39"} <= {s["id"] for s in daten["studien"]}
            and any(s["id"] == "arbeitsdruck" and s["wert"] is None for s in daten["luecken"]),
            "Befunde und offene Größen fehlen")
    return plan


def vorlage(plan, nummer):
    return {"nummer": nummer, "material": plan["aktuell"], "monat": None, "personen": None,
            "betreuungsverantwortung_vertreten": None, "neue_gruppe": None, "summen_geprueft": None,
            "umgesetzt": [], "antworten": {
                key: {**dict.fromkeys(KATEGORIEN), "muster": [], "nacharbeit": None} for key in FRAGEN}}


def frage(antwort, plan):
    struktur(antwort, (*KATEGORIEN, "muster", "nacharbeit"))
    werte = [antwort[k] for k in KATEGORIEN]
    fordere(all(type(n) is int and 0 <= n <= ANZAHL for n in werte) and sum(werte) == ANZAHL,
            "Je Frage genau fünf Antworten einschließlich Auslassungen")
    muster = antwort["muster"]
    fordere(type(muster) is list and all(m in plan["muster"] + ["sonstiges"] for m in muster)
            and len(set(muster)) == len(muster) <= antwort["falsch"]
            and bool(muster) == bool(antwort["falsch"]), "Fehlinterpretationen prüfen")
    fordere(type(antwort["nacharbeit"]) is bool, "Korrekturentscheidung fehlt")
    fordere(antwort["richtig"] >= ZIEL or antwort["nacharbeit"],
            "Unter vier richtigen Antworten ohne Hilfe ist Nacharbeit erforderlich")


def auswerten(daten, plan):
    struktur(daten, ("fassung", "leitfaden_sha256", "runden"))
    fordere(type(daten["fassung"]) is int and daten["fassung"] == plan["fassung"]
            and daten["leitfaden_sha256"] == plan["leitfaden_sha256"], "Andere Leitfadenfassung")
    fordere(type(daten["runden"]) is list, "Rundenfolge erwartet")
    bericht = {"status": "nicht durchgeführt", "runden": [], "freigabe": False,
               "ziel_erreicht": None, "retest": False, "nacharbeit": {}}
    letzter_monat = ""
    vorher = None
    for nr, runde in enumerate(daten["runden"], 1):
        struktur(runde, vorlage(plan, nr))
        fordere(type(runde["nummer"]) is int and runde["nummer"] == nr, "Rundenfolge")
        monat = runde["monat"]
        fordere(isinstance(monat, str) and re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", monat)
                and monat >= letzter_monat, "Monate in zeitlicher Folge erforderlich")
        letzter_monat = monat
        fordere(type(runde["personen"]) is int and runde["personen"] == ANZAHL
                and all(runde[k] is True for k in ("betreuungsverantwortung_vertreten",
                                                    "neue_gruppe", "summen_geprueft")),
                "Fünf neue Personen, Betreuung vertreten und Summen geprüft erforderlich")
        stand = runde["material"]
        fordere(isinstance(stand, str) and stand in plan["staende"], "Unbekanntes Prüfmaterial")
        material = plan["staende"][stand]
        korrekturen = bericht["nacharbeit"]
        umgesetzt = runde["umgesetzt"]
        fordere(type(umgesetzt) is list and all(k in korrekturen for k in umgesetzt)
                and len(umgesetzt) == len(set(umgesetzt)) == len(korrekturen),
                "Dokumentierte Korrekturen müssen vor der Folgerunde umgesetzt sein")
        for key in korrekturen:
            feld = "karte_sha256" if key == "verfahren" else "html_sha256"
            fordere(material[feld] != vorher[feld], "Korrektur benötigt geändertes Prüfmaterial")
        vorher = material
        antworten = runde["antworten"]
        struktur(antworten, FRAGEN)
        for key in FRAGEN:
            frage(antworten[key], plan["fragen"][key])
        richtig = {key: antworten[key]["richtig"] for key in FRAGEN}
        unter_ziel = [key for key, n in richtig.items() if n < ZIEL]
        bericht["nacharbeit"] = {key: plan["fragen"][key]["korrektur"] for key in FRAGEN
                                 if antworten[key]["nacharbeit"]}
        bericht["runden"].append({"nummer": nr, "material": stand, "monat": monat,
                                  "umgesetzt": umgesetzt, "antworten": antworten,
                                  "richtig_ohne_hilfe": richtig, "unter_ziel": unter_ziel,
                                  "nacharbeit": bericht["nacharbeit"]})
        if nr == 1:
            bericht["status"] = "zweite Runde ausstehend"
        else:
            bericht["ziel_erreicht"] = not unter_ziel
            bericht["retest"] = bool(bericht["nacharbeit"])
            bericht["status"] = "Nacharbeit und Wiederholung" if bericht["retest"] else "Fragenziel erreicht"
    if vorher is not None and vorher != plan["staende"][plan["aktuell"]]:
        bericht["status"] = "Aktuelle Fassung noch zu prüfen"
        bericht["retest"] = len(daten["runden"]) >= 2
        bericht["ziel_erreicht"] = None
    return bericht


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--daten", type=Path, default=HERE / "erhebung.json")
    modus = parser.add_mutually_exclusive_group()
    modus.add_argument("--vorlage", action="store_true")
    modus.add_argument("--json", action="store_true")
    args = parser.parse_args()
    plan = pruefplan()
    daten = lade(args.daten)
    bericht = auswerten(daten, plan)
    if args.vorlage:
        daten["runden"].append(vorlage(plan, len(daten["runden"]) + 1))
        print(json.dumps(daten, ensure_ascii=False, indent=2))
    elif args.json:
        print(json.dumps(bericht, ensure_ascii=False, indent=2))
    else:
        print(f'D1 · {bericht["status"]}. Keine automatische Freigabe.')
        for runde in bericht["runden"]:
            print("Runde", runde["nummer"], runde["material"], runde["richtig_ohne_hilfe"])
        for key, aufgabe in bericht["nacharbeit"].items():
            print(key, aufgabe)


if __name__ == "__main__":
    main()
