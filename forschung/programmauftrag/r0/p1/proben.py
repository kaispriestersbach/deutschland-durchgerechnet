"""Synthetische Prüfungen der Modellentscheidungen. Keine Parteirechnung."""
from datetime import date
from decimal import Decimal as D

if __package__:
    from .. import fallproben
else:
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import fallproben


SCHLUSS = date(2025, 2, 22)
INLAND = ("Bund", "Länder", "Kommunen", "Kassen")
KONTEN = INLAND + ("EU", "Haushalte", "Betriebe")


def zugelassen(kenntnis, geltung, monat, schluss=SCHLUSS):
    """Zeitliche Schranke für EINEN Beleg. Kein Ersatz für die inhaltliche Prüfung."""
    if None in (kenntnis, geltung, monat, schluss):
        return None
    return kenntnis <= schluss and geltung <= monat


def vergleich(a, b):
    for k in ("Modus", "Wissen", "Daten", "Referenzrecht", "Monat", "Population",
              "Einheit", "Preisbasis", "Schocks", "Abdeckung"):
        if not a.get(k) or a[k] == "?" or a[k] != b.get(k):
            raise ValueError(f"Unvereinbarer Vergleich bei {k}")
    if a["Modus"] == "Wahl" and a["Wissen"] != SCHLUSS.isoformat():
        raise ValueError("Falscher Informationsstand")
    if a["Wert"] is None or b["Wert"] is None:
        raise ValueError("Unbelegte Größe")
    return b["Wert"] - a["Wert"]


def zeitpfad(pfad):
    """HVPI als Näherung für Haushaltskaufkraft. Index 2025 = 100."""
    index = D(100)
    for jahr in range(2026, 2030):
        index *= 1 + D(pfad[str(jahr)]["HVPI_pct"]) / 100
        yield jahr, index


def fortschreibung(pfad, startwert):
    """Isolierter Modelltest ab 2026. Nur die jeweiligen Freibeträge ändern."""
    preise = dict(zeitpfad(pfad))
    for jahr, index in preise.items():
        faktor = index / preise[2026]
        for ref_index in (False, True):
            referenz = D(pfad[str(jahr)]["Grundfreibetrag_EUR"]) * (faktor if ref_index else 1)
            for ziel_index in (False, True):
                ziel = startwert * (faktor if ziel_index else 1)
                yield dict(Jahr=jahr, Preisindex=index,
                           Referenz_indexiert="ja" if ref_index else "nein",
                           Ziel_indexiert="ja" if ziel_index else "nein",
                           Referenz=referenz, Ziel=ziel, Abstand=ziel-referenz,
                           Abstand_in_Euro_2025=(ziel-referenz)*100/index)


def bedarf(buchungen):
    """Positive Beträge sind Mehrbedarf, negative Beträge Entlastung des Kontos.

    Ein Beleg erzeugt die spiegelbildliche Buchung. Negative Zahlung = Wegfall
    einer bisherigen Zahlung. Nur für die hier gezeigten Primärströme.
    """
    s = dict.fromkeys(KONTEN, D(0))
    gesehen = set()
    for beleg, von, an, betrag in buchungen:
        if not beleg or beleg in gesehen or von == an or von not in s or an not in s:
            raise ValueError(f"Fehlerhafte Buchung {beleg}")
        if betrag is None or not D(betrag).is_finite():
            raise ValueError(f"Offene Buchung {beleg}")
        gesehen.add(beleg)
        s[von] += D(betrag)
        s[an] -= D(betrag)
    return s


def muster():
    return [("Projekt", "Bund", "Betriebe", 120),
            ("Ersetzter Titel", "Bund", "Betriebe", -20),
            ("Länderanteil", "Länder", "Bund", 10),
            ("EU-Anteil", "EU", "Bund", 10),
            ("Vorgegebene Einnahme", "Haushalte", "Bund", 10)]


