"""R0. Prüfung der Erstlesung und lokaler Abgleich mit den sieben Originalen."""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
from functools import lru_cache
from collections import Counter, defaultdict
from pathlib import Path

ORT = Path(__file__).resolve().parent
if __package__:
    from .. import pruefen as quelle
else:
    sys.path.insert(0, str(ORT.parents[1]))
    from programmauftrag import pruefen as quelle

ARTEN = {"Maßnahme", "Begründung", "Erhalt", "Ablehnung", "Prüfung", "Ziel",
         "Mehrfachnennung", "Beispiel"}
POSITIONEN = {"Maßnahme", "Erhalt", "Ablehnung", "Prüfung", "Ziel"}
KONTEXT = {"Begründung", "Beispiel", "Gliederung", "Fortsetzung", "Appell", "Kontext", "Rückbezug"}
HERLEITUNG = {"Einzellesung", "Einzelwert mit Modellvorschlag", "Modellvorschlag"}
STATUS = {"Erstlesung", "Suchvorschlag"}


def lesen(datei, schluessel):
    return quelle.eindeutig(quelle.lesen("r0/" + datei + ".csv"), schluessel)


def tabelle(kopf, zeilen):
    stream = io.StringIO()
    w = csv.writer(stream, delimiter=";", lineterminator="\n")
    w.writerow(kopf.split())
    w.writerows(zeilen)
    return stream.getvalue()


def verlange(ok, fehler):
    if not ok:
        raise ValueError(fehler)


def laden():
    felder, befunde, seiten, vergleiche = quelle.pruefen()
    return dict(felder=felder, befunde=befunde, seiten=seiten, vergleiche=vergleiche,
                fragen=lesen("feldfragen", "Feld"), regeln=lesen("regeln", "ID"),
                parameter=lesen("parameter", "ID"), probe=lesen("stichprobe", "Textteil"),
                enden=lesen("fortsetzungen", "ID"), zusatz=lesen("zusatzanker", "ID"),
                kontext=lesen("kontext", "Textteil"))


def textindex():
    index = {}
    for s in quelle.lesen("seiten.csv"):
        k, p = s["Programm"], int(s["PDF_Seite"])
        for j in range(1, int(s["Textteile"]) + 1):
            index[f"{k}-{p:03}-{j:03}"] = (k, p, s["Art"])
    return index


@lru_cache(maxsize=1)
def reihenfolge():
    return tuple(textindex())


def belege(regel, enden, zusatz=None):
    stellen = folge(regel, enden)
    if zusatz and regel["ID"] in zusatz:
        extra = zusatz[regel["ID"]]["Textteil"]
        verlange(extra not in stellen and extra.startswith(regel["Programm"] + "-")
                 and abs(int(extra.split("-")[1]) - int(regel["PDF"])) <= 1,
                 "Zusatzanker " + regel["ID"])
        stellen.append(extra)
    return stellen


def folge(regel, enden):
    anfang = regel["Textteil"]
    ende = enden.get(regel["ID"], {}).get("Bis_Textteil", anfang)
    basis, von = anfang.rsplit("-", 1)
    if ende != anfang and not ende.startswith(basis + "-"):
        index = reihenfolge()
        start, stop = index.index(anfang), index.index(ende)
        verlange(0 < stop - start <= 10 and anfang.split("-")[0] == ende.split("-")[0],
                 "Ungültiger Seitenwechsel " + regel["ID"])
        return list(index[start:stop+1])
    bis = int(ende.rsplit("-", 1)[1])
    verlange(ende.startswith(basis + "-") and int(von) <= bis <= int(von) + 10,
             "Keine fortlaufende Belegstelle " + regel["ID"])
    return [f"{basis}-{j:03}" for j in range(int(von), bis+1)]


