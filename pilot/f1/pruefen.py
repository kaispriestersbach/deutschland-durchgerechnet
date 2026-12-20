"""F1.1 · Differenzen in erfundenen Verlaufsdaten. Kein Zugang für Echtdaten."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STAND = {
    "pilot/f1/plan.json": "cad5ecb5d0428a0f0df9d8a4cb555e51d15f621ee4f784d6a4611b669dbd7356",
    "pilot/f1/pruefwerte.json": "1b0777a4f560d5e6daff1f3135199161585a8382f22a5b9066d461cafe4d2b6c",
    "forschung/p04/lohn.md": "52b85ad3d2e9ae3b053f6eee52f4a9d7f2c8d9466dfd4e8bd79583c998007b16",
    "forschung/p05/lohn.json": "8e909e699fbf9195c6b842502968aaa47abedb60bf732b5b4373c9227ce0e4d6",
    "forschung/p10/matrix.json": "9b2eb53c5819dc4f7f2ed984430e3f0ab22c30489cbcad5dac6c78aea16cb08a",
}


def check(ok, grund):
    if not ok:
        raise ValueError(grund)


def lese(datei):
    daten = (ROOT / datei).read_bytes()
    check(sha256(daten).hexdigest() == STAND[datei], "Fassung prüfen · " + datei)
    if datei.endswith(".json"):
        return json.loads(daten)


def gruppe(satz, recht, band):
    check(recht in {"regel", "sonderpfad", "ausgenommen", "offen"}, "Anwendungsbereich")
    check(satz is None or type(satz) in (int, Fraction) and satz >= 0, "Stundenlohn prüfen")
    if recht != "regel":
        return recht
    if satz is None:
        return "offen"
    if satz < 850:
        return "betroffen"
    return "vergleich" if 850 * band[0] <= 100 * satz < 850 * band[1] else "ausserhalb"


def monat(satz, stunden, leben):
    check(type(leben) is int and 0 <= leben <= 10, "S1-Skala prüfen")
    if stunden is None and satz is None:
        return {"cent": None, "stunden": None, "leben": leben, "cent_pro_stunde": None}
    check(type(stunden) is int and stunden >= 0, "Bezahlte Stunden prüfen")
    if stunden == 0:
        check(satz is None, "Abgang hat keinen Stundensatz")
        cent = 0
    else:
        check(type(satz) is int and satz >= 0, "Fehlender oder falscher Stundensatz")
        cent = satz * stunden
    return {"cent": cent, "stunden": stunden, "leben": leben, "cent_pro_stunde": satz}


def vorlauf(plan, drift=False, sprung=False):
    """Zwölf Monate bis B. Ein Job je zuordenbarer Person."""
    vor = {}
    for monat_nr, datum in enumerate(plan["vorlauf"]):
        reihe = {}
        for person, (lohn, recht) in plan["kunstfaelle"].items():
            if recht != "regel":
                continue
            if drift and lohn < 850:
                lohn += monat_nr - 11
            if sprung and person == "S2" and monat_nr in (9, 10):
                lohn = 860
            reihe[person] = monat(lohn, 100, 6)
        vor[datum] = reihe
    return vor


def zuteilen(plan, vor, band="nah", monate=1, placebo=False):
    kalender = plan["vorlauf"]
    check(list(vor) == kalender and len(kalender) == len(set(kalender)) == 12
          and kalender[-1] == plan["b_kandidat"] and kalender[5] == plan["placebo"],
          "Vorfenster verletzt")
    check(type(monate) is int and monate in (1, 3) and (not placebo or monate == 1),
          "B, Dreimonatsmittel oder historischer Placeboanfang")
    muster = plan["kunstfaelle"]
    erwartet = {k for k, (_, r) in muster.items() if r == "regel"}
    check(all(set(row) == erwartet for row in vor.values()), "Unvollständige Vorwelle")
    result = {}
    for k, (satz, recht) in muster.items():
        if recht == "regel":
            daten = kalender[:1] if placebo else kalender[-monate:]
            werte = [vor[d][k]["cent_pro_stunde"] for d in daten]
            check(all(type(w) is int and w >= 0 for w in werte), "Ausgangssatz fehlt")
            satz = Fraction(sum(werte), len(werte))
        result[k] = gruppe(satz, recht, plan["vergleich_prozent_rechts_offen"][band])
    return result


def kontrast(arm, vorher, nachher, feld="cent", verbleib=False):
    """Schichten nach Ausgangsgebiet. Jede Person hat dasselbe Gewicht im Arm je Gebiet."""
    basis = {k for k, v in arm.items() if v in ("betroffen", "vergleich")}
    check(basis <= vorher.keys() and basis <= nachher.keys(), "Person fehlt ohne Ausfallcode")
    if verbleib:
        basis = {k for k in basis if nachher[k]["stunden"] not in (0, None)}
    n = sum(arm[k] == "betroffen" for k in basis)
    if not n:
        return None
    diff = Fraction()
    for ort in sorted({k[0] for k in basis if arm[k] == "betroffen"}):
        for gruppe_id, faktor in (("betroffen", 1), ("vergleich", -1)):
            keys = sorted(k for k in basis if k[0] == ort and arm[k] == gruppe_id)
            if not keys or any(None in (vorher[k][feld], nachher[k][feld]) for k in keys):
                return None
            if gruppe_id == "betroffen":
                gewicht = Fraction(len(keys), n)
            diff += faktor * gewicht * sum(nachher[k][feld] - vorher[k][feld] for k in keys) / len(keys)
    return float(diff)


def trend(plan, vor):
    monate = plan["vorlauf"]
    b = zuteilen(plan, vor)
    placebo = zuteilen(plan, vor, placebo=True)
    start = vor[monate[0]]
    return {"monate": {feld: {d: kontrast(b, start, vor[d], feld) for d in monate}
                        for feld in start["N1"]},
            "placebo": {feld: kontrast(placebo, start, vor[plan["placebo"]], feld)
                        for feld in start["N1"]}}


def pruefen():
    plan = lese("pilot/f1/plan.json")
    lese("forschung/p04/lohn.md")
    p10 = lese("forschung/p10/matrix.json")
    tests = {r["id"]: r for r in p10["tests"]}
    for key in ("PLACEBO", "TREND", "SELEKTION", "AUSSTRAHLUNG"):
        check(tests[key]["freigabe"] is False and tests[key]["toleranz"] is None,
              "P10 neu beurteilen")
    # Keine Zielwerte, Studienergebnisse oder Informationen über Abgänge in der Zuteilung.
    vor = vorlauf(plan)
    basis = vor[plan["b_kandidat"]]
    arme = {k: zuteilen(plan, vor, k) for k in plan["vergleich_prozent_rechts_offen"]}
    arm = arme["nah"]
    sprung = vorlauf(plan, sprung=True)
    einzeln, mittel = zuteilen(plan, sprung), zuteilen(plan, sprung, monate=3)
    trends = {"stabil": trend(plan, vor), "drift": trend(plan, vorlauf(plan, drift=True))}
    probe = lese("pilot/f1/pruefwerte.json")
    check(probe["kunstziel"] == plan["ziel"] and set(probe["kunstverlauf"]) == set(basis),
          "Zielmonat oder Personenbestand geändert")
    ziel = {k: monat(*werte) for k, werte in probe["kunstverlauf"].items()}
    spill = dict(ziel)
    for k in ("N3", "S3"):
        spill[k] = monat(ziel[k]["cent_pro_stunde"] + 20, 100, 6)
    fehlt = {**ziel, "N2": monat(None, None, 4)}
    ohne_abgang = {**ziel, "N2": monat(850, 100, 6)}
    l1 = kontrast(arm, basis, ziel)
    ausfall = {str(c): kontrast(arm, basis, {**fehlt, "N2": {**fehlt["N2"], "cent": c}})
               for c in (0, 83750, 85000)}
    kunst = {
        "zuordnung": arm, "anzahl": dict(Counter(arm.values())), "vortrends": trends,
        "l1_cent": l1, "stunden": kontrast(arm, basis, ziel, "stunden"),
        "s1_punkte": kontrast(arm, basis, ziel, "leben"),
        "druck": None, "arbeitszufriedenheit": None, "lohnzufriedenheit": None,
        "abgaenge": [k for k in ziel if ziel[k]["stunden"] == 0],
        "nur_verbleibende": {f: kontrast(arm, basis, ziel, f, True) for f in basis["N1"]},
        "alternativ_kein_abgang_cent": kontrast(arm, basis, ohne_abgang),
        "fehlender_verlauf_cent": kontrast(arm, basis, fehlt),
        "ausfallannahme_cent": ausfall,
        "abweichung_gegenwelt_bis_null_cent": l1,
        "band_cent": {k: {"basis": kontrast(a, basis, ziel),
                           "mit_ausstrahlung": kontrast(a, basis, spill)} for k, a in arme.items()},
        "lohnsprung_cent": {"einzelmonat": kontrast(einzeln, basis, ziel),
                            "drei_monate": kontrast(mittel, basis, ziel),
                            "wechsel": [p for p in mittel if mittel[p] != einzeln[p]]}
    }
    check(l1 == -20937.5 and ausfall["83750"] == 0 and trends["drift"]["placebo"]["cent"] == 500
          and kunst["fehlender_verlauf_cent"] is None, "Handrechnung verletzt")
    p05 = {r["id"]: r for r in lese("forschung/p05/lohn.json")}
    for k, karte in probe["studien"].items():
        check(karte["quelle"] in p05[k]["links"] and p05[k]["parameter"] is None
              and karte["parameter"] is None, "Studienstand prüfen")
    # Sensitivitäten innerhalb derselben Studie. Keine gemeinsame Effektskala.
    q25 = probe["studien"]["Q25"]["wert_und_standardfehler"]
    q26 = probe["studien"]["Q26"]["wert_und_standardfehler"]
    kontraste = {
        "Q25_mit_abgaengen_minus_hauptmodell_sd": round(
            q25["Tab. 5 Sp. 1 Leben einschließlich Abgängen"][0] - q25["Tab. 2 Leben"][0], 3),
        "Q26_fern_minus_hauptmodell_lohn_punkte": round(
            q26["Tab. 6 A Lohn"][0] - q26["Tab. 2 Sp. 2 Lohn"][0], 3),
        "Q26_fern_minus_hauptmodell_arbeit_punkte": round(
            q26["Tab. 6 A Arbeit"][0] - q26["Tab. 2 Sp. 4 Arbeit"][0], 3)
    }
    tabelle = probe["studien"]["Q25"]["tab_A2_mittelwerte_betroffen_vergleich_2014_dann_2015"]
    roh = {k: round((c - a) - (d - b), 3) for k, (a, b, c, d) in tabelle.items()}
    return {**plan, "kunstpanel": kunst, "studien": probe["studien"], "Q25_roh": roh,
            "literatur_sensitivitaet": kontraste}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        ergebnis = pruefen()
        if args.json:
            print(json.dumps(ergebnis, ensure_ascii=False, indent=2, allow_nan=False))
        else:
            print("F1.1 · Kunstpanel geprüft. Historische Wirkung und Übertragung gesperrt.")
    except (OSError, KeyError, ValueError) as exc:
        parser.error(str(exc))
