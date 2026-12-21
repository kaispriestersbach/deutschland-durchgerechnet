"""Vergleich der gesamten Haushaltsbudgets mit EUROMOD J2.0+. Siehe Budgetabgleich.md."""
import argparse
from collections import Counter
import csv
from dataclasses import replace
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from hashlib import sha256
import json
from pathlib import Path

from .abgaben import GRENZEN
from .euromod_abgleich import DATEIEN, personen
from .haushaltspruefung import Fall, TYPEN, faelle
from .transfers import HOECHST, haushalt

# Heizpauschalen der DE-Systeme 2015/16. Die tatsächliche Übernahme wird pro Fall geprüft.
HEIZUNG = {2015: (67, 85, 95), 2016: (70, 90, 100)}
FELDER = ("idhh", "idperson", "yem", "xhcrt", "xhc", "temp_maxrent", "temp_bhorent",
          "ils_dispy", "ils_tax", "ils_sicdy", "ils_ben", "bch00_s", "bunnc_s",
          "bho00_s", "bchot_s", "bsaot_s", "temp_77_s")
SCHALTER = [("MWA", False), ("BTA", False), ("BCA", False)]


def raster():
    """Zusätzliche Kunstfälle mit abgestimmten Wohnkosten und einem regulären Erstlohn."""
    for jahr, monat in ((2015, 9), (2016, 7)):
        for name, typ in TYPEN.items():
            n = 1 + typ.kind + bool(typ.zweit_cent)
            for kalt in (250, HOECHST[jahr][n-1][2]):
                warm = kalt + HEIZUNG[jahr][n-1]
                for euro in range(860, 3501, 10):
                    yield Fall(jahr, monat, name, (euro*100,), kalt*100, warm*100, 3)


def panel():
    alle = list(faelle())
    return {i: ("serie" if i <= len(alle) else "raster", f)
            for i, f in enumerate([*alle, *raster()], 1)}


def simulieren(pfad, ziel, daten):
    import euromod as em
    import pandas as pd

    for name, soll in DATEIEN.items():
        if sha256((pfad/name).read_bytes()).hexdigest() != soll:
            raise ValueError(f"Unbekannter Modellstand in {name}")
    with (pfad/"Input/DE_training_data.txt").open(encoding="utf-8-sig") as datei:
        spalten = next(csv.reader(datei, delimiter="\t"))+["poass"]
    modell = em.Model(str(pfad))
    if (str(em.__version__), str(modell.software_version)) != ("0.3.1", "3.8.8"):
        raise ValueError("Unbekannte Engine oder Connector-Version")
    for jahr in HEIZUNG:
        teil = {i: f for i, (_, f) in daten.items() if f.jahr == jahr}
        frame = pd.DataFrame(personen(teil))
        if set(frame.columns)-set(spalten) or len(spalten) != len(set(spalten)):
            raise ValueError("Unerwartete Eingabespalten")
        frame = frame.reindex(columns=spalten, fill_value=0.).astype(float)
        frame.to_csv(ziel/f"eingabe-{jahr}.tsv", sep="\t", index=False)
        for name in ("extern", "kontrolle"):
            parameter = {("$tsceepi_thres", "2"): f"{GRENZEN[jahr][1]//100}#m"}
            if name == "kontrolle":
                parameter["$bunnc_lone_rate1", "17"] = "0.36"
            sim = modell["DE"][f"DE_{jahr}"].run(
                frame.copy(), f"DE_{jahr}_hhot", switches=SCHALTER, constantsToOverwrite=parameter)
            if sim.errors:
                raise ValueError(sim.errors)
            werte = sim.outputs[0][list(FELDER)]
            werte.to_csv(ziel/f"{name}-{jahr}.tsv", sep="\t", index=False)

    signatur = json.dumps(fingerabdruck(ziel, daten), indent=2)
    (ziel/"referenz.json").write_text(signatur+"\n", encoding="utf-8")


def fingerabdruck(ziel, daten):
    """Prüft beim erneuten Auswerten die Zuordnung zum selben lokalen Simulationslauf."""
    eingaben = list(personen({i: f for i, (_, f) in daten.items()}))
    vorlage = json.dumps([eingaben, SCHALTER, GRENZEN, DATEIEN], sort_keys=True, separators=(",", ":"))
    return dict(vorlage=sha256(vorlage.encode()).hexdigest(),
                tabellen={f"{k}-{j}": sha256((ziel/f"{k}-{j}.tsv").read_bytes()).hexdigest()
                          for j in HEIZUNG for k in ("extern", "kontrolle")})


