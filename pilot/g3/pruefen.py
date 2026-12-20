"""G3 · Zeitbudget und getrennte Evidenz für soziale Zielgrößen."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.g3 import zeit
from pilot.g3.zeit import fordere
from pilot.f3 import pruefen as f3
from pilot.f5 import pruefen as f5
from pilot.f5.h2 import kennung

STAND = {
    "pilot/g3/tag.json": "7302343cfd86e4991f4c6f7a31bab85527a7341c72a08b8c02a23f176655eb13",
    "pilot/g3/instrumente.json": "75641d656758170f39c06934edcc1d228da622edf1bc9eeb3feb29aed64259ed",
    "forschung/p07/messblaetter.json": "fc5882cfdf1c774c06e1eedbc215537e58d749ccec4a6e6790c655542892afd4",
    "forschung/p07/messung.py": "d634316cdcd19328629b15f9e6da5eb03aa40d84c9039592eab24cb72f62bd43",
    "forschung/p04/messung.py": "cb76b14e1b72ada0b8b4d1d1b11a1602fd41e648a3890a2cf0c89b69977d8572",
    "konzept/quellen.json": "ea57926e707ab652d3c6badcc0d6cbeb032dd2a868b71c387fb19f62ea629298",
}
SCP = ("https://fgz-risc-data.de/f/e/source/Datenportal/Documentation%20SCP%20W1/"
       "Supplement/SCP_W1_PAPI_T2_AP_de.pdf#page=8")


def lade(name):
    fordere(name in STAND, "Nur feste Messunterlagen")
    pfad = ROOT / name
    fordere(pfad.resolve() == pfad, "Dateiumleitung")
    roh = pfad.read_bytes()
    fordere(sha256(roh).hexdigest() == STAND[name], f"Neue Fassung zuerst prüfen · {name}")
    return json.loads(roh) if name.endswith(".json") else None


def messblaetter(q):
    d = lade("forschung/p07/messblaetter.json")
    karten = {x["id"]: x for x in d["messblaetter"]}
    quellen = {**q, "SCP": SCP, "P07": "forschung/p07/messblaetter.json"}
    blatt = lade("pilot/g3/instrumente.json")
    for schluessel, item in blatt.items():
        vorlage = karten.get(schluessel)
        if schluessel != "SCP3":
            fordere(vorlage["wirkung"] == vorlage["vergleich"] == "gesperrt"
                    and vorlage["mindestfallzahl"] is None, "P07 neu prüfen")
        item["quelle"] = quellen.get(item["quelle"], item["quelle"])
        item["p07"] = vorlage
        item["wirkung"] = None
        item["vergleich_freigegeben"] = False
    return blatt


def ausfall_s1(werte):
    """Grenzen unter allen Berechtigten bei fehlenden Antworten. Keine Imputation."""
    fordere(werte and all(x is None or (type(x) is int and 0 <= x <= 10) for x in werte),
            "Nur gültige Punkte oder fehlend")
    ok = [x for x in werte if x is not None]
    n, m = len(werte), len(ok)
    return {"berechtigt": n, "gueltig": m, "fehlend": n-m, "mittel_gueltig": sum(ok)/m if m else None,
            "stufen": [ok.count(i) for i in range(11)],
            "mittel_grenzen": [sum(ok)/n, (sum(ok) + (n-m)*10)/n]}


def wirkungspfad(f):
    r = f3.bericht()
    fordere(f["historie"]["F3"]["ist_sha256"] == kennung(r)
            and f["freigabe"] is f["extern_repliziert"] is False, "F5-Prüfstand")
    ziele = [x for x in r["transfer"] if x["eingriff"] == "Zeitfenster"]
    fordere(len(ziele) == 9 and all(not x["freigabe"] and x["parameter"] is None for x in ziele),
            "Transfer neu prüfen")
    a, b = ausfall_s1([8, 8, 8, None]), ausfall_s1([7, 7, 7, None])
    lo, hi = a["mittel_grenzen"]
    unten, oben = b["mittel_grenzen"]
    return {"id": "K20", "messblatt": "S1", "quelle": "Q27",
            "eingriff": "Zusätzlich erreichbares und besetztes Angebot für 14–15 Uhr",
            "gegenwelt": "Bisherige Öffnung ohne Zusatzstunde und unveränderte Zuteilung",
            "ziel": "Differenz der mittleren Lebenszufriedenheit je Ausgangsgruppe",
            "population": "Erwachsene Bezugspersonen der Ausgangskinder, unabhängig von Annahme",
            "zeit": "Vor Ankündigung und zwölf Monate nach Start, K1 separat nach sechs Monaten",
            "alternative": "Andere Familienleistungen, Umzug oder Abzug von Personal aus Vergleichsorten",
            "teilgruppen": ziele,
            "anteil_ausserhalb_gemeinsamer_unterstuetzung": None,
            "ausfallprobe_kuenstlich": {"angebot": a, "vergleich": b,
                                        "differenz_grenzen": [lo-oben, hi-unten]},
            "externe_pruefung": None, "wirkung": None, "freigabe": False}, r["q27"]


def bericht(zweck="Messprobe"):
    fordere(zweck == "Messprobe", "Keine Wirkung, historische Verwendung oder Gesamtnote")
    for name in ("forschung/p04/messung.py", "forschung/p07/messung.py"):
        lade(name)
    q = {f"Q{i}": x["url"] for i, x in enumerate(lade("konzept/quellen.json")[18:24], 19)}
    pfad, studie = wirkungspfad(f5.bericht())
    original = studie["literatur"]["tabellen_3_4"]
    historie = {k: {"teilnahme_lokal_punkte": float(original[k]["ohne"][2][0]),
                      "intervall_95": v["teilnahme_lokal_95_punkte"]}
                 for k, v in studie["tabellenprobe"]["ohne"].items()}
    beobachtung = {
        "Q19": {"revision": "2025-06-06", "unbezahlt_minuten_woche": {"weiblich": 29*60+18,
                                                                         "maennlich": 20*60+26}},
        "Q22": {"jahr": 2023, "bundesregierung_6_10_prozent": 36},
        "GEDA": {"quelle": "https://edoc.rki.de/items/f741046f-68be-4b6c-951a-0686e7a6b144",
                 "mindestalter": 15, "zeitraeume": ["04/2019–01/2020", "04/2020–01/2021"],
                 "phq8_ab_10_prozent": [9.2, 7.6], "abweichung_prozentpunkte": (76-92)/10},
        "Q24": {"quelle": ("https://edoc.rki.de/bitstream/handle/176904/13110/"
                          "GBE%20-%20Indikatorenbl%C3%A4tter_Methodeneffekte_JHealthMonit_2025_4-1.pdf"
                          "?isAllowed=y&sequence=1#page=77"),
                "geda_2023_prozent": 14.6, "panel_2024_prozent": 21.2,
                "abstand_prozentpunkte": (212-146)/10, "methodenschaetzung_prozentpunkte": 4.2,
                "methodenschaetzung_intervall_95": [2.6, 5.9], "rechenrest_prozentpunkte": (212-146-42)/10}}
    return {"fassung": "G3.1", "stand": "2026-12-20", "sha256": STAND.copy(), "quellen": q,
            "messblaetter": messblaetter(q), "zeit": zeit.bericht(lade("pilot/g3/tag.json")),
            "teilhabeprobe": zeit.teilhabetage([True, True, False, None] + [False]*24,
                                              [False, True, True, False] + [False]*24),
            "beobachtungen": beobachtung,
            "historische_befunde": {"Q27": {"quelle": studie["literatur"]["quelle"],
                                            "lokale_teilnahme": historie}},
            "pfad": pfad, "freigegebene_wirkungen": [], "gesamtindex": None,
            "freigabe": False}


def pruefe(daten):
    fordere(json.dumps(daten, sort_keys=True, allow_nan=False)
            == json.dumps(bericht(), sort_keys=True, allow_nan=False),
            "Abweichung oder fremdes Ausgabefeld")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    else:
        print("G3 · Modelltag von 04:00 bis 04:00 Uhr. Sorge in Minuten, Haupt- und Nebenzeiten getrennt.")
        for v, personen in d["zeit"]["varianten"].items():
            for p, konto in personen.items():
                print(v, p, konto["konto"]["Z3"], konto["parallel_minuten"])
        print("Beobachtungen · ZVE, OECD und RKI getrennt.")
        print("Historischer Befund · Q27 betrifft eine Zugangsgrenze.")
        print("Freigegebene Wirkungen · keine. Kein Gesamtindex.")


if __name__ == "__main__":
    main()
