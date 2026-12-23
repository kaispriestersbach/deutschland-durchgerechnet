"""Fünfter Lauf für Steuern und Transfers. Sieben Hauptpakete und Szenarien."""
import argparse
import json
from math import fsum
from pathlib import Path

from ..bestand import ORT as STEUER, lesen
from ..bezug.kontrolle import vorgaben
from ..bezug.vergleich import arme_familien
from ..kopplung import folge, sozialwirkung
from ..pruefen import tabelle, zuordnung
from ..regeln import FELDER, PROGRAMM, Paket, fordere
from ..spitze.abgabe import abgaben
from ..spitze.modell import antragsmodell
from ..spitze.pruefen import pruefe_faelle
from ..ueberleitung.abgleich import modell, pruefe_haushalte
from ..ueberleitung.steuer import steuerklassen
from ..vergleich import ALLE, DEZILE, PARTEIEN, lauf, raenge, referenzzeilen, summen, vergleich
from .linke import beispiele
from .modell import hauptlauf, szenarien

ORT = Path(__file__).resolve().parent


def abgleich(daten, q, pakete):
    """Feste Ränge vor Reform, keine Neugewichtung zwischen Szenarien."""
    zeilen = list(raenge(list(referenzzeilen(daten, q))))
    def rechnen(m):
        return summen(zeilen, list(lauf(zeilen, m, bezugsmodell=q)))
    alt = {p: rechnen(Paket(p, PROGRAMM)) for p in PARTEIEN}
    weitere = {(p, v.code): rechnen(v.paket) for p in PARTEIEN for v in pakete[p]
               if v.art != "haupt"}
    return alt, weitere


def spanne(r, werte):
    """Endpunkte aus vollständigen Gruppenmitteln, kein Wechsel innerhalb einer Gruppe."""
    def mittel(z):
        return z["saldo"]
    kern = [v for v in werte if v["art"] != "probe"]
    a, b = min(kern, key=mittel), max(kern, key=mittel)
    z = [v for v in kern if v["art"] == "haupt"]
    fordere(len(z) == 1 and len(kern) >= 2 and z[0]["saldo"] == r["saldo"], "Hauptlauf")
    vorher, neu, ifo = z[0]["bisher"], r["saldo"], r["ifo"]
    naechste = min(kern, key=lambda v: abs(mittel(v)-ifo))
    return dict(partei=r["partei"], gruppe=r["gruppe"], szenarien=len(kern),
                bisher=vorher, haupt=neu, minimum=mittel(a), maximum=mittel(b),
                von=a["szenario"], bis=b["szenario"], ifo=ifo,
                abstand_alt=vorher-ifo, abstand=neu-ifo,
                abstand_min=mittel(a)-ifo, abstand_max=mittel(b)-ifo,
                verschiebung=neu-vorher, naeher=abs(vorher-ifo)-abs(neu-ifo),
                ifo_im_band=int(mittel(a) <= ifo <= mittel(b)),
                kleinster_betrag=abs(mittel(naechste)-ifo), naechste=naechste["szenario"],
                mit_proben_min=min(map(mittel, werte)), mit_proben_max=max(map(mittel, werte)))


def auswerten(neu, alt, weitere, pakete):
    stand = {(r["partei"], r["gruppe"]): r
             for r in lesen("simulation/steuer/ueberleitung/ergebnisse/vergleich.csv")}
    varianten, grenzen = [], []
    for r in neu:
        p, g = r["partei"], r["gruppe"]
        b, ref = alt[p][g], stand[p, g]
        fordere(all(abs(b[k]-float(ref[k])) <= 1e-6 for k in (
            "saldo", "gewicht", "netto", "ag", "staat", *FELDER))
            and abs(r["nachbau"]-float(ref["nachbau"])) <= 1e-6 and r["ifo"] == int(ref["ifo"]),
            "Basis oder Referenz aus Lauf 4 "+p+g)
        if p not in ("linke", "afd", "bsw"):
            fordere(all(r[k] == b[k] for k in b), "Geänderte Hauptvariante "+p)
        gruppe = []
        for v in pakete[p]:
            x = r if v.art == "haupt" else weitere[p, v.code][g]
            fordere(x["gewicht"] == b["gewicht"] and x["netto"] == b["netto"]
                    and abs(fsum(x[k] for k in FELDER)-x["saldo"]) < 1e-6
                    and abs(x["saldo"]-x["ag"]+x["staat"]) < 1e-6, "Gruppenkonten "+p+g)
            gruppe.append(dict(partei=p, gruppe=g, szenario=v.code, art=v.art, titel=v.titel,
                               bisher=b["saldo"], saldo=x["saldo"], ifo=r["ifo"],
                               abstand=x["saldo"]-r["ifo"], delta=x["saldo"]-b["saldo"],
                               gewicht=x["gewicht"], netto=x["netto"], ag=x["ag"], staat=x["staat"],
                               **{"delta_"+k: x[k]-b[k] for k in FELDER}))
        varianten.extend(gruppe)
        grenzen.append(spanne(r, gruppe))
    return grenzen, varianten


