"""Verfahrensprobe H2. Nur Testeingaben, keine reale Abgabe oder Zeitbeglaubigung."""
from datetime import datetime
from hashlib import sha256
import json
from zoneinfo import ZoneInfo

from forschung.p10.validierung import vorhersage, auswerten


BERLIN = ZoneInfo("Europe/Berlin")
BASIS = "2025 = 100"


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"H2 · {grund}")


def kennung(d):
    return sha256(json.dumps(d, ensure_ascii=False, sort_keys=True, allow_nan=False,
                             separators=(",", ":")).encode("utf-8")).hexdigest()


def vorlage(p):
    fordere(p["abgegeben"] is False, "Abgabestand neu prüfen")
    return {"plan": p, "indexbasis": BASIS, "zeit": "Europe/Berlin",
            "reihe": "Nominallohnindex Deutschland",
            "referenz": "fortschreibung", "gegenmodell": "trend",
            "masse": ["mae", "bias", "trefferrate", "breite", "winkler",
                      "mae_gewinn", "winkler_gewinn"],
            "zellen": [{"gruppe": g, "quartal": q, "fortschreibung": None, "trend": None,
                        "erstwert": None, "revision": None}
                       for g in p["gruppen"] for q in p["quartale"]],
            "datenfassung": None, "hinterlegung": None, "externer_zeitbeleg": None,
            "erstauswertung": None, "revisionsauswertung": None, "freigabe": False}


def tag(zeit):
    fordere(isinstance(zeit, datetime) and zeit.utcoffset() is not None, "Zeitzone fehlt")
    return zeit.astimezone(BERLIN).date().isoformat()


def termin(p, schritt, zeit):
    datum = tag(zeit)
    if schritt == "abgabe":
        fordere(p["informationsschluss"] < datum <= p["abgabe"], "Abgabe außerhalb des Fensters")
    else:
        fordere(schritt in ("informationsschluss", "pruefstichtag", "revision")
                and datum == p[schritt], "Falscher Prüftag")


def testabgabe(p, daten, abgabe):
    """Prüft die rechnerische Bindung einer erfundenen Zeitreihe."""
    fordere(daten["art"] == "Kunstreihe" and daten["basis"] == BASIS and
            daten["tabelle"] == p["tabelle"] and daten["methodenbruch"] is False,
            "Falsche Reihe, Indexbasis oder ungeklärter Methodenbruch")
    termin(p, "informationsschluss", daten["archiviert"])
    termin(p, "abgabe", abgabe)
    fordere(daten["verfuegbar"] <= daten["archiviert"] < abgabe
            and tag(daten["verfuegbar"]) <= p["informationsschluss"], "Zeitfolge")
    punkte = vorhersage(p, daten["reihen"], tag(daten["verfuegbar"]))
    eingang = {k: v.isoformat() if isinstance(v, datetime) else v for k, v in daten.items()}
    return {"art": "Verfahrensprobe", "plan_sha256": kennung(p),
            "eingang_sha256": kennung(eingang), "zeit": abgabe.isoformat(),
            "prognosen": punkte, "abgegeben": False}


def testvergleich(p, paket, abgabe_hash, schritt, zeit, werte, erstlauf=None, erstlauf_hash=None):
    """Nur synthetische Probe eines einzelnen Stands. Das Original bleibt erhalten."""
    fordere(paket["art"] == "Verfahrensprobe" and paket["abgegeben"] is False
            and paket["plan_sha256"] == kennung(p) and kennung(paket) == abgabe_hash,
            "Vorhersage oder Verfahren verändert")
    termin(p, "abgabe", datetime.fromisoformat(paket["zeit"]))
    fordere(schritt in ("pruefstichtag", "revision"), "Unbekannte Prüfstufe")
    termin(p, schritt, zeit)
    if schritt == "revision":
        fordere(erstlauf is not None and kennung(erstlauf) == erstlauf_hash
                and erstlauf["abgabe_hash"] == abgabe_hash
                and erstlauf["schritt"] == "pruefstichtag", "Erstprüfung fehlt")
        termin(p, "pruefstichtag", datetime.fromisoformat(erstlauf["zeit"]))
    else:
        fordere(erstlauf is None and erstlauf_hash is None, "Keine Überschreibung der Erstprüfung")
    fordere(set(werte) == set(p["gruppen"]), "Unvollständige Gruppen")
    beobachtung = {}
    for g, reihe in werte.items():
        fordere(set(reihe) == set(p["quartale"]), "Falsche Quartale")
        beobachtung[g] = {}
        for q, x in reihe.items():
            nach_quartal = f"{q[:4]}-{1 + 3*int(q[-1]):02d}-01"
            fordere(x["art"] == "Kunstreihe" and x["basis"] == BASIS
                    and x["tabelle"] == p["tabelle"] and x["stufe"] == schritt
                    and x["gruppe"] == g and x["quartal"] == q
                    and nach_quartal <= tag(x["bekannt"]) and x["bekannt"] <= zeit,
                    "Unzulässiger Beobachtungsstand")
            beobachtung[g][q] = x["wert"]
    return {"schritt": schritt, "abgabe_hash": abgabe_hash, "zeit": zeit.isoformat(),
            "zellen": {g: {q: {**x, "bekannt": x["bekannt"].isoformat()} for q, x in r.items()}
                       for g, r in werte.items()},
            "erstlauf_sha256": kennung(erstlauf) if erstlauf is not None else None,
            "auswertung": auswerten(p, paket["prognosen"], beobachtung), "freigabe": False}
