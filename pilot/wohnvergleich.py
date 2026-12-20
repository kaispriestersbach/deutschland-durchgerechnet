"""Deskriptiver Vergleich von Jahresendbeständen, ohne Schätzung eines Reformeffekts."""
from hashlib import sha256
import argparse
import json
from pathlib import Path
from statistics import median

ORDNER = Path(__file__).with_name("wohnvergleich")


STAND = {
    2021: "46865781753d4355744ead3890aad0a621277b2d75e576df4c6ad39097337810",
    2022: "a23e1db04fe64accbcb45a387078adb8ccacc34eafdb59c0c999cfac4f8a601d",
    2023: "a02d6fbba09acb0afb54f291457a206344b896031a298edfe7f4dbc389035367",
}


def lade(jahr):
    if jahr not in STAND:
        raise ValueError("Unbekannter Zeitstand")
    daten = (ORDNER / f"{jahr}.json").read_bytes()
    if sha256(daten).hexdigest() != STAND[jahr]:
        raise ValueError("Daten geändert. Veröffentlichungsstand und Tabellen neu prüfen.")
    d = json.loads(daten)
    werte = d["jahresende"]
    if d["jahr"] != jahr or len(werte) != 17 or any(type(w) is not int or w <= 0 or w % 5 for w in werte.values()):
        raise ValueError("Jahr, Umfang oder Rundung der amtlichen Tabelle prüfen")
    if abs(sum(werte.values()) - 2*werte["Deutschland"]) > 17*2:
        raise ValueError("Ländersumme außerhalb der Rundungsgrenze")
    return d


def fortschreiben(d):
    if (d["jahr"] != 2021 or d["veroeffentlicht"] != "2022-12-05"
            or d["rolle"] != "Eingabe" or d != lade(2021)):
        raise ValueError("Nur die dokumentierte Fassung vor dem 31.12.2022 zulässig")
    return dict(d["jahresende"])


def fehler(vergleich, beobachtet):
    if vergleich.keys() != beobachtet.keys():
        raise ValueError("Gebietsstände verschieden")
    return {land: {"differenz": v - beobachtet[land],
                   "absolut_relativ_prozent": 100*abs(v-beobachtet[land])/beobachtet[land] if beobachtet[land] else None}
            for land, v in vergleich.items()}


def bericht():
    eingabe = fortschreiben(lade(2021))
    # Späteres Wissen erst nach der Fortschreibung einlesen.
    ziel = lade(2023)["jahresende"]
    vorjahr = lade(2022)["jahresende"]
    ausgabe = {}
    for art, werte in [("stand_2022", eingabe), ("rueckblick_mit_vorjahr", vorjahr)]:
        zeilen = fehler(werte, ziel)
        laender = [z["absolut_relativ_prozent"] for k, z in zeilen.items() if k != "Deutschland"]
        ausgabe[art] = {"vergleich": zeilen, "median_der_16_laender_prozent": median(laender)}
    return {"rechnung": ausgabe, "kausale_wirkung": None, "toleranz": None,
            "freigabe": False, "umfang": "Alle Wohngeldhaushalte zum 31.12., keine Zahlungen"}


def laendertabelle(daten):
    def ganze(zahl):
        return f"{zahl:,}".replace(",", ".")

    def relativ(x):
        return "offen" if x is None else f"{x:.2f} %".replace(".", ",")

    bisher, vorjahr, neu = [lade(j)["jahresende"] for j in (2021, 2022, 2023)]
    def abweichung(art, gebiet):
        return relativ(daten["rechnung"][art]["vergleich"][gebiet]["absolut_relativ_prozent"])

    zeilen = ["| Gebiet | 2021 | 2022 | 2023 | Fehler mit 2021 | Fehler mit 2022 |",
              "|---|---:|---:|---:|---:|---:|"]
    for k in neu:
        felder = (k, ganze(bisher[k]), ganze(vorjahr[k]), ganze(neu[k]),
                  abweichung("stand_2022", k), abweichung("rueckblick_mit_vorjahr", k))
        zeilen.append("| " + " | ".join(felder) + " |")
    return "\n".join(zeilen)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tabelle", action="store_true", help="Länderübersicht als Markdown")
    args = parser.parse_args()
    d = bericht()
    print(laendertabelle(d) if args.tabelle else json.dumps(d, ensure_ascii=False, indent=2))
