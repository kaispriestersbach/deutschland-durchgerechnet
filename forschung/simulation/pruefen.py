"""Alle Simulationen und lokalen Ansichten reproduzieren. Keine Netzzugriffe."""
import argparse
import csv
import io
import json
from collections import defaultdict
from pathlib import Path

from .abgleich import gegenprobe
from .basis import DEZILE, ORT, PAKETE, QUELLE, TYPEN, lesen, mittel, population, pruefe, steuerimpuls
from .modell import JAHRE, KANAELE, VARIANTEN, WEGE, lauf, referenz

VARIANTENNAMEN = {
    "reaktion": "Gemeinsamer Modelllauf", "statisch": "Ohne Arbeits-, Konsum- und Investitionsreaktion",
    "stufen": "Stufenweise Umsetzung, halbe Reaktion", "spaeter": "Beginn 2027",
    "typ": "Steuerwirkung nur nach Familientyp", "gradient": "Nur Typen fest, Einkommensprofil frei",
    "eng": "Nur ifo-Baustein und Finanzierung", "ohne_klima": "Ohne CO₂-Baustein",
    "ohne_preis": "Handel behält Preisdifferenz", "voll_preis": "Ganzer Korb, volle Weitergabe",
    "lohn_oben": "Volle Lohnbetroffenheit", "struktur": "Engere Einkommensklassen, Kindergewicht 0,5",
    "investition": "Kleinere Prämienbasis, schwache Investition", "zins": "Drei Prozent Realzins",
    "flach": "Vermögen oben flacher verteilt", "konzentriert": "Vermögen oben stärker konzentriert",
    "ohne_rente": "Ohne Rentenaufschlag", "ohne_vermoegen": "Ohne Vermögensteuer",
    "ohne_lohn": "Ohne zusätzlichen Mindestlohn", "ohne_firmen": "Ohne Unternehmenssteuer und Prämie",
    "ohne_steuer": "Ohne ifo-Baustein", "ohne_essen": "Ohne Lebensmittelreform",
    "ohne_rueckfluss": "Kein Steuerrückfluss aus Mehrkonsum",
    "ohne_reaktion_firmen": "Keine Investitionsreaktion",
    "konsum_hoch": "Hohe Konsumreaktion, starkes Gefälle",
    "konsum_gleich": "Einheitliche Konsumreaktion von 51 %",
}
WEGENAMEN = {"mix": "Halbe Umlage, halber Kredit", "netto": "Umlage nach Nettoeinkommen",
             "kopf": "Gleicher Betrag je Erwachsenen", "kredit": "Nur Kredit"}
OHNE = {"steuer": "ohne_steuer", "lohn": "ohne_lohn", "essen": "ohne_essen", "klima": "ohne_klima",
        "betrieb": "ohne_firmen", "rente": "ohne_rente", "vermoegen": "ohne_vermoegen"}


def abdeckung():
    auftrag = {r["Feld"]: r for r in lesen("../programmauftrag/anforderungen.csv")}
    register = {r["ID"]: r for r in lesen("../programmauftrag/r0/konsens/register.csv")}
    feld = defaultdict(list)
    zuordnung = set()
    for r in lesen("regeln.csv"):
        p, k = r["Partei"], r["Kanal"]
        pruefe(k in KANAELE and p in PAKETE and (p, k) not in zuordnung, "Doppelte Regel")
        zuordnung.add((p, k))
        for nr in r["Bezug"].split():
            z = register[nr]
            pruefe(z["Programm"] == p, "Fremder Programmbeleg")
            feld[p, z["Feld"]].append(nr)
    for p, r in PAKETE.items():
        for k, aktiv in (("essen", r["USt_Korb"] != "7"), ("betrieb", bool(r["Unternehmen"])),
                         ("lohn", bool(r["Lohnziel"])), ("klima", True),
                         ("vermoegen", p in ("bsw", "linke")), ("rente", p in ("linke", "bsw", "spd", "gruene"))):
            pruefe(((p, k) in zuordnung) == aktiv, "Abdeckung der Regeln")
    matrix = lesen("../programmauftrag/r0/konsens/matrix.csv")
    pruefe(len(auftrag) == 35 and len(matrix) == 245 and
           {(z["Programm"], z["Feld"]) for z in matrix} == {(p, f) for p in PAKETE for f in auftrag}
           and sum(int(z["Positionen"]) for z in matrix) == len(register), "Programmabdeckung")
    for z in matrix:
        p, f = z["Programm"], z["Feld"]
        belege = feld[p, f]
        status = "offen"
        if f == "HA":
            status = "Szenario"
        elif f == "ST":
            status = "ifo + Teilregel" if belege else "ifo"
        elif belege:
            status = "Referenz" if (f == "RE" and p in ("gruene", "spd")) or (
                p == "spd" and f == "KL") else "Teilregel"
        elif f in ("SO", "FA", "GE", "WO"):
            status = "im ifo-Paket ungeklärt"
        elif z["Positionen"] == "0":
            status = "keine eigene Position"
        yield dict(partei=p, feld=f, thema=z["Thema"], auftrag=auftrag[f]["Auftrag"],
                   positionen=int(z["Positionen"]), stand=status, belege=" ".join(belege),
                   messung=auftrag[f]["Messung"])


