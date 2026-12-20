"""G2 · Technische Verläufe für Rente und Pflege, keine gesetzlichen Ergebnisse."""
import argparse
from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.g1.pruefen import aussenpfad, pruefe_paar
from pilot.g2.modell import FAELLE, HISTORIEN, TOD, WEGE, fordere, lauf, pflegeweg


def rahmen():
    blaetter = json.loads((ROOT / "forschung/p07/messblaetter.json").read_text(encoding="utf-8"))
    z7, = [b for b in blaetter["messblaetter"] if b["id"] == "Z7"]
    fordere(z7["messwert"] == "Minuten je Person und Woche" and z7["wirkung"] == "gesperrt",
            "Z7 hat sich geändert")
    pfad = pruefe_paar(aussenpfad("W2", "konstant"), aussenpfad("W2", "konstant"))
    fordere(pfad["kopplung"] is False and list(pfad["jahre"]) == [str(j) for j in range(2025, 2046)],
            "G1-Vertrag prüfen")
    return {"aussenpfad": pfad, "pflege": z7["messwert"], "einheit": "Jahrescent von 2025",
            "art": "Sieben Kunstpersonen ohne nationale Gewichte",
            "faelle": {p: dict(f._asdict()) for p, f in FAELLE.items()}}


def auszug(weg, historie, gutschrift, zugang, tod):
    reihe = lauf(weg, historie, gutschrift, zugang, tod)
    summen = {k: sum(z["bilanz"][k] for z in reihe.values())
              for k in ("an", "ag", "pflegebeitrag_staat", "zuschuss", "rente", "einkommen")}
    summen["reserve_ende"] = reihe["2045"]["bilanz"]["reserve_ende"]
    fordere(summen["an"] + summen["ag"] + summen["pflegebeitrag_staat"] + summen["zuschuss"]
            == summen["rente"] + summen["reserve_ende"], "Mehrjahresbilanz")
    fordere(all(z["bilanz"]["rest"] == 0 for z in reihe.values()), "Kontenrest")
    annahmen = {"pflege": weg, "d_1998_bis_2007": historie, "gutschrift": gutschrift,
                "zugang": zugang, "t_abwesend_ab": tod}
    ziel = {}
    for j in ("2035", "2045"):
        v = reihe[j]
        ziel[j] = {
            "renten": {p: z["rente"] for p, z in v["personen"].items()},
            "risiko_ab65": {geb: {k: gruppe[k]["risiko"] for k in ("fest", "beweglich")}
                            for geb, gruppe in v["kohorten"].items() if int(j) - int(geb) >= 65},
            "grenzen": {k: v[k] for k in ("fest", "beweglich")},
            "zuschuss": v["bilanz"]["zuschuss"],
        }
    return {"annahmen": annahmen, "pflegewoche_2026_bis_2028": pflegeweg(weg),
            "summe_2025_bis_2045": summen, "ziele": ziel}


def bericht():
    szenarien = [auszug(*a) for a in product(WEGE, HISTORIEN, (False, True), (65, 67), TOD)]
    return {"fassung": "G2.1", "rahmen": rahmen(), "varianten": szenarien,
            "jahresbelege": {h: lauf("A", h, True, 67, 2046) for h in HISTORIEN},
            "sperren": ["Fiktive Jahresregeln ohne rechtliche Leistungsberechnung.",
                        "Vorverlauf D unbekannt. Keine Gewichtung der Varianten.",
                        "Todeszeitpunkt T und Haushaltszusammensetzung als Szenarien gesetzt.",
                        "Keine unabhängige Abnahme, nationale Schätzung oder Rückkopplung."],
            "national": False, "freigabe": False, "gesetzlicher_anspruch": None,
            "unabhaengige_abnahme": None}


def pruefe(daten):
    def kanonisch(x):
        return json.dumps(x, sort_keys=True, allow_nan=False)
    fordere(kanonisch(daten) == kanonisch(bericht()), "Abweichung vom G2-Prüflauf")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, indent=2, ensure_ascii=False))
    else:
        print("G2.1 · 48 Kunstverläufe. Keine Rentenprognose.")
        for h, reihe in d["jahresbelege"].items():
            print(h, "Jahrgang 1968, unter beweglicher Schwelle 2045",
                  reihe["2045"]["kohorten"]["1968"]["beweglich"]["risiko"])


if __name__ == "__main__":
    main()
