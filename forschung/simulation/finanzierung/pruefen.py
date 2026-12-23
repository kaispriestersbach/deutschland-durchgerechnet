"""Reproduzierbare Ausgaben zu #80, ohne Einzeldaten oder Netzverbindung."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

from ..modell import JAHRE, WEGE, finanzieren, jahrgang, verteilung
from ..steuer.pruefen import tabelle
from ..steuer.regeln import IFO, PROGRAMM, fordere
from ..steuer.vergleich import DEZILE, PARTEIEN, TYPEN
from .faelle import LESARTEN, VERMOEGEN, gemeinsame_faelle, steuerkonto
from .rechnung import (STANDARD, buchungen, gegenproben, grenze, gruppen, nach_finanzierung,
                       nahe, paket, vergleiche)

ORT = Path(__file__).resolve().parent
ERGEBNIS = ORT / "ergebnisse"


def lesen(pfad):
    with pfad.open(encoding="utf-8", newline="") as datei:
        return list(csv.DictReader(datei, delimiter=";"))


def wechsel(werte):
    return int(min(werte) < -.005 and max(werte) > .005)


def vergleich_alt():
    # Alte durchgerechnete Gruppen einschließlich der Konsum- und Angebotsreaktion.
    from ..modell import STANDARD as REAKTION
    alt, fest = {}, {}
    for p in PARTEIEN:
        for weg in WEGE:
            for g, werte in jahrgang(p, 2026, REAKTION, weg)["gruppen"].items():
                alt[p, g, weg] = werte[2]
            for g, werte in jahrgang(p, 2026, STANDARD, weg)["gruppen"].items():
                fest[p, g, weg] = werte[2]
    fordere(sum(wechsel([alt[p, g, w] for w in WEGE]) for p in PARTEIEN for g in DEZILE) == 38,
            "Früherer Lauf #101")
    return alt, fest


def rechnung():
    hh, konten = gemeinsame_faelle()
    ids = gruppen(hh)
    masse = sum(h["w"] for h in hh)
    nahe(masse, 49.108221, "Mio. Kernfamilien")
    nahe(sum(h["w"]*h["personen"] for h in hh), 83.513, "Personen")
    basis = verteilung(hh, [0.]*len(hh))
    alt, fest = vergleich_alt()
    zuvor = {(r["partei"], int(r["jahr"]), r["weg"]): r
             for r in lesen(ORT.parent/"steuer/ergebnisse/folge.csv")}
    aus = defaultdict(list)
    for p in PARTEIEN:
        steuern = {a: steuerkonto(hh, konten, p, a) for a in LESARTEN}
        schuld = defaultdict(float)
        for jahr in JAHRE:
            e = paket(hh, p, jahr, steuern[PROGRAMM])
            aus["konten"].extend(buchungen(hh, p, jahr, e, steuern[PROGRAMM][1]))
            if jahr == 2026:
                aus["annahmen"].extend(gegenproben(hh, p, steuern, e, ids))
                nachbau = paket(hh, p, jahr, steuern[IFO])
                for g, ix in ids.items():
                    masse_g = sum(hh[i]["w"] for i in ix)
                    teile = {k: sum(hh[i]["w"]*e[k][i] for i in ix)/masse_g
                             for k in ("steuer", "lohn", "preis", "co2", "rente", "vermoegen")}
                    aus["bausteine"].append(dict(partei=p, gruppe=g, **teile, vor=sum(teile.values())))
            werte = {}
            for weg in WEGE:
                f, r = nach_finanzierung(hh, p, jahr, e, weg, schuld[weg], basis)
                schuld[weg] = r["schuld"]
                teil = {g: vergleiche(hh, ix, f["ende"], f["last"]) for g, ix in ids.items()}
                if jahr == 2026:
                    probe = finanzieren(hh, nachbau, STANDARD, weg, 0.)
                    for g in DEZILE+TYPEN:
                        ix = ids[g]
                        start, statisch = alt[p, g, weg], fest[p, g, weg]
                        eigen = sum(hh[i]["w"]*probe["ende"][i] for i in ix)/teil[g]["mio"]
                        neu = teil[g]["nach"]
                        aus["bruecke"].append(dict(partei=p, gruppe=g, weg=weg,
                            alt=start, ohne_reaktion=statisch-start, bestand_und_nachbau=eigen-statisch,
                            programmannahmen=neu-eigen, neu=neu))
                for achse in (DEZILE, TYPEN, VERMOEGEN, ("Transferbezug", "Ohne Transferbezug")):
                    for k in ("vor", "nach", "gewinn", "verlust", "umlage"):
                        nahe(sum(teil[g][k]*teil[g]["mio"] for g in achse)/masse,
                             teil["Gesamt"][k], "Gruppensumme "+k)
                aus["jahre"].append(dict(**r, **{k: v for k, v in teil["Gesamt"].items()
                                                if k not in ("umlage", "mio", "netto_alt")}))
                for g, z in teil.items():
                    aus["gruppen"].append(dict(partei=p, jahr=jahr, weg=weg, gruppe=g, **z))
                    werte[g, weg] = z["nach"]
                vorher = zuvor[p, jahr, weg]
                nahe(teil["Gesamt"]["vor"], float(vorher["vor"]), "Brücke zu #100")
                nahe(r["direkt"], float(vorher["staat_gesamt"]), "Primärsaldo #100")
                nahe(r["betriebe"], float(vorher["firmen"]), "Betriebe #100")
                aus["abgleich"].append(dict(partei=p, jahr=jahr, weg=weg,
                    bisher=float(vorher["nach"]), jetzt=teil["Gesamt"]["nach"],
                    differenz=teil["Gesamt"]["nach"]-float(vorher["nach"])))
            if jahr == 2026:
                for g, ix in ids.items():
                    neu = {w: werte[g, w] for w in WEGE}
                    bisher = {w: alt[p, g, w] for w in WEGE} if g in DEZILE+TYPEN else {}
                    schwelle = grenze(hh, ix, e, max(0., -sum(e["staat"].values())))
                    if neu["kredit"] > .005 and neu["netto"] < -.005:
                        fordere(schwelle is not None and 0 < schwelle < 100, "Fehlender Kipppunkt")
                    aus["wechsel"].append(dict(partei=p, gruppe=g, **neu, wechsel=wechsel(neu.values()),
                        netto_grenze=schwelle, wechsel_alt=wechsel(bisher.values()) if bisher else None,
                        **{"alt_"+w: bisher.get(w) for w in WEGE}))
    return aus


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    aus = rechnung()
    for name, zeilen in aus.items():
        pfad = ERGEBNIS / (name+".csv")
        daten = tabelle(zeilen).encode("utf-8")
        if args.schreiben:
            pfad.write_bytes(daten)
        else:
            fordere(pfad.read_bytes() == daten, str(pfad))
        print(name, len(zeilen))


if __name__ == "__main__":
    main()
