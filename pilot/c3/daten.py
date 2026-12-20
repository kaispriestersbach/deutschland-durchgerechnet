"""C3 · Vollständige Anzeigevarianten und Belegwege, keine abgeleiteten Wirkungsparameter."""
from itertools import product

from pilot.a1.pruefen import HERE, lade
from pilot.b1.kern import brutto, hilfe, wochenplan
from pilot.b3 import pruefen as b3


STUNDEN = (85, 90, 95, 100, 110)
FENSTER = {"Basis": (8, 13), "A": (7, 14), "B": (8, 15)}
STAND = "2a3022cd2d9299780d65b09cf8622dbcdf23c4cd"
REPO = f"https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/{STAND}/"


def zeile(paket, stunden, geschlossen):
    """Alle Zeiten betreffen dasselbe Kind. Erwerbszeit bleibt eine eigene Eingabe."""
    if (paket not in FENSTER or type(stunden) is not int or stunden not in STUNDEN
            or type(geschlossen) is not bool or paket == "Basis" and (stunden != 100 or geschlossen)):
        raise ValueError("Unzulässige Kombination für den Modellhaushalt")
    von, bis = FENSTER[paket]
    satz = 1350 if paket == "Basis" else 1500
    betrag = brutto(satz, stunden * 60)
    bedarf = [[(480, 900)] for _ in range(5)] + [[], []]
    angebot = [[(von * 60, bis * 60)] for _ in range(5)] + [[], []]
    # Beide Paketfenster beginnen spätestens um acht. Die Angehörige springt danach ein.
    privat = [[(bis * 60, 900)] if bis < 15 else [] for _ in range(5)] + [[], []]
    if geschlossen:
        angebot[2] = []
        privat[2] = [(480, 900)]
    woche = wochenplan(bedarf, angebot)
    basis = wochenplan(bedarf, [[(480, 780)]] * 5 + [[], []])
    zeit = hilfe({"Verwandte": {"Kind": privat}})["je_person"]["Verwandte"]
    return {
        "paket": paket, "stunden": stunden, "geschlossen": geschlossen,
        "satz_cent": satz, "von": von, "bis": bis,
        "brutto_cent": betrag, "differenz_cent": betrag - brutto(1350, 6000),
        "offen_minuten": woche["offen"], "passend_minuten": woche["passend"],
        "gewinn_minuten": woche["passend"] - basis["passend"],
        "luecke_minuten": woche["luecke"], "hilfe_minuten": zeit,
        "entlastung_minuten": basis["luecke"] - zeit,
    }


def _kennzahlen():
    satz = "Beide Pakete setzen 15 € statt 13,50 € je Stunde an. Die bezahlten Stunden sind frei gewählt."
    kita = "Die Kita bietet in A 7–14 Uhr und in B 8–15 Uhr an. Bei Schließung entfällt der Mittwoch ohne Ersatz."
    hilfeplan = "Zusätzliche Modellannahme für beide Pakete. Die Verwandte hilft in jeder Lücke, bei Schließung mittwochs von 8 bis 15 Uhr."
    lohn = ("Konzept · Modelljob und Mehrstunden", "konzept/Konzept.md?plain=1#L94-L135")
    zeiten = ("Konzept · Öffnung und Bedarf", "konzept/Konzept.md?plain=1#L118-L134")
    pflege = ("Konzept · Hilfe der Verwandten", "konzept/Konzept.md?plain=1#L120-L129")
    felder = [
        ("brutto_cent", "Monatsbrutto", "Stundensatz × bezahlte Monatsstunden.", satz, lohn),
        ("differenz_cent", "Bruttoänderung", "Monatsbrutto minus 1.350 € der Basis.", satz, lohn),
        ("offen_minuten", "Öffnungszeit der Kita", "Öffnungsdauer je Tag × Zahl der Öffnungstage.", kita, zeiten),
        ("passend_minuten", "Passende Kitazeit", "Je Tag die Überschneidung mit 8–15 Uhr zählen und die Woche summieren.", kita, zeiten),
        ("gewinn_minuten", "Zusätzliche passende Zeit", "Passende Kitazeit minus 25 Stunden der Basis.", kita, zeiten),
        ("luecke_minuten", "Lücke im Kitaangebot", "35 Stunden Bedarf minus passende Kitazeit.", kita, zeiten),
        ("hilfe_minuten", "Hilfe der Verwandten", "Alle von der Verwandten übernommenen Zeiten der Woche einmal zählen.", hilfeplan, pflege),
        ("entlastung_minuten", "Entlastung der Verwandten", "10 Stunden bisherige Hilfe minus neue Hilfe. Negative Werte bedeuten Mehrarbeit für die Verwandte.", hilfeplan, pflege),
    ]
    return [{"id": key, "titel": titel, "einheit": "€/Monat" if key.endswith("_cent") else "h/Woche",
             "status": "unter Annahmen" if quelle == pflege else "berechnet",
             "formel": formel, "massnahme": massnahme, "quelle": quelle[0], "url": REPO + quelle[1]}
            for key, titel, formel, massnahme, quelle in felder]


