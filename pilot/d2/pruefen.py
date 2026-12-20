"""D2 · Reproduzierbare interne Vorfassung. Kein Übergang in die Fachprüfung."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[2]
MANIFEST = "pilot/d2/bestand.json"
MANIFEST_SHA = "dd82e51fc94a4e816388f20adb54cfdd0ccdc346fcc2135523566b255d61f448"
WERKZEUGE = (MANIFEST, "pilot/d2/pruefen.py", "pilot/d2/README.md", "pilot/test_d2.py")
BERICHT = "ergebnisse/pruefbericht.json"
STAND = "7ff7ac7e5c1d18ec93013d765853d545861a33e9"


def kontrolliere(ok, hinweis):
    if not ok:
        raise ValueError(f"D2 · {hinweis}")


def summe(inhalt):
    return sha256(inhalt).hexdigest()


def json_bytes(wert):
    text = json.dumps(wert, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
    return (text + "\n").encode("utf-8")


def lesen(root, name):
    """Nur einzelne festgelegte Dateien, auch keine Links in den übergeordneten Ordnern."""
    kontrolliere(all(x not in ("", ".", "..") and "\\" not in x and ":" not in x
                     for x in name.split("/")), "Pfad außerhalb der Liste")
    pfad = root
    for teil in name.split("/"):
        pfad = pfad / teil
        kontrolliere(not pfad.is_symlink(), f"Verweis gesperrt · {name}")
    kontrolliere(pfad.is_file(), f"Fehlende Datei · {name}")
    return pfad.read_bytes()


def bestand(root=ROOT):
    inhalt = lesen(root, MANIFEST)
    kontrolliere(summe(inhalt) == MANIFEST_SHA, "Unbekannte Fassung der Prüfliste")
    d = json.loads(inhalt)
    kontrolliere(d["quellstand"] == STAND and d["fassung"] == "D2.1"
                 and d["status"] == "technische Vorfassung"
                 and d["d1_abgeschlossen"] is False and d["dp_freigabe"] is False,
                 "Keine D-P-Freigabe in dieser Fassung")
    return d


def abgleich(dateien, erwartet):
    kontrolliere(set(dateien) == set(erwartet), "Dateiliste unvollständig oder erweitert")
    for name in sorted(erwartet):
        kontrolliere(summe(dateien[name]) == erwartet[name], f"Neue Prüfung nötig · {name}")


def _befehl(root, *argumente):
    # Kein Benutzerprofil, keine geerbten Python-Pfade, keine Übernahme von Rohlogs.
    lauf = subprocess.run([sys.executable, "-B", "-S", *argumente], cwd=root,
                          env={"PYTHONUTF8": "1", "PYTHONHASHSEED": "0", "TZ": "UTC"},
                          stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
    kontrolliere(lauf.returncode == 0, "Separat prüfen · python3 -B " + " ".join(argumente))
    return lauf


def reproduzieren(quellen):
    """Keine unbekannten lokalen Module oder vorhandene Exportdateien als Eingaben."""
    with TemporaryDirectory(prefix="dd-d2-") as tmp:
        ort = Path(tmp)
        for name, inhalt in quellen.items():
            pfad = ort / name
            pfad.parent.mkdir(parents=True, exist_ok=True)
            pfad.write_bytes(inhalt)
        lauf = _befehl(ort, "-m", "unittest", "discover", "-s", "pilot")
        treffer = re.search(rb"Ran (\d+) tests? in ", lauf.stderr)
        kontrolliere(treffer and lauf.stderr.strip().endswith(b"OK"), "Tests fehlen oder sind übersprungen")
        anzahl = int(treffer[1])
        _befehl(ort, "pilot/c3/pruefen.py")
        ausgaben = {}
        for modul, typ in [("b4", "json"), ("b4", "csv"), ("c1", "json"), ("c4", "json")]:
            export = _befehl(ort, f"pilot/{modul}/pruefen.py", "--" + typ)
            ausgaben[f"ergebnisse/{modul}.{typ}"] = export.stdout
        return anzahl, ausgaben


def pruefen(root=ROOT):
    d = bestand(root)
    quellen = {name: lesen(root, name) for name in d["sha256_quellen"]}
    abgleich(quellen, d["sha256_quellen"])
    werkzeuge = {name: lesen(root, name) for name in WERKZEUGE}
    abgleich({k: werkzeuge[k] for k in WERKZEUGE[2:]}, d["sha256_begleitdateien"])
    anzahl, ergebnisse = reproduzieren(quellen)
    kontrolliere(anzahl == 114, "Geänderte Testabdeckung")
    abgleich(ergebnisse, d["sha256_ausgaben"])
    b4 = json.loads(ergebnisse["ergebnisse/b4.json"])
    kontrolliere(len(b4["haushalte"]) == 24 and not b4["fehler"]
                 and b4["freigabe"] is False, "Unzulässige Haushaltsausgabe")
    bericht = dict(d, sha256_werkzeuge={k: summe(v) for k, v in werkzeuge.items()},
                   pruefung={"haushalte": 24, "exporte_identisch": sorted(ergebnisse),
                             "tests_im_isolierten_bestand": anzahl,
                             "b2_sperren": [s["id"] for s in b4["b2_sperren"]],
                             "fehler": [], "pilotfreigabe": False},
                   offen=["D1 mit Menschen und geprüfte Korrekturen",
                          "Abschließende Datenschutz- und Versionsprüfung",
                          "Freigabe zur unabhängigen Fachprüfung"])
    ergebnisse[BERICHT] = json_bytes(bericht)
    # Bei einer ausgepackten Kopie auch alle mitgelieferten Werte vergleichen.
    if (root / "ergebnisse").exists():
        for name, daten in ergebnisse.items():
            kontrolliere(lesen(root, name) == daten, f"Abweichender Paketinhalt · {name}")
    return bericht, {**quellen, **werkzeuge, **ergebnisse}


def paket(inhalt):
    puffer = BytesIO()
    with ZipFile(puffer, "w", compression=ZIP_STORED) as archiv:
        for name, daten in sorted(inhalt.items()):
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archiv.writestr(info, daten)
    return puffer.getvalue()


def speichern(ziel, daten):
    with ziel.open("xb") as datei:
        datei.write(daten)


def vergleichen(datei, daten):
    # Keine fremden Archive öffnen oder fremden Code ausführen.
    kontrolliere(datei.is_file() and datei.stat().st_size == len(daten)
                 and datei.read_bytes() == daten, "Paket weicht von der Neuberechnung ab")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modus = parser.add_mutually_exclusive_group()
    modus.add_argument("--json", action="store_true", help="Prüfbericht auf stdout")
    modus.add_argument("--paket", type=Path, help="Neues ZIP anlegen")
    modus.add_argument("--vergleich", type=Path, help="ZIP bytegenau prüfen")
    args = parser.parse_args()
    try:
        bericht, inhalt = pruefen()
        if args.json:
            sys.stdout.buffer.write(json_bytes(bericht))
        else:
            daten = paket(inhalt)
            if args.paket:
                speichern(args.paket, daten)
            elif args.vergleich:
                vergleichen(args.vergleich, daten)
            print("D2.1 · 24 Fälle und vier Exporte geprüft. Technische Vorfassung ohne D-P-Freigabe.")
            print("SHA-256", summe(daten))
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
