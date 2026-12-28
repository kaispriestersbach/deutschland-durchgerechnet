"""Gesamtbilanz mit den sieben Hauptpaketen aus Steuerlauf 6, 2026 bis 2029."""
import argparse
from collections import defaultdict
from math import fsum
from pathlib import Path

from ...deckung import modell as deckung
from ...finanzierung.pruefen import lesen
from ...finanzierung.rechnung import nahe
from ...modell import JAHRE, verteilung
from ...nutzen import modell as nutzen
from ...steuer.pruefen import tabelle
from ...steuer.regeln import fordere
from ...steuer.spitze.modell import antragsmodell
from ...steuer.ueberleitung.abgleich import modell, pruefe_haushalte
from ...steuer.versicherung.bestand import aufteilen, kontrolle
from .auswertung import CENT, gruppe, mittel, stabil
from .faelle import gemeinsam, konten, pruefe_steuer, regeln
from .gewichte import gegenprobe
from .proben import gegenproben
from .rechnung import VOLL, WEGE, finanzieren, jahrespaket, kassen, verteilschluessel

ORT = Path(__file__).resolve().parent


def sensitivitaet(aus, name, hh, ids, w, p, e, schluessel, konto):
    for weg in VOLL:
        ende, _, r = finanzieren(hh, e, konto, weg, 0., schluessel)
        for g, ix in ids.items():
            n = fsum(w[i] for i in ix)
            aus["proben"].append(dict(partei=p, jahr=2026, probe=name, weg=weg, gruppe=g,
                luecke=r["luecke"], nach=mittel(w, ix, ende),
                gewinn=100*fsum(w[i] for i in ix if ende[i] >= CENT)/n,
                verlust=100*fsum(w[i] for i in ix if ende[i] <= -CENT)/n))


def hauptjahr(aus, hh, ids, w, p, jahr, e, k, schluessel, basis, schuld, kumuliert):
    info = dict(partei=p, jahr=jahr)
    konto = kassen(e, k)
    aus["bausteine"].append(dict(**info, **k, direkt=konto["direkt"], teilfaelle=len(hh)))
    mittelwerte, einzeln = {}, {}
    for weg in WEGE:
        ende, last, r = finanzieren(hh, e, konto, weg, schuld[weg], schluessel)
        schuld[weg] = r["schuld"]
        if weg in VOLL:
            einzeln[weg] = ende
        if weg not in kumuliert:
            kumuliert[weg] = ende
        else:
            kumuliert[weg] = [x+y for x, y in zip(kumuliert[weg], ende)]
        for g, ix in ids.items():
            z = gruppe(w, ix, e["budget"], ende)
            mittelwerte[weg, g] = z
            aus["gruppen"].append(dict(**info, weg=weg, gruppe=g, **z))
        z = mittelwerte[weg, "Gesamt"]
        nahe(z["nach"]*z["mio"]/1000, r["haushalte"], "Familienbudget")
        nahe(z["last"]*z["mio"]/1000, r["umlage"], "Umlage")
        sozial = verteilung(hh, [x-y for x, y in zip(e["geld"], last)])
        aus["jahre"].append(dict(**info, weg=weg, **r, vor=z["vor"], nach=z["nach"],
            median=z["median"], gewinn=z["gewinn"], verlust=z["verlust"],
            gleich=z["gleich"], kippt=z["kippt"], schwelle=basis["schwelle"],
            arm_fix=sozial["arm_fix"]-basis["arm_fix"], arm_rel=sozial["arm"]-basis["arm"],
            kinder_fix=sozial["kinder"]-basis["kinder"], gini_punkte=100*(sozial["gini"]-basis["gini"])))
    aus["stabil"].extend(dict(**info, **z) for z in stabil(w, ids, einzeln, mittelwerte))


def bestand(aus, teil, q, pakete, probe=False):
    hh, ids, netto = gemeinsam(teil, q, pakete)
    ziel = None if probe else pruefe_steuer(hh, ids, netto)
    w = [h["w"] for h in hh]
    schluessel = verteilschluessel(hh)
    basis = verteilung(hh, [0.]*len(hh))
    titel, deck, essen = deckung.mittel(), deckung.register(), nutzen.essen(hh)
    print("Gegenprobe" if probe else "Hauptrechnung", len(hh), "Teilfälle", flush=True)
    for p, konto, last in konten(teil, hh, pakete, netto, ziel):
        schuld, kumuliert = defaultdict(float), {}
        for jahr in (JAHRE[:1] if probe else JAHRE):
            e, k = jahrespaket(hh, p, jahr, netto, konto, last, titel, deck, essen)
            if probe:
                sensitivitaet(aus, "gewichte", hh, ids, w, p, e, schluessel, kassen(e, k))
                continue
            hauptjahr(aus, hh, ids, w, p, jahr, e, k, schluessel, basis, schuld, kumuliert)
            if jahr == 2026:
                if k["kosten"]:
                    for name, faktor in (("kosten70", .7), ("kosten130", 1.3)):
                        sensitivitaet(aus, name, hh, ids, w, p, e, schluessel, kassen(e, k, faktor))
                if k["rv_zugang"] > 0:
                    sensitivitaet(aus, "vorsorge", hh, ids, w, p, e, schluessel, kassen(e, k, binden=True))
        if not probe:
            for weg in WEGE:
                for g, ix in ids.items():
                    z = gruppe(w, ix, kumuliert["kredit"], kumuliert[weg])
                    aus["vierjahre"].append(dict(partei=p, weg=weg, gruppe=g, **z))
        print(p, "geprüft", flush=True)


def ausgang():
    daten, wohnungen, teile, _ = modell()
    teil = list(aufteilen(daten))
    fordere(len(teil) == len({h.id for h in teil}) == 26061 and len(list(kontrolle(teil))) == 14
            and len(list(pruefe_haushalte(wohnungen, daten, teile))) == 5, "Lauf 6")
    return daten, wohnungen, teile, teil, antragsmodell()


def zusatz():
    """Gegenproben zu offenen Annahmen auf Grundlage der versionierten Hauptrechnung."""
    daten, _, _, teil, q = ausgang()
    return {"annahmen": list(gegenproben(teil, q, regeln(daten), lesen(ORT/"ergebnisse/gruppen.csv")))}


def berechnen():
    aus = defaultdict(list)
    daten, wohnungen, teile, teil, q = ausgang()
    neu, aus["gewichte"] = gegenprobe(daten, wohnungen, teile, teil, q)
    del wohnungen, teile
    pakete = regeln(daten)
    bestand(aus, teil, q, pakete)
    bestand(aus, neu, q, pakete, probe=True)
    return aus


def ausgeben(tabellen, schreiben):
    for name, rows in tabellen.items():
        pfad = ORT/"ergebnisse"/(name+".csv")
        daten = tabelle(rows).encode("utf-8")
        if schreiben:
            pfad.parent.mkdir(exist_ok=True, parents=True)
            pfad.write_bytes(daten)
        fordere(pfad.read_bytes() == daten, str(pfad))
        print(name, len(rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--teil", choices=("alles", "haupt", "annahmen"), default="alles",
                        help="Hauptrechnung und zusätzliche Gegenproben lassen sich getrennt prüfen")
    args = parser.parse_args()
    laeufe = {"haupt": (berechnen,), "annahmen": (zusatz,)}.get(args.teil, (berechnen, zusatz))
    for lauf in laeufe:
        ausgeben(lauf(), args.schreiben)


if __name__ == "__main__":
    main()
