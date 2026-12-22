"""Abgeleiteter Arbeitsstand R0. Eingefrorene Lesungen und Urteile bleiben unverändert."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from ..zweit import abgleich as ab
else:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from zweit import abgleich as ab

ORT = Path(__file__).resolve().parent
ART = {v: k for k, v in ab.ART.items()}
OP = {"M": "Ausgestaltung klären", "E": "beibehalten", "P": "prüfen",
      "A": "ablehnen", "Z": "Ziel prüfen"}
PARAM = ("Zielgruppe Operator Wert Einheit Bezugsgröße Zeit Bedingung_oder_Ausnahme "
         "Zuständigkeit Finanzierung Offene_Annahme").split()


def sammlung(datei):
    daten = defaultdict(list)
    for x in ab.csv_lesen(ORT / datei):
        if not x["Lesart"] or len(ab.blind.aufteilen(x["Code"])) != 1:
            raise ValueError(f"Unvollständige Lesart {x}")
        daten[x["Textteil"]].append(x)
    return daten


def verketten(werte):
    return " ".join(dict.fromkeys(werte))


def grundlage():
    """Vergleich einschließlich der 77 Nachprüfungen aus den Primärdaten berechnen."""
    daten = {r["k"]: r for r in ab.vergleichen()}
    ab.schlichten(daten)
    sichtbar = ab.sichten(daten, ab.kontrolllauf(daten))
    zusatz = {k: z for k, z in sichtbar.items() if z["Vorschlag"] != "K"}
    a = ab.register(ab.R0 / "regeln.csv", "ID")
    profile = ab.register(ab.R0 / "parameter.csv", "ID")
    n = ab.register(ab.ORT / "nachtraege.csv", "ID")
    return daten, a, profile, n, zusatz


def zusammenstellen(daten, a, n):
    zuordnung = sammlung("zuweisungen.csv")
    einzel = sammlung("einzelfaelle.csv")
    if (einzel.keys() & zuordnung.keys() or not (einzel.keys() | zuordnung.keys()) <= daten.keys()
            or not {z["Textteil"] for z in n.values()} <= einzel.keys() | {"fdp-043-011", "spd-036-016"}):
        raise ValueError("Einzelfälle, Nachträge und Zuordnungen abgleichen")
    regeln = {}
    direkt = defaultdict(list)
    w = defaultdict(list)
    for k, r in daten.items():
        alt = [x for x in r["belege"] if x["Textteil"] == k and x["Art"] in ab.ART]
        ziel = r["ziel"] or r["a"]
        if k in einzel:
            teile = einzel[k]
            r["grund"] = teile[0]["Grund"]
            r["verfahren"] = "Einzelfall"
        elif k in zuordnung:
            teile = zuordnung[k]
            if ("".join(z["Code"] for z in teile) != ziel or
                    any(a[i]["Textteil"] != k for z in teile for i in z["Quellen_A"].split())):
                raise ValueError(f"Zuordnung passt nicht zum Votum {k}")
            r["verfahren"] = "Zugeordnet"
        else:
            codes = [] if ziel == "R" else ab.blind.aufteilen(ziel)
            if codes and (len(codes) != len(alt) or
                          (codes != r["links"] and (len(alt) != 1 or "W" in ziel + r["a"]))):
                raise ValueError(f"Einzelfallzuordnung fehlt {k}")
            teile = [dict(Code=c, Lesart=z["Lesart"], Quellen_A=z["ID"])
                     for c, z in zip(codes, alt)]
            r["verfahren"] = "Votum" if r["v"] else "Bestand"
        r["fassung"] = "".join(z["Code"] for z in teile)
        for nr, z in enumerate(teile, 1):
            code, refs, nn = z["Code"], z["Quellen_A"].split(), z.get("Profil_N", "")
            if any(a[i]["Programm"] != r["p"] for i in refs) or (
                    nn and (nn not in n or n[nn]["Textteil"].split("-")[0] != r["p"])):
                raise ValueError(f"Fremder Bezug {k}")
            if code[0] == "W":
                w[k].append(z)
                continue
            rid = nn or (refs[0] if len(refs) == 1 else f"K-{k}.{nr}")
            if rid in regeln:
                raise ValueError(f"Doppelte Regel {rid}")
            regeln[rid] = dict(ID=rid, Programm=r["p"], Feld=code[1:], Art=ART[code[0]],
                               Textteil=k, PDF=int(k.split("-")[1]), Quellen_A=" ".join(refs),
                               Profil_N=nn, Rolle=z.get("Rolle") or "Position", Lesart=z["Lesart"])
            for i in refs:
                direkt[i].append(rid)
    for x in ab.register(ORT / "doppelt.csv", "Nebenbeleg").values():
        alt, neu = x["Nebenbeleg"], x["Hauptregel"]
        z, haupt = regeln.pop(alt), regeln[neu]
        if any(z[f] != haupt[f] for f in ("Programm", "Feld", "Lesart")) or z["Profil_N"]:
            raise ValueError(f"Unpassende Doppelbelegung {alt}")
        for i in z["Quellen_A"].split():
            direkt[i].remove(alt)
            direkt[i].append(neu)
        r = daten[z["Textteil"]]
        r.setdefault("neben", []).append(neu)
        r["grund"] += " " + x["Grund"]
    return regeln, direkt, w


def profil(z, a, profile, n, felder):
    """Übernehme kein scheinbar präzises Profil aus einem anderen Feld oder Teilbündel."""
    quelle = z["Quellen_A"].split()
    ids = [i for i in quelle if i in profile]
    f, art = z["Feld"], ab.ART[z["Art"]]
    result = {key: "?" for key in PARAM}
    result.update(Operator=OP[art], Offene_Annahme=felder[f]["Offene_Annahme"],
                  Herleitung="Feldfrage, Einzelprüfung offen")
    if z["Profil_N"]:
        row = n[z["Profil_N"]]
        result.update({key: row[key] for key in PARAM}, Herleitung="KI-Nachtrag")
    elif len(ids) == 1 and a[ids[0]]["Lesart"] == z["Lesart"]:
        i = ids[0]
        row = profile[i]
        if a[i]["Art"] == z["Art"] and a[i]["Feld"] == f:
            result.update({key: row[key] for key in PARAM}, Herleitung=row["Herleitung"])
        elif row["Wert"] != "?" or row["Herleitung"] == "Einzellesung":
            result.update({key: row[key] for key in PARAM if key != "Operator"},
                          Herleitung="A-Angaben, neue Einordnung prüfen")
            if a[i]["Art"] == z["Art"]:
                result["Operator"] = row["Operator"]
    elif len(ids) > 1:
        result.update(Herleitung="Bündel, Teilprofile prüfen",
                      Offene_Annahme="Welche Teilwerte gehören zusammen? " + result["Offene_Annahme"])
    # Bei einer geänderten Kurzfassung nur den geprüften Zahlenkern behalten.
    if len(ids) == 1 and not z["Profil_N"] and result["Wert"] == "?" and profile[ids[0]]["Wert"] != "?":
        row = profile[ids[0]]
        for key in ["Wert", "Einheit", "Zeit", "Bezugsgröße"]:
            result[key] = row[key]
        result["Herleitung"] = "A-Zahlenkern, Neufassung prüfen"
    if z["ID"] == "gruene-z157011.1":
        result.update(Offene_Annahme="Anteil am Bruttonationaleinkommen oder am Entwicklungsbudget?",
                      Bezugsgröße="?", Bedingung_oder_Ausnahme="Bezugsgröße ungeklärt")
    if z["ID"] == "N05":
        result["Zielgruppe"] = "Straftäter, Gefährder und nicht mehr Schutzberechtigte im Syrien-Abschnitt"
    if z["Rolle"] == "Auslegung offen" and f == "MI":
        result.update(Zielgruppe="Reichweite bei Duldung offen",
                      Offene_Annahme="Schließt der Rückbezug Geduldete ein? Keine Abgänge aus der Bestandszahl ableiten.")
    if z["Rolle"] == "Auslegung offen" and art == "M":
        result.update(Offene_Annahme="Ist die Einführung vom Prüfergebnis abhängig? Beide Zustände getrennt führen.")
    return result


def verknuepfen(daten, a, regeln, direkt, w):
    """Trenne Identität, ergänzenden Beleg und bloße thematische Nähe."""
    ziele = defaultdict(set)
    bei = defaultdict(set)
    nachweis = defaultdict(set)
    for i, ids in direkt.items():
        ziele[i].update(ids)
    for rid, z in regeln.items():
        bei[z["Textteil"]].add(rid)
    for k, r in daten.items():
        for x in r["belege"]:
            nachweis[x["ID"]].add(k)
    # Explizite Ankerwechsel oder Zusammenfassungen. Nie den nächsten Satz erraten.
    for zeile in ab.csv_lesen(ORT / "bezuege.csv"):
        i = zeile["ID_A"]
        for ziel in zeile["Ziel"].split():
            ids = [ziel] if ziel in regeln else bei[ziel] if ziel in daten else direkt[ziel]
            if not ids or any(regeln[j]["Programm"] != a[i]["Programm"] for j in ids):
                raise ValueError(f"Unbelegter Verweis {i} auf {ziel}")
            ziele[i].update(ids)
    for i, x in a.items():
        if ziele[i] or x["Bezug"] != "–":
            continue
        r = daten[x["Textteil"]]
        if r["v"] == "F":
            kandidaten = {j for k in nachweis[i] for j in bei[k] if k != x["Textteil"]}
            if len(kandidaten) == 1:
                ziele[i].update(kandidaten)
    for i, x in a.items():
        if x["Bezug"] != "–" and ziele[i] and not ziele[x["Bezug"]]:
            haupt = daten[a[x["Bezug"]]["Textteil"]]
            if haupt["v"] in {"F", "R"}:
                ziele[x["Bezug"]].update(ziele[i])
    wieder = {i for liste in w.values() for z in liste for i in z["Quellen_A"].split()}
    for i, x in a.items():
        if x["Bezug"] != "–" and not ziele[i] and (i in wieder or daten[x["Textteil"]]["v"] in {"F", "R"}):
            ziele[i].update(ziele[x["Bezug"]])
    belege = defaultdict(set)
    for i, ids in ziele.items():
        for j in ids:
            belege[j].update(nachweis[i])
    for j, z in regeln.items():
        belege[j].add(z["Textteil"])
    for k, r in daten.items():
        for j in r.get("neben", []):
            belege[j].add(k)
    links = {(z["Textteil"], int(z["Nr_W"])): z["Ziel"]
             for z in ab.csv_lesen(ORT / "wiederholungen.csv")}
    for k, liste in w.items():
        for nr, x in enumerate(liste, 1):
            extra = links.pop((k, nr), None)
            ids = {extra} if extra else {j for i in x["Quellen_A"].split() for j in ziele[i]}
            if not ids or any(regeln[j]["Programm"] != daten[k]["p"] for j in ids):
                raise ValueError(f"Hauptregel fehlt bei {k} Nr. {nr}")
            for j in ids:
                belege[j].add(k)
            x["Ziele"] = sorted(ids)
    if links:
        raise ValueError(f"Überzählige Wiederholungen {links}")
    for k, row in ab.register(ORT / "mitlesen.csv").items():
        if daten[k]["v"] not in {"F", "R"}:
            raise ValueError(f"Unpassender Zusatzbeleg {k}")
        for j in row["Mitlesen"].split():
            if regeln[j]["Programm"] != daten[k]["p"]:
                raise ValueError(f"Programmwechsel {k}")
            belege[j].add(k)
    return ziele, bei, belege


def ergaenzen(daten, a, profile, n, zusatz, regeln, ziele, bei, belege):
    zus = defaultdict(list)
    notizen = defaultdict(list)
    verbindung = defaultdict(set)
    felder = ab.register(ab.R0 / "feldfragen.csv", "Feld")
    zahlen = ab.register(ab.ORT / "zahlen.csv")
    for k, x in zusatz.items():
        ids = {j for i in x["Bezug_A"].split() for j in ziele[i]}
        if k == "gruene-095-004":
            ids.update(bei["gruene-095-005"])
        if not ids:
            raise ValueError(f"Zusatzhinweis ohne Regel {k}")
        for j in ids:
            zus[j].append(k)
            notizen[j].append(x["Konsequenz"])
    # Ein Querverweis ist keine Identitätsbehauptung. Insbesondere keine
    # Übertragung der Parameter auf Nachbarregeln desselben Pakets.
    for nn, x in n.items():
        ids = {j for i in x["Bezug_A"].split() for j in ziele[i]}
        if nn in regeln:
            ids.add(nn)
        elif nn not in {"N17", "N62", "N64"} or not ids:
            raise ValueError(f"Verwaister Nachtrag {nn}")
        for j in ids:
            verbindung[j].add(nn)
            if nn not in regeln:
                notizen[j].append(nn + " · " + x["Offene_Annahme"])
                belege[j].add(x["Textteil"])
    details = ab.register(ORT / "profilfragen.csv", "ID")
    if not details.keys() <= regeln.keys():
        raise ValueError(f"Einzelprüfung ohne Bezug {details.keys() - regeln.keys()}")
    for j, z in regeln.items():
        z.update(profil(z, a, profile, n, felder))
        if j in details:
            z.update(details[j], Herleitung="Konkretisierter Modellvorschlag")
        z["Belege"] = verketten(sorted(belege[j]))
        z["Nachträge"] = verketten(sorted(verbindung[j]))
        z["Zusatzprüfung"] = verketten(zus[j])
        z["Hinweise"] = " ".join(notizen[j])
        z["Zahlenhinweis"] = " ".join(k + " · " + zahlen[k]["Lesehinweis"]
                                      for k in sorted(belege[j]) if k in zahlen)
        z["Votum"] = daten[z["Textteil"]]["v"]
        z["Verfahren"] = daten[z["Textteil"]]["verfahren"]
        z["Modelltest"] = felder[z["Feld"]]["Empfindlichkeit"]


def priorisieren(regeln, ziele, bei):
    fragen = ab.register(ORT / "fragen.csv", "Frage")
    themen = defaultdict(list)
    for f, x in fragen.items():
        if None in x or not all(x.values()) or x["Priorität"] not in {"P1", "P2", "P3"}:
            raise ValueError(f"Unvollständige Frage {f}")
        if x["Bezüge"] == "ALLE":
            if f != "Q01":
                raise ValueError("Nur Q01 ist eine globale Voraussetzung")
            continue
        for ref in x["Bezüge"].split():
            if ref.startswith("N") and x["Priorität"] != "P3":
                ids = [j for j, z in regeln.items() if ref in z["Nachträge"].split()]
            elif ref in regeln:
                ids = [ref]
            else:
                ids = ziele.get(ref) or bei.get(ref)
            if not ids:
                raise ValueError(f"Frage {f} ohne Bezug {ref}")
            for j in sorted(ids):
                if f not in themen[j]:
                    themen[j].append(f)
    for j, z in regeln.items():
        if themen[j]:
            f = min(themen[j], key=lambda q: (fragen[q]["Priorität"], q))
            z.update(Priorität=fragen[f]["Priorität"], Fragen=verketten(themen[j]),
                     Prioritätsgrund=fragen[f]["Thema"])
        elif z["Art"] in {"Ziel", "Prüfung"} and z["Wert"] == "?" and z["Rolle"] != "Auslegung offen":
            z.update(Priorität="P3", Fragen="", Prioritätsgrund="Ohne festgelegten Eingriff oder Zahlenwert")
        else:
            z.update(Priorität="P2", Fragen="", Prioritätsgrund="Vor der jeweiligen Modulrechnung klären")
    return fragen


def tabellen(daten, a, profile, n, zusatz, regeln, ziele, bei, belege, w, fragen):
    key = lambda z: (z["Priorität"], z["Fragen"] or "Z", z["Programm"], z["Textteil"], z["ID"])
    kopf = ("ID Programm Feld Art Rolle Lesart Priorität Fragen Prioritätsgrund PDF Textteil Belege "
            "Quellen_A Profil_N Nachträge Zusatzprüfung Verfahren Votum Herleitung").split()
    kopf += PARAM + ["Modelltest", "Teilwerte_A", "Hinweise", "Zahlenhinweis"]
    register = [kopf]
    pro_anker = defaultdict(set)
    for z in sorted(regeln.values(), key=key):
        for k in belege[z["ID"]]:
            pro_anker[k].add(z["ID"])
        for k in z["Zusatzprüfung"].split():
            pro_anker[k].add(z["ID"])
        # Keine Skalare aus unterschiedlich dimensionierten Teilwerten bilden.
        z["Teilwerte_A"] = ""
        if z["Wert"] == "?" and not z["Profil_N"]:
            z["Teilwerte_A"] = " | ".join(
                f"{i} · {profile[i]['Operator']} {profile[i]['Wert']} {profile[i]['Einheit']} "
                f"· {profile[i]['Bezugsgröße']} · {profile[i]['Zeit']}"
                for i in z["Quellen_A"].split() if i in profile and profile[i]["Wert"] != "?")
        register.append([z[col] for col in kopf])
    alt = [["ID_A", "Textteil", "Art_A", "Feld_A", "Votum", "Verwendung", "Regeln", "Wert_A", "Einheit_A"]]
    for i, x in a.items():
        r = daten[x["Textteil"]]
        ids = sorted(ziele[i])
        if not ids and i in profile and r["v"] not in {"K", "B0"}:
            raise ValueError(f"Erstprofil ohne Entscheidung {i}")
        art = ("Kontext" if not ids else "Teil oder Ausgangsregel" if
               any(i in regeln[j]["Quellen_A"].split() for j in ids) else "Nebenbeleg")
        if not ids and x["Bezug"] != "–":
            art = "A-Verweis aufgehoben"
        q = profile.get(i, {})
        alt.append([i, x["Textteil"], x["Art"], x["Feld"], r["v"], art, verketten(ids),
                    q.get("Wert", ""), q.get("Einheit", "")])
    spur = [["Textteil", "Votum", "Vorschlag", "Verfahren", "Zuordnung_vor_Bündelung",
             "Hauptregeln", "Mitbelege", "Nachträge", "Bearbeitung", "Prüfpriorität", "B", "Grund"]]
    for k, r in daten.items():
        andere = sorted(pro_anker[k] - bei[k])
        if bei[k]:
            stand = "Hauptstelle"
        elif andere:
            stand = "Beleg oder Kontext"
        elif r["v"] in {"R", "F"}:
            stand = "Bezug offen"
        else:
            stand = "Keine eigene Regel"
        if r["v"] in {"A1", "B1"} and not pro_anker[k]:
            raise ValueError(f"Geprüfte Auslassung fehlt {k}")
        prioritaet = min((regeln[j]["Priorität"] for j in pro_anker[k]), default="")
        if stand == "Bezug offen":
            if set(r["b"][::3]) & {"M", "P"}:
                raise ValueError(f"Fehlender Hauptbezug für Eingriff oder Prüfauftrag {k}")
            prioritaet = "P2" if r["v"] == "F" or set(r["b"][::3]) & {"A", "E"} else "P3"
        spur.append([k, r["v"], r["ziel"], r["verfahren"], r["fassung"], verketten(sorted(bei[k])),
                     verketten(andere), verketten(t["ID"] for t in r["plus"]), stand, prioritaet, r["b"], r["grund"]])
    matrix = [["Programm", "Feld", "Thema", "Positionen", *OP, "P1", "P2", "P3", "Stand", "Erstanker"]]
    gruppen = defaultdict(list)
    for z in regeln.values():
        gruppen[z["Programm"], z["Feld"]].append(z)
    for partei in sorted(ab.blind.GRUPPEN):
        for f, name in ab.FELDER.items():
            gruppe = gruppen[partei, f]
            counts = Counter(ab.ART[z["Art"]] for z in gruppe)
            prio = Counter(z["Priorität"] for z in gruppe)
            status = "Arbeitsbeleg" if gruppe else ("Nur Schulsport unter BI" if
                                                   (partei, f) == ("afd", "SP") else "Offen")
            matrix.append([partei, f, name, len(gruppe), *(counts[c] for c in OP),
                           *(prio[c] for c in ("P1", "P2", "P3")), status,
                           min((z["Textteil"] for z in gruppe), default="")])
    bindung = [["ID", "Typ", "Textteil", "Primärregel", "Regeln", "Priorität", "Fragen", "Entscheidung"]]
    for i, row in [*n.items(), *zusatz.items()]:
        nr = i in n
        feld = "Nachträge" if nr else "Zusatzprüfung"
        ids = sorted(j for j, z in regeln.items() if i in z[feld].split())
        if not ids:
            raise ValueError(f"Fehlender Änderungsbezug {i}")
        haupt = i if i in regeln else ""
        prio = regeln[haupt]["Priorität"] if haupt else min(regeln[j]["Priorität"] for j in ids)
        bindung.append([i, row["Aktion"] if nr else row["Einordnung"], row["Textteil"],
                        haupt, verketten(ids), prio,
                        verketten(sorted({q for j in ids for q in regeln[j]["Fragen"].split()})),
                        row["Offene_Annahme"] if nr else row["Konsequenz"]])
    return {"register.csv": register, "herkunft.csv": alt, "spur.csv": spur,
            "matrix.csv": matrix, "aenderungen.csv": bindung}


def erstellen():
    daten, a, p, n, zus = grundlage()
    regeln, direkt, w = zusammenstellen(daten, a, n)
    ziele, bei, belege = verknuepfen(daten, a, regeln, direkt, w)
    ergaenzen(daten, a, p, n, zus, regeln, ziele, bei, belege)
    fragen = priorisieren(regeln, ziele, bei)
    return tabellen(daten, a, p, n, zus, regeln, ziele, bei, belege, w, fragen)


def ansicht(tab):
    import json
    bogen = ab.original(ab.register(ab.R0 / "passagen.csv"))
    inhalt = dict(tab=tab, felder=ab.FELDER, fragen=ab.register(ORT / "fragen.csv", "Frage"),
                  texte={k: x["Text"] for k, x in bogen.items()})
    text = json.dumps(inhalt, ensure_ascii=False).replace("<", "\\u003c")
    vorlage = (ORT / "ansicht.html").read_text(encoding="utf-8")
    ziel = ab.LOKAL / "konsens/index.html"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(vorlage.replace("__DATEN__", text), encoding="utf-8")
    print(ziel)


def pruefen(schreiben=False, lokal=False):
    tabellen = erstellen()
    for name, zeilen in tabellen.items():
        inhalt = ab.export.tabelle(zeilen)
        pfad = ORT / name
        if schreiben:
            pfad.write_bytes(inhalt)
        if pfad.read_bytes() != inhalt:
            raise ValueError(f"{name} weicht ab")
        print(name, len(zeilen)-1)
    if lokal:
        ansicht(tabellen["register.csv"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true", help="Fünf abgeleitete Tabellen neu schreiben")
    parser.add_argument("--lokal", action="store_true", help="Private Filteransicht mit Originaltexten erzeugen")
    args = parser.parse_args()
    pruefen(args.schreiben, args.lokal)
