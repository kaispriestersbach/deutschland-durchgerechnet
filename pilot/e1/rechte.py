"""E1 · Lücken in einer separaten Dokumentation feststellen. Keine Zugangsentscheidung."""
import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
from pilot.e1.pruefen import inventur, lade, fordere

QUELLE = ("zustaendig", "fassung_geprueft", "beleg", "arbeitsort", "ausgaberegel",
          "loeschregel", "pruefdatum", "wiedervorlage")
FELD = ("zweck", "entscheidung", "fundstelle", "ersatz_geprueft", "verknuepfung", "ausgabe")
OPTIONEN = ("gesperrt", "oeffentliche_referenz", "beantragt", "zusage_dokumentiert")


def vorlage():
    produkte, felder = inventur(*(json.loads(lade(k)) for k in (
        "pilot/e1/protokoll.json", "pilot/a3/felder.json", "forschung/p03/katalog.json")))
    basis = {"produkte": produkte, "felder": felder}
    hashwert = sha256(json.dumps(basis, sort_keys=True).encode()).hexdigest()
    return basis, {"basis_sha256": hashwert,
                   "produkte": {k: dict.fromkeys(QUELLE) for k in produkte},
                   "felder": {k: dict.fromkeys(FELD) for k in felder}}


def pruefen(eingabe, stichtag):
    basis, soll = vorlage()
    fordere(type(stichtag) is date and type(eingabe) is dict and eingabe.keys() == soll.keys()
            and soll["basis_sha256"] == eingabe["basis_sha256"], "Versionsbindung")
    luecken = {}
    for typ in ("produkte", "felder"):
        gruppe = eingabe[typ]
        fordere(type(gruppe) is dict and gruppe.keys() == soll[typ].keys(), "Inventar " + typ)
        for k, zeile in gruppe.items():
            fordere(type(zeile) is dict and zeile.keys() == soll[typ][k].keys() and all(
                v is None or (type(v) is str and v.strip()) for v in zeile.values()), k)
            fehlt = [f for f, v in zeile.items() if v is None]
            if typ == "produkte":
                a, b = [date.fromisoformat(zeile[f]) if zeile[f] else None
                        for f in ("pruefdatum", "wiedervorlage")]
                fordere(not a or a <= stichtag, "Prüfung in Zukunft")
                fordere(not a or not b or a < b, "Reihenfolge")
                if b and b <= stichtag:
                    fehlt.append("erneut_pruefen")
            else:
                q = basis["felder"][k]["quelle"]
                status = zeile["entscheidung"]
                fordere(status is None or status in OPTIONEN, "Status " + k)
                if status == "oeffentliche_referenz":
                    fordere(basis["felder"][k]["ersatz"] == "Referenz", "Quellenwechsel " + k)
                if status == "beantragt":
                    fehlt.append("antwort")
                if status == "zusage_dokumentiert":
                    fehlt.append("fachliche_und_vertragliche_pruefung")
                if "produkte/" + q in luecken:
                    fehlt.append("produkt_" + q)
            if fehlt:
                luecken[typ + "/" + k] = fehlt
    return {"stichtag": stichtag.isoformat(), "luecken": luecken, "falldaten": False,
            "verknuepfung": False, "hochrechnung": False, "freigabe": False}


def eindeutig(pairs):
    fordere(len(dict(pairs)) == len(pairs), "Doppelter Schlüssel")
    return dict(pairs)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--eingabe", type=Path)
    p.add_argument("--stichtag", type=date.fromisoformat, required=True)
    p.add_argument("--ziel", type=Path, required=True)
    a = p.parse_args()
    grund, daten = vorlage()
    if a.eingabe:
        daten = json.loads(a.eingabe.read_bytes(), object_pairs_hook=eindeutig)
    ergebnis = pruefen(daten, a.stichtag)
    a.ziel.mkdir(mode=0o700)
    for name, d in (("inventar", grund), ("eingabe", daten), ("luecken", ergebnis)):
        (a.ziel/(name+".json")).write_text(json.dumps(d, ensure_ascii=False, indent=2)+"\n",
                                           encoding="utf-8")
