"""Festgelegte Eingaben der Modellfamilie. Kein Einlesen von Sollwerten."""
from .kern import brutto, hilfe, kapazitaet, wochenplan, zerlegung


def lohn():
    satz, minuten, neuer_satz = 1350, 100 * 60, 1500
    basis = brutto(satz, minuten)
    varianten = []
    for name, stunden in [("gleich", 100), ("kuerzer", 95), ("schwelle", 90),
                          ("unterhalb", 85), ("kombiniert", 110)]:
        zeit = stunden * 60
        betrag = brutto(neuer_satz, zeit)
        zeile = {"id": name, "cent_pro_stunde": neuer_satz, "bezahlte_minuten": zeit,
                 "brutto_cent": betrag, "differenz_cent": betrag - basis}
        if name == "kombiniert":
            zeile["anteile_cent"] = zerlegung(satz, minuten, neuer_satz, zeit)
        varianten.append(zeile)
    zeit = 97 * 60 + 20
    alt, neu = brutto(satz, zeit), brutto(neuer_satz, zeit)
    return {
        "einheit": "Cent je Verdienstmonat", "monat": "2027-01",
        "basis": {"cent_pro_stunde": satz, "bezahlte_minuten": minuten, "brutto_cent": basis},
        "varianten": varianten,
        "eigener_fall": {"bezahlte_minuten": zeit, "basis_cent_pro_stunde": satz,
                         "reform_cent_pro_stunde": neuer_satz, "basis_cent": alt,
                         "reform_cent": neu, "differenz_cent": neu - alt},
    }


def _werktage(fenster):
    return [fenster for _ in range(5)] + [[], []]


def _geschwister():
    montag = [[780, 900]]
    woche = [montag] + [[] for _ in range(6)]
    zeiten = hilfe({"Verwandte": {"Kind A": woche, "Kind B": woche}})
    return {"kinder": len(zeiten["je_kind"]), "helfende_personen": len(zeiten["je_person"]),
            "montag_je_kind": montag, "kindminuten": sum(zeiten["je_kind"].values()),
            "personenminuten": sum(zeiten["je_person"].values())}


def betreuung():
    bedarf = _werktage([[480, 900]])
    plaene = [
        {"id": "basis", "mo_fr": [[480, 780]]},
        {"id": "frueher", "mo_fr": [[420, 840]]},
        {"id": "laenger", "mo_fr": [[480, 900]]},
        {"id": "schliessung", "mo_fr": [[480, 900]], "mittwoch_stattdessen": []},
        {"id": "ersatz", "mo_fr": [[420, 840]], "mittwoch_stattdessen": [[555, 765], [735, 870]]},
        {"id": "fehlend", "mo_fr": [[420, 840]], "mittwoch_stattdessen": None},
    ]
    basis = wochenplan(bedarf, _werktage(plaene[0]["mo_fr"]))
    for variante in plaene:
        angebot = _werktage(variante["mo_fr"])
        if "mittwoch_stattdessen" in variante:
            angebot[2] = variante["mittwoch_stattdessen"]
        woche = wochenplan(bedarf, angebot)
        for key in ("offen", "passend", "luecke"):
            variante[key] = woche[key]
        if woche["luecke"] is None:
            variante["differenz"] = None
            variante["luecke_grenzen"] = woche["luecke_grenzen"]
            variante["differenz_grenzen"] = [g - basis["luecke"] for g in woche["luecke_grenzen"]]
        else:
            variante["differenz"] = woche["luecke"] - basis["luecke"]
    # P09 verbindet zwei weitere Orte. Dort wechselt der Nachbarplatz von 8–15 auf 7–14.
    vorher = wochenplan(bedarf, _werktage([[480, 900]]))
    nachher = wochenplan(bedarf, _werktage([[420, 840]]))
    return {"einheit": "Minuten je Kind und Woche", "montag": "2026-07-06",
            "bedarf_mo_fr": bedarf[0], "bedarf_sa_so": bedarf[5],
            "bedarf_minuten": basis["bedarf_minuten"], "wege_in_bedarf": True,
            "varianten": plaene, "doppelhilfe": _geschwister(),
            "kapazitaet": kapazitaet(20, 12, 4, nachher["luecke"] - vorher["luecke"])}


def _verwandte():
    # Separate Annahmen bei unveränderter Erwerbszeit. Nur zwei Entlastungsvarianten.
    plaene = {"basis": _werktage([[780, 900]]), "frueher": _werktage([[840, 900]]),
              "laenger": _werktage([])}
    minuten = {name: hilfe({"V": {"Kind A": tage}})["je_person"]["V"]
               for name, tage in plaene.items()}
    return {"annahme": "Verwandte übernimmt weiterhin die Restzeit, Erwerbszeit unverändert",
            "plaene": plaene, "personenminuten": minuten,
            "entlastung_minuten": {name: minuten["basis"] - zeit for name, zeit in minuten.items()},
            "beobachtete_entlastung": None}


