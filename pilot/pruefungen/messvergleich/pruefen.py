"""Empirische Vergleichsprobe für P07. Die Eingaben sind Publikationstabellen."""
import argparse
import hashlib
import json
from pathlib import Path


HIER = Path(__file__).resolve().parent
WERTE = HIER / "werte.json"
BLAETTER = HIER.parents[2] / "forschung/p07/messblaetter.json"
ALTER = ("18–29", "30–44", "45–64", "65–79", "80+")
BILDUNG = ("bildung_niedrig", "bildung_mittel", "bildung_hoch")
GRUPPEN = ("gesamt",) + ALTER + BILDUNG
PHASEN = ("früh", "mittel", "spät", "alle")


def fordere(ok, grund):
    if not ok:
        raise ValueError(grund)


def lese(pfad, erwartet):
    daten = pfad.read_bytes()
    fordere(hashlib.sha256(daten).hexdigest() == erwartet, f"Quelle neu prüfen · {pfad.name}")
    return json.loads(daten)


def fokus(d):
    t = d["tabelle2"]
    gruppen = d["abbildung2"]
    quoten = {}
    fordere(set(t) == set(gruppen) | {"gesamt"}, "Staatsangehörigkeiten")
    for g, phasen in t.items():
        quoten[g] = []
        for j, zeile in enumerate(phasen):
            i, p, r, nc, o, uh, uo, ne, *soll = zeile
            fordere(all(type(x) is int and x >= 0 for x in zeile[:8]), "Statuscode")
            kontakt = i + p + r + o
            brutto = kontakt + nc + uh + uo
            fordere(brutto + ne == sum(phasen[0][:8]) and kontakt, "Brutto")
            if g == "gesamt":
                for k in range(8):
                    fordere(sum(t[x][j][k] for x in gruppen) == zeile[k], "Gruppensumme")
            # Exakte Rundung positiver Brüche auf ein Zehntel Prozent.
            ist = [((2000 * a + b) // (2 * b)) / 10 for a, b in (
                (i, brutto), (i, kontakt), (kontakt, brutto))]
            fordere(ist == soll, f"Quote · {g} · Phase {j + 1}")
            quoten[g].append(dict(zip(("RR1", "COOP1", "CON1"), ist)))

    sprachwahl = {}
    for g, (n, de, eher_de, eher_ue, ue) in gruppen.items():
        komplett = t[g][-1][0]
        fordere(0 < n <= komplett and min(de, eher_de, eher_ue, ue) >= 0
                and de + eher_de + eher_ue + ue <= 100, "Sprachnenner")
        sprachwahl[g] = {"n": n, "ohne_angabe_n": komplett - n,
                         "deutsch_prozent": round(de + eher_de, 1),
                         "übersetzung_prozent": round(eher_ue + ue, 1)}
    n_sprache = sum(x["n"] for x in sprachwahl.values())
    for merkmal, druck in (("deutsch_prozent", 54.7), ("übersetzung_prozent", 40.9)):
        anteil = sum(x["n"] * x[merkmal] for x in sprachwahl.values()) / n_sprache
        # Zwei gerundete Prozentwerte je Gruppe und ein gerundeter Gesamtwert.
        fordere(abs(anteil - druck) <= 0.150001, "Sprachanteile")

    a, _, c, e = (x[0] for x in t["gesamt"])
    basis = [a, c - a, e - c, e]
    fordere(basis == d["tabelle3"]["n"], "Differenzen der kumulierten Teilnahmen")
    merkmale = {}
    for merkmal, reihen in d["tabelle3"].items():
        if merkmal == "n":
            continue
        fordere(sum(x[0] for x in reihen[:3]) == reihen[3][0], "Gültige Antworten")
        anteil = sum(x[0] * x[1] for x in reihen[:3]) / reihen[3][0]
        fordere(abs(anteil - reihen[3][1]) <= 0.100001, "Gerundeter Gesamtanteil")
        merkmale[merkmal] = {"spät_minus_früh_pp": round(reihen[2][1] - reihen[0][1], 1)}
        for name, n0, (n, wert, lo, hi) in zip(PHASEN, basis, reihen):
            fordere(0 < n <= n0 and 0 <= lo <= wert <= hi <= 100, "Gültige/Intervall")
            merkmale[merkmal][name] = {
                "gültig_n": n, "fehlend_n": n0 - n, "fehlend_roh_prozent": round(100 * (n0-n) / n0, 3),
                "anteil_prozent": wert, "ki95_prozent": [lo, hi]}
    return {"quoten_prozent": quoten, "sprachwahl": sprachwahl, "ohne_sprache_n": e - n_sprache,
            "übersetzung_syrisch_minus_polnisch_pp": round(
                sprachwahl["syrisch"]["übersetzung_prozent"] -
                sprachwahl["polnisch"]["übersetzung_prozent"], 1), "teilnahme": merkmale}


