"""R0 – unveränderte Primäranker vergleichen und Schlichtung separat führen."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from . import messung as m
    from .verfahren import blind, export
else:
    import messung as m
    from verfahren import blind, export


ORT = Path(__file__).resolve().parent
R0 = ORT.parent
LOKAL = ORT.parents[3] / "output/forschung/programmauftrag-2025/r0"
ART = {"Maßnahme": "M", "Ablehnung": "A", "Ziel": "Z", "Prüfung": "P",
       "Erhalt": "E", "Mehrfachnennung": "W"}
NEGATIV = {"Fortsetzung": "F", "Rahmen": "X", "Gliederung": "X", "Begründung": "B",
           "Beispiel": "B"}
FELDER = dict(z.split(";", 1) for z in (ORT / "verfahren/felder").read_text(
    encoding="utf-8").splitlines())


def csv_lesen(pfad):
    with pfad.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def register(pfad, schluessel="Textteil"):
    zeilen = csv_lesen(pfad)
    daten = {z[schluessel]: z for z in zeilen}
    if len(zeilen) != len(daten):
        raise ValueError(f"Doppelte Kennung in {pfad}")
    return daten


def stand_pruefen(name):
    for line in (ORT / "verfahren" / name).read_text(encoding="utf-8").splitlines():
        wert, pfad = line.split()
        if hashlib.sha256((ORT / pfad).read_bytes()).hexdigest() != wert:
            raise ValueError(f"Abweichung vom Messstand bei {pfad}")


def vergleichen():
    stand_pruefen("erststand.sha256")
    stand_pruefen("zweitstand.sha256")
    a = register(R0 / "passagen.csv")
    b = register(ORT / "zweit.csv")
    if a.keys() != b.keys() or len(a) != 13882:
        raise ValueError("Textteilinventar stimmt nicht überein")
    regeln = register(R0 / "regeln.csv", "ID")
    for k, z in a.items():
        if blind.GRUPPEN[k.split("-")[0]] != int(b[k]["Gruppe"]):
            raise ValueError(f"Falsche Gruppe für {k}")
        fund = [regeln[i] for i in z["Einträge"].split() if i != "–"]
        haupt = [t for t in fund if t["Textteil"] == k and t["Art"] in ART]
        links = [ART[t["Art"]] + t["Feld"] for t in haupt]
        rechts = blind.aufteilen(b[k]["Code"])
        code = "".join(links) or ("F" if any(t["Textteil"] != k for t in fund)
                                  else NEGATIV.get(z["Entscheidung"], "K"))
        yield dict(k=k, p=k.split("-")[0], a=code, b=b[k]["Code"], links=links,
                   rechts=rechts, notiz=b[k]["Notiz"], belege=fund, a_grund=z["Entscheidung"],
                   vergleich=m.unterschied(links, rechts), fund=m.fund(links, rechts))


def konflikt(r):
    return r["vergleich"] not in {"Codes gleich", "Keine"}

GRUENDE = (
    ("Kontext", "Die andere Seite deutet Kontext, Bestand oder Beispiel als eigene Position."),
    ("Auslassung", "Die gewählte Seite erkennt hier eine ausdrückliche Position."),
    ("Art", "Die gewählte Art trifft die Verbindlichkeit der Aussage besser."),
    ("Feld", "Das gewählte Hauptfeld entspricht dem direkt betroffenen Instrument."),
    ("Aufteilung", "Mehrere eigenständig umsetzbare Eingriffe getrennt führen."),
    ("Bündelung", "Bedingungen und Beschreibung gehören zu demselben Eingriff."),
    ("Art und Feld", "Art und Hauptfeld passen besser zur vorgeschlagenen Regel."),
    ("Implizites Ziel", "Politische Richtung erkennbar, Eingriff bleibt unbestimmt."),
    ("Eingrenzung", "Die weiter gehende Lesart ist am Text nicht ausreichend belegt."),
    ("Ankerwechsel", "Position an anderer Stelle erfasst. Nur einmal berücksichtigen."),
)
SONDER = {
    "F": ("Fortsetzung", "Mit der zugehörigen Hauptstelle lesen, hier nicht erneut zählen."),
    "R": ("Wiederaufnahme", "Mit dem Hauptbeleg verbinden, keine weitere Regel anlegen."),
    "K": ("Kontext", "Keine eigene Position aus dieser Stelle ableiten."),
    "?": ("Offen", "Vor einer Festlegung am Original klären."),
}


def entscheidung(r, code, notiz):
    if code in SONDER:
        stand, grund = SONDER[code]
        ziel = code
    elif code.startswith(("N:", "T:")):
        stand = "Kombination" if code[0] == "T" else "Neue Lesart"
        ziel = code[2:]
        if not blind.aufteilen(ziel):
            raise ValueError(f"Vorschlag fehlt bei {r['k']}")
        grund = "Die Einzelcodes nach dem Wortlaut neu zuordnen."
    elif len(code) == 2 and code[0] in "AB" and code[1] in "0123456789":
        stand, grund = GRUENDE[int(code[1])]
        ziel = r[code[0].lower()]
        if code[1] == "1":
            stand = "In B übersehen?" if code[0] == "A" else "In A übersehen?"
        if (code[1] in "179" and not blind.aufteilen(ziel)
                or code[1] == "0" and blind.aufteilen(ziel)):
            raise ValueError(f"Unpassendes Votum für {r['k']}")
    else:
        raise ValueError(f"Unbekanntes Votum {code}")
    if (code in {"?", "A1", "B1", "A9", "B9"} or ":" in code) and not notiz:
        raise ValueError(f"Einzelgrund fehlt für {r['k']}")
    return stand, ziel, notiz or grund


def nachtraege(daten):
    regeln = register(R0 / "regeln.csv", "ID")
    ergebnis = defaultdict(list)
    for z in register(ORT / "nachtraege.csv", "ID").values():
        k = z["Textteil"]
        if (k not in daten or None in z or not all(z.values())
                or z["Aktion"] not in {"Aufteilen", "Verknüpfen", "Ergänzen", "Präzisieren", "Umordnen"}
                or z["Art"] not in ART.values() or z["Feld"] not in FELDER
                or any(regeln[i]["Programm"] != daten[k]["p"] for i in z["Bezug_A"].split() if i != "–")):
            raise ValueError(f"Ungültiger Nachtrag {z['ID']}")
        ergebnis[k].append(z)
    return ergebnis


def schlichten(daten):
    stand_pruefen("pruefstand.sha256")
    urteile = register(ORT / "voten.csv")
    nachsicht = register(ORT / "nachpruefung.csv")
    plus = nachtraege(daten)
    if {k for k, r in daten.items() if konflikt(r)} != urteile.keys() or not nachsicht.keys() <= urteile.keys():
        raise ValueError("Konfliktmenge und Voten passen nicht zusammen")
    nummer = Counter()
    for k, r in daten.items():
        r.update(plus=plus[k], nr="", v="", ziel="", grund="Keine Aussage über inhaltliche Gleichheit.",
                 stand="Kein Codekonflikt")
        if konflikt(r):
            u = urteile[k]
            if int(u["Gruppe"]) != {1: 3, 2: 1, 3: 2}[blind.GRUPPEN[r["p"]]]:
                raise ValueError(f"Keine Rotation für {k}")
            v, notiz = u["Votum"], u["Einzelgrund"]
            entscheidung(r, v, notiz)
            if k in nachsicht:
                v, notiz = nachsicht[k]["Votum"], nachsicht[k]["Grund"]
            stand, ziel, grund = entscheidung(r, v, notiz)
            nummer[r["p"]] += 1
            r.update(nr=nummer[r["p"]], v=v, stand=stand, ziel=ziel, grund=grund)
        elif r["plus"]:
            r.update(stand="Nachtrag trotz gleicher Codes", grund="Am Original ergänzend geprüft.")
        elif r["fund"] == "Keine" and r["a"] != r["b"]:
            r.update(stand="Kontext verschieden",
                     grund="Keine eigene Position an diesem Anker. Kontextarten getrennt erhalten.")
        if (r["v"] in {"A1", "B1"} and any(x in "MP" for x in r["ziel"][::3])
                and not r["plus"]):
            raise ValueError(f"Nachtrag zum Eingriff oder Prüfauftrag fehlt bei {k}")


def abschnitte(daten, lokal=False):
    """Abschnitte nur zur Auswertung nach der blinden Abgabe verwenden."""
    pfad = ORT / "verfahren/ohne_signal.txt"
    ohne = set(pfad.read_text(encoding="utf-8").split())
    seiten = csv_lesen(R0.parent / "seiten.csv")
    art = {f"{s['Programm']}-{int(s['PDF_Seite']):03}": s["Art"] for s in seiten}
    soll = {f"{s['Programm']}-{int(s['PDF_Seite']):03}": int(s["Ohne_Feldsignal"])
            for s in seiten if s["Art"] == "Inhalt" and int(s["Ohne_Feldsignal"])}
    if not ohne <= daten.keys() or dict(Counter(k[:-4] for k in ohne)) != soll:
        raise ValueError("Textteile ohne Suchsignal passen nicht zum Seiteninventar")
    if lokal:
        seitenlokal = (LOKAL.parent / "seiten.jsonl").read_text(encoding="utf-8").splitlines()
        if ohne != {t["id"] for s in map(json.loads, seitenlokal) if s["art"] == "Inhalt"
                    for t in s["teile"] if not t["signale"]}:
            raise ValueError("Abweichende Signalzuordnung")
    for k, r in daten.items():
        s = art[k[:-4]]
        r["abschnitt"] = {"X": "Rahmen", "K": "Übersichten"}.get(
            s, "Inhalt ohne Signal" if k in ohne else "Inhalt mit Signal")


def auswerten(daten):
    kopf = ["Textteil", "A", "B", "Fund", "Vergleich", "A_Belege", "Fall_im_Programm",
            "Votum", "Bearbeitung", "Vorschlag", "Grund", "Nachträge", "Abschnitt"]
    tabelle = [kopf]
    luecken = [kopf]
    for k, r in daten.items():
        zeile = [k, r["a"], r["b"], r["fund"], r["vergleich"],
                 " ".join(t["ID"] for t in r["belege"]), r["nr"], r["v"], r["stand"],
                 r["ziel"], r["grund"], " ".join(t["ID"] for t in r["plus"]), r["abschnitt"]]
        tabelle.append(zeile)
        if r["v"] in {"A1", "B1"}:
            luecken.append(zeile)
    programme = [["Programm", *m.KOPF, "Konflikte", "Nur_A_explizit", "Nur_B_explizit", "Offen"]]
    matrix = [["Programm", "Feld", "Thema", "A", "B", "Gemeinsame_Textteile",
               "Nur_A", "Nur_B", "Befund", "Erster_A", "Erster_B"]]
    for p in [*sorted(blind.GRUPPEN), "Gesamt"]:
        gruppe = [r for r in daten.values() if p in {r["p"], "Gesamt"}]
        counts = Counter(r["v"] for r in gruppe)
        programme.append([p, *m.messung([(r["links"], r["rechts"]) for r in gruppe]),
                          sum(konflikt(r) for r in gruppe), counts["A1"], counts["B1"], counts["?"]])
        if p == "Gesamt":
            continue
        for f, name in FELDER.items():
            a, b = [{r["k"] for r in gruppe if any(code[1:] == f for code in r[seite])}
                    for seite in ("links", "rechts")]
            status = "Beidseitig belegt" if a and b else "Einseitig belegt" if a or b else "Offen"
            matrix.append([p, f, name, len(a), len(b), len(a & b), len(a-b), len(b-a),
                           status, min(a, default=""), min(b, default="")])
    gruppen = [["Abschnitt", *m.KOPF]]
    for a in sorted({r["abschnitt"] for r in daten.values()}):
        gruppe = [(r["links"], r["rechts"]) for r in daten.values() if r["abschnitt"] == a]
        gruppen.append([a, *m.messung(gruppe)])
    return {"abgleich.csv": tabelle, "auslassungen.csv": luecken,
            "programme.csv": programme, "matrix.csv": matrix, "abschnitte.csv": gruppen}


def kontrolllauf(daten):
    stand_pruefen("kontrollstand.sha256")
    c = defaultdict(list)
    for z in csv_lesen(ORT / "signale.csv"):
        if z["Typ"] not in {"K", "?", "M", "E", "A", "Z", "P"} or (
                z["Feld"] not in FELDER and z["Feld"] not in {"?", ""}):
            raise ValueError(f"Unbekannter Kontrollcode {z}")
        c[z["Textteil"]].append(z)
    if c.keys() != daten.keys():
        raise ValueError("Unvollständige Zusatzkontrolle")
    return c


def auswahl(daten, c):
    """C als Suchhilfe für mögliche gemeinsame Auslassungen, getrennt vom A/B-Messwert."""
    return {k for k, r in daten.items() if not r["belege"] and r["fund"] == "Keine"
            and any(t["Typ"] not in {"?", "K"} for t in c[k])}


def sichten(daten, c):
    sicht = register(ORT / "sichtung.csv")
    hinweise = register(ORT / "zusatzpruefung.csv")
    regeln = register(R0 / "regeln.csv", "ID")
    if sicht.keys() != auswahl(daten, c):
        raise ValueError("Sichtung und unabhängige Kontrollauswahl weichen ab")
    if hinweise.keys() != {k for k, z in sicht.items() if z["Vorschlag"] != "K"}:
        raise ValueError("Zu jedem Zusatzhinweis ist eine Nachprüfung erforderlich")
    for k, z in sicht.items():
        gruppe = {1: "2", 2: "3", 3: "1"}[blind.GRUPPEN[daten[k]["p"]]]
        if z["Gruppe"] not in {gruppe, "Leitung"}:
            raise ValueError(f"Falsche Gruppe für Zusatzkontrolle {k}")
        if z["Vorschlag"] != "K" and not (blind.aufteilen(z["Vorschlag"]) and z["Grund"]):
            raise ValueError(f"Zusatzhinweis ohne Einordnung {k}")
        if k in hinweise:
            h = hinweise[k]
            if not h["Konsequenz"] or any(regeln[i]["Programm"] != daten[k]["p"]
                                          for i in h["Bezug_A"].split() if i != "–"):
                raise ValueError(f"Unpassender Querverweis der Zusatzprüfung {k}")
            z.update(h)
    return sicht


def original(daten):
    passagen = register(R0 / "passagen.csv")
    bogen = register(LOKAL / "lesebogen.csv")
    if bogen.keys() != daten.keys():
        raise ValueError("Unvollständiger lokaler Bogen")
    for k, t in bogen.items():
        if hashlib.sha256(t["Text"].encode()).hexdigest()[:20] != passagen[k]["Textkennung"]:
            raise ValueError(f"Falscher Text bei {k}")
    return bogen


def ansicht(daten, c, sicht):
    bogen = original(daten)
    zahlen = register(ORT / "zahlen.csv")
    rows = []
    for k, r in daten.items():
        hinweise = [r["grund"]]
        if r["ziel"]:
            hinweise.insert(0, f"Fall {r['nr']} · Vorschlag {r['ziel']}.")
        status = r["stand"]
        if k in sicht and sicht[k]["Vorschlag"] != "K":
            status = "Zusatzhinweis"
            hinweise.append("Nachkontrolle · " + sicht[k]["Einordnung"] + " · " + sicht[k]["Konsequenz"])
        for t in r["plus"]:
            hinweise.append(f"{t['ID']} · {t['Aktion']} · {t['Gegenstand']}. {t['Offene_Annahme']}")
        rows.append(dict(k=k, text=bogen[k]["Text"], abschnitt=r["abschnitt"],
                         a=" ".join(r["links"]) or r["a"],
                         b=" ".join(r["rechts"]) or r["b"], notiz=r["notiz"],
                         alt=[f"{t['ID']} · {t['Art']} · {t['Lesart']} ({t['Textteil']})"
                              for t in r["belege"]],
                         z=zahlen.get(k, {}).get("Lesehinweis", ""),
                         c=" / ".join(" ".join([t["Typ"], t["Feld"],
                                                t["Vorbehalt"]]).strip() for t in c[k]),
                         plus=bool(r["plus"]), stand=status, grund=" ".join(hinweise),
                         offen=r["v"] == "?",
                         vergleich=r["vergleich"], fund=r["fund"]))
    vorlage = (ORT / "lesesaal.html").read_text(encoding="utf-8")
    jsontext = json.dumps(dict(rows=rows, felder=FELDER), ensure_ascii=False).replace("<", "\\u003c")
    ziel = LOKAL / "zweit/index.html"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(vorlage.replace("__DATEN__", jsontext), encoding="utf-8")
    print(ziel)


def pruefen(schreiben=False, lokal=False):
    daten = {r["k"]: r for r in vergleichen()}
    schlichten(daten)
    abschnitte(daten, lokal)
    c = kontrolllauf(daten)
    sicht = sichten(daten, c)
    tabellen = auswerten(daten)
    for name, zeilen in tabellen.items():
        soll = export.tabelle(zeilen)
        if schreiben:
            (ORT / name).write_bytes(soll)
        if (ORT / name).read_bytes() != soll:
            raise ValueError(f"{name} nicht reproduzierbar")
    if lokal:
        ansicht(daten, c, sicht)
    print("R0 · Abgleich", *tabellen["programme.csv"][-1])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true", help="Auswertungstabellen neu erzeugen")
    parser.add_argument("--lokal", action="store_true", help="Private Ansicht mit Originaltexten erzeugen")
    args = parser.parse_args()
    pruefen(args.schreiben, args.lokal)