def pruefen(d):
    regeln, parameter, enden = d["regeln"], d["parameter"], d["enden"]
    fund = {b["ID"]: b for b in d["befunde"] if b["Feld"] in d["felder"]}
    index = textindex()
    verlange(d["fragen"].keys() == d["felder"].keys(), "Offene Feldfragen fehlen")
    verlange({r["Fundstelle"] for r in regeln.values()} - {"Zusatz"} == set(fund),
             "Fundstellen unvollständig oder fremd")
    verlange(enden.keys() <= regeln.keys(), "Unbekannte Fortsetzung")
    verlange(parameter.keys() <= regeln.keys(), "Parameter ohne Regel")
    verlange({index[t][0] for t in d["probe"]} == set(quelle.QUELLEN), "Stichprobe unvollständig")
    verlange(d["zusatz"].keys() <= regeln.keys(), "Zusatzanker ohne Eintrag")
    belegt = set()
    for i, r in regeln.items():
        k, p, f, u = r["Programm"], int(r["PDF"]), r["Feld"], r["Fundstelle"]
        verlange(i == r["ID"] and re.fullmatch(fr"{k}-(?:[1-9]\d*|z\d{{6}})\.[1-9]\d*", i),
                 "Kennung " + i)
        verlange(r["Art"] in ARTEN and r["Ankerstatus"] in STATUS and f in d["felder"],
                 "Klassifikation " + i)
        for t in belege(r, enden, d["zusatz"]):
            if r["Ankerstatus"] == "Erstlesung":
                belegt.add(t)
            verlange(t in index and index[t][0] == k and index[t][2] in {"Inhalt", "K"}
                     and (t != r["Textteil"] or index[t][1] == p), "Textanker " + i)
        if u == "Zusatz":
            verlange(i.split(".")[0] == k + "-z" + r["Textteil"][-7:].replace("-", ""),
                     "Zusatz ohne passende Quelle " + i)
        else:
            verlange(fund[u] in d["seiten"][k, p], "Seite außerhalb der Fundstelle " + i)
        if r["Art"] == "Mehrfachnennung":
            ziel = regeln.get(r["Bezug"], {})
            verlange(ziel.get("Programm") == k and ziel["Art"] in POSITIONEN
                     and ziel["Ankerstatus"] == "Erstlesung"
                     and i not in parameter, "Mehrfachnennung " + i)
        else:
            verlange(r["Bezug"] == "–", "Unerwarteter Bezug " + i)
        if r["Ankerstatus"] == "Erstlesung" and r["Art"] in POSITIONEN:
            verlange(i in parameter, "Profil fehlt " + i)
        if i in parameter:
            q = parameter[i]
            verlange(r["Ankerstatus"] == "Erstlesung" and r["Art"] not in {"Beispiel", "Begründung"}
                     and q["ID"] == i and q["Offene_Annahme"] != "?" and q["Zielgruppe"] != "?"
                     and q["Bezugsgröße"] != "?" and q["Operator"] != "?", "Parameterstatus " + i)
            verlange(q["Herleitung"] in HERLEITUNG, "Unbekannte Herleitung " + i)
            if q["Wert"] != "?":
                verlange(q["Herleitung"] != "Modellvorschlag", "Unbelegter Modellwert " + i)
                verlange(q["Einheit"] != "?" and re.fullmatch(r"\d+(?:,\d+)?(?: bis \d+)?", q["Wert"]),
                         "Wert ohne Einheit oder Zahlenformat " + i)
    for t, eintrag in d["kontext"].items():
        verlange(eintrag["Entscheidung"] in KONTEXT and eintrag["Grund"] != "?",
                 "Kontextentscheidung " + t)
    rest = {t for t, (_, _, art) in index.items() if art != "X"} - belegt
    verlange(rest == set(d["kontext"]), "Kontext fehlt oder überschneidet sich mit einem Erstanker")
    gegenproben(regeln, parameter)
    return index


