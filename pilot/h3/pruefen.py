"""H3.1 · Entscheidungsvorlage und reproduzierbarer Rückzug im Testbestand."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))
from pilot.h3 import uebung as u


QUELLEN = {
    "pilot/h3/entscheidung.json": "4bec218ad4173228155c4f14ac30824dd87b4d60f78efe303a0f29196008f1f6",
    "pilot/h3/nachweis.json": "ed3c64229026d04472a7fd3dbde13fc7ac9b4d2f3f0e176ba13aeab002789d8a",
    "forschung/p01/register.json": "a63336313bb45d33d57c6aeac309f32c0a96083d24e2c81a02ba2ada7d371620",
    "forschung/p02/modelle.json": "8e96e92b43d8ae861f54b2074fe41366e4282ad2d1f0c521d388441b4439234e",
    "forschung/p12/entscheidung.json": "6773e50ee45ad71197c3a4f2f0b50d7fd7bb39f32416266f9b169e3c8fad61b0",
    "pilot/d3/entscheidung.json": "39092a6a96f0e5679819ebef607b9ec6c98442fa3b93af2958eb588344b074fd",
    "pilot/b1/kern.py": "7242629a4d2107f5cc762ef6ac031f523813e0b97564970b02370da8c3e8e2f3",
    "pilot/f5/bestand.json": "5e51c1c14c69aa1836979dd2de24032fff00622efd893b9f9318ae04581107ff",
}


def lesen(datei, soll):
    roh = (ROOT / datei).read_bytes()
    u.check(sha256(roh).hexdigest() == soll, "Neue Prüfung erforderlich für " + datei)
    return roh


def _lauf():
    daten = {p: lesen(p, h) for p, h in QUELLEN.items()}
    plan = json.loads(daten["pilot/h3/entscheidung.json"])
    p01 = json.loads(daten["forschung/p01/register.json"])
    p12 = json.loads(daten["forschung/p12/entscheidung.json"])
    d3 = json.loads(daten["pilot/d3/entscheidung.json"])
    modelle = json.loads(daten["forschung/p02/modelle.json"])
    u.check(set(p01["rollen"]) == set("LABDTZU") and
            all(r["besetzung"] is None and r["vertretung"] is None for r in p01["rollen"].values())
            and p01["finanzierung"]["status"] == "ungeklärt", "Verantwortung neu bewerten")
    u.check(p12["startbeschluss"] is None and p12["pilotfreigabe"] is False
            and d3["beschluss"] is None and d3["freigabe"] is False, "Frühere Beschlüsse prüfen")
    u.check(not any(p.stem.upper() in {"LICENSE", "LICENCE", "COPYING"} for p in ROOT.iterdir()),
            "Projektlizenz neu prüfen")
    f5 = json.loads(daten["pilot/f5/bestand.json"])["sha256_dateien"]
    korrektur = {p: lesen(p, f5[p]) for p in ("pilot/e1/referenzen.json",
                 "pilot/e1/protokoll.json", "pilot/e1/pruefen.py")}
    geda = json.loads(korrektur["pilot/e1/referenzen.json"])["S3-GEDA"]
    u.check([s["wert"] for s in geda] == [9.2, 7.6] and
            all("ab 15 Jahren" in s["bezug"] for s in geda), "E1.2 abgleichen")
    beleg, bestand = u.probe()
    u.check(u.dump(beleg) == daten["pilot/h3/nachweis.json"], "Übung nicht reproduzierbar")
    return {**plan, "quellen_sha256": dict(QUELLEN), "rollen": p01["rollen"],
            "finanzierung": p01["finanzierung"], "korrektur": beleg,
            "modellrechte": [{k: m[k] for k in ("name", "version", "lizenz")} for m in modelle],
            "vorfall_e1_2": {"pr": 63, "stand": "F5.2", "sha256": u.summen(korrektur),
                             "korrektur": "GEDA ab 15 Jahren. Werte unverändert."}}, bestand


def bericht():
    return _lauf()[0]


def pruefe(daten):
    u.check(u.dump(daten) == u.dump(bericht()), "Abweichung von der ungezeichneten Vorlage")


def pruefe_ordner(ziel):
    daten, dateien = _lauf()
    u.check(ziel.is_dir() and not ziel.is_symlink() and u.dateien(ziel) ==
            {**dateien, "nachweis.json": u.dump(daten["korrektur"])}, "Abweichende Prüffassung")


def probe_sichern(ziel):
    daten, dateien = _lauf()
    ziel = Path(ziel).expanduser().resolve()
    u.check(ziel != ROOT and ROOT not in ziel.parents, "Testziel außerhalb des Projekts wählen")
    ziel.mkdir(mode=0o700)
    for name, roh in {**dateien, "nachweis.json": u.dump(daten["korrektur"])}.items():
        pfad = ziel / name
        pfad.parent.mkdir(exist_ok=True)
        with pfad.open("xb") as f:
            f.write(roh)
    pruefe_ordner(ziel)
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--probe", type=Path, help="Neuer lokaler Ordner außerhalb des Projekts")
    args = parser.parse_args()
    try:
        daten = probe_sichern(args.probe) if args.probe else bericht()
    except (ValueError, OSError, KeyError) as exc:
        parser.error(str(exc))
    print(u.dump(daten).decode("utf-8").rstrip() if args.json else
          "H3.1 · 5 Rückzüge, 5 gesperrte Neuausgaben, 3 unverändert. "
          "Datierte Archivfassung vorgeschlagen. Beschluss und Veröffentlichung offen.")


if __name__ == "__main__":
    main()
