"""Alle sieben Ausschnitte mit zusätzlichen Deckungsvorschlägen durchrechnen."""
import argparse
from collections import defaultdict

from ..finanzierung.faelle import gemeinsame_faelle, steuerkonto
from ..finanzierung.pruefen import lesen, wechsel
from ..finanzierung.rechnung import STANDARD, gruppen, nach_finanzierung, nahe, paket, vergleiche
from ..modell import JAHRE, WEGE, finanzieren, verteilung
from ..steuer.pruefen import tabelle
from ..steuer.regeln import PROGRAMM, fordere
from ..steuer.vergleich import DEZILE, PARTEIEN, TYPEN
from .modell import ORT, anwenden, mittel, proben, register


def rechnung():
    aus = defaultdict(list)
    regeln = aus["register"] = register()
    titel = mittel()
    hh, konten = gemeinsame_faelle(mit_deckung=True)
    ids = gruppen(hh)
    nahe(sum(h["w"] for h in hh), 49.108221, "Masse")
    basis = verteilung(hh, [0.]*len(hh))
    tarif = steuerkonto(hh, konten, "gruene", "angleichung")
    alt = ORT.parent/"finanzierung/ergebnisse"
    jahre = {(r["partei"], int(r["jahr"]), r["weg"]): r for r in lesen(alt/"jahre.csv")}
    vorher = {(r["partei"], int(r["jahr"]), r["weg"], r["gruppe"]): r
              for r in lesen(alt/"gruppen.csv")}
    inventur = {(r["Partei"], r["Gruppe"]): r for r in lesen(ORT.parents[1]/"inventur/finanzierung.csv")}
    for p in PARTEIEN:
        steuer = steuerkonto(hh, konten, p, PROGRAMM)
        schulden = defaultdict(float)
        for jahr in JAHRE:
            start = paket(hh, p, jahr, steuer)
            args = hh, p, jahr, start, steuer, tarif, titel, regeln
            neu, posten = anwenden(*args)
            aus["konten"].extend(dict(partei=p, jahr=jahr, **r) for r in posten)
            deckung = sum(r["oeffentlich"] for r in posten)
            if jahr == 2026:
                for fall in ["null", "teil", *proben(p)]:
                    e, _ = anwenden(*args, fall)
                    f, r = nach_finanzierung(hh, p, jahr, e, "mix", 0., basis)
                    # Gruppenmittel aller vier Wege ohne erneute Quantilsberechnung.
                    enden = {w: (f if w == "mix" else finanzieren(hh, e, STANDARD, w, 0.))["ende"]
                             for w in WEGE}
                    for g, ix in ids.items():
                        masse = sum(hh[i]["w"] for i in ix)
                        werte = {w: sum(hh[i]["w"]*ende[i] for i in ix)/masse
                                 for w, ende in enden.items()}
                        aus["robustheit"].append(dict(partei=p, fall=fall, gruppe=g, **werte,
                                                         wechsel=wechsel(werte.values())))
                    z = vergleiche(hh, ids["Gesamt"], f["ende"], f["last"])
                    aus["proben"].append(dict(partei=p, fall=fall, deckung=r["direkt"]-sum(start["staat"].values()),
                        direkt=r["direkt"], luecke=r["luecke"], umlage=r["umlage"], saldo=r["saldo"],
                        betriebe=r["betriebe"], ausland=e["ausland"], nach=z["nach"], gewinn=z["gewinn"]))
            result = {}
            for weg in WEGE:
                key = p, jahr, weg
                a = jahre[key]
                # Nullprobe auf derselben feineren Fallteilung, eigener Schuldenpfad.
                f0, r0 = nach_finanzierung(hh, p, jahr, start, weg, schulden["alt", weg], basis)
                schulden["alt", weg] = r0["schuld"]
                for k in ("direkt", "haushalte", "betriebe", "umlage", "saldo", "schuld"):
                    nahe(r0[k], float(a[k]), "Ausgangslauf "+k)
                f, r = nach_finanzierung(hh, p, jahr, neu, weg, schulden["neu", weg], basis)
                schulden["neu", weg] = r["schuld"]
                nahe(r["direkt"]-r0["direkt"], deckung, "Primärsaldo")
                for g, ix in ids.items():
                    z = vergleiche(hh, ix, f["ende"], f["last"])
                    v = vorher[key+(g,)]
                    alt_mittel = sum(hh[i]["w"]*f0["ende"][i] for i in ix)/z["mio"]
                    nahe(alt_mittel, float(v["nach"]), "Ausgangsgruppe "+g)
                    result[g, weg] = z["nach"]
                    aus["gruppen"].append(dict(partei=p, jahr=jahr, weg=weg, gruppe=g,
                        alt=float(v["nach"]), delta=z["nach"]-alt_mittel, **z))
                    if g == "Gesamt":
                        aus["jahre"].append(dict(**r, ausland=neu["ausland"], deckung=deckung,
                            direkt_alt=r0["direkt"], schuld_alt=r0["schuld"], alt=alt_mittel,
                            nach=z["nach"], delta=z["nach"]-alt_mittel, median=z["median"],
                            gewinn=z["gewinn"], verlust=z["verlust"]))
            if jahr == 2026:
                for g in ("Gesamt", *DEZILE, *TYPEN):
                    a = inventur[p, "Mittel" if g == "Gesamt" else g]
                    historisch = [float(a[w]) for w in WEGE]
                    altwerte = [float(vorher[p, jahr, w, g]["nach"]) for w in WEGE]
                    werte = {w: result[g, w] for w in WEGE}
                    aus["wechsel"].append(dict(partei=p, gruppe=g, **werte,
                        bisher=wechsel(altwerte), neu=wechsel(werte.values()),
                        beide_alt=wechsel(historisch+altwerte),
                        beide_neu=wechsel(historisch+list(werte.values())),
                        beidseits_100=int(min(werte.values()) < -100 and max(werte.values()) > 100)))
        print(p, "geprüft", flush=True)
    fordere(len(aus["jahre"]) == 112 and len(aus["gruppen"]) == 2912, "Unvollständige Läufe")
    return aus


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, rows in rechnung().items():
        pfad = ORT/"ergebnisse"/(name+".csv")
        daten = tabelle(rows).encode("utf-8")
        if args.schreiben:
            pfad.write_bytes(daten)
        fordere(pfad.read_bytes() == daten, str(pfad))
        print(name, len(rows))