def bilanz(grenzen):
    for name, gruppen in (("Gesamt", ("Gesamt",)), ("D10", ("D10",)),
                           ("Zehntel", DEZILE), ("Alle", ALLE)):
        werte = [r for r in grenzen if r["gruppe"] in gruppen]
        def mittel(k):
            return fsum(abs(r[k]) for r in werte)/len(werte)
        a, b = mittel("abstand_alt"), mittel("abstand")
        yield dict(gruppe=name, n=len(werte), mae_alt=a, mae_neu=b, veraenderung=b-a,
                   prozent=100*(b-a)/a, ifo_im_band=sum(r["ifo_im_band"] for r in werte),
                   naeher=sum(r["naeher"] > 1e-6 for r in werte),
                   weiter=sum(r["naeher"] < -1e-6 for r in werte))


def berechnen():
    zuordnung()
    daten, hh, teile, _ = modell()
    q = antragsmodell()
    list(pruefe_haushalte(hh, daten, teile))
    ziele = list(vorgaben(daten, q))
    fordere(len(daten) == len({h.id for h in daten}) == 20097
            and len(ziele) == 52 and all(abs(r["wert"]-r["ziel"]) < 1e-7 for r in ziele)
            and len(list(steuerklassen(daten))) == 13, "Kalibrierung")
    del hh, teile
    haupt = hauptlauf()
    pakete, anteile = szenarien(daten)
    vorher, weitere = abgleich(daten, q, pakete)
    # Der bestehende Vergleich liest das ifo erst nach Abschluss der Programmläufe.
    neu, zerlegung, staat, einzel = vergleich(daten, q, haupt=haupt)
    pruefe_faelle(daten, einzel)
    fordere(len(neu) == len(ALLE)*len(PARTEIEN)
            and all(abs(r["haushalte"]+r["arbeitgeber"]+r["staat"]) < 1e-7 for r in staat),
            "Gesamtkonten")
    grenzen, varianten = auswerten(neu, vorher, weitere, pakete)
    lasten = abgaben(daten)
    for r in einzel:
        r["abgabe_folge_euro"] = lasten[r["partei"]][r["id"]]
    return dict(bandbreiten=grenzen, bilanz=list(bilanz(grenzen)), szenarien=varianten,
                vergleich=neu, zerlegung=zerlegung, staat=staat, kv=anteile,
                beispiele=list(beispiele(pakete["linke"])), kalibrierung=ziele,
                familien=list(arme_familien(einzel, daten)),
                sozial=list(sozialwirkung(daten, neu, q, haupt=haupt)),
                folge=list(folge(daten, einzel)))


def ansicht(tabellen, ziel):
    ziel.mkdir(exist_ok=True, parents=True)
    for k, r in tabellen.items():
        (ziel/(k+".csv")).write_text(tabelle(r), encoding="utf-8")
    for datei, name in (("Methode.md", "Methode.md"), ("README.md", "Ergebnisse.md")):
        text = (ORT/datei).read_text(encoding="utf-8").split("## Reproduktion")[0]
        (ziel/name).write_text(text.replace("(ergebnisse/", "(").rstrip()+"\n", encoding="utf-8")
    html = (ORT/"ansicht.html").read_text(encoding="utf-8")
    daten = {k: tabellen[k] for k in ("bandbreiten", "szenarien", "bilanz")}
    fordere(html.count("/*DATEN*/") == 1, "Platzhalter")
    (ziel/"index.html").write_text(html.replace("/*DATEN*/", json.dumps(
        dict(daten, parteien=PARTEIEN), allow_nan=False)), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--ziel", type=Path,
                        default=STEUER.parents[2]/"output/forschung/simulation/steuer/bandbreiten")
    args = parser.parse_args()
    tabellen = berechnen()
    for name, werte in tabellen.items():
        datei = ORT/"ergebnisse"/(name+".csv")
        s = tabelle(werte)
        if args.schreiben:
            datei.parent.mkdir(exist_ok=True, parents=True)
            datei.write_text(s, encoding="utf-8")
        fordere(datei.read_text(encoding="utf-8") == s, "Neue Ergebnisse in "+name)
    if args.lokal:
        ansicht(tabellen, args.ziel)
    print("Bandbreiten für sieben Programme geprüft.", {k: len(v) for k, v in tabellen.items()})


if __name__ == "__main__":
    main()
