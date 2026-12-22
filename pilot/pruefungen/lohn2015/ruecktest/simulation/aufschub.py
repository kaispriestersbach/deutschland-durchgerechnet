"""Künstliche Ausgabenlücken und Nachkäufe über 13 Monate. Alle Beträge in Cent."""
import argparse
import json
from pathlib import Path
from typing import NamedTuple

from . import resilienz as r

# Freie monatliche Teilbudgets zur Untersuchung der Zuordnung, kein amtlicher Warenkorb.
BUDGET = {"essen": 30000, "mobilitaet": 7000, "teilnahme": 4000}
QUOTEN = (0, 50, 100)
PRIORITAETEN = ("kredit", "miete_zuerst")


class Ergebnis(NamedTuple):
    luecke_cent: int
    nachkauf_cent: int
    entfallen_cent: int
    offen_cent: int
    monate: int
    laengste_folge: int
    am_ende_belastet: int
    essen_min_cent: int
    essen_max_cent: int
    mobilitaet_min_cent: int
    mobilitaet_max_cent: int
    teilnahme_min_cent: int
    teilnahme_max_cent: int


def grenzen(bedarf, luecke, teil):
    if (any(type(x) is not int for x in (bedarf, luecke, teil))
            or not 0 <= luecke <= bedarf or not 0 <= teil <= bedarf):
        raise ValueError("Unmögliche Teilausgaben")
    return max(0, luecke-(bedarf-teil)), min(teil, luecke)


def bilanz(z):
    folge = dauer = monate = 0
    summen = {k: [0, 0] for k in BUDGET}
    for x in z:
        bedarf = x["bedarf_cent"]-x["warm_cent"]
        if sum(BUDGET.values()) > bedarf:
            raise ValueError("Teilbudgets übersteigen den übrigen Bedarf")
        belastet = x["verzicht_cent"] > 0 or x["rueckstand_cent"] > 0
        monate += belastet
        folge = folge+1 if belastet else 0
        dauer = max(dauer, folge)
        for k, betrag in BUDGET.items():
            for i, wert in enumerate(grenzen(bedarf, x["verzicht_cent"], betrag)):
                summen[k][i] += wert
    luecke, nach, weg = [sum(x[k+"_cent"] for x in z) for k in ("verzicht", "nachkauf", "entfallen")]
    offen = z[-1]["verschoben_cent"]
    if luecke != nach+weg+offen:
        raise ArithmeticError("Nachholbilanz offen")
    return Ergebnis(luecke, nach, weg, offen, monate, dauer, int(folge > 0),
                    *(v for paar in summen.values() for v in paar))


def versuch(regionen=24, laeufe=4):
    panel = {v: {q: {p: [] for p in r.soziales.PFADE} for q in QUOTEN} for v in PRIORITAETEN}
    for p, konten, phase in r.verlaeufe(regionen, laeufe):
        z = r.l.verlauf(konten, "bestand", phase=phase)["monate"]
        for v, varianten in panel.items():
            for q, pfade in varianten.items():
                pfade[p].append(bilanz(r.konto(z, r.VARIANTEN[v], nachholquote=q)))
    vergleich = {v: {str(q): {p: r.soziales.bilanz(list(zip(pfade["ohne"], daten)), laeufe)
                              for p, daten in pfade.items() if p != "ohne"}
                     for q, pfade in varianten.items()} for v, varianten in panel.items()}
    einzel = r.l.beispiele()["alleinerziehend"]["verzoegert"]["monate"]
    return dict(n=len(panel["kredit"][0]["ohne"]), regionen=regionen, laeufe=laeufe,
                teilbudgets_cent=BUDGET, zahlung="bestand", vergleich=vergleich,
                beispiel_neuantrag=r.konto(einzel, r.VARIANTEN["miete_zuerst"], nachholquote=50),
                freigabe=False, empirisch=None, s7=None, g3=None, lebenszufriedenheit=None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--kurz", action="store_true")
    args = parser.parse_args()
    daten = versuch(2, 2) if args.kurz else versuch()
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    (args.ausgabe/"ergebnis.json").write_text(json.dumps(daten, indent=2, allow_nan=False)+"\n",
                                              encoding="utf-8")
