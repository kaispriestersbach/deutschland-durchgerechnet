"""D3.1 · Technischen Belegstand und getrennte Pilotaufwände prüfen."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from forschung.p12.aufwand import FELDER, summe, tageswert
from pilot.d1 import pruefen as d1
from pilot.d2 import pruefen as d2
from pilot.dp import pruefen as dp

BELEGE = "af22437091cbce6d1c8dca8e19468786c3a48390005c8f674a7db447197dc0e2"
PAKET = "f447c9d847abc2d64d65791760e3d12362c26d4853905a9fcb297b6e05523dc5"


def check(ok, text):
    if not ok:
        raise ValueError(text)


def eindeutig(paare):
    daten = dict(paare)
    check(len(daten) == len(paare), "Doppelter Schlüssel")
    return daten


def lade(pfad):
    return json.loads((ROOT / pfad).read_text(encoding="utf-8"), object_pairs_hook=eindeutig)


def vorlage():
    plan = (ROOT / "konzept/Entwicklungsplan.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| ([ABCD][1-4]|D-P) · W[^|]+\| ([^|]+) · (\d+) Tage \|", plan, re.M)
    daten = {k: {"rolle": "extern" if r == "Extern" else "intern", "plan_tage": int(t),
                 "minuten_je_tag": None, **dict.fromkeys(FELDER)} for k, r, t in rows}
    check(len(rows) == len(daten) == 16 and daten["D-P"]["rolle"] == "extern"
          and sum(r["plan_tage"] for r in daten.values() if r["rolle"] == "intern") == 100
          and daten["D-P"]["plan_tage"] == 8, "Pilotplan geändert")
    return daten


def aufwand(daten):
    schema = vorlage()
    check(type(daten) is dict and daten.keys() == schema.keys(), "Alle 16 Pakete erforderlich")
    luecken = {}
    for key, ref in schema.items():
        row = daten[key]
        check(type(row) is dict and row.keys() == ref.keys() and row["rolle"] == ref["rolle"]
              and type(row["plan_tage"]) is int and row["plan_tage"] == ref["plan_tage"],
              key + " · Paket, Rolle und Plan prüfen")
        for feld in (*FELDER, "minuten_je_tag"):
            n = row[feld]
            if n is None:
                luecken.setdefault(key, []).append(feld)
            else:
                check(type(n) is int and n >= 0, key + " · Ganze nichtnegative Einheiten erforderlich")
        dauer = row["minuten_je_tag"]
        check(dauer is None or 1 <= dauer <= 1440, key + " · Tageslänge prüfen")
        rest, extra = row["rest_minuten"], row["davon_nacharbeit_minuten"]
        check(rest is None or extra is None or extra <= rest, key + " · Nacharbeit ist Teil des Rests")
    result = {"fehlende_felder": luecken}
    for typ in ("intern", "extern"):
        rows = [r for r in daten.values() if r["rolle"] == typ]
        tage = {k.replace("_minuten", "_tage"): tageswert(rows, k)
                for k in FELDER if k.endswith("_minuten")}
        total = [{**r, "gesamt": summe((r["ist_minuten"], r["rest_minuten"]))} for r in rows]
        result[typ] = {"plan_tage": sum(r["plan_tage"] for r in rows), **tage,
                       "prognose_tage": tageswert(total, "gesamt")}
    for art in ("ist", "rest"):
        result[art + "_cent"] = summe(r[art + "_" + block + "_cent"]
                                      for r in daten.values() for block in ("personal", "sachmittel"))
    result["prognose_cent"] = summe([result["ist_cent"], result["rest_cent"]])
    return result


def belege():
    pfad = "pilot/d3/belegstand.json"
    check(sha256((ROOT / pfad).read_bytes()).hexdigest() == BELEGE, "D3-Belegstand geändert")
    hashes = lade(pfad)
    for datei, soll in hashes.items():
        check(sha256((ROOT / datei).read_bytes()).hexdigest() == soll, "Stand geändert · " + datei)
    return hashes


def abgleich(vor, p12, test, repro, paket, fach, quellen):
    check(vor["beschluss"] is None and vor["freigabe"] is False
          and vor["kritische_befunde_extern"] is None
          and vor["naechste_stufe"]["beschluss"] is None
          and vor["naechste_stufe"]["datenweg"] is None
          and vor["naechste_stufe"]["freigabe"] is False, "D3.1 enthält keine Freigabe")
    check(p12["pilotfreigabe"] is False and p12["startbeschluss"] is None
          and p12["externes_votum"] is None, "P12 neu bewerten")
    alt = {a["id"]: a["vorschlag"] for a in p12["aussagen"]}
    check(len(alt) == len(p12["aussagen"]) == 5 and all(
        a["beschluss"] is None and a["freigabe"] is False for a in p12["aussagen"]),
        "Abweichender P12-Stand")
    check(set(vor["matrix"]) == set(alt) | {"quellen", "veroeffentlichung"}, "Matrix unvollständig")
    soll = {**alt, "quellen": "Nacharbeit", "veroeffentlichung": "Stopp"}
    for key, zeile in vor["matrix"].items():
        check(zeile["beschluss"] is None and zeile["freigabe"] is False
              and zeile["p12_vorschlag"] == alt.get(key) and zeile["vorschlag"] == soll[key]
              and all(zeile[k].strip() for k in ("befund", "sperre", "nacharbeit"))
              and zeile["belege"] and set(zeile["belege"]) <= quellen, "Matrix prüfen · " + key)
    check(test["html_sha256"] == repro["sha256_quellen"]["pilot/c3/vergleich.html"]
          and test["runden"] == [] and test["ziel_erreicht"] is None
          and test["freigabe"] is False, "D1 neu bewerten")
    check(paket == PAKET and repro["pruefung"]["pilotfreigabe"] is False
          and repro["pruefung"]["fehler"] == [] and repro["dp_freigabe"] is False
          and repro["d1_abgeschlossen"] is False, "D2 neu bewerten")
    auftrag = fach["auftrag"]
    check(auftrag["kandidat"] == repro["quellstand"] == fach["d2"]["quellstand"]
          and auftrag["bestand_sha256"] == fach["d2"]["bestand_sha256"] == d2.MANIFEST_SHA
          and fach["status"] == "offen" and fach["freigabe"] is False
          and fach["implementierungsvotum"] is None and auftrag["votum"] is None
          and auftrag["freigabe"] is False and auftrag["uebergabe"] is None
          and not auftrag["protokoll"], "D-P neu bewerten")


def pruefen(daten=None):
    hashes = belege()
    vor = lade("pilot/d3/entscheidung.json")
    p12 = lade("forschung/p12/entscheidung.json")
    plan = d1.pruefplan()
    test = {"material": plan["aktuell"], **plan["staende"][plan["aktuell"]],
            **d1.auswerten(d1.lade(d1.HERE / "erhebung.json"), plan)}
    repro, inhalt = d2.pruefen()
    paket = sha256(d2.paket(inhalt)).hexdigest()
    fach = dp.stand()
    abgleich(vor, p12, test, repro, paket, fach, set(hashes) | set(repro["sha256_quellen"]))
    register = lade("forschung/p01/register.json")
    produkte = lade("pilot/a3/felder.json")["produkte"]
    return {**vor, "pruefstand": {
        "p12": {k: p12[k] for k in ("fassung", "status", "pilotfreigabe", "startbeschluss")},
        "d1": test, "d2": {**fach["d2"], "zip_sha256": paket, **repro["pruefung"]},
        "dp": {"status": fach["status"], "p11_design": fach["p11_design"],
               **{k: fach["auftrag"][k] for k in ("fassung", "kandidat", "bestand_sha256",
                                                  "uebergabe", "votum", "freigabe")}}},
        "finanzierung": register["finanzierung"],
        "rollen_offen": [k for k, r in register["rollen"].items() if r["besetzung"] is None],
        "interessenerklaerungen": len(register["interessenerklaerungen"]),
        "datenzugang": dict(Counter(p["status"] for p in produkte.values())),
        "aufwand": aufwand(vorlage() if daten is None else daten)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--vorlage", action="store_true")
    mode.add_argument("--daten", type=Path)
    args = parser.parse_args()
    try:
        if args.vorlage:
            result = vorlage()
        else:
            daten = lade(args.daten.resolve()) if args.daten else vorlage()
            check(daten is not None, "Aufwandsdaten fehlen")
            result = pruefen(daten)
        if args.json or args.vorlage or args.daten:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print("D3.1 · 7 Bereiche geprüft. D1 und D-P offen. Keine Freigabe oder M5-Entscheidung.")
    except (ValueError, KeyError, OSError, subprocess.TimeoutExpired) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
