"""Entscheidungsvorlage gegen die tatsächlich geprüften Unterlagen halten."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
P12 = ROOT / "p12"
STATUS = {"brutto": "Weiter", "betreuung": "Weiter", "netto": "Nacharbeit",
          "sozial": "Nacharbeit", "national": "Stopp"}


def lade(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"P12 · {grund}")


def versionen(vorlage):
    paths = {"p12/entscheidung.json", "p11/README.md", "p10/README.md",
             "p11/pruefen.py", "p10/pruefen.py", *vorlage["gemeinsame_belege"]}
    for item in vorlage["aussagen"]:
        paths.update(item["belege"])
    result = {}
    for path in sorted(paths):
        file = (ROOT / path).resolve()
        fordere(file.is_relative_to(ROOT) and file.is_file(), f"Beleg fehlt {path}")
        result[path] = sha256(file.read_bytes()).hexdigest()
    return result


def pruefe(v, paket, rollen, protokoll):
    fordere(v["fassung"] == 1 and v["status"] == "Vorlage ohne Leitungsbeschluss"
            and v["startbeschluss"] is None and v["pilotfreigabe"] is False
            and v["externes_votum"] is None, "kein Pilotbeschluss in dieser Fassung")
    fordere(v["paket"] == "p11/paket.json" and paket["freigabe"] is False
            and paket["externes_votum"] is None and paket["status"] == "ungeprüft",
            "neue Prüflage erfordert neue Entscheidungsvorlage")
    fordere(v["rollen"] == "p01/register.json" and rollen["auftrag_abgezeichnet"] is None
            and not any(r["besetzung"] for r in rollen["rollen"].values()),
            "Rollen und Prüfauftrag aktualisieren")
    fordere(protokoll["fassungen"][-1]["fassung"] == v["protokollfassung"] == 1,
            "Protokollfassung abgleichen")
    fordere(v["ist"] == {"intern": None, "extern": None, "sachkosten_euro": None,
                         "mehraufwand_tage": None, "geschuetzte_zugaenge": [],
                         "besetzte_rollen": []}, "Ist-Stand mit Nachweisen neu bewerten")
    items = v["aussagen"]
    fordere(len(items) == len(STATUS) and {i["id"]: i["vorschlag"] for i in items} == STATUS,
            "fünf getrennte Empfehlungen erforderlich")
    for item in items:
        key = item["id"]
        fordere(item["beschluss"] is None and item["freigabe"] is False and
                item["abweichende_voten"] is None, f"unbelegte Entscheidung {key}")
        fordere(item["pruefung"] == "U" and item["entscheidung"] == "L"
                and item["nacharbeit_durch"] in {"A", "T", "Z"}, f"Rollen für {key}")
        fordere(all(item[field].strip() for field in ("aussage", "muster", "befund", "gesperrt",
                                                     "wiedervorlage", "pruefkriterium")), key)
        fordere(item["folgeissues"] and any(p.startswith("p04/") for p in item["belege"])
                and any(p.startswith("p05/") for p in item["belege"]), f"Belege für {key}")
    plan = v["plan"]
    text = (ROOT.parent / "konzept/Entwicklungsplan.md").read_text(encoding="utf-8")
    days = re.findall(r"^\| (P\d+) · [^|]+\| (\d+) (Tage|extern) \|", text, re.M)
    for typ, key in (("Tage", "phase0_intern"), ("extern", "phase0_extern")):
        fordere(sum(int(n) for _, n, t in days if t == typ) == plan[key], key)
    first = re.findall(r"^\| (A[1-4]) · [^|]+\| [^|]+ · (\d+) Tage", text, re.M)
    fordere({k: int(n) for k, n in first} == plan["erste_pakete_intern"]
            and plan["pilot_intern"] == 100 and plan["pilot_extern"] == 8,
            "Planungsrahmen geändert")


def umfang(v, key):
    """Diese Fassung beschreibt nur Musterarbeit. Sie kann keine Aussage freischalten."""
    fordere(key in STATUS, "unbekannte Aussage")
    row = next(item for item in v["aussagen"] if item["id"] == key)
    fordere(row["vorschlag"] == STATUS[key] and row["freigabe"] is False and
            row["beschluss"] is None and v["pilotfreigabe"] is False
            and v["startbeschluss"] is None, "abweichender Status")
    return {"aussage": key, "pilot": False, "veroeffentlichung": False,
            "vorschlag": row["vorschlag"], "muster": row["muster"],
            "gesperrt": row["gesperrt"], "wiedervorlage": row["wiedervorlage"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aussage", choices=STATUS.keys())
    args = parser.parse_args()
    v = lade("p12/entscheidung.json")
    pruefe(v, lade(v["paket"]), lade(v["rollen"]), lade("p04/versionen.json"))
    fordere(versionen(v) == lade("p12/belegstand.json"), "Belegstand geändert, neu bewerten")
    if args.aussage:
        print(json.dumps(umfang(v, args.aussage), ensure_ascii=False, indent=2))
    else:
        print("P12 · Fünf Entscheidungsvorlagen, kein externes Votum, kein Pilotbeschluss.")


if __name__ == "__main__":
    main()
