"""F6.1 · Historische Rechenproben für 2022. Keine Individualdaten oder Prognosen."""
import argparse
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
STAND = {
    "pilot/f6/plan.json": "a94ef2b8d1a814c5196e556abeaee701718253ec9ad07cfbf7986eb67c9d4448",
    "pilot/f6/pruefwerte.json": "3bc435f6d8c0bc7340b78dfc86e81e2f522234f25294f7b1d185af82239b69ca",
    "forschung/p04/lohn.md": "52b85ad3d2e9ae3b053f6eee52f4a9d7f2c8d9466dfd4e8bd79583c998007b16",
    "forschung/p05/lohn.json": "8e909e699fbf9195c6b842502968aaa47abedb60bf732b5b4373c9227ce0e4d6",
    "forschung/p10/matrix.json": "9b2eb53c5819dc4f7f2ed984430e3f0ab22c30489cbcad5dac6c78aea16cb08a",
}
BAND = {"nah": (100, 110), "eng": (100, 105), "fern": (110, 120)}


def check(ok, text):
    if not ok:
        raise ValueError(text)


def lese(name):
    daten = (ROOT / name).read_bytes()
    check(sha256(daten).hexdigest() == STAND[name], "Stand geändert · " + name)
    if name.endswith(".json"):
        return json.loads(daten)