def verteilung(betrag, basen, kuerzung=False):
    """Konstanter Satz auf eine positive Basis. Keine indirekten Wirkungen."""
    if betrag < 0 or not basen or min(basen) < 0 or sum(basen) == 0:
        raise ValueError("Keine zulässige Deckungsbasis")
    if kuerzung and betrag > sum(basen):
        raise ValueError("Transferbestand reicht nicht aus")
    satz = D(betrag) / sum(basen)
    return satz, tuple(satz * b for b in basen)


def deckung(buchungen, weg, zins=D("0.03"), laufzeit=4):
    """Einmaliger Finanzierungsbedarf 2026. Nur externe Neuverschuldung.

    Die synthetische Steuer und der gekürzte Transfer betreffen Haushalte.
    Erstes Zinsjahr nach Aufnahme. Späterer Schuldendienst bleibt ungedeckt.
    """
    if weg not in ("Offen", "Steuer", "Kürzung", "Kredit"):
        raise ValueError("Finanzierung nicht beschrieben")
    if laufzeit <= 0 or zins < 0:
        raise ValueError("Ungültige Testannahme")
    buchungen = list(buchungen)
    s = bedarf(buchungen)
    for k in INLAND:
        if s[k] < 0:
            raise ValueError("Überschüsse benötigen eine eigene Verwendungsregel")
        if weg == "Steuer":
            buchungen.append(("Steuer " + k, "Haushalte", k, s[k]))
        if weg == "Kürzung":
            buchungen.append(("Kürzung " + k, k, "Haushalte", -s[k]))
    nach = bedarf(buchungen)
    for k in INLAND:
        kredit = nach[k] if weg == "Kredit" else D(0)
        rest = kredit
        for t in range(laufzeit + 1):
            primaer = nach[k] if t == 0 else D(0)
            neu = kredit if t == 0 else D(0)
            anfang = D(0) if t == 0 else rest
            z = anfang * zins
            tilgung = (anfang if t == laufzeit else kredit / laufzeit) if t else D(0)
            rest = anfang + neu - tilgung
            yield dict(Variante=weg, Ebene=k, Jahr=2026+t,
                       Bedarf_vor=s[k] if not t else 0,
                       Zusatzsteuer=s[k] if not t and weg == "Steuer" else 0,
                       Transferkürzung=s[k] if not t and weg == "Kürzung" else 0,
                       Primärbedarf=primaer, Zins=z, Tilgung=tilgung, Bruttokredit=neu,
                       Nettokredit=neu-tilgung, Restschuld=rest,
                       Kassenlücke=primaer+z+tilgung-neu)


def co2(erloes, gebunden, steuer, netz, dividende=0):
    if min(erloes, gebunden, steuer, netz, dividende) < 0:
        raise ValueError("Negative Verwendung")
    rest = erloes - gebunden - steuer - netz - dividende
    return max(0, rest), max(0, -rest)


def wegzug(bestand, freiwillig, vollzogen):
    # Tatsächliche Ereignisse müssen eindeutig sein. Doppelerfassung aufklären.
    return fallproben.wohnbestand(bestand, freiwillig, vollzogen)


def wohnungen(toechter, schwelle, konzern):
    if konzern is None:
        raise ValueError("Kontrolle ungeklärt")
    gruppen = [set().union(*toechter)] if konzern else toechter
    return len(set().union(*(g for g in gruppen if len(g) > schwelle)))


