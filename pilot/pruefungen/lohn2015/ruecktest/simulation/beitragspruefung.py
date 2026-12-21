"""Historische Muster und getrennte Dezimalrechnung, Beträge an der Schnittstelle in Cent."""
import argparse
import csv
from decimal import Decimal as D, ROUND_HALF_UP, localcontext
from hashlib import sha256
import json
from pathlib import Path
import re
from subprocess import check_output

from . import abgaben

ZWEIGE = ("KV", "PV", "RV", "AV")
# Januar 2015. SV-Brutto, KV, PV, RV, AV. Auszug ohne Personen- oder Arbeitgeberdaten.
MUSTER = ((366964, 30091, 4312, 34311, 5504),
          (420817, 33826, 4847, 39346, 6312),
          (323476, 26525, 3801, 30245, 4852))
# Quelle, Jahr, Brutto, Kind, KV-Zusatz in Basispunkten, Sollwerte nach Zuschlägen.
BEISPIELE = (
    ("rundschreiben_8", 2015, 55000, False, 80, (3200, 571, 3617, 581)),
    ("lohninfo_januar", 2016, 60000, True, 110, (3956, 543, 4320, 694)),
    *((f"muster_{i}", 2015, x, True, 90, tuple(werte))
      for i, (x, *werte) in enumerate(MUSTER, 1)),
)


def muster_pdf(pfad):
    """Prüft die fünf Beträge pro Zeile sowie die getrennten KV-Anteile im zweiten Fall."""
    if sha256(pfad.read_bytes()).hexdigest() != "32b37942fd02c9821b5ae0f0c8de203c43bc8fed48c46a627c2e3aa6f17d5614":
        raise ValueError("Unbekannte Musterfassung")
    def seite(n):
        return check_output(["pdftotext", "-layout", "-f", str(n), "-l", str(n),
                             str(pfad.resolve()), "-"]).decode()
    def zahlen(text):
        return [int(z.replace(",", "")) for z in re.findall(r"\b\d+,\d{2}\b", text)]
    ist = []
    for zeile in seite(58).splitlines():
        if zeile.strip().startswith("01/15"):
            brutto, kv, rv, av, pv = zahlen(zeile)[-7:-2]
            ist.append((brutto, kv, pv, rv, av))
    if tuple(ist) != MUSTER:
        raise ValueError("Lohnjournal unvollständig oder abweichend")
    werte = zahlen(seite(54))
    if not any(werte[i:i+5] == [412500, 420817, 30113, 39346, 6312]
               and werte[i+9:i+13] == [412500, 420817, 4847, 3713] for i in range(len(werte))):
        raise ValueError("KV-Aufteilung nicht gefunden")
    return len(ist)


def gegenrechnung(jahr, cent, kind, zusatz):
    """Voller Monat, ein Job, gewerblich, keine RV-Befreiung. Formeln nach DRV und BVV."""
    if (type(jahr) is not int or jahr not in (2015, 2016) or type(kind) is not bool
            or type(cent) is not int or not 1 <= cent <= 700000
            or type(zusatz) is not int or zusatz < 0):
        raise ValueError("Außerhalb des Prüfbereichs")
    with localcontext() as ctx:
        ctx.prec = 30
        ctx.rounding = ROUND_HALF_UP
        euro = D(cent)/100
        def betrag(basis, satz):
            return int((basis*D(satz)*100).to_integral_value())

        if euro <= 450:
            return 0, 0, betrag(max(175, euro), ".187")-betrag(euro, ".15"), 0
        a, b, kv, rv = {
            2015: ("1.2716875", "230.934375", 4125, 6050),
            2016: ("1.2759625", "234.568125", D("4237.50"), 6200),
        }[jahr]
        gleit = (D(a)*euro-D(b)).quantize(D(".01")) if euro <= 850 else None
        def anteil(grenze, halb, extra="0"):
            if gleit is None:
                basis = min(euro, grenze)
                return betrag(basis, halb)+betrag(basis, extra)
            gesamt = 2*betrag(gleit, halb)
            return gesamt-betrag(euro, halb)+betrag(gleit, extra)
        return (anteil(kv, ".073", D(zusatz)/10000), anteil(kv, ".01175", "0" if kind else ".0025"),
                anteil(rv, ".0935"), anteil(rv, ".015"))


