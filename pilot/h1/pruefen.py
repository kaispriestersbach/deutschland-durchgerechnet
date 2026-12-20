"""H1 · Interne Gegenrechnung und getrennte, ergebnisfreie Aufgabenstellung."""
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

from pilot.h1.gegenprobe import fordere, gegenprobe, vorzeichen


QUELLE = "a9554f5a793b296fb37b84def651aa363c3e1fc5"
MANIFEST = "8273f2680739a63b0f12b85d7d0970aa14eda411dc15e92658afbfefc741d99c"
AUFTRAG = "b8547e9c0e52cfb2bdad1f51d6ffb4f8a00db49335be8d4ba5ef5c45d0e883b3"
PROBE = "8765bc07468d5d3dd169f912443be3cd8f770f04b4c18dca2018a4257176cff0"


def kennung(d):
    return sha256(json.dumps(d, ensure_ascii=False, sort_keys=True, allow_nan=False,
                             separators=(",", ":")).encode()).hexdigest()


def lese(root, name, soll):
    datei = root / name
    fordere(root in datei.parents and datei.resolve() == datei and datei.is_file(),
            "Fremder Pfad oder Umleitung")
    inhalt = datei.read_bytes()
    fordere(sha256(inhalt).hexdigest() == soll, "Fassung prüfen · " + name)
    return inhalt


def auftrag():
    return json.loads(lese(ROOT, "pilot/h1/auftrag.json", AUFTRAG))


def bestand():
    m = json.loads(lese(ROOT, "pilot/h1/manifest.json", MANIFEST))
    fordere(m["quelle"] == QUELLE, "Quellstand")
    return m, {f: lese(ROOT, f, h) for f, h in m["sha256"].items()}


def neu_rechnen(dateien):
    erlaubt = json.loads(lese(ROOT, "pilot/h1/manifest.json", MANIFEST))["sha256"]
    fordere({k: sha256(v).hexdigest() for k, v in dateien.items()} == erlaubt, "Fremder Bestand")
    with TemporaryDirectory() as tmp:
        ziel = Path(tmp).resolve()
        for f, inhalt in dateien.items():
            datei = ziel / f
            fordere(datei.resolve() == datei and ziel in datei.parents, "Fremde Datei")
            datei.parent.mkdir(parents=True, exist_ok=True)
            datei.write_bytes(inhalt)

        def separat(datei):
            lauf = subprocess.run([sys.executable, "-I", "-B", "-S", datei, "--json"],
                                  cwd=ziel, stdin=subprocess.DEVNULL, capture_output=True,
                                  env={"TZ": "UTC", "LC_ALL": "C"}, timeout=120)
            fordere(lauf.returncode == 0, "Isolierter Lauf fehlgeschlagen · " + datei)
            return json.loads(lauf.stdout)
        return separat("pilot/kopplung.py"), separat("pilot/g7/pruefen.py")


def vergleiche(probe, original, vergabe):
    fordere(original["freigabe"] is original["kopplung"] is vergabe["freigabe"] is False
            and all(original[k] is None for k in ("bip", "gewichtung", "gesamtwirkung",
                                                 "G7_ab_februar_2027")), "Sperren")
    for p, jahre in probe["pfade"].items():
        for j, r in jahre.items():
            zeile = original["paare"][p]["jahre"][j]
            for v, test in r["G5"].items():
                fordere(test["wert"] == zeile["G5"][v]["wert"], f"G5 · {p}/{j}/{v}")
            for v, test in r["G6"].items():
                for typ, d in test.items():
                    fordere(zeile["G6"][typ][v]["wert"] == d, f"G6 · {p}/{j}/{v}/{typ}")
    for fall, quelle in (("haupt", vergabe), ("knapp", vergabe["knapp"])):
        for v, test in probe["G7"][fall].items():
            for gruppe, zahlen in test["gruppen"].items():
                for feld, wert in zahlen.items():
                    fordere(quelle["verteilungen"][v][gruppe][feld] == wert, "Wartezeit")
            for z in quelle["monate"]:
                for k, wert in test["monate"][z["monat"]].items():
                    fordere(z[v][k] == wert, "Zuteilung")


