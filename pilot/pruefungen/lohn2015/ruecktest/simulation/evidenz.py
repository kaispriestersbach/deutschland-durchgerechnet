"""Reproduzierbare Priorisierung im P05-Bestand. Keine Auswahl- oder Freigabeentscheidung."""
import argparse
import json
from pathlib import Path
import re
from collections import defaultdict

from pilot.literatur import abgleich

HERE = Path(__file__).resolve().parent
P07 = HERE.parents[4]/"forschung"/"p07"/"messblaetter.json"
SUCHEN = (r"minimum[ -]?wage|mindestlohn|mindestlöhn",
          r"welfare|activit|well.?being|mental|stress|health|poverty|household|transfer|zufriedenheit|"
          r"satisf|sorg|zeit|gesund|armut|sozia|partici|leisure|depriv|worr|time use|haushalt|"
          r"teilhabe|einsam|lonel|security|work pressure|care|betreu|druck|strain|hardship|insecur")
FELDER = {"id", "studie", "link", "datenfamilie", "fundstelle", "kontext", "design",
          "messung", "befund", "grenze", "parameter"}


def register():
    return json.loads((HERE/"evidenz.json").read_text(encoding="utf-8"))


def pruefen(daten):
    blaetter = json.loads(P07.read_text(encoding="utf-8"))["messblaetter"]
    ziele = {b["id"]: dict(name=b["name"], hinweise=[]) for b in blaetter}
    if (set(daten) != {"fassung", "freigabe", "empirisch", "karten"}
            or daten["fassung"] != 1 or daten["freigabe"] is not False
            or daten["empirisch"] is not None or not daten["karten"]):
        raise ValueError("Nur explorative Fassung ohne Freigabe")
    familien = defaultdict(list)
    ids, links = set(), set()
    for k in daten["karten"]:
        if (set(k) != FELDER or k["parameter"] is not None
                or any(not isinstance(k[f],str) or not k[f].strip()
                       for f in FELDER-{"parameter","messung"})
                or not k["link"].startswith("https://") or k["link"] in links
                or k["id"] in ids or not isinstance(k["messung"],list)
                or not k["messung"] or not set(k["messung"]) <= ziele.keys()
                or len(k["messung"]) != len(set(k["messung"]))):
            raise ValueError("Quelle, Parameter oder P07-Bezug prüfen")
        ids.add(k["id"])
        links.add(k["link"])
        familien[k["datenfamilie"]].append(k["id"])
        for ziel in k["messung"]:
            ziele[ziel]["hinweise"].append(k["id"])
    return dict(datenfamilien=dict(familien), messblaetter=ziele, **daten)


def suche():
    alt = abgleich.collect(abgleich.load("datenbanken")+abgleich.load("websuche"))[0]
    neu = abgleich.current()[1]
    if alt.keys() & neu.keys():
        raise ValueError("Doppelte Fundstellenkennung")
    bestand = {**alt, **neu}
    # Keine automatische Auswahl nach Land oder Ergebnis, keine Öffnung von Volltexten.
    kandidaten = [key for key, (titel, _, _) in sorted(bestand.items())
                  if all(re.search(s, titel, re.I) for s in SUCHEN)]
    return dict(ursprung=len(alt), ergaenzung=len(neu), muster=SUCHEN, kandidaten=kandidaten)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ausgabe", type=Path, required=True)
    ordner = p.parse_args().ausgabe
    ordner.mkdir(exist_ok=True, parents=True)
    bericht = dict(suche=suche(), **pruefen(register()))
    (ordner/"evidenzbericht.json").write_text(json.dumps(bericht, ensure_ascii=False, indent=2)
                                               +"\n", encoding="utf-8")
