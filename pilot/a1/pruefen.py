"""A1 vergleicht feste Handwerte. Die spätere Implementierung ist kein Eingang der Sollwerte."""

from datetime import date
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FORSCHUNG = ROOT / "forschung"


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"A1 · {grund}")


def eindeutig(paare):
    daten = dict(paare)
    fordere(len(paare) == len(daten), "Doppelter Schlüssel")
    return daten


def lade(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"), object_pairs_hook=eindeutig)


def gleich(ist, soll):
    def norm(wert):
        return json.dumps(wert, sort_keys=True, allow_nan=False)
    return norm(ist) == norm(soll)


def zeitlich_passend(modus, bekannt_am):
    """Nur der Zeitfilter. Keine Aussage über Rechte, Geltung oder fachliche Eignung."""
    staende = lade(HERE / "plan.json")["zeitstaende"]
    grenzen = {"wahl": staende["wahl"], "aktualisiert": staende["aktualisiert"],
               **staende["ruecktest"]}
    schluss = grenzen.get(modus, {}).get("schluss")
    return bool(schluss and bekannt_am and date.fromisoformat(bekannt_am) <= date.fromisoformat(schluss))


def abgleichen(auftrag, ist):
    """Nur zwei vollständige technische Prüfobjekte zulassen, nie eine Wirkungsausgabe."""
    muster = {"L1-Muster": "L1", "K1-Muster": "K1"}
    fordere(auftrag in muster, "Wirkung oder unbekannter Auftrag gesperrt")
    plan = lade(HERE / "plan.json")
    pruefe_plan(plan)
    soll = lade(HERE / "referenzen.json")[muster[auftrag]]
    fordere(gleich(ist, soll), f"{auftrag} weicht vom Handsoll ab")


def pruefe_sperren(p04, p10, p12):
    fordere(p12["startbeschluss"] is None and p12["pilotfreigabe"] is False
            and p12["externes_votum"] is None, "P12 neu bewerten")
    aussagen = {a["id"]: a for a in p12["aussagen"]}
    fordere(set(aussagen) == {"brutto", "betreuung", "netto", "sozial", "national"}
            and all(a["beschluss"] is None and a["freigabe"] is False for a in p12["aussagen"]),
            "P12 Einzelentscheidung geändert")
    fordere(p04["auswertung"] == "gesperrt" and all(
        p["freigabe"] == "offen" and p["kleinste_relevante_aenderung"] is None
        and p["mindestfallzahl"] is None for p in p04["protokolle"].values()), "P04 neu bewerten")
    fordere(p10["freigabe"] is False and all(t["freigabe"] is False for t in p10["tests"]),
            "P10 neu bewerten")
    for test in p10["tests"]:
        grenze = 0 if test["art"] == "Rechenprobe" else None
        fordere(gleich([test["toleranz"], test["mindestdifferenz"]], [grenze, grenze]),
                f'P10 Grenzen prüfen · {test["id"]}')


def pruefe_plan(plan):
    p04 = lade(FORSCHUNG / "p04/versionen.json")["fassungen"][-1]
    p10 = lade(FORSCHUNG / "p10/matrix.json")
    p12 = lade(FORSCHUNG / "p12/entscheidung.json")
    pruefe_sperren(p04, p10, p12)
    fordere(plan["status"] == "synthetische Vorarbeit" and plan["startbeschluss"] is None
            and plan["pilotfreigabe"] is False and plan["pruefdaten_eingesehen"] is False,
            "Keine Pilotfreigabe")
    for key, daten in (("p04", p04), ("p10", p10), ("p12", p12)):
        fordere(plan[key + "_fassung"] == daten["fassung"] == 1, f"Fassungswechsel {key}")
    zeit = plan["zeitstaende"]
    fordere(zeit["wahl"]["schluss"] == "2025-02-22"
            and zeit["aktualisiert"]["schluss"] == zeit["aktualisiert"]["rechtsstand"] == "2026-12-19"
            and zeit["ruecktest"]["L22O"]["schluss"] == "2022-09-30"
            and all(v is None for v in zeit["ruecktest"]["KITA"].values()), "Zeitstände vermischt")
    fordere(gleich(plan["musterkalender"], {"signal": "2025-02-19", "start": "2026-01-01",
            "erster_monat": "2026-01", "kalenderjahr": 2026}), "Kalender verändert")
    tests = {t["id"]: t for t in p10["tests"]}
    for key, name, basis, ziel, technik, forschung in (
        ("L1", "lohn.md", "2025-01", "2027-01", "GELD", "L22O"),
        ("K1", "betreuung.md", ["2025-02-10", "2025-02-16"], ["2026-07-06", "2026-07-12"], "ZEIT", "KITA"),
    ):
        fall = plan["protokolle"][key]
        vorlage = p04["protokolle"][key]
        fordere(fall["p04"] == "p04/" + name and fall["entwurf"] == name
                and fall["p12"] == ("brutto" if key == "L1" else "betreuung")
                and sha256((FORSCHUNG / "p04" / name).read_bytes()).hexdigest() == p04["sha256"][name],
                f"{key} Protokoll geändert")
        fordere(fall["basis"] == basis and fall["ziel"] == ziel and fall["monate"] == vorlage["horizont_monate"]
                and fall["einheit"] == vorlage["einheit"], f"{key} Messung")
        fordere(fall["technik"] == technik and fall["forschung"] == forschung and fall["reserviert"]
                and gleich(fall["toleranz"], tests[technik]["toleranz"])
                and fall["pruefdatenkennung"] is None
                and fall["empirische_toleranz"] is tests[forschung]["toleranz"] is None
                and fall["mindestvorteil"] is tests[forschung]["mindestdifferenz"] is None,
                f"{key} Prüfgrenzen oder zurückgehaltene Daten")
    dateien = {"forschung/p04/versionen.json", "forschung/p10/matrix.json", "forschung/p12/entscheidung.json",
               "pilot/a1/lohn.md", "pilot/a1/betreuung.md", "pilot/a1/referenzen.json"}
    fordere(set(plan["sha256"]) == dateien, "Unvollständiger Stand")
    for name in sorted(dateien):
        fordere(sha256((ROOT / name).read_bytes()).hexdigest() == plan["sha256"][name],
                f"Fassung prüfen · {name}")


if __name__ == "__main__":
    pruefe_plan(lade(HERE / "plan.json"))
    print("A1 · Zwei Protokollentwürfe und Handsollwerte geprüft. Pilot und Wirkungen gesperrt.")
