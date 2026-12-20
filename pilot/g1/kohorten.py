"""Künstliche Jahrgänge und getrennte Zugangsvarianten. Alle Angaben in Kunstpersonen."""
from collections import Counter
from typing import NamedTuple

from pilot.g1.q30 import VARIANTEN, fordere


class Kohorte(NamedTuple):
    jahrgang: int
    geschlecht: str
    seit: int
    qualifikation: str


QUALI = ("abschluss", "ohne_abschluss", "offen")


def gruppe(jahrgang, seit, anzahl):
    fordere(type(anzahl) is int and anzahl >= 0, "Ungültige Gruppengröße")
    return Counter(Kohorte(jahrgang, "w" if i % 2 == 0 else "m", seit, QUALI[(i // 2) % 3])
                   for i in range(anzahl))


def start():
    bestand = Counter()
    for alter in range(80):
        j = 2024 - alter
        bestand.update(gruppe(j, j, 30 if 50 <= alter <= 69 else 20))
    return bestand


def gueltig(gruppen, jahr):
    fordere(isinstance(gruppen, Counter), "Kohorten je Ereignis erforderlich")
    for k, n in gruppen.items():
        fordere(isinstance(k, Kohorte) and type(n) is int and n > 0
                and type(k.jahrgang) is int and type(k.seit) is int
                and k.jahrgang <= k.seit <= jahr and k.geschlecht in ("w", "m")
                and k.qualifikation in QUALI, "Ungültige Kohorte oder Anzahl")


def schritt(jahr, alt, geboren, gestorben, zu, fort):
    fordere(type(jahr) is int and 2025 <= jahr <= 2045, "Jahr außerhalb der Probe")
    for gruppen in (alt, gestorben, fort):
        gueltig(gruppen, jahr - 1)
    for gruppen in (geboren, zu):
        gueltig(gruppen, jahr)
    fordere(all(k.jahrgang == k.seit == jahr for k in geboren)
            and all(k.seit == jahr and k.jahrgang < jahr for k in zu), "Ereigniszeit prüfen")
    abgang = gestorben + fort
    fordere(all(alt[k] >= n for k, n in abgang.items()), "Mehrfachabgang oder Fehlbestand")
    neu = (alt - abgang) + geboren + zu
    for k in set(alt) | set(neu):
        fordere(neu[k] == alt[k] + geboren[k] - gestorben[k] + zu[k] - fort[k],
                "Kohortenbilanz verletzt")
    return neu


def bestand(jahr, gruppen):
    gueltig(gruppen, jahr)
    altersklassen = dict.fromkeys(("unter20", "20bis66", "ab67"), 0)
    zugang = {weg: dict.fromkeys(QUALI, 0) for weg in ("sofort", "nach_zwei_jahren")}
    dauer = dict.fromkeys(("seit_geburt", "unter_zwei", "zwei_bis_vier", "ab_fuenf"), 0)
    for k, n in gruppen.items():
        alter = jahr - k.jahrgang
        klasse = "unter20" if alter < 20 else "20bis66" if alter <= 66 else "ab67"
        altersklassen[klasse] += n
        if klasse == "20bis66":
            jahre = jahr - k.seit
            band = ("seit_geburt" if k.seit == k.jahrgang else "unter_zwei" if jahre < 2 else
                    "zwei_bis_vier" if jahre < 5 else "ab_fuenf")
            dauer[band] += n
            zugang["sofort"][k.qualifikation] += n
            if jahre >= 2:
                zugang["nach_zwei_jahren"][k.qualifikation] += n
    fordere(sum(dauer.values()) == sum(zugang["sofort"].values()) == altersklassen["20bis66"],
            "Zugang oder Aufenthaltsdauer unvollständig")
    return {"gesamt": sum(gruppen.values()), **altersklassen,
            "aufenthalt_20bis66": dauer, "zugang_20bis66": zugang}


def lauf(variante):
    fordere(variante in VARIANTEN, "Unbekannte Wanderungsvariante")
    alt = start()
    pfad = {"2024": bestand(2024, alt)}
    fordere(pfad["2024"]["gesamt"] == 1800, "Ausgangsbestand prüfen")
    for jahr in range(2025, 2046):
        # Technische Ordnung niedrig, mittel, hoch. Keine nationale Skalierung.
        zuzahl = {"W1": 7, "W2": 9, "W3": 11}[variante]
        geboren = gruppe(jahr, jahr, 10)
        gestorben = gruppe(jahr - 75, jahr - 75, 20)
        zu = gruppe(jahr - 25, jahr, zuzahl)
        fort = gruppe(jahr - 45, jahr - 45, 4)
        neu = schritt(jahr, alt, geboren, gestorben, zu, fort)
        g, s, z, f = [sum(t.values()) for t in (geboren, gestorben, zu, fort)]
        daten = bestand(jahr, neu)
        fordere(daten["gesamt"] == pfad[str(jahr - 1)]["gesamt"] + g - s + z - f,
                "Gesamtbilanz verletzt")
        pfad[str(jahr)] = dict(daten, geboren=g, gestorben=s, zu=z, fort=f, wanderung=z - f)
        alt = neu
    return pfad
