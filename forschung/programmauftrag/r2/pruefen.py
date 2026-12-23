"""Reproduzierbare R2-Tabellen. Beträge in Euro, Anteile in Prozent."""
import argparse
import json
from pathlib import Path
import sys
from decimal import Decimal
from fractions import Fraction

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.erbe import FAELLE, berechnen
from programmauftrag.r2.modell import Modell, rechnen, fordere, ORT, PARTEIEN, VARIANTEN, INLAND, cent

LOKAL = ORT.parents[2] / "output/forschung/programmauftrag-2025/r2"


def euro(x):
    return "" if x is None else format(Decimal(x)/100, ".2f")


def geld(d):
    return {k: euro(x) for k, x in d.items()}


def prozent(x, y):
    return euro(cent(10000*x, y)) if y > 0 else ""


def raenge(m, ref):
    ergebnis = {i: {} for i in m.f}
    for achse in ("Einkommen", "Vermögen"):
        def wert(i):
            f = m.f[i]
            if achse == "Vermögen":
                return sum(m.bestand[i])
            gewicht = 10+5*(f["Erwachsene"]-1)+3*f["Kinder"]
            return Fraction(10*ref.hh[i]["Netto"], gewicht)
        ids = sorted(m.f, key=wert)
        for nr, i in enumerate(ids):
            fordere(not nr or nr % 4 or wert(i) > wert(ids[nr-1]), "Gleichstand im Rang")
            ergebnis[i][achse] = ("unten", "Mitte", "oben")[nr//4]
            ergebnis[i][achse+"_Rang"] = 1+sum(wert(x)<wert(i) for x in ids)
            ergebnis[i][achse+"_Basis"] = euro(round(wert(i)))
    return ergebnis


def gruppen(rang, basis, delta, ohne=False):
    ids = [i for i in delta if not ohne or i != "H4"]
    gewinn = sum(max(0, delta[i]) for i in ids)
    verlust = sum(max(0, -delta[i]) for i in ids)
    for achse in ("Einkommen", "Vermögen"):
        for gruppe in ("unten", "Mitte", "oben"):
            teil = [i for i in ids if rang[i][achse] == gruppe]
            plus = sum(max(0, delta[i]) for i in teil)
            minus = sum(max(0, -delta[i]) for i in teil)
            netto = sum(basis.hh[i]["Netto"] for i in teil)
            yield dict(Auswahl="ohne H4" if ohne else "alle", Achse=achse, Gruppe=gruppe,
                       Fälle=" ".join(teil), Gewinner=sum(delta[i] > 0 for i in teil),
                       Unverändert=sum(delta[i] == 0 for i in teil), Verlierer=sum(delta[i] < 0 for i in teil),
                       Gewinn=euro(plus), Verlust=euro(minus), Saldo=euro(plus-minus),
                       Pro_Haushalt=euro(cent(plus-minus, len(teil))), Netto_Basis=euro(netto),
                       Änderung_pct=prozent(plus-minus, netto), Anteil_Gewinn_pct=prozent(plus, gewinn),
                       Anteil_Verlust_pct=prozent(minus, verlust))


def erbfälle(m, rang):
    for e in FAELLE:
        basis = berechnen(e, "", m.w)
        for p in PARTEIEN:
            for alt in (False, True):
                a = berechnen(e, p, m.w, alt)
                yield dict(Partei=p, Variante="Alternative" if alt else "Ansatz", Fall=e.name,
                           Art=e.art, ID=e.id, **rang[e.id], Erwerb=e.wert, Früher=e.vorher,
                           Referenz=euro(basis["Steuerschuld"]), Jahre=a.pop("Jahre"), **geld(a),
                           Vorteil=euro(basis["Steuerschuld"]-a["Steuerschuld"]),
                           Sofortvorteil=euro(basis["Erste_Zahlung"]-a["Erste_Zahlung"]))


def zeile(m, info, i, a, basis, kasse, delta):
    b = basis.hh[i]
    grund = a["Netto"]-b["Netto"]
    fordere(delta == grund+a["Preisvorteil"], "Doppelte Preiswirkung")
    z = {k: x for k, x in a.items() if k != "Ausfallmonate"}
    return dict(**info, ID=i, **geld(z), Ausfallmonate=a["Ausfallmonate"],
                Referenznetto=euro(b["Netto"]), Nettoänderung=euro(grund),
                Nettoänderung_pct=prozent(grund, b["Netto"]), Vorteil=euro(delta),
                Vorteil_pct=prozent(delta, b["Netto"]), Real_2025=euro(m.r.real(delta, info["Jahr"])),
                Grenzlast_pct=prozent(12000-a["Mehrnetto"], 12000) if a["Mehrnetto"] is not None else "",
                Fehlbetrag=euro(kasse[i]["Fehlbetrag"]))


def status(nr):
    if nr in ("spd-27.1", "spd-22.1", "gruene-43.4", "gruene-z075002.1",
              "fdp-z016009.1", "fdp-19.7", "afd-24.1"):
        return "offen"
    if nr in ("afd-24.2", "afd-24.3", "union-18.3", "union-18.6"):
        return "Zugangs- oder Sanktionsprobe"
    if nr in ("afd-51.1", "fdp-9.1", "union-21.1", "spd-21.1", "N19"):
        return "Fortführung ohne eigene Differenz"
    if any(nr in r["Erbe"].split() for r in PARTEIEN.values()):
        return "isolierter Erwerbsfall"
    return "Teilrechnung mit Modellannahmen"


def quellen(m):
    prog = json.loads((ORT.parents[2] / "pilot/a2/register.json").read_text(encoding="utf-8"))["programme"]
    for nr, z in m.regeln.items():
        yield dict(Regel=nr, Umsetzung=status(nr), Partei=z["Programm"], PDF=z["PDF"], Textteil=z["Textteil"],
                   Lesart=z["Lesart"], Wert=z["Wert"], Einheit=z["Einheit"],
                   Offen=z["Offene_Annahme"], Quelle=prog[z["Programm"]]["url"]+"#page="+z["PDF"])


def auswerten():
    m = Modell()
    ref = rechnen(m)
    rang = raenge(m, ref[2026])
    tab = dict(quellen=list(quellen(m)), erbe=list(erbfälle(m, rang)), rang=[], haushalte=[],
               gruppen=[], staat=[], varianten=[])
    for i, f in m.f.items():
        tab["rang"].append(dict(ID=i, Typ=f["Typ"], **rang[i], Privat=euro(m.bestand[i][0]),
                                Betrieb=euro(m.bestand[i][1])))
    for jahr, t in ref.items():
        for i, a in t.hh.items():
            tab["haushalte"].append(zeile(m, dict(Variante="Direkt", Partei="Referenz", Jahr=jahr),
                                          i, a, t, t.kasse, 0))

    speziell = {"Arbeitsverweigerung": ("union",), "Rücklage H7": ("union",),
                "Zugang 9 Jahre": ("afd",), "Zugang 10 Jahre": ("afd",),
                "Tarifalternative": ("linke", "fdp"), "Vermögenstarif": ("linke", "bsw"), "Basis minus 20 %": ("linke", "bsw"),
                "Kein Antrag H1": ("gruene",)}
    for v in VARIANTEN:
        gegen = ref if v == "Direkt" else rechnen(m, v=v)
        for p in speziell.get(v, PARTEIEN):
            pfad = rechnen(m, p, v, gegen)
            for jahr, t in pfad.items():
                info = dict(Variante=v, Partei=p, Jahr=jahr)
                b = gegen[jahr]
                delta = {i: a["Rest"]-b.hh[i]["Rest"] for i, a in t.hh.items()}
                staat = t.journal.auszug(INLAND)
                alt = b.journal.auszug(INLAND)
                for i, a in t.hh.items():
                    z = zeile(m, info, i, a, b, t.kasse, delta[i])
                    if v == "Direkt":
                        tab["haushalte"].append(z)
                    else:
                        tab["varianten"].append({k: z[k] for k in (
                            "Variante", "Partei", "Jahr", "ID", "Referenznetto", "Netto", "Preisvorteil",
                            "Vermögensteuer", "Anspruch", "Bezug", "Ausfallmonate", "Zusatzlast",
                            "Vorteil", "Vorteil_pct", "Fehlbetrag")})
                if v == "Direkt":
                    for ohne in (False, True):
                        tab["gruppen"].extend(dict(**info, **row) for row in gruppen(rang, b, delta, ohne))
                steuern = {k: sum(a[k]-b.hh[i][k] for i, a in t.hh.items())
                           for k in ("ESt", "Kapitalsteuer", "Soli", "USt", "Vermögensteuer")}
                transfer = sum(a[k]-b.hh[i][k] for i, a in t.hh.items()
                               for k in ("ALG", "Bezug", "Kind", "Vorschuss"))
                firma = sum(t.journal.saldo[k]-b.journal.saldo[k] for k in m.r.b)
                fordere(transfer-sum(steuern.values()) == t.staat["Bedarf"], "Aufkommen")
                fordere(sum(delta.values())+firma+staat["Primärsaldo"]-alt["Primärsaldo"] == 0,
                        "Verteilungsabgleich")
                tab["staat"].append(dict(**info, **geld(dict(**steuern, Transfers=transfer,
                    Haushalte=sum(delta.values()), Betriebe=firma, **t.staat,
                    Änderung_Primärsaldo=staat["Primärsaldo"]-alt["Primärsaldo"],
                    Kasse_Referenz=alt["Kassenänderung"], Kasse_Reform=staat["Kassenänderung"]))))
    return tab


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true")
    args = parser.parse_args()
    tab = auswerten()
    for name, rows in tab.items():
        ziel = ORT / "ergebnisse" / (name+".csv")
        daten = csv_bytes(rows)
        if args.schreiben:
            ziel.parent.mkdir(exist_ok=True)
            ziel.write_bytes(daten)
        fordere(ziel.read_bytes() == daten, "Veraltete Tabelle "+name)
    if args.lokal:
        LOKAL.mkdir(parents=True, exist_ok=True)
        vorlage = (ORT / "ansicht.html").read_text(encoding="utf-8")
        tab["offen"] = {p: z["Offen"] for p, z in PARTEIEN.items()}
        inhalt = json.dumps(tab, ensure_ascii=False).replace("<", "\\u003c")
        (LOKAL / "index.html").write_text(vorlage.replace("__DATEN__", inhalt), encoding="utf-8")
    print(f"R2 · {len(tab['staat'])} Jahresvergleiche und {len(tab['erbe'])} Erwerbsvarianten geprüft. Synthetisch.")


if __name__ == "__main__":
    main()
