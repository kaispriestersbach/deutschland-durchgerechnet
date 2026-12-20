"""B4 · Prüfbare Eingaben für synthetische Haushalte und getrennte B2-Punkte."""
from decimal import Decimal
import json
from hashlib import sha256
from pathlib import Path

from pilot.b1.kern import brutto, hilfe, wochenplan
from pilot.b2.soll import GRUPPEN

HERE = Path(__file__).resolve().parent
FINGERABDRUCK = "ce99bccfd36a413356ecd4bbb05ea47549acf2007a7210855fb3f97b612c703a"
WAHL = "2025-02-22"


def _eindeutig(paare):
    ergebnis = dict(paare)
    fordere(len(paare) == len(ergebnis), "Doppelter JSON-Schlüssel")
    return ergebnis


def lade():
    return json.loads((HERE / "faelle.json").read_text(encoding="utf-8"), object_pairs_hook=_eindeutig)


def fordere(ok, grund):
    if not ok:
        raise ValueError(grund)


def _zahl(x):
    return type(x) is int and x >= 0


def _gleich(a, b):
    return json.dumps(a, sort_keys=True, allow_nan=False) == json.dumps(b, sort_keys=True, allow_nan=False)


def _brutto(h):
    jobs = h["jobs"]
    fordere(type(jobs) is list, "Jobliste fehlt")
    if h["status"] == "beschaeftigt":
        fordere(jobs and "nullbeleg" not in h, "Jobliste oder Nullbeleg widersprüchlich")
        for i, j in enumerate(jobs, 1):
            fordere(set(j) == {"id", "person", "art", "regelmaessig", "brutto_cent"}
                    and j["id"] == f'{h["id"]}-J{i}' and j["person"] == h["id"] + "-P1"
                    and j["art"] == "gewerblich" and type(j["regelmaessig"]) is bool,
                    "Job oder Personenbezug ungültig")
            x = j["brutto_cent"]
            fordere(x is None or (_zahl(x) and x > 0), "Positiver Centbetrag oder fehlender Beleg erforderlich")
        if all(j["brutto_cent"] is not None for j in jobs):
            return sum(j["brutto_cent"] for j in jobs)
    else:
        fordere(not jobs, "Status und Jobliste widersprechen sich")
        if h["status"] == "ohne_verdienst":
            fordere(h.get("nullbeleg") is True, "Nullverdienst unbelegt")
            return 0
        fordere(h["status"] in ("unbekannt", "selbststaendig") and "nullbeleg" not in h,
                "Unbekannter Status ist kein Nullverdienst")
        if h["status"] == "selbststaendig":
            fordere(_zahl(h.get("gewinn_cent")), "Gewinn separat ausweisen")
    return None


def _pruefe_b2(h):
    """Prüft die Zuordnung zum dokumentierten B2-Testpunkt. Keine fachliche Freigabe."""
    brutto_cent = _brutto(h)
    fordere(_gleich(brutto_cent, h["brutto_cent"]), "Bruttobezug")
    datum, wissen = h["rechtsdatum"], h["wissensgrenze"]
    fordere(h["monat"] == datum[:7] and (datum, wissen) in (
        ("2027-01-01", WAHL), (WAHL, WAHL), ("2024-07-01", "2024-07-01")), "Stichtag")
    kinder = h["kinder"]
    fordere(type(kinder) is list and all(_zahl(x) and x < 18 for x in kinder)
            and _zahl(h["alter"]) and 25 < h["alter"] < 65
            and _gleich(h["erwachsene"], 1), "Familienbezug oder Alter")
    kg = h["kg_ansprueche"]
    fordere(kg is None or (_zahl(kg) and kg == len(kinder)), "Anspruchszahl")
    fordere(isinstance(h["b2"], list), "B2-Punkte als Liste")
    regeln = set()
    for punkt in h["b2"]:
        regel, x = punkt["regel"], punkt["eingabe"]
        fordere(regel in {"Mini", "Midi", "RV", "AV", "KV", "PV", "KG", "WG", "BG"}
                and set(punkt) == {"regel", "eingabe"} and regel not in regeln
                and any((regel, datum, wissen) == g[:3] and x in g[4].split() for g in GRUPPEN),
                "Doppelter oder fremder B2-Prüfpunkt")
        regeln.add(regel)
        if regel == "KG":
            fordere(kg is not None and x == str(kg), "KG-Zuordnung")
            continue
        if regel == "WG":
            wg = h.get("wg", {})
            fordere(not kinder and _gleich(wg.get("m_euro"), 500)
                    and _zahl(wg.get("y_euro")) and str(wg["y_euro"]) == x
                    and type(wg.get("beantragt")) is bool, "WG nur als isolierte Basisformel")
            continue
        fordere(len(h["jobs"]) == 1 and h["jobs"][0]["regelmaessig"] is True
                and brutto_cent is not None, "B2 erfordert einen regelmäßigen Einzeljob")
        if regel == "PV":
            fordere(h["alter"] == 30 and brutto_cent == 320000 and x == str(len(kinder)),
                    "PV-Bezugsfall")
        else:
            fordere(Decimal(x) * 100 == brutto_cent, "B2-Entgelt stimmt nicht")
        if regel == "BG":
            fordere(not kinder and _gleich(h.get("bg"), {"nur_lohn": True, "hoehere_absetzungen": False}),
                    "BG nur als Erwerbsfreibetrag")
        if regel in {"RV", "AV", "KV", "PV"}:
            gruppe = "Mini" if brutto_cent <= 55600 else "Midi" if brutto_cent <= 200000 else "Regulär"
            fordere(_gleich(h.get("sv"), {
                "gruppe": gruppe, "vollmonat": True, "rv_pflicht": True,
                "av_pflicht": gruppe != "Mini", "gkv": True, "zusatz_bp": 250,
                "sachsen": False, "kinderlosenzuschlag": not kinder, "altersbefreit": False,
            }) and (regel == "RV" or gruppe == "Regulär"), "Beitragsgruppe oder SV-Merkmale")
    fordere(("KG" in regeln) == (kg is not None)
            and ("WG" in regeln) == ("wg" in h) and ("BG" in regeln) == ("bg" in h)
            and bool(regeln & {"RV", "AV", "KV", "PV"}) == ("sv" in h), "B2-Zuordnung unvollständig")


