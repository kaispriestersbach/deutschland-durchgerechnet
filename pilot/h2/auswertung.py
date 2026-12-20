"""Reine Prüfregeln für technische Proben. Keine Freigabe und keine Prognoseerstellung."""
from forschung.p10.validierung import guete, pruefstatus, zahl
from pilot.f5.h2 import fordere

MODELLE = ("fortschreibung", "trend")
TESTS = ("MAE", "BIAS", "DECKUNG", "BREITE")
NACHARBEIT = {
    "MAE": "Vorjahreswert, Trend und zeitgleiche Schocks einzeln prüfen.",
    "BIAS": "Richtung, Basiswechsel, Saison und Auswahl der Beschäftigungsgruppe prüfen.",
    "DECKUNG": "Abhängige Fehler, Intervallradius und Zahl unabhängiger Prüfperioden prüfen.",
    "BREITE": "Breite und Strafe für verfehlte Grenzen getrennt nachrechnen.",
}


def bewerte(m, grenzen, niveau):
    """Prüft absolute Grenzen. Nur MAE und Winkler verlangen einen Referenzvorteil."""
    trend = m["trend"]
    werte = {"MAE": (trend["mae"], m["mae_gewinn"]),
             "BIAS": (abs(trend["bias"]), None),
             "DECKUNG": (abs(trend["trefferrate"] - niveau), None),
             "BREITE": (trend["winkler"], m["winkler_gewinn"])}
    urteile = {}
    for k, (fehler, gewinn) in werte.items():
        t = grenzen[k]
        tol, mindest = t["toleranz"], t["mindestdifferenz"]
        if gewinn is None:
            fordere(mindest in (0, None), "Keine vergleichende Grenze für Bias oder Deckung")
        status = pruefstatus(fehler, 0 if gewinn is None else gewinn, mindest, tol)
        urteile[k] = {"fehler": fehler, "gewinn": gewinn, "toleranz": tol,
                      "mindestdifferenz": mindest, "status": status, "freigabe": False}
    return urteile


def je_gruppe(p, prognosen, ist, grenzen):
    """Fehlt eine Zelle, bleibt die gesamte zugehörige Gruppenwertung ausstehend."""
    fordere(set(prognosen) == set(p["gruppen"]) == set(ist), "Falsche Beschäftigungsgruppen")
    q = p["quartale"]
    ausgabe = {}
    for gruppe in p["gruppen"]:
        ziel, werte = prognosen[gruppe], ist[gruppe]
        fordere(set(q) == set(ziel) == set(werte) and all(set(x) == set(MODELLE)
                for x in ziel.values()), "Andere Zielzellen oder Modellnamen")
        fehlend = [k for k in q if werte[k] is None]
        fordere(all(x is None or (zahl(x) and x > 0) for x in werte.values()), "Ungültiger Index")
        if fehlend:
            ausgabe[gruppe] = {"ausstehend": fehlend, "guete": None, "kriterien": None,
                               "nacharbeit": ["Erstveröffentlichung klären. Keine Ersatzperiode."],
                               "freigabe": False}
            continue
        zellen, masse = {}, {}
        for modell in MODELLE:
            intervalle = [ziel[k][modell] for k in q]
            masse[modell] = guete([werte[k] for k in q], intervalle, p["niveau"])
            zellen[modell] = {}
            for k, (punkt, unten, oben) in zip(q, intervalle):
                y = werte[k]
                zellen[modell][k] = {"ist": y, "punkt": punkt, "unten": unten, "oben": oben,
                                      "fehler": punkt-y, "absolut": abs(punkt-y),
                                      "treffer": unten <= y <= oben}
        for feld in ("mae", "winkler"):
            masse[feld+"_gewinn"] = masse["fortschreibung"][feld] - masse["trend"][feld]
        urteile = bewerte(masse, grenzen, p["niveau"])
        nacharbeit = [{"kriterium": k, "auftrag": NACHARBEIT[k], "alte_aussage": "gesperrt",
                       "ursache": None, "neuer_test": "NEU-1"}
                      for k, a in urteile.items() if a["status"] == "gesperrt"]
        ausgabe[gruppe] = {"ausstehend": [], "zellen": zellen, "guete": masse,
                           "kriterien": urteile, "nacharbeit": nacharbeit, "freigabe": False}
    return ausgabe


def revision(p, erst, neu):
    """Je Zelle gilt bei unveränderter Prognose ΔFehler = −ΔBeobachtung."""
    ausgabe = {}
    for g in p["gruppen"]:
        if erst[g]["ausstehend"] or neu[g]["ausstehend"]:
            ausgabe[g] = None
            continue
        delta = {}
        for q in p["quartale"]:
            a = erst[g]["zellen"]["trend"][q]
            b = neu[g]["zellen"]["trend"][q]
            diff = b["ist"]-a["ist"]
            for modell in MODELLE:
                x, y = [stand[g]["zellen"][modell][q] for stand in (erst, neu)]
                fordere(all(x[k] == y[k] for k in ("punkt", "unten", "oben"))
                        and x["ist"] == a["ist"] and y["ist"] == b["ist"]
                        and abs(y["fehler"]-x["fehler"]+diff) < 1e-10,
                        "Prognose oder Erststand nachträglich verändert")
            delta[q] = {"revision": diff, "fehleraenderung": -diff}
        ausgabe[g] = {"zellen": delta,
                      "aenderung_guete": {m: {k: neu[g]["guete"][m][k]-erst[g]["guete"][m][k]
                                                for k in ("mae", "bias", "breite", "trefferrate", "winkler")}
                                           for m in MODELLE}}
    return ausgabe
