"""G1 · Kunstkohorten, amtliche Referenzpfade und gemeinsame Außenannahmen."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.g1.kohorten import lauf
from pilot.g1.q30 import CSV_SHA, QUELLE, VARIANTEN, XLSX_SHA, fordere, lese


JAHRE = list(range(2025, 2046))
PFADE = ("konstant", "bruch")
ZIELE = ("2035", "2045")
STAND = "2026-12-20"
Q30_DATUM = "2025-12-11"


def lade(pfad):
    return json.loads((ROOT / pfad).read_text(encoding="utf-8"))


def gleich(a, b):
    return json.dumps(a, sort_keys=True, allow_nan=False) == json.dumps(
        b, sort_keys=True, allow_nan=False)


def aussenpfad(variante, pfad):
    fordere(variante in VARIANTEN and pfad in PFADE, "Unbekannter Pfad")
    p09 = lade("forschung/p09/vertrag.json")
    start = p09["gemeinsam"]["aussenpfad"]
    fordere(p09["preisjahr"] == 2025 and p09["informationsschluss"] == "2025-02-22"
            and start == {"exportnachfrage_index": 100, "importpreis_index": 100,
                          "energiepreis_index": 100, "zinsveraenderung_basispunkte": 0,
                          "partnerreaktion": "aus"}, "P09 prüfen")
    jahre = {}
    for j in JAHRE:
        z = dict(start, investitionsindex=100, produktivitaetsindex=100)
        if pfad == "bruch" and j >= 2030:
            z.update(exportnachfrage_index=90, importpreis_index=110, energiepreis_index=120,
                     zinsveraenderung_basispunkte=100, partnerreaktion="Handelshürde",
                     investitionsindex=95, produktivitaetsindex=98)
        jahre[str(j)] = z
    return {"kennung": f"G1.1-{variante}-{pfad}", "variante": variante, "pfad": pfad,
            "stand": STAND, "indexbasis": 2025, "einheit": "Kunstpersonen",
            "fortgeltung": "ab 2030 unveränderte Kohortenregeln", "jahre": jahre,
            "kopplung": False}


def pruefe_paar(basis, reform):
    fordere(type(basis) is dict and gleich(basis, reform), "Außenpfade unvereinbar")
    soll = aussenpfad(basis.get("variante"), basis.get("pfad"))
    fordere(gleich(basis, soll), "Pfad weicht vom Vertragsstand ab")
    return soll


def amtliche_bilanz(daten):
    reste = {}
    for w in VARIANTEN:
        reihe = daten[w]
        fordere(list(reihe) == [str(j) for j in range(2024, 2046)], "Jahreslücke")
        reste[w] = {}
        for j, r in reihe.items():
            altersrest = r["gesamt"] - sum(r[k] for k in ("unter20", "20bis66", "ab67"))
            fordere(abs(altersrest) <= 200, "Altersgruppen passen nicht")
            if j == "2024":
                fordere(r == daten["W1"]["2024"] and r["gesamt"] == 83577000,
                        "Ausgangsjahr abweichend")
                continue
            wachstum = r["gesamt"] - reihe[str(int(j)-1)]["gesamt"]
            rest = wachstum - r["geboren"] + r["gestorben"] - r["wanderung"]
            t = min(5, int(j) - 2025)
            saldo = {"W1": 150000, "W2": 225000 + 5000*t, "W3": 300000 + 10000*t}
            fordere(r["wanderung"] == saldo[w] and abs(rest) <= 250,
                    "Saldo oder Komponentenbilanz abweichend")
            reste[w][j] = {"altersrest": altersrest, "bewegungsrest": rest}
    return reste


def beobachtung():
    werte = {"2024": dict(anfang=83456045, geboren=677117, gestorben=1007758,
                          zu=1694192, fort=1264009, gesamt=83577140),
             "2025": dict(anfang=83577140, geboren=654241, gestorben=1006588,
                          zu=1479944, fort=1244944, gesamt=83467117)}
    for r in werte.values():
        r["wanderung"] = r["zu"] - r["fort"]
        r["ungeklaerter_rest"] = (r["gesamt"] - r["anfang"] - r["geboren"]
                                 + r["gestorben"] - r["wanderung"])
    return werte


def bericht():
    fordere(lade("konzept/quellen.json")[29]["url"] == QUELLE, "Q30 prüfen")
    quelle, ist = lese(), beobachtung()
    varianten = {w: lauf(w) for w in VARIANTEN}
    pfade = [pruefe_paar(aussenpfad(w, p), aussenpfad(w, p))
             for w in VARIANTEN for p in PFADE]
    ziele = {}
    for jahr in ZIELE:
        ziele[jahr] = {
            "spanne": {k: [min(values), max(values)] for k, values in (
                ("destatis_20bis66", [quelle[w][jahr]["20bis66"] for w in VARIANTEN]),
                ("kunst_20bis66", [varianten[w][jahr]["20bis66"] for w in VARIANTEN]),
                ("kunst_zugang_zwei_jahre", [sum(varianten[w][jahr]["zugang_20bis66"]
                                                  ["nach_zwei_jahren"].values()) for w in VARIANTEN]))},
            "deutschland_eigene_projektion": None, "erwerbstaetigkeit": None,
            "programmwirkung": None, "unabhaengige_pruefung": False,
        }
    return {
        "fassung": "G1.1", "stand": STAND, "jahre": list(JAHRE),
        "wahl_informationsschluss": "2025-02-22", "wahlvergleich": False,
        "varianten": varianten, "einheit_varianten": "Kunstpersonen",
        "aussenpfade": pfade, "beobachtet": ist, "ziele": ziele,
        "q30": {"url": QUELLE, "datum": Q30_DATUM, "xlsx_sha256": XLSX_SHA,
                "csv_sha256": CSV_SHA, "amtlich_personen_gerundet": quelle,
                "pruefreste": amtliche_bilanz(quelle),
                "ansatz_minus_beobachtung_2025": {
                    w: {k: quelle[w]["2025"][k] - ist["2025"][k]
                        for k in ("gesamt", "geboren", "gestorben", "wanderung")}
                    for w in VARIANTEN}},
        "sperren": ["Q30 nach der Wahl. Bekannte Daten dienen der Entwicklung.",
                    "Kunstkohorten ohne nationale Gewichte oder empirische Übergangsraten.",
                    "Beschäftigung, Qualifikationsanerkennung und Rückwirkungen offen.",
                    "Keine unabhängige Prüfung oder Freigabe zur Kopplung."],
        "national": False, "freigabe": False,
    }


def pruefe(daten):
    fordere(gleich(daten, bericht()), "Abweichung von G1.1")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--xlsx", type=Path, help="Lokale Destatis-Originaldatei vergleichen")
    args = parser.parse_args()
    if args.xlsx is not None:
        lese(args.xlsx)
    daten = pruefe(bericht())
    if args.json:
        print(json.dumps(daten, indent=2, ensure_ascii=False))
    else:
        print("G1.1 · Kunstkohorten und amtliche Szenarien. Eigene Hochrechnung gesperrt.")
        for j, werte in daten["ziele"].items():
            print(j, werte["spanne"])
        print("Originalmappe abgeglichen", args.xlsx is not None)


if __name__ == "__main__":
    main()
