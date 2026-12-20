"""Welche Vorperioden ändern sich bei einer früheren Ankündigung?"""
import argparse
from calendar import monthrange
from datetime import date, timedelta
from hashlib import sha256
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

ORT = Path(__file__).resolve().parent
PILOT = ORT.parents[1]
if __name__ == "__main__":
    sys.path.insert(0, str(PILOT.parent))
from forschung.p04.messung import minuten, zielmontag

DATEIEN = {
    "lohn2015.json": "10ae1eaa7abe633d4faae913c69bfd4463567da6fb2f5aef4766cc435daf6b87",
    "lohn2022.json": "83906032ed257ed12238e11784e1027fce49119f19fac4c5a253cf9825603e4a",
    "betreuung.json": "de0077857b188e589e7aac970dab30cb6b39115ad1aedef6ea4ee6af249cc6a6",
    "../../f1/plan.json": "cad5ecb5d0428a0f0df9d8a4cb555e51d15f621ee4f784d6a4611b669dbd7356",
    "../../f6/plan.json": "a94ef2b8d1a814c5196e556abeaee701718253ec9ad07cfbf7986eb67c9d4448",
    "../../a1/plan.json": "e0fc1e9d48c32e8e3fca03bec112eea53481517b758b25a5b2cbd7279300040e",
    "../../a1/referenzen.json": "5364f5d5a43c5344b49de0f5f4c69615f5e4995050ae834bbf4aa86b0c669875",
}


def lesen(datei):
    daten = (ORT / datei).read_bytes()
    if sha256(daten).hexdigest() != DATEIEN[datei]:
        raise ValueError(f"{datei} hat sich geändert. Datierungen und Zuordnung erneut prüfen.")
    return json.loads(daten)


def register(eintraege):
    belege = {}
    felder = {"id", "datum", "quelle", "stelle", "aussage", "pfad", "stufe"}
    for e in eintraege:
        if set(e) != felder or not all(isinstance(s, str) and s.strip() for s in e.values()):
            raise ValueError("Unvollständige Quellenangabe")
        url = urlsplit(e["quelle"])
        if url.scheme != "https" or not url.hostname or e["id"] in belege:
            raise ValueError("Quelle oder Kennung prüfen")
        if e["pfad"] not in {"F1", "JUL", "OKT", "K1"} or e["stufe"] not in {
                "forderung", "konkret", "einigung", "regel", "umsetzung", "rueckblick"}:
            raise ValueError("Zeitpunkt nicht zugeordnet")
        if date.fromisoformat(e["datum"]).isoformat() != e["datum"]:
            raise ValueError("Datum nicht eindeutig")
        belege[e["id"]] = e
    if {e["pfad"] for e in eintraege} != {"F1", "JUL", "OKT", "K1"}:
        raise ValueError("Zeitreihe fehlt")
    return belege


def monatsnummer(monat):
    d = date.fromisoformat(monat + "-01")
    return 12 * d.year + d.month - 1


def monat(n):
    jahr, index = divmod(n, 12)
    return f"{jahr:04d}-{index+1:02d}"


def lohn(signal, plan):
    """Frühere Hinweise nur als Sensitivität. Nie später als der alte Kandidat."""
    grenze = min(signal, date.fromisoformat(plan["signal_spaetestens"]))
    b = monatsnummer(grenze.isoformat()[:7]) - 1
    vorher = plan["vorlauf"]
    vorlauf = [monat(i) for i in range(b - 11, b + 1)]
    stufen = plan["stufen"] if "stufen" in plan else {
        "einführung": {"start": plan["t"], "ziel": plan["ziel"]}}
    return {
        "grenze": grenze.isoformat(), "b": monat(b), "vorlauf": vorlauf,
        "scheinvergleich": [vorlauf[0], vorlauf[5]], "dreimonatsmittel_ab": vorlauf[-3],
        "vorverlegung_monate": monatsnummer(plan["b_kandidat"]) - b,
        "zusätzlich_nötig": [m for m in vorlauf if m not in vorher],
        "entfallen": [m for m in vorher if m not in vorlauf],
        "monate_bis_start": {k: monatsnummer(s["start"]) - b for k, s in stufen.items()},
        "zielmonate": {k: s["ziel"] for k, s in stufen.items()},
    }


def woche(montag, anzahl=1):
    return [montag.isoformat(), (montag + timedelta(weeks=anzahl, days=-1)).isoformat()]


def betreuung(signal, start):
    """Montag bis Sonntag, die angebrochene Woche zählt nie zum Vorlauf."""
    if signal > start:
        raise ValueError("Nachträglicher Bericht kann keine Vorankündigung sein")
    b = signal - timedelta(days=signal.weekday() + 7)
    vorlauf = [woche(b - timedelta(weeks=i)) for i in reversed(range(12))]
    ziel = zielmontag(start)
    return {"b": vorlauf[-1], "vorlauf": vorlauf,
            "scheinvergleich": [vorlauf[0], vorlauf[5]],
            "ziel": woche(ziel), "vier_wochen": woche(ziel, 4)}


