"""P10-Messfunktionen für getrennte Prüfungen. Keine Datenbeschaffung oder Freigabe."""

from datetime import date
from math import ceil, isfinite
from statistics import mean


def fordere(ok, text):
    if not ok:
        raise ValueError(f"P10 · {text}")


def zahl(x):
    return type(x) in (float, int) and isfinite(x)


def verfuegbar(stand, schluss):
    """Erstverfügbarkeit exakt dieser Fassung. Unbekannt ist ausgeschlossen."""
    if not stand:
        return False
    return date.fromisoformat(stand) <= date.fromisoformat(schluss)


def trenne(entwicklung, kalibrierung, pruefung):
    """Die Kennungen müssen bereits alle abhängigen Beobachtungen bündeln."""
    mengen = []
    for gruppe in (entwicklung, kalibrierung, pruefung):
        fordere(isinstance(gruppe, list) and gruppe and
                all(isinstance(s, str) and s.strip() == s and s for s in gruppe),
                "Fehlende oder ungültige Prüfverbünde")
        fordere(len(gruppe) == len(set(gruppe)), "Doppelter Verbund")
        fordere(all(set(gruppe).isdisjoint(alt) for alt in mengen), "Datenüberschneidung")
        mengen.append(set(gruppe))


def pruefstatus(fehler, gewinn, mindestdifferenz, toleranz):
    """Betragsfehler und Gewinn (Referenzfehler minus Modellfehler) getrennt prüfen."""
    if None in (fehler, gewinn, mindestdifferenz, toleranz):
        return "gesperrt"
    fordere(all(map(zahl, (fehler, gewinn, mindestdifferenz, toleranz))) and
            min(fehler, mindestdifferenz, toleranz) >= 0, "Ungültige Grenzprüfung")
    if fehler > toleranz or gewinn < mindestdifferenz:
        return "gesperrt"
    return "Rechenkriterium erfüllt"


def vorhersage(plan, historie, stand):
    """Nur 2008–2028, pro Beschäftigungsumfang und gleichem Quartal eine Zeitreihe."""
    fordere(verfuegbar(stand, plan["informationsschluss"]), "Zu späte Eingangsfassung")
    fordere(set(historie) == set(plan["gruppen"]), "Unvollständige Beschäftigungsgruppen")
    prognosen = {}
    for gruppe, daten in historie.items():
        erwartet = {f"{jahr}-{q[-2:]}" for jahr in range(2008, 2029) for q in plan["quartale"]}
        fordere(set(daten) == erwartet, "Zeitreihe lückenhaft oder außerhalb des Fensters")
        fordere(all(zahl(x) and x > 0 for x in daten.values()), "Ungültiger Index")
        prognosen[gruppe] = {}
        for ziel in plan["quartale"]:
            werte = [daten[f"{j}-{ziel[-2:]}"] for j in range(2008, 2029)]
            prognosen[gruppe][ziel] = {}
            for name, faktor in (("fortschreibung", 0), ("trend", 1)):
                punkte = [b + faktor * (b - a) for a, b in zip(werte, werte[1:])]
                fehler = sorted(abs(p - y) for p, y in zip(punkte[:-1], werte[2:]))
                radius = fehler[ceil(plan["niveau"] * len(fehler)) - 1]
                p = punkte[-1]
                fordere(zahl(p) and p > 0 and zahl(radius), "Unplausible Prognose")
                prognosen[gruppe][ziel][name] = [p, max(0, p - radius), p + radius]
    return prognosen


def guete(werte, prognosen, niveau):
    """Prognosefehler = Vorhersage minus Beobachtung. Randtreffer sind eingeschlossen."""
    fordere(zahl(niveau) and 0 < niveau < 1 and len(werte) == len(prognosen) > 0,
            "Leere oder ungleiche Prüfreihen oder ungültiges Intervallniveau")
    fehler, treffer, breiten, scores = [], [], [], []
    for y, intervall in zip(werte, prognosen):
        fordere(isinstance(intervall, (list, tuple)) and len(intervall) == 3,
                "Punkt und zwei Grenzen erforderlich")
        p, unten, oben = intervall
        fordere(all(map(zahl, (y, p, unten, oben))) and unten <= p <= oben,
                "Wert fehlt oder Intervall ist ungültig")
        fehler.append(p - y)
        treffer.append(unten <= y <= oben)
        breiten.append(oben - unten)
        scores.append(oben - unten + 2 * max(unten - y, y - oben, 0) / (1 - niveau))
    return dict(n=len(werte), mae=mean(map(abs, fehler)), bias=mean(fehler),
                trefferrate=mean(treffer), breite=mean(breiten), winkler=mean(scores))


