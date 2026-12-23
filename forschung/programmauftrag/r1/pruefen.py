"""R1 · Auswertungen und Gegenproben aus derselben Monatsrechnung."""
import argparse
import csv
from dataclasses import asdict
from io import StringIO
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from programmauftrag.r0.p1 import pruefen as p1
from programmauftrag.r1.modell import (
    ORT, P1, JAHRE, WEGE, PAKET, INLAND, Lauf, Rahmen, rechnen, status, tabelle, fordere,
)

LOKAL = ORT.parents[2] / "output/forschung/programmauftrag-2025/r1"
HAUPT = ("Referenz",) + WEGE


def varianten():
    """Name, Lauf, eigene Referenzeinstellungen. Immer gegen die jeweils passende Basis."""
    for weg in WEGE:
        yield weg, Lauf(PAKET, weg), {}
    for k in PAKET + ("Geburt", "Versicherung", "Weiterarbeit", "Grenze", "Übertrag", "Kapital",
                      "Vermögen", "Abreise", "Prüfung", "Fonds", "Energie", "Wohnungen", "Rechtsprüfung"):
        yield k, Lauf((k,)), {}
    yield "Start 2027", Lauf(PAKET, start=2027), {}
    yield "Rentenfolge", Lauf(PAKET, rentenfolge="Untergrenze zuerst"), {}
    yield "Kredit 1 %", Lauf(PAKET, "Kredit", zins=100), {}
    yield "Kredit 5 %", Lauf(PAKET, "Kredit", zins=500), {}
    yield "Kredit begrenzt", Lauf(PAKET, "Kredit", kreditgrenze=500000), {}
    yield "Kürzung mit Schutz", Lauf(PAKET, "Kürzung", konsum_schuetzen=True), {}
    yield "Vermögen gesamt", Lauf(("Vermögen",), vermoegen="Gesamtwert"), {}
    yield "Geburt sofort", Lauf(("Geburt",), vorbeitraege=2000000), {}
    yield "Konzern", Lauf(("Wohnungen",), konzern=True), {}
    yield "Fonds Kredit", Lauf(("Fonds",), "Kredit"), {}
    yield "Lohn Entzug 90", Lauf(("Lohn",)), {"entzug": 9000}
    yield "Ziel indexiert", Lauf(PAKET, zielindex=True), {}
    yield "Basis indexiert", Lauf(PAKET), {"referenzindex": True}
    yield "Beide indexiert", Lauf(PAKET, zielindex=True), {"referenzindex": True}
    for weg in WEGE:
        yield "P1 " + weg, Lauf(("P1-Projekt",), weg), {}


def serie():
    r = Rahmen()
    b = rechnen(r)
    daten = {"Referenz": (r, b, b)}
    for name, lauf, abweichung in varianten():
        fordere(name not in daten, "Doppelte Auswertung")
        rahmen = Rahmen(**abweichung) if abweichung else r
        basis = rechnen(rahmen) if abweichung else b
        daten[name] = (rahmen, basis, rechnen(rahmen, lauf, basis))
    return daten


