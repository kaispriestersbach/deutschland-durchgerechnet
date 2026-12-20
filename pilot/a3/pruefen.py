"""A3 prüft Feldzuordnung und Informationsschluss offline, ohne Forschungsdaten."""
import argparse
from datetime import date
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCHLUSS = date(2025, 2, 22)
STATUS = {"öffentlich": "Zitatprüfung", "beantragbar": "Entwurf", "ungeklärt": "gesperrt"}


def lade():
    return tuple(json.loads((ROOT / pfad).read_text(encoding="utf-8"))
                 for pfad in ("pilot/a3/felder.json", "forschung/p03/katalog.json"))


def historisch(quelle, bis=SCHLUSS):
    """Erlaubt allenfalls Quellenzitate. Strengere frühere Stichtage sind möglich."""
    if type(bis) is not date or bis > SCHLUSS:
        raise ValueError("Informationsschluss überschritten")
    tag = quelle.get("verfuegbar_ab")
    return (quelle.get("zugang") == "öffentlich" and quelle.get("historisch") == "vorher"
            and isinstance(tag, str) and date.fromisoformat(tag) <= bis)


def texte(objekt, namen, ort):
    for name in namen.split():
        if not isinstance(objekt.get(name), str) or not objekt[name].strip():
            raise ValueError(f"{ort} ohne {name}")


def verbinden(plan, p03):
    if (plan["stichtag"] != SCHLUSS.isoformat() or plan["stichtag"] != p03["historischer_stichtag"]
            or plan["p03"] != p03["fassung"]):
        raise ValueError("Stichtag oder P03-Fassung abweichend")
    ids = {f["id"] for f in p03["felder"]}
    if (len(ids) != len(p03["felder"]) or ids != set(plan["felder"])
            or set(p03["quellen"]) != set(plan["produkte"])):
        raise ValueError("P03-Abdeckung unvollständig")
    ergebnis = {}
    for orig in p03["felder"]:
        key, q = orig["id"], orig["quelle"]
        feld = plan["felder"][key]
        produkt, quelle = plan["produkte"][q], p03["quellen"][q]
        if (key != orig["indikator"] + "-" + q or produkt["fassung"] != quelle["welle"]
                or produkt["verfuegbar_ab"] != quelle["verfuegbar_ab"]
                or produkt["status"] != STATUS[quelle["zugang"]]):
            raise ValueError(f"{key} Quelle, Lieferstand oder Zugang abweichend")
        texte(produkt, "verknuepfung umgebung", q)
        texte(quelle, "nutzungsrecht freigabe", q)
        texte(feld, "welle bezugsjahr grenze ersatz", key)
        inputs = feld.get("eingaben")
        if not isinstance(inputs, dict) or not inputs or not all(
                k.isidentifier() and isinstance(v, str) and v.strip() for k, v in inputs.items()):
            raise ValueError(f"{key} Eingaben unvollständig")
        # A3 präzisiert u.a. die noch offenen KiBS-Metadaten. P03 bleibt lesbar.
        eintrag = {**orig, **produkt, **feld, "p03_variable": orig["variable"],
                   "nutzungsrecht": quelle["nutzungsrecht"], "freigabe": quelle["freigabe"],
                   "belege_p03": quelle["belege"], "historisches_zitat": historisch(quelle),
                   "falldaten_erlaubt": False}
        texte(eintrag, "gewicht einheit", key)
        ergebnis[key] = eintrag
    return ergebnis


def katalog():
    return verbinden(*lade())


def referenz(key, bis=SCHLUSS):
    plan, p03 = lade()
    feld = verbinden(plan, p03)[key]
    quelle = p03["quellen"][feld["quelle"]]
    if not historisch(quelle, bis):
        raise ValueError(f"{key} kein öffentliches Zitat bis {bis} belegt")
    # Keine heutigen A3-Metadaten oder späteren Dokumentationsstände exportieren.
    return {"id": key, "produkt": quelle["welle"], "datum": quelle["verfuegbar_ab"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    gruppe = parser.add_mutually_exclusive_group()
    gruppe.add_argument("--json", action="store_true", help="Heutige Feldliste samt P03")
    gruppe.add_argument("--referenz", metavar="ID", help="Nur historische Zitierkandidaten")
    args = parser.parse_args()
    try:
        daten = katalog()
        if args.referenz:
            print(json.dumps(referenz(args.referenz), ensure_ascii=False))
        elif args.json:
            print(json.dumps(daten, ensure_ascii=False, indent=2))
        else:
            print(f"A3 · {len(daten)} Zuordnungen, keine Falldaten freigegeben.")
            print("Öffentliche Zitierkandidaten bis", SCHLUSS,
                  ", ".join(k for k, v in daten.items() if v["historisches_zitat"]))
    except (ValueError, KeyError) as exc:
        parser.error(str(exc))
