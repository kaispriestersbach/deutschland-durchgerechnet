"""Verifizierter synthetischer Leerlauf ohne freie Modellparameter."""

from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import platform
import tomllib

from .modelle import Arm, Ergebnis, FehlenderWert, Lauf, Nachweis, Vergleich
from .yaml_io import lesen

PROJEKT = Path(__file__).resolve().parents[1]
ROOT = PROJEKT.parents[1]
BEISPIEL = PROJEKT / "beispiele/v1/lauf.yaml"
QUELLEN = {
    "pilot/a4/beispiele/v1/lauf.yaml": "ac6c0b61056e78aa93a9bcebfa971fb7fb96edb3eeb38ef0bec3635b373d945b",
    "pilot/a1/plan.json": "e0fc1e9d48c32e8e3fca03bec112eea53481517b758b25a5b2cbd7279300040e",
    "pilot/a1/referenzen.json": "5364f5d5a43c5344b49de0f5f4c69615f5e4995050ae834bbf4aa86b0c669875",
    "forschung/p09/vertrag.json": "e601d58141afb79e4828f06ce0efdf078e3a973be4a469939190f3e9446d923c",
    "forschung/p10/matrix.json": "9b2eb53c5819dc4f7f2ed984430e3f0ab22c30489cbcad5dac6c78aea16cb08a",
    "forschung/p12/entscheidung.json": "6773e50ee45ad71197c3a4f2f0b50d7fd7bb39f32416266f9b169e3c8fad61b0",
}


def _kanonisch(modell):
    return json.dumps(modell.model_dump(mode="json", warnings="error"), ensure_ascii=False,
                      sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def _eingang(lauf: Lauf) -> Lauf:
    # Auch verschachtelte Listen und model_copy(update=...) erneut prüfen.
    aktuell = Lauf.model_validate(lauf)
    if _kanonisch(aktuell) != _kanonisch(Lauf.model_validate(lesen(BEISPIEL))):
        raise ValueError("Keine passenden Nachweise für diesen abweichenden Lauf")
    return aktuell


def laden(pfad: Path | str = BEISPIEL) -> Lauf:
    """Nur die mitgelieferte synthetische Eingabe zulassen."""
    pfad = Path(pfad)
    if pfad.is_symlink() or pfad.resolve() != BEISPIEL:
        raise ValueError("Nur beispiele/v1/lauf.yaml erlaubt. Keine externen oder geschützten Eingaben.")
    _belege()
    return _eingang(Lauf.model_validate(lesen(pfad)))


def _belege():
    hashes = {}
    daten = {}
    for name, erwartet in QUELLEN.items():
        quelle = ROOT / name
        if not quelle.is_file() or quelle.resolve() != quelle:
            raise ValueError(f"Quelle fehlt oder ist verlinkt · {name}")
        raw = quelle.read_bytes()
        hashes[name] = sha256(raw).hexdigest()
        if hashes[name] != erwartet:
            raise ValueError(f"Geänderte Quelle oder anderer Prüfstand · {name}")
        if name.endswith(".json"):
            daten[quelle.stem] = json.loads(raw)
    for datei in [PROJEKT / "uv.lock", PROJEKT / "pyproject.toml", *sorted((PROJEKT / "dd_a4").glob("*.py"))]:
        hashes[datei.relative_to(ROOT).as_posix()] = sha256(datei.read_bytes()).hexdigest()
    return daten, hashes


def _nachweis(lauf, hashes):
    lock = tomllib.loads((PROJEKT / "uv.lock").read_text(encoding="utf-8"))
    fixiert = {p["name"]: p["version"] for p in lock["package"]}
    pakete = {name: version(name) for name in ("pydantic", "pydantic-core", "pyyaml",
                                               "annotated-types", "typing-extensions", "typing-inspection")}
    if any(fixiert[name] != v for name, v in pakete.items()):
        raise ValueError("Abhängigkeiten weichen von uv.lock ab")
    return Nachweis(schema_version="1", lauf=lauf, lauf_sha256=sha256(_kanonisch(lauf)).hexdigest(),
                    dateien_sha256=hashes, codeversion=fixiert["dd-a4"], python=platform.python_version(),
                    pakete=pakete, vertragsfassung=1, pilotfreigabe=False, externes_votum=None,
                    freigabedatum=None, pruefstand="A1 v1 Handsoll und P10 v1 GELD/ZEIT, Abweichung 0")


def _minuten(tag):
    return {minute for anfang, ende in tag for minute in range(anfang, ende)}


def _werte(arm: Arm):
    geld = arm.cent_pro_stunde * arm.bezahlte_minuten // 60
    zeit = sum(len(_minuten(b) - _minuten(a)) for b, a in zip(arm.bedarf, arm.angebot, strict=True))
    return {"L1": geld, "K1": zeit}


def rechnen(lauf: Lauf) -> Ergebnis:
    """Beide Zustände separat berechnen und vor Rückgabe mit A1 vergleichen."""
    daten, hashes = _belege()
    lauf = _eingang(lauf)
    basis, reform = _werte(lauf.basis), _werte(lauf.reform)
    plan = daten["plan"]["protokolle"]
    hand = daten["referenzen"]
    soll = {"L1": hand["L1"]["basis"]["brutto_cent"], "K1": hand["K1"]["varianten"][0]["luecke"]}
    if basis != soll or reform != soll:
        raise ValueError("Leerlauf verletzt die absoluten A1-Handwerte")

    def zeile(key, formel, stelle):
        modul, einheit, zeit = daten["vertrag"]["schnittstellen"][key]
        ziel = plan[key]["ziel"]
        return Vergleich(lieferant=modul, einheit=einheit, uebergabe=zeit,
                         zeitraum=ziel if isinstance(ziel, str) else "/".join(ziel),
                         quelle=f"{lauf.massnahme.quelle}#{stelle}", formel=formel,
                         basis=basis[key], reform=reform[key], differenz=reform[key] - basis[key])

    offen = FehlenderWert(schema_version="1", kennung="S1", wert=None, fundstelle="sozial",
                          quelle="forschung/p12/entscheidung.json",
                          grund="Keine geprüfte Übertragung von Geld oder Minuten auf Lebenszufriedenheit",
                          naechster_schritt="Zielgruppe und Vergleich unabhängig prüfen")
    return Ergebnis(schema_version="1", art="Synthetischer Leerlauf ohne Wirkungsprognose",
                    unsicherheit="Exakte Rechnung unter festen Vorgaben, keine empirische Inferenz",
                    L1=zeile("L1", "Cent je Stunde × bezahlte Minuten / 60", "L1.basis"),
                    K1=zeile("K1", "Summe der Bedarfsminuten außerhalb verfügbarer Fenster",
                             "K1.varianten[basis]"),
                    fehlend=offen, nachweis=_nachweis(lauf, hashes))


def exportieren(ergebnis: Ergebnis) -> str:
    """Keine nachträglich veränderten Ergebnisse oder veralteten Nachweise ausgeben."""
    aktuell = Ergebnis.model_validate(ergebnis)
    if _kanonisch(aktuell) != _kanonisch(rechnen(aktuell.nachweis.lauf)):
        raise ValueError("Ergebnis oder Nachweis weicht von der Wiederholung ab")
    return _kanonisch(aktuell).decode() + "\n"