def vergleichszeit(kalender, ruhe_bis=None, ankuendigung=None, einfuehrung=None):
    """Zeitliche Ausschlüsse separat je Horizont, ohne Aussage zur Vergleichbarkeit."""
    bekannt = [tag for tag in (ankuendigung, einfuehrung) if tag is not None]
    if ruhe_bis and bekannt and min(bekannt) <= ruhe_bis:
        raise ValueError("Ankündigung oder Beginn widerspricht belegter Ruhezeit")
    ergebnis = {}
    for zeitraum in ("ziel", "vier_wochen"):
        ende = date.fromisoformat(kalender[zeitraum][1])
        if bekannt and min(bekannt) <= ende:
            ergebnis[zeitraum] = "ausgeschlossen"
        elif ruhe_bis and ruhe_bis >= ende:
            ergebnis[zeitraum] = "zeitlich möglich"
        else:
            ergebnis[zeitraum] = "offen"
    return ergebnis


def startmonat(signal, jahr, monat):
    """Alle zulässigen Kalendertage durchspielen. Keine Verteilung unterstellen."""
    varianten = {}
    for tag in range(1, monthrange(jahr, monat)[1] + 1):
        start = date(jahr, monat, tag)
        k = betreuung(signal, start)
        w = k["ziel"][0]
        if w not in varianten:
            varianten[w] = {"starttage": [], "ziel": k["ziel"], "vier_wochen": k["vier_wochen"],
                            "vergleich": vergleichszeit(k)}
        varianten[w]["starttage"].append(start.isoformat())
    # Alle denkbaren Zusatzfenster bis zur Klärung gemeinsam zurückhalten.
    tage = set()
    for montag in varianten:
        tage.update((date.fromisoformat(montag) + timedelta(days=i)).isoformat() for i in range(28))
    return {"angenommenes_signal": signal.isoformat(), "vorlauf": k["vorlauf"],
            "zurückzuhalten": sorted(tage),
            "b": k["b"], "scheinvergleich": k["scheinvergleich"], "varianten": varianten}


def rahmen(bedarf):
    """Rahmen aus K1-3 mit einem Mustertag schneiden. Kein individueller Platz."""
    alt, neu = minuten([(420, 990)]), minuten([(360, 1140)])
    benötigt = minuten(bedarf)
    return {"alter_rahmen": len(alt), "neuer_rahmen": len(neu), "zusatz": len(neu - alt),
            "vorher_passend": len(alt & benötigt), "nachher_passend": len(neu & benötigt),
            "zusätzlich_passend": len((neu - alt) & benötigt), "reale_lücke": None}


def zeitfenster(belege, f1, f6):
    kalender = {}
    for plan, pfad in [(f1, "F1"), (f6, "JUL")]:
        d = plan["signal_spaetestens"]
        if not any(e["datum"] == d and e["pfad"] == pfad and
                   e["stufe"] in {"konkret", "einigung", "regel"} for e in belege.values()):
            raise ValueError("Bisherige Zeitgrenze nicht belegt")
        soll = lohn(date.fromisoformat(d), plan)
        if (soll["b"] != plan["b_kandidat"] or soll["vorlauf"] != plan["vorlauf"]
                or soll["scheinvergleich"][1] != plan["placebo"]):
            raise ValueError("Abweichung vom bisherigen Plan")
    for key, e in belege.items():
        if e["pfad"] == "K1" or e["stufe"] in {"rueckblick", "umsetzung"}:
            continue
        plan = f1 if e["pfad"] == "F1" else f6
        kalender[key] = lohn(date.fromisoformat(e["datum"]), plan)
    return kalender


def bericht():
    belege = register(lesen("lohn2015.json") + lesen("lohn2022.json") + lesen("betreuung.json"))
    f1, f6, a1 = (lesen(f"../../{k}/plan.json") for k in ("f1", "f6", "a1"))
    muster = a1["musterkalender"]
    kita = betreuung(*(date.fromisoformat(muster[k]) for k in ("signal", "start")))
    if any(kita[k] != a1["protokolle"]["K1"][name] for k, name in
           [("b", "basis"), ("ziel", "ziel")]):
        raise ValueError("Kalender weicht von A1 ab")
    bund, ort, vollzug = [date.fromisoformat(belege[k]["datum"]) for k in ("K1-1", "K1-2", "K1-3")]
    if not bund < ort < date(2017, 8, 1) < vollzug:
        raise ValueError("Kreisvorschlag oder Umsetzungsbericht prüfen")
    return {"belege": belege, "lohn_sensitivität": zeitfenster(belege, f1, f6),
            "k1_bad_laasphe": startmonat(ort, 2017, 8),
            "k1_bundesmeldung": startmonat(bund, 2017, 8),
            "k1_mustertag": rahmen(lesen("../../a1/referenzen.json")["K1"]["bedarf_mo_fr"]),
            "k1_muster": kita, "k1_rücktest": None, "ausgangsgruppen": None,
            "frühestes_glaubwürdiges_signal": None, "freigabe": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    b = bericht()
    if parser.parse_args().json:
        print(json.dumps(b, indent=2, ensure_ascii=False))
    else:
        print(len(b["belege"]), "datierte Belege. Vorlauf unter alternativen Annahmen.")
        for key, v in b["lohn_sensitivität"].items():
            print(key, "B", v["b"], "Scheinvergleich", *v["scheinvergleich"])
        print("Keine Auswahl einer Ausgangsgruppe oder Wirkungsfreigabe.")
