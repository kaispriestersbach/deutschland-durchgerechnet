"""Gesamtbilanz 2026–29 mit zwei Bezugsständen und separaten Demografiekonten."""
import argparse
from collections import defaultdict
from pathlib import Path

from ..ausgaben import modell as ausgaben
from ..ausgaben.pruefen import ergaenzen
from ..deckung import modell as deckung
from ..finanzierung.faelle import steuerkonto, verbinden
from ..finanzierung.pruefen import lesen, wechsel
from ..finanzierung.rechnung import gruppen, nach_finanzierung, nahe, paket
from ..modell import JAHRE, WEGE, summe, verteilung
from ..nutzen import modell as nutzen
from ..nutzen.pruefen import mittel, varianten
from ..steuer.bezug.familien import antragsmodell, population
from ..steuer.pruefen import tabelle
from ..steuer.regeln import PROGRAMM, fordere
from ..steuer.vergleich import PARTEIEN

ORT = Path(__file__).resolve().parent


def tisch(name, felder):
    zeilen = lesen(ORT.parent/name)
    index = {tuple(z[k] for k in felder): z for z in zeilen}
    fordere(len(index) == len(zeilen), "Mehrdeutige Zuordnung "+name)
    return index


def demografie():
    mi = tisch("migration/ergebnisse/differenzen.csv", ("partei", "jahr"))
    rv = tisch("alter/ergebnisse/oeffentlich.csv", ("partei", "jahr"))
    bw = tisch("alter/ergebnisse/barwerte.csv", ("partei", "bis"))
    for p in PARTEIEN:
        m = mi[p, "2029"]
        a = rv[p, "2045"]
        b = bw[p, "2070"]
        fordere(abs(float(m["gesamt"])-float(m["kassen"])-float(m["haushalte"])) < .00001,
                "Konten Migration")
        fordere(abs(float(b["nach_restlast"])-float(b["zahlungsbilanz"])+float(b["restlast"]))
                < .00001 and float(b["zins"]) == .02, "Bewertung der Restlast")
        yield dict(partei=p, personen_2029=m["ende"], erwerb_2029=m["erwerb_ende"],
                   migration_mio_2029=m["gesamt"], kassen_mrd_2045=a["kassenentlastung"],
                   konsolidiert_mrd_2045=a["entlastung"], zahlungen_bw_2070=b["zahlungsbilanz"],
                   restlast_bw_2070=b["restlast"], netto_bw_2070=b["nach_restlast"])


def rechnung():
    aus = defaultdict(list)
    aus["demografie"] = list(demografie())
    ziel = tisch("steuer/bezug/ergebnisse/vergleich.csv", ("partei", "gruppe"))
    vor = tisch("nutzen/ergebnisse/gruppen.csv", ("partei", "jahr", "weg", "gruppe"))
    alt = tisch("nutzen/ergebnisse/jahre.csv", ("partei", "jahr", "weg"))
    titel, regeln = deckung.mittel(), deckung.register()
    # Die Gewichte und Ranggrenzen von 9e91bc4 beruhen auf derselben Summenfolge wie #108.
    modell = antragsmodell(summieren=sum)
    daten = population(modell, summieren=sum)
    faelle, konten = verbinden(daten, True, modell)
    hh = nutzen.merkmale(ergaenzen(faelle, daten), daten)
    ids = gruppen(hh)
    nahe(sum(h["w"] for h in hh), 49.108221, "Familien")
    nahe(sum(h["w"]*h["personen"] for h in hh), 83.513, "Personen")
    fordere(len(daten) == 8239, "Ausgangsbestand")
    basis = verteilung(hh, [0.]*len(hh))
    tarif = steuerkonto(hh, konten, "gruene", "angleichung")
    essen = nutzen.essen(hh), nutzen.essen(hh, gradient=True)
    for p in PARTEIEN:
        steuer = steuerkonto(hh, konten, p, PROGRAMM)
        for g, ix in ids.items():
            if (p, g) in ziel:
                z = ziel.pop((p, g))
                nahe(mittel(hh, ix, steuer[0]), float(z["saldo"]), "Direktwirkung "+p+g)
                nahe(sum(hh[i]["w"] for i in ix), float(z["gewicht"]), "Gruppengewicht")
        schulden = defaultdict(float)
        for jahr in JAHRE:
            info = dict(partei=p, jahr=jahr)
            start = paket(hh, p, jahr, steuer)
            gedeckt, buch = deckung.anwenden(hh, p, jahr, start, steuer, tarif, titel, regeln)
            z = ausgaben.posten(p, jahr)
            brutto = ausgaben.anwenden(hh, gedeckt, z)
            v = varianten(hh, p, z, *essen)
            e = nutzen.anwenden(hh, brutto, {k: v[k] for k in nutzen.KANAELE})
            mehr = sum(x["mehr"] for x in z)
            beitrag = sum(x["oeffentlich"] for x in buch)
            grund = sum(start["staat"].values())
            nahe(grund+beitrag-mehr, sum(e["staat"].values()), "Primärsaldo")
            aus["bausteine"].append(dict(**info, **start["staat"], grund=grund,
                deckung=beitrag, mehr=mehr, **{k: summe(hh, v[k]) for k in nutzen.KANAELE},
                erspart=e["erspart"]))
            proben = {g: {k: mittel(hh, ix, x) for k, x in v.items()} for g, ix in ids.items()}
            werte = defaultdict(list)
            for weg in WEGE:
                key = p, str(jahr), weg
                f, r = nach_finanzierung(hh, p, jahr, e, weg, schulden[weg], basis)
                schulden[weg] = r["schuld"]
                for g, ix in ids.items():
                    a = vor.pop((*key, g))
                    nach = mittel(hh, ix, f["ende"])
                    m = proben[g]
                    ohne = nach-sum(m[k] for k in nutzen.KANAELE)
                    eng = ohne+m["kita"]+m["schule_taeglich"]+m["ticket"]
                    weit = ohne+m["kita"]+m["schule"]+m["ticket_deckel"]+m["netz_voll"]
                    anders = ohne+m["kita"]+m["schule_einkommen"]+m["ticket_personen"]+m["netz"]
                    bisher = float(a["nach"])
                    werte[g].append((bisher, nach))
                    aus["gruppen"].append(dict(**info, weg=weg, gruppe=g, bisher=bisher,
                        ohne_ersparnis=ohne, neu=nach, differenz=nach-bisher, eng=eng, weit=weit,
                        umverteilt=anders, wechsel_bezug=wechsel((bisher, nach))))
                    if g == "Gesamt":
                        nahe(nach*49.108221/1000, r["haushalte"], "Familienkonto")
                        nahe((nach-ohne)*49.108221/1000, e["erspart"], "Preiswirkung")
                        a0 = alt.pop(key)
                        nahe(bisher, float(a0["nach"]), "Ausgangsrechnung")
                        aus["jahre"].append(dict(**r, ausland=e["ausland"], sonstige=e["sonstige"],
                            direkt_alt=float(a0["direkt"]), schuld_alt=float(a0["schuld"]),
                            bisher=bisher, ohne_ersparnis=ohne, neu=nach, differenz=nach-bisher))
            for g, paare in werte.items():
                a, b = zip(*paare)
                aus["robustheit"].append(dict(**info, gruppe=g, wechsel_alt=wechsel(a),
                    wechsel_neu=wechsel(b), minimum=min(a+b), maximum=max(a+b),
                    wechsel_beide=wechsel(a+b), **dict(zip(WEGE, b))))
        print(p, "geprüft", flush=True)
    fordere(not (alt or vor or ziel), "Fehlende Vergleiche")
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
