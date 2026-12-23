"""Baue und prüfe die Auslegung der P1-Fragen aus dem unveränderten R0-Register."""
import argparse
from datetime import date
from decimal import Decimal
import json
from pathlib import Path

if __package__:
    from ..zweit import abgleich as ab
    from . import proben
else:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from zweit import abgleich as ab
    import proben


ORT = Path(__file__).resolve().parent
KONSENS = ORT.parent / "konsens"
STAMM = ORT.parents[3]
QUELLEN = STAMM / "pilot/a2/register.json"


def lesen(name, key="Frage", optional=()):
    daten = ab.register(ORT / (name + ".csv"), key)
    for i, z in daten.items():
        if None in z or any(not v for k, v in z.items() if k not in optional):
            raise ValueError(f"{name} · unvollständiger Datensatz {i}")
    return daten


def zuordnung(regeln, faelle):
    """Jede Kombination aus Frage und P1-Position genau einmal, Q01 global."""
    erwartet = {(i, q) for i, r in regeln.items() if r["Priorität"] == "P1"
                for q in r["Fragen"].split()}
    result = {}
    for key, f in faelle.items():
        q = f["Frage"]
        if not key.startswith(q + ".") or not f["Regeln"].split():
            raise ValueError(f"Falsche Zuordnung {key}")
        for i in f["Regeln"].split():
            if (i, q) in result or (i, q) not in erwartet:
                raise ValueError(f"Unerwartete oder doppelte Zuordnung {key}, {i}")
            result[i, q] = key
        for i in f["Mitlesen"].split():
            if i not in regeln or regeln[i]["Priorität"] == "P1":
                raise ValueError(f"Ungültiger Zusatzverweis {i}")
    if erwartet != result.keys():
        raise ValueError(f"Auslegungen fehlen {erwartet - result.keys()}")
    return result


def deutsch(w):
    try:
        zahl = Decimal(w)
    except ArithmeticError:
        return w
    return format(zahl, ",f").replace(",", " ").replace(".", ",").replace(" ", ".")


def pruefe_proben(faelle, ergebnisse):
    if faelle.keys() != ergebnisse.keys():
        raise ValueError("Prüfungen unvollständig")
    for q, werte in ergebnisse.items():
        if len(werte) != 2:
            raise ValueError(f"{q} · genau zwei Varianten erforderlich")
        for v, ist in zip(("A", "B"), werte):
            soll = faelle[q]["Soll_" + v]
            if (ist != soll if isinstance(ist, str) else ist != Decimal(soll)):
                raise ValueError(f"{q} · {v} erwartet {soll}, erhalten {ist}")


def daten():
    a2 = json.loads(QUELLEN.read_text(encoding="utf-8"))
    if a2["informationsschluss"] != proben.SCHLUSS.isoformat():
        raise ValueError("Abweichender Informationsschluss")
    fragen = {k: v for k, v in ab.register(KONSENS / "fragen.csv", "Frage").items()
              if v["Priorität"] == "P1"}
    regeln = ab.register(KONSENS / "register.csv", "ID")
    fragen_neu = lesen("entscheidungen")
    if fragen.keys() != fragen_neu.keys() or fragen["Q01"]["Bezüge"] != "ALLE":
        raise ValueError("Fragen und Geltung prüfen")
    for q, z in fragen_neu.items():
        if not set(z["Anschluss"].split()) <= fragen.keys():
            raise ValueError(f"Fehlender Anschluss {q}")
        fragen[q].update(z)
    faelle = lesen("auslegungen", "Fall", ("Mitlesen",))
    index = zuordnung(regeln, faelle)
    if {z["Frage"] for z in faelle.values()} != fragen.keys() - {"Q01"}:
        raise ValueError("Unvollständige Themenabdeckung")
    pfad = lesen("pfad", "Jahr")
    fund = lesen("belege", "ID")
    pruefe_pfad(pfad, fund)
    tests = lesen("proben")
    pruefe_proben(tests, proben.szenarien(regeln, pfad))
    if fragen.keys() != tests.keys():
        raise ValueError("Beispiel fehlt")
    return fragen, regeln, faelle, index, tests, a2["programme"], pfad, fund