def auswerten(plan, prognosen, beobachtungen):
    """Eine Ergebnisfassung je Aufruf, keine Mischung von Veröffentlichungsständen."""
    fordere(set(plan["gruppen"]) == set(prognosen) == set(beobachtungen), "Fehlende Gruppe")
    bericht = {}
    for gruppe in plan["gruppen"]:
        reihe, ist = prognosen[gruppe], beobachtungen[gruppe]
        order = plan["quartale"]
        fordere(set(order) == set(reihe) == set(ist), "Quartale stimmen nicht überein")
        fordere(all(zahl(x) and x > 0 for x in ist.values()), "Ungültiger beobachteter Index")
        fordere(all(set(reihe[q]) == {"fortschreibung", "trend"} for q in order),
                "Unvollständiges Modellpaar")
        ergebnis = {name: guete([ist[q] for q in order], [reihe[q][name] for q in order],
                               plan["niveau"]) for name in ("fortschreibung", "trend")}
        ergebnis["mae_gewinn"] = ergebnis["fortschreibung"]["mae"] - ergebnis["trend"]["mae"]
        ergebnis["winkler_gewinn"] = (ergebnis["fortschreibung"]["winkler"]
                                       - ergebnis["trend"]["winkler"])
        ergebnis["freigabe"] = False
        bericht[gruppe] = ergebnis
    return bericht


def kontrast(vorher, nachher, vergleich_vorher, vergleich_nachher, drift):
    """Prüft eine angenommene zusätzliche Änderung der unbehandelten Betroffenen."""
    fordere(all(map(zahl, (vorher, nachher, vergleich_vorher, vergleich_nachher, drift))),
            "Kein vollständiger Vergleich")
    return (nachher - vorher) - (vergleich_nachher - vergleich_vorher) - drift


def gemeinsame_ziehung(paare, start, anzahl):
    """Prüfbeispiel für einen Abrechnungsweg. Jede Ziehung bewahrt die Paarung."""
    from random import Random

    fordere(type(anzahl) is int and anzahl > 0 and type(start) is int and paare,
            "Ziehungsplan fehlt")
    for satz, stunden in paare:
        fordere(zahl(satz) and zahl(stunden) and min(satz, stunden) >= 0, "Ungültiges Paar")
    zufall = Random(start)
    return [zufall.choice(paare) for _ in range(anzahl)]


def priorprobe(vorwissen, datenmittel, daten_se):
    """Analytische Gegenprobe für Normalprior und eine Normalbeobachtung mit bekanntem SE."""
    fordere(zahl(datenmittel) and zahl(daten_se) and daten_se > 0 and len(vorwissen) >= 2,
            "Zwei Priore und positiver Standardfehler erforderlich")
    ergebnisse = {}
    for name, (lage, sd) in vorwissen.items():
        fordere(zahl(lage) and zahl(sd) and sd > 0, "Ungültiger Prior")
        var = 1 / (1 / sd**2 + 1 / daten_se**2)
        mittel = var * (lage / sd**2 + datenmittel / daten_se**2)
        ergebnisse[name] = {"vorher": (lage, (sd**2 + daten_se**2)**0.5),
                            "posterior": (mittel, var**0.5),
                            "nachher": (mittel, (var + daten_se**2)**0.5)}
    return ergebnisse


def szenariospanne(paare):
    """Reform minus Basis je benanntem Szenario, keine Wahrscheinlichkeitsgewichte."""
    fordere(isinstance(paare, dict) and len(paare) >= 2, "Szenarien fehlen")
    differenzen = {}
    for name, (basis, reform) in paare.items():
        fordere(isinstance(name, str) and name.strip() and zahl(basis) and zahl(reform),
                "Szenarienpaar fehlt")
        differenzen[name] = reform - basis
    return differenzen, (min(differenzen.values()), max(differenzen.values()))
