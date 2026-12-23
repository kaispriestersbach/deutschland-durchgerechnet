"""Eingefrorene Läufe getrennt auswerten. Kein Fit an Studienwerte."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import sys

ORT = Path(__file__).resolve().parent
ROOT = ORT.parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))

from bevoelkerung.jahr2025 import pruefen as jahr
from bevoelkerung.paare.modell import aufteilen, VARIANTEN
from bevoelkerung.steuer import pruefen as pr
from programmauftrag.r1.konten import fordere
from programmauftrag.r1.pruefen import csv_bytes

WEGE = ("Vollbezug", "Vorrang")
FINANZIERUNG = ("kredit", "mix", "netto", "kopf")


def lesen(datei):
    with (ROOT / datei).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def richtung(werte):
    a, b = min(werte), max(werte)
    if a > 0:
        return "Plus"
    if b < 0:
        return "Minus"
    return "Wechsel" if a < 0 < b else "Mit_Null"


def profile():
    daten = jahr.staende()["2025"]
    m = pr.Modell()
    m.w = pr.parameter(pr.register(), m.w)
    soll = {(r["Partei"], r["Stufe"], r["Weg"]): float(r["Mittel"])
            for r in lesen("bevoelkerung/paare/ergebnisse/vergleich.csv") if r["Weg"] in WEGE}
    cache, werte, mittel = {}, defaultdict(list), defaultdict(list)
    original = {f.h.id: f.h.gewicht for f in daten}
    gewichte = None
    for name in VARIANTEN:
        w, summen = Counter(), defaultdict(Counter)
        for f, i, zweit, _ in aufteilen(daten, name):
            if (i, zweit) not in cache:
                cache[i, zweit] = pr.bewerten(f, m, kdu=jahr.KDU_25, zweit=zweit)
            status, z = cache[i, zweit]
            if status == "Fehlwert relevant" or not z:
                continue
            if not any(weg in WEGE for p, weg in z):
                continue
            w[i] += f.h.gewicht
            for p in pr.PARTEIEN:
                for weg in WEGE:
                    summen[p, weg][i] += f.h.gewicht * z[p, weg]["Vorteil"]
        if gewichte is None:
            gewichte = w
        fordere(w == gewichte and len(w) == 183 and sum(w.values()) == 30759381
                and all(w[i] == original[i] for i in w), "Abweichende Ausgangsprofile")
        for (p, weg), betrag in summen.items():
            mw = round(sum(betrag.values()) / (100 * sum(w.values())), 2)
            fordere(mw == soll.pop((p, name, weg)), "Abweichung zum Paarlauf")
            mittel[p].append(mw)
            for i in w:
                werte[p, i].append(betrag[i])
    fordere(not soll, "Unvollständiger Vergleich")
    for p in pr.PARTEIEN:
        anteile = Counter()
        for i, g in gewichte.items():
            v = werte[p, i]
            fordere(len(v) == 12, "Unvollständige Varianten")
            anteile[richtung(v)] += g
            if min(v) < -10000*g and max(v) > 10000*g:
                anteile["Wechsel_100"] += g
        yield dict(Partei=p, Minimum=min(mittel[p]), Maximum=max(mittel[p]),
                   **{k+"_pct": round(100*anteile[k]/sum(gewichte.values()), 2)
                      for k in ("Plus", "Minus", "Wechsel", "Mit_Null", "Wechsel_100")})


def abstand(paare):
    n = len(paare)
    return dict(N=n, MAE=round(sum(abs(a-b) for a, b in paare)/n, 2),
                Gegenzeichen=sum(a*b < 0 for a, b in paare),
                Beidseits_100=sum(a*b < 0 and min(abs(a), abs(b)) > 100 for a, b in paare),
                Mit_Null=sum(a*b == 0 for a, b in paare))


def studien():
    tab = lesen("simulation/steuer/ergebnisse/vergleich.csv")
    zew = lesen("programmauftrag/r2/familien/ergebnisse/faelle.csv")
    for p in [*pr.PARTEIEN, "alle"]:
        gruppen = [r for r in tab if r["gruppe"] != "Gesamt" and p in (r["partei"], "alle")]
        faelle = [r for r in zew if r["Ziel"] and p in (r["Partei"], "alle")]
        for quelle, rows, ziel, felder in (
                ("ifo", gruppen, "ifo", ("saldo", "nachbau")),
                ("ZEW", faelle, "Ziel", ("Bisher", "Pfad")),
                ("ZEW_Transfer", [r for r in faelle if r["Transferfall"] == "1"],
                 "Ziel", ("Bisher", "Pfad"))):
            for feld in felder:
                yield dict(Partei=p, Studie=quelle, Lauf=feld,
                           **abstand([(float(r[feld]), float(r[ziel])) for r in rows]))


def gruppen():
    alt = {(r["Partei"], r["Gruppe"].replace("Mittel", "Gesamt")): r
           for r in lesen("inventur/finanzierung.csv")}
    # Nullpaket und ausgelassene bzw. isolierte Kanäle ändern den Gegenstand.
    varianten = {"haupt", "nachbau", "flach", "konzentriert", "halbe_basis",
                 "volle_basis", "keine_preisweitergabe", "volle_preisweitergabe"}
    proben = defaultdict(dict)
    for r in lesen("simulation/finanzierung/ergebnisse/annahmen.csv"):
        if r["annahme"] in varianten:
            proben[r["partei"], r["gruppe"]][r["annahme"]] = float(r["nach"])
    for r in lesen("simulation/finanzierung/ergebnisse/wechsel.csv"):
        key = p, g = r["partei"], r["gruppe"]
        if key not in alt:
            continue
        vorher = alt.pop(key)
        a, b = ([float(row[k]) for k in FINANZIERUNG] for row in (vorher, r))
        fordere(proben[key].keys() == varianten and b[1] == proben[key]["haupt"], "Mischfall prüfen")
        c = list(proben[key].values())
        yield dict(Partei=p, Gruppe=g, Inventur=richtung(a), Finanzierung=richtung(b),
                   Beide=richtung(a+b), Mit_Gegenproben=richtung(a+b+c),
                   Min_neu=min(b), Max_neu=max(b), Min_mix=min(c), Max_mix=max(c),
                   Wechsel_100=int(min(b) < -100 and max(b) > 100))
    fordere(not alt, "Fehlende Gruppen")


def mittelwerte():
    proben = lesen("simulation/steuer/ergebnisse/annahmen.csv")
    for r in lesen("simulation/steuer/ergebnisse/vergleich.csv"):
        if r["gruppe"] == "Gesamt":
            p = r["partei"]
            v = [float(r["saldo"])] + [float(a["variante"]) for a in proben if a["partei"] == p]
            yield dict(Partei=p, Hauptlauf=r["saldo"], Minimum=min(v), Maximum=max(v),
                       Proben=len(v)-1, Nachbau=r["nachbau"], ifo=r["ifo"],
                       Richtung=richtung(v+[float(r["nachbau"]), float(r["ifo"])]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for fn, n in ((profile, 7), (studien, 48), (gruppen, 119), (mittelwerte, 7)):
        rows = list(fn())
        fordere(len(rows) == n, fn.__name__)
        ziel = ORT / (fn.__name__ + ".csv")
        if args.schreiben:
            ziel.write_bytes(csv_bytes(rows))
        fordere(ziel.read_bytes() == csv_bytes(rows), str(ziel))
        print(fn.__name__, n)