def kontrollen(daten):
    fragen = tabelle(P1 / "entscheidungen.csv", "Frage")
    nutzung = tabelle(ORT / "annahmen.csv", "Frage")
    fordere(fragen.keys() == nutzung.keys(), "P1-Bezug fehlt")
    for x in nutzung.values():
        fordere(set(x["Läufe"].split("|")) <= daten.keys(), "Gegenprobe ohne Lauf")
    for name, (r, basis, v) in daten.items():
        fordere(basis.stand == v.stand == r.stand, "Referenzwechsel")
        for jahr, t in v.jahre.items():
            ref = basis.jahre[jahr]
            hh, b, st = t["Haushalte"], t["Betriebe"], t["Staat"]
            fordere(sum(a["Lohn"] for a in hh.values()) == sum(a["Lohn"] for a in b.values()),
                    "Lohnabrechnung")
            fordere(sum(x["Einnahmen"] for k, x in st.items() if k in INLAND) ==
                    st["Inland"]["Einnahmen"] + st["Inland"]["Intern"], "Binneneinnahmen")
            fordere(sum(x["Laufend"] for k, x in st.items() if k in INLAND) ==
                    st["Inland"]["Laufend"] + st["Inland"]["Intern"], "Binnenausgaben")
            for konto in r.konten:
                saldo = sum(z.betrag * ((z.an == konto) - (z.von == konto))
                            for z in t["Journal"].zeilen)
                fordere(saldo == t["Journal"].saldo[konto], "Abgleich Konto " + konto)
            if name in WEGE:
                fordere(t["Betriebe"] == daten["Offen"][2].jahre[jahr]["Betriebe"],
                        "Ungleiche direkte Eingriffe")
                fordere(all(h["Monate"] == 12 for h in hh.values()), "Unvollständige Kohorte")
                # Nettoänderung, operative Änderung und EU-Beitrag müssen die
                # konsolidierte Primäränderung dieses Testpakets exakt aufwiegen.
                a, b0 = t["Ergebnis"], ref["Ergebnis"]
                fordere(a["Netto"] - b0["Netto"] + a["Betriebssaldo"] - b0["Betriebssaldo"]
                        + sum(st[k]["Primärsaldo"] - ref["Staat"][k]["Primärsaldo"]
                              for k in ("Inland", "EU")) == 0, "Sektorgrenze")
    # Vom separaten Beispiel aus R0 unabhängige Berechnung im Journal.
    for weg in WEGE:
        _, basis, v = daten["P1 " + weg]
        for jahr in JAHRE:
            ziel = [z for z in p1.proben.deckung(p1.proben.muster(), weg) if z["Jahr"] == jahr]
            z = v.jahre[jahr]
            for k in ("Restschuld", "Kassenlücke", "Bruttokredit", "Tilgung", "Zins"):
                feld = {"Restschuld": "Zusatzschuld", "Kassenlücke": "Lücke", "Bruttokredit": "Neu"}.get(k)
                ist = (z["Ergebnis"][feld] if feld else
                       z["Staat"]["Inland"][k] - basis.jahre[jahr]["Staat"]["Inland"][k])
                fordere(ist == 100 * sum(a[k] for a in ziel), f"P1-Abgleich {weg} {jahr} {k}")
    fordere(status(daten["P1 Kredit"][2])[2] == 2060, "P1-Schlussrate fehlt")


def auswerten(daten):
    tab = {k: [] for k in ("haushalte", "betriebe", "staat", "schuldendienst",
                           "varianten", "wechselwirkungen", "staende", "fallvergleich")}
    gesehen = set()
    for name, (r, basis, v) in daten.items():
        if r.stand not in gesehen:
            gesehen.add(r.stand)
            for jahr in JAHRE:
                p = r.pfad[str(jahr)]
                tab["staende"].append(dict(Stand=r.stand, Jahr=jahr, Wissen=r.d["Wissen"],
                    Modus=r.d["Modus"], Preise_2025_100=r.index[jahr], Herkunft=p["Herkunft"],
                    BIP_Umfeld_pct=p["BIP_real_kalenderbereinigt_pct"], HVPI_pct=p["HVPI_pct"],
                    Referenzindex=r.referenzindex, Grundfreibetrag=r.frei(jahr, Lauf(), ()),
                    Entzug_H1_bp=r.entzug, Referenznetto=basis.jahre[jahr]["Ergebnis"]["Netto"]))
        stand, luecke, folge = status(v)
        for rate in v.plan:
            tab["schuldendienst"].append(dict(Lauf=name, Zins_bp=v.lauf.zins, **rate))
        for jahr, t in v.jahre.items():
            z = t["Ergebnis"]
            ref = basis.jahre[jahr]
            beides = z["Monate"] == ref["Ergebnis"]["Monate"]
            def minus(k):
                return z[k] - ref["Ergebnis"][k]

            f = {h: x["Fehlbetrag"] for h, x in t["Liquidität"].items() if x["Fehlbetrag"]}
            info = dict(Lauf=name, Jahr=jahr)
            # Beträge ohne übereinstimmenden Beobachtungszeitraum bleiben leer.
            geld = "Wohnungen" not in v.lauf.regeln and "Rechtsprüfung" not in v.lauf.regeln
            vergleich = dict(**info, Monate_H7=t["Haushalte"]["H7"]["Monate"])
            for gruppe, feld in (("Haushalte", "Netto"), ("Betriebe", "Operativ")):
                for konto, aktuell in t[gruppe].items():
                    alt = ref[gruppe][konto]
                    gleich = alt.get("Monate") == aktuell.get("Monate")
                    vergleich[konto] = aktuell[feld] - alt[feld] if gleich and geld else None
            for konto, werte in t["Staat"].items():
                vergleich[konto] = werte["Direkt"] if geld else None
            vergleich["H2_Guthaben"] = t["Haushalte"]["H2"]["Guthaben"] if geld else None
            vergleich["H6_ALG"] = t["Haushalte"]["H6"]["ALG"] if geld else None
            vergleich["Wohnungen"] = z["Wohnungen"]
            vergleich["Rechtsstand"] = z["Rechtsstand"]
            tab["fallvergleich"].append(vergleich)
            tab["varianten"].append(dict(**info, Stand=r.stand, Regeln="|".join(v.lauf.regeln),
                Weg=v.lauf.weg, Start=v.lauf.start, **z,
                Delta_Netto=minus("Netto") if beides and geld else None,
                Delta_Betriebe=minus("Betriebssaldo") if geld else None,
                Delta_Primär=(t["Staat"]["Inland"]["Primärsaldo"] -
                              ref["Staat"]["Inland"]["Primärsaldo"]) if geld else None,
                Delta_EU=t["Staat"]["EU"]["Delta"] if geld else None, Fehlendes_Geld="|".join(f),
                Deckungsstatus_Lauf=stand, Lücken_bis_2029=luecke, Raten_ab_2030=folge))
            if name not in HAUPT:
                continue
            for k in ("Haushalte", "Betriebe", "Staat"):
                for konto, x in t[k].items():
                    row = dict(**info, Konto=konto, **x)
                    if k != "Staat":
                        row.update(t["Liquidität"][konto])
                        spalten = ("Netto", "Real", "Rest") if k == "Haushalte" else ("Operativ", "Kassenänderung")
                        for feld in spalten:
                            row["Delta_" + feld] = x[feld] - ref[k][konto][feld]
                    tab[k.lower()].append(row)
    for jahr in JAHRE:
        for konto in list(daten["Referenz"][0].hh) + ["Gesamt", "Bedarf"]:
            def wert(name):
                _, basis, v = daten[name]
                def punkt(t):
                    if konto in ("Gesamt", "Bedarf"):
                        return t["Ergebnis"]["Netto" if konto == "Gesamt" else "Bedarf"]
                    return t["Haushalte"][konto]["Netto"]
                return punkt(v.jahre[jahr]) - punkt(basis.jahre[jahr])
            einzeln = {k: wert(k) for k in PAKET}
            tab["wechselwirkungen"].append(dict(Jahr=jahr, Konto=konto, **einzeln,
                Summe=sum(einzeln.values()), Gemeinsam=wert("Offen"),
                Wechselwirkung=wert("Offen")-sum(einzeln.values())))
    return tab

