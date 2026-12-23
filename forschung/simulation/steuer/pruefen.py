"""Vergleich berechnen und Kontrolltabellen prüfen. Python 3.9 oder höher."""
import argparse
import csv
import io
import json
from pathlib import Path

from .bestand import ORT, bestand, lesen
from .diagnosen import diagnose, gewichtung, kalibrierung
from .regeln import BLOECKE, FELDER, fordere
from .vergleich import PARTEIEN, vergleich


def tabelle(zeilen):
    buf = io.StringIO()
    felder = list(dict.fromkeys(k for r in zeilen for k in r))
    writer = csv.DictWriter(buf, fieldnames=felder, delimiter=";", lineterminator="\n")
    writer.writeheader()
    for r in zeilen:
        writer.writerow({k: (round(v, 12 if k in ("mio", "gewicht_mio") else 6) or 0.)
                         if isinstance(v, float) else v for k, v in r.items()})
    return buf.getvalue()


def ausgabe(h):
    f = h.fall
    def paar(feld):
        return "/".join(str(round(getattr(a, feld)/100, 2)) for a in f.erw)
    return dict(id=h.id, typ=f.typ, gewicht_mio=h.w, herkunft=h.zelle, erwachsene=len(f.erw),
                ehe=int(f.ehe), alter=",".join(map(str, f.alter)), kg_volljaehrig=f.volljaehrig,
                lohn=paar("lohn"), gewinn=paar("gewinn"), rente=paar("rente"), kapital=paar("kapital"),
                ausbildung="/".join(str(int(a.ausbildung)) for a in f.erw),
                sonst=f.sonst/100, warm_monat=f.warm/100, stufe=f.stufe, geld=f.geld/100,
                betreuung=f.betreuung/100, uv=int(f.vorschuss), eigene_wohnung=int(f.wohnung),
                karenz=int(f.karenz), einkommensspitze=int(h.spitze))


def zuordnung():
    register = {r["ID"]: r["Programm"] for r in lesen("programmauftrag/r0/konsens/register.csv")}
    zugeordnet = set()
    for r in lesen("simulation/steuer/zuordnung.csv"):
        ids = r["register"].split()
        p, k = r["partei"], r["block"]
        fordere(p in PARTEIEN and k in BLOECKE and ids and r["bezug"] and
                all(register.get(i) == p for i in ids), "Falsche Zuordnung "+str(r))
        zugeordnet.add((p, k))
    return zugeordnet


def berechnen():
    register = zuordnung()
    daten = bestand()
    gruppen, zerlegung, budget, einzel = vergleich(daten)
    # Der alte Jahreslauf braucht den ifo-Import. Erst hier nach der eigenen
    # Simulation weitere Kanäle an die frisch berechneten Konten anschließen.
    from .kopplung import folge, sozialwirkung
    sozial = list(sozialwirkung(daten, gruppen))
    kal = list(kalibrierung(daten, sozial[0]))
    jahre = list(folge(daten, einzel))
    beitraege, tests, pfade, anreiz = diagnose(daten, gruppen)
    for r in beitraege:
        if max(abs(r["allein"]), abs(r["beitrag"])) > 1e-6:
            fordere((r["partei"], r["block"]) in register, "Regel ohne Bezug")
    varianten = list(gewichtung(daten, einzel))
    for r in varianten:
        if r["variante"] == "standard":
            konten = next(z for z in budget if z["partei"] == r["partei"] and z["lesart"] == "Programm")
            fordere(abs(r["staat"]-konten["staat"]) < 1e-6, "Abgleich Staatskonto")
        elif r["variante"] == "ohne_silc":
            test = next(z for z in tests if z["partei"] == r["partei"] and z["test"] == "ohne_silc")
            fordere(abs(r["saldo"]-test["variante"]) < 1e-6, "Alternative Gewichtung")
    fordere(len(gruppen) == 119 and len(jahre) == 112 and len(beitraege) == 63, "Unvollständige Läufe")
    for r in einzel:
        fordere(abs(sum(r[k] for k in FELDER)-r["saldo"]) < 1e-6 and
                0 <= r["plus"]+r["minus"] <= 100.0000001, "Einzelrechnung")
    for r in budget:
        fordere(abs(r["haushalte"]+r["arbeitgeber"]+r["staat"]) < 1e-7, "Sektoren")
    return dict(vergleich=gruppen, zerlegung=zerlegung, staat=budget, kalibrierung=kal, regeln=beitraege,
                annahmen=tests, auslegung=pfade, folge=jahre,
                sozial=sozial, gewichtung=varianten, bevoelkerung=list(map(ausgabe, daten)),
                faelle=einzel, grenzlast=anreiz)


LOKAL = ("bevoelkerung", "faelle", "grenzlast")


def schreiben(tabellen, ziel):
    ziel.mkdir(exist_ok=True, parents=True)
    obj = {"parteien": PARTEIEN, "anzahl": len(tabellen["bevoelkerung"])}
    for k, zeilen in tabellen.items():
        s = tabelle(zeilen)
        (ziel/(k+".csv")).write_text(s, encoding="utf-8")
        if k not in LOKAL:
            obj[k] = list(csv.DictReader(io.StringIO(s), delimiter=";"))
    for datei in ("Methode.md", "zuordnung.csv"):
        (ziel/datei).write_bytes((ORT/datei).read_bytes())
    vorlage = (ORT/"ansicht.html").read_text(encoding="utf-8")
    fordere(vorlage.count("/*DATEN*/") == 1, "Ansicht")
    html = vorlage.replace("/*DATEN*/", json.dumps(obj, ensure_ascii=False, allow_nan=False,
                                                   separators=(",", ":")).replace("<", "\\u003c"))
    (ziel/"index.html").write_text(html, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--ziel", type=Path, default=ORT.parents[2]/"output/forschung/simulation/steuer")
    args = parser.parse_args()
    tabellen = berechnen()
    for k, z in tabellen.items():
        if k not in LOKAL:
            pfad = ORT/"ergebnisse"/(k+".csv")
            s = tabelle(z)
            if args.schreiben:
                pfad.parent.mkdir(exist_ok=True)
                pfad.write_text(s, encoding="utf-8")
            fordere(pfad.read_text(encoding="utf-8") == s, "Neue Ergebnisse in "+k)
    if args.lokal:
        schreiben(tabellen, args.ziel)
    print("Steuern und Transfers geprüft.", {k: len(v) for k, v in tabellen.items()})


if __name__ == "__main__":
    main()
