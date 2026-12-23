"""Messregeln für künstliche P04-Fälle. Keine Schätzung von Reformwirkungen."""

from calendar import monthrange
from datetime import timedelta
from statistics import NormalDist


def monatsbrutto(jobs, *, vollstaendig, ohne_verdienst=False):
    """L1 in Cent. Ein Eintrag je Job, None für eine fehlende Abrechnung."""
    if type(vollstaendig) is not bool or type(ohne_verdienst) is not bool:
        raise ValueError("Nachweisstatus muss ausdrücklich gesetzt sein")
    # Datenimporte können die Abrechnungen nur einmal liefern.
    jobs = tuple(jobs)
    if any(x is not None and (type(x) is not int or x < 0) for x in jobs):
        raise ValueError("Brutto je Job als nichtnegative ganze Cent angeben")
    if ohne_verdienst:
        if not vollstaendig or jobs:
            raise ValueError("Widerspruch zum belegten Monat ohne Verdienst")
        return 0
    if not vollstaendig or not jobs or None in jobs:
        return None
    return sum(jobs)


def zielmontag(start):
    """Erster Montag ab dem Datum sechs Monate nach dem Angebotsstart."""
    jahr, monat = divmod(start.month - 1 + 6, 12)
    jahr += start.year
    monat += 1
    tag = min(start.day, monthrange(jahr, monat)[1])
    ziel = start.replace(year=jahr, month=monat, day=tag)
    return ziel + timedelta(days=(-ziel.weekday()) % 7)


def minuten(fenster):
    """Vereinigung halboffener Intervalle eines lokalen Kalendertags."""
    vereinigt = set()
    for anfang, ende in fenster:
        if type(anfang) is not int or type(ende) is not int or not 0 <= anfang < ende <= 1440:
            raise ValueError("Zeitfenster in Tagesminuten, ggf. an Mitternacht teilen")
        vereinigt.update(range(anfang, ende))
    return vereinigt


def wochenluecke(bedarf, verfuegbar):
    """K1 als Unter- und Obergrenze. [] ist bestätigt leer, None ist unbekannt."""
    if len(bedarf) != 7 or len(verfuegbar) != 7:
        raise ValueError("Sieben Tage einschließlich Wochenende erforderlich")
    unten = oben = 0
    for soll, offen in zip(bedarf, verfuegbar):
        if soll is None:
            raise ValueError("Ursprünglicher Bedarf fehlt")
        benoetigt = minuten(soll)
        if offen is None:
            oben += len(benoetigt)
        else:
            fehlt = len(benoetigt - minuten(offen))
            unten += fehlt
            oben += fehlt
    return unten, oben


def differenz(a, b):
    """Grenzen der Differenz für zwei Bereiche, ohne Verteilungsannahme."""
    if a[0] > a[1] or b[0] > b[1]:
        raise ValueError("Ungültige Bereichsgrenzen")
    return a[0] - b[1], a[1] - b[0]


def praezisionsfaktor():
    """Normalapproximation für zwei zweiseitige Haupttests und 80 % Teststärke."""
    normal = NormalDist()
    return normal.inv_cdf(1 - 0.05 / 2 / 2) + normal.inv_cdf(0.80)


if __name__ == "__main__":
    print("L1 · Cent für drei Ausgangspersonen",
          [monatsbrutto([150000], vollstaendig=True),
           monatsbrutto([], vollstaendig=True, ohne_verdienst=True),
           monatsbrutto([], vollstaendig=False)])
    bedarf = [[(480, 900)]] * 5 + [[], []]
    angebot = [[(420, 840)]] * 5 + [[], []]
    for name, mittwoch in [("regulär", [(420, 840)]), ("geschlossen", []),
                           ("Ersatz", [(540, 780)]), ("unbekannt", None)]:
        angebot[2] = mittwoch
        print("K1 · Mittwoch", name, "· Minuten pro Woche", wochenluecke(bedarf, angebot))
    print("Näherung für den größten Standardfehler · δ geteilt durch", round(praezisionsfaktor(), 3))
