"""Nachkalkulation mit aggregierten Beträgen. Keine Personen- oder Vertragsdaten."""
import argparse
from decimal import Decimal
import json
from pathlib import Path
import re

PLAN = Path(__file__).resolve().parents[2] / "konzept/Entwicklungsplan.md"
FELDER = ("ist_minuten", "rest_minuten", "davon_nacharbeit_minuten", "ist_personal_cent",
          "rest_personal_cent", "ist_sachmittel_cent", "rest_sachmittel_cent")


def vorlage():
    text = PLAN.read_text(encoding="utf-8")
    rows = re.findall(r"^\| (P\d+) · [^|]+\| (\d+) (Tage|extern) \|", text, re.M)
    return {key: {"plan_tage": int(n), "rolle": "extern" if t == "extern" else "intern",
                  "minuten_je_tag": None, **dict.fromkeys(FELDER)}
            for key, n, t in rows}


def summe(werte):
    zahlen = list(werte)
    return None if None in zahlen else sum(zahlen)


def tageswert(rows, feld):
    werte = [Decimal(r[feld]) / r["minuten_je_tag"] if r[feld] is not None
             and r["minuten_je_tag"] is not None else None for r in rows]
    total = summe(werte)
    return None if total is None else str(round(total, 3))


def bericht(daten):
    schema = vorlage()
    if daten.keys() != schema.keys():
        raise ValueError("Je eine Zeile für P01 bis P12 erforderlich")
    luecken = {}
    for key, ref in schema.items():
        row = daten[key]
        if (row.keys() != ref.keys() or row["rolle"] != ref["rolle"]
                or type(row["plan_tage"]) is not int or row["plan_tage"] != ref["plan_tage"]):
            raise ValueError(f"{key} · Plan und Zuordnung prüfen")
        for feld in (*FELDER, "minuten_je_tag"):
            value = row[feld]
            if value is None:
                luecken.setdefault(key, []).append(feld)
            elif type(value) is not int or value < 0:
                raise ValueError(f"{key} · {feld} in nichtnegativen ganzen Einheiten")
        if row["minuten_je_tag"] is not None and not 1 <= row["minuten_je_tag"] <= 1440:
            raise ValueError(f"{key} · Dauer eines Arbeitstags prüfen")
        rest, extra = row["rest_minuten"], row["davon_nacharbeit_minuten"]
        if rest is not None and extra is not None and extra > rest:
            raise ValueError(f"{key} · Nacharbeit ist Teil des Restaufwands")
    result = {"fehlende_felder": luecken}
    for typ in ("intern", "extern"):
        rows = [r for r in daten.values() if r["rolle"] == typ]
        result[typ] = {"plan_tage": sum(r["plan_tage"] for r in rows),
                       **{k.replace("_minuten", "_tage"): tageswert(rows, k)
                          for k in FELDER if k.endswith("_minuten")}}
    for art in ("ist", "rest"):
        result[art + "_cent"] = summe(row[art + "_" + block + "_cent"]
                                      for row in daten.values() for block in ("personal", "sachmittel"))
    result["prognose_cent"] = summe([result["ist_cent"], result["rest_cent"]])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--vorlage", action="store_true")
    mode.add_argument("--daten", type=Path)
    args = parser.parse_args()
    daten = json.loads(args.daten.read_text(encoding="utf-8")) if args.daten else vorlage()
    print(json.dumps(daten if args.vorlage else bericht(daten), ensure_ascii=False, indent=2))
