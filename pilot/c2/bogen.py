"""Leere Originalprüfung und lokaler Vergleich. Kein Import in die öffentlichen Entwürfe."""

from datetime import datetime
import hashlib
import json

from .pruefen import THEMEN, fordere, register

CODES = {"bestimmt", "auslegungsbedürftig", "verfahrensziel", "offen", "schweigen", "beibehaltung"}
TEXT = ("kontext", "instrument", "zielgruppe", "ebene", "ausnahmen", "beginn", "ende",
        "finanzierung", "wechselwirkungen", "eigene_annahme", "begruendung")
FELDER = (*TEXT, "seiten", "suchweg", "code", "cent_pro_stunde", "teilregel", "abdeckung")


def bogen(rolle):
    fordere(rolle in ("A", "B"), "Getrennte Rolle erforderlich")
    original = register()
    felder = {}
    for key, dokument in original["programme"].items():
        for thema in THEMEN:
            felder[f"{key}-{thema}"] = {"url": dokument["url"], "sha256": dokument["sha256"],
                                       "bewertung": dict.fromkeys(FELDER)}
    return {"fassung": 1, "rolle": rolle, "kuerzel": None, "abgegeben_am": None,
            "informationsschluss": original["informationsschluss"], "felder": felder}


def pruefe_bogen(daten, rolle):
    from .pruefen import KLASSEN
    vorlage = bogen(rolle)
    fordere(set(daten) == set(vorlage) and daten["rolle"] == rolle and daten["fassung"] == 1
            and daten["informationsschluss"] == vorlage["informationsschluss"], "Bogen oder Rolle")
    fordere(isinstance(daten["kuerzel"], str) and daten["kuerzel"].strip(), "Kürzel fehlt")
    zeit = daten["abgegeben_am"]
    fordere(isinstance(zeit, str) and datetime.fromisoformat(zeit).utcoffset() is not None,
            "Zeitstempel mit Zeitzone fehlt")
    fordere(set(daten["felder"]) == set(vorlage["felder"]), "Alle 21 Voten erforderlich")
    programme = register()["programme"]
    for key, leer in vorlage["felder"].items():
        eintrag = daten["felder"][key]
        wert = eintrag["bewertung"]
        fordere(eintrag == dict(leer, bewertung=wert), "Fassungsbezug")
        fordere(set(wert) == set(FELDER) and wert["code"] in CODES and wert["abdeckung"] in KLASSEN,
                f"{key} · Code oder Abdeckung")
        fordere(all(isinstance(wert[k], str) and wert[k].strip() for k in (*TEXT, "teilregel")),
                f"{key} · Begründung oder Prüffeld fehlt")
        programm, thema = key.split("-")
        seiten = wert["seiten"]
        fordere(type(seiten) is list and all(type(n) is int and 1 <= n <= programme[programm]["seiten"]
                                            for n in seiten), f"{key} · PDF-Seiten")
        if wert["code"] == "schweigen":
            fordere(isinstance(wert["suchweg"], str) and wert["suchweg"].strip(),
                    f"{key} · Leermeldung mit Suchweg belegen")
        else:
            fordere(seiten, f"{key} · Fundstelle fehlt")
        betrag = wert["cent_pro_stunde"]
        fordere(betrag is None or (type(betrag) is int and betrag > 0 and thema == "arbeit"
                                  and wert["code"] in ("bestimmt", "auslegungsbedürftig")),
                f"{key} · unzulässiger Stundenbetrag")


def vergleich(a, b):
    """Freitextdifferenzen zur Prüfung vorlegen. Keine automatisierte Schlichtung."""
    pruefe_bogen(a, "A")
    pruefe_bogen(b, "B")
    fordere(a["kuerzel"].strip().casefold() != b["kuerzel"].strip().casefold(),
            "Kürzel müssen verschieden sein")
    ergebnis = {}
    for key, feld in a["felder"].items():
        links, rechts = feld["bewertung"], b["felder"][key]["bewertung"]
        unterschiede = [k for k in FELDER if links[k] != rechts[k]]
        ergebnis[key] = {"abweichungen": unterschiede,
                          "status": "ungeklärt" if unterschiede else "formal gleich",
                          "schlichtung": None, "freigabe": False}
    belege = {x["rolle"]: hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False,
               separators=(",", ":"), allow_nan=False).encode()).hexdigest() for x in (a, b)}
    return {"voten_sha256": belege, "felder": ergebnis, "unabhaengigkeit_bestaetigt": False}