def _offene_felder(k1):
    """JSON-Pointer. Positionen der A1-Varianten folgen der festen Reihenfolge."""
    felder = []

    def erfasse(pfad, grund, schritt):
        felder.append({"feldpfad": pfad, "grund": grund, "naechster_schritt": schritt})

    person = "/rollen/erwerbsperson/"
    erfasse(person + "mehrarbeit_aus_betreuung",
            "Bezahlte Monatsminuten sind separat vorgegeben.",
            "Dienstplan und Abrechnung im Folgemonat samt Gegenvergleich prüfen.")
    erfasse(person + "freizeitgewinn",
            "Die Verwandte hatte die Restzeit übernommen.",
            "Tagebücher von Mutter und Verwandter getrennt auswerten.")
    erfasse(person + "netto_cent",
            "Steuern, Beiträge, Haushalt und Transferbezug fehlen.",
            "Regeln und Stichtag mit B2 prüfen, Haushaltsbudget S2 separat erfassen.")
    erfasse(person + "zufriedenheit",
            "Keine Selbstauskunft zur Lebenszufriedenheit S1.",
            "S1 getrennt von Lohn- und Arbeitszufriedenheit vor und nach der Änderung erheben.")
    erfasse(person + "arbeitsdruck",
            "Der Stundenumfang misst keine Arbeitsintensität.",
            "L3 bei Beschäftigten mit vergleichbaren Tätigkeiten prüfen und Abgänge ausweisen.")
    erfasse("/rollen/kind/anwesenheit_minuten",
            "Ein reservierter Platz belegt keine tatsächliche Teilnahme.",
            "K6 anhand datierter Anwesenheitslisten prüfen.")
    erfasse("/rollen/kind/wohlbefinden",
            "Formelle Lücken messen kein kindliches Wohlbefinden.",
            "K10 altersgerecht erheben und von Entwicklung K3 getrennt prüfen.")
    erfasse("/rollen/angehoerige/beobachtete_entlastung",
            "Vorgegebene Hilfepläne sind hypothetisch.",
            "Überlappende Einsätze je helfender Person vor und nach der Änderung für K2 erheben.")
    erfasse("/rollen/einrichtung/beobachtete_besetzung",
            "Personal und Ersatz sind im Modell vorgegeben.",
            "Schichten, Ausfälle, Personalverlagerungen und Vertretungen vor Ort abgleichen.")
    for i, v in enumerate(k1["varianten"]):
        if v["id"] == "fehlend":
            for key in ("mittwoch_stattdessen", "offen", "passend", "luecke", "differenz"):
                erfasse(f"/K1/varianten/{i}/{key}", "Mittwochsbericht fehlt.",
                        "Öffnung und Ersatz am Mittwoch prüfen und Woche neu berechnen.")
            for key in ("kind/formelle_luecke_minuten", "einrichtung/offen_minuten"):
                erfasse(f"/rollen/{key}/fehlend", "Mittwochsbericht fehlt.",
                        "Die Grenzen der K1-Variante fehlend bis zur Klärung beibehalten.")
    return felder


def bericht():
    l1, k1 = lohn(), betreuung()
    rollen = {
        "erwerbsperson": {
            "rolle": "Mutter mit einem Modelljob", "monat": l1["monat"],
            "bezahlte_minuten_vorgegeben": {v["id"]: v["bezahlte_minuten"] for v in l1["varianten"]},
            "mehrarbeit_aus_betreuung": None, "freizeitgewinn": None, "netto_cent": None,
            "zufriedenheit": None, "arbeitsdruck": None,
        },
        "kind": {"rolle": "Kind A", "woche_ab": k1["montag"], "wege_in_bedarf": True,
                 "formelle_luecke_minuten": {v["id"]: v["luecke"] for v in k1["varianten"]},
                 "anwesenheit_minuten": None, "wohlbefinden": None},
        "angehoerige": _verwandte(),
        "einrichtung": {"rolle": "Erreichbarer reservierter Platz mit Personal",
                        "offen_minuten": {v["id"]: v["offen"] for v in k1["varianten"]},
                        "gesonderte_verbundprobe": "K1.kapazitaet", "beobachtete_besetzung": None},
    }
    return {"art": "synthetisch", "pilotfreigabe": False, "L1": l1, "K1": k1,
            "rollen": rollen, "offene_felder": _offene_felder(k1)}
