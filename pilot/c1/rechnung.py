"""C1 · Zwei Seiten je Zahlung, ein synthetischer Jahreslauf je ausgewähltem Profil."""
from decimal import Decimal
from collections import defaultdict
from types import MappingProxyType

from pilot.b2 import pruefen as b2
from pilot.b2.soll import WAHL

# Zahlungsart -> fachliche Verantwortung, zahlendes und empfangendes Konto.
KONTIERUNG = {
    "eingang": ("Kontovorgabe", "Betrieb", "Haushalt"),
    "RV": ("Beitragsabführung", "Betrieb", "SV"),
    "AV": ("Beitragsabführung", "Betrieb", "SV"),
    "KV": ("Beitragsabführung", "Betrieb", "SV"),
    "PV": ("Beitragsabführung", "Betrieb", "SV"),
    "KG": ("Familienkasse", "Bund", "Haushalt"),
    "wohnen": ("Fixkosten", "Haushalt", "Vermietung"),
    "betreuung": ("Fixkosten", "Haushalt", "Einrichtung"),
    "fahrt": ("Fixkosten", "Haushalt", "Verkehr"),
    "zuschuss": ("Förderstelle", "Kommune", "Haushalt"),
    "zuweisung": ("Bundeskasse", "Bund", "Kommune"),
    "beitrag": ("Finanzierung", "Fondsmitglied", "Bund"),
    "zusatzabgabe": ("Finanzierung", "Fondsmitglied", "Bund"),
    "buchkauf": ("Beschaffung", "Bund", "Buchhandel"),
}
STAAT = {"Bund", "Kommune", "SV"}
ARME = ("basis", "offen", "abgabe", "kuerzung")
ANNAHMEN = MappingProxyType({
    "jahr": 2026, "preisjahr": 2025, "index": 100, "startmonat": 7,
    "eingang_cent": 210000, "foerderfaehig_bis_cent": 10000, "teiler": 3,
    "beitrag_cent": 1000, "buchkauf_cent": 5000,
    "rueckwirkung": False, "verhalten": False, "hochrechnung": False,
    "antrag_und_auszahlung": "Bei förderfähigen Kosten im Reformzeitraum vollständig und sofort",
})


def regelpunkte():
    punkte = {}
    for gruppe in b2.pruefe(b2.lade()):
        for fall in gruppe["faelle"]:
            key = (gruppe["rechtsdatum"], gruppe["wissensgrenze"], gruppe["regel"], fall["eingabe"])
            if key in punkte:
                raise ValueError(f"B2-Punkt mehrfach vorhanden · {key}")
            punkte[key] = (gruppe, fall)
    return punkte


def einzelpunkt(h, anfrage, punkte):
    r, x = anfrage["regel"], anfrage["eingabe"]
    key = (h["rechtsdatum"], h["wissensgrenze"], r, x)
    if key not in punkte:
        raise ValueError(f"Keine exakte B2-Entsprechung · {key}")
    gruppe, fall = punkte[key]
    # Auch ein für sich passender Punkt in einer gesperrten Gruppe bleibt gesperrt.
    gesperrt = gruppe["entscheidung"].startswith("Gesperrt")
    einheit = gruppe["ausgabeeinheit"]
    ergebnis = None
    if not gesperrt:
        if einheit == "ja/nein":
            ergebnis = fall["ist"]
        elif einheit == "EUR/Monat":
            ergebnis = int(Decimal(fall["vergleichswert"]) * 100)
            einheit = "Cent/Monat"
        else:
            raise ValueError("Keine Umrechnung eines Jahreswerts in Monatszahlungen")
    return {"regel": r, "eingabe": x, "eingabeeinheit": gruppe["eingabeeinheit"],
            "grenze": gruppe["grenze"], "gruppe": gruppe["entscheidung"],
            "punkt": fall["entscheidung"], "abweichung_b2": fall["abweichung"],
            "abweichung_einheit": gruppe["ausgabeeinheit"],
            "wert": ergebnis, "einheit": einheit, "gesperrt": gesperrt}


def profil(h, punkte):
    from pilot.b4.faelle import pruefe_b2

    pruefe_b2(h)
    if h["wissensgrenze"] > WAHL or h["rechtsdatum"][:7] != h["monat"]:
        raise ValueError("Zeitstand außerhalb der B4-Probe")
    regeln = [einzelpunkt(h, a, punkte) for a in h["b2"]]
    if len({r["regel"] for r in regeln}) != len(regeln):
        raise ValueError("B2-Regel doppelt")
    kosten = h["kosten_cent"]
    if set(kosten) != {"wohnen", "fahrt", "betreuung"} or any(
            x is not None and (type(x) is not int or x < 0) for x in kosten.values()):
        raise ValueError("Ungültige Kosten")
    werte = {k: h[k] for k in ("id", "status", "monat", "rechtsdatum", "wissensgrenze",
                               "brutto_cent", "kosten_cent")}
    return dict(werte, b2=regeln, netto_cent=None, budget_nach_kosten_cent=None,
                kosten_summe_cent=None if None in kosten.values() else sum(kosten.values()),
                wg_beantragt=h.get("wg", {}).get("beantragt"), wg_zahlung_cent=None,
                grund="Steuern, Beiträge und tatsächlicher Leistungsbezug nicht vollständig geprüft.")


