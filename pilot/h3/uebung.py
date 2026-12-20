"""Kritische Korrektur in einem frischen, isolierten Testbestand."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from pilot.b1.kern import brutto, wochenplan


ID = "H3-UEBUNG-01"
STATUS = "Nur Korrekturprobe. Gesperrt."
WARNUNG = "Zurückgezogen. Fehler im Stundensatz mit Vorzeichenwechsel. Keine Freigabe."
KETTE = {
    "quelle.json": [],
    "basis.json": ["quelle.json"],
    "betreuung.json": [],
    "parameter.json": ["quelle.json"],
    "monat.json": ["parameter.json", "quelle.json"],
    "differenz.json": ["monat.json", "basis.json"],
    "ansicht.html": ["differenz.json"],
    "export.csv": ["differenz.json"],
}
QUELLE = {"art": "Erfundener Einzeljob", "monat": "2027-01",
          "basis_cent_pro_stunde": 1700, "basis_minuten": 4800,
          "variante_cent_pro_stunde": 1780, "variante_minuten": 4560}


def check(ok, text):
    if not ok:
        raise ValueError("H3 · " + text)


def dump(daten):
    return (json.dumps(daten, sort_keys=True, ensure_ascii=False, indent=2, allow_nan=False)
            + "\n").encode("utf-8")


def betroffen(start, graph):
    """Alle Nachfolger einschließlich der beanstandeten Datei bestimmen."""
    check(start in graph and all(set(eltern) <= graph.keys() for eltern in graph.values()),
          "Nicht auflösbare Verweiskette")
    erreicht, erledigt = {start}, set()
    while len(erledigt) < len(graph):
        frei = {k for k, eltern in graph.items() if set(eltern) <= erledigt} - erledigt
        check(frei, "Zyklus in der Verweiskette")
        erreicht.update(k for k in frei if erreicht.intersection(graph[k]))
        erledigt.update(frei)
    return sorted(erreicht)


def dateien(ort):
    bestand = {}
    for p in ort.rglob("*"):
        check(not p.is_symlink(), "Verknüpfungen sind keine Prüfdateien")
        if not p.is_dir():
            check(p.is_file(), "Unerwarteter Dateityp")
            bestand[p.relative_to(ort).as_posix()] = p.read_bytes()
    return bestand


def summen(bestand):
    return {k: sha256(v).hexdigest() for k, v in sorted(bestand.items())}


def handprobe(ort, alt):
    """Sollwerte unabhängig vom Rechenweg für alle Formate."""
    stand = "V1" if alt else "V2"
    root = ort / stand
    betrag, delta = (142880, 6880) if alt else (135280, -720)
    nachweis = json.loads((root / "differenz.json").read_bytes())
    check(nachweis["delta_cent"] == delta and nachweis["variante_cent"] == betrag
          and nachweis["basis_cent"] == 136000, "Handrechnung verletzt")
    check(f"{delta:+d} Cent" in (root / "ansicht.html").read_text(encoding="utf-8"),
          "Ansicht abweichend")
    zeile = (root / "export.csv").read_text(encoding="utf-8").splitlines()[-1]
    check(zeile == f"{stand},136000,{betrag},{delta},gesperrt", "CSV abweichend")
    return nachweis


def ausgeben(ort, version, satz):
    ziel = ort / version
    ziel.mkdir()
    quelle = json.loads((ort / "quelle.json").read_bytes())
    basis = json.loads((ort / "basis.json").read_bytes())["cent"]
    parameter = {"fassung": version, "cent_pro_stunde": satz, "status": STATUS}
    (ziel / "parameter.json").write_bytes(dump(parameter))
    wert = json.loads((ziel / "parameter.json").read_bytes())["cent_pro_stunde"]
    monat = brutto(wert, quelle["variante_minuten"])
    (ziel / "monat.json").write_bytes(dump({"fassung": version, "cent": monat, "status": STATUS}))
    variante = json.loads((ziel / "monat.json").read_bytes())["cent"]
    (ziel / "differenz.json").write_bytes(dump({"fassung": version, "basis_cent": basis,
        "variante_cent": variante, "delta_cent": variante - basis, "status": STATUS}))
    delta = json.loads((ziel / "differenz.json").read_bytes())["delta_cent"]
    html = (f'<!doctype html><html lang="de"><meta charset="utf-8"><title>{ID}</title>'
            f'<h1>{version} · {STATUS}</h1><p>Änderung Monatsbrutto {delta:+d} Cent</p></html>\n')
    csv = f"fassung,basis_cent,variante_cent,delta_cent,status\n{version},{basis},{variante},{delta},gesperrt\n"
    (ziel / "ansicht.html").write_bytes(html.encode("utf-8"))
    (ziel / "export.csv").write_bytes(csv.encode("utf-8"))


def warnung(name, ersatz=None):
    text = {"vorgang": ID, "status": WARNUNG, "prueffassung": ersatz}
    if name.endswith(".json"):
        return dump(text)
    if name.endswith(".csv"):
        return f"vorgang,status,prueffassung\n{ID},{WARNUNG},{ersatz or ''}\n".encode("utf-8")
    link = f'<p><a href="{ersatz}">Gesperrte Prüffassung V2</a></p>' if ersatz else ""
    return (f'<!doctype html><html lang="de"><meta charset="utf-8"><title>{ID}</title>'
            f'<h1>{WARNUNG}</h1>{link}</html>\n').encode("utf-8")


def durchlauf(ort):
    """Nur intern im leeren Testordner ausführen. Alte Werte zuerst sperren."""
    check(not any(ort.iterdir()), "Testordner belegt")
    (ort / "quelle.json").write_bytes(dump(QUELLE))
    basis = brutto(QUELLE["basis_cent_pro_stunde"], QUELLE["basis_minuten"])
    (ort / "basis.json").write_bytes(dump({"cent": basis, "status": STATUS}))
    woche = wochenplan([[(480, 900)]] * 5 + [[], []], [[(420, 840)]] * 5 + [[], []])
    check(woche["luecke"] == 300, "Kontrollfall Betreuung")
    (ort / "betreuung.json").write_bytes(dump({"status": STATUS, **woche}))
    ausgeben(ort, "V1", 1880)
    alt = handprobe(ort, True)
    vorher = summen(dateien(ort))
    fehler = json.loads((ort / "V1/parameter.json").read_bytes())["cent_pro_stunde"]
    soll = QUELLE["variante_cent_pro_stunde"]
    check(fehler != soll, "Absichtlicher Übertragungsfehler fehlt")
    treffer = betroffen("parameter.json", KETTE)
    stabil = sorted(set(KETTE) - set(treffer))
    check(set(vorher) == set(stabil) | {"V1/" + k for k in treffer}, "Reichweite ungeklärt")
    for k in treffer:
        (ort / "V1" / k).write_bytes(warnung(k))
    gesperrt = dateien(ort)
    check(all(gesperrt["V1/" + k] == warnung(k) for k in treffer), "Rückzug fehlgeschlagen")
    ausgeben(ort, "V2", soll)
    neu = handprobe(ort, False)
    check(alt["delta_cent"] > 0 > neu["delta_cent"], "Vorzeichenwechsel fehlt")
    for k in treffer:
        (ort / "V1" / k).write_bytes(warnung(k, "../V2/" + k))
    bestand = dateien(ort)
    nachher = summen(bestand)
    check(all(vorher[k] == nachher[k] == sha256(gesperrt[k]).hexdigest() for k in stabil),
          "Unbetroffene Daten verändert")
    check(set(nachher) == set(vorher) | {"V2/" + k for k in treffer}, "Ausgaben unvollständig")
    check(all(bestand["V1/" + k] == warnung(k, "../V2/" + k) for k in treffer),
          "Warnung am alten Pfad fehlt")
    return {"id": ID, "stand": "2026-12-20", "art": "Isolierte Übung", "schwere": "kritisch",
            "anlass": "Absichtlich falsch übernommener Stundensatz", "warnung": WARNUNG,
            "erwartung_delta_cent": -720, "fehler_cent_pro_stunde": fehler, "soll_cent_pro_stunde": soll,
            "abhaengigkeiten": {k: list(v) for k, v in KETTE.items()}, "betroffen": treffer, "unveraendert": stabil,
            "zurueckgezogen": alt, "prueffassung": neu, "test": "B1, Handwerte, JSON, HTML und CSV",
            "sha256_vorher": vorher, "sha256_rueckzug": summen(gesperrt), "sha256_nachher": nachher,
            "fachvotum": None, "dissens": None, "entscheidung": None, "freigabe": False}


def probe():
    with TemporaryDirectory(prefix="dd-h3-") as temp:
        ort = Path(temp)
        beleg = durchlauf(ort)
        return beleg, dateien(ort)