def richtungen(probe):
    ergebnis = {}
    for jahre in probe["pfade"].values():
        for r in jahre.values():
            for modul, ref, art in (("G5", "statisch", "wert"), ("G6", "einfach", "reform_minus_basis")):
                anzahl = ergebnis.setdefault(modul, {})
                for v, d in r[modul].items():
                    if v == ref:
                        continue
                    for k, zahl in d[art].items():
                        test = vorzeichen(r[modul][ref][art][k], zahl)
                        zaehler = anzahl.setdefault(k, {"Wechsel": 0, "Nullübergang": 0,
                                                        "gleiches Vorzeichen": 0})
                        zaehler[test] += 1
    return ergebnis


def bericht(wiederholen=False):
    fordere(type(wiederholen) is bool, "Modus")
    manifest, dateien = bestand()
    plan = auftrag()
    probe = gegenprobe(plan)
    fordere(kennung(probe) == PROBE, "Gegenrechnung verändert")
    if wiederholen:
        original, vergabe = neu_rechnen(dateien)
        vergleiche(probe, original, vergabe)
        erwartet = manifest["ausgaben"]
        fordere(kennung(original) == erwartet["vergleich"] and kennung(vergabe) == erwartet["G7"]
                and dict(original["ausgaben_sha256"], vergleich=kennung(original)) == erwartet,
                "Andere Ausgabe im Wiederholungslauf")
    mehrfach = {p: {j: d["G5"]["festpreis"]["fixpunkte_cent"] for j, d in reihe.items()
                    if len(d["G5"]["festpreis"]["fixpunkte_cent"]) > 1}
                for p, reihe in probe["pfade"].items()}
    luecken = {k: v["agenten"]["tausch_minus_direkt_wartemonate"] for k, v in probe["G7"].items()}
    return {"fassung": "H1.1", "quelle": QUELLE, "dateien": len(dateien),
            "manifest_sha256": MANIFEST, "auftrag_sha256": AUFTRAG, "probe_sha256": PROBE,
            "wiederholt": wiederholen, "vergleich_im_neulauf": True if wiederholen else None,
            "ziele": plan["ziele"], "probe": probe, "mehrere_fixpunkte_cent": mehrfach,
            "gruppenluecke_monate": luecken, "richtungen": richtungen(probe),
            "zusatzstress": vorzeichen(luecken["haupt"], luecken["zusatz"]),
            "sperren": ["Keine Übergabe oder Prüfung durch ein zweites Team belegt.",
                        "Offene Datenrechte außerhalb des Kunstauftrags.",
                        "Keine unabhängigen Prognosetests oder empirische Modellwahl.",
                        "Keine Kopplung, nationale Projektion oder Gewichtung."],
            "freigabe": False, "kopplung": False, "extern_repliziert": False,
            "votum": None, "gewichtung": None, "bip": None}


def pruefe(daten):
    fordere(kennung(daten) == kennung(bericht(daten.get("wiederholt"))), "Geänderte Prüfausgabe")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    gruppe = parser.add_mutually_exclusive_group()
    gruppe.add_argument("--wiederholen", action="store_true")
    gruppe.add_argument("--auftrag", action="store_true")
    args = parser.parse_args()
    if args.auftrag:
        # Nur die unveränderten Auftragsbytes, keine Ausgaben, Hashes von Ergebnissen oder Pfade.
        sys.stdout.buffer.write(lese(ROOT, "pilot/h1/auftrag.json", AUFTRAG))
        return
    d = bericht(args.wiederholen)
    if args.json:
        print(json.dumps(d, ensure_ascii=False, allow_nan=False, sort_keys=True))
    else:
        print("H1.1 · Interne Gegenrechnung. Zweitprüfung ausstehend.")
        print("Quelldateien geprüft", d["dateien"], "Neu ausgeführt", d["wiederholt"])
        print("Zusatzstress Gruppenlücke", d["gruppenluecke_monate"])


if __name__ == "__main__":
    main()