def gegenproben(regeln, parameter):
    """Prüft Beziehungen und wichtige feste Werte, keine empirische Wirkung."""
    def wert(i):
        return int(parameter[i]["Wert"])

    verlange(parameter["spd-z034003.1"]["Zeit"] == "2025"
             and wert("spd-z034003.1") == 55 and wert("spd-z034003.2") == 65
             and parameter["spd-z034003.2"]["Zeit"] == "2026"
             and parameter["spd-z034003.2"]["Operator"] == "höchstens", "CO₂-Preispfad")
    verlange(regeln["gruene-72.1"]["Art"] == "Prüfung"
             and regeln["gruene-z119009.1"]["Art"] == "Maßnahme", "Unterschiedliche Aussagearten")
    verlange(parameter["afd-15.1"]["Operator"] == parameter["linke-25.5"]["Operator"]
             == "nicht anrechnen", "Verneinung bei Einkommensanrechnung")
    for n, i in enumerate(["afd-93.6", "afd-93.7", "afd-z148015.1"], 1):
        verlange(regeln[i]["Bezug"] == f"afd-16.{n}", "Geburtsprämie doppelt")
    verlange(wert("afd-16.1") == wert("afd-16.2") == 20000, "Alternative bei Geburt")
    verlange(2*wert("spd-47.1") + wert("spd-47.2") == wert("spd-31.2") == 18,
             "Elterngeld muss aufgehen")
    verlange([wert(f"bsw-30.{n}") for n in range(1, 5)] == [1200, 1300, 1500, 120],
             "Untergrenzen und Erhöhung auseinanderhalten")
    verlange(all(regeln[i]["Art"] == "Ziel" for i in ("afd-14.4", "bsw-31.1", "spd-27.1")),
             "Ziel als Instrument missverstanden")
    verlange(parameter["spd-22.1"]["Wert"] == "?" and parameter["bsw-20.1"]["Zeit"] == "?",
             "Unbelegte Festlegung")


def matrix(d):
    gruppen = defaultdict(list)
    for r in d["regeln"].values():
        gruppen[r["Programm"], r["Feld"]].append(r)
    zeilen = []
    for k in quelle.QUELLEN:
        for f in d["felder"]:
            alle = gruppen[k, f]
            gelesen = [r for r in alle if r["Ankerstatus"] == "Erstlesung"
                       and r["Art"] not in {"Begründung", "Beispiel", "Mehrfachnennung"}]
            zeilen.append([k, f, "Erstbeleg" if gelesen else "offen", len(alle), len(gelesen),
                           sum(r["ID"] in d["parameter"] for r in alle),
                           " ".join(r["ID"] for r in gelesen) or "–"])
    return tabelle("Programm Feld Stand Einträge Erstbelege Parameter IDs_der_Erstbelege", zeilen)


def profile(d):
    """Einstieg mit stabilen Sprungmarken und kleinen, getrennt lesbaren Fachtabellen."""
    zeilen = ["# Einzelregeln mit offenen Annahmen", "",
              "[Erstlesung](README.md) · [Parameter](parameter.csv) · [alle Einträge](regeln.csv)", "",
              "Ein Profil beschreibt eine Position. Die Zahlen in der Tabelle zählen Profile. "
              "Die Wertspalte zählt auch Fristen, Altersgrenzen, Ziele und ausdrücklich freie Zugänge. "
              "Offen bedeutet, dass im jeweiligen Profil noch keine Angabe hinterlegt ist. "
              "Ob eine Finanzierung oder ein Datum im Einzelfall erforderlich ist, muss fachlich "
              "geprüft werden.", "",
              "| Modellfeld | Profile | Mit Zahlenwert | Zeit offen | Zuständigkeit offen | Finanzierung offen |",
              "|---|---:|---:|---:|---:|---:|"]
    for f, x in d["felder"].items():
        profile_im_feld = [q for i, q in d["parameter"].items() if d["regeln"][i]["Feld"] == f]
        werte = sum(q["Wert"] != "?" for q in profile_im_feld)
        offen = [sum(q[spalte] == "?" for q in profile_im_feld)
                 for spalte in ("Zeit", "Zuständigkeit", "Finanzierung")]
        zeilen.append(f'| <a id="{f.lower()}"></a>[{x["Thema"]}](profile/{f}.md) '
                      f'| {len(profile_im_feld)} | {werte} | ' + " | ".join(map(str, offen)) + " |")
    return "\n".join(zeilen) + "\n"


