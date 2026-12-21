"""Zeit und Vollständigkeit des historischen F1-Ereignisregisters offline prüfen."""
import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from .blindprobe import sichern

REGISTER = Path(__file__).with_suffix(".json")
STICHTAG = "2014-12-31"
ZIELENDE = "2016-01-31"
ACHSEN = ("gemeinsam", "branche", "region", "gekreuzt")
FELDER = {"id", "datum", "belegt_am", "titel", "fundstelle", "quelle",
          "achse", "reichweite", "kanal", "pruefung", "grenze_cent"}


def _eindeutig(paare):
    daten = dict(paare)
    if len(daten) != len(paare):
        raise ValueError("Doppelter Feldname im Register")
    return daten


def _lesen(inhalt):
    daten = json.loads(inhalt, object_pairs_hook=_eindeutig)
    if not isinstance(daten, list) or not daten:
        raise ValueError("Mindestens ein Ereignis erforderlich")
    ids = set()
    for e in daten:
        if not isinstance(e, dict) or set(e) != FELDER:
            raise ValueError("Fehlendes oder unerlaubtes Feld im Register")
        for feld in FELDER - {"grenze_cent"}:
            if not isinstance(e[feld], str) or not e[feld].strip():
                raise ValueError(f"{feld} muss Text enthalten")
        if not re.fullmatch("[a-z][a-z0-9_]*", e["id"]) or e["id"] in ids:
            raise ValueError("Ungültige oder mehrfache Kennung")
        ids.add(e["id"])
        for feld in ("datum", "belegt_am"):
            if date.fromisoformat(e[feld]).isoformat() != e[feld] or e[feld] > ZIELENDE:
                raise ValueError(f"{feld} außerhalb der Zeitvorgabe")
        if e["datum"] <= STICHTAG or e["achse"] not in ACHSEN:
            raise ValueError("Ereignis außerhalb des Fensters oder unbekannte Achse")
        url = urlsplit(e["quelle"])
        if url.scheme != "https" or not url.hostname or re.search(r"\s", e["quelle"]):
            raise ValueError("HTTPS-Quellenlink erforderlich")
        if e["grenze_cent"] is not None:
            raise ValueError("Ereignisbelege allein begründen keine Eurogrenzen")
    return sorted(daten, key=lambda e: (e["datum"], e["id"]))


def laden():
    return _lesen(REGISTER.read_bytes())


def audit():
    """Belegdatum prüfen. Keine Aussage über erstes Signal oder historischen Zugang."""
    inhalt = REGISTER.read_bytes()
    daten = _lesen(inhalt)
    return dict(anzahl=len(daten), stichtag=STICHTAG, zielende=ZIELENDE,
                vor_stichtag=[e["id"] for e in daten if e["belegt_am"] <= STICHTAG],
                spaeter=[e["id"] for e in daten if e["belegt_am"] > STICHTAG],
                achsen={a: [e["id"] for e in daten if e["achse"] == a] for a in ACHSEN},
                offene_grenzen=[e["id"] for e in daten if e["grenze_cent"] is None],
                register_sha256=sha256(inhalt).hexdigest(),
                code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                vollstaendigkeit_belegt=False, freigabe=False)


def laufen(ordner):
    ergebnis = audit()
    ordner.mkdir(parents=True, exist_ok=True)
    sichern(ordner/"audit.json", (json.dumps(ergebnis, indent=2)+"\n").encode())
    return ergebnis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    laufen(parser.parse_args().ausgabe)
