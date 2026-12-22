"""Steuerzerlegung für das 4.240er-Raster. Keine individuelle Jahresveranlagung."""
import argparse
import csv
from decimal import Decimal as D, ROUND_CEILING
from hashlib import sha256
import json
from pathlib import Path

from . import abgaben as a, budgetabgleich as b

STUFEN = ("monat", "jahresstand", "splitting", "vorsorge", "ohne_sap",
          "stetig", "kindervergleich", "solibasis")
FELDER = ("idhh", "idperson", "yem", "ils_tax", "temp_taxinc", "tintaee_s", "tintalp_s",
          "tintasp_s", "tintapv_s", "txc_s", "tinjt_s", "tinit_s")


def tarif(jahr, x, stetig):
    """Tarif je Person in Euro. Hier reicht die zweite Progressionszone aus."""
    g, m, o, _, a1, b1, c1, _, _ = a.TARIF[jahr]
    if x > o:
        raise ValueError("Außerhalb des Prüfrasters")
    if not stetig:
        return D(a.einkommensteuer(jahr, int(max(0, x)*100)))/100
    if x <= g:
        return D(0)
    if x <= m:
        y = (x-g)/10000
        return (a1*y/100+1400)*y
    z = (x-m)/10000
    return (b1*z/100+2397)*z+D(c1)/100


