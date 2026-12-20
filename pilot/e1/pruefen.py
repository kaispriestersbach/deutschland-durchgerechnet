"""E1 · Feldrechte protokollieren und den öffentlichen Ersatzweg ohne Rohdaten prüfen."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.a3 import pruefen as a3
from pilot.b1.pruefen import pruefe as muster
from pilot.b4.faelle import haushalte


STAND = {
    "forschung/p03/katalog.json": "ec605bbd562165f5a98fe83641aac128bc42e2e27971e99133004cbc2d9cb13a",
    "pilot/a3/felder.json": "bba4cf47eb297e55773d26f684e2a0cc693a56f2ed4b2c7798665df9645a516a",
    "pilot/e1/protokoll.json": "49485d67d820c13d95c19c44eb83007339252a2e4f5bc37c86dcc9b0c394a90d",
    "pilot/e1/referenzen.json": "2c4727d24c586470d20401feb40e5588337f34051f120dc403a03681747efc85",
    "pilot/e1/ausgabe.py": "4b0c38ff3c789f0c340f50314b7aa837d5cab8de94fda063b69f1736ad610b8a",
}


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"E1 · {grund}")


def lade(name):
    pfad = ROOT / name
    fordere(name in STAND and not pfad.is_symlink() and pfad.resolve() == pfad, "Kein freier Datenimport")
    daten = pfad.read_bytes()
    fordere(sha256(daten).hexdigest() == STAND[name], f"Neue Fassung prüfen · {name}")
    return daten


def zugang(daten, ziel):
    """Diese Fassung hat bewusst keinen Zugang zu Individualdaten oder zur Hochrechnung."""
    fordere(ziel == "Ersatzweg", "Geschützte Daten, Verknüpfungen und nationale Ergebnisse gesperrt")
    fordere(daten["national_freigegeben"] is False and daten["freigabe_falldaten"] is False,
            "Unbelegte Freigabe")
    fordere(daten == json.loads(lade("pilot/e1/protokoll.json")), "Geänderte Rechte oder Feldzuordnung")


def inventur(daten, plan, katalog):
    zugang(daten, "Ersatzweg")
    fordere(set(daten["produkte"]) == set(katalog["quellen"]), "Produktabdeckung")
    indizes = a3.verbinden(plan, katalog)
    fordere(set(daten["felder"]) == set(indizes), "P03-Abdeckung")
    quellen, felder = {}, {}
    for q, produkt in daten["produkte"].items():
        p03 = katalog["quellen"][q]
        a = plan["produkte"][q]
        oeffentlich = p03["zugang"] == "öffentlich"
        quellen[q] = {
            **produkt, "name": p03["quelle"], "fassung": p03["welle"],
            "zugang_p03": p03["zugang"], "nutzung_heute": (
                "Öffentliche Tabelle mit Quelle einordnen" if oeffentlich
                else "Nur Dokumentation und Instrumente prüfen"),
            "anforderungen": p03["nutzungsrecht"], "umgebung_erforderlich": a["umgebung"],
            "speicherort_heute": "Nur öffentliche Metadaten und Kunstfälle im Projekt",
            "ausgabekontrolle": p03["freigabe"], "zustaendig": "Z", "person": None,
            "pruefung": ["A", "B", "U"], "entscheidung": "L", "belege": p03["belege"],
        }
    for id_, protokoll in daten["felder"].items():
        eintrag = indizes[id_]
        fordere(eintrag["falldaten_erlaubt"] is False and
                protokoll["eingaben"] == list(eintrag["eingaben"]), "A3-Eingaben")
        fordere((protokoll["ersatz"] == "Referenz") == eintrag["historisches_zitat"],
                "Stichtag oder Referenzstatus")
        for feld, original in eintrag["eingaben"].items():
            quelle = eintrag["quelle"]
            felder[id_ + "/" + feld] = {
                "p03": id_, "a3": feld, "quelle": quelle, "original": original,
                "welle": eintrag["welle"], "bezugsjahr": eintrag["bezugsjahr"],
                "genehmigung": quellen[quelle]["genehmigung"], "falldaten_erlaubt": False,
                "verknuepfung_genehmigt": protokoll["verknuepfung_genehmigt"],
                "verknuepfbarkeit": eintrag["verknuepfung"], "rolle": protokoll["rolle"],
                "person": protokoll["person"], "grenze": eintrag["grenze"],
                "ersatz": protokoll["ersatz"], "ersatz_a3": eintrag["ersatz"],
            }
    fordere(len(felder) == 51, "Erwartet werden 51 Eingaben")
    return quellen, felder


def oeffentliche_referenzen(felder):
    quellen = json.loads(lade("pilot/e1/referenzen.json"))
    erwartet = {k for k, f in felder.items() if f["ersatz"] == "Referenz"}
    produkte = json.loads(lade("forschung/p03/katalog.json"))["quellen"]
    erfasst, werte = set(), []
    for id_, belege in quellen.items():
        metadaten = a3.referenz(id_)
        for beleg in belege:
            key = id_ + "/" + beleg["feld"]
            fordere(key in erwartet and felder[key]["genehmigung"] == "Nur öffentliche Referenz",
                    "Keine freigegebene Referenz")
            erfasst.add(key)
            url = produkte[felder[key]["quelle"]]["belege"][0]
            werte.append({**beleg, "schluessel": key, "datum": metadaten["datum"], "url": url})
    fordere(erwartet == erfasst, "Fehlende öffentliche Referenz")
    return werte


def ersatz(felder):
    b1 = muster()
    wochen = {v["id"]: v for v in b1["K1"]["varianten"]}
    faelle = {h["id"]: h for h in haushalte()}
    rechnungen = {
        "Modelllohn": {"basis_cent": b1["L1"]["basis"]["brutto_cent"],
                       "varianten_cent": [v["brutto_cent"] for v in b1["L1"]["varianten"]]},
        "Modellstunden": {"bezahlte_minuten": [v["bezahlte_minuten"] for v in b1["L1"]["varianten"]]},
        "Belegstatus": {"mit_nullbeleg_cent": faelle["H21"]["brutto_cent"],
                        "unbekannt_cent": faelle["H22"]["brutto_cent"],
                        "grund": "Bei H22 fehlen Status und Monatsbeleg."},
        "Wochenplan": {"luecken_minuten": {v["id"]: v["luecke"] for v in b1["K1"]["varianten"][:4]}},
        "Doppelhilfe": faelle["H05"]["hilfe"],
        "Schließprobe": {"geschlossen_bei_8_bis_15_minuten": wochen["schliessung"]["luecke"],
                         "unbekannt_bei_7_bis_14_grenzen": faelle["H02"]["muster"]["neu_grenzen"],
                         "grenze": "Verschiedene Wochenpläne. Keine Zahl der Schließtage pro Jahr."},
        "Kostenprobe": {"H04_kosten_cent": faelle["H04"]["kosten_summe_cent"],
                        "grenze": "Nur Kostenbestandteile. Haushaltsnetto und Budget fehlen."},
        "Beschreibung": "Kein Zahlenersatz. Nur das Messverfahren und die jeweilige Grenze dokumentieren.",
        "Referenz": oeffentliche_referenzen(felder),
    }
    fordere(set(rechnungen) == {f["ersatz"] for f in felder.values()}, "Ersatzweg fehlt")
    return {"typ": "Öffentliche Referenzen getrennt von synthetischen Rechenproben",
            "gepruefte_kunstfaelle": len(faelle), "wege": rechnungen}


def kontrollausgabe(daten):
    soll = {"einzelgruppe": "Kleingruppe gesperrt", "ueberlappung": "Differenz gesperrt",
            "dreierfolge": "Differenz gesperrt", "kontrolle": "Technische Probe bestanden"}
    fordere(daten == soll, "Rückgabe außerhalb der vier zulässigen Prüfvermerke")
    return soll


def kunstlabor():
    # Getrennter Prozess, keine Falldatei oder Pfadangabe. Keine Sicherheitsumgebung.
    with TemporaryDirectory(prefix="dd-e1-") as ort:
        lauf = subprocess.run([sys.executable, "-I", "-B", "-S", "-c",
                               lade("pilot/e1/ausgabe.py").decode("utf-8")],
                              cwd=ort, env={}, stdin=subprocess.DEVNULL, capture_output=True, timeout=15)
    fordere(lauf.returncode == 0 and not lauf.stderr, "Ausgabeprüfung fehlgeschlagen")
    return kontrollausgabe(json.loads(lauf.stdout))


def bericht():
    d = json.loads(lade("pilot/e1/protokoll.json"))
    quellen, felder = inventur(d, json.loads(lade("pilot/a3/felder.json")),
                               json.loads(lade("forschung/p03/katalog.json")))
    return {"fassung": d["fassung"], "stand": d["stand"], "stichtag": "2025-02-22",
            "national_freigegeben": False, "freigabe_falldaten": False,
            "entscheidung": "Vorarbeit ohne #16, ohne benannte Personen und ohne Datenzugang",
            "quellen": quellen, "felder": felder, "ersatz": ersatz(felder),
            "ausgabekontrolle": kunstlabor()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = bericht()
    if args.json:
        print(json.dumps(d, ensure_ascii=False, indent=2, allow_nan=False, sort_keys=True))
    else:
        print("E1 · 12 Produkte, 51 Eingaben, 24 Kunstfälle und 7 veröffentlichte Vergleichswerte.")
        print("Keine Genehmigung für Falldaten, keine Hochrechnung. Rollen unbesetzt.")
        for name, status in d["ausgabekontrolle"].items():
            print(name, status)
