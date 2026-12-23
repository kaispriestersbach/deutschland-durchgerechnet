"""Empirische Gegenprobe #92 und anschließende R2-Rechnung #81."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import asdict, replace
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from bevoelkerung.steuer.modell import ORT, FELDER, Fall, fein, haushalte, lesen, wert
from programmauftrag.r1.konten import fordere
from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.abgleich.pruefen import (KDU, Lauf, Modell, PARTEIEN, parameter,
                                                 personen, profil, rechnen, register)

WEGE = ("Vollbezug", "Vorrang")
FEST = "Programm fest"


def randgruppe(g):
    return {"AE2": "AE2+", "AE3+": "AE2+", "PK3": "PK3+", "PK4+": "PK3+"}.get(g, g)


def kontrollen(daten, alt):
    # Gleiche Personen und Gewichte auch vor der Verfeinerung.
    for z in lesen("vergleich"):
        menge = [f for f in daten if randgruppe(f.gruppe) == z["Gruppe"]]
        for spalte, feld in dict(FELDER, ALGII="algii").items():
            paare = [(f.h.gewicht, getattr(alt[f.quelle], feld), getattr(f.h, feld)) for f in menge]
            ok = [(w, a, b) for w, a, b in paare if a is not None and b is not None]
            gewicht = sum(w for w, a, b in ok)
            ziel = wert(z[spalte])
            if not gewicht or ziel is None:
                continue
            vorher = sum(w*a for w, a, b in ok)/gewicht
            nachher = sum(w*b for w, a, b in ok)/gewicht
            yield dict(Gruppe=z["Gruppe"], Merkmal=spalte, EVS_Gewicht=1000*wert(z["Tausend"]),
                       Nutzbar=gewicht, EVS_Euro=ziel, Alt=round(vorher, 2), Neu=round(nachher, 2),
                       Fehler_alt=round(abs(vorher-ziel), 2), Fehler_neu=round(abs(nachher-ziel), 2))


def grenzen(h, p, weg, z, a, b, *, kdu=KDU, zweit=0):
    """Gemeinsamer fehlender Betrag in beiden Welten. Äußere Grenzen in Jahrescent."""
    x, y = "Anspruch_alt_Monat", "Anspruch_neu_Monat"
    lo = hi = a["Vorteil"]
    vorher = a
    maximum = h.oeffentlich-(h.kindergeld_mittel or 0)
    # Innerhalb eines Abschnitts sind beide Ansprüche einzeln monoton, ihr Saldo nicht.
    for euro in range(10, maximum+10, 10):
        nach = b if euro >= maximum else profil(replace(h, algii=euro), p, weg, z, kdu=kdu, zweit=zweit)
        fordere(nach[x] >= vorher[x] and nach[y] >= vorher[y], "Monotonie")
        lo = min(lo, vorher["Vorteil"]-12*(nach[x]-vorher[x]))
        hi = max(hi, vorher["Vorteil"]+12*(nach[y]-vorher[y]))
        vorher = nach
    return lo, hi


def bewerten(f, m, *, kdu=KDU, zweit=0):
    """Alle Parteien und Wege auf gemeinsamem Träger. Grenzen bei fehlendem ALG II."""
    h = f.h
    basis = {p: rechnen(h, p, m, Lauf(1)) for p in PARTEIEN}
    gruende = {z["Lücke"] for z in basis.values()}
    fordere(len(gruende) == 1, "Parteien mit ungleichem Nenner")
    if any(gruende):
        return gruende.pop(), {}
    zeilen = {(p, FEST): profil(h, p, FEST, z, kdu=kdu, zweit=zweit) for p, z in basis.items()}
    if personen(h) not in kdu:
        return "Haushaltsgröße offen", zeilen
    if h.algii is not None:
        status = "Bisherige Auswahl"
        werte = [h.algii]
    elif f.null_belegt:
        status = "EVS-Strich"
        werte = [0]
    else:
        status = "Unabhängig vom Fehlwert"
        werte = [0, h.oeffentlich-(h.kindergeld_mittel or 0)]
    for p, z in basis.items():
        for weg in WEGE:
            a = profil(replace(h, algii=werte[0]), p, weg, z, kdu=kdu, zweit=zweit)
            if len(werte) > 1:
                b = profil(replace(h, algii=werte[1]), p, weg, z, kdu=kdu, zweit=zweit)
                # Auch beim kleinsten übrigen Einkommen müssen sämtliche Ansprüche null sein.
                # Sonst liefern monotone Einzelansprüche eine äußere Schranke der Differenz.
                x, y = "Anspruch_alt_Monat", "Anspruch_neu_Monat"
                fordere(0 <= a[x] <= b[x] and 0 <= a[y] <= b[y], "Ansprüche nicht monoton")
                if b[x] or b[y]:
                    status = "Fehlwert relevant"
                    a["Unter"], a["Ober"] = grenzen(h, p, weg, z, a, b, kdu=kdu, zweit=zweit)
            zeilen[p, weg] = a
    return status, zeilen


def zusammenfassung(rows, stufe, weg, partei, einfluss):
    # Ursprungsprofil vor der Verfeinerung als gemeinsame Einheit entfernen.
    gruppen = defaultdict(lambda: [0, 0])
    zellen = defaultdict(lambda: [0, 0])
    gewicht = betrag = unten = oben = 0
    for f, z in rows:
        w = f.h.gewicht
        gewicht += w
        betrag += w*z["Vorteil"]
        unten += w*z.get("Unter", z["Vorteil"])
        oben += w*z.get("Ober", z["Vorteil"])
        gruppen[f.quelle][0] += w
        gruppen[f.quelle][1] += w*z["Vorteil"]
        zellen[f.h.typ, f.h.ab][0] += w
        zellen[f.h.typ, f.h.ab][1] += w*z["Vorteil"]
    def euro(x):
        return round(x/(100*gewicht), 2)
    result = dict(Stufe=stufe, Weg=weg, Partei=partei, Profile=len(rows), Ursprung=len(gruppen),
                  Gewicht=gewicht, Max_Anteil_pct=round(100*max(w for w, x in gruppen.values())/gewicht, 3),
                  Mittel=None, Untergrenze=euro(unten), Obergrenze=euro(oben),
                  Minimum_ohne=None, Maximum_ohne=None, Wechsel=None, Zellminimum=None, Zellmaximum=None, Zellwechsel=None)
    if stufe == "Mit offenen Fällen":
        result.update(Untergrenze=(unten//gewicht)/100, Obergrenze=-((-oben)//gewicht)/100)
        return result
    fordere(unten == oben == betrag, "Unzulässiger Punktwert")
    proben = []
    for key, (w, x) in gruppen.items():
        rest = (betrag-x)/(100*(gewicht-w))
        proben.append(rest)
        if (betrag-x)*betrag < 0:
            einfluss.append(dict(Stufe=stufe, Weg=weg, Partei=partei, Ohne=key,
                                  Anteil_pct=round(100*w/gewicht, 3), Mit=euro(betrag), Ergebnis=round(rest, 2)))
    zellprobe = [(betrag-x)/(100*(gewicht-w)) for w, x in zellen.values()]
    result.update(Mittel=euro(betrag), Zellminimum=round(min(zellprobe), 2),
                  Zellmaximum=round(max(zellprobe), 2), Zellwechsel=sum(x*betrag < 0 for x in zellprobe), Minimum_ohne=round(min(proben), 2),
                  Maximum_ohne=round(max(proben), 2), Wechsel=sum(x*betrag < 0 for x in proben))
    return result


def abdeckung(faelle):
    """Ausgangsränge vor der Anpassung. Teilmassen bei Bindungen proportional."""
    with (ORT.parent/"ergebnisse"/"raenge.csv").open(encoding="utf-8") as datei:
        rang = defaultdict(list)
        for z in csv.DictReader(datei, delimiter=";"):
            rang[z["id"]].append(((int(z["Dezil"])+1)//2, int(z["Teilgewicht"])))
    gewichte = defaultdict(Counter)
    for f, status, steuer in faelle:
        teile = rang[f.quelle]
        for k, w in teile:
            t = gewichte[k]
            masse = f.h.gewicht*w/sum(x for _, x in teile)
            t["Basis"] += masse
            if steuer:
                t["Steuer"] += masse
            if status == "Bisherige Auswahl":
                t["Alt"] += masse
            if status in ("Bisherige Auswahl", "EVS-Strich", "Unabhängig vom Fehlwert"):
                t["Neu"] += masse
    for k, t in sorted(gewichte.items()):
        yield dict(Fuenftel=k, **{name+"_pct": round(t[name]*100/t["Basis"], 2)
                                   for name in ("Steuer", "Alt", "Neu")})


def zeitvergleich(faelle):
    with (ORT.parents[1]/"machbarkeit"/"evs2023"/"basis.csv").open(encoding="utf-8") as datei:
        evs = {int(z["zeile"]): int(z["tausend"]) for z in csv.DictReader(datei, delimiter=";")
               if z["quellenkonflikt"] == "False"}
    basis = sum(f.h.gewicht for f, _, _ in faelle)
    for typ, zeile in (("Allein", 19), ("Alleinerziehend", 22), ("Paar", 24),
                       ("PaarMitKind", 25), ("Sonstige", 26)):
        w = sum(f.h.gewicht for f, _, _ in faelle if f.h.typ == typ)
        yield dict(Typ=typ, Modell2018_pct=round(100*w/basis, 2),
                   Feinanschreibung2023_pct=round(100*evs[zeile]/evs[5], 2))


def tabellen():
    m = Modell()
    m.w = parameter(register(), m.w)
    alt = {h.id: h for h in haushalte()}
    detail = list(fein(alt.values()))
    faelle = []
    t = dict(haushalte=[], kontrolle=list(kontrollen(detail, alt)), auswahl=[],
             vergleich=[], wechsel=[], transfer=[])
    for stufe, daten in (("Alt", [Fall(h.id, "", h) for h in alt.values()]),
                         ("Fein", detail), ("Ohne Klammerwerte", list(fein(alt.values(), True)))):
        reihen = defaultdict(list)
        masse = Counter()
        for f in daten:
            h = f.h
            status, z = bewerten(f, m)
            masse[status] += h.gewicht
            if stufe == "Fein":
                faelle.append((f, status, bool(z)))
                t["haushalte"].append(dict(Ursprung=f.quelle, Untergruppe=f.gruppe,
                                            Status=status, **asdict(h)))
            for (p, weg), row in z.items():
                if weg == FEST or status == "Bisherige Auswahl":
                    reihen[stufe, weg, p].append((f, row))
                if weg == FEST or stufe == "Alt":
                    continue
                if status != "Fehlwert relevant":
                    titel = "Erweitert" if stufe == "Fein" else "Erweitert ohne Klammerwerte"
                    reihen[titel, weg, p].append((f, row))
                    if stufe == "Fein":
                        t["transfer"].append(dict(Ursprung=f.quelle, Status=status,
                            **{k: row[k] for k in ("ID", "Partei", "Lauf", "Gewicht", "Netto", "Vorteil",
                                                   "Staat", "Handel", "Grundzahlung", "Wohngeld", "KiZ")}))
                if stufe == "Fein":
                    reihen["Mit offenen Fällen", weg, p].append((f, row))
        if stufe != "Alt":
            t["auswahl"].extend(dict(Stufe=stufe, Grund=k, Gewicht=w,
                Anteil_pct=round(100*w/sum(masse.values()), 3)) for k, w in sorted(masse.items()))
        for key, rows in reihen.items():
            t["vergleich"].append(zusammenfassung(rows, *key, t["wechsel"]))
    t["abdeckung"] = list(abdeckung(faelle))
    t["zeitvergleich"] = list(zeitvergleich(faelle))
    return t


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, rows in tabellen().items():
        ziel = ORT/"ergebnisse"/(name+".csv")
        if args.schreiben:
            ziel.parent.mkdir(exist_ok=True)
            ziel.write_bytes(csv_bytes(rows))
        fordere(ziel.read_bytes() == csv_bytes(rows), f"Abweichung bei {name}")
        print(name, len(rows))
