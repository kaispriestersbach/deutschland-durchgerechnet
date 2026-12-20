"""G4.1 · Prüfung fiktiver Wärme-, Mobilitäts- und Außenpreispfade."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.g1 import pruefen as g1

PLAN = "195df5bca937eb86d3470afc74b69f1ab85a119a6c45e24094e0b4fcf1944197"
VARIANTEN = ("plan", "spaet", "begrenzt")
TRAEGER = ("gas_kwh", "benzin_l", "strom_kwh")


def check(ok, text):
    if not ok:
        raise ValueError("G4 · " + text)


def lade():
    roh = Path(__file__).with_name("plan.json").read_bytes()
    check(sha256(roh).hexdigest() == PLAN, "Plan geändert")
    p = json.loads(roh)
    check(g1.lade("konzept/quellen.json")[30]["url"] == p["q31"]["quelle"], "Q31 prüfen")
    return p


def termine(plan, variante):
    check(variante in VARIANTEN + ("basis",), "Variante unbekannt")
    start = {k: v["fruehestens"] + (3 if variante == "spaet" else 0)
             for k, v in plan["umbau"].items()}
    if variante == "basis":
        return dict.fromkeys(start)
    if variante == "begrenzt":
        start.update(stromnetz=None, bus=None)
    # Ohne die zusätzliche Netzkapazität gehen beide elektrischen Anlagen nicht in Betrieb.
    for k in ("waermepumpe", "elektroauto"):
        if start["stromnetz"] is None:
            start[k] = None
        else:
            start[k] = max(start[k], start["stromnetz"])
    return start


def erreichbar(weg, auto, bus_neu):
    """null im Fahrplan bezeichnet hier eine belegte Angebotslücke, nie eine unbekannte Zeit."""
    check(type(auto) is bool and type(bus_neu) is bool, "Verfügbarkeit offen")
    bus = weg["bus_neu_min" if bus_neu else "bus_alt_min"]
    werte = {"fuss": weg["fuss_min"]}
    if auto:
        werte["auto"] = weg["auto_min"]
    if bus is not None:
        werte["bus"] = bus
    check(all(type(x) is int and x > 0 for x in [*werte.values(), weg["grenze_min"]]),
          "Wegzeiten oder Grenze fehlen")
    zeit = min(werte.values())
    return {"minuten": zeit, "erreichbar": zeit <= weg["grenze_min"]}


def energiekonto(plan, mengen, index):
    # Pro Träger gibt es nur einen Eintrag. Der Index bestimmt nur den variablen Teil.
    check(type(index) is int and index in (100, 120), "Energiepfad prüfen")
    check(set(mengen) == set(TRAEGER), "Energieträger fehlen oder zusätzliche Buchung")
    kosten = aufschlag = co2 = 0
    preise = {}
    for k, menge in mengen.items():
        check(type(menge) is int and menge >= 0, "Verbrauch muss vollständig und nichtnegativ sein")
        tarif = plan["preise_cent"][k]
        variabel, rest = divmod(tarif["importabhaengig"] * index, 100)
        check(rest == 0, "Preisrundung ungeklärt")
        preise[k] = tarif["fest"] + variabel
        kosten += menge * preise[k]
        aufschlag += menge * (variabel - tarif["importabhaengig"])
        co2 += menge * tarif["direkt_g_co2"]
    return {"mengen": mengen, "preise_cent": preise, "laufend_cent": kosten,
            "davon_preisschock_cent": aufschlag, "direkt_g_co2": co2}


def jahr(plan, start, j, index):
    aktiv = {k for k, ab in start.items() if ab is not None and ab <= j}
    haus, mobil = plan["objekt"], plan["mobilitaet"]
    pumpe, auto = "waermepumpe" in aktiv, "elektroauto" in aktiv
    gas = haus["gas_nach_sanierung_kwh_jahr" if "huelle" in aktiv else "gas_kwh_jahr"]
    km100, rest = divmod(mobil["pkw_km_jahr"], 100)
    check(rest == 0, "Streckenauflösung prüfen")
    strom_waerme = haus["waermepumpe_strom_kwh_jahr"] if pumpe else 0
    strom_pkw = mobil["strom_kwh_je_100_km"] * km100 if auto else 0
    mengen = {"gas_kwh": 0 if pumpe else gas,
              "benzin_l": 0 if auto else mobil["liter_je_100_km"] * km100,
              "strom_kwh": strom_waerme + strom_pkw}
    konto = energiekonto(plan, mengen, index)
    kauf = {k: v["einmalig_cent"] for k, v in plan["umbau"].items()
            if start[k] == j and v["einmalig_cent"] is not None}
    zugang = {art: {ziel: erreichbar(weg, mit_auto, "bus" in aktiv)
                    for ziel, weg in plan["wege"].items()}
              for art, mit_auto in (("mit_auto", True), ("ohne_auto", False))}
    return {**konto, "strom_waerme_kwh": strom_waerme, "strom_auto_kwh": strom_pkw,
            "anschaffungen_cent": kauf, "ausgaben_cent": konto["laufend_cent"] + sum(kauf.values()),
            "zugang": zugang}


def lauf(basis, reform, variante="plan"):
    vertrag = g1.pruefe_paar(basis, reform)
    check(variante in VARIANTEN, "Planvariante erforderlich")
    plan = lade()
    start, alt = termine(plan, variante), termine(plan, "basis")
    jahre = {}
    for j in g1.JAHRE:
        index = vertrag["jahre"][str(j)]["energiepreis_index"]
        a = jahr(plan, alt, j, index)
        b = jahr(plan, start, j, index)
        delta = {k: b[k] - a[k] for k in ("ausgaben_cent", "laufend_cent", "direkt_g_co2")}
        jahre[str(j)] = {"energiepreis_index": index, "basis": a, "reform": b, "delta": delta}
    return {"kennung": vertrag["kennung"], "variante": variante, "start": start, "jahre": jahre,
            "kopplung": False, "empirisch": None}


def uebergabe(basis, reform, variante="plan"):
    """G6 darf diese Testwerte nur lesen. Ein Index ist keine weitere Zahlung."""
    fall = lauf(basis, reform, variante)
    zeilen = []
    for j, daten in fall["jahre"].items():
        for arm in ("basis", "reform"):
            zeilen.append({
                "schluessel": [fall["kennung"], variante, j, arm, "G4-H1", "Energie"],
                "energiepreis_index": daten["energiepreis_index"],
                "energieausgaben_cent": daten[arm]["laufend_cent"],
                "darin_preisschock_cent": daten[arm]["davon_preisschock_cent"],
                "zugang_mit_auto": daten[arm]["zugang"]["mit_auto"],
            })
    return {"fassung": "G4.1", "preisbasis": 2025, "einheit": "Cent je Kunsthaushalt und Jahr",
            "quelle_preis": "G1.energiepreis_index", "buchung": "nur G4",
            "kopplung": False, "importrechnung": None, "zeilen": zeilen}


def pruefe_uebergabe(daten, basis, reform, variante="plan", *, gebucht=()):
    soll = uebergabe(basis, reform, variante)
    check(g1.gleich(daten, soll), "Doppelte, fehlende oder veränderte Übergabe")
    schluessel = {tuple(z["schluessel"]) for z in soll["zeilen"]}
    check(len(schluessel) == 2 * len(g1.JAHRE) and not schluessel.intersection(map(tuple, gebucht)),
          "Energie im selben Lauf bereits erfasst")
    return soll


def ticketprobe(q31, jahr, szenario):
    """Nur Abgrenzung des Q31-Modellfensters. Kein Tarif im G4-Haushalt."""
    check(type(jahr) is int and jahr in g1.JAHRE and szenario in ("MMS", "MWMS"), "Q31-Szenario prüfen")
    if jahr == 2025:
        return q31["ticket_monat_2025_euro"]
    if szenario == "MWMS":
        return q31["ticket_monat_ab_2026_mwms_real_euro"]
    return None


def bericht():
    plan = lade()
    paare = {}
    for w in g1.VARIANTEN:
        for p in g1.PFADE:
            a, b = g1.aussenpfad(w, p), g1.aussenpfad(w, p)
            paare[a["kennung"]] = {}
            for v in VARIANTEN:
                fall = lauf(a, b, v)
                reihe = fall["jahre"]
                # Zwei unabhängige Summen über denselben Pfad. Keine Addition von Alternativen.
                summe = sum(z["delta"]["ausgaben_cent"] for z in reihe.values())
                kauf = sum(plan["umbau"][k]["einmalig_cent"] for k, t in fall["start"].items()
                           if t in g1.JAHRE and plan["umbau"][k]["einmalig_cent"] is not None)
                check(summe == kauf + sum(z["delta"]["laufend_cent"] for z in reihe.values()),
                      "Anschaffung fehlt oder doppelt")
                paare[a["kennung"]][v] = {
                    "start": fall["start"], "delta_ausgaben_2025_2045_cent": summe,
                    "delta_direkt_2025_2045_g_co2": sum(z["delta"]["direkt_g_co2"] for z in reihe.values()),
                    "jahre": {k: reihe[k] for k in ("2029", "2030", "2035", "2045")}}
    test = paare["G1.1-W2-bruch"]["plan"]["jahre"]
    check(test["2029"]["basis"]["laufend_cent"] == 263000
          and test["2030"]["basis"]["laufend_cent"] == 282000
          and test["2035"]["reform"]["laufend_cent"] == 160000
          and test["2035"]["reform"]["direkt_g_co2"] == 0, "Handwerte prüfen")
    ticket = {s: {str(j): ticketprobe(plan["q31"], j, s) for j in (2025, 2026)}
              for s in ("MMS", "MWMS")}
    return {**plan, "q31_ticket_monat_euro": ticket, "paare": paare}


def pruefe(daten):
    soll = bericht()
    check(g1.gleich(daten, soll), "Abweichung oder unbelegte Freigabe")
    return soll


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        ergebnis = pruefe(bericht())
        if args.json:
            print(json.dumps(ergebnis, indent=2, ensure_ascii=False, allow_nan=False))
        else:
            print("G4.1 · 18 technische Paare. Fachprüfung und Kopplung offen.")
    except (ValueError, KeyError, OSError) as exc:
        parser.error(str(exc))
