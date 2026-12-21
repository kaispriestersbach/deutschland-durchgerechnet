"""Optionaler JRC-Lauf mit hypothetischen Haushalten. Siehe Euromod.md."""
import argparse
import csv
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path

from .abgaben import GRENZEN, sozial
from .gettsim_abgleich import abstand, beitragsdiagnose
from .haushaltspruefung import TYPEN, faelle
from .transfers import kindergeld

ZWEIGE = {"KV": "tsceehl_s", "PV": "tsceeci_s", "RV": "tsceepi_s", "AV": "tsceeui_s"}
AUSGABE = ["idhh", "idperson", "yem", "bch00_s", *ZWEIGE.values(), "tscee_s"]
DATEIEN = {
    "XMLParam/Countries/DE/DE.xml": "202d172428f5c00cbaaa28ae4125eba0722e8d06317d279f8e17fe29363cd484",
    "XMLParam/Countries/DE/DE_DataConfig.xml": "67c9b21574a325b6102a5eadf73e1361ca7438e0207c6123e2a882102991ef9b",
}


def personen(panel):
    for i, f in panel.items():
        typ = TYPEN[f.typ]
        p = i*10+1
        for j, cent in enumerate([sum(f.jobs), typ.zweit_cent, 0]):
            if (j == 1 and not cent) or (j == 2 and not typ.kind):
                continue
            yield dict(idhh=i, idperson=p+j, idpartner=p+1-j if j < 2 and typ.zweit_cent else 0,
                       idmother=p if j == 2 else 0, idfather=p+1 if j == 2 and typ.zweit_cent else 0,
                       dag=[40, 39, 4][j], dgn=int(j == 1), dms=2 if typ.zweit_cent and j < 2 else 1,
                       dwt=1, les=3 if cent else (0 if j == 2 else 7), yem=cent/100, yemmy=12 if cent else 0,
                       lhw=typ.zweit_stunden*12/52 if j == 1 else (40 if cent else 0),
                       liwmy=12 if cent else 0,
                       xhc=f.warm/100 if not j else 0, xhcrt=f.kalt/100 if not j else 0, poass=0)


def vergleichen(panel, ausgabe, west):
    offen = {z["idperson"]: z for z in personen(panel)}
    kg = Counter()
    statistik = {}

    def messen(regel, nr, eigen, roh):
        cent, befund = abstand(regel, eigen, roh)
        s = statistik.setdefault(regel, dict(n=0, gleich=0, erst_nach_rundung=0,
                                             abweichung=0, maximum_cent=0))
        s["n"] += 1
        s[befund] += 1
        if abs(cent-eigen) > s["maximum_cent"]:
            s["maximum_cent"] = abs(cent-eigen)
            s["beispiel"] = dict(id=nr, projekt_cent=eigen, euromod_euro=roh)

    for z in ausgabe:
        p = z["idperson"]
        a = offen.pop(p, None)
        if not a or a["idhh"] != z["idhh"] or a["yem"] != z["yem"]:
            raise ValueError("Unbekannte Person, doppelte ID oder veränderter Lohn")
        i = a["idhh"]
        kg[i] += z["bch00_s"]
        f = panel[i]
        lohn = round(a["yem"]*100)
        if lohn <= 85000 or (p == 10*i+1 and len(f.jobs) != 1):
            continue
        kind = TYPEN[f.typ].kind
        werte = sozial(f.jahr, lohn, kind)
        if abs(sum(z[k] for k in ZWEIGE.values())-z["tscee_s"]) > 1e-9:
            raise ValueError("Beitragszweige ergeben nicht die Gesamtsumme")
        for (regel, feld), wert in zip(ZWEIGE.items(), werte):
            messen(regel, int(p), wert, z[feld])
            if west and beitragsdiagnose(f.jahr, lohn, kind, regel, z[feld]) == "ungeklärt":
                raise ValueError(f"Ungeklärter Rest im West-Lauf für {p} bei {regel}")
        messen("SV", int(p), sum(werte), z["tscee_s"])
    if offen or not panel:
        raise ValueError("Unvollständige Ausgabe")
    for i, f in panel.items():
        messen("KG", i, kindergeld(f.jahr, f.monat)[0] if TYPEN[f.typ].kind else 0, kg[i])
    return statistik


def lauf(modellpfad, ziel):
    import euromod as em
    import pandas as pd

    for name, soll in DATEIEN.items():
        if sha256((modellpfad/name).read_bytes()).hexdigest() != soll:
            raise ValueError(f"Unbekannter Modellstand in {name}")
    with (modellpfad/"Input/DE_training_data.txt").open(encoding="utf-8-sig") as datei:
        spalten = next(csv.reader(datei, delimiter="\t"))+["poass"]
    modell = em.Model(str(modellpfad))
    if (str(em.__version__), str(modell.software_version)) != ("0.3.1", "3.8.8"):
        raise ValueError("Unbekannte Engine oder Connector-Version")
    bericht = dict(connector="0.3.1", engine="3.8.8", modell="J2.0+", MWA=False,
                   freigabe=False, empirisch=None, jahre={})
    ziel.mkdir(exist_ok=True, parents=True)
    for jahr in (2015, 2016):
        panel = {i: f for i, f in enumerate(faelle(), 1) if f.jahr == jahr}
        daten = pd.DataFrame(personen(panel))
        if set(daten.columns)-set(spalten) or len(spalten) != len(set(spalten)):
            raise ValueError("Unerwartete Eingabespalten")
        daten = daten.reindex(columns=spalten, fill_value=0.).astype(float)
        daten.to_csv(ziel/f"eingabe-{jahr}.tsv", sep="\t", index=False)
        bilanz = bericht["jahre"][jahr] = dict(haushalte=len(panel), personen=len(daten))
        for variante in ("standard", "west"):
            west = variante == "west"
            parameter = {("$tsceepi_thres", "2"): f"{GRENZEN[jahr][1]//100}#m"} if west else None
            sim = modell["DE"][f"DE_{jahr}"].run(
                daten.copy(), f"DE_{jahr}_hhot", switches=[("MWA", False)], constantsToOverwrite=parameter)
            if sim.errors:
                raise ValueError(sim.errors)
            werte = sim.outputs[0][AUSGABE]
            werte.to_csv(ziel/f"{variante}-{jahr}.tsv", sep="\t", index=False)
            bilanz[variante] = vergleichen(panel, werte.to_dict("records"), west)
    (ziel/"ergebnis.json").write_text(json.dumps(bericht, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modell", type=Path)
    parser.add_argument("ziel", type=Path)
    args = parser.parse_args()
    lauf(args.modell.resolve(), args.ziel.resolve())