def pruefe_b2(h):
    """Prüft die fachliche Eingrenzung der Einzelproben einschließlich der Sperrfälle."""
    try:
        _pruefe_b2(h)
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError("Unvollständige B2-Eingaben") from exc


def _muster(m):
    def woche(tag):
        return [tag] * 5 + [[], []]
    fordere(m["wochenbeginn"] == "2026-07-06", "A1-Zielwoche")
    alt = brutto(m["stundensatz_cent"], m["minuten"])
    neu = brutto(m["neu_stundensatz_cent"], m["neu_minuten"])
    vorher = wochenplan(woche(m["bedarf"]), woche(m["angebot"]))["luecke"]
    angebot = woche(m["neu_angebot"])
    if "neu_mittwoch" in m:
        angebot[2] = m["neu_mittwoch"]
    nachher = wochenplan(woche(m["bedarf"]), angebot)
    return {"alt_cent": alt, "neu_cent": neu, "differenz_cent": neu - alt,
            "alt_luecke": vorher, "neu_luecke": nachher["luecke"],
            "neu_grenzen": nachher["luecke_grenzen"],
            "aenderung": [x - vorher for x in nachher["luecke_grenzen"]]}


def berechne(h):
    kosten = h["kosten_cent"]
    fordere(set(kosten) == {"wohnen", "betreuung", "fahrt"}
            and all(x is None or _zahl(x) for x in kosten.values()), "Monatskosten in Cent")
    ergebnis = {"brutto_cent": _brutto(h), "kosten_summe_cent":
                None if None in kosten.values() else sum(kosten.values())}
    pruefe_b2({**h, **ergebnis})
    if "muster_eingaben" in h:
        ergebnis["muster"] = _muster(h["muster_eingaben"])
    if "hilfe_eingaben" in h:
        zeit = hilfe({p: {k: [tag] + [[] for _ in range(6)] for k, tag in plan.items()}
                      for p, plan in h["hilfe_eingaben"].items()})
        fordere(len(zeit["je_kind"]) == len(h["kinder"]), "Hilfeplan und Kinderzahl")
        ergebnis["hilfe"] = {"personenminuten": sum(zeit["je_person"].values()),
                             "kindminuten": sum(zeit["je_kind"].values())}
    return ergebnis


def _haushalte(daten=None):
    """24 geprüfte Fallobjekte. Die Sollwerte gehen nie in die Rechnung ein."""
    daten = lade() if daten is None else daten
    fordere([x["eingaben"]["id"] for x in daten] == [f"H{i:02}" for i in range(1, 25)],
            "24 eindeutige Schlüssel erforderlich")
    ergebnisse = []
    for zeile in daten:
        h = zeile["eingaben"]
        try:
            ist = berechne(h)
            fordere(_gleich(ist, zeile["soll"]), "Abweichung vom Soll")
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            raise ValueError(f"{h['id']} · {exc}") from exc
        ergebnisse.append({**h, **ist})
    # Auch ausgleichende Fehler und Änderungen rein beschreibender Merkmale erkennen.
    datenstand = json.dumps(daten, sort_keys=True, allow_nan=False).encode()
    fordere(sha256(datenstand).hexdigest() == FINGERABDRUCK, "B4.1-Fallbestand geändert")
    return ergebnisse


def haushalte(daten=None):
    """Liefert vollständig abgeglichene Modellhaushalte, keine Teilfreigabe."""
    try:
        return _haushalte(daten)
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError("Unvollständiger Haushalt") from exc
