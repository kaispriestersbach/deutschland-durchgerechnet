"""F1 · Rechenproben an veröffentlichten, aggregierten Ergebnissen zur Einführung 2015."""
import argparse
from datetime import date
from decimal import Decimal, ROUND_HALF_UP, localcontext
from hashlib import sha256
import json
from pathlib import Path
import re


ORDNER = Path(__file__).resolve().parent
TABELLEN = "e7793f5fe4cca8e318f3feccd6d31bd9a1cf5163d8fea56931d72b0b9a71f6a9"
F1 = "cad5ecb5d0428a0f0df9d8a4cb555e51d15f621ee4f784d6a4611b669dbd7356"


def fordere(ok, grund):
    if not ok:
        raise ValueError("Lohn 2015 · " + grund)


def lade(pfad, kennung):
    fordere(pfad.resolve() == pfad, "Umleitung")
    roh = pfad.read_bytes()
    fordere(sha256(roh).hexdigest() == kennung, "Quellstand geändert")
    return json.loads(roh)


def werte(text, stellen):
    fordere(type(text) is str, "Fehlende Zeile")
    z = text.split()
    fordere(len(z) == len(stellen) and all(
        re.fullmatch(r"-?[0-9]+\.[0-9]{%d}" % n, x) for x, n in zip(z, stellen)),
        "Spalten oder Dezimalstellen")
    return [Decimal(x) for x in z]


def kontraste(text):
    u, m, o, uo, mo, se1, se2 = werte(text, [3]*5 + [4]*2)
    fordere(se1 > 0 and se2 > 0, "Ungültiger Standardfehler")
    # Gemeinsamer ungerundeter Wert für Spalte (3) muss beide Kontraste erlauben.
    h = Decimal("0.0005")
    links = max(o - h, u - uo - 2*h, m - mo - 2*h)
    rechts = min(o + h, u - uo + 2*h, m - mo + 2*h)
    fordere(links < rechts, "Abstände mit Rundung allein nicht vereinbar")
    return {"unten_oben": str(uo), "mitte_oben": str(mo),
            "se_unten_oben": str(se1), "se_mitte_oben": str(se2),
            "rest_spalte_4": str((u-o)-uo), "rest_spalte_5": str((m-o)-mo),
            "unten_mitte_aus_1_2": str(u-m), "unten_mitte_aus_4_5": str(uo-mo),
            "se_unten_mitte": None}


def dustmann(d, plan):
    ergebnis = {}
    for panel, t in d["panels"].items():
        v, p = (kontraste(t[k]) for k in ("vergleich", "placebo"))
        differenz = Decimal(v["unten_oben"]) - Decimal(p["unten_oben"])
        ergebnis[panel] = {"ziel": t["ziel"], "vergleich": v, "placebo": p,
                           "vergleich_minus_placebo_unten_oben": str(differenz),
                           "se_differenz": None}
    # Intervallgrenzen der Projektgruppen gegen den Spaltenkopf der Studie prüfen.
    mittel = d["ausgangslohn_cent_rechts_offen"][1]
    gruppen = {}
    for k, band in plan["vergleich_prozent_rechts_offen"].items():
        grenzen = [x*plan["grenze_cent"] for x in band]
        a, b = [Decimal(x)/100 for x in grenzen]
        gruppen[k] = {"grenzen_cent": [str(a), str(b)], "im_mittleren_band": mittel[0] <= a < b <= mittel[1]}
    c = ergebnis["C"]
    abgang = {z: str(-100*Decimal(c[z]["unten_oben"])) for z in ("vergleich", "placebo")}
    return {"panels": ergebnis, "f1_baender": gruppen,
            "nicht_beschaeftigt_am_folgestichtag_kontrast_prozentpunkte": abgang,
            "abgangsquote": None, "lohnausstrahlung_identifiziert": False}


