"""Deskriptive Nachrechnung mit verschiedenen Gewichten und einem verzögerten Lohnpfad."""
import json
from statistics import mean

from .vergleich import ALTER, AUSGABE, PROFILE

FENSTER = {"2015": ("juni15", "juni16"), "2022": ("okt", "nov", "dez")}
REGELN = ("null", "B", "C", "andere_reform", "boden", "ohne_deckel", "anlauf", "lohnanlauf")


def bilanz(d):
    fehler, mittel, luecke = {}, {}, {}
    for jahr, namen in FENSTER.items():
        for name in namen:
            rows = [d["pfade"][jahr][p]["fenster"][name]["werte"] for p in PROFILE]
            ziel = d["ziel"][name]
            mittel[name], fehler[name] = {}, {}
            for key in REGELN:
                k = key
                if k == "andere_reform":
                    k = "nur15" if jahr == "2022" else "nur22"
                faktor = 1.
                if k == "lohnanlauf":
                    # Nachträgliche Diagnose. Nur die Wahrscheinlichkeit skaliert.
                    k = "C"
                    faktor = min(1., ALTER[name]/12)
                mittel[name][key] = {g: mean(v[k][g]*faktor for v in rows)
                                     for g in ("monat", "lohn", "zeit")}
                fehler[name][key] = mean(abs(v[k]["monat"]*faktor-ziel["monat"]) for v in rows)
            luecke[name] = ziel["lohn"]/mittel[name]["boden"]["lohn"]
    mae = {}
    for k in REGELN:
        einzeln = {j: mean(fehler[n][k] for n in namen) for j, namen in FENSTER.items()}
        mae[k] = dict(haupt=mean(fehler[n][k] for n in ("juni16", "okt")),
                      fenster_gleich=mean(row[k] for row in fehler.values()),
                      reformen_gleich=mean(einzeln.values()), einzeln=einzeln)
    return dict(mittel=mittel, fehler_monat=fehler, mae=mae, rechnerische_quote=luecke)


if __name__ == "__main__":
    daten = json.loads((AUSGABE/"Ergebnisse.json").read_bytes())
    (AUSGABE/"Bilanz.json").write_text(json.dumps(bilanz(daten), indent=2, allow_nan=False,
                                     ensure_ascii=False)+"\n", encoding="utf-8")