def cent(euro):
    """Aggregierte Rohwerte vor der Cent-Rundung auf neun Dezimalstellen normalisieren."""
    euro = euro.quantize(Decimal("1e-9"), rounding=ROUND_HALF_UP)
    return int((100*euro).to_integral_value(rounding=ROUND_HALF_UP))


def summieren(teil, zeilen):
    """Referenzbudgets zuerst unabhängig von der Projektabrechnung rekonstruieren."""
    offen = {p["idperson"]: p for p in personen(teil)}
    summen = {i: Counter() for i in teil}
    for zeile in zeilen:
        if set(zeile) != set(FELDER):
            raise ValueError("Unbekanntes Ergebnisschema")
        try:
            z = {k: Decimal(str(v)) for k, v in zeile.items()}
        except InvalidOperation as exc:
            raise ValueError("Unlesbarer Betrag") from exc
        if not all(v.is_finite() and v >= 0 for v in z.values()):
            raise ValueError("Fehlender oder unzulässiger Betrag")
        p = offen.pop(z.pop("idperson"), None)
        if not p or p["idhh"] != z.pop("idhh") or any(
                Decimal(str(p[k])) != z[k] for k in ("yem", "xhcrt", "xhc")):
            raise ValueError("Unbekannte oder doppelte Person, abweichender Lohn oder Miete")
        summen[p["idhh"]].update(z)
    if offen or not teil:
        raise ValueError("Unvollständige Ausgabe")
    for s in summen.values():
        leistungen = s["bch00_s"]+s["bunnc_s"]+s["bsaot_s"]+s["bho00_s"]+s["bchot_s"]
        einkommen = s["yem"]-s["ils_tax"]-s["ils_sicdy"]+s["ils_ben"]
        if max(abs(leistungen-s["ils_ben"]), abs(einkommen-s["ils_dispy"])) > Decimal("1e-9"):
            raise ValueError("Externe Einkommens- oder Transferidentität verletzt")
    return summen


def pfad(sgb, wg, kiz):
    return "+".join(k for k, v in (("SGB", sgb), ("WG", wg), ("KiZ", kiz)) if v) or "ohne"


def vergleich(i, art, f, s):
    typ = replace(TYPEN[f.typ], warm_cent=f.warm)
    x = haushalt(f.jahr, f.monat, f.jobs, typ, f.kalt, f.stufe)
    n = 1+typ.kind+bool(typ.zweit_cent)
    miete = cent(s["temp_maxrent"])
    kalt = cent(s["temp_bhorent"])
    if art == "raster" and (miete != f.warm or kalt != f.kalt):
        raise ValueError("Wohnkosten im Vergleichsraster nicht angeglichen")
    projekt = dict(sv=-x.beitraege, steuer=-x.steuer-x.soli, kg=x.kindergeld,
                   sgb=x.alg2, wg=x.wohngeld, kiz=x.kinderzuschlag)
    extern = dict(sv=-cent(s["ils_sicdy"]), steuer=-cent(s["ils_tax"]), kg=cent(s["bch00_s"]),
                  sgb=cent(s["bunnc_s"]+s["bsaot_s"]), wg=cent(s["bho00_s"]), kiz=cent(s["bchot_s"]))
    budget = cent(s["ils_dispy"])-f.warm
    diff = x.budget-budget
    rest = diff-sum(projekt[k]-extern[k] for k in projekt)
    if abs(rest) > 3 or x.budget != x.brutto+sum(projekt.values())-f.warm:
        raise ValueError("Budgetzerlegung nicht geschlossen")
    p, e = (pfad(z["sgb"], z["wg"], z["kiz"]) for z in (projekt, extern))
    # Diagnose im selben Projektmodell. Nur anerkannte Mieten ändern, tatsächliche
    # Warmmiete unverändert abziehen. Keine nachträgliche Korrektur der Hauptrechnung.
    alternativ = haushalt(f.jahr, f.monat, f.jobs, replace(typ, warm_cent=miete), kalt, 3)
    return dict(id=i, art=art, **f._asdict(), brutto=x.brutto, mehrjobs=len(f.jobs) > 1,
                warm_extern_anerkannt=miete, kalt_extern_anerkannt=kalt,
                kalt_projekt_anerkannt=min(f.kalt, HOECHST[f.jahr][n-1][f.stufe-1]*100),
                pfad_projekt=p, pfad_extern=e, pfad_abweichend=p != e,
                **{"projekt_"+k: v for k, v in projekt.items()},
                **{"extern_"+k: v for k, v in extern.items()},
                projekt_cent=x.budget, extern_cent=budget, diff_cent=diff, rundungsrest_cent=rest,
                diff_wohnvariante_cent=alternativ.verfuegbar-f.warm-budget)


