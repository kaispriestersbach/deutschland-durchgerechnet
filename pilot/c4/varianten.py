"""Gepaarte Sensitivitätsrechnung. Keine Kopplung zwischen Monatslohn und Wochenplan."""
from itertools import product
import json
from pathlib import Path

from pilot.b1 import faelle
from pilot.b1.kern import brutto, hilfe, wochenplan

STUNDEN = (85, 90, 95, 100, 110)
FENSTER = {"Basis": (8, 13), "A": (7, 14), "B": (8, 15), "C": (8, 13), "D": (10, 17)}
SCHLUSS = "2025-02-22"
RAHMEN = {
    "informationsschluss": SCHLUSS, "monat": "2027-01", "montag": "2026-07-06",
    "ausgangsgruppe": "B1 · eine Erwerbsperson mit einem Job und ein Ausgangskind",
    "verdienst": "Brutto in Cent je Monat", "preisjahr": 2025, "index": 100,
    "bedarf": "Mo–Fr 8 bis 15 Uhr einschließlich Wegen, Wochenende frei",
}


def gleich(ist, soll, feld):
    if json.dumps(ist, sort_keys=True) != json.dumps(soll, sort_keys=True):
        raise ValueError(f"C4 · {feld} weicht ab")


def paarpruefung(basis, reform):
    for name in RAHMEN:
        gleich(basis.get(name), reform.get(name), name)
        gleich(basis.get(name), RAHMEN[name], name)
    gleich(basis.get("donnerstag_zu"), reform.get("donnerstag_zu"), "gemeinsamer Schock")
    if type(basis.get("donnerstag_zu")) is not bool:
        raise ValueError("C4 · gemeinsamer Schock fehlt")
    gleich(sorted(basis), sorted(reform), "Vergleichsfelder")
    gleich(sorted(basis), sorted([*RAHMEN, "donnerstag_zu"]), "zusätzliche Größen")


def regeln(paket, stunden, geschlossen, angenommen):
    if paket not in FENSTER or type(stunden) is not int or stunden not in STUNDEN:
        raise ValueError("C4 · unbekannter Plan oder Stundenwert")
    if type(geschlossen) is not bool or type(angenommen) is not bool:
        raise ValueError("C4 · Schließung und Annahme separat belegen")
    if paket == "Basis" and (stunden != 100 or geschlossen or not angenommen):
        raise ValueError("C4 · widersprüchliche Basisregeln")


def rechnen(paket, stunden, geschlossen, angenommen, donnerstag_zu):
    regeln(paket, stunden, geschlossen, angenommen)
    if type(donnerstag_zu) is not bool:
        raise ValueError("C4 · gemeinsamer Schock fehlt")
    satz = 1350 if paket == "Basis" else 1500
    start, ende = FENSTER[paket if angenommen else "Basis"]
    angebot, privat = [], []
    for tag in range(5):
        ausfall = (tag == 2 and geschlossen and angenommen) or (tag == 3 and donnerstag_zu)
        angebot.append([] if ausfall else [[start * 60, ende * 60]])
        # Private Übernahme der gesamten Restzeit ist eine zusätzliche Annahme.
        luecken = [[480, start * 60], [ende * 60, 900]]
        privat.append([[480, 900]] if ausfall else [[a, b] for a, b in luecken if a < b])
    woche = wochenplan([[[480, 900]]] * 5 + [[], []], angebot + [[], []])
    zeit = hilfe({"V": {"Kind": privat + [[], []]}})["je_person"]["V"]
    return {"paket": paket, "stunden": stunden, "geschlossen": geschlossen, "satz_cent": satz,
            "von": FENSTER[paket][0], "bis": FENSTER[paket][1],
            "brutto_cent": brutto(satz, stunden * 60), "offen_minuten": woche["offen"],
            "passend_minuten": woche["passend"], "luecke_minuten": woche["luecke"],
            "hilfe_minuten": zeit}


def bezug(zeile, basis):
    return dict(zeile, differenz_cent=zeile["brutto_cent"] - basis["brutto_cent"],
                gewinn_minuten=zeile["passend_minuten"] - basis["passend_minuten"],
                entlastung_minuten=basis["hilfe_minuten"] - zeile["hilfe_minuten"])


