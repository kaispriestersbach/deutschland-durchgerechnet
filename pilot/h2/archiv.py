"""Nur Leervorlagen und reproduzierbare Kunstreihen. Keine amtlichen Daten einlesen."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

from pilot.f5 import h2 as f5
from pilot.f5.h2 import fordere, kennung
from pilot.h2.auswertung import MODELLE, TESTS, je_gruppe, revision

ROOT = Path(__file__).resolve().parents[2]
ARTEN = ("vorlage", "probe")
STUFEN = ("eingang", "abgabe", "erstwerte", "erstpruefung", "revision")
TESTGRENZEN = {
    "MAE": {"toleranz": 1, "mindestdifferenz": 0.5},
    "BIAS": {"toleranz": 0.5, "mindestdifferenz": 0},
    "DECKUNG": {"toleranz": 0.15, "mindestdifferenz": 0},
    "BREITE": {"toleranz": 5, "mindestdifferenz": 0.5},
}


def kunstreihe(p):
    reihen = {g: {f"{j}-{q[-2:]}": j - 1900 + 10*i + z for j in range(2008, 2029)
                  for z, q in enumerate(p["quartale"])} for i, g in enumerate(p["gruppen"])}
    return {"art": "Kunstreihe", "basis": f5.BASIS, "tabelle": p["tabelle"], "methodenbruch": False,
            "verfuegbar": datetime.fromisoformat("2028-11-29T12:00+01:00"),
            "archiviert": datetime.fromisoformat("2028-11-30T20:00+01:00"), "reihen": reihen}


def kunstwerte(p, stufe):
    # Ausschließlich frei konstruierte Rechenfälle, unabhängig vom Prognoseergebnis.
    verschiebung = ((0, 0, 0), (0, 3, -3), (2, 2, 2))
    spaeter = stufe == "revision"
    return {g: {q: {"art": "Kunstreihe", "basis": f5.BASIS, "tabelle": p["tabelle"],
                    "stufe": stufe, "gruppe": g, "quartal": q,
                    "bekannt": datetime.fromisoformat("2030-09-30T09:00+02:00" if spaeter else
                                ("2029-05-30T09:00+02:00", "2029-08-30T09:00+02:00",
                                 "2029-11-30T09:00+01:00")[z]),
                    "wert": 129 + 10*i + z + verschiebung[i][z] - int(spaeter and z == 1)}
                for z, q in enumerate(p["quartale"])} for i, g in enumerate(p["gruppen"])}


def berechne(p, paket, stufe, erstlauf=None):
    werte = kunstwerte(p, stufe)
    datum = "2030-03-31" if stufe == "pruefstichtag" else "2030-09-30"
    lauf = f5.testvergleich(p, paket, kennung(paket), stufe,
                             datetime.fromisoformat(datum+"T12:00+02:00"), werte,
                             erstlauf, kennung(erstlauf) if erstlauf else None)
    ist = {g: {q: x["wert"] for q, x in reihe.items()} for g, reihe in werte.items()}
    ausgabe = je_gruppe(p, paket["prognosen"], ist, TESTGRENZEN)
    for g, r in ausgabe.items():
        fordere({**r["guete"], "freigabe": False} == lauf["auswertung"][g], "F5-Abgleich")
    return lauf, ausgabe


def inhalte(d, art):
    """Erzeugt getrennte Unterlagen je Verfahrensstufe. Vorlagen haben keine Messwerte."""
    fordere(art in ARTEN, "Nur Vorlage und Rechenprobe")
    p = d["h2"]["plan"]
    probe = art == "probe"
    grenzen = TESTGRENZEN if probe else d["grenzen"]
    formular = {"tabelle": p["tabelle"], "basis": f5.BASIS, "originaldatei": None,
                "original_sha256": None, "verfuegbar": None, "abruf": None, "einheit": "Indexpunkte",
                "quelle": d["quelle"], "methodenpruefung": None, "nutzungsrecht": None}
    eingang = {**formular, "reihen": {g: {f"{j}-{q[-2:]}": None for j in range(2008, 2029)
                                        for q in p["quartale"]} for g in p["gruppen"]}}
    if probe:
        daten = kunstreihe(p)
        eingang = {k: v.isoformat() if isinstance(v, datetime) else v for k, v in daten.items()}
    yield {"plan": {"plan": p, "grenzen": grenzen, "quellstand": d["sha256"],
                    "nachtest": d["nachtest"]}, "ursprungsdaten": eingang}

    if probe:
        paket = f5.testabgabe(p, daten, datetime.fromisoformat("2028-12-10T12:00+01:00"))
        fordere(kennung(eingang) == paket["eingang_sha256"], "Falsche Eingangsfassung")
    modelle = {m: {g: {q: paket["prognosen"][g][q][m] if probe else [None]*3
                       for q in p["quartale"]} for g in p["gruppen"]} for m in MODELLE}
    yield {**modelle, "hinterlegung": {"abgegeben": False, "externer_zeitbeleg": None,
           "ursprungsdaten_sha256": kennung(eingang), "modell_sha256": kennung(modelle),
           "testpaket_sha256": kennung(paket) if probe else None,
           "testzeit": paket["zeit"] if probe else None}}

    def zellen(stufe):
        if not probe:
            return {g: {q: {**formular, "gruppe": g, "quartal": q, "stufe": stufe, "wert": None}
                        for q in p["quartale"]} for g in p["gruppen"]}
        return {g: {q: {**x, "bekannt": x["bekannt"].isoformat()} for q, x in reihe.items()}
                for g, reihe in kunstwerte(p, stufe).items()}

    erst = zellen("pruefstichtag")
    yield {f"erstwert-{q}": {g: erst[g][q] for g in p["gruppen"]} for q in p["quartale"]}
    protokoll = {"schock": None, "zeitpunkt": None, "beleg": None, "vor_abgabe_bekannt": None,
                 "erwartete_richtung": None, "datenfehler": None, "modellfehler": None,
                 "kausalzuordnung": None, "votum": None}
    erste = zweite = aenderung = None
    if probe:
        lauf, erste = berechne(p, paket, "pruefstichtag")
        fordere(lauf["zellen"] == erst, "Erstwerte stimmen nicht mit der Auswertung überein")
    yield {"erstauswertung": erste, "ursachenprotokoll": protokoll}

    stand = zellen("revision")
    if probe:
        revision_lauf, zweite = berechne(p, paket, "revision", lauf)
        fordere(revision_lauf["zellen"] == stand, "Revision stimmt nicht mit der Auswertung überein")
        aenderung = revision(p, erste, zweite)
    yield {"revisionsdaten": stand, "revisionsauswertung": zweite,
           "aenderung": aenderung, "nacharbeit": {"pruefplan": d["nachtest"],
           "alte_kennung": None, "neue_kennung": None, "verantwortung": None,
           "korrigierte_aussage": None, "freigabe": False}}


def bytes_json(d):
    return (json.dumps(d, ensure_ascii=False, allow_nan=False, sort_keys=True, indent=2)+"\n").encode()


def dateien(d, art, bis):
    fordere(bis in STUFEN, "Stufe fehlt")
    vorher = None
    ausgabe = {}
    for i, (stufe, teile) in enumerate(zip(STUFEN, inhalte(d, art)), 1):
        header = {"art": art, "stufe": stufe, "fassung": d["fassung"],
                  "hinweis": "Künstliche Rechenprobe" if art == "probe" else "Leeres Arbeitsformular",
                  "echte_abgabe": False, "zeitbeglaubigung": None}
        dateien = {f"{i:02d}-{name}.json": bytes_json({**header, "inhalt": x}) for name, x in teile.items()}
        manifest = {**header, "vorgaenger_sha256": vorher,
                    "sha256": {k: sha256(v).hexdigest() for k, v in dateien.items()}}
        roh = bytes_json(manifest)
        vorher = sha256(roh).hexdigest()
        ausgabe.update(dateien)
        ausgabe[f"{i:02d}-bestand.json"] = roh
        if stufe == bis:
            break
    return ausgabe, vorher


def pfad(ziel):
    ort = Path(ziel).absolute()
    fordere(not ort.is_symlink() and ort.resolve() != ROOT and ROOT not in ort.resolve().parents,
            "Neues externes Verzeichnis erforderlich")
    return ort


def abgleich(d, ziel, erwartet=None):
    ort = pfad(ziel)
    fordere(ort.is_dir(), "Archiv fehlt")
    namen = {f.name for f in ort.iterdir()}
    nr = sum(f"{i:02d}-bestand.json" in namen for i in range(1, len(STUFEN)+1))
    fordere(nr > 0, "Kein gültiger Bestand")
    bis = STUFEN[nr-1]
    for art in ARTEN:
        soll, letzte = dateien(d, art, bis)
        if set(soll) == namen and all(not (ort/k).is_symlink() and (ort/k).is_file()
                and (ort/k).stat().st_size == len(v) and (ort/k).read_bytes() == v
                for k, v in soll.items()):
            fordere(erwartet is None or erwartet == letzte, "Andere Archivstufe oder abweichende Kennung")
            return {"art": art, "bis": bis, "dateien": len(soll), "letzte_sha256": letzte,
                    "zeitbeglaubigung": None, "freigabe": False}
    raise ValueError("H2 · Dateibestand oder Neuberechnung abweichend")


def anlegen(d, ziel, art, bis):
    ort = pfad(ziel)
    dateien_neu, _ = dateien(d, art, bis)
    ort.mkdir(mode=0o700, exist_ok=False)
    for k, v in dateien_neu.items():
        with (ort/k).open("xb") as f:
            f.write(v)
    return abgleich(d, ort)


def weiter(d, ziel):
    """Nur eine unveränderte Kunstprobe um einen Schritt erweitern."""
    alt = abgleich(d, ziel)
    nr = STUFEN.index(alt["bis"])+1
    fordere(alt["art"] == "probe" and nr < len(STUFEN), "Keine fortsetzbare Rechenprobe")
    dateien_alt, _ = dateien(d, "probe", alt["bis"])
    dateien_neu, _ = dateien(d, "probe", STUFEN[nr])
    for k, v in dateien_neu.items():
        if k not in dateien_alt:
            with (pfad(ziel)/k).open("xb") as f:
                f.write(v)
    return abgleich(d, ziel)