def statistik(werte):
    return dict(n=len(werte), centgleich=werte.count(0), ueber_1_euro=sum(abs(v) > 100 for v in werte),
                ueber_10_euro=sum(abs(v) > 1000 for v in werte), maximum_cent=max(map(abs, werte)),
                mittel_cent=round(sum(werte)/len(werte), 2),
                mae_cent=round(sum(map(abs, werte))/len(werte), 2))


def bilanz(faelle):
    if not faelle:
        raise ValueError("Leere Fallgruppe")
    return dict(budget=statistik([z["diff_cent"] for z in faelle]),
                wohnvariante=statistik([z["diff_wohnvariante_cent"] for z in faelle]),
                komponenten={k: statistik([z["projekt_"+k]-z["extern_"+k] for z in faelle])
                             for k in ("sv", "steuer", "kg", "sgb", "wg", "kiz")},
                pfade=dict(sorted(Counter(z["pfad_projekt"]+" / "+z["pfad_extern"]
                                          for z in faelle).items())),
                pfad_abweichend=sum(z["pfad_abweichend"] for z in faelle),
                maximalfall=max(faelle, key=lambda z: abs(z["diff_cent"]))["id"])


def schritte(zeilen):
    """Vergleiche Budgetänderungen nur innerhalb der jeweiligen festen Rasterreihe."""
    paare = []
    vorher = {}
    for z in zeilen:
        key = z["jahr"], z["monat"], z["typ"], z["kalt"], z["warm"], z["stufe"]
        alt = vorher.get(key)
        vorher[key] = z
        if alt is None:
            continue
        if z["brutto"]-alt["brutto"] != 1000:
            raise ValueError("Kein Zehn-Euro-Schritt")
        p, e = (z[k]-alt[k] for k in ("projekt_cent", "extern_cent"))
        paare.append(dict(von=alt["id"], bis=z["id"], projekt_cent=p, extern_cent=e,
                          diff_cent=p-e, gegenlaeufig=p*e < 0))
    return paare


def einlesen(ziel, daten, name):
    summen = {}
    for jahr in HEIZUNG:
        teil = {i: f for i, (_, f) in daten.items() if f.jahr == jahr}
        with (ziel/f"{name}-{jahr}.tsv").open(encoding="utf-8") as datei:
            leser = csv.DictReader(datei, delimiter="\t")
            if tuple(leser.fieldnames or ()) != FELDER:
                raise ValueError("Falsches Referenzschema")
            summen.update(summieren(teil, leser))
    return summen


def kontrollieren(z, s, c):
    """Prüfe, dass die Gegenrechnung die KiZ-Obergrenze tatsächlich verschiebt."""
    zielgruppe = z["typ"] == "ein_elternteil"
    soll = {2015: 9576, 2016: 9696}[z["jahr"]] if zielgruppe else 0
    if cent(c["temp_77_s"]-s["temp_77_s"]) != soll or any(
            c[k] != s[k] for k in ("ils_sicdy", "ils_tax", "bch00_s", "temp_maxrent", "temp_bhorent")):
        raise ValueError("Unerwartete Änderung in der Gegenrechnung")
    z.update(obergrenze_extern=cent(s["temp_77_s"]), obergrenze_kontrolle=cent(c["temp_77_s"]),
             kontrolle_cent=cent(c["ils_dispy"])-z["warm"],
             pfad_kontrolle=pfad(cent(c["bunnc_s"]+c["bsaot_s"]), cent(c["bho00_s"]), cent(c["bchot_s"])),
             kontrolle_kiz=cent(c["bchot_s"]), kontrolle_wg=cent(c["bho00_s"]),
             kontrolle_sgb=cent(c["bunnc_s"]+c["bsaot_s"]))