def beispiele():
    ergebnisse = {}
    for quelle, jahr, x, kind, zusatz, soll in BEISPIELE:
        projekt = abgaben.sozial(jahr, x, kind, zusatz=zusatz)
        nachbau = gegenrechnung(jahr, x, kind, zusatz)
        ergebnisse[quelle] = dict(soll=soll, projekt=projekt, dezimal=nachbau,
                                  abweichungen=sum(a != b or a != c for a, b, c in zip(soll, projekt, nachbau)))
    return ergebnisse


def raster():
    kanten = (10000, 17500, 45000, 85000, 100000, 120000, 150000, 412500, 423750, 605000, 620000)
    return sorted(set(range(100, 700001, 100)) | {x+i for x in kanten for i in (-1, 0, 1)})


def pruefe_csv(datei):
    """Vollständiges Raster und Reihenfolge der sieben Felder aus GETTSIM 1.4.0 prüfen."""
    leser = csv.reader(datei, delimiter=";")
    if next(leser, None) != ["datum", "regel", "eingaben", "eigen_cent_oder_bool", "gettsim_euro_oder_bool",
                             "vergleich_cent_oder_bool", "befund"]:
        raise ValueError("Unbekannte CSV-Spalten")
    def beitraege():
        for z in leser:
            if len(z) != 7:
                raise ValueError("Unvollständige CSV-Zeile")
            if z[1] in ZWEIGE:
                yield z
    zeilen = beitraege()
    ergebnis = {}
    for datum, zusatz, deckel in (("2015-12-01", 90, 412500), ("2016-01-01", 110, 423750)):
        jahr = int(datum[:4])
        t = ergebnis[datum] = {}
        for x in raster():
            gruppe = "mini" if x <= 45000 else "gleitzone" if x <= 85000 else (
                "ab_kv_grenze" if x >= deckel else "regulaer_unter_kv_grenze")
            g = t.setdefault(gruppe, dict(n=0, projekt_abweichungen=0, gettsim_abweichungen=0,
                                         max_cent=0, je_zweig=dict.fromkeys(ZWEIGE, 0)))
            for kind in (False, True):
                soll = gegenrechnung(jahr, x, kind, zusatz)
                projekt = abgaben.sozial(jahr, x, kind)
                for zweig, wert, eigen in zip(ZWEIGE, soll, projekt):
                    row = next(zeilen, None)
                    if not row or row[:3] != [datum, zweig, str((x, kind))]:
                        raise ValueError("Fehlender, doppelter oder vertauschter Beitrag")
                    roh = D(row[4]).quantize(D("1e-9"), rounding=ROUND_HALF_UP)*100
                    extern = int(roh.to_integral_value(rounding=ROUND_HALF_UP))
                    befund = "abweichung" if extern != eigen else "gleich" if roh == eigen else "erst_nach_rundung"
                    if eigen != int(row[3]) or extern != int(row[5]) or row[6] != befund:
                        raise ValueError("Widerspruch zwischen CSV und aktueller Rechnung")
                    g["n"] += 1
                    g["projekt_abweichungen"] += eigen != wert
                    g["gettsim_abweichungen"] += extern != wert
                    g["je_zweig"][zweig] += extern != wert
                    g["max_cent"] = max(g["max_cent"], abs(extern-wert))
    if next(zeilen, None) is not None:
        raise ValueError("Unerwartete Beitragszeile")
    return ergebnis


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--muster", type=Path)
    parser.add_argument("--details", type=Path)
    args = parser.parse_args()
    proben = beispiele()
    daten = dict(empirisch=None, freigabe=False, reihenfolge=ZWEIGE, beispiele_cent=proben,
                 gepruefte_pdf_zeilen=muster_pdf(args.muster) if args.muster else None, raster=None)
    fehler = sum(x["abweichungen"] for x in proben.values())
    if args.details:
        with args.details.open(encoding="utf-8", newline="") as datei:
            daten["raster"] = pruefe_csv(datei)
        gruppen = [g for t in daten["raster"].values() for g in t.values()]
        daten["summe"] = {k: sum(g[k] for g in gruppen) for k in ("n", "projekt_abweichungen", "gettsim_abweichungen")}
        fehler += daten["summe"]["projekt_abweichungen"]
    print(json.dumps(daten, indent=2, ensure_ascii=False))
    if fehler:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