def pruefe_pfad(pfad, fund):
    quellen = {
        "Herkunft": ("B01", "Annahme letzte Rate", "Szenario"),
        "Tarifquelle": ("B02 B03", "Fortgeltung B02", "Szenario"),
        "Lohnquelle": ("B04", "Kommissionspfad", "Szenario"),
    }
    for jahr, zeile in pfad.items():
        for feld, erlaubt in quellen.items():
            if zeile[feld] not in erlaubt:
                raise ValueError(f"Unbekannte Quelle {jahr} {feld}")
            for name in zeile[feld].split():
                if name.startswith("B") and (name not in fund or
                        date.fromisoformat(fund[name]["Datum"]) > proben.SCHLUSS):
                    raise ValueError(f"Unbelegter Ausgangswert {jahr} {name}")


def konten():
    rows = [z for variante in ("Offen", "Steuer", "Kürzung", "Kredit")
            for z in proben.deckung(proben.muster(), variante)]
    return [list(rows[0])] + [list(z.values()) for z in rows]


def fortschreibung(pfad, regeln):
    werte = list(proben.fortschreibung(pfad, Decimal(regeln["afd-49.1"]["Wert"])))
    return [list(werte[0])] + [[format(v, ".2f") if isinstance(v, Decimal) else v
                              for v in z.values()] for z in werte]


def belegseite(r, programme):
    p = programme[r["Programm"]]
    seiten = [int(r["PDF"])]
    for anker in r["Belege"].split():
        programm, seite, _ = anker.split("-")
        if programm != r["Programm"]:
            raise ValueError(f"Fremder Textbeleg {anker}")
        if int(seite) not in seiten:
            seiten.append(int(seite))
    return ", ".join(f'[{r["ID"]} · {p["name"]} S. {s}]({p["url"]}#page={s})'
                     if i == 0 else f'[S. {s}]({p["url"]}#page={s})'
                     for i, s in enumerate(seiten))


def frageblatt(q, f, faelle, regeln, t, programme):
    lines = [f'# {q} · {f["Thema"]}', "",
             '[Übersicht](../README.md) · [Referenz und Finanzierung](../Rahmen.md) · '
             '[Alle Regeln](../positionen.csv) · Arbeitsvorschlag ohne fachliche Freigabe', "",
             f'**{f["Entscheidung"]}** {f["Folge"]}', "",
             f'**Arbeitsregel** · {f["Arbeitsregel"]}', "",
             f'**Annahmen** · {f["Annahmen"]}', "",
             f'**Benötigte Daten** · {f["Datenbedarf"]}', "",
             '## Synthetische Gegenprobe', "", t["Eingabe"] + ".", "",
             "| Variante | " + t["Einheit"] + " |", "|---|---:|",
             *[f'| {t["Variante_" + l]} | {deutsch(t["Soll_" + l])} |' for l in "AB"], "",
             t["Deutung"], "", f'**Weitere Prüfung** · {f["Gegenprobe"]}', "",
             f'**Abnahme** · {f["Abnahme"]} {f["Sperre"]}', "",
             f'Arbeitspakete {f["Paket"]} · Mitprüfen ' +
             " · ".join(f"[{j}]({j}.md)" for j in f["Anschluss"].split()), ""]
    if q == "Q01":
        lines += ["Gilt für sämtliche 10.309 Positionen. [Quellenstand je Programm](../fassungen.csv) · "
                  "[Jahrespfad](../pfad.csv) · [Indexvarianten](../fortschreibung.csv) · "
                  "[Externe Belege](../belege.csv)", ""]
    if q == "Q02":
        lines += ["[Konten nach Ebene und Jahr](../konten.csv) · [Finanzierungswege](../Rahmen.md)", ""]
    for k, x in faelle.items():
        if x["Frage"] != q:
            continue
        lines += [f'## {k} · {x["Programmkern"].rstrip(".")}', "",
                  f'**Modellvorschlag** · {x["Modellvorschlag"]}', "",
                  f'**Zeitansatz** · {x["Zeitansatz"]}', "",
                  f'**Vorgeschlagene Buchung** · {x["Buchungsweg"]}', "",
                  f'**Offen** · {x["Offen_und_Varianten"]}', "",
                  f'**Messgröße** · {x["Messgröße"]}', ""]
        for spalte, label in (("Regeln", "P1"), ("Mitlesen", "Ergänzend")):
            links = [belegseite(regeln[i], programme) for i in x[spalte].split()]
            if links:
                lines += [label + " · " + " · ".join(links), ""]
    return ("\n".join(lines).rstrip() + "\n").encode()


