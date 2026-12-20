"""F4.1 · Vorläufige Quellenansicht, keine Ergebnisse für Parteien."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from forschung.p08 import pruefen as p08
from pilot.a2 import pruefen as a2
from pilot.b1.kern import brutto
from pilot.c2 import pruefen as c2


STAND = {
    "pilot/f4/umsetzung.json": "16bc2c48b069e389304cbac7dbf8d2b8db114fd0e1c7d7437e80b81672cfc3b8",
    "forschung/p08/umsetzung.json": "b3728ab35a4150fd34f314d4877cb1d6420a7a14d4504b9cb65a1869e33a4700",
    "pilot/e4/plan.json": "031b78952cbf34abd013dca847284354b328f7b371cf64f9e457eb1810ec975d",
}
STICHTAG = "2025-02-22"
STATUS = "Vorläufig. Beide unabhängigen Bewertungen und die Freigabe fehlen."
UMFANG = "Die erfassten Teilregeln und Zielgruppen decken unterschiedliche Wirkungen ab."
DECKUNG = "Die wesentliche Gegenfinanzierung ist offen. Ein Vergleich der Salden ist gesperrt."


def fordere(ok, grund):
    if not ok:
        raise ValueError("F4 · " + grund)


def lade(name):
    daten = (ROOT / name).read_bytes()
    fordere(sha256(daten).hexdigest() == STAND[name], "Fassung prüfen · " + name)
    return json.loads(daten, object_pairs_hook=c2.eindeutig)


def eigenbeispiel():
    """Fester fiktiver Einzeljob. Keine Auswahl aus dem Programmregister."""
    alt, neu = (brutto(satz, 80 * 60) for satz in (1710, 1785))
    fordere((alt, neu, neu - alt) == (136800, 142800, 6000), "Handrechnung")
    return {"titel": "Fiktiver Einzeljob ohne Parteibezug",
            "beschreibung": "Frei gewählte 80 bezahlte Stunden im Monat. Der Stundenlohn steigt von 17,10 auf 17,85 Euro.",
            "ergebnis": f"Das Monatsbrutto steigt von {alt // 100} auf {neu // 100} Euro. Das sind {(neu - alt) // 100} Euro mehr.",
            "grenze": "Nur eine Bruttorechnung bei festen Stunden. Netto, Finanzierung und Beschäftigung bleiben offen."}


def paketpruefung(felder):
    """Formale Hürden für einen Saldo. Keine fachliche Freigabe."""
    pakete = {}
    for key, f in felder.items():
        p, t = f["programm"], f["thema"]
        fordere(p in a2.PARTEIEN and t in c2.THEMEN and key == f["id"] == p + "-" + t, "Zuordnung prüfen")
        fordere(f["pfad"] == a2.PFADE[t] and f["wirkung"] is None and f["freigabe"] is False,
                "Falscher Pfad oder unbelegte Wirkung")
        pakete.setdefault(p, {})[t] = f
    fordere(len(pakete) >= 2, "Mindestens zwei Quellen erforderlich")
    gruende = []
    if any(set(p) != set(c2.THEMEN) for p in pakete.values()):
        gruende.append("Mindestens ein Thema fehlt.")
    if any(f["stichtag"] != STICHTAG for f in felder.values()):
        gruende.append("Die Stichtage stimmen nicht mit der gemeinsamen Ausgangslage überein.")
    # Die Anzahl vorhandener Einträge allein würde weder Teilregeln noch Population prüfen.
    for thema in c2.THEMEN:
        profile = {(f["abdeckung"], f["code"], f["zielgruppe"], f["zeitraum"])
                   for f in felder.values() if f["thema"] == thema}
        if len(profile) > 1:
            gruende.append(UMFANG)
            break
    if any(f["abdeckung"] != "berechenbar" for f in felder.values()):
        gruende.append("Mindestens eine Regel lässt keine vollständige Rechnung zu.")
    if any(f.get("finanzstatus") != "belegt" or not isinstance(f.get("finanzierung"), str)
           or not f["finanzierung"].strip() for f in felder.values()):
        gruende.append(DECKUNG)
    return gruende


def vergleich(felder):
    """Diagnose für zwei oder mehr Programme. Keine Freigabe durch Gleichheit der Lücken."""
    gruende = paketpruefung(felder)
    gruende.extend(["Die unabhängige Doppelprüfung und die Klärung möglicher Widersprüche stehen aus.",
                    "Die Verfügbarkeit der genauen PDF-Fassungen am Stichtag ist ungeklärt.",
                    "Es gibt keine fachliche Freigabe für Wirkungen oder Hochrechnungen."])
    return {"freigabe": False, "gruende": gruende}


def feld(f, quelle, c, regel, umsetzung):
    pfad = f["p08"]
    programmbefund = f["instrument"]
    if "leermeldung" in f:
        leer = f["leermeldung"]
        programmbefund += " Durchsucht wurde die Textebene aller Seiten nach " + ", ".join(leer["suchbegriffe"]) + "."
    return {
        "id": f["id"], "programm": f["programm"], "thema": f["thema"],
        "stichtag": STICHTAG, "pfad": pfad["pfad"], "code": regel["code"],
        "abdeckung": regel["abdeckung"], "programmbefund": programmbefund,
        **{k: f[k] for k in ("zielgruppe", "zeitraum", "grenze", "wechselwirkung", "finanzierung")},
        "pruefannahme": c["varianten"][1]["beschreibung"], "finanzstatus": c["finanzierung"],
        "institutionen": f["zustaendigkeit"] + " " + pfad["beschluss"],
        "kapazitaet": "Tatsächliche Kapazität offen. " + umsetzung["kapazitaet"] + " " + pfad["vollzug"],
        "einigung": "Hypothetische Variante ohne Vereinbarung am Stichtag. " + umsetzung["einigung"],
        "datenstand": pfad["datenstand"], "pruefstatus": STATUS, "freigabe": False, "wirkung": None,
        "fundstellen": [{**s, "url": quelle["url"] + "#page=" + str(s["seite"])} for s in f["fundstellen"]],
    }


def bericht():
    plan = lade("pilot/f4/umsetzung.json")
    e4 = lade("pilot/e4/plan.json")
    fordere(e4["hochrechnung"] is False and e4["empirische_toleranz"] is None, "E4 neu bewerten")
    register = a2.lade()
    a2.pruefe(register)
    varianten = c2.lade()
    regeln = c2.pruefe(varianten)
    p = lade("forschung/p08/umsetzung.json")
    p08.pruefe_daten(p, c2.lesen(ROOT / "forschung/register.json"))
    fordere(plan["stichtag"] == p["historischer_stichtag"] == register["informationsschluss"] == STICHTAG,
            "Informationsstand")
    fordere(set(plan["themen"]) == set(c2.THEMEN) and set(plan["felder"]) == set(regeln),
            "Alle Themen und Felder erforderlich")
    # Aus P08 nur Verweise auf die Programme vor dem Stichtag prüfen.
    for pfad, fall in p["faelle"].items():
        thema = {"L1": "arbeit", "K1": "familie"}[pfad]
        for eintrag in fall["programm"]:
            name = eintrag["quelle"]
            key = name.lower() + "-" + thema
            fund = next(f for f in register["felder"] if f["id"] == key)
            fordere(p["quellen"][name] == register["programme"][name.lower()]["url"]
                    and eintrag["seite"] in {s["seite"] for s in fund["fundstellen"]}
                    and eintrag.get("cent_pro_stunde") == regeln[key]["cent_pro_stunde"]
                    and eintrag.get("fenster") is None, "Widerspruch P08 und A2/C2 · " + key)
    programme = {name: {k: q[k] for k in ("name", "titel", "datum", "fassung", "url", "abruf",
                                          "sha256", "erstverfuegbarkeit_datei")}
                 for name, q in register["programme"].items()}
    felder = {}
    for f in register["felder"]:
        key = f["id"]
        felder[key] = feld(f, programme[f["programm"]], varianten["felder"][key],
                           regeln[key], plan["felder"][key])
    return {**plan, "freigabe": False, "programme": programme, "felder": felder,
            "abdeckung": c2.abdeckung(varianten), "vergleich": vergleich(felder),
            "eigenbeispiel": eigenbeispiel()}


def pruefe(daten):
    """Auch Typwechsel, frei ergänzte Zahlen und erfundene Voten zurückweisen."""
    soll = bericht()
    fordere(json.dumps(daten, sort_keys=True, allow_nan=False) == json.dumps(soll, sort_keys=True),
            "Abweichung von der überprüften Quellenansicht")
    return soll


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        ergebnis = pruefe(bericht())
        if args.json:
            print(json.dumps(ergebnis, ensure_ascii=False, indent=2, allow_nan=False))
        else:
            print("F4.1 · 21 vorläufige Felder. Wirkungen und Saldovergleich gesperrt.")
    except (OSError, KeyError, ValueError) as exc:
        parser.error(str(exc))