def auswerten(ziel, daten):
    signatur = fingerabdruck(ziel, daten)
    if json.loads((ziel/"referenz.json").read_text(encoding="utf-8")) != signatur:
        raise ValueError("Veränderte Eingaben oder Referenzdateien, neuer Lauf erforderlich")
    summen = einlesen(ziel, daten, "extern")
    kontrolle = einlesen(ziel, daten, "kontrolle")
    zeilen = []
    for i, (art, f) in daten.items():
        z = vergleich(i, art, f, summen[i])
        kontrollieren(z, summen[i], kontrolle[i])
        zeilen.append(z)
    zielgruppe = [z for z in zeilen if z["art"] == "raster" and z["typ"] == "ein_elternteil"]
    nebenwirkung = Counter((z["typ"], z["kontrolle_cent"]-z["extern_cent"])
                           for z in zeilen if z["typ"] != "ein_elternteil"
                           and z["kontrolle_cent"] != z["extern_cent"])
    serie = [z for z in zeilen if z["art"] == "serie"]
    gitter = [z for z in zeilen if z["art"] == "raster"]
    paare = schritte(gitter)
    ergebnis = dict(modell="EUROMOD J2.0+", engine="3.8.8", connector="0.3.1", schalter=dict(SCHALTER),
                    referenz_sha256=signatur["tabellen"],
                    kontrolle_ein_elternteil_raster=dict(
                        budget=statistik([z["projekt_cent"]-z["kontrolle_cent"] for z in zielgruppe]),
                        pfad_abweichend=sum(z["pfad_projekt"] != z["pfad_kontrolle"] for z in zielgruppe),
                        gegenlaeufig=sum(p["gegenlaeufig"] for p in schritte(
                            [dict(z, extern_cent=z["kontrolle_cent"]) for z in zielgruppe]))),
                    kontrolle_nebenwirkung_alle=[dict(typ=t, diff_cent=d, n=n)
                                                   for (t, d), n in sorted(nebenwirkung.items())],
                    personen=sum(1 for _ in personen({i: f for i, (_, f) in daten.items()})),
                    empirisch=None, freigabe=False, serie=bilanz(serie),
                    serie_ohne_mehrjobs=bilanz([z for z in serie if not z["mehrjobs"]]),
                    serie_mehrjobs_nur_diagnose=bilanz([z for z in serie if z["mehrjobs"]]),
                    raster=bilanz(gitter),
                    raster_jahre={j: bilanz([z for z in gitter if z["jahr"] == j]) for j in HEIZUNG},
                    raster_typen={t: bilanz([z for z in gitter if z["typ"] == t]) for t in TYPEN},
                    schritte=statistik([z["diff_cent"] for z in paare]),
                    gegenlaeufig=sum(z["gegenlaeufig"] for z in paare),
                    gegenlaeufig_beide_ueber_1_euro=sum(z["gegenlaeufig"] and min(
                        abs(z["projekt_cent"]), abs(z["extern_cent"])) > 100 for z in paare))
    for name, liste in (("faelle", zeilen), ("schritte", paare)):
        with (ziel/f"{name}.csv").open("w", newline="", encoding="utf-8") as datei:
            writer = csv.DictWriter(datei, fieldnames=liste[0], delimiter=";")
            writer.writeheader()
            writer.writerows(liste)
    (ziel/"ergebnis.json").write_text(json.dumps(ergebnis, indent=2, ensure_ascii=False)+"\n",
                                      encoding="utf-8")
    return ergebnis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modell", type=Path)
    parser.add_argument("ziel", type=Path)
    parser.add_argument("--nur-auswerten", action="store_true")
    args = parser.parse_args()
    args.ziel.mkdir(exist_ok=True, parents=True)
    daten = panel()
    if not args.nur_auswerten:
        simulieren(args.modell.resolve(), args.ziel.resolve(), daten)
    bericht = auswerten(args.ziel, daten)
    print(json.dumps(bericht["raster"], indent=2))
