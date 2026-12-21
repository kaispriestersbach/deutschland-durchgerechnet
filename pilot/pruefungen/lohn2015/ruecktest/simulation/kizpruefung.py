"""Historische KiZ-Grenzprüfung mit vierjährigen Einzelkindern und festen Löhnen."""
import argparse
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from hashlib import sha256
import json
from pathlib import Path

from . import budgetabgleich as b, transfers

# Euro. Alleinstehende, Partner, vierjähriges Kind, KiZ ab September 2015 bzw. Juli 2016.
WERTE = {2015: (399, 360, 234, 140), 2016: (404, 364, 237, 160)}
# Warmkosten Erwachsene allein, Paar und Kind aus Berichten 9 und 10.
WOHNEN = {2015: (2868+804, 4560+1008, 912+204), 2016: (3060+720, 4788+900, 960+192)}
VARIANTEN = ("original", "wohnanteil", "mehrbedarf", "beides")
BEISPIELE = (12736, 12741, 12742, 13535, 13536)


def runden(x):
    return int(D(x).to_integral_value(rounding=ROUND_HALF_UP))


def berichtsquote(jahr, paar):
    werte = WOHNEN[jahr]
    eltern = werte[int(paar)]
    return D(runden(D(eltern)*10000/(eltern+werte[2])))/10000


def wohnquote(jahr, paar):
    return {2015: (D(".7675"), D(".8325")), 2016: (D(".7664"), D(".8316"))}[jahr][int(paar)]


def saetze(jahr, warm, name):
    """Hilfskoeffizient für genau eine feste Warmmiete, nur im KiZ-Baustein."""
    if name not in VARIANTEN or type(warm) is not int or warm <= 0:
        raise ValueError("Unbekannte Variante oder Warmmiete")
    eins, zwei = D(".7553"), D(".832")
    if name in ("wohnanteil", "beides"):
        eins, zwei = wohnquote(jahr, False), wohnquote(jahr, True)
    if name in ("mehrbedarf", "beides"):
        eins += D(24)*WERTE[jahr][0]/warm
    return eins, zwei


def gruppen():
    panel = b.panel()
    for jahr in WERTE:
        daten = {i:f for i,(art,f) in panel.items()
                 if art == "raster" and f.jahr == jahr and f.typ != "allein"}
        for stufe in (True, False):
            yield jahr, stufe, {i:f for i,f in daten.items() if (f.kalt == 25000) == stufe}


def extern(modell, ziel):
    import euromod as em
    import pandas as pd

    for name, soll in b.DATEIEN.items():
        if sha256((modell/name).read_bytes()).hexdigest() != soll:
            raise ValueError("Unbekannter Modellstand")
    with (modell/"Input/DE_training_data.txt").open(encoding="utf-8-sig") as f:
        spalten = next(csv.reader(f, delimiter="\t"))+["poass"]
    engine = em.Model(str(modell))
    if (str(em.__version__), str(engine.software_version)) != ("0.3.1", "3.8.8"):
        raise ValueError("Unbekannte Engine oder Connector-Version")
    for jahr, stufe, teil in gruppen():
        warm, = {f.warm for f in teil.values() if f.typ == "ein_elternteil"}
        df = pd.DataFrame(b.personen(teil))
        if set(df.columns)-set(spalten):
            raise ValueError("Eingabespalte fehlt")
        df = df.reindex(columns=spalten, fill_value=0.).astype(float)
        for name in VARIANTEN:
            eins, zwei = saetze(jahr, warm, name)
            parameter = {("$tsceepi_thres", "2"): f"{b.GRENZEN[jahr][1]//100}#m"}
            if name != "original":
                parameter["$bchot_loneChild1_rate", "6"] = f"{eins:.14f}"
                parameter["$bchot_coupleChild1_rate", "11"] = f"{zwei:.14f}"
            sim = engine["DE"][f"DE_{jahr}"].run(
                df.copy(), f"DE_{jahr}_hhot", switches=b.SCHALTER, constantsToOverwrite=parameter)
            if sim.errors:
                raise ValueError(sim.errors)
            sp = list(b.FELDER)
            sim.outputs[0][sp].to_csv(ziel/f"{jahr}-{int(stufe)}-{name}.tsv",
                                      sep="\t", index=False)


