"""Vollständige Tage nach P07. Uhrzeiten 00–04 gehören zum Folgetag."""
from copy import deepcopy
from datetime import datetime, timedelta
from pathlib import Path
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "forschung"))
try:
    from p04.messung import minuten
    from p07.messung import personenzeit, tageskonto
finally:
    sys.path.pop(0)


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"G3 · {grund}")


def tagebuch(tag, haupt, parallel):
    start = datetime.fromisoformat(tag + "T04:00:00").replace(tzinfo=ZoneInfo("Europe/Berlin"))
    fordere((start + timedelta(days=1)).timestamp() - start.timestamp() == 86400,
            "Zeitumstellung gesondert auswerten")
    fordere(type(haupt) is list and type(parallel) is list, "Aufzeichnung unvollständig")
    fenster = {f"Z{i}": [] for i in range(1, 7)}
    for a, b, k in haupt:
        fordere(k in fenster, "Unbekannte Haupttätigkeit")
        fenster[k].append((a, b))
    konto = tageskonto(fenster)
    fordere(sum(b-a for a, b, _ in haupt) == 1440, "Doppelte Hauptminute innerhalb einer Tätigkeit")
    fordere(all(k == "Z3" for _, _, k in parallel), "Nur zusätzliche Sorgefenster erfasst")
    neben = minuten([(a, b) for a, b, _ in parallel])
    sorge = minuten(fenster["Z3"])
    fordere(not sorge & neben, "Gleiche Sorge als Haupt- und Nebenaktivität")
    return {"haupt": haupt, "parallel": parallel, "konto": konto,
            "parallel_minuten": len(neben), "sorge_eindeutig": len(sorge | neben)}


def bericht(muster):
    varianten, hilfe, kinder = {}, {}, {}
    personen = muster["personen"]
    fenster = list(muster["fenster_kind"].values())
    zeit = minuten(fenster)
    fordere(zeit == set(range(840, 900)), "Transferfenster prüfen")
    for v, aktiv in muster["zustaendig"].items():
        fordere(aktiv in personen or aktiv == "Kita", "Betreuung ungeklärt")
        varianten[v], hilfe[v] = {}, {}
        for person, eingabe in personen.items():
            f = deepcopy(eingabe)
            block, = [b for b in f["haupt"] if b[:2] == [840, 900]]
            fordere(block[2] == ("Z3" if person == muster["zustaendig"]["basis"] else "Z5"),
                    "Ausgangsplan prüfen")
            block[2] = "Z3" if person == aktiv else "Z5"
            varianten[v][person] = tagebuch(muster["tag"], **f)
            hilfe[v][person] = fenster if aktiv == person else []
        kinder[v] = {"zustaendig": aktiv,
                     "kindminuten": sum(b-a for a,b in fenster),
                     "private_personenminuten": sum(len(minuten(w)) for w in hilfe[v].values()),
                     "formelle_luecke_je_kind": {k: 0 if aktiv == "Kita" else b-a
                                                 for k, (a, b) in muster["fenster_kind"].items()}}
    return {"tag": muster["tag"], "beginn": "04:00", "ende": "04:00 Folgetag",
            "varianten": varianten, "transferfenster": kinder,
            "entlastung_minuten": {v: personenzeit(hilfe["basis"], x) for v, x in hilfe.items()}}


def teilhabetage(vor_ort, digital):
    """Pro Person und Tag je ein belegtes Ja, Nein oder unbekannt."""
    fordere(len(vor_ort) == len(digital) == 28 and
            all(type(x) is bool or x is None for x in [*vor_ort, *digital]), "28 Tage erforderlich")
    def grenzen(folge):
        return [sum(x is True for x in folge), sum(x is not False for x in folge)]
    beide = [True if a is True or b is True else None if None in (a, b) else False
             for a, b in zip(vor_ort, digital)]
    return {"vor_ort": grenzen(vor_ort), "digital": grenzen(digital), "vereinigung": grenzen(beide)}
