"""Prüft die Dateninventur ohne Zugriff auf Mikrodaten oder Netz."""

import argparse
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


ORDNER = Path(__file__).resolve().parent


def pruefe(bedingung, hinweis):
    if not bedingung:
        raise ValueError(hinweis)


def pflichttexte(objekt, schluessel, kennung):
    for feld in schluessel.split():
        wert = objekt.get(feld)
        pruefe(isinstance(wert, str) and wert.strip(), f"{kennung} ohne {feld}")


def pruefe_katalog(katalog, register):
    stichtag = date.fromisoformat(katalog["historischer_stichtag"])
    stand = date.fromisoformat(katalog["stand"])
    pruefe(katalog["historischer_stichtag"] == register["historischer_stichtag"],
           "Stichtag weicht vom Register ab")
    quellen = katalog["quellen"]
    felder = katalog["felder"]
    for key, quelle in quellen.items():
        pflichttexte(quelle, "quelle welle veroeffentlichung historisch zugang "
                     "nutzungsrecht freigabe", key)
        pruefe(quelle["zugang"] in {"öffentlich", "beantragbar", "ungeklärt", "ausgeschlossen"},
               f"{key} hat keinen belegten Zugangsstatus in dieser Inventur")
        urls = quelle["belege"]
        pruefe(isinstance(urls, list) and urls and
               all(urlparse(url).scheme == "https" and urlparse(url).hostname for url in urls),
               f"{key} ohne prüfbare URL")
        status = quelle["historisch"]
        pruefe(status in {"vorher", "später", "ungeklärt"}, f"{key} ohne Zeitbezug")
        if quelle["verfuegbar_ab"] is None:
            pruefe(status != "vorher", f"{key} ohne belegtes Datum für den Rücktest")
        else:
            datum = date.fromisoformat(quelle["verfuegbar_ab"])
            pruefe(datum <= stand and status == ("vorher" if datum <= stichtag else "später"),
                   f"{key} mit widersprüchlichem Zeitbezug")
    for feld in felder:
        pflichttexte(feld, "id indikator quelle variable population bezug einheit gewicht "
                     "unsicherheit luecke alternative", feld.get("id", "?"))
        pruefe(feld["id"] == feld["indikator"] + "-" + feld["quelle"], feld["id"])
    pruefe(len({f["id"] for f in felder}) == len(felder), "Doppelte Feldkennung")
    pruefe({f["indikator"] for f in felder} == {i["id"] for i in register["indikatoren"]},
           "Indikatoren des Registers abgleichen")
    pruefe({f["quelle"] for f in felder} == set(quellen), "Quellenzuordnung abgleichen")
    pruefe({"VE", "SOEP", "PASS", "KIBS", "ZVE", "WG", "SILC", "GEDA", "SCP", "OECD"}
           <= set(quellen), "Pflichtquelle fehlt")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--indikator", help="Feld- und Quellenangaben zusammenführen, z. B. K1")
    args = parser.parse_args()
    katalog = json.loads((ORDNER / "katalog.json").read_text(encoding="utf-8"))
    register = json.loads((ORDNER.parent / "register.json").read_text(encoding="utf-8"))
    pruefe_katalog(katalog, register)
    quellen = katalog["quellen"]
    felder = katalog["felder"]
    if args.indikator:
        treffer = [dict(f, metadaten=quellen[f["quelle"]]) for f in felder
                   if f["indikator"] == args.indikator]
        if not treffer:
            parser.error("Unbekannter Indikator")
        print(json.dumps(treffer, indent=2, ensure_ascii=False))
    else:
        print(f"P03 · {len(register['indikatoren'])} Indikatoren, {len(felder)} Zuordnungen, "
              f"{len(quellen)} Quellen strukturell geprüft. Keine Datenfreigabe.")


if __name__ == "__main__":
    main()
