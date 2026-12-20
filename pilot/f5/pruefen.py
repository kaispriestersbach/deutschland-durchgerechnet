"""F5 · Wiederholbarkeit, offene Prüfungen und Sperren vor einer ersten Übergabe."""
import argparse
from datetime import date, datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.f5 import h2

BESTAND = "5e51c1c14c69aa1836979dd2de24032fff00622efd893b9f9318ae04581107ff"
BEREICHE = {
    "F1": ("Mindestlohn 2015", "Entwicklungsfall und Q25-Rohdifferenzen",
           "Alle Jobs, Abgänge, früheste Ankündigung und Ausgangsgruppen historisch prüfen."),
    "F2": ("Wohngeld 2023", "Rückblickende Fortschreibung der bekannten Werte von 2021",
           "Gleich definierte damalige Modellprognose und vorab begründete Grenzen fehlen."),
    "F3": ("Betreuung", "Veröffentlichte Tabellen und Grenzen der Übertragung",
           "Einzeldaten, Testdefinition, Vergleichsfamilien und Zeitfenster fehlen."),
    "F4": ("Sieben Programmpakete", "Außerhalb des historischen Bestands",
           "Eigene fachliche Übergabe, Fundstellenprüfung und unabhängige Kodierungen fehlen."),
    "F6": ("Mindestlohn 2022", "Vergleichsbänder und technische Stufenprüfung",
           "Kein isolierter Julieffekt. Vergleich für Pfad und Oktoberschritt gesondert belegen."),
    "H2": ("Künftiger Indextest", "Festgelegtes Prüfverfahren ohne Prognose",
           "Originalfassung, rechtzeitige externe Abgabe und spätere Zielwerte fehlen."),
}


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"F5 · {grund}")


def lesen(name, soll):
    pfad = ROOT / name
    fordere(pfad.resolve() == pfad and ROOT in pfad.parents and pfad.is_file(), f"Datei prüfen · {name}")
    roh = pfad.read_bytes()
    fordere(sha256(roh).hexdigest() == soll, f"Abweichende Fassung · {name}")
    return roh


def bestand():
    d = json.loads(lesen("pilot/f5/bestand.json", BESTAND))
    for pfad, soll in d["sha256_dateien"].items():
        lesen(pfad, soll)
    return d


def wiederholen(d):
    from pilot.f1 import pruefen as f1
    from pilot.f2 import pruefen as f2
    from pilot.f3 import pruefen as f3
    from pilot.f6 import pruefen as f6

    daten = {"F1": f1.pruefen(), "F2": f2.pruefe(f2.bericht()),
             "F3": f3.pruefe(f3.bericht()), "F6": f6.pruefen()}
    ausgabe = {}
    for k, x in daten.items():
        soll = d["historie"][k]
        ist = h2.kennung(x)
        fordere(soll["fassung"] == x["fassung"] and ist == soll["sha256"]
                and x["freigabe"] is False, f"{k} · Bericht stimmt nicht mit Vorfassung überein")
        ausgabe[k] = {"fassung": x["fassung"], "soll_sha256": soll["sha256"],
                      "ist_sha256": ist, "technisch_identisch": True, "extern_repliziert": False}
    ausgabe["F1"]["q25_rohdifferenz"] = daten["F1"]["Q25_roh"]
    ausgabe["F2"]["haushalte"] = daten["F2"]["fortschreibung"]["letzter_beleg_2021"]["haushalte_am_jahresende"]
    ausgabe["F3"]["gesperrte_uebertragungen"] = len(daten["F3"]["transfer"])
    ausgabe["F6"]["juliband"] = daten["F6"]["baender"]["juli"]["nah"]
    ausgabe["F6"]["empirisch"] = daten["F6"]["empirisch"]
    return ausgabe


def parteien(p01, a2):
    namen = {k: ("Grüne" if k == "gruene" else v["name"]) for k, v in a2["programme"].items()}
    fordere(sorted(namen.values()) == sorted(p01["programme"]) and len(namen) == 7
            and p01["vorschlag_antwortfrist_kalendertage"] == 14, "P01-Verfahren prüfen")
    out = {}
    for code, name in namen.items():
        p = a2["programme"][code]
        felder = [f for f in a2["felder"] if f["programm"] == code]
        fordere(sorted(f["thema"] for f in felder) == ["arbeit", "familie", "wohnen"],
                f"{code} · Unvollständige Fundstellen")
        out[name] = {"programm_sha256": p["sha256"], "quelle": p["url"],
                     "felder": [{"id": f["id"], "seiten": [s["seite"] for s in f["fundstellen"]],
                                 "lesart": f["instrument"], "status": f["status"]} for f in felder],
                     "verfahren": "F5-K1", "frist_kalendertage": 14,
                     "versand": None, "zustellung": None, "antwort": None}
    fordere(len(a2["felder"]) == 21, "Unbekanntes Programm")
    return out


