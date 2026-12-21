"""Offline-Ansicht für das synthetische Haushaltspanel und den Ereignisvergleich."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from . import dynamik, ereignisse, exposition, resilienz, stoergrenzen as g

WERTE = ("belastet", "miete_offen", "verzicht_cent", "kredit_genutzt", "kredit_ende_cent")


def panel(h):
    if (h["freigabe"] is not False or h["empirisch"] is not None
            or h["lebenszufriedenheit"] is not None or h["panel"]["n"] != 4608
            or h["varianten"] != {k: v._asdict() for k, v in resilienz.VARIANTEN.items()}):
        raise ValueError("Vollständiges künstliches Haushaltspanel erwartet")
    auszug = {}
    for regel in resilienz.REGELN:
        auszug[regel] = {}
        for v in resilienz.VARIANTEN:
            paar = h["panel"]["vergleich"][regel][v]
            basis = paar["anhebung"]
            for pfad in ("anhebung", "beides"):
                for k in WERTE:
                    x = paar[pfad][k]
                    if (x["ohne"] != basis[k]["ohne"] or abs(x["mit"]-x["ohne"]-x["delta"]) > 1e-6
                            or sum(x["anzahl"].values()) != 4608
                            or not 0 <= x["mit"] or not 0 <= x["ohne"]
                            or (not k.endswith("_cent") and max(x["mit"], x["ohne"]) > 1)):
                        raise ValueError("Widersprüchliche Paardifferenz")
            auszug[regel][v] = {k: [basis[k]["ohne"], basis[k]["mit"], paar["beides"][k]["mit"]]
                               for k in WERTE}
    return auszug


def vergleich(d, audit):
    if (audit != ereignisse.audit() or d["register"] != audit or d["n"] != g.s.N
            or d["freigabe"] is not False or d["empirisch"] is not None
            or d["historischer_radius_cent"] is not None or d["unabhaengig_verblindet"] is not False):
        raise ValueError("Register oder Schockversuch nicht zuordenbar")
    reihen = {}
    for m in g.REGELN:
        zeilen = d["raster"][m]
        if [z["zusatz_cent"] for z in zeilen] != g.raster():
            raise ValueError("Unvollständiges Raster")
        reihen[m] = []
        for z in zeilen:
            w = {k: dynamik.zaehler(z["welten"][k], d["n"], d["zugelassen"]) for k in g.WELTEN}
            if w["plus"][0] != w["zwilling"][1] or z["gesamt_cent"] != g.REST+z["zusatz_cent"]:
                raise ValueError("Widerspruch im Schockversuch")
            reihen[m].append([z["gesamt_cent"]//100, w["plus"][0], w["krise"][1]])
    return reihen


def nachkaeufe(d, paare):
    if (d["n"] != 4608 or d["zahlung"] != "bestand" or d["freigabe"] is not False
            or any(d[k] is not None for k in ("empirisch", "s7", "g3", "lebenszufriedenheit"))):
        raise ValueError("Keine passenden Kunstfälle")
    result = {}
    for v in ("kredit", "miete_zuerst"):
        result[v] = {}
        for q in ("0", "50", "100"):
            x = d["vergleich"][v][q]["beides"]
            l, n, e, o = [x[k+"_cent"]["mit"] for k in ("luecke", "nachkauf", "entfallen", "offen")]
            if (min(l, n, e, o) < 0 or abs(l-n-e-o) > 1e-6
                    or (q == "0" and (n or o or e != paare["bestand"][v]["verzicht_cent"][2]))):
                raise ValueError("Abweichende Nachholbilanz")
            result[v][q] = [l, n, e, o, e-x["entfallen_cent"]["ohne"]]
    return result


def schreiben(ziel):
    def laden(name):
        return json.loads((ziel/name).read_bytes())
    d = laden("grenzen/ergebnis.json")
    for datei in ("plan", "auswahl"):
        if sha256((ziel/"grenzen"/(datei+".json")).read_bytes()).hexdigest() != d[datei+"_sha256"]:
            raise ValueError("Plan oder Auswahl verändert")
    paare = panel(laden("resilienz/ergebnis.json"))
    daten = dict(panel=paare, ereignisse=exposition.chronik(),
                 aufschub=nachkaeufe(laden("aufschub/ergebnis.json"), paare),
                 raster=vergleich(d, laden("ereignisse/audit.json")), zugelassen=d["zugelassen"])
    wert = json.dumps(daten, separators=(",", ":"), allow_nan=False).replace("<", r"\u003c")
    vorlage = Path(__file__).with_name("folgen.html").read_text(encoding="utf-8")
    (ziel/"Folgen.html").write_text(vorlage.replace("/*DATEN*/null", wert), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ziel", type=Path)
    schreiben(parser.parse_args().ziel)
