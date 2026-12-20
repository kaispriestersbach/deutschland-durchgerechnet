"""F3 · Nachrechnung gedruckter Tabellen. Keine Wirkung für Modellfamilien."""
import argparse
from decimal import Decimal as D
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from statistics import NormalDist
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot import q27
from pilot.b1.pruefen import pruefe as b1
from pilot.e2.pruefen import lade as plan
from pilot.e4 import pruefen as e4

STAND = {
    "pilot/f3/werte.json": "e19a16fe4477a0c771441ab02731582ada347a1028c38e55702f52baf889d60e",
    "forschung/p06/register.json": "56c7c11e4be489fe67b9dfdc7295c0099d786b442086a6efc5f7dd3c80e36ce5",
    "forschung/p05/betreuung.json": "3f080a5cd1d7636836bf20a31d9d649d2d8c698167854e8bfd05c15a41ec83d7",
}


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"F3 · {grund}")


def lade(name):
    fordere(name in STAND, "Nur festgelegte Literatur und Prüfunterlagen")
    pfad = ROOT / name
    fordere(pfad.resolve() == pfad, "Dateiumleitung")
    roh = pfad.read_bytes()
    fordere(sha256(roh).hexdigest() == STAND[name], f"Neue Fassung gegenlesen · {name}")
    return json.loads(roh)


def kontrast(mutter, vater, rho):
    """Sensitivität, kein geschätzter Elternunterschied bei gleicher Betroffenheit."""
    fordere(-1 <= rho <= 1, "Korrelation außerhalb des Wertebereichs")
    m, sm = map(D, mutter)
    v, sv = map(D, vater)
    fordere(sm > 0 and sv > 0, "Positive Standardfehler erforderlich")
    se = (sm**2 + sv**2 - 2 * D(str(rho)) * sm * sv).sqrt()
    halb = D(str(NormalDist().inv_cdf(0.975))) * se
    return {"angenommenes_rho": rho, "differenz": float(m-v), "se": round(float(se), 6),
            "rechenband": [round(float(m-v-halb), 4), round(float(m-v+halb), 4)]}


def tabelle27(d):
    gruppen = d["tabellen_3_4"]
    alt = q27.bericht()
    ergebnis, unterschied = {}, {}
    for typ in ("ohne", "mit"):
        ergebnis[typ] = {}
        for eltern, zeilen in gruppen.items():
            anteil, zugang, lokal = zeilen[typ]
            if typ == "ohne":
                fordere(zeilen[typ] == [list(p) for p in q27.TABELLEN[eltern][1:]],
                        "Abweichung zur ursprünglichen Q27-Probe")
            probe = q27.pruefe_quotient(zugang[0], anteil[0], lokal[0])
            fordere(probe and probe["vereinbar"], "Rundung erklärt den Quotienten nicht")
            ergebnis[typ][eltern] = {
                "quotient": round(float(D(zugang[0]) / D(anteil[0])), 6),
                "rundung": probe,
                "teilnahmesprung_95_prozentpunkte": q27.unsicherheit([100*D(s) for s in anteil]),
                "berechtigung_95_punkte": q27.unsicherheit(zugang),
                "teilnahme_lokal_95_punkte": q27.unsicherheit(lokal)}
            if typ == "ohne":
                fordere(probe == alt[eltern]["quotient"] and
                        all(ergebnis[typ][eltern][k] == alt[eltern][k] for k in
                            ("berechtigung_95_punkte", "teilnahme_lokal_95_punkte")), "Q27-Gegenprobe")
        unterschied[typ] = {
            k: [kontrast(gruppen["Mütter"][typ][i], gruppen["Väter"][typ][i], rho)
                for rho in (-1, 0, 0.5, 1)]
            for k, i in [("berechtigung", 1), ("teilnahme_lokal", 2)]}
    beta, se = gruppen["Mütter"]["ohne"][0]
    f = [(x/y)**2 for x, y in product(q27.rundung(beta), q27.rundung(se))]
    return {"literatur": d, "tabellenprobe": ergebnis, "sensitivitaet_eltern": unterschied,
            "teilnahmesprung_95_prozentpunkte": {
                k: q27.unsicherheit([100*D(x) for x in p])
                for k, p in d["tabelle_2_spalten_3_bis_6"].items()},
            "diagnose": {"wald_einzelrestriktion": round(float((D(beta)/D(se))**2), 3),
                         "rundungsbereich": [round(float(x), 3) for x in (min(f), max(f))],
                         "f_text_im_bereich": min(f) <= D(d["f_im_text"]) <= max(f),
                         "hypothese_des_berichteten_f": None},
            "parameter": None}


def tabelle38(d):
    differenzen = {}
    for k, zeile in d["strukturqualitaet"].items():
        differenzen[k] = {}
        for art in ("abb_3_z", "text_z"):
            werte = zeile[art]
            differenzen[k][art] = None if werte is None else [
                float(D(x) - D(werte[0])) for x in werte[1:]]
    return {"literatur": d, "differenzen_z_gegen_keine": differenzen,
            "cohens_d_nachgerechnet": None, "standardfehler": None,
            "historisch_zulaessig": False, "parameter": None}