def quellenvergleich(d):
    studien = d["phq8_befragungen"]
    text = d["text_s8_18bis29"]
    ergebnisse = {}
    for g in GRUPPEN:
        blatt = [studien[j][g][:3] for j in ("GEDA 2023", "Panel 2024 C")]
        varianten = {"blatt_esp2013": blatt, "annex10_gewichtet": d["annex10"][g]}
        if g == "18–29":
            fordere(text[0] == varianten["annex10_gewichtet"][0] and text[1] == blatt[1]
                    and text[0] != blatt[0] and text[1] != varianten["annex10_gewichtet"][1],
                    "Abweichung im Artikel erneut prüfen")
            varianten["text_s8"] = text
        ergebnisse[g] = {}
        for quelle, (vor, nach) in varianten.items():
            for wert, lo, hi in (vor, nach):
                fordere(0 <= lo <= wert <= hi <= 100, "Quellenintervall")
            ergebnisse[g][quelle] = {"2023_prozent_mit_ki95": vor, "2024_prozent_mit_ki95": nach,
                                      "differenz_pp": round(nach[0] - vor[0], 1)}
    return {"gruppen": ergebnisse, "zusammenführung": False, "ursache_der_abweichung": None}


def phq8(d):
    studien, modell = d["phq8_befragungen"], d["phq8"]
    ausfall = {}
    for studie, werte in studien.items():
        fordere(set(werte) == set(GRUPPEN), "Alters- und Bildungsgruppen")
        zeilen = {}
        for g, (wert, lo, hi, n, m, publiziert) in werte.items():
            fordere(type(n) is int and type(m) is int and n > 0 and m >= 0, "Fallzahl")
            fordere(0 <= lo <= wert <= hi <= 100 and 0 <= publiziert <= 100, "Prävalenz")
            zeilen[g] = {"gültig_n": n, "fehlend_n": m, "fehlend_bericht_prozent": publiziert,
                          "fehlend_roh_prozent": round(100 * m / (n + m), 3)}
        rest = {}
        for k, art in ((3, "gültig_n"), (4, "fehlend_n")):
            fordere(sum(werte[g][k] for g in ALTER) == werte["gesamt"][k], "Altersrand")
            rest[art] = werte["gesamt"][k] - sum(werte[g][k] for g in BILDUNG)
            fordere(rest[art] >= 0, "Bildungsrand")
        ausfall[studie] = {"gruppen": zeilen, "ohne_bildungsgruppe": rest,
                           "publiziert_80plus_minus_18bis29_pp": round(
                               werte["80+"][5] - werte["18–29"][5], 1)}

    for effekt, lo, hi in modell.values():
        fordere(-100 <= lo <= effekt <= hi <= 100, "Methodenintervall")
    vergleich = {}
    for g in GRUPPEN:
        start, ende = studien["GEDA 2023"][g], studien["Panel 2024 C"][g]
        diff = ende[0] - start[0]
        wert, lo, hi = modell[g]
        vergleich[g] = {"telefon_2023_prozent": start[0], "panel_2024_prozent": ende[0],
                        "differenz_pp": round(diff, 1), "methode_pp": wert, "methode_ki95_pp": [lo, hi],
                        "rechenrest_pp": round(diff - wert, 1),
                        "rest_bei_festen_prävalenzen_pp": [round(diff - hi, 1), round(diff - lo, 1)]}
    return {"ausfall": ausfall, "vergleich": vergleich, "quellenvergleich": quellenvergleich(d),
            "methodenabstand_frauen_minus_männer_18bis29_pp": round(
                modell["frauen_18–29"][0] - modell["männer_18–29"][0], 1),
            "interaktion_p_laut_rki": d["publizierte_interaktion_p"],
            "trend_ki95": None, "ursächlicher_moduseffekt": None}


def bericht():
    d = lese(WERTE, "ce033e0e5a1d34f9483498c8738190d28bb07554140c84e3edb61188f9336cf1")
    plan = lese(BLAETTER, "fc5882cfdf1c774c06e1eedbc215537e58d749ccec4a6e6790c655542892afd4")
    blatt = {b["id"]: b for b in plan["messblaetter"]}
    for code in ("E3", "S3"):
        b = blatt[code]
        fordere(b["vergleich"] == b["wirkung"] == "gesperrt" and b["mindestfallzahl"] is None,
                "Freigabe neu prüfen")
    return {"fassung": "P07-M1", "quellen": [d["fokus"], d["rki"], d["beitrag"]],
            "status": "Publikationsprüfung, keine Vergleichs- oder Wirkungsfreigabe",
            "fokus_2021_22": fokus(d), "rki_2025_nur_rückblick": phq8(d),
            "E3": "MEHM als analoge Prüfung, kein SOEP-Verlaufsnachweis",
            "S3": "PHQ-8 ab 18, Schwelle 10. PHQ-9 ausgeschlossen",
            "sprachwirkung": None, "mindestfallzahl": None, "freigabe": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    b = bericht()
    if args.json:
        print(json.dumps(b, indent=2, ensure_ascii=False))
    else:
        print(b["status"])
        print("GEDA Fokus · 72 Quoten, fünf Sprachprofile · ohne Sprachangabe",
              b["fokus_2021_22"]["ohne_sprache_n"])
        print("PHQ-8 · 45 Zellen · 18–29 Jahre, nur rückblickend",
              b["rki_2025_nur_rückblick"]["vergleich"]["18–29"])
        print("Abweichende Quellen · 18–29 Jahre, keine Zusammenführung",
              {k: v["differenz_pp"] for k, v in
               b["rki_2025_nur_rückblick"]["quellenvergleich"]["gruppen"]["18–29"].items()})