def vorsorge(jahr, lohn, kind, extern):
    """Jährlicher Abzug für einen regulären Lohn in Euro, ohne Beitragsdeckel im Raster."""
    brutto = lohn*12
    rv = 60 if jahr == 2015 else 64
    pflege = 1175 if kind else 1425
    kv = (7300 if extern else 7000) + 10*a.KV_ZUSATZ[jahr]
    if extern:
        return D(brutto)*(9350*rv+(kv+pflege)*100)/10**9
    rv_cent = (brutto*rv//100)*935//10000
    sonst_cent = max(min(190000, brutto*12//100), brutto*(kv+pflege)//100000)
    return (D(rv_cent+sonst_cent)/100).to_integral_value(rounding=ROUND_CEILING)


def rechnung(fall):
    """Rechenschritte ohne externe Ausgaben. Alle Steuersummen als positive Last in Cent."""
    typ = b.TYPEN[fall.typ]
    jahr = fall.jahr
    if (jahr, fall.monat) not in ((2015, 9), (2016, 7)) or len(fall.jobs) != 1:
        raise ValueError("Nur September 2015 und Juli 2016 mit einem Erstlohn")
    loehne = fall.jobs + ((typ.zweit_cent,) if typ.zweit_cent else ())
    if any(type(x) is not int or not 86000 <= x <= 350000 for x in loehne):
        raise ValueError("Lohn außerhalb des Prüfrasters")
    n = len(loehne)
    klasse = 4 if n == 2 else 2 if typ.kind else 1
    entlastung = 1908 if klasse == 2 else 0
    kind = (3576 if jahr == 2015 else 3624) if typ.kind else 0
    kg = (188 if jahr == 2015 else 190)*6
    v = [vorsorge(jahr, x, typ.kind, False) for x in loehne]
    ve = sum(vorsorge(jahr, x, typ.kind, True) for x in loehne)
    einzel = [D(x*12)/100-1036-entlastung-p for x, p in zip(loehne, v)]
    gemeinsam = sum(einzel)/n
    neu = gemeinsam+(sum(v)-ve)/n
    werte = {"monat": sum(sum(a.lohnsteuer(jahr, fall.monat, x, klasse, typ.kind))
                           for x in loehne)}
    for stufe in STUFEN[1:]:
        basis = {"jahresstand": einzel, "splitting": [gemeinsam]*n,
                 "vorsorge": [neu]*n}.get(stufe, [neu+36]*n)
        stetig = stufe in ("stetig", "kindervergleich", "solibasis")
        steuer = soli = D(0)
        for x in basis:
            normal = tarif(jahr, x, stetig)
            mit_kind = tarif(jahr, x-kind, stetig)
            last = min(normal, mit_kind+kg) if stufe in ("kindervergleich", "solibasis") else normal
            grund = last if stufe == "solibasis" else mit_kind
            zuschlag = min(grund*55/1000, max(D(0), grund-972)/5)
            if not stetig:
                zuschlag = D(int(zuschlag*100))/100
            steuer += last
            soli += zuschlag
        werte[stufe] = b.cent((steuer+soli)/12)
    anker = sum(sum(a.jahresabzug(jahr, x*12, klasse, typ.kind)) for x in loehne)
    if werte["jahresstand"] != b.cent(D(anker)/1200):
        raise ValueError("Jahresanker stimmt nicht mit dem PAP-Modul überein")
    zwischen = dict(temp_taxinc=(neu+36)*n/12, tintaee_s=D(1000*n)/12,
                    tintalp_s=D(entlastung)/12, tintasp_s=D(0), tintapv_s=ve/12,
                    txc_s=soli/12, tinjt_s=(steuer+soli)/12 if n == 2 else D(0),
                    tinit_s=(steuer+soli)/12 if n == 1 else D(0), ils_tax=(steuer+soli)/12)
    return werte, zwischen


def externe_probe(modellpfad, ziel, daten):
    """Optional zwei neue EUROMOD-Läufe zur Prüfung der neun Zwischen- und Endwerte."""
    import euromod as em
    import pandas as pd

    for name, soll in b.DATEIEN.items():
        if sha256((modellpfad/name).read_bytes()).hexdigest() != soll:
            raise ValueError("Unbekannter Modellstand")
    modell = em.Model(str(modellpfad))
    if (str(em.__version__), str(modell.software_version)) != ("0.3.1", "3.8.8"):
        raise ValueError("Unbekannte Engine oder Connector-Version")
    with (modellpfad/"Input/DE_training_data.txt").open(encoding="utf-8-sig") as datei:
        spalten = next(csv.reader(datei, delimiter="\t"))+["poass"]
    for jahr in (2015, 2016):
        teil = {i:f for i,f in daten.items() if f.jahr == jahr}
        frame = pd.DataFrame(b.personen(teil))
        if set(frame.columns)-set(spalten) or len(spalten) != len(set(spalten)):
            raise ValueError("Ungültige Eingabespalten")
        frame = frame.reindex(columns=spalten, fill_value=0.).astype(float)
        sim = modell["DE"][f"DE_{jahr}"].run(
            frame, f"DE_{jahr}_hhot", switches=b.SCHALTER,
            constantsToOverwrite={("$tsceepi_thres","2"): f"{a.GRENZEN[jahr][1]//100}#m"})
        if sim.errors:
            raise ValueError(sim.errors)
        sim.outputs[0][list(FELDER)].to_csv(ziel/f"steuer-{jahr}.tsv", sep="\t", index=False)


def kontrolliere(teil, zeilen):
    offen = {p["idperson"]: p for p in b.personen(teil)}
    summen = {i:dict.fromkeys(FELDER[3:], D(0)) for i in teil}
    for r in zeilen:
        if set(r) != set(FELDER):
            raise ValueError("Ungültige Prüfspalten")
        p = offen.pop(D(r["idperson"]), None)
        if not p or D(r["idhh"]) != p["idhh"] or D(r["yem"]) != D(str(p["yem"])):
            raise ValueError("Unbekannte Person, doppelter oder veränderter Lohn")
        for k in FELDER[3:]:
            x = D(r[k])
            if not x.is_finite() or x < 0:
                raise ValueError("Unzulässiger Prüfwert")
            summen[p["idhh"]][k] += x
    if offen or not teil:
        raise ValueError("Unvollständige Prüfdaten")
    maximum = dict.fromkeys(FELDER[3:], D(0))
    for i, f in teil.items():
        _, soll = rechnung(f)
        for k, x in soll.items():
            maximum[k] = max(maximum[k], abs(x-summen[i][k]))
    return dict(n=len(teil), maximaler_abstand_euro={k:float(v) for k,v in maximum.items()},
                ueber_toleranz=sorted(k for k,v in maximum.items() if v > D("1e-9")))


def bilanz(zeilen):
    abstand = {k:b.statistik([z[k]-z["extern"] for z in zeilen]) for k in STUFEN}
    aenderung = {k:b.statistik([z[k]-z[vor] for z in zeilen])
                 for vor,k in zip(STUFEN, STUFEN[1:])}
    return dict(abstand_cent=abstand, schritt_cent=aenderung)


def budget(faelle, steuer):
    """Mechanischer Tausch einer Kontoposition bei unveränderten Transfers."""
    if len(faelle) != len(steuer):
        raise ValueError("Fallzahlen weichen ab")
    alt, neu = [], []
    for z, w in zip(faelle, steuer):
        if z["id"] != w["id"] or w["monat"] != -z["projekt_steuer"]:
            raise ValueError("Andere Projektabrechnung")
        alt.append(z)
        neu.append(dict(z, projekt_cent=z["projekt_cent"]+w["monat"]-w["extern"]))
    vorher = b.schritte(alt)
    nachher = b.schritte(neu)
    return dict(schritte=len(vorher), vorher=sum(p["gegenlaeufig"] for p in vorher),
                nachher=sum(p["gegenlaeufig"] for p in nachher),
                beide=sum(p["gegenlaeufig"] and q["gegenlaeufig"] for p,q in zip(vorher,nachher)),
                vorher_cent=b.statistik([z["projekt_cent"]-z["extern_cent"] for z in alt]),
                nachher_cent=b.statistik([z["projekt_cent"]-z["extern_cent"] for z in neu]))


def auswerten(quelle, ziel, modellpfad=None, probe=False):
    alle = b.panel()
    signatur = b.fingerabdruck(quelle, alle)
    if json.loads((quelle/"referenz.json").read_text(encoding="utf-8")) != signatur:
        raise ValueError("B-Referenzen haben sich geändert")
    daten = {i:f for i,(art,f) in alle.items() if art == "raster"}
    referenz = b.einlesen(quelle, alle, "extern")
    ziel.mkdir(parents=True, exist_ok=True)
    if modellpfad:
        externe_probe(modellpfad, ziel, daten)
    pruefung = {}
    if probe or modellpfad:
        for jahr in (2015, 2016):
            teil = {i:f for i,f in daten.items() if f.jahr == jahr}
            with (ziel/f"steuer-{jahr}.tsv").open(encoding="utf-8") as datei:
                pruefung[jahr] = kontrolliere(teil, csv.DictReader(datei, delimiter="\t"))
    zeilen, faelle = [], []
    for i, f in daten.items():
        w, _ = rechnung(f)
        z = b.vergleich(i, "raster", f, referenz[i])
        zeilen.append(dict(id=i, jahr=f.jahr, typ=f.typ, erstlohn_cent=f.jobs[0],
                           **w, extern=-z["extern_steuer"]))
        faelle.append(z)
    bericht = dict(freigabe=False, empirisch=None, referenz=signatur, zwischenwerte=pruefung,
                   gesamt=bilanz(zeilen), budget=budget(faelle, zeilen),
                   typen={t:bilanz([z for z in zeilen if z["typ"] == t]) for t in b.TYPEN},
                   jahre={j:bilanz([z for z in zeilen if z["jahr"] == j]) for j in (2015, 2016)})
    with (ziel/"stufen.csv").open("w", newline="", encoding="utf-8") as datei:
        writer = csv.DictWriter(datei, fieldnames=zeilen[0], delimiter=";")
        writer.writeheader()
        writer.writerows(zeilen)
    (ziel/"ergebnis.json").write_text(json.dumps(bericht, indent=2, ensure_ascii=False)+"\n",
                                       encoding="utf-8")
    return bericht


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("quelle", type=Path)
    p.add_argument("ziel", type=Path)
    p.add_argument("--modell", type=Path)
    p.add_argument("--probe", action="store_true", help="Vorhandene Zwischenwerttabellen prüfen")
    args = p.parse_args()
    ergebnis = auswerten(args.quelle, args.ziel, args.modell, args.probe)
    print(json.dumps(ergebnis["gesamt"]["abstand_cent"], indent=2))
