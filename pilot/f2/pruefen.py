"""F2 · datierter Wohngeld-Rückblick. Keine Kalibrierung oder Freigabe."""
import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from forschung.p10.validierung import pruefstatus, verfuegbar
from pilot.e4.pruefen import referenzen


SCHLUSS = "2022-12-31"
FELDER = ("haushalte_am_jahresende", "reine_monatsanspruch_euro",
          "teil_monatsanspruch_euro", "bund_laender_jahr_tsd_euro")


def fordere(ok, grund):
    if not ok:
        raise ValueError("F2 · " + grund)


def runde(wert):
    return str(wert.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def abstand(ansatz, ist):
    """Eingaben in ganzen Einheiten. Vorzeichen aus Sicht der Vorhersage."""
    fordere(all(type(x) is int and x >= 0 for x in (ansatz, ist)), "Ungültige Eingabe")
    return {"ansatz": ansatz, "ist": ist, "differenz": ansatz - ist,
            "betrag_relativ_prozent": runde(Decimal(100 * abs(ansatz - ist)) / ist)
            if ist else None}


def fortschreiben(reihe, beobachtung, zum_schluss):
    fordere(type(zum_schluss) is bool and
            verfuegbar(reihe["belegt_am"], SCHLUSS) is zum_schluss, "Datenstand prüfen")
    fordere(set(reihe["werte"]) == set(beobachtung) == set(FELDER), "Bezugsgrößen prüfen")
    return {f: abstand(reihe["werte"][f], beobachtung[f]) for f in FELDER}


def plan():
    matrix = json.loads((ROOT / "forschung/p10/matrix.json").read_text(encoding="utf-8"))
    regel, = [r for r in matrix["tests"] if r["id"] == "WOHNEN"]
    fordere(regel["toleranz"] is None and regel["mindestdifferenz"] is None
            and regel["freigabe"] is False and regel["einheit"] == "Prozent"
            and regel["informationsstand"].startswith("31.12.2022")
            and "Q16" in regel["pruefdaten"], "P10 hat sich geändert")
    return regel


def ausgang():
    # Alle Eingaben datiert. Keine Beobachtung aus dem Reformjahr.
    return {
        "informationsschluss": SCHLUSS,
        "pm514": {"stichtag": "2021-12-31", "belegt_am": "2022-12-05",
                  "werte": dict(zip(FELDER, (595290, 192, 177, 1405800)))},
        "bt_20_3936": {"belegt_am": "2022-10-11", "bisherige": 600000,
                       "hier_neu_einkommen": 1040000, "wechsel": 380000,
                       "bisherige_ohne_reform_euro": 180, "bisherige_mit_reform_euro": 370,
                       "mehrausgaben_wohngeld_tsd_euro": 3700000,
                       "saldiert_mit_anderen_leistungen_tsd_euro": 3039000},
        "bundestitel": {"belegt_am": "2022-11-22", "soll_2022_tsd_euro": 895000,
                        "soll_2023_tsd_euro": 2900000},
        "bgbl_i_2160": {"belegt_am": "2022-12-08", "wirksam": "2023-01-01",
                        "eine_person_cent": {"co2": 1440, "heizen_zusatz": 9600,
                                            "klima_hoechstbetrag_zusatz": 1920}},
    }


def beobachtet():
    refs = referenzen()
    q = refs["wohngeld"]
    werte = q["bestand_31_12_2023"]
    fordere(refs["zur_validierung"] is False and q["veroeffentlicht"] == "2024-09-30"
            and q["Q16"].endswith("PD24_373_22311.html")
            and werte == {"alle_haushalte": 1173550, "reine_anteil_prozent_rund": 98,
                          "reine_mittlerer_monatsanspruch_euro": 297,
                          "teilhaushalte_mittlerer_monatsanspruch_euro": 247}
            and q["ausgaben_2023_millionen_euro"] == "4317.1", "E4/Q16 neu abgleichen")
    ist = dict(zip(FELDER, (werte["alle_haushalte"], werte["reine_mittlerer_monatsanspruch_euro"],
                            werte["teilhaushalte_mittlerer_monatsanspruch_euro"],
                            int(Decimal(q["ausgaben_2023_millionen_euro"]) * 1000))))
    # Deutschlandzeile in den beiden Destatis-Zeitreihen. Veröffentlichungsdatum
    # dieser Fassung unbekannt, daher keinesfalls Eingang des Jahres 2022.
    vorjahr = {"stichtag": "2022-12-31", "belegt_am": None,
               "werte": dict(zip(FELDER, (651825, ist[FELDER[1]] - 106,
                                          ist[FELDER[2]] - 70, 1825000)))}
    return {"q16": q["Q16"], "veroeffentlicht": q["veroeffentlicht"],
            "stichtag": "2023-12-31", "werte": ist, "vorjahr_spaeter_belegt": vorjahr,
            "arten": {"2022": {"reine": 630965, "teil": 20860},
                      "2023": {"reine": 1148095, "teil": 25455}},
            "titel_2501_632_01_ist_tsd_euro": {"2022": 1042929, "2023": 2363962},
            "vpi_prozent": {"dezember_ggue_dezember": "3.7", "jahresmittel": "5.9"},
            "vollzug_berlin_2023_12_12_wochen": {"pankow": "10.4", "land": "14.4",
                                                 "minimum": "8.9", "maximum": "22.3"}}


def gegenproben(vorher, nachher):
    simulation = vorher["bt_20_3936"]
    summe = simulation["bisherige"] + simulation["hier_neu_einkommen"] + simulation["wechsel"]
    bestand = nachher["werte"][FELDER[0]]
    betraege = vorher["bgbl_i_2160"]["eine_person_cent"]
    ausgaben = vorher["bundestitel"]
    ist = nachher["titel_2501_632_01_ist_tsd_euro"]
    soll, basis = ausgaben["soll_2023_tsd_euro"], ausgaben["soll_2022_tsd_euro"]
    vpi = nachher["vpi_prozent"]
    real_monat = Decimal(nachher["werte"][FELDER[1]]) / (
        1 + Decimal(vpi["dezember_ggue_dezember"]) / 100)
    real_jahr = Decimal(nachher["werte"][FELDER[3]]) / (
        1000 + Decimal(vpi["jahresmittel"]) * 10)
    return {
        "simulation_2023": {
            "beguenstigte_tabelle": summe, "beguenstigte_gerundet": 2000000,
            "tabelle_minus_bestand": summe - bestand,
            "gerundet_minus_bestand": 2000000 - bestand,
            "abstand_prozent_der_gerundeten_angabe": runde(
                Decimal(2000000 - bestand) / 20000),
            "abstand_prozent_des_bestands": abstand(2000000, bestand)["betrag_relativ_prozent"],
            "prognosefehler_bestand": None, "prognosefehler_anspruch": None,
            "grund": "Jahresbegünstigte und bisherige Haushalte haben andere Bezugsgruppen als Q16."},
        "titel_2501_632_01_tsd_euro": {
            "umfang": "Bund inklusive Heizkostenzuschuss. Gesonderte Haushaltsprobe.",
            "plan": abstand(soll, ist["2023"]),
            "fortschreibung_soll_2022": abstand(basis, ist["2023"]),
            "fortschreibung_ist_2022_nur_rueckblick": abstand(ist["2022"], ist["2023"]),
            "fehlergewinn_ggue_soll_2022_prozentpunkte": runde(
                Decimal(100 * (abs(basis - ist["2023"]) - abs(soll - ist["2023"]))) / ist["2023"])},
        "komponenten_eine_person": {
            "heizbetrag_cent": betraege["co2"] + betraege["heizen_zusatz"],
            "klimazuschlag_zur_obergrenze_cent": betraege["klima_hoechstbetrag_zusatz"],
            "leistungsplus_cent": None},
        "in_preisen_von_2022": {"reine_dezember_euro": runde(real_monat),
                                "ausgaben_jahr_mio_euro": runde(real_jahr)},
        "vollzug": {"bestand_ohne_rueckstaende": None, "anteil_nichtabruf": None},
        "parallel": {"wechsel_nach_moratorium_2023_06_30": None,
                      "kinderzuschlagseffekt": None},
    }


def bericht():
    regel = plan()
    alt, neu = ausgang(), beobachtet()
    fordere(all(verfuegbar(alt[k]["belegt_am"], SCHLUSS) for k in
                ("bt_20_3936", "bundestitel", "bgbl_i_2160")), "Ex-ante-Quelle zu spät")
    vorjahr = neu["vorjahr_spaeter_belegt"]
    for zeile in (vorjahr, neu):
        arten = neu["arten"][zeile["stichtag"][:4]]
        fordere(sum(arten.values()) == zeile["werte"][FELDER[0]], "Haushaltsarten prüfen")
    return {
        "fassung": "F2.1", "zeitstand": alt, "beobachtung": neu,
        "fortschreibung": {
            "letzter_beleg_2021": fortschreiben(alt["pm514"], neu["werte"], True),
            "vorjahr_2022_nur_rueckblick": fortschreiben(vorjahr, neu["werte"], False)},
        "gegenproben": gegenproben(alt, neu),
        "p10": {"regel": regel, "modellfehler": None, "fehlergewinn": None,
                "abstand_zur_toleranz": None,
                "status": pruefstatus(None, None, regel["mindestdifferenz"], regel["toleranz"])},
        "sperren": ["Keine datierte eigene Vorhersage für dieselben Zielgrößen.",
                    "Q16 war über E3 und E4 bekannt. Keine unabhängige Prüfung oder Kalibrierung.",
                    "P10 hat keine vorab festgelegten Grenzwerte.",
                    "Anträge, Bescheide, Nachzahlungen und Leistungswechsel sind nicht verknüpft."],
        "kausal": False, "freigabe": False,
    }


def pruefe(daten):
    def kanonisch(x):
        return json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False)
    fordere(kanonisch(daten) == kanonisch(bericht()), "Abweichung vom datierten Rückblick")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    daten = pruefe(bericht())
    if args.json:
        print(json.dumps(daten, ensure_ascii=False, indent=2, allow_nan=False))
    else:
        print("F2.1 · Deskriptive Fortschreibung. P10 gesperrt. Kein Kausalnachweis.")
        for stand, zeilen in daten["fortschreibung"].items():
            print(stand)
            for name, werte in zeilen.items():
                print(name, werte["betrag_relativ_prozent"], "% absoluter relativer Fehler")
        print("Bundestitel, Plan minus Ist in Tsd. Euro",
              daten["gegenproben"]["titel_2501_632_01_tsd_euro"]["plan"]["differenz"])


if __name__ == "__main__":
    main()
