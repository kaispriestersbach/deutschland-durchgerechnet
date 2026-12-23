"""Ereignisse ohne EVS-Häufigkeit. Unterschiedliche Einheiten, niemals zusammenzählen."""
from decimal import Decimal
from ...r1.konten import anteil, fordere
from ..tarife import tarif


def kauf(betrag, erwachsene, kinder, p, w, land=True):
    """Erstmaliger Selbstbezug durch Familie. Nur betroffener Teil des Kaufpreises in Euro."""
    fordere(betrag >= 0 and erwachsene > 0 and kinder >= 0, "Kaufpreis oder Familie")
    frei = {"afd": betrag, "bsw": betrag if kinder else 0,
            "fdp": w["fdp-45.5"]+w["fdp-45.6"]*kinder,
            "union": (250000*erwachsene+150000*kinder) if land else 0}
    return max(0, betrag-frei[p])


def geburt(vorbeitraege, w):
    fordere(vorbeitraege >= 0, "Vorbeiträge")
    wert = w["N70"]
    return (wert, 0) if vorbeitraege >= wert else (0, wert)


def proben(reg, w):
    tab = []

    def fall(ids, annahme, groesse, wert, einheit="EUR"):
        p, = {reg[nr]["Partei"] for nr in ids.split()}
        tab.append(dict(Partei=p, Regeln=ids, Voraussetzung=annahme, Ergebnisart=groesse,
                        Betrag=wert, Einheit=einheit))

    for p, ids in [("afd", "afd-35.1"), ("bsw", "bsw-z017018.1"), ("fdp", "fdp-45.5 fdp-45.6"),
                   ("union", "K-union-034-006.1")]:
        for preis in (600000, 900000):
            fall(ids, f"Familie 2+2, erstes selbstgenutztes Haus für {preis} Euro, Land setzt um",
                 "Restbasis Grunderwerbsteuer", kauf(preis, 2, 2, p, w))
    fall("afd-35.2", "Auslandskäufer außerhalb EU, keine Selbstnutzung, 300000 Euro",
         "Steuer im Szenario", anteil(300000, 100*w["afd-35.2"]))
    for prozent in (50, 51):
        fall("linke-z011042.1", f"Erwerb von {prozent} Prozent an Objekt für 1 Mio.",
             "Basis aus diesem Eingriff", 10000*prozent if prozent > w["linke-z011042.1"] else 0)
    for ids in ("N09", "K-spd-019-030.1"):
        fall(ids, "Verkauf nach elf Jahren mit 40000 Euro Gewinn, nicht selbst genutzt",
             "zusätzliche Basis bei vollständiger Einbeziehung", 40000)
    for nr in ("linke-17.1", "linke-17.2", "linke-17.3"):
        fall(nr, "10000 Euro in unterstellten unkooperativen Staat", "Bruttoeinbehalt", 100*w[nr])
    for betrag in (19999, 20000):
        sofort, spaeter = geburt(betrag, w)
        text = f"Geburt nach {betrag} Euro Vorbeiträgen, vollständige Gutschrift unterhalb Grenze"
        fall("N70", text, "Sofortzahlung", sofort)
        fall("N70", text, "Gutschrift für spätere Beiträge", spaeter)
    for wert in (300, 2600):
        fall("gruene-50.1 gruene-50.2", f"Monatsanspruch vor Grenzen {wert} Euro", "Elterngeld",
             min(w["gruene-50.2"], max(wert, w["gruene-50.1"])))
        fall("linke-25.2", f"Vor Mindestbetrag {wert} Euro", "nur Anhebung zur Untergrenze",
             max(0, w["linke-25.2"]-wert))
    fall("fdp-30.2", "Eltern teilen 4 und 10 Monate", "volle Dauer", w["fdp-30.2"], "Monate")
    monate = w["K-spd-026-015.1"]*2+w["K-spd-026-016.1"]
    fordere(monate == w["N34"], "Monate doppelt gezählt")
    fall("N34 K-spd-026-015.1 K-spd-026-016.1", "Voll ausgeschöpft", "gesamte Dauer", monate, "Monate")
    for nr, typ in [("gruene-50.5", "je Elternteil"), ("gruene-50.6", "alleinerziehend")]:
        fall(nr+" gruene-51.1", "13 Jahre, ein Kind, Anspruch "+typ, "Kinderkrankengeld",
             w[nr] if 13 < w["gruene-51.1"] else 0, "Tage")
    for nr in ("spd-29.2", "fdp-8.4", "union-2.4", "spd-38.4", "afd-17.1"):
        p = reg[nr]["Partei"]
        basis = 4200000
        frei = 100*(min(2500, w[nr]) if nr == "spd-38.4" else w[nr] if nr == "afd-17.1" else 1200)
        fall(nr, "42000 Euro Basis, erfüllte Bedingung, 1200 Zuschläge bzw. 2500 Führerschein oder Rentnerfreibetrag",
             "isolierte Tarifersparnis vor Soli und Beiträgen",
             (tarif(basis, p, w)-tarif(basis-frei, p, w))/100)
    fall("bsw-28.1", "Langjährig versichert, letztes Monatsnetto 2200 Euro, kein Angebot",
         "Monatszahlung", anteil(2200, 100*w["bsw-28.1"]))
    abgabe = anteil(10000000, 100*w["linke-11.1"])
    fall("linke-11.1 linke-11.2", "10 Mio. steuerpflichtig zum Höchstsatz, zinsfreie Raten",
         "eine Jahresrate, kein jährlicher Neuanspruch", abgabe/w["linke-11.2"])
    for monat in (6, 7, 12, 13):
        fall("afd-24.1", f"Erwerbsfähig, laufender Bezugsmonat {monat}", "Arbeitspflicht im Test",
             int(monat > w["afd-24.1"]), "ja=1")
        fall("fdp-19.1", f"Erstbezug, Monat {monat}", "Intensivphase", int(monat <= w["fdp-19.1"]), "ja=1")
    for alter in (24, 25):
        fall("linke-25.7", f"Alter {alter}, Ende am 25. Geburtstag", "Altersbedingung erfüllt",
             int(alter < w["linke-25.7"]), "ja=1")
    for beitrag in (90, 200):
        fall("bsw-33.1", f"Erstes Vereinsjahr, Beitrag {beitrag} Euro", "Zuschuss bei voller Nutzung",
             min(beitrag, w["bsw-33.1"]))
        fall("linke-26.1", f"Vereinszugang, Beitrag {beitrag} Euro", "ersparter Beitrag", beitrag)
    for jahre in (2, 3, 4, 5):
        minimum = w["afd-20.1"]
        dauer = 0 if jahre < minimum else w["afd-20.2"]+(jahre-minimum)//2*w["afd-20.3"]
        fall("afd-20.1 afd-20.2 afd-20.3 afd-z022001.1",
             f"Erste Beschäftigung 2026, unfreiwilliger Jobverlust nach {jahre} vollen Jahren",
             "Bezugsdauer", dauer, "Monate")
    fall("afd-15.3", "Anspruch ab Geburt durchgängig, ohne Rendite", "Depotbeiträge bis 18",
         18*12*w["afd-15.3"])
    for alter in (2, 3):
        fall("afd-16.4", f"Eigenbetreuung mit {alter} Jahren", "Altersbedingung erfüllt",
             int(alter < w["afd-16.4"]), "ja=1")
    for monat in (3, 4):
        fall("linke-6.8", f"Bescheid nach {monat} vollen Monaten", "Frist gewahrt",
             int(monat <= w["linke-6.8"]), "ja=1")
    fall("linke-44.3", "Weiterbildung nach Jobverlust, letztes Monatsnetto 2200 Euro",
         "Monatszahlung", anteil(2200, 100*w["linke-44.3"]))
    fall("linke-24.6", "Berechtigt mit 1100 Euro, keine weiteren Einkünfte",
         "monatlicher Mindestzuschlag ohne Mietzuschuss", max(0, w["linke-24.6"]-1100))
    fall("linke-18.1", "Ein Wertpapierkauf für 10000 Euro", "Steuer einer Seite",
         100*Decimal(reg["linke-18.1"]["Wert"].replace(",", ".")))
    for lohn in (9000, 13000):
        fall("linke-24.3", f"{lohn} Euro Monatslohn, fiktive Grenze 6000 Euro",
             "neue Rentenbeitragsbasis", min(lohn, 6000*w["linke-24.3"]))
        fall("linke-30.1 linke-30.2 K-linke-018-005.2", f"{lohn} Euro Monatslohn plus 200 Euro Ertrag",
             "Krankenbeitragsbasis, Lohn auch ungekürzt in Pflegebasis", lohn+200)
    for nr, grund in [("fdp-27.8", "rechtskräftig vollziehbare und zumutbare Ausreise, Regelfall"),
                     ("fdp-27.9", "aktive Behinderung der Identitätsfeststellung"),
                     ("K-bsw-037-001.2", "fehlendes Aufenthaltsrecht")]:
        fall(nr, grund+", 600 Euro für einen Monat, keine Ersatzleistung angenommen",
             "Änderung der Auszahlung", -600)
    for nr in ("K-afd-026-010.1", "fdp-27.3"):
        for ersatz in (450, 600):
            fall(nr, f"Kriegsflüchtling aus der Ukraine, Statuswechsel von 600 auf {ersatz} Euro angenommen",
                 "monatliche Änderung einschließlich Ersatz", ersatz-600)
    for nr, grund in [("bsw-z022015.1", "unbegründete Ablehnung einer Maßnahme"),
                      ("fdp-z019029.1", "fehlende Initiative, erste Stufe"),
                      ("union-z031030.2", "festgestellter Verstoß")]:
        for quote in (10, 30):
            fall(nr, f"{grund}, 600 Euro, zusätzliche Kürzung um angenommene {quote} % für einen Monat",
                 "Änderung der Auszahlung", -6*quote)
    return tab