def _luecken():
    felder = [
        ("netto", "Nettoeinkommen", "Abzüge und Transfers im Zielmonat sind ungeklärt.",
         "Haushaltsangaben und Regeln für Januar 2027 gemeinsam prüfen.",
         "B2 · Fehlende Regeln", "pilot/b2/README.md?plain=1#L38-L43"),
        ("freizeit", "Freie Zeit der Mutter", "Die Verwandte hat die bisherige Lücke abgedeckt.",
         "Tagebücher beider Personen getrennt vergleichen.",
         "P07 · Zeit je Person", "forschung/p07/README.md?plain=1#L7-L16"),
        ("arbeitsdruck", "Arbeitsdruck", "Bezahlte Stunden sagen wenig über die Intensität der Arbeit.",
         "Zeitdruck und Unterbrechungen am Arbeitsplatz vor und nach der Änderung erheben.",
         "B3 · Arbeitsdruck", "pilot/b3/README.md?plain=1#L15-L18"),
        ("befinden", "Befinden der Mutter", "Es fehlt ihre eigene Einschätzung der Belastung und Lebenszufriedenheit.",
         "Die Mutter zu beiden Themen getrennt befragen und ähnliche Familien vergleichen.",
         "B3 · Elternbefragung", "pilot/b3/README.md?plain=1#L26-L31"),
        ("kindeswohl", "Kindeswohl", "Öffnungszeiten belegen weder Teilnahme noch Betreuungsqualität.",
         "Anwesenheit und Qualität erfassen und das Wohlbefinden des Kindes altersgerecht prüfen.",
         "B3 · Entwicklung des Kindes", "pilot/b3/README.md?plain=1#L29-L31"),
    ]
    return [{"id": key, "titel": titel, "status": "offen", "wert": None, "grund": grund,
             "naechster_schritt": schritt, "quelle": quelle, "url": REPO + pfad}
            for key, titel, grund, schritt, quelle, pfad in felder]


def _studien(karten):
    quellen = b3.belege()
    befunde = [
        ("N03", "Passung der Kitazeiten", "beobachtet",
         "2023 berichteten 8 % der befragten Eltern im Osten und 15 % im Westen mindestens wöchentlich unpassende Zeiten. Befragt wurden Familien mit Betreuung vor der Einschulung.",
         "Die Anteile ergeben keine Minutenzahl für dieses Kind. Die Veröffentlichung gehört nur zum späteren Studienstand.",
         "Hüsken et al. (2025), Abb. 1.1", 2),
        ("Q37", "Arbeitsdruck nach 2015", "geschätzt",
         "Bei Beschäftigten ab 20 Wochenstunden stieg der berichtete Druck in stärker vom Mindestlohn betroffenen Berufen etwas mehr.",
         "Mit eigenen Trends für Berufsgruppen wird der Unterschied unsicherer. Die Studie erschien nach dem Stichtag.",
         "Nagler und Winkler (2026), Tab. 2", 1),
        ("Q27", "Lebenszufriedenheit der Eltern", "geschätzt",
         "Bei Familien nahe der damaligen Altersgrenze für den Kitazugang fanden sich Hinweise auf höhere Lebenszufriedenheit bei Müttern. Bei Vätern blieb der Befund unsicher.",
         "Erstmals Zugang zu erhalten unterscheidet sich von einer längeren Öffnung. Ein Unterschied zwischen den Geschlechtern ist damit ebenfalls ungeklärt.",
         "Schmitz (2020), Tab. 3–4", 0),
        ("Q39", "Entwicklung vor der Schule", "geschätzt",
         "Bei Schuleingangsuntersuchungen in Schleswig-Holstein hing der Befund zur sozial-emotionalen Reife davon ab, wie die Entwicklung der Gemeinden berücksichtigt wurde.",
         "Der örtliche Ganztagsausbau sagt wenig über die Wirkung einer einzelnen Stunde auf dieses Kind.",
         "Felfe und Zierow (2018), Tab. 6–7", 1),
    ]
    sichtbar = b3.sicht(karten, "aktuell")
    erlaubt = set(sichtbar["betreuung"]) | set(sichtbar["lohn"])
    if not {x[0] for x in befunde} <= erlaubt:
        raise ValueError("Studie außerhalb der B3-Karten")
    return [{"id": key, "titel": titel, "status": status, "befund": befund, "grenze": grenze,
             "quelle": quelle, "url": quellen[key]["links"][link]}
            for key, titel, status, befund, grenze, quelle, link in befunde]


def bericht():
    plan = lade(HERE / "plan.json")
    karten = b3.lade()
    kontext = {
        "haushalt": "Eine Mutter mit einem Job, ein Kind und eine Verwandte, die unbezahlt hilft.",
        "stichtag": plan["zeitstaende"]["wahl"]["schluss"],
        "monat": plan["protokolle"]["L1"]["ziel"],
        "woche": plan["protokolle"]["K1"]["ziel"][0],
        "geltungsbereich": "Ein Modellhaushalt. Das Kind braucht montags bis freitags von 8 bis 15 Uhr Betreuung einschließlich der Wegezeit der Mutter.",
        "unsicherheit": "Stunden, verfügbare Plätze und private Hilfe sind Annahmen. Die Varianten haben keine zugeordneten Wahrscheinlichkeiten. Eine Hochrechnung auf Deutschland ist ausgeschlossen.",
        "studienstand": karten["stand"],
    }
    return {"fassung": "C3.2", "kontext": kontext, "basis": zeile("Basis", 100, False),
            "varianten": [zeile(*x) for x in product(("A", "B"), STUNDEN, (False, True))],
            "kennzahlen": _kennzahlen(), "luecken": _luecken(), "studien": _studien(karten)}
