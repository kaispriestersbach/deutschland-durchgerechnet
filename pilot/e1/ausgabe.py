"""Geschlossenen Ausgabekanal ausschließlich an zwölf fest eingebauten Kunstfällen prüfen."""
from collections import Counter
import json


# Frei konstruierte Schulungswerte. Keine Einlesefunktion, kein Zugriff auf Forschungsdaten.
WERTE = tuple(range(100, 220, 10))
GRUPPEN = {
    "alle": range(12), "elf": range(11), "zwei": range(2), "erste_sechs": range(6),
    "letzte_sechs": range(6, 12), "erste_fuenf": range(5), "naechste_sechs": range(5, 11),
}
MINDESTZAHL = 3  # Testkonvention ohne Gültigkeit für echte Datenstellen.


def _summe(gruppe):
    return sum(WERTE[i] for i in GRUPPEN[gruppe])


def pruefe_folge(anfragen):
    """Gemeinsames Prüfprotokoll über alle Anfragen, Reihenfolge und Teilmengen hinweg."""
    historie = []
    urteile = []
    for anfrage in anfragen:
        if (type(anfrage) is not dict or set(anfrage) != {"gruppe", "summe_cent"}
                or type(anfrage["gruppe"]) is not str or anfrage["gruppe"] not in GRUPPEN):
            raise ValueError("Keine zulässige Kunstfallausgabe")
        gruppe = anfrage["gruppe"]
        if type(anfrage["summe_cent"]) is not int or anfrage["summe_cent"] != _summe(gruppe):
            raise ValueError("Unbestätigte Summe")
        # Gleiches Mitgliedschaftsmuster bedeutet Zugehörigkeit zu denselben Teilgruppen.
        vorschlag = historie + [gruppe]
        klassen = Counter(tuple(i in GRUPPEN[g] for g in vorschlag) for i in range(len(WERTE)))
        if len(GRUPPEN[gruppe]) < MINDESTZAHL:
            urteile.append("Kleingruppe gesperrt")
        elif min(klassen.values()) < MINDESTZAHL:
            urteile.append("Differenz gesperrt")
        else:
            urteile.append("Technische Probe bestanden")
            historie = vorschlag
    return urteile


def probe():
    def test(*gruppen):
        return pruefe_folge([{"gruppe": g, "summe_cent": _summe(g)} for g in gruppen])

    # Keine Ausgabe von Gruppensummen oder Mitgliedschaften aus dem Prüfprozess.
    if _summe("alle") - _summe("elf") != WERTE[-1]:
        raise ValueError("Kunstfall nicht nachvollziehbar")
    return {"einzelgruppe": test("zwei")[-1], "ueberlappung": test("alle", "elf")[-1],
            "dreierfolge": test("alle", "erste_fuenf", "naechste_sechs")[-1],
            "kontrolle": test("erste_sechs", "letzte_sechs")[-1]}


if __name__ == "__main__":
    print(json.dumps(probe(), sort_keys=True))