def logwerte(text):
    z = werte(text, [3]*6)
    ergebnis = {}
    for i, periode in enumerate(("2015", "2016_2018", "placebo_2014")):
        beta, p = z[2*i:2*i+2]
        fordere(0 <= p <= 1, "Ungültiger p-Wert")
        with localcontext() as kontext:
            kontext.prec = 32
            umrechnung = ((beta.exp()-1)*100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        ergebnis[periode] = {"koeffizient": str(beta), "p_gedruckt": str(p),
                             "exp_minus_eins_prozent": str(umrechnung)}
    return ergebnis


def caliendo(d):
    n = d["anzahl"]
    fordere(len(n) == 6 and all(type(x) is int and x > 0 for x in n)
            and sum(n) == d["gesamt"], "Beobachtungszahlen")
    ergebnis = {"beobachtungen_gesamt": sum(n), "beobachtungen_2015_minus_2014": n[2]-n[1],
                "regionen": d["regionen"], "austritte": None}
    for gruppe in ("Q1", "Q4"):
        zeilen = {k: logwerte(wertezeile) for k, wertezeile in d[gruppe].items()}
        luecke = {}
        for zeit in zeilen["stundenlohn"]:
            lohn, monat, stunden = [Decimal(zeilen[k][zeit]["koeffizient"])
                                   for k in ("stundenlohn", "monatsbrutto", "tatsaechliche_stunden")]
            luecke[zeit] = str(monat - (lohn + stunden))
        ergebnis[gruppe] = {"ziele": zeilen, "monat_minus_stundenlohn_und_stunden": luecke}
    return ergebnis


def bericht():
    plan = lade(ORDNER.parents[1] / "f1/plan.json", F1)
    d = lade(ORDNER / "tabellen.json", TABELLEN)
    fordere(plan["fassung"] == "F1.1" and plan["freigabe"] is False
            and plan["mikrodatenfassung"] is plan["empirisch"] is None, "F1 neu abgrenzen")
    quellen = {}
    for k in ("dustmann", "caliendo"):
        quelle = d[k]
        fordere(date.fromisoformat(plan["rechtsschluss"]) < date.fromisoformat(quelle["online"])
                <= date.fromisoformat(d["stand"]), "Zeitgrenze")
        quellen[k] = {f: quelle[f] for f in ("titel", "doi", "online", "url", "stelle")}
    return {"fassung": d["fassung"], "stand": d["stand"], "quellen": quellen,
            "sha256": {"plan": F1, "tabellen": TABELLEN},
            "f1": {k: plan[k] for k in ("b_kandidat", "signal_spaetestens", "placebo",
                                         "rechtsschluss", "t", "ziel")},
            "dustmann": dustmann(d["dustmann"], plan), "caliendo": caliendo(d["caliendo"]),
            "grenzen": ["Spätere Publikationen, kein historischer Informationsstand.",
                        "Vergleichsgruppen und Placebos weichen von F1 ab.",
                        "Beschäftigungsstatus ist kein beobachteter Monatsverdienst aller Ausgangsfälle.",
                        "Unbekannte Kovarianzen. Keine eigene Inferenz oder Übertragung auf 2022."],
            "nur_entwicklung": True, "historischer_input": False, "eigene_schaetzung": None,
            "empirisch": None, "freigabe": False, "transfer_2022": None}


def pruefe(daten):
    def kanonisch(x):
        return json.dumps(x, sort_keys=True, allow_nan=False)
    fordere(kanonisch(daten) == kanonisch(bericht()), "Geänderter Prüfbericht")
    return daten


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = pruefe(bericht())
    if args.json:
        print(json.dumps(d, ensure_ascii=False, indent=2, allow_nan=False))
    else:
        print("F1 · Publizierte Kontraste 2015. Keine eigene Schätzung.")
        for panel, z in d["dustmann"]["panels"].items():
            print(panel, z["ziel"], "unten minus oben", z["vergleich"]["unten_oben"],
                  "Placebo", z["placebo"]["unten_oben"])
        print("SOEP · Jahresbeobachtungen zusammen", d["caliendo"]["beobachtungen_gesamt"])


if __name__ == "__main__":
    main()