def handwert(ref, paket, stunden, geschlossen, angenommen, donnerstag_zu):
    """Erwartung aus vorgegebenen Tagesminuten und Beträgen ohne Intervallalgorithmus."""
    alt = paket == "Basis"
    plan = ref["tageswerte"][paket]
    wirksam = plan if angenommen else ref["tageswerte"]["Basis"]
    tage = 4 if donnerstag_zu else 5
    basis = tage * 300
    offen = tage - int(geschlossen and angenommen)
    passend = offen * wirksam["passend"]
    betrag = ref["basis_cent"] if alt else ref["brutto_cent"][str(stunden)]
    return {"paket": paket, "stunden": stunden, "geschlossen": geschlossen,
            "satz_cent": 1350 if alt else 1500, "von": plan["von"], "bis": plan["bis"],
            "brutto_cent": betrag, "differenz_cent": betrag - ref["basis_cent"],
            "offen_minuten": offen * wirksam["offen"], "passend_minuten": passend,
            "gewinn_minuten": passend - basis, "luecke_minuten": 2100 - passend,
            "hilfe_minuten": 2100 - passend, "entlastung_minuten": passend - basis}


def matrix(ref, donnerstag_zu=False):
    rahmen = dict(RAHMEN, donnerstag_zu=donnerstag_zu)
    alt = ("Basis", 100, False, True, donnerstag_zu)
    basis = rechnen(*alt)
    basis = bezug(basis, basis)
    gleich(basis, handwert(ref, *alt), "Basishandwert")
    zeilen = []
    for paket, stunden, zu, annahme in product("ABCD", STUNDEN, (False, True), (True, False)):
        paarpruefung(rahmen, dict(RAHMEN, donnerstag_zu=donnerstag_zu))
        args = paket, stunden, zu, annahme, donnerstag_zu
        erwartet = handwert(ref, *args)
        ist = bezug(rechnen(*args), basis)
        gleich(ist, erwartet, f"Plan {paket}, {stunden} h, Mittwoch zu={zu}, angenommen={annahme}")
        zeilen.append({"angenommen": annahme, "soll": erwartet, "ist": ist})
    return basis, zeilen


def zusammenfassung(zeilen):
    werte = [z["ist"] for z in zeilen]
    treffer = {z["stunden"] for z in werte if z["differenz_cent"] == 0}
    if len(treffer) != 1:
        raise ValueError("C4 · Schwelle nicht eindeutig im Raster")
    schluessel = ("differenz_cent", "offen_minuten", "passend_minuten", "gewinn_minuten",
                  "luecke_minuten", "hilfe_minuten", "entlastung_minuten")
    spannen = {k: [min(z[k] for z in werte), max(z[k] for z in werte)] for k in schluessel}
    return treffer.pop(), spannen


def b1_abgleich(basis, zeilen):
    protokoll = faelle.bericht()
    lohn, zeit = protokoll["L1"], protokoll["K1"]
    gleich(lohn["monat"], RAHMEN["monat"], "B1-Monat")
    gleich(zeit["montag"], RAHMEN["montag"], "B1-Woche")
    gleich(lohn["basis"]["brutto_cent"], basis["brutto_cent"], "B1-Lohnbasis")
    pruefplaene = {v["id"]: v for v in zeit["varianten"]}
    gleich(pruefplaene["basis"]["luecke"], basis["luecke_minuten"], "B1-Zeitbasis")
    loehne = {v["bezahlte_minuten"]: v["brutto_cent"] for v in lohn["varianten"]}
    for z in zeilen:
        x = z["ist"]
        gleich(x["brutto_cent"], loehne[x["stunden"] * 60], "B1-Job")
        name = {("A", False): "frueher", ("B", False): "laenger",
                ("B", True): "schliessung"}.get((x["paket"], x["geschlossen"]))
        if z["angenommen"] and name:
            gleich(x["luecke_minuten"], pruefplaene[name]["luecke"], "B1-Betreuung")
    return pruefplaene


def struktur(ref, plaene):
    # Gleicher Ausfall bei A, anderer Umgang mit dem Mittwoch.
    luecken = {}
    for name, mittwoch in [("ausfall", []), ("ersatz", plaene["ersatz"]["mittwoch_stattdessen"]),
                           ("unbekannt", None)]:
        woche = [[[420, 840]]] * 5 + [[], []]
        woche[2] = mittwoch
        k = wochenplan([[[480, 900]]] * 5 + [[], []], woche)
        luecken[name] = k["luecke"] if k["luecke"] is not None else k["luecke_grenzen"]
    gleich(luecken, ref["struktur_luecke_minuten"], "Ersatz und fehlender Tag")
    return {"soll": ref["struktur_luecke_minuten"], "ist": luecken}