def anspruch(monat, erstmalig, r):
    if monat < 0:
        raise ValueError("Negative Beitragsmonate")
    if erstmalig is None or erstmalig < date(2026, 1, 1):
        return None  # Altfall oder ungeklärte Kohorte, keine Aussage zum Status quo
    schwelle = int(r["afd-20.1"]["Wert"]) * 12
    if monat < schwelle:
        return 0
    return (int(r["afd-20.2"]["Wert"])
            + (monat - schwelle) // 24 * int(r["afd-20.3"]["Wert"]))


def gesetz(pruefen, beschlossen, in_kraft):
    if in_kraft and not beschlossen:
        raise ValueError("Kein belegter Beschluss")
    if in_kraft:
        return "wirksam"
    if beschlossen:
        return "beschlossen"
    return "Prüfung" if pruefen else "offen"


def szenarien(r, pfad):
    """Je Frage eine prüfbare Gegenüberstellung. Beschriftungen in proben.csv."""
    def wert(i):
        return fallproben.wert(r, i)

    def luecke(weg, jahr):
        return sum(x["Kassenlücke"] for x in deckung(muster(), weg) if x["Jahr"] == jahr)

    def differenz(jahr):
        return wert("afd-49.1") - D(pfad[str(jahr)]["Grundfreibetrag_EUR"])

    def tarif(art):
        stufen = {"bsw-21."+str(i): {"Wert": w}
                  for i, w in enumerate(r["N10"]["Wert"].split("/"), 1)}
        return fallproben.vermoegen(stufen, 120_000_000, variante=art)

    def anspruch_geburt(vorher):
        betrag = wert("N70")
        return (betrag, 0) if vorher >= betrag else (0, betrag)

    def saldo_euro(kurs, fremd):
        return (100 * kurs - (40 if fremd else 40 * kurs)) / kurs

    def mindestlohn(erfasst):
        return max(0, wert("spd-26.1") - 13) * 100 if erfasst else 0

    def splitting(loehne, teilen):
        # Nur ein Freibetragsmodell, keine deutsche Einkommensteuer.
        frei = D(pfad["2026"]["Grundfreibetrag_EUR"])
        return (max(0, sum(loehne) - len(loehne) * frei) if teilen
                else sum(max(0, l - frei) for l in loehne))

    def anteile(basis):
        return D("0.20") * min(9000, basis)

    def steuer(satz_kapital):
        return 6000 * D("0.30") + 4000 * satz_kapital

    start = date(2026, 1, 1)
    kontrolle = date(2025, 3, 24)
    kohorte = {"A", "B", "C"}
    eigentum = [set(range(1600)), set(range(1600, 3001))]
    ergebnisse = {
        "Q01": (differenz(2025), differenz(2026)),
        "Q02": (luecke("Offen", 2026), luecke("Kredit", 2027)),
        "Q03": (saldo_euro(D("0.8"), False), saldo_euro(D("0.8"), True)),
        "Q04": (len(wegzug(kohorte, set(), set())), len(wegzug(kohorte, {"B"}, set()))),
        "Q05": (D(1500)*100/3000, D(1500)*100/2000),
        "Q06": tuple(fallproben.mindestrente(r, 40, 900, reihenfolge=v)
                     for v in ("Zuschlag zuerst", "Untergrenze zuerst")),
        "Q07": (tarif("Stufen"), tarif("Gesamtwert")),
        "Q08": tuple(splitting([40000, 0], teile) for teile in (False, True)),
        "Q09": tuple(D(1) - D("0.20") - entzug for entzug in (D("0.60"), D("0.90"))),
        "Q10": (mindestlohn(False), mindestlohn(True)),
        "Q11": (anspruch_geburt(19999)[0], anspruch_geburt(20000)[0]),
        "Q12": (co2(100, 20, 50, 40)[1], co2(120, 20, 50, 40)[1]),
        "Q13": (gesetz(True, False, False), gesetz(True, True, True)),
        "Q14": tuple(wohnungen(eigentum, wert("linke-7.3"), k) for k in (False, True)),
        "Q15": tuple(max(0, lohn - wert("union-22.3")) for lohn in (1999, 2001)),
        "Q16": (anteile(6000), anteile(6000 * wert("linke-24.3"))),
        "Q17": (steuer(D("0.25")), steuer(D("0.30"))),
        "Q18": tuple(anspruch(m, start, r) for m in (59, 60)),
    }
    if zugelassen(kontrolle, date(2025, 3, 25), start) is not False:
        raise ValueError("Spätere Rechtsänderung im Wahllauf")
    return ergebnisse