def dateien(werte):
    fragen, regeln, faelle, index, tests, programme, pfad, fund = werte
    ergebnis = {f"fragen/{q}.md": frageblatt(q, f, faelle, regeln, tests[q], programme)
                for q, f in fragen.items()}
    tab = [["Regel", "Programm", "PDF", "Anker", "Belege", "Art", "Lesart", "Fragen", "Fälle",
            "Wert_im_Register", "Zeit_im_Register", "Finanzierung_im_Register",
            "Modellvorschlag", "Zeitansatz", "Buchungsweg", "Offen_und_Varianten", "Messgröße", "Fachstatus"]]
    for i, r in regeln.items():
        if r["Priorität"] != "P1":
            continue
        keys = [index[i, q] for q in r["Fragen"].split()]
        tab.append([i, r["Programm"], r["PDF"], r["Textteil"], r["Belege"], r["Art"], r["Lesart"],
                    "Q01 " + r["Fragen"], " ".join(keys), r["Wert"], r["Zeit"], r["Finanzierung"],
                    *[" | ".join(k + " · " + faelle[k][feld] for k in keys)
                      for feld in ("Modellvorschlag", "Zeitansatz", "Buchungsweg", "Offen_und_Varianten", "Messgröße")], "offen"])
    fassungen = [["Programm", "Beschluss_oder_Vorstellung", "PDF_erstellt", "Archivabruf",
                  "Erstverfügbarkeit", "SHA256", "Herkunft"]]
    for p in programme.values():
        fassungen.append([p["name"], p["datum"], p["pdf_erstellt"], p["abruf"],
                          p["erstverfuegbarkeit_datei"] or "offen", p["sha256"], p["url"]])
    for name, t in (("konten", konten()), ("positionen", tab), ("fassungen", fassungen),
                    ("fortschreibung", fortschreibung(pfad, regeln))):
        ergebnis[name + ".csv"] = ab.export.tabelle(t)
    return ergebnis


def ansicht(werte):
    fragen, regeln, faelle, index, tests, programme, pfad, fund = werte
    bogen = ab.original(ab.register(ab.R0 / "passagen.csv"))
    ids = {i for i, q in index} | {i for f in faelle.values() for i in f["Mitlesen"].split()}
    auswahl = {}
    texte = {}
    for i in sorted(ids):
        r = regeln[i]
        auswahl[i] = {k: r[k] for k in ("Programm", "PDF", "Art", "Lesart", "Textteil",
                                           "Belege", "Wert", "Zeit", "Finanzierung", "Herleitung")}
        for k in r["Belege"].split():
            texte[k] = bogen[k]["Text"]
    geld = konten()
    data = dict(fragen=fragen, regeln=auswahl, faelle=faelle, tests=tests, texte=texte,
                pfad=pfad, fund=fund, programme=programme,
                konten=[dict(zip(geld[0], row)) for row in geld[1:]])
    vorlage = (ORT / "ansicht.html").read_text(encoding="utf-8")
    ziel = ab.LOKAL / "p1/index.html"
    ziel.parent.mkdir(parents=True, exist_ok=True)
    inhalt = json.dumps(data, ensure_ascii=False, default=str).replace("<", "\\u003c")
    ziel.write_text(vorlage.replace("__DATEN__", inhalt), encoding="utf-8")
    print(ziel)


def pruefen(schreiben=False, lokal=False):
    werte = daten()
    produkt = dateien(werte)
    for datei, inhalt in produkt.items():
        ort = ORT / datei
        if schreiben:
            ort.parent.mkdir(parents=True, exist_ok=True)
            ort.write_bytes(inhalt)
        if ort.read_bytes() != inhalt:
            raise ValueError(f"Abweichung bei {datei}")
    if lokal:
        ansicht(werte)
    fragen, regeln, faelle, index = werte[:4]
    print(f"P1 · {len(fragen)} Fragen, {len(faelle)} Fälle, "
          f"{len({i for i, q in index})} Positionen und {len(index)} Zuordnungen geprüft.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--schreiben", action="store_true", help="Frageblätter und abgeleitete Tabellen erstellen")
    cli.add_argument("--lokal", action="store_true", help="Lokale Ansicht mit Originalstellen erzeugen")
    args = cli.parse_args()
    pruefen(args.schreiben, args.lokal)