def fachprofile(d, feld):
    frage = d["fragen"][feld]
    zeilen = ["# " + d["felder"][feld]["Thema"], "",
              "[Alle Themen](../profile.md) · [Leseschlüssel](../README.md) · [Parameter](../parameter.csv)", "",
              frage["Offene_Annahme"] + " " + frage["Empfindlichkeit"] + ".", "",
              "Die erste Spalte führt zum Original, die zweite enthält die Erstlesart. "
              "Die dritte nennt die vorgeschlagene Zielgruppe und Bezugsgröße sowie erfasste Bedingungen. "
              "Die letzte zeigt die offene Modellfrage. Modellvorschläge sind regelbasiert zugeordnet "
              "und können zu breit sein. Eine Zahl kann ein Ziel oder eine Grenze sein. "
              "Keine Zeile ist zur Berechnung freigegeben.", ""]
    for k, programm in quelle.QUELLEN.items():
        zeilen.extend(["## " + programm["name"], ""])
        gruppe = [(d["regeln"][i], q) for i, q in d["parameter"].items()
                  if d["regeln"][i]["Feld"] == feld and d["regeln"][i]["Programm"] == k]
        if not gruppe:
            zeilen.extend(["Offen. In dieser Lesung fehlt ein zugeordneter Erstbeleg.", ""])
            continue
        zeilen.extend(["| PDF und ID | Lesart | Modellansatz | Offene Annahme |", "|---|---|---|---|"])
        for r, q in gruppe:
            url = programm["url"] + "#page=" + r["PDF"]
            ansatz = [q["Zielgruppe"], q["Bezugsgröße"]]
            if q["Wert"] != "?":
                ansatz.append(f'{q["Operator"]} · {q["Wert"]} {q["Einheit"]}')
            for spalte in ("Zeit", "Bedingung_oder_Ausnahme", "Zuständigkeit", "Finanzierung"):
                if q[spalte] != "?":
                    ansatz.append(spalte.replace("_", " ") + " · " + q[spalte])
            links = [f'[S. {r["PDF"]}]({url})']
            for t in belege(r, d["enden"], d["zusatz"]):
                seite = str(int(t.split("-")[1]))
                link = f'[S. {seite}]({programm["url"]}#page={seite})'
                if link not in links:
                    links.append(link)
            zeilen.append(f'| {" / ".join(links)} <br> `{r["ID"]}` | **{r["Art"]}** · '
                          f'{r["Lesart"]} | {" <br> ".join(ansatz)} | '
                          f'{q["Offene_Annahme"]} <br> *{q["Herleitung"]}* |')
        zeilen.append("")
    return "\n".join(zeilen)


def entscheidung(d, t, art, treffer):
    arten = {d["regeln"][i]["Art"] for i in treffer
             if d["regeln"][i]["Ankerstatus"] == "Erstlesung"}
    if art == "X":
        return "Rahmen", "Seitenregister X"
    if arten:
        return " + ".join(sorted(arten)), "Erstanker"
    kontext = d["kontext"][t]
    return kontext["Entscheidung"], kontext["Grund"]


def rueckverweise(d):
    rueck = defaultdict(list)
    for i, r in d["regeln"].items():
        for t in belege(r, d["enden"], d["zusatz"]):
            rueck[t].append(i)
    return rueck


def inventar(d, daten):
    """Das Stichprobenprotokoll bleibt unabhängig von der aktuellen Einordnung erhalten."""
    zuordnung = rueckverweise(d)
    zeilen = []
    for s in daten:
        for t in s["teile"]:
            i = t["id"]
            treffer = zuordnung[i]
            if i in d["probe"]:
                verlange(not t["signale"] and s["art"] == "Inhalt", "Stichprobe mit Signal " + i)
            art, grund = entscheidung(d, i, s["art"], treffer)
            zeilen.append([i, hashlib.sha256(t["text"].encode()).hexdigest()[:20], art, grund,
                           " ".join(treffer) or "–"])
    verlange([z[0] for z in zeilen] == list(textindex()), "Abweichende Textteile")
    return tabelle("Textteil Textkennung Entscheidung Grund Einträge", zeilen)