def freibetrag(brutto):
    if type(brutto) is not int or brutto < 0:
        raise ValueError("Brutto in Cent erforderlich")
    # Nur Erwerbseinkommen, mindestens ein minderjähriges Kind.
    teile = ((0, 10000, 100), (10000, 100000, 20), (100000, 150000, 10))
    return runden(sum(max(0, min(brutto, bis)-ab)*satz for ab, bis, satz in teile)/D(100))


def pruefen(jahr, paar, warm, brutto, bereinigt, wohngeld, *, status="beantragt",
            bericht=None):
    """KiZ im September 2015 oder Juli 2016, ein vierjähriges Kind ohne eigenes Einkommen."""
    if (jahr not in WERTE or type(paar) is not bool or status not in
            ("beantragt", "kein_antrag_kein_bezug", "alle_verzichten") or
            any(type(v) is not int or v < 0 for v in (warm, brutto, bereinigt, wohngeld))
            or bereinigt > brutto):
        raise ValueError("Haushalt, Einkommen oder Antragsstatus prüfen")
    allein, partner, kind, maximum = WERTE[jahr]
    mehrbedarf = 0 if paar else allein*36
    eltern = (partner*200 if paar else allein*100)+mehrbedarf
    quote = wohnquote(jahr, paar) if bericht is None else berichtsquote(bericht, paar)
    bemessung = eltern+runden(warm*quote)
    grenze = bemessung+maximum*100
    stufen = max(0, bereinigt-bemessung)//1000
    vor = maximum*100-500*stufen if (brutto >= (90000 if paar else 60000)
                                    and bereinigt <= grenze) else 0
    # Alternative Behandlung allein bei Prüfung der Hilfebedürftigkeit.
    rest = eltern+warm+kind*100-bereinigt-(18400 if jahr == 2015 else 19000)-wohngeld-vor
    gedeckt = rest <= (mehrbedarf if status != "beantragt" else 0)
    return dict(mehrbedarf=mehrbedarf, bemessung=bemessung, grenze=grenze,
                anrechnung=bereinigt, abstand=grenze-bereinigt, stufen=stufen,
                vor_deckung=vor, restbedarf_voll=max(0, rest), kiz=vor if gedeckt else 0)


def diagnose(f, z):
    typ = b.TYPEN[f.typ]
    paar = bool(typ.zweit_cent)
    loehne = [f.jobs[0]]+([typ.zweit_cent] if paar else [])
    einkommen = sum(loehne)-sum(map(freibetrag, loehne))
    # Potenzielles Wohngeld auch bei gewähltem SGB-Pfad. Rechtsmodul wird hier mitbenutzt.
    wg_jahr = sum(transfers.person(f.jahr, f.monat, (x,), 4 if paar else 2, True).wogg_jahr
                  for x in loehne)
    frei = 0 if paar else (60000 if f.jahr == 2015 else 132000)
    wg = transfers.wohngeld(f.jahr, 3 if paar else 2, 3, f.kalt,
                            runden(max(0, wg_jahr-frei)/D(12)))

    def fall(sv, steuer, **kw):
        return pruefen(f.jahr, paar, f.warm, sum(loehne), einkommen+sv+steuer, wg, **kw)

    sv, steuer = z["projekt_sv"], z["projekt_steuer"]
    basis = fall(sv, steuer)
    if basis["kiz"] != z["projekt_kiz"]:
        raise ValueError("Prüfrechnung weicht vom Projekt ab")
    return dict(basis=basis, ohne_antrag=fall(sv, steuer, status="kein_antrag_kein_bezug"),
                bericht=fall(sv, steuer, bericht=f.jahr), bericht10=fall(sv, steuer, bericht=2016),
                steuer=fall(sv, z["extern_steuer"]),
                abgaben=fall(z["extern_sv"], z["extern_steuer"]))


def pruefe_grenze(f, name, wert):
    paar = f.typ != "ein_elternteil"
    allein, partner, _, maximum = WERTE[f.jahr]
    anteil = (wohnquote(f.jahr, paar) if name in ("wohnanteil", "beides")
              else D(".832") if paar else D(".7553"))
    prozent = 36 if name in ("mehrbedarf", "beides") else 12
    regel = partner*200 if paar else allein*(100+prozent)
    soll = regel+maximum*100+runden(anteil*f.warm)
    if wert != soll:
        raise ValueError(f"Obergrenze in {name} weicht ab: {wert} statt {soll}")


