"""Abgleich des künstlichen Szenarienpaars mit P04, P06, P07 und P08."""

import json
from datetime import date
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parent))

from p04.messung import wochenluecke, zielmontag
from p06.pruefen import kapazitaet
from p09.modell import KONTEN, MESSUNG, lauf, marktprobe, pruefe, vergleich


def lade(pfad="p09/vertrag.json"):
    return json.loads((HERE.parent / pfad).read_text(encoding="utf-8"))


def pruefe_vertrag(v):
    p06, p07, p08 = lade("p06/register.json"), lade("p07/messblaetter.json"), lade("p08/umsetzung.json")
    pruefe(v["informationsschluss"] == p08["historischer_stichtag"] == p06["historischer_stichtag"]
           and v["preisjahr"] == 2025 and v["fassung"] == 1, "Version, Stichtag oder Preisjahr")
    pruefe(v["monatsabstaende"] == list(range(13)) and
           zielmontag(date.fromisoformat(v["start"])) == date(2026, 7, 6), "Messkalender")
    pruefe(v["rueckkopplung"] == {"aktiv": False, "toleranz_cent": 1, "max_schritte": 20},
           "Rückkopplung gesperrt")
    pruefe(set(v["regeln"]) == {"basis", "reform"}, "Laufpaar")
    pruefe(set(v["varianten"]) == {"einfach", "bestand", "odd", "nachfrage", "gleichgewicht"}
           and all(v["varianten"][m] == "gesperrt" for m in ("nachfrage", "gleichgewicht")),
           "Empirische Makrovarianten gesperrt")
    g = v["gemeinsam"]
    schnitt = v["schnittstellen"]
    pruefe(set(schnitt) == set(MESSUNG) | {"angebot", "bestand", "zuteilung", "satz", "zeit",
                                           "aussenpfad", "marktmenge", "marktpreis", "ueberhang", "verdraengt", "alternativmenge"}
           and all(len(s) == 3 and all(s) for s in schnitt.values()), "Schnittstellenvertrag")
    for key in ("L1", "zuschuss", "restetat", "staat", "bilanz", "marktpreis", "satz"):
        pruefe("Cent" in schnitt[key][1], f"Geldeinheit {key}")
    for key in ("K1", "dritte", "zeit"):
        pruefe("Minuten" in schnitt[key][1], f"Zeiteinheit {key}")
    for key in ("L1", "K1"):
        pruefe(schnitt[key][0] == p06["faelle"][key]["knoten"][key]["modul"], f"Zuständigkeit {key}")
        karte = next(k for k in p07["messblaetter"] if k["id"] == key)
        pruefe(karte["wirkung"] == "gesperrt" and karte["horizont"] == f"{MESSUNG[key]} Monate",
               f"Messplan {key}")
    for key, (modul, _, _) in KONTEN.items():
        pruefe(schnitt[key][0] == modul, f"Kontenführung {key}")
    k = p06["kapazitaetsprobe"]
    erwartung = kapazitaet(k["zusagen"], k["besetzbar"], k["verluste"])
    pruefe(v["regeln"]["reform"]["zusagen"] == k["zusagen"] and g["nachbarplaetze"] == k["verluste"],
           "Kapazitätsannahmen")
    lohn = p08["faelle"]["L1"]
    pruefe(g["stundenlohn_cent"] == lohn["beispiel"]["basis_cent_pro_stunde"] and
           v["regeln"]["reform"]["untergrenze_cent"] == lohn["varianten"]["voll"]["cent_pro_stunde"],
           "Lohnannahmen")
    bedarf = [[g["bedarf_minuten"]]] * 5 + [[], []]
    for feld, wert in (("alt_minuten", 300), ("neu_minuten", 0)):
        angebot = [[g[feld]]] * 5 + [[], []]
        pruefe(wochenluecke(bedarf, angebot) == (wert, wert), "Zeitbilanz")
    soll = {"L1": 15000, "K1": -180, "dritte": 1200, "netto_plaetze": erwartung, "offen": -12,
            "zuschuss": 120000, "restetat": -120000, "staat": 0, "bilanz": 0}
    for modus in v["varianten"]:
        werte = vergleich(v, modus)
        if modus in ("nachfrage", "gleichgewicht"):
            pruefe(werte == dict.fromkeys(soll), "Makroergebnis unerwartet")
            continue
        pruefe(werte == soll, f"Abweichung in {modus}")
        reform = lauf(v, "reform", modus)
        pruefe([m["bestand"] for m in reform] == [(8, 4)] * 4 + [(12, 0)] * 9, "Bestandsübergabe")
    probe = v["marktprobe"]
    pruefe(probe == {"status": "isolierter Rechentest", "cent_pro_impuls": 10000,
                     "cent_pro_verdraengter_einheit": 100, "reserven": [12, 4]}, "Marktannahmen")
    for reserve in probe["reserven"]:
        for annahme in ("statisch", "nachfrage", "gleichgewicht"):
            m = marktprobe(v, annahme, reserve)
            pruefe(m["marktmenge"] <= reserve and m["alternativmenge"] == -12 and
                   m["marktmenge"] + m["ueberhang"] + m["verdraengt"] == 12, "Mengenbilanz")
            pruefe(all(m[key] == wert for key, wert in soll.items()), "Unerlaubte Rückwirkung")


if __name__ == "__main__":
    v = lade()
    pruefe_vertrag(v)
    print("P09 · Zwei Übergaben, drei Varianten und sechs isolierte Marktproben geprüft.")
    print("Differenz im künstlichen Fall", vergleich(v, "bestand"))