def lokal(d, daten):
    ziel = quelle.WURZEL / "output/forschung/programmauftrag-2025/r0"
    verlange(quelle.WURZEL / "output" in ziel.resolve().parents, "Nur lokale Ausgabe zulässig")
    ziel.mkdir(exist_ok=True, parents=True)
    # Nur die neutralen Spalten und PDF-Originale für getrennte Lesungen verwenden.
    kopf = "Programm PDF Textteil Text Entscheidung Grund Eigene_Regel_ID Feld Lesart Zielgruppe Operator Wert Einheit Bezugsgröße Zeit Ausnahme Zuständigkeit Finanzierung Annahme Bezug"
    neutral = [[s["programm"], s["seite"], t["id"], t["text"]] + [""] * (len(kopf.split())-4)
               for s in daten for t in s["teile"]]
    (ziel / "lesebogen.csv").write_text(tabelle(kopf, neutral), encoding="utf-8")
    obj = {k: d[k] for k in ["felder", "fragen", "regeln", "parameter", "enden", "zusatz"]}
    obj.update(quellen=quelle.QUELLEN, seiten=daten)
    html = (ORT / "regeln.html").read_text(encoding="utf-8")
    payload = json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c")
    (ziel / "index.html").write_text(html.replace("/*DATEN*/", payload), encoding="utf-8")
    print(ziel / "index.html")


def abgleich(datei, inhalt, schreiben):
    pfad = ORT / datei
    if schreiben:
        pfad.write_text(inhalt, encoding="utf-8")
    verlange(pfad.read_text(encoding="utf-8") == inhalt, "Abweichung in " + datei)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archiv", type=Path)
    parser.add_argument("--lokal", action="store_true")
    parser.add_argument("--inventar-schreiben", action="store_true")
    args = parser.parse_args()
    d = laden()
    index = pruefen(d)
    if args.archiv:
        daten = quelle.auswerten(args.archiv, d["felder"], d["seiten"],
                                 d["vergleiche"] + quelle.fallanker(d["befunde"]))
        verlange(quelle.inventar(daten) == (ORT.parent / "seiten.csv").read_text(encoding="utf-8"),
                 "Seiteninventar weicht ab")
        abgleich("passagen.csv", inventar(d, daten), args.inventar_schreiben)
        if args.lokal:
            lokal(d, daten)
    elif args.lokal or args.inventar_schreiben:
        parser.error("--archiv erforderlich")
    abgleich("matrix.csv", matrix(d), args.inventar_schreiben)
    abgleich("profile.md", profile(d), args.inventar_schreiben)
    if args.inventar_schreiben:
        (ORT / "profile").mkdir(exist_ok=True)
    for f in d["felder"]:
        abgleich(f"profile/{f}.md", fachprofile(d, f), args.inventar_schreiben)
    register = lesen("passagen", "Textteil")
    verlange(list(register) == list(index), "Textteilinventar unvollständig")
    rueck = rueckverweise(d)
    for t, eintrag in register.items():
        verlange(eintrag["Einträge"] == (" ".join(rueck[t]) or "–"), "Rückverweise " + t)
        soll = entscheidung(d, t, index[t][2], rueck[t])
        verlange(soll == (eintrag["Entscheidung"], eintrag["Grund"]), "Abweichende Lesart " + t)
    print(len(d["regeln"]), "Einträge,", len(d["parameter"]), "Parameterprofile,",
          len(d["probe"]), "Stichproben ohne Feldsignal")
    print(Counter(r["Ankerstatus"] for r in d["regeln"].values()))
    print(len(register), "Textteile", Counter(x["Entscheidung"] for x in register.values()))


if __name__ == "__main__":
    main()