def auftrag(p, arm, monat):
    """Leitet nur für die drei vollständigen Prüfpakete einen Zahlungsauftrag ab."""
    if (p["id"] not in ("H03", "H04", "H05") or p["rechtsdatum"] != WAHL
            or p["wissensgrenze"] != WAHL or p["brutto_cent"] != 320000
            or p["kosten_summe_cent"] is None or arm not in ARME
            or type(monat) is not int or not 1 <= monat <= 12):
        raise ValueError("Zahlungsbeispiel außerhalb seines Geltungsbereichs")
    betraege = {r["regel"]: r["wert"] for r in p["b2"]
                if not r["gesperrt"] and r["einheit"] == "Cent/Monat"}
    if set(betraege) != {"RV", "AV", "KV", "PV", "KG"} or len(p["b2"]) != 5:
        raise ValueError("Keine vollständigen technischen Vergleichswerte")
    a = ANNAHMEN
    zuschuss = 0
    if arm != "basis" and monat >= a["startmonat"]:
        basis = min(p["kosten_cent"]["betreuung"], a["foerderfaehig_bis_cent"])
        # Ganzzahlig auf den nächsten Cent, bei genau einem halben Cent aufwärts.
        zuschuss = (2 * basis + a["teiler"]) // (2 * a["teiler"])
    beitrag = min(zuschuss, a["beitrag_cent"])
    rest = zuschuss - beitrag
    kuerzung = rest if arm == "kuerzung" else 0
    return dict(betraege, **p["kosten_cent"], eingang=a["eingang_cent"],
                zuschuss=zuschuss, zuweisung=zuschuss, beitrag=beitrag,
                zusatzabgabe=rest if arm == "abgabe" else 0,
                buchkauf=a["buchkauf_cent"] - kuerzung)


def buchen(plan):
    """Ein Plan je Paar, Arm und Monat. Keine Fortführung eines alten Journals."""
    if set(plan) != set(KONTIERUNG):
        raise ValueError("Fehlender oder zusätzlicher Lieferant")
    posten = []
    for art, (quelle, von, an) in KONTIERUNG.items():
        wert = plan[art]
        if type(wert) is not int or wert < 0:
            raise ValueError(f"Kein gültiger Centbetrag · {art}")
        posten.extend([(art, quelle, von, -wert), (art, quelle, an, wert)])
    return posten


def bilanz(plan, posten):
    """Auch eine komplett verdoppelte, weiterhin ausgeglichene Zahlung scheitert."""
    if set(plan) != set(KONTIERUNG) or any(type(v) is not int or v < 0 for v in plan.values()):
        raise ValueError("Unzulässiger Zahlungsplan")
    konten = defaultdict(int)
    gesehen = set()
    einnahmen = ausgaben = intern = 0
    for art, quelle, konto, cent in posten:
        if art not in KONTIERUNG or (art, konto) in gesehen:
            raise ValueError(f"Unbekannte oder doppelte Buchung · {art} · {konto}")
        sollquelle, von, an = KONTIERUNG[art]
        if (quelle != sollquelle or konto not in (von, an) or type(cent) is not int
                or cent != (plan[art] if konto == an else -plan[art])):
            raise ValueError(f"Falsche Gegenbuchung oder Verantwortung · {art}")
        gesehen.add((art, konto))
        konten[konto] += cent
        if konto in STAAT:
            if von in STAAT and an in STAAT:
                intern += max(cent, 0)
            else:
                einnahmen += max(cent, 0)
                ausgaben += max(-cent, 0)
    saldo = sum(konten[k] for k in STAAT)
    if (len(gesehen) != 2 * len(KONTIERUNG) or sum(konten.values()) != 0
            or saldo != einnahmen - ausgaben):
        raise ValueError("Konten oder Konsolidierung unvollständig")
    return {"konten_cent": dict(konten), "staat_cent": saldo,
            "einnahmen_cent": einnahmen, "ausgaben_cent": ausgaben,
            "intern_cent": intern, "rest_cent": sum(konten.values())}


def monatslauf(p, arm, monat):
    plan = auftrag(p, arm, monat)
    ergebnis = bilanz(plan, buchen(plan))
    return dict(ergebnis, zahlungen_cent=plan,
                modellrest_haushalt_cent=ergebnis["konten_cent"]["Haushalt"])


def differenz(ist, basis):
    return {"haushalt_cent": ist["modellrest_haushalt_cent"] - basis["modellrest_haushalt_cent"],
            "staat_cent": ist["staat_cent"] - basis["staat_cent"],
            "ungedeckt_cent": max(0, basis["staat_cent"] - ist["staat_cent"]),
            "buchkauf_cent": ist["zahlungen_cent"]["buchkauf"] - basis["zahlungen_cent"]["buchkauf"],
            "fondsmitglied_cent": ist["konten_cent"]["Fondsmitglied"] - basis["konten_cent"]["Fondsmitglied"]}


def jahressumme(monatswerte):
    if len(monatswerte) != 12:
        raise ValueError("Unvollständiges Jahr")
    return {key: ({art: sum(m[key][art] for m in monatswerte) for art in wert}
                  if isinstance(wert, dict) else sum(m[key] for m in monatswerte))
            for key, wert in monatswerte[0].items()}


def paar(p):
    arme = {}
    for arm in ARME:
        monate = [monatslauf(p, arm, m) for m in range(1, 13)]
        jahr = jahressumme(monate)
        basis = arme.get("basis", {"monate": monate, "jahr": jahr})
        arme[arm] = {"monate": monate, "jahr": jahr, "delta_jahr": differenz(jahr, basis["jahr"]),
                     "delta_monate": [differenz(x, b) for x, b in zip(monate, basis["monate"])]}
    return arme
