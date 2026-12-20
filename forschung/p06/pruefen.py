"""P06 prüft Hypothesen und Rechenwege. Es werden keine Effekte geschätzt."""

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROTOKOLLE = {"P03": "../p03/README.md", "P04K": "../p04/betreuung.md",
              "P04L": "../p04/lohn.md", "P08": "../p08/README.md"}
STUDIEN = {"Preisstudie": "https://www.sciencedirect.com/science/article/pii/S0047272724001725",
           "Hilfestudie": "https://doi.org/10.1111/spol.13067"}
ARTEN = {"Mechanismus", "Rechnung", "Gesamt", "Störung", "Drittwirkung", "Rückwirkung"}


def lade(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"))


def pruefe(ok, hinweis):
    if not ok:
        raise ValueError(f"P06 · {hinweis}")


def kapazitaet(zusagen, besetzbar, verluste):
    """Obergrenze für die Veränderung im Verbund, auch bei Nettoverlusten."""
    pruefe(all(type(x) is int and x >= 0 for x in (zusagen, besetzbar, verluste)),
           "Kapazitäten erfordern ganze, nichtnegative Platzzahlen")
    return min(zusagen, besetzbar) - verluste


def buchungsplan(fall, gesamt=True):
    """Pro Lauf und Ausgabe ein gemeinsamer Weg oder eine separate Gesamtschätzung."""
    plan = []
    for ziel in fall["ziele"]:
        eingang = [p for p in fall["pfade"] if p["nach"] == ziel]
        total = [p for p in eingang if p["art"] == "Gesamt"]
        teile = [p for p in eingang if p["art"] not in ("Gesamt", "Störung")]
        wege = total if gesamt and total else teile
        plan.append({"ziel": ziel, "modul": fall["knoten"][ziel]["modul"],
                     "wege": [p["id"] for p in wege]})
    return plan


def pruefe_buchungen(fall, plan):
    """Ein Plan bezieht sich auf genau einen Fall, Lauf, Vergleich und Messkalender."""
    pfade = {p["id"]: p for p in fall["pfade"]}
    gebucht = set()
    for eintrag in plan:
        ziel, wege = eintrag["ziel"], eintrag["wege"]
        pruefe(ziel in fall["ziele"] and ziel not in gebucht, f"Unzulässige oder doppelte Buchung {ziel}")
        pruefe(eintrag["modul"] == fall["knoten"][ziel]["modul"], f"Falsches Modul für {ziel}")
        pruefe(wege and len(set(wege)) == len(wege), f"Leerer oder doppelter Weg für {ziel}")
        pruefe(all(w in pfade and pfade[w]["nach"] == ziel for w in wege), f"Falsches Ziel {ziel}")
        if any(pfade[w]["art"] == "Gesamt" for w in wege):
            pruefe(len(wege) == 1, f"Gesamteffekt plus Teilwirkung bei {ziel}")
        else:
            erwartet = {w for w, p in pfade.items()
                        if p["nach"] == ziel and p["art"] not in ("Gesamt", "Störung")}
            pruefe(set(wege) == erwartet, f"Unvollständiger oder fremder Rechenweg {ziel}")
        gebucht.add(ziel)
    pruefe(gebucht == set(fall["ziele"]), "Fehlende Buchung")


def pruefe_fall(key, fall, quellen):
    knoten, pfade = fall["knoten"], fall["pfade"]
    ordnung = fall["ordnung"]
    pruefe(ordnung == list(dict.fromkeys(ordnung)) and set(ordnung) == set(fall["zeiten"]),
           "Zeitachse ist widersprüchlich")
    kalender = "B T Z A H F W N" if key == "L1" else "B T D Z A H H2 F M G W E N"
    pruefe(ordnung == kalender.split(), "Zeitanker prüfen")
    for ident, k in knoten.items():
        pruefe(k["zeit"] in ordnung and all(k[f].strip() for f in ("name", "einheit", "rolle", "modul")),
               f"Knoten {ident} unvollständig")
    pruefe({k["rolle"] for k in knoten.values()} >= {"Störfaktor", "Vermittlung", "Dritte"},
           f"Störfaktor, Vermittlung oder Dritte fehlen in {key}")
    pruefe(knoten[key]["rolle"] == "Hauptziel" and key in fall["ziele"], f"Hauptziel {key}")
    pruefe({p["nach"] for p in pfade if p["art"] == "Gesamt"} ==
           ({"L1", "S1"} if key == "L1" else {"K1", "K3", "S1"}), "Gesamtwirkungen abgleichen")
    pruefe(len({p["id"] for p in pfade}) == len(pfade), f"Doppelte Pfadkennung {key}")
    paare = set()
    for p in pfade:
        a, b = p["von"], p["nach"]
        pruefe(a in knoten and b in knoten and (a, b) not in paare, f"Kante {a}–{b}")
        paare.add((a, b))
        pruefe(ordnung.index(knoten[a]["zeit"]) < ordnung.index(knoten[b]["zeit"]),
               f"Zeitfolge {a}–{b}")
        if p["art"] == "Gesamt":
            pruefe(knoten[a]["rolle"] == "Eingriff", "Gesamtwirkung ab Eingriff")
        if p["art"] == "Rückwirkung":
            pruefe(knoten[b]["zeit"] == "N", "Rückwirkung nur in Folgeperiode")
        pruefe(p["art"] in ARTEN and p["evidenz"] in {"Hypothese", "Studienhinweis", "Rechenregel"},
               f"Unbekannter Status {p['id']}")
        pruefe(p["parameter"] is None and "freigabe" not in p, "Keine Effektparameter zulässig")
        pruefe(p["quellen"] and set(p["quellen"]) <= quellen.keys(), f"Beleg fehlt bei {p['id']}")
        for feld in ("hypothese", "richtung", "alternative", "gegenprobe", "sperrgrund"):
            pruefe(p[feld].strip(), f"{feld} fehlt bei {p['id']}")
    for modus in (True, False):
        pruefe_buchungen(fall, buchungsplan(fall, gesamt=modus))
    return paare


def pruefe_register(daten, basis, quellen):
    pruefe(daten["historischer_stichtag"] == basis["historischer_stichtag"], "Informationsschluss")
    pruefe(daten["freigabe"] == "offen" and daten["status"] == "Entwurf", "Keine Freigabe erteilt")
    faelle = daten["faelle"]
    pruefe(set(faelle) == {"L1", "K1"}, "Pilotfälle fehlen")
    indikatoren = {x["id"] for x in basis["indikatoren"]}
    for key, fall in faelle.items():
        paare = pruefe_fall(key, fall, quellen)
        zielknoten = {k for k, v in fall["knoten"].items() if v["zeit"] not in ("B", "T")}
        pruefe(set(fall["ziele"]) == zielknoten and key in indikatoren, "Zielknoten abgleichen")
        for p in basis["pfade"]:
            if (p["von"] in {"Kitaangebot", "K1", "K4"}) != (key == "K1"):
                continue
            # K4 ist eine Jahresgröße. Nur die Ausfälle der Zielwoche gehen über die Fenster ein.
            erwartet = {("Ausfall", "Fenster"), ("Fenster", "K1")} if p["von"] == "K4" else {(p["von"], p["nach"])}
            pruefe(erwartet <= paare, f"Verbindung aus dem Ausgangsregister fehlt {erwartet}")
    k = daten["kapazitaetsprobe"]
    pruefe(kapazitaet(k["zusagen"], k["besetzbar"], k["verluste"]) == k["obergrenze"] == 8,
           "Kapazitätsprobe im Verbund")


def quellenliste():
    bibliografie = lade(HERE.parents[1] / "konzept" / "quellen.json")
    return {**PROTOKOLLE, **STUDIEN, **{f"Q{i:02}": q["url"] for i, q in enumerate(bibliografie, 1)}}


def diagramme(daten, quellen):
    zeilen = ["# Wirkungswege mit Gegenproben", "",
              "[Leseschlüssel und Grenzen](README.md) · [Register](register.json)", "",
              "Durchgezogen sind mögliche Mechanismen und Rechenschritte, gestrichelt sind "
              "Störpfade. Die Gesamteffekte stehen nur in den Tabellen. Jede Zeile benennt "
              "die Ausgangs- und Zielzeit sowie die Einheit und das Modul des Zielknotens.", ""]
    for key, fall in daten["faelle"].items():
        knoten = fall["knoten"]
        zeilen.extend([f"## {key} · {fall['titel']}", "", "```mermaid", "flowchart TD"])
        for ident, k in knoten.items():
            label = f"{ident} " if ident[1:].isdigit() else ""
            zeilen.append(f'  {ident}["{label}{k["name"]} · {k["zeit"]}"]')
        for p in fall["pfade"]:
            if p["art"] != "Gesamt":
                pfeil = "-.->" if p["art"] == "Störung" else "-->"
                zeilen.append(f'  {p["von"]} {pfeil} {p["nach"]}')
        zeilen.extend(["```", "", " · ".join(f"**{t}** {fall['zeiten'][t]}" for t in fall["ordnung"]),
                       "", "| Weg und Zeit | Annahme | Alternative und Gegenprobe | Nachweis und Grenze |",
                       "|---|---|---|---|"])
        for p in fall["pfade"]:
            a, b = knoten[p["von"]], knoten[p["nach"]]
            links = " ".join(f"[{q}]({quellen[q]})" for q in p["quellen"])
            zeilen.append(f'| **{p["id"]}** · {a["name"]} → {b["name"]} ({a["zeit"]} → {b["zeit"]}) '
                          f'· {b["einheit"]} · {b["modul"]} | {p["art"]} · {p["richtung"]} · {p["hypothese"]} '
                          f'| {p["alternative"]} {p["gegenprobe"]} | {p["evidenz"]} · {links} · {p["sperrgrund"]} |')
        zeilen.append("")
    return "\n".join(zeilen)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true", help="diagramme.md neu erzeugen")
    args = parser.parse_args()
    daten, quellen = lade(HERE / "register.json"), quellenliste()
    pruefe_register(daten, lade(HERE.parent / "register.json"), quellen)
    ausgabe = HERE / "diagramme.md"
    if args.schreiben:
        ausgabe.write_text(diagramme(daten, quellen), encoding="utf-8")
    pruefe(ausgabe.read_text(encoding="utf-8") == diagramme(daten, quellen), "Diagramme neu erzeugen")
    n = sum(len(f["pfade"]) for f in daten["faelle"].values())
    print(f"P06 · {n} Verbindungen, zwei Diagramme und Buchungspläne geprüft. Keine Effektfreigabe.")
