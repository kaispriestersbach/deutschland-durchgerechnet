"""Reproduziert die EVS-Auszüge offline und kontrolliert die Trennung von Befund und Annahme."""
import argparse
import json
from pathlib import Path
import sys

ORT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ORT.parents[1]))

from machbarkeit.evs2023.modell import auswerten
from machbarkeit.evs2023.quelle import check
from programmauftrag.r1.pruefen import csv_bytes


def studien(karten, text):
    ereignisse = {"DE1": "DE-2020", "DE2": "DE-2020", "DE3": "DE-2020",
                  "ES1": "ES-2023", "ES2": "ES-2023", "PL1": "PL-2022", "PT1": "PT-2023"}
    check(len(karten) == len(ereignisse) and
          {k["id"]: k["ereignis"] for k in karten} == ereignisse, "Studien oder Doppelzählung")
    for k in karten:
        titel = "### " + k["id"] + " · " + k["autoren"]
        abschnitt = text.partition(titel)[2].split("\n##", 1)[0]
        check(k["quellen"] and all(f"({url})" in abschnitt for url in k["quellen"]) and
              all(k[f] for f in ("sichtung", "befund", "grenze")), "Studienkarte " + k["id"])
        check(k["parameter"] is None and k["unabhaengige_voten"] == [None, None],
              "Ungeprüfte Übernahme")


def lesefassung(profile):
    def euro(cent):
        return f"{cent//100},{cent%100:02d}"

    zeilen = ["# Monatliche Ausgaben je Haushalt 2023", "",
              "Quelle ist die [Feinanschreibung von Destatis](README.md). "
              "Die Beträge sind Gruppenmittel in Euro. NGT umfasst Nahrungsmittel, Getränke und "
              "Tabakwaren. Die Spalten sind ineinander enthalten. Die letzte Spalte zeigt "
              "Getreide und Getreideerzeugnisse. Kein Betrag bezeichnet die Steuerersparnis.", "",
              "Die Gesamtzeile gilt für alle Tabellen. Untergruppen und Summen überschneiden sich. "
              "Die [Profildatei](profile.csv) enthält auch Haushaltsgröße, Erwerbsstatus und Region."]
    for blatt, titel in [("04", "Monatliches Haushaltsnettoeinkommen"),
                         ("05", "Haushaltstyp"), ("06", "Haushalte mit Kindern")]:
        zeilen.extend(["", f"## {titel} · 63231-{blatt}", "",
                       "| Gruppe | Erfasst | Hochgerechnet in Tsd. | NGT | Nahrung | Getreide |",
                       "|---|---:|---:|---:|---:|---:|"])
        for p in profile:
            if p["tabelle"] != "63231-"+blatt or (blatt != "04" and p["spalte"] == "B"):
                continue
            w = str(p["tausend"])
            if p["quellenkonflikt"]:
                w += f' / {p["tausend_csv"]} ⚠'
            zeilen.append(f'| {p["gruppe"]} | {p["n"]} | {w} | {euro(p["ngt_cent"])} | '
                          f'{euro(p["nahrung_cent"])} | {euro(p["getreide_cent"])} |')
        if blatt == "04":
            zeilen.extend(["", "⚠ Druckblatt und maschinenlesbares Blatt widersprechen sich. "
                           "Die [Gegenrechnung](README.md) lässt die Klärung offen."])
    return ("\n".join(zeilen)+"\n").encode("utf-8")


def pruefen(schreiben=False):
    studien(json.loads((ORT / "studien.json").read_text(encoding="utf-8")),
            (ORT / "Preisstudien.md").read_text(encoding="utf-8"))
    daten, kontrollen = auswerten()
    dateien = {name+".csv": csv_bytes(zeilen) for name, zeilen in daten.items()}
    dateien["Profile.md"] = lesefassung(daten["profile"])
    for name, inhalt in dateien.items():
        pfad = ORT / name
        if schreiben:
            pfad.write_bytes(inhalt)
        check(pfad.read_bytes() == inhalt, "Abweichung in " + name)
    print("EVS 2023 · Gewichtete Mittel in Cent nach Blatt", kontrollen)
    print("Konflikte bei Haushaltszahl und Kaffeeeinheit offen. Sieben Studiengruppen ohne Parameter.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true", help="Fünf CSV und Profile.md neu erzeugen")
    pruefen(parser.parse_args().schreiben)
