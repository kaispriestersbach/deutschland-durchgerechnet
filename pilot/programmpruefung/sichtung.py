"""Getrennte Originalsichtungen aus A2 und C2. Kein Import in das Programmregister."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
from unicodedata import normalize

from pilot.c2.bogen import CODES, FELDER, TEXT, bogen, vergleich
from pilot.c2.pruefen import KLASSEN, PFADE, ROOT, eindeutig, fordere, register


def kennung(wert):
    fordere(isinstance(wert, str) and wert.strip() and wert.isprintable(), "Kürzel prüfen")
    return normalize("NFKC", wert).strip().casefold()


def zeit(wert):
    fordere(isinstance(wert, str), "Abgabe fehlt")
    zeitpunkt = datetime.fromisoformat(wert)
    fordere(zeitpunkt.utcoffset() is not None, "Zeitzone fehlt")
    return zeitpunkt


def unterlagen():
    pfad = "pilot/a2/register.json"
    fordere(sha256((ROOT / pfad).read_bytes()).hexdigest() == PFADE[pfad], "Originalregister prüfen")
    return register()["programme"]


def originaldateien(ordner):
    """Prüft die auf dem Gerät verfügbaren Bytes. Kein Nachweis der Erstverfügbarkeit."""
    ergebnis = {}
    for key, quelle in unterlagen().items():
        datei = ordner / quelle["datei"]
        fordere(datei.is_file() and datei.stat().st_size == quelle["bytes"]
                and sha256(datei.read_bytes()).hexdigest() == quelle["sha256"],
                f"Originalfassung prüfen · {key}")
        ergebnis[key] = quelle["sha256"]
    return ergebnis


def vorlage(rolle, teil):
    fordere(teil in ("a2", "wohnen", "gesamt"), "Unbekannter Teil")
    d = bogen(rolle)
    if teil != "gesamt":
        d["felder"] = {k: v for k, v in d["felder"].items()
                       if k.endswith("-wohnen") == (teil == "wohnen")}
    return d


def pruefe(d, rolle, teil):
    ref = vorlage(rolle, teil)
    programme = unterlagen()
    fordere(isinstance(d, dict) and set(d) == set(ref) and type(d["fassung"]) is int
            and d["fassung"] == ref["fassung"] and d["rolle"] == rolle
            and d["informationsschluss"] == ref["informationsschluss"]
            and isinstance(d["felder"], dict) and d["felder"].keys() == ref["felder"].keys(),
            "Felder, Rolle oder Fassung passen nicht zur Abgabe")
    kennung(d["kuerzel"])
    zeit(d["abgegeben_am"])
    for key, eintrag in d["felder"].items():
        fordere(isinstance(eintrag, dict) and "bewertung" in eintrag and
                eintrag == dict(ref["felder"][key], bewertung=eintrag["bewertung"]),
                f"Quellfassung prüfen · {key}")
        w = eintrag["bewertung"]
        fordere(isinstance(w, dict) and set(w) == set(FELDER) and isinstance(w["code"], str)
                and w["code"] in CODES and w["abdeckung"] in KLASSEN, f"Bewertung prüfen · {key}")
        fordere(all(isinstance(w[k], str) and w[k].strip() for k in (*TEXT, "teilregel")),
                f"Begründung oder Teilregel fehlt · {key}")
        p, thema = key.split("-")
        seiten = w["seiten"]
        fordere(isinstance(seiten, list)
                and all(type(i) is int and 1 <= i <= programme[p]["seiten"] for i in seiten)
                and len(set(seiten)) == len(seiten), f"Seiten prüfen · {key}")
        suche = w["suchweg"]
        fordere(suche is None or (isinstance(suche, str) and suche.strip()),
                f"Suchweg als Text dokumentieren · {key}")
        if w["code"] == "schweigen":
            fordere(suche and w["abdeckung"] == "offen", f"Leermeldung prüfen · {key}")
        else:
            fordere(seiten, f"Fundstelle fehlt · {key}")
        cent = w["cent_pro_stunde"]
        if cent is not None:
            fordere(type(cent) is int and cent > 0 and thema == "arbeit"
                    and w["code"] in ("bestimmt", "auslegungsbedürftig")
                    and w["abdeckung"] != "offen", f"Unzulässiger Stundenbetrag · {key}")
        if thema == "arbeit" and w["abdeckung"] == "berechenbar":
            fordere(cent is not None, f"Vollständiger Stundenbetrag fehlt · {key}")


def paar(a, b, teil):
    for rolle, daten in (("A", a), ("B", b)):
        pruefe(daten, rolle, teil)
    fordere(kennung(a["kuerzel"]) != kennung(b["kuerzel"]), "Getrennte Kürzel erforderlich")


def ergaenze(anfang, ende):
    fordere(kennung(anfang["kuerzel"]) == kennung(ende["kuerzel"]),
            "Personenwechsel erfordert gesonderte Zuordnung")
    fordere(zeit(anfang["abgegeben_am"]) <= zeit(ende["abgegeben_am"]), "Wohnteil vor Erstabgabe")
    return dict(ende, felder={**anfang["felder"], **ende["felder"]})


def abgleich(a, b, teil, wohnen=None):
    """Die spätere Abgabe ergänzt genau sieben Felder, ohne die 14 älteren zu ändern."""
    paar(a, b, teil)
    if wohnen is not None:
        fordere(teil == "a2", "Doppelte Anrechnung")
        paar(*wohnen, "wohnen")
        a, b = ergaenze(a, wohnen[0]), ergaenze(b, wohnen[1])
    else:
        fordere(teil in ("gesamt", "a2"), "Wohnteil ohne Erstabgabe")
    differenzen = {}
    for key, feld in a["felder"].items():
        links, rechts = feld["bewertung"], b["felder"][key]["bewertung"]
        delta = [k for k in FELDER if links[k] != rechts[k]]
        if delta:
            differenzen[key] = {"abweichungen": delta, "A": feld, "B": b["felder"][key]}
    if len(a["felder"]) == 21:
        original = vergleich(a, b)["felder"]
        fordere({k: v["abweichungen"] for k, v in original.items() if v["abweichungen"]}
                == {k: v["abweichungen"] for k, v in differenzen.items()}, "Abgleich mit C2")
    return a, b, differenzen


def extern(pfad):
    ort = Path(pfad).resolve()
    fordere(ort != ROOT and ROOT not in ort.parents, "Außerhalb des Projekts arbeiten")
    return ort


def lesen(pfad):
    daten = extern(pfad).read_bytes()
    return json.loads(daten.decode("utf-8-sig"), object_pairs_hook=eindeutig), sha256(daten).hexdigest()


def schreiben(pfad, daten):
    roh = json.dumps(daten, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    with extern(pfad).open("x", encoding="utf-8") as datei:
        datei.write(roh)