def bilanz(daten, ids):
    result = {}
    for name in VARIANTEN:
        reihe = [daten[i][name] for i in ids]
        paare = b.schritte(reihe)
        result[name] = dict(n=len(reihe), abweichende_pfade=sum(x["pfad_abweichend"] for x in reihe),
                            mae_cent=b.statistik([x["diff_cent"] for x in reihe])["mae_cent"],
                            schritte=len(paare), gegenlaeufig=sum(p["gegenlaeufig"] for p in paare))
    return result


def auswerten(ziel, referenz):
    daten, kontro, nachweis = {}, {}, {}
    with referenz.open(encoding="utf-8") as datei:
        for z in csv.DictReader(datei, delimiter=";"):
            if z["art"] == "raster" and z["typ"] != "allein":
                i = int(z["id"])
                if i in kontro:
                    raise ValueError("Doppelte Referenz")
                kontro[i] = z
    for jahr, stufe, teil in gruppen():
        for name in VARIANTEN:
            pfad = ziel/f"{jahr}-{int(stufe)}-{name}.tsv"
            nachweis[pfad.name] = sha256(pfad.read_bytes()).hexdigest()
            with pfad.open(encoding="utf-8") as datei:
                summen = b.summieren(teil, csv.DictReader(datei, delimiter="\t"))
            for i, f in teil.items():
                z = b.vergleich(i, "raster", f, summen[i])
                z["grenze"] = b.cent(summen[i]["temp_77_s"])
                pruefe_grenze(f, name, z["grenze"])
                daten.setdefault(i, {})[name] = z
                if name == "original":
                    if any(str(z[k]) != kontro[i][k] for k in ("projekt_cent", "extern_cent",
                            "extern_kiz", "extern_steuer", "extern_sv", "pfad_extern", "pfad_projekt")):
                        raise ValueError("Kontrolle gegen ursprünglichen Lauf fehlgeschlagen")
                    daten[i]["rechnung"] = diagnose(f, z)
                elif any(z[k] != daten[i]["original"][k] for k in
                         ("extern_steuer", "extern_sv", "extern_kg")):
                    raise ValueError("Weitere Komponenten beeinflusst")
    if len(daten) != 3180 or daten.keys() != kontro.keys():
        raise ValueError("Unvollständiges Vergleichsraster")
    ids = sorted(daten)
    paare = [i for i in ids if daten[i]["original"]["typ"] != "ein_elternteil"]
    if any(daten[i]["original"] != daten[i]["mehrbedarf"] or
           daten[i]["wohnanteil"] != daten[i]["beides"] for i in paare):
        raise ValueError("Änderung für Alleinerziehende beeinflusst Paare")
    einzel = [i for i in ids if daten[i]["original"]["typ"] == "ein_elternteil"]
    varianten = {}
    for name in ("ohne_antrag", "bericht", "bericht10", "steuer", "abgaben"):
        diff = [d["rechnung"][name]["kiz"]-d["rechnung"]["basis"]["kiz"] for d in daten.values()]
        varianten[name] = b.statistik(diff)
    result = dict(empirisch=None, freigabe=False, tabellen=nachweis, alle=bilanz(daten, ids),
                  paare=bilanz(daten, paare), alleinerziehend=bilanz(daten, einzel), varianten=varianten,
                  beispiele={i:daten[i] for i in BEISPIELE})
    (ziel/"ergebnis.json").write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n",
                                      encoding="utf-8")
    with (ziel/"vergleich.csv").open("w", encoding="utf-8", newline="") as datei:
        for i in ids:
            row = dict(id=i, typ=daten[i]["original"]["typ"])
            for name in VARIANTEN:
                for key in ("grenze", "extern_cent", "extern_kiz", "pfad_extern"):
                    row[name+"_"+key] = daten[i][name][key]
            for name, fall in daten[i]["rechnung"].items():
                row.update({name+"_"+k:v for k,v in fall.items()})
            if i == ids[0]:
                csvout = csv.DictWriter(datei, fieldnames=row, delimiter=";")
                csvout.writeheader()
            csvout.writerow(row)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ausgabe", required=True, type=Path)
    p.add_argument("--referenz", default=Path("output/forschung/abc/b/faelle.csv"), type=Path)
    p.add_argument("--modell", type=Path)
    args = p.parse_args()
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    if args.modell:
        extern(args.modell.resolve(), args.ausgabe)
    print(auswerten(args.ausgabe, args.referenz)["alle"])