def kalibrierung():
    hh = population()
    for p in PAKETE:
        x = [[h["netto"] for h in hh], steuerimpuls(p, 1), steuerimpuls(p, 2)]
        for t in ("Gesamt", *TYPEN, *DEZILE):
            ids = [i for i, h in enumerate(hh) if t in ("Gesamt", h["typ"], h["d"])]
            w = sum(hh[i]["w"] for i in ids)
            z = dict(partei=p, gruppe=t, millionen=w)
            for k, werte, ziel in zip(("netto", "statisch", "reaktion"), x, QUELLE[p, t]):
                wert = sum(hh[i]["w"]*werte[i] for i in ids)/w
                z[k+"_ifo"], z[k+"_modell"], z[k+"_abstand"] = ziel, wert, wert-ziel
                if t not in DEZILE:
                    pruefe(abs(wert-ziel) < (1 if t == "Gesamt" else 1e-5), "Typenabgleich")
            yield z
    pruefe(abs(mittel(hh, "essen")-12*333.77) < 1e-6, "Warenkorb")


def tabelle(zeilen):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(zeilen[0]), delimiter=";", lineterminator="\n")
    w.writeheader()
    for z in zeilen:
        w.writerow({k: round(v, 6) or 0. if isinstance(v, float) else v for k, v in z.items()})
    return buf.getvalue()


def rechnen():
    pruefe(set(VARIANTENNAMEN) == set(VARIANTEN) and set(WEGENAMEN) == set(WEGE), "Szenarien")
    daten, gruppen = [], []
    for name, m in VARIANTEN.items():
        for weg in WEGE:
            for p in PAKETE:
                for z in lauf(p, m, weg):
                    g = z.pop("gruppen")
                    kopf = dict(modell=name, partei=p, jahr=z["jahr"], weg=weg)
                    for k in (*TYPEN, *DEZILE):
                        alt, vor, nach, umlage, negativ = g[k]
                        gruppen.append(dict(**kopf, gruppe=k, netto_alt=alt, vor=vor, nach=nach,
                                            umlage=umlage, negativ=100*negativ))
                    daten.append(dict(modell=name, **z))
    pruefe(len(daten) == len(PAKETE)*len(JAHRE)*len(WEGE)*len(VARIANTEN), "Zeitpfad")
    return daten, gruppen


def zusammenfassen(daten, gruppen):
    index = {(z["modell"], z["partei"], z["weg"], z["jahr"]): z for z in daten}
    dezile = {(z["partei"], z["jahr"], z["gruppe"]): z["nach"] for z in gruppen
              if z["modell"] == "reaktion" and z["weg"] == "mix"}
    kern, beitraege = [], []
    for p in PAKETE:
        for j in JAHRE:
            for weg in WEGE:
                z = index["reaktion", p, weg, j]
                for k, ohne in OHNE.items():
                    alt = index[ohne, p, weg, j]
                    beitraege.append(dict(partei=p, jahr=j, weg=weg, kanal=k, **{
                        x: z[x]-alt[x] for x in ("vor", "nach", "staat", "schuld", "arm_fix", "gini")}))
                if weg == "mix":
                    kern.append(dict(**z, unten=dezile[p, j, "D1"], oben=dezile[p, j, "D10"],
                                     **{"nach_"+w: index["reaktion", p, w, j]["nach"] for w in WEGE}))
    return kern, beitraege


def kompakt(zeilen):
    return [list(zeilen[0]), [[round(x, 6) if isinstance(x, float) else x
                              for x in z.values()] for z in zeilen]]


def schreiben(ziel, tabellen):
    ziel.mkdir(parents=True, exist_ok=True)
    for k, werte in tabellen.items():
        (ziel/(k+".csv")).write_text(tabelle(werte), encoding="utf8")
    obj = dict(parteien={p: r["Titel"] for p, r in PAKETE.items()}, modelle=VARIANTENNAMEN,
               wege=WEGENAMEN, basis={k: referenz(m.breite, m.kind) for k, m in VARIANTEN.items()},
               regeln=lesen("regeln.csv"), **{k: kompakt(z) for k, z in tabellen.items()})
    vorlage = (ORT/"ansicht.html").read_text(encoding="utf8")
    pruefe(vorlage.count("/*ERGEBNISSE*/") == 1, "Vorlage")
    html = vorlage.replace("/*ERGEBNISSE*/", json.dumps(obj, ensure_ascii=False, allow_nan=False,
                                                        separators=(",", ":")).replace("<", "\\u003c"))
    (ziel/"index.html").write_text(html, encoding="utf8")
    print(ziel/"index.html")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true", help="Kontrolltabellen neu erstellen")
    parser.add_argument("--lokal", action="store_true", help="HTML und sämtliche CSV-Dateien ausgeben")
    parser.add_argument("--ziel", type=Path, default=ORT.parents[1]/"output/forschung/simulation")
    args = parser.parse_args()
    ab, kal, r2 = list(abdeckung()), list(kalibrierung()), list(gegenprobe())
    daten, gruppen = rechnen()
    kern, beitraege = zusammenfassen(daten, gruppen)
    for name, zeilen in (("jahre", kern), ("abgleich", kal), ("kontrolle", r2)):
        pfad = ORT/"ergebnisse"/(name+".csv")
        if args.schreiben:
            pfad.parent.mkdir(exist_ok=True)
            pfad.write_text(tabelle(zeilen), encoding="utf8")
        pruefe(pfad.read_text(encoding="utf8") == tabelle(zeilen), "Abweichung in "+name)
    if args.lokal:
        schreiben(args.ziel, dict(jahre=kern, abgleich=kal, kontrolle=r2, felder=ab,
                                  simulation=daten, gruppen=gruppen, beitraege=beitraege))
    print(f"{len(daten)} Jahresrechnungen, {len(gruppen)} Gruppenwerte, {len(beitraege)} Gegenproben, "
          f"{len(ab)} Programmfelder, {len(r2)} Profilvergleiche geprüft.")


if __name__ == "__main__":
    main()
