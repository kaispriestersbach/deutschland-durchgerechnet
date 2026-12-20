"""E3 · Reine Funktionen für synthetische Einpersonenhaushalte in Mietwohnungen."""
from datetime import date


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"E3 · {grund}")


def _cent(x):
    return type(x) is int and x >= 0


def wohnjahr(einkommen_inkl, wohnkosten_vor, beihilfe, betreuung, fahrt):
    """Ein Kalenderjahr in Cent. Das verfügbare Einkommen enthält die Beihilfe bereits."""
    werte = {"einkommen_inkl": einkommen_inkl, "wohnkosten_vor": wohnkosten_vor,
             "beihilfe": beihilfe, "betreuung": betreuung, "fahrt": fahrt}
    for key, x in werte.items():
        fordere(x is None or (type(x) is int and (key == "einkommen_inkl" or x >= 0)),
                "Ganze Cent erforderlich")
    luecken = [f"{k} fehlt. Jahresbeleg prüfen." for k, x in werte.items() if x is None]
    zaehler = nenner = ueberlast = rest = None
    if None not in (einkommen_inkl, wohnkosten_vor, betreuung, fahrt):
        rest = einkommen_inkl - wohnkosten_vor - betreuung - fahrt
    if beihilfe is not None:
        if wohnkosten_vor is not None:
            fordere(wohnkosten_vor >= beihilfe, "Kostenumfang oder Abrechnungsperiode prüfen")
            zaehler = wohnkosten_vor - beihilfe
        if einkommen_inkl is not None:
            nenner = einkommen_inkl - beihilfe
            if nenner <= 0:
                luecken.append("Einkommen ohne Beihilfe nicht positiv. Nenner und Abgrenzung prüfen.")
            elif zaehler is not None:
                ueberlast = 5 * zaehler > 2 * nenner
    return {"eingaben_cent": werte, "kosten_netto_cent": zaehler, "einkommen_netto_cent": nenner,
            "ueberlastet": ueberlast, "rest_cent": rest, "luecken": luecken}


def potenzial(formel_cent, konkurrenz):
    """Bedingtes Monatsmodell. Die materiellen Voraussetzungen kommen als Annahme."""
    if formel_cent is not None:
        fordere(_cent(formel_cent) and formel_cent % 100 == 0, "Gerundeter Formelbetrag in Cent")
    if konkurrenz in ("unterkunft_ausgeschlossen", "ausbildung_ausgeschlossen", "vermoegen_ausgeschlossen"):
        return 0
    if konkurrenz in ("unklar", "mischhaushalt", "anderes_verfahren", "darlehen_ungeprueft"):
        return None
    fordere(konkurrenz == "alle_bedingungen_erfuellt", "Unbekannte Konkurrenzlage")
    if formel_cent is None:
        return None
    return 0 if formel_cent < 1000 else formel_cent


def bezug(monat, stichtag, formel_cent, konkurrenz, antrag, bescheid=None,
          zahlung=None, belege_vollstaendig=True):
    """Ein Leistungsmonat. Antrag ist ein Datum, False für kein Antrag, None für unbekannt."""
    beginn = date.fromisoformat(monat + "-01")
    bis = date.fromisoformat(stichtag)
    fordere(beginn <= bis and type(belege_vollstaendig) is bool, "Beobachtungszeit")
    moeglich = potenzial(formel_cent, konkurrenz)
    festgesetzt = eingang = verzug = None
    if antrag is None or antrag is False:
        fordere(bescheid is None and zahlung is None, "Bescheid oder Zahlung ohne dokumentierten Antrag")
        status = "Antrag ungeklärt" if antrag is None else "Kein Antrag"
        if antrag is False and moeglich and belege_vollstaendig:
            status = "Nichtinanspruchnahme im Modell"
    else:
        fordere(type(antrag) is str and antrag[:7] == monat and beginn <= date.fromisoformat(antrag) <= bis,
                "Nur Erstantrag im Leistungsmonat bis zum Beobachtungsende")
        status = "Antrag offen"
        if bescheid is not None:
            fordere(type(bescheid) is dict and set(bescheid) == {"datum", "cent"}
                    and date.fromisoformat(antrag) <= date.fromisoformat(bescheid["datum"]) <= bis,
                    "Unplausibler Bescheid")
            festgesetzt = bescheid["cent"]
            fordere(_cent(festgesetzt) and festgesetzt == moeglich,
                    "Bescheid und geprüfte Modellannahmen widersprechen sich")
            status = "Abgelehnt" if not festgesetzt else "Bewilligt, Zahlung offen"
        if zahlung is not None:
            fordere(festgesetzt and type(zahlung) is dict and set(zahlung) == {"monat", "datum", "cent"}
                    and zahlung["monat"] == monat and _cent(zahlung["cent"])
                    and zahlung["cent"] == festgesetzt, "Nur eine vollständige Zahlung für denselben Monat")
            eingang = date.fromisoformat(zahlung["datum"])
            fordere(date.fromisoformat(bescheid["datum"]) <= eingang <= bis, "Zahlungsdatum prüfen")
            verzug = (eingang.year - beginn.year) * 12 + eingang.month - beginn.month
            status = "Nachzahlung" if verzug else "Im Leistungsmonat bezahlt"
    if moeglich is None:
        status = "Voraussetzungen ungeklärt"
    elif moeglich == 0 and bescheid is None:
        status = "Kein Modellanspruch"
    rechnung = {}
    jahr, nr = beginn.year, beginn.month
    while (jahr, nr) <= (bis.year, bis.month):
        key = f"{jahr:04}-{nr:02}"
        if eingang and (eingang.year, eingang.month) == (jahr, nr):
            rechnung[key] = festgesetzt
        else:
            rechnung[key] = 0 if belege_vollstaendig else None
        jahr, nr = (jahr + 1, 1) if nr == 12 else (jahr, nr + 1)
    luecken = []
    if moeglich is None:
        luecken.append("Potenzial offen. Formel, konkurrierende Leistungen und Ausnahmen prüfen.")
    if antrag is None:
        luecken.append("Antragsbeleg fehlt. Eingang bei der Wohngeldstelle prüfen.")
    if antrag and bescheid is None:
        luecken.append("Entscheidung fehlt. Bescheid zum Leistungsmonat nachführen.")
    if festgesetzt and not zahlung:
        luecken.append("Zahlung offen. Zahlungsweg und Eingangsdatum verfolgen.")
    if not belege_vollstaendig:
        luecken.append("Zufluss unvollständig. Kontoauszug und Zahlungen an Dritte klären.")
    return {"leistungsmonat": monat, "beobachtet_bis": stichtag, "formel_cent": formel_cent,
            "konkurrenz": konkurrenz, "potenzial_cent": moeglich, "antrag": antrag,
            "bescheid": bescheid, "festgesetzt_cent": festgesetzt, "zahlung": zahlung,
            "belege_vollstaendig": belege_vollstaendig, "status": status, "monatsabstand": verzug,
            "zufluss_cent": rechnung, "motiv": None, "luecken": luecken}