def tabelle39(d):
    faktor = D(d["anstieg_prozentpunkte_fussnote_20"])
    ergebnisse = {}
    for k, zeile in d["gruppen"].items():
        ergebnisse[k] = {}
        for tab in ("tab_6", "tab_7a"):
            ausgabe = {}
            for ziel, paar in zip(d["ziele"], zeile[tab]):
                b, se = [D(x) * faktor for x in paar]
                ausgabe[ziel] = {"aenderung": float(b), "se": float(se),
                                "intervall_95": q27.unsicherheit([b, se])}
            ergebnisse[k][tab] = ausgabe
    return {"literatur": d, "prozentpunkte": ergebnisse, "parameter": None}


def transfer():
    eltern = {"Mutter": "Keine gleich abgegrenzte Gruppe mit dokumentierten Wunschzeiten.",
              "Vater": "Zusammenlebender Partner in Q27. Unsicherheit und andere Auswahl.",
              "andere Bezugsperson": "Kein getrennt berichteter Elternschätzer."}
    luecken = {"vorhanden": "Versorgungsquote des Kreises ersetzt keinen individuellen Bedarf.",
               "keine": "Kein ausgewiesener Vergleich für Familien mit vollständiger Abdeckung.",
               "unbekannt": "Bedarf oder passende Zeiten fehlen. Gruppenzuordnung offen."}
    eingriffe = {"Zugang": "Historische Stichtage und heutige Vergabe sind nicht gleichgesetzt.",
                 "Zeitfenster": "Teilnahme kann bei längerer Öffnung unverändert bleiben.",
                 "Ausfall": "Eine berichtete Schließung ist keine exogene Zuweisung.",
                 "Ganztagsanteil": "Kommunales Angebot und kindliche Befunde erklären S1 nicht."}
    return [{"elternteil": e, "vorherige_luecke": l, "eingriff": i,
             "gruende": [eltern[e], luecken[l], eingriffe[i]], "vergleichsgruppe_belegt": False,
             "parameter": None, "freigabe": False}
            for e, l, i in product(eltern, luecken, eingriffe)]


def abgrenzung():
    sperren = e4.pruefe(e4.bericht())
    fordere(sperren.get("hochrechnung") is sperren.get("verknuepfung") is False, "E4 prüfen")
    p06 = lade("forschung/p06/register.json")
    pfade = {x["id"]: x for x in p06["faelle"]["K1"]["pfade"]}
    fordere(p06["historischer_stichtag"] == "2025-02-22" and pfade["K20"]["nach"] == "S1"
            and all(pfade[k]["parameter"] is None for k in ("K18", "K19", "K20")), "P06 prüfen")
    tests = {t["id"]: t for t in plan("forschung/p10/matrix.json")["tests"]}
    for k in ("TRANSFER", "KITA", "SELEKTION", "PLACEBO"):
        fordere(tests[k]["freigabe"] is False and tests[k]["toleranz"] is None, "P10 prüfen")
    k1 = b1()["K1"]
    return {"stichtag": p06["historischer_stichtag"], "k20": pfade["K20"]["sperrgrund"],
            "b1_montag": k1["montag"], "b1_luecke_minuten": {z["id"]: z["luecke"]
                                                             for z in k1["varianten"]},
            "anteil_ausserhalb_gemeinsamer_unterstuetzung": None,
            "transfer_toleranz": tests["TRANSFER"]["toleranz"], "effekt_je_stunde": None,
            "hochrechnung": False, "verknuepfung": False}


def bericht(zweck="Literaturprobe"):
    fordere(zweck == "Literaturprobe", "Keine historische Simulation oder Wirkungsübernahme")
    q = lade("pilot/f3/werte.json")
    karten = {x["id"]: x for x in lade("forschung/p05/betreuung.json")}
    for key in ("q27", "q38", "q39"):
        karte = karten[key.upper()]
        fordere(q[key]["quelle"].split("#")[0] in karte["links"] and karte["parameter"] is None,
                "Quellenfassung und Sperre prüfen")
    return {"fassung": q["fassung"], "sha256": STAND.copy(), "abgrenzung": abgrenzung(),
            "q27": tabelle27(q["q27"]), "q38": tabelle38(q["q38"]), "q39": tabelle39(q["q39"]),
            "transfer": transfer(), "mikrodaten_repliziert": False,
            "unabhaengige_pruefung": False, "freigabe": False}


def pruefe(daten):
    fordere(json.dumps(daten, sort_keys=True, allow_nan=False)
            == json.dumps(bericht(), sort_keys=True, allow_nan=False),
            "Abweichung zur Neuberechnung oder fremdes Ausgabefeld")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False))
    else:
        for spec, gruppe in d["q27"]["tabellenprobe"].items():
            for e, g in gruppe.items():
                print("Q27", e, spec, "Zusatzkontrollen, Quotient", g["quotient"])
        print("Q27 · Teststatistik offen. Q38 · Grafik und Text weichen ab.")
        print("Q39 · Gesamt, sozial-emotionale Reife in Prozentpunkten")
        for t, g in d["q39"]["prozentpunkte"]["gesamt"].items():
            print(t, g["sozial-emotionale Reife"]["aenderung"])
        print(len(d["transfer"]), "Übertragungen gesperrt. Keine Replikation mit Individualdaten.")


if __name__ == "__main__":
    main()