def csv_bytes(rows):
    out = StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), delimiter=";", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue().encode("utf-8")


def lokal(daten, tab):
    LOKAL.mkdir(parents=True, exist_ok=True)
    journal = []
    for name in HAUPT:
        for jahr, t in daten[name][2].jahre.items():
            for z in sorted(t["Journal"].zeilen, key=lambda x: x.monat):
                journal.append(dict(Lauf=name, Jahr=jahr, **asdict(z)))
    (LOKAL / "zahlungen.csv").write_bytes(csv_bytes(journal))
    start = daten["Referenz"][0]
    obj = dict(tab, typen={k: x["Typ"] for k, x in {**start.hh, **start.b}.items()})
    vorlage = (ORT / "ansicht.html").read_text(encoding="utf-8")
    inhalt = json.dumps(obj, ensure_ascii=False, default=str).replace("<", "\\u003c")
    (LOKAL / "index.html").write_text(vorlage.replace("__DATEN__", inhalt), encoding="utf-8")
    print(f"{LOKAL} · {len(journal)} Zahlungen in fünf Läufen")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true", help="Ergebnistabellen aktualisieren")
    parser.add_argument("--lokal", action="store_true", help="Leseseite und Zahlungsjournal lokal ausgeben")
    args = parser.parse_args()
    daten = serie()
    kontrollen(daten)
    tab = auswerten(daten)
    for name, rows in tab.items():
        datei = ORT / "ergebnisse" / (name + ".csv")
        inhalt = csv_bytes(rows)
        if args.schreiben:
            datei.parent.mkdir(exist_ok=True)
            datei.write_bytes(inhalt)
        fordere(datei.read_bytes() == inhalt, "Abweichung " + datei.name)
    if args.lokal:
        lokal(daten, tab)
    print(f"R1 · {len(daten)} Läufe, {len(tab['varianten'])} Jahresergebnisse und "
          f"{len(tab['staat'])} öffentliche Kontoauszüge geprüft. Synthetische Fälle.")


if __name__ == "__main__":
    main()
