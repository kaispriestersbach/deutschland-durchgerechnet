"""Ausgaben, Deckung und vier Restfinanzierungen auf denselben Familien."""
import argparse
from collections import defaultdict

from ..deckung import modell as deckung
from ..finanzierung.faelle import gemeinsame_faelle, steuerkonto
from ..finanzierung.pruefen import lesen, wechsel
from ..finanzierung.rechnung import STANDARD, gruppen, nach_finanzierung, nahe, paket, vergleiche
from ..modell import JAHRE, WEGE, finanzieren, summe, verteilung
from ..steuer.bestand import bestand
from ..steuer.pruefen import tabelle
from ..steuer.regeln import PROGRAMM, fordere
from ..steuer.vergleich import PARTEIEN
from .modell import FAELLE, ORT, anwenden, posten, register, zahlensuche


def ergaenzen(hh, daten=None):
    alter = {profil.id: profil.fall.alter for profil in (bestand() if daten is None else daten)}
    return [dict(h, babyzahl=alter[h["id"]].count(0), klein=sum(a < 2 for a in alter[h["id"]]))
            for h in hh]


def rechnung():
    aus = defaultdict(list)
    regeln = register()
    aus["register"] = list(regeln.values())
    aus["suche"] = list(zahlensuche(regeln))
    titel, deck = deckung.mittel(), deckung.register()
    faelle, konten = gemeinsame_faelle(mit_deckung=True)
    hh = ergaenzen(faelle)
    ids = gruppen(hh)
    nahe(sum(h["w"] for h in hh), 49.108221, "Masse")
    basis = verteilung(hh, [0.]*len(hh))
    tarif = steuerkonto(hh, konten, "gruene", "angleichung")
    alt = ORT.parent/"deckung/ergebnisse"
    jahre = {(r["partei"], int(r["jahr"]), r["weg"]): r for r in lesen(alt/"jahre.csv")}
    vorher = {(r["partei"], int(r["jahr"]), r["weg"], r["gruppe"]): float(r["nach"])
              for r in lesen(alt/"gruppen.csv")}
    for p in PARTEIEN:
        steuer = steuerkonto(hh, konten, p, PROGRAMM)
        schulden = defaultdict(float)
        for jahr in JAHRE:
            start = paket(hh, p, jahr, steuer)
            altpaket, _ = deckung.anwenden(hh, p, jahr, start, steuer, tarif, titel, deck)
            for fall in ("null", *FAELLE, *(("nato",) if p in ("gruene", "fdp") else ())):
                z = [] if fall == "null" else posten(p, jahr, fall)
                aktiv = {"modell", "variante"} if fall == "nato" else {"modell"}
                if fall != "null":
                    fordere({b["posten"] for b in z} == {k for (q, k), row in regeln.items()
                            if p == q and row["status"] in aktiv}, "Register "+p)
                e = anwenden(hh, altpaket, z)
                info = dict(partei=p, jahr=jahr, fall=fall)
                aus["konten"].extend(dict(**info, **row) for row in z)
                brutto = sum(row["brutto"] for row in z)
                rueck = sum(row["rueckfluss"] for row in z)
                direkt = sum(e["staat"].values())
                werte = defaultdict(dict)
                for weg in WEGE:
                    key = p, jahr, weg
                    a = jahre[key]
                    nahe(float(a["direkt"])-direkt, brutto-rueck, "Primärsaldo")
                    schuld = schulden[fall, weg]
                    zins = schuld*STANDARD.zins
                    if fall == "ansatz":
                        f, r = nach_finanzierung(hh, p, jahr, e, weg, schuld, basis)
                    else:
                        f = finanzieren(hh, e, STANDARD, weg, zins)
                    schulden[fall, weg] = schuld-f["saldo"]
                    haus = summe(hh, f["ende"])
                    nahe(haus+e["firma"]+e["ausland"]+e["sonstige"]+f["saldo"]+zins, 0., "Sektoren")
                    nahe(direkt-zins+f["umlage"], f["saldo"], "Saldo")
                    if fall == "null":
                        for k, wert in (("haushalte", haus), ("schuld", schulden[fall, weg]),
                                        ("umlage", f["umlage"]), ("saldo", f["saldo"])):
                            nahe(float(a[k]), wert, "Replikation "+k)
                    for g, ix in ids.items():
                        bisher = vorher[key+(g,)]
                        if fall == "ansatz":
                            v = vergleiche(hh, ix, f["ende"], f["last"])
                            nach = v["nach"]
                            aus["gruppen"].append(dict(**info, weg=weg, gruppe=g,
                                alt=bisher, delta=nach-bisher, **v))
                            if g == "Gesamt":
                                nahe(r["schuld"], schulden[fall, weg], "Schuld")
                                aus["jahre"].append(dict(**r, ausland=e["ausland"], sonstige=e["sonstige"],
                                    direkt_alt=float(a["direkt"]), schuld_alt=float(a["schuld"]),
                                    brutto=brutto, rueckfluss=rueck, mehr=brutto-rueck,
                                    alt=bisher, nach=nach, delta=nach-bisher, median=v["median"],
                                    gewinn=v["gewinn"], verlust=v["verlust"]))
                        else:
                            nach = sum(hh[i]["w"]*f["ende"][i] for i in ix)/sum(hh[i]["w"] for i in ix)
                            if fall == "null":
                                nahe(nach, bisher, "Replikation "+g)
                        werte[g][weg] = nach
                    aus["proben"].append(dict(**info, weg=weg, mehr=brutto-rueck, direkt=direkt,
                        luecke=max(0., zins-direkt), zins=zins, umlage=f["umlage"], saldo=f["saldo"],
                        schuld=schulden[fall, weg], nach=werte["Gesamt"][weg]))
                for g, mittel in werte.items():
                    aus["wechsel"].append(dict(**info, gruppe=g, **mittel, wechsel=wechsel(mittel.values())))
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
