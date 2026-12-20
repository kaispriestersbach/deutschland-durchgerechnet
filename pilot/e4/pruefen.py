"""E4 · Technische Verteilungsprobe ohne Mikrodaten oder nationale Schätzung."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))

from pilot.e1 import pruefen as e1
from pilot.e2 import pruefen as e2
from pilot.e2.struktur import kontrollweg, quantile
from pilot.e3.pruefen import vergleichswerte


STAND = {
    "faelle.json": "7b08693143344d8bd400f29b369abcbb56f858c0cb91f2d724e7e0a3463ce9f4",
    "plan.json": "031b78952cbf34abd013dca847284354b328f7b371cf64f9e457eb1810ec975d",
}


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"E4 · {grund}")


def lade(name):
    fordere(name in STAND, "Nur feste Kunstfälle und Prüfplan zulässig")
    pfad = ROOT / "pilot/e4" / name
    fordere(pfad.resolve() == pfad, "Keine Umleitung des Eingangs")
    roh = pfad.read_bytes()
    fordere(sha256(roh).hexdigest() == STAND[name], f"Neue Fassung zuerst prüfen · {name}")
    return json.loads(roh)


def entscheidung(gruende, abweichung):
    return {"freigabe": "gesperrt" if gruende else "nur synthetisches Fallbeispiel",
            "sperrgruende": gruende, "abweichung": abweichung, "hochrechnung": False,
            "stichprobenunsicherheit": None, "externe_pruefung": None}


def e2_gruppen():
    weg = e2.fuer_e4()
    kontrolle = e2.pruefe(e2.bericht())
    plan = kontrolle["plan"]
    fordere(weg["plan"] == plan and weg["hochrechnung"] is weg["verknuepfung"] is False
            and weg["gruppen"].keys() == kontrolle["gruppen"].keys(), "E2-Übergabe prüfen")
    gruppen = {}
    for k, g in weg["gruppen"].items():
        test = kontrolle["gruppen"][k]
        gruende = test["sperrgruende"]
        fordere(g["sperrgruende"] == gruende and (g["werte"] is None) == bool(gruende),
                f"{k} · E2-Sperre verletzt")
        q = fehler = None
        if not gruende:
            paare = [(x["basis_cent"], x["gewicht"]) for x in g["werte"]]
            q = kontrollweg(paare, plan["quantile_prozent"])
            soll = test["quantile"]["vollstaendig"]
            fordere(q == soll["ist_cent"], f"{k} · E2-Quantile")
            fehler = {"quantile_absolut_cent": soll["absoluter_fehler_cent"],
                      "anteil_basispunkte": test["abweichung_basispunkte"]}
        gruppen[k] = {**entscheidung(gruende, fehler), "quantile_cent": q,
                      "einheit": plan["einheit"], "quantile_prozent": plan["quantile_prozent"],
                      "aenderung": None, "armutsgefaehrdung": None}
    return gruppen


def skala_zehntel(alter):
    fordere(alter and all(type(a) is int and a >= 0 for a in alter) and alter[0] >= 18,
            "Erste Person muss volljährig sein")
    return 10 + sum(5 if a >= 14 else 3 for a in alter[1:])


def cent(x):
    fordere(x.denominator == 1, "Testplan enthält nur centgenaue Ergebnisse")
    return int(x)


def person(fall, preise):
    alter = fall["alter_basis"]
    alt, neu = preise
    fordere(all(type(x) is int and x > 0 for x in (alt, neu, fall["gewicht"])), "Preis oder Gewicht")
    basis = Fraction(10 * fall["basis_cent"], skala_zehntel(alter))
    folge = Fraction(10 * fall["folge_cent"], skala_zehntel([a + 1 for a in alter]))
    return {"fall": fall["fall"], "personenmasse": len(alter) * fall["gewicht"],
            "basis_cent": cent(basis), "folge_cent": cent(folge),
            "aenderung_real_cent": cent(folge * alt / neu - basis)}


def pruefe_groesse(zeilen, grenzen):
    w = [z["personenmasse"] for z in zeilen]
    fordere(len(w) >= grenzen["minimum_haushalte"] and len({z["fall"] for z in zeilen}) == len(w),
            "Zu wenige verschiedene Haushalte")
    n_eff = Fraction(sum(w)**2, sum(x*x for x in w))
    fordere(n_eff >= grenzen["minimum_n_eff"] and
            100 * max(w) <= grenzen["maximum_anteil_gewicht_prozent"] * sum(w),
            "Konzentrierte Gewichte")
    return {"haushalte": len(w), "n_eff": float(n_eff)}


def verteilung(zeilen, feld, plan):
    paare = [(z[feld], z["personenmasse"]) for z in zeilen]
    q = quantile(paare, plan["quantile_prozent"])
    fordere(kontrollweg(paare, plan["quantile_prozent"]) == q, "Rangprobe")
    return q


def gruppe(zeilen, plan, soll):
    groesse = pruefe_groesse(zeilen, plan["testgrenzen"])

    def anzahl(pruefung):
        return sum(z["personenmasse"] for z in zeilen if pruefung(z))

    ist = {feld: verteilung(zeilen, feld, plan)
           for feld in ("basis_cent", "folge_cent", "aenderung_real_cent")}
    ist.update(personenmasse=anzahl(lambda z: True),
               gewinn=anzahl(lambda z: z["aenderung_real_cent"] > 0),
               gleich=anzahl(lambda z: z["aenderung_real_cent"] == 0),
               verlust=anzahl(lambda z: z["aenderung_real_cent"] < 0),
               armutsgefaehrdet={k: anzahl(lambda z: z["unter_schwelle"][k])
                                 for k in ("basis", "beweglich", "fest")})
    fordere(plan["testgrenzen"]["abweichung"] == 0 and ist == soll, "Abweichung vom Handbeispiel")
    return {**entscheidung([], 0), **groesse, "ist": ist, "soll": soll,
            "quoten": {k: [n, ist["personenmasse"]] for k, n in ist["armutsgefaehrdet"].items()}}


def modell(plan):
    zeilen = [person(f, plan["preisindex_annahme"]) for f in lade("faelle.json")]
    pruefe_groesse(zeilen, plan["testgrenzen"])
    median = verteilung(zeilen, "basis_cent", plan)[1]
    median_neu = verteilung(zeilen, "folge_cent", plan)[1]
    anteil = Fraction(plan["schwelle_prozent"], 100)
    alt, neu = plan["preisindex_annahme"]
    grenzen = {"basis": cent(median * anteil), "beweglich": cent(median_neu * anteil),
               "fest": cent(median * anteil * neu / alt)}
    fordere(grenzen == plan["schwellen_soll_cent"], "Armutsgrenzen")
    for z in zeilen:
        z["ausgangsgruppe"] = "unter" if z["basis_cent"] < median else "ab"
        z["unter_schwelle"] = {
            k: z["basis_cent" if k == "basis" else "folge_cent"] < wert
            for k, wert in grenzen.items()}
    gruppen = {k: gruppe([z for z in zeilen if k == "alle" or z["ausgangsgruppe"] == k], plan, soll)
               for k, soll in plan["soll"].items()}
    return {"schwellen_cent": grenzen, "gruppen": gruppen, "faelle": zeilen,
            "einheit": "Äquivalenzeinkommen in Cent pro Person und Jahr, Änderung zu Basispreisen"}


def referenzen():
    wg = vergleichswerte()  # E3 liefert hier ausschließlich veröffentlichte Kennzahlen.
    silc, = [r for r in e1.bericht()["ersatz"]["wege"]["Referenz"]
             if r["schluessel"] == "S6-SILC/armutsgefaehrdung"]
    fordere(wg["ausgaben_2023_millionen_euro"] == "4317.1" and silc["wert"] == 14.3,
            "Referenzfassung prüfen")
    return {"freigabe": "nur externer Messwert", "zur_validierung": False,
            "wohngeld": wg, "armutsgefaehrdung": silc}


def bericht(zweck="Kunstfälle und Referenzen"):
    fordere(zweck == "Kunstfälle und Referenzen", "Keine Hochrechnung oder Verknüpfung")
    plan = lade("plan.json")
    tests = e2.lade("forschung/p10/matrix.json")["tests"]
    p10 = {t["id"]: t["toleranz"] for t in tests if t["id"] in {"WOHNEN", "STRUKTUR"}
           and t["freigabe"] is False and t["mindestdifferenz"] is None}
    fordere(p10 == {"WOHNEN": None, "STRUKTUR": None}, "Empirischen Prüfplan neu bewerten")
    sperren = ["Kein Datenzugang", "Keine unabhängige Prüfung", "Keine empirische Toleranz"]
    return {"plan": plan, "sha256": STAND.copy(), "hochrechnung": False, "verknuepfung": False,
            "e2": e2_gruppen(), "modell": modell(plan), "referenzen": referenzen(),
            "p10_toleranzen": p10,
            "empirisch": {k: entscheidung(sperren, None)
                          for k in ("empfaenger", "ausgaben", "verteilung", "armutsgefaehrdung",
                                    "gewinne_verluste", "wohnkosten_nach_e2_gruppe")}}


def pruefe(daten):
    fordere(json.dumps(daten, sort_keys=True, allow_nan=False)
            == json.dumps(bericht(), sort_keys=True, allow_nan=False),
            "Abweichung bei Wiederholung oder fremdes Ausgabefeld")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    else:
        for k, g in d["e2"].items():
            print(k, g["freigabe"], ", ".join(g["sperrgruende"]))
        print("Armutsgefährdung in der getrennten Kunstpopulation, Zähler und Nenner")
        for k, g in d["modell"]["gruppen"].items():
            print(k, g["quoten"])
        print("Keine Hochrechnung. Öffentliche Referenzen nur zum Nachschlagen.")


if __name__ == "__main__":
    main()
