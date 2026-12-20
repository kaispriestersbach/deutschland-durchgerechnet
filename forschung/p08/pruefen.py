"""Kontrolliert die beiden Umsetzungsblätter und deren künstliche Beispiele."""

from datetime import date
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
VARIANTEN = ("voll", "verzoegert", "begrenzt")


def pruefe(ok, hinweis):
    if not ok:
        raise ValueError(f"P08 · {hinweis}")


def pruefe_lohn(fall):
    for ziel in fall["programm"]:
        if ziel["art"] == "Verfahrensziel" or ziel["quelle"] == "UNION":
            pruefe(ziel["cent_pro_stunde"] is None, "Betrag für Verfahrensziel")
    basis = fall["beispiel"]
    for key in VARIANTEN:
        v = fall["varianten"][key]
        delta = (v["cent_pro_stunde"] - basis["basis_cent_pro_stunde"]) * basis["stunden_pro_monat"]
        soll, ist = v["monate_anspruch"], v["monate_abgerechnet"]
        pruefe(0 <= ist <= soll <= 12, f"Lohnmonate {key}")
        pruefe((v["mehrbrutto_cent_jahr"], v["rueckstand_cent"]) ==
               (ist * delta, (soll - ist) * delta), f"Abrechnung {key}")


def pruefe_kita(fall):
    pruefe(all(ziel["fenster"] is None for ziel in fall["programm"]),
           "Die Programme belegen keine konkreten Öffnungszeiten")
    # Kontrollrechnung für genau ein Fenster je Werktag, kein Bedarf am Wochenende.
    basis = fall["beispiel"]
    von, bis = basis["bedarf"]

    def luecke(plan):
        pruefe(len(plan) == 5 and all(0 <= a < b <= 1440 for a, b in plan), "Werktage")
        pruefe(sum(b - a for a, b in plan) == 35 * 60, "Vertragsstunden der Gegenprobe")
        return sum(bis - von - max(0, min(bis, b) - max(von, a)) for a, b in plan)

    alt = luecke([basis["bisher"]] * 5)
    pruefe(alt == basis["luecke_bisher"], "Ausgangslücke")
    for key in VARIANTEN:
        v = fall["varianten"][key]
        neu = luecke(v["fenster"])
        pruefe((v["luecke_minuten"], v["delta_minuten"]) == (neu, neu - alt), f"Zeitplan {key}")


def pruefe_daten(daten, register):
    grenze = date.fromisoformat(daten["historischer_stichtag"])
    pruefe(daten["historischer_stichtag"] == register["historischer_stichtag"], "Informationsschluss")
    quellen = daten["quellen"]
    pruefe(all(url.startswith("https://") for url in quellen.values()), "Beleg ohne URL")
    faelle = daten["faelle"]
    pruefe(set(faelle) == {"L1", "K1"}, "Pilotfälle")
    for key, monate, leer in (("L1", 12, ("cent_pro_stunde", "mehrbrutto_cent_jahr", "rueckstand_cent")),
                              ("K1", 6, ("fenster", "luecke_minuten", "delta_minuten"))):
        fall = faelle[key]
        pruefe(fall["horizont_monate"] == monate, f"Messzeitpunkt {key}")
        for feld in ("instrument", "zustaendigkeit", "zustimmung", "rechtsstand", "finanzierung",
                     "personal", "zeitplan", "vollzugsnachweis", "offene_rechtsfragen", "anker"):
            pruefe(fall.get(feld), f"{key} ohne {feld}")
        pruefe(fall["pruefstatus"] == "offen", "Rechtsprüfung steht aus")
        pruefe({p["quelle"] for p in fall["programm"]} == {"SPD", "UNION"} <= quellen.keys(),
               f"Programmquellen {key}")
        pruefe(fall["rechtsquellen"] and set(fall["rechtsquellen"]) <= quellen.keys(), "Rechtsquellen")
        v = fall["varianten"]
        pruefe(set(v) == set(VARIANTEN) | {"einigung"}, f"Varianten {key}")
        pruefe(all(v[k]["art"] == "Annahme" for k in VARIANTEN), "Annahme kennzeichnen")
        e = v["einigung"]
        pruefe(e["quelle"] == "KOA" and "KOA" in quellen and e["art"] == "Gegenprüfung"
               and grenze < date.fromisoformat(e["unterzeichnet"]) <= date.fromisoformat(daten["stand"]),
               "Spätere Einigung getrennt halten")
        pruefe(all(e[k] is None for k in leer), "Unbelegte Festlegung in der Einigung")
    spaeter = faelle["L1"]["spaeteres_recht"]
    pruefe(spaeter["quelle"] in quellen and date.fromisoformat(spaeter["ausgefertigt"]) > grenze,
           "Spätere Verordnung")
    pruefe_lohn(faelle["L1"])
    pruefe_kita(faelle["K1"])

    test = daten["historischer_test"]
    pruefe(test["wahlperiode"] == 20 and date.fromisoformat(test["ende"]) <=
           date.fromisoformat(daten["stand"]), "Wahlperiode")
    for zeile in test["faelle"]:
        pruefe(all(zeile.get(k) for k in ("zusage", "einigung", "rechtsakt", "mittelabfluss",
                                         "vollzug", "quellen")), "Unvollständige Prüfkette")
        pruefe(set(zeile["quellen"]) <= quellen.keys(), "Historischer Beleg")
    status = {z["id"]: z["rechtsakt"] for z in test["faelle"]}
    pruefe(status.get("Lohnuntergrenze") == "in Kraft" and
           status.get("Kindergrundsicherung") == "gescheitert", "Kontrastfälle bewahren")


if __name__ == "__main__":
    pruefe_daten(json.loads((HERE / "umsetzung.json").read_text(encoding="utf-8")),
                 json.loads((HERE.parent / "register.json").read_text(encoding="utf-8")))
    print("P08 · Zwei Blätter mit je vier Varianten und zwei historischen Fällen geprüft.")