def frist(versandtag, zustellung):
    """Prüft einen gemeinsamen Versandtag als Szenario, versendet nichts."""
    schluessel = "forschung/p01/register.json"
    d = json.loads(lesen("pilot/f5/bestand.json", BESTAND))
    namen = json.loads(lesen(schluessel, d["sha256_dateien"][schluessel]))["programme"]
    fordere(type(versandtag) is date and len(namen) == 7 and set(zustellung) == set(namen),
            "Gemeinsamer Tag und alle sieben Zustellungen erforderlich")
    if any(v is not True for v in zustellung.values()):
        return None
    ende = versandtag + timedelta(days=14)
    return datetime(ende.year, ende.month, ende.day, 23, 59, tzinfo=h2.BERLIN)


def korrektur(art, bereiche):
    fordere(art in ("Fundstelle", "Stellungnahme", "Rechenfehler", "Datenschutz"),
            "Unbekannter Anlass")
    fordere(bereiche is None or (bereiche and set(bereiche) <= set(BEREICHE)), "Unbekannte Reichweite")
    fordere(art != "Fundstelle" or bereiche is None or "F4" in bereiche, "F4 mitprüfen")
    if art == "Stellungnahme":
        return {"weg": "Eigene datierte Quelle", "historie_aendern": False, "sperren": []}
    betroffen = sorted(BEREICHE if bereiche is None else set(bereiche))
    return {"weg": "Zugang unterbrechen und Z einschalten" if art == "Datenschutz"
            else "Warnen, A und B getrennt prüfen, bei Dissens D einschalten",
            "historie_aendern": False, "sperren": betroffen,
            "ausgaben": ["Beleg", "Ableitungen", "Ansichten", "Exporte", "Zwischenergebnisse"],
            "wiederfreigabe": False}


def bericht():
    d = bestand()
    def quelle(name):
        return json.loads(lesen(name, d["sha256_dateien"][name]))

    p01 = quelle("forschung/p01/register.json")
    p10 = quelle("forschung/p10/matrix.json")
    p12 = quelle("forschung/p12/entscheidung.json")
    dp = quelle("pilot/dp/auftrag.json")
    fordere(p12["pilotfreigabe"] is dp["freigabe"] is False and
            p12["externes_votum"] is dp["votum"] is None, "Grundlagen neu prüfen")
    return {"fassung": "F5.2", "nachtrag": d["nachtrag"], "stand": "2026-12-20", "quellstand": d["quellstand"],
            "bestand_sha256": BESTAND, "dateien": len(d["sha256_dateien"]),
            "historie": wiederholen(d),
            "matrix": {k: {"aussage": ziel, "intern": umfang, "nacharbeit": offen,
                           "externes_votum": None, "abweichung_extern": None, "dissens": None,
                           "nutzungsrechte_bestaetigt": False, "datenschutz_geprueft": False,
                           "leitungsbeschluss": None, "freigabe": False}
                       for k, (ziel, umfang, offen) in BEREICHE.items()},
            "finanzierung": p01["finanzierung"], "interessenerklaerungen": p01["interessenerklaerungen"],
            "rollen_besetzt": [k for k, v in p01["rollen"].items() if v["besetzung"]],
            "parteien": parteien(p01, quelle("pilot/a2/register.json")),
            "h2": h2.vorlage(p10["prognose"]), "uebergabe": None,
            "extern_repliziert": False, "freigabe": False, "veroeffentlichung": False}


def pruefe(daten):
    fordere(h2.kennung(daten) == h2.kennung(bericht()), "Abweichung oder fremdes Ausgabefeld")
    return daten


def vergleich(daten, kopie):
    """Listet technische Unterschiede, ohne fremde Inhalte oder Prüfstimmen zu übernehmen."""
    fordere(type(kopie) is dict and type(kopie.get("historie")) is dict, "F5-Bericht fehlt")
    abweichungen = [k for k, v in daten["historie"].items()
                    if h2.kennung(v) != h2.kennung(kopie["historie"].get(k))]
    if h2.kennung(daten) != h2.kennung(kopie):
        abweichungen.append("Gesamtbericht")
    return {"abweichungen": abweichungen, "extern_repliziert": False, "freigabe": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    option = parser.add_mutually_exclusive_group()
    option.add_argument("--json", action="store_true")
    option.add_argument("--vergleich", type=Path, help="F5-Bericht eines getrennten Laufs")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.vergleich:
        v = vergleich(d, json.loads(args.vergleich.read_bytes()))
        print(json.dumps(v, ensure_ascii=False))
        return int(bool(v["abweichungen"]))
    if args.json:
        print(json.dumps(d, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    else:
        print(d["fassung"], d["quellstand"], d["dateien"], "Dateien")
        for k, teil in d["historie"].items():
            print(k, teil["ist_sha256"])
        print("Technisch wiederholt. F4 fehlt in der Übergabe. Alle Freigaben offen.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