def baender(grenze):
    check(type(grenze) is int and grenze in (1045, 1200), "Unbekannte Stufe")
    bericht = {}
    for key, (a, b) in BAND.items():
        # Rechts offene Bänder, ohne Rundung von Zwischengrenzen.
        werte = range((grenze * a + 99) // 100, (grenze * b + 99) // 100)
        anzahl = sum(x < 1200 for x in werte)
        bericht[key] = {"von_cent": werte[0], "bis_cent": werte[-1],
                        "centwerte": len(werte), "unter_oktober": anzahl,
                        "band_mitbetroffen": anzahl > 0}
    return bericht


def gruppen(saetze, grenze):
    check(saetze and all(type(x) is int and x > 0 for x in saetze.values()), "Lohn prüfen")
    return {"betroffen": [k for k, s in saetze.items() if s < grenze],
            **{name: [k for k, s in saetze.items() if b["von_cent"] <= s <= b["bis_cent"]]
               for name, b in baender(grenze).items()}}


def grenzprobe(regeln):
    ergebnis = {}
    for datum, regel in regeln.items():
        lohn, mini = regel["stunde"], regel["mini"]
        if datum >= "2022-10":
            check(mini == ((lohn * 130 + 299) // 300) * 100, "Dynamische Grenze falsch")
        ergebnis[datum] = {"volle_minuten_zum_mindestlohn": mini * 60 // lohn,
                           "cent_bei_43_stunden": 43 * lohn,
                           "480_euro_bis_zur_grenze": 48000 <= mini}
    return ergebnis


def vorlauf(plan, drift_unter=0):
    """Technische Vortrends, Gruppe nach jeweiligem Ausgangsmonat."""
    kalender = plan["vorlauf"]
    check(len(kalender) == len(set(kalender)) == 12 and kalender == sorted(kalender)
          and kalender[0] == "2019-06" and kalender[-1] == plan["b_kandidat"] == "2020-05"
          and kalender[5] == plan["placebo"] == "2019-11", "Vorfenster prüfen")
    basis = plan["basis_cent_pro_stunde"]
    return {d: {k: x + (i - 11 if x < drift_unter else 0) for k, x in basis.items()}
            for i, d in enumerate(kalender)}


def trends(plan, grenze, vor):
    monate = plan["vorlauf"]
    check(list(vor) == monate, "Außerhalb des Vorfensters")
    start = vor[monate[0]]
    check(all(set(v) == set(start) for v in vor.values()), "Lücke im Vorlauf")
    haupt = gruppen(vor[monate[-1]], grenze)
    schein = gruppen(start, grenze)

    def relativ(gruppe, datum):
        def aenderung(arm):
            return mean(vor[datum][p] - start[p] for p in gruppe[arm])
        return aenderung("betroffen") - aenderung("nah")

    # Vor B liegen beide Gruppen noch vor dem Eingriff. Stunden und Betrieb konstant.
    placebo = relativ(schein, plan["placebo"])
    return {"monat_cent_pro_stunde": {d: relativ(haupt, d) for d in monate},
            "placebo_cent_pro_stunde": placebo,
            "placebo_monatscent": {f: std * placebo for f, std in plan["basis_stunden"].items()}}


def beobachtung(lohn, stunden, wechsel=False):
    check(type(lohn) is int and lohn > 0 and type(wechsel) is bool, "Lohn oder Wechsel prüfen")
    if stunden is None:
        check(not wechsel, "Fehlender Verlauf mit unbelegtem Wechsel")
        return {"cent": None, "stunden": None, "satz": None, "zustand": "offen"}
    check(type(stunden) is int and stunden >= 0 and (stunden or not wechsel), "Zeit prüfen")
    return {"cent": lohn * stunden, "stunden": stunden, "satz": lohn if stunden else None,
            "zustand": ("Wechsel" if wechsel else "Verbleib") if stunden else "Abgang"}


def verlauf(plan, werte, form, datum):
    basis = plan["basis_cent_pro_stunde"]
    std = plan["basis_stunden"][form]
    ziel = werte["kunstpanel"][datum][form]
    check(len(ziel) == 4 and datum in ("2022-07", "2022-10", "2023-07", "2023-10"),
          "Zielbestand prüfen")
    stunden = dict(zip("ABCD", ziel))
    mindest = plan["recht_cent"][max(t for t in plan["recht_cent"] if t <= datum)]["stunde"]
    wechsel = werte["betriebswechsel"]
    return {k: beobachtung(max(s, mindest), stunden.get(k, std),
                           datum >= wechsel["ab"] and form == wechsel["form"] and k == wechsel["person"])
            for k, s in basis.items()}


def aenderung(keys, basis, ziel, feld="cent"):
    check(set(keys) <= basis.keys() and set(keys) <= ziel.keys() and len(set(keys)) == len(keys),
          "Fehlende oder doppelte Person")
    if not keys or any(None in (basis[k][feld], ziel[k][feld]) for k in keys):
        return None
    return mean(ziel[k][feld] - basis[k][feld] for k in keys)


def differenz(arme, band, grenze, basis, ziel):
    """Jedes gemischte Juliband sperren. Auch im übrigen Panel nur eine Rechenprobe."""
    if baender(grenze)[band]["band_mitbetroffen"]:
        return None
    if set(arme["betroffen"]) & set(arme[band]):
        return None
    if any(basis[k]["satz"] is None or basis[k]["satz"] < 1200 for k in arme[band]):
        return None
    a = aenderung(arme["betroffen"], basis, ziel)
    b = aenderung(arme[band], basis, ziel)
    return None if None in (a, b) else a - b


def auswertung(plan, werte, stufe, arme, form):
    s = plan["stufen"][stufe]
    keys = arme["betroffen"]
    std = plan["basis_stunden"][form]
    basis = {k: beobachtung(v, std) for k, v in plan["basis_cent_pro_stunde"].items()}
    ziel = verlauf(plan, werte, form, s["ziel"])
    start = verlauf(plan, werte, form, s["start"])
    fehlend = {**ziel, "B": beobachtung(1200, None)}
    spill = {**ziel, "E": beobachtung(1240, std)}
    kontraste = {b: differenz(arme, b, s["cent"], basis, ziel) for b in BAND}
    # Reine Feststundenreferenz zu T+12 enthält für beide Ausgangsgruppen Oktober.
    fest = {k: beobachtung(max(v, 1200), std) for k, v in plan["basis_cent_pro_stunde"].items()}
    beobachtet = [k for k in keys if ziel[k]["satz"] is not None]
    im_betrieb = [k for k in keys if ziel[k]["zustand"] == "Verbleib"]
    return {
        "n": len(keys), "zu_t": {k: start[k] for k in keys},
        "zu_t_plus_12": {k: ziel[k] for k in keys},
        "aenderung_monatscent": aenderung(keys, basis, ziel),
        "aenderung_bezahlte_stunden": aenderung(keys, basis, ziel, "stunden"),
        "aenderung_cent_pro_stunde_weiterbeschaeftigte": aenderung(beobachtet, basis, ziel, "satz"),
        "aenderung_monatscent_nur_im_betrieb": aenderung(im_betrieb, basis, ziel),
        "verbleib_betrieb": len(im_betrieb), "beschaeftigt": len(beobachtet),
        "feststunden_monatscent": aenderung(keys, basis, fest),
        "bei_fehlendem_verlauf": aenderung(keys, basis, fehlend),
        "bandkontrast_monatscent": kontraste,
        "ausstrahlung_monatscent": {b: differenz(arme, b, s["cent"], basis, spill) for b in BAND},
        "drift_bis_null_monatscent": kontraste["nah"],
        "wirkung": None,
    }


def literatur(werte):
    q35, q36 = werte["Q35"], werte["Q36"]
    p05 = {r["id"]: r for r in lese("forschung/p05/lohn.json")}
    for name in ("Q35", "Q36"):
        check(werte[name]["quelle"] in p05[name]["links"] and p05[name]["parameter"] is None
              and werte[name]["parameter"] is None, "Transfer gesperrt")
    def delta(nachher, vorher):
        return [float(Decimal(str(a)) - Decimal(str(b))) for a, b in zip(q35[nachher], q35[vorher])]
    return {"Q35": {**q35, "juli": delta("juli_april", "juni_maerz"),
                    "oktober": delta("oktober_juli", "september_juni")},
            "Q36": {**q36, "je_10_prozentpunkte": {
                k: [float(Decimal(str(v)) / 10) for v in q36[k]]
                for k in ("je_anteilseinheit", "standardfehler")}}}


def pruefen():
    plan = lese("pilot/f6/plan.json")
    lese("forschung/p04/lohn.md")
    p10 = {r["id"]: r for r in lese("forschung/p10/matrix.json")["tests"]}
    for key in ("L22J", "L22O", "PLACEBO", "TREND", "SELEKTION", "AUSSTRAHLUNG"):
        check(p10[key]["toleranz"] is None and p10[key]["freigabe"] is False, "P10 prüfen")
    vor = vorlauf(plan)
    basis = vor[plan["b_kandidat"]]
    stufen = plan["stufen"]
    arme = {k: gruppen(basis, s["cent"]) for k, s in stufen.items()}
    trend = {k: {"stabil": trends(plan, s["cent"], vor),
                 "drift": trends(plan, s["cent"], vorlauf(plan, drift_unter=s["cent"]))} for k, s in stufen.items()}
    # Erst jetzt die erfundenen Folgebeobachtungen und die publizierten Ergebnisse öffnen.
    werte = lese("pilot/f6/pruefwerte.json")
    kunst = {k: {form: auswertung(plan, werte, k, arme[k], form) for form in plan["basis_stunden"]}
             for k in stufen}
    check(kunst["juli"]["minijob"]["aenderung_monatscent"] == -14320
          and kunst["oktober"]["teilzeit"]["verbleib_betrieb"] == 3,
          "Verlauf stimmt nicht mit Handrechnung überein")
    # Gegenprobe einer unzulässigen Neusortierung im Juli, ohne die Zuordnung zu ersetzen.
    nach_juli = {k: v["satz"] for k, v in verlauf(plan, werte, "teilzeit", "2022-07").items()}
    nach_juli["A"] = 1200
    verloren = sorted(set(arme["oktober"]["betroffen"]) - set(gruppen(nach_juli, 1200)["betroffen"]))
    return {**plan, "neusortierung_verlust": verloren, "baender": {k: baender(s["cent"]) for k, s in stufen.items()},
            "minijob": grenzprobe(plan["recht_cent"]), "ausgangsgruppen": arme,
            "vortrends": trend, "kunstpanel": kunst, "studien": literatur(werte)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        ergebnis = pruefen()
        if args.json:
            print(json.dumps(ergebnis, indent=2, ensure_ascii=False, allow_nan=False))
        else:
            print("F6.1 · Zwei Stufen, drei Beschäftigungsformen. Historische Wirkungen gesperrt.")
    except (ValueError, KeyError, OSError) as exc:
        parser.error(str(exc))
