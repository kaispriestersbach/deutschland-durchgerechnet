"""C1 · Zahlungsbeispiele, Zeitstände und beide Seiten der Buchungen offline prüfen."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))

from pilot.b4.faelle import haushalte
from pilot.c1.rechnung import (ANNAHMEN, ARME, KONTIERUNG, WAHL, bilanz, buchen, paar,
                               profil, regelpunkte)


def vertrag():
    quelle = ROOT / "forschung/p09/vertrag.json"
    p09 = json.loads(quelle.read_text(encoding="utf-8"))
    pfad = p09["gemeinsam"]["aussenpfad"]
    if (p09["fassung"] != 1 or p09["informationsschluss"] != WAHL
            or p09["preisjahr"] != ANNAHMEN["preisjahr"] or p09["rueckkopplung"]["aktiv"] is not False
            or pfad != {"exportnachfrage_index": 100, "importpreis_index": 100,
                        "energiepreis_index": 100, "zinsveraenderung_basispunkte": 0,
                        "partnerreaktion": "aus"}):
        raise ValueError("P09 · Zeitstand oder Außenpfad verändert")
    # Nur die Struktur und der konstante Außenpfad werden übernommen.
    aktiv = {"aussenpfad": "Rahmen", "staat": "Konsolidierung", "bilanz": "Kontenabgleich"}
    if not set(aktiv) <= set(p09["schnittstellen"]):
        raise ValueError("P09 · fehlende Zuständigkeit")
    schnittstellen = {}
    for feld, (rolle, einheit, zeit) in p09["schnittstellen"].items():
        schnittstellen[feld] = {"p09": rolle, "einheit": einheit, "zeit": zeit,
                                "c1": aktiv.get(feld), "aktiv": feld in aktiv}
    return {"aussenpfad": pfad, "p09": schnittstellen, "zahlungen": KONTIERUNG.copy(),
            "eingaenge": {"brutto_und_kosten": "B4", "einzelregeln": "B2",
                           "kontoeingang": "C1-Kontovorgabe", "antrag_und_auszahlung": "C1-Förderstelle",
                           "deckung": "C1-Finanzierung", "modellrest": "C1-Haushaltskonto",
                           "jahreswerte": "C1-Monatssummen", "differenz": "C1-Paarvergleich"}}


def bericht():
    punkte = regelpunkte()
    profile = [profil(h, punkte) for h in haushalte()]
    paare = {p["id"]: paar(p) for p in profile if p["id"] in {"H03", "H04", "H05"}}
    dateien = ("forschung/p09/vertrag.json", "pilot/b2/freigabeliste.json", "pilot/b2/soll.py",
               "pilot/b2/pruefen.py", "pilot/b1/kern.py", "pilot/b4/faelle.json", "pilot/b4/faelle.py",
               "pilot/c1/rechnung.py", "pilot/c1/pruefen.py")
    return {"fassung": "C1.1", "stand": "2026-12-20", "informationsschluss": WAHL,
            "geltung": "Künstliche Einzelbeispiele. Keine Hochrechnung oder Nettoprognose.",
            "pilotfreigabe": False, "nettofreigabe": False, "S2": None,
            "annahmen": ANNAHMEN.copy(), "vertrag": vertrag(), "haushalte": profile,
            "paare": paare, "monate": [f"{ANNAHMEN['jahr']}-{m:02}" for m in range(1, 13)],
            "sha256": {pfad: sha256((ROOT / pfad).read_bytes()).hexdigest() for pfad in dateien}}


def pruefe(daten):
    # Die vollständige Wiederholung startet ohne Salden oder vorherige Impulse.
    if json.dumps(daten, sort_keys=True) != json.dumps(bericht(), sort_keys=True):
        raise ValueError("Wiederholung abweichend oder unzulässiger Zusatzimpuls")
    profile = daten["haushalte"]
    if (len(profile) != 24 or set(daten["paare"]) != {"H03", "H04", "H05"}
            or any(p["netto_cent"] is not None or p["budget_nach_kosten_cent"] is not None
                   for p in profile)):
        raise ValueError("Unzulässige Abdeckung")
    for key, arme in daten["paare"].items():
        for arm in ARME:
            lauf = arme[arm]
            for i, delta in enumerate(lauf["delta_monate"], 1):
                aktiv = key != "H03" and i >= 7 and arm != "basis"
                if (delta["haushalt_cent"] != (3333 if aktiv else 0)
                        or delta["staat_cent"] != (-2333 if aktiv and arm == "offen" else 0)
                        or sum(delta[k] for k in ("haushalt_cent", "staat_cent",
                                                  "buchkauf_cent", "fondsmitglied_cent"))):
                    raise ValueError(f"{key} / {arm} / {i} · Monatsdifferenzen falsch")
            if any(sum(m[k] for m in lauf["delta_monate"]) != wert
                   for k, wert in lauf["delta_jahr"].items()):
                raise ValueError("Jahresdifferenz passt nicht zur Summe der Monate")
    beispiel = daten["paare"]["H04"]["offen"]
    juli = beispiel["monate"][6]
    if (juli["modellrest_haushalt_cent"] != 129833 or juli["staat_cent"] != 34207
            or beispiel["delta_jahr"]["ungedeckt_cent"] != 13998):
        raise ValueError("H04 · Abweichung von der Handrechnung")
    plan = juli["zahlungen_cent"]
    journal = buchen(plan)
    doppelt = [z for z in journal if z[0] == "zuschuss"]
    try:
        bilanz(plan, journal + doppelt)
    except ValueError as fehler:
        if "doppelte" not in str(fehler):
            raise
    else:
        raise ValueError("Doppelter Transfer unerkannt")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Alle Einzelwerte und Konten ausgeben")
    args = parser.parse_args()
    daten = pruefe(bericht())
    if args.json:
        print(json.dumps(daten, ensure_ascii=False, sort_keys=True, indent=2))
    else:
        punkte = [p for h in daten["haushalte"] for p in h["b2"]]
        print(f"24 Haushalte · {len(punkte)} Prüfpunkte, davon "
              f"{sum(p['gesperrt'] for p in punkte)} gesperrt · keine Nettofreigabe.")
        print("H04 · Modelljahr 2026 · Änderung in Cent gegenüber der Basis")
        for arm, werte in daten["paare"]["H04"].items():
            print(arm, werte["delta_jahr"])


if __name__ == "__main__":
    main()
