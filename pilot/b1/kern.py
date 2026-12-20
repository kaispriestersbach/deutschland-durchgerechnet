"""Reine Rechenregeln. Keine Quellenzugriffe und keine Verhaltensannahmen."""


def _anzahl(wert, einheit):
    if type(wert) is not int or wert < 0:
        raise ValueError(f"{einheit} als nichtnegative ganze Zahl erforderlich")


def _cent(zaehler):
    betrag, rest = divmod(zaehler, 60)
    if rest:
        raise ValueError("Centbruchteil ohne festgelegte Rundungsregel")
    return betrag


def brutto(cent_pro_stunde, bezahlte_minuten):
    """Laufendes Brutto eines Jobs in Cent. Fehlende Eingänge sperren die Rechnung."""
    _anzahl(cent_pro_stunde, "Cent je Stunde")
    _anzahl(bezahlte_minuten, "bezahlte Minuten")
    return _cent(cent_pro_stunde * bezahlte_minuten)


def zerlegung(satz_alt, minuten_alt, satz_neu, minuten_neu):
    """Drei vorzeichenbehaftete Beiträge zur selben Bruttodifferenz."""
    alt, neu = brutto(satz_alt, minuten_alt), brutto(satz_neu, minuten_neu)
    ds, dm = satz_neu - satz_alt, minuten_neu - minuten_alt
    anteile = {"satz": _cent(ds * minuten_alt), "zeit": _cent(satz_alt * dm),
               "zusammenspiel": _cent(ds * dm)}
    if sum(anteile.values()) != neu - alt:
        raise ValueError("Zerlegung unvollständig")
    return anteile


def _woche(tage):
    if not isinstance(tage, (tuple, list)) or len(tage) != 7:
        raise ValueError("Montag bis Sonntag vollständig angeben")


def _vereinigen(tag):
    if not isinstance(tag, (tuple, list)):
        raise ValueError("Zeitfenster als Liste angeben")
    paare = []
    for fenster in tag:
        if not isinstance(fenster, (tuple, list)) or len(fenster) != 2:
            raise ValueError("Anfang und Ende eines Fensters erforderlich")
        a, b = fenster
        if type(a) is not int or type(b) is not int or not 0 <= a < b <= 1440:
            raise ValueError("Lokale Tagesminuten erforderlich, an Mitternacht teilen")
        paare.append((a, b))
    vereint = []
    for a, b in sorted(paare):
        if vereint and a <= vereint[-1][1]:
            links, rechts = vereint[-1]
            vereint[-1] = (links, max(rechts, b))
        else:
            vereint.append((a, b))
    return vereint


def _dauer(fenster):
    return sum(b - a for a, b in fenster)


def wochenplan(bedarf, angebot):
    """K1 je Kind. Nur erreichbare, reservierte formelle Fenster übergeben."""
    _woche(bedarf)
    _woche(angebot)
    gesamt = offen = passend = unklar = 0
    vollstaendig = True
    for soll, tag in zip(bedarf, angebot):
        nachfrage = _vereinigen(soll)
        gesamt += _dauer(nachfrage)
        if tag is None:
            vollstaendig = False
            unklar += _dauer(nachfrage)
            continue
        nutzbar = _vereinigen(tag)
        offen += _dauer(nutzbar)
        # Disjunkte Fenster beider Seiten verhindern mehrfache Schnittminuten.
        passend += sum(max(0, min(b, d) - max(a, c))
                       for a, b in nachfrage for c, d in nutzbar)
    oben = gesamt - passend
    return {"bedarf_minuten": gesamt, "offen": offen if vollstaendig else None,
            "passend": passend if not unklar else None,
            "luecke": oben if not unklar else None,
            "luecke_grenzen": [oben - unklar, oben]}


def hilfe(einsaetze):
    """Person → Kind → sieben Tageslisten. Jede Minute je Person und je Kind einmal."""
    if not isinstance(einsaetze, dict) or not einsaetze:
        raise ValueError("Helfende Personen explizit angeben")
    personen, kinder = {}, {}
    for person, plaene in einsaetze.items():
        if not isinstance(person, str) or not person.strip() or not isinstance(plaene, dict) or not plaene:
            raise ValueError("Kennung und Kinder je helfender Person erforderlich")
        personen[person] = [[] for _ in range(7)]
        for kind, woche in plaene.items():
            if not isinstance(kind, str) or not kind.strip() or kind in einsaetze:
                raise ValueError("Kind und helfende Person getrennt kennzeichnen")
            _woche(woche)
            if kind not in kinder:
                kinder[kind] = [[] for _ in range(7)]
            for index, tag in enumerate(woche):
                fenster = _vereinigen(tag)
                personen[person][index].extend(fenster)
                kinder[kind][index].extend(fenster)

    def zeiten(gruppen):
        return {name: sum(_dauer(_vereinigen(tag)) for tag in tage)
                for name, tage in gruppen.items()}

    return {"je_person": zeiten(personen), "je_kind": zeiten(kinder)}


def kapazitaet(zusagen, besetzbar, abgang_nachbarort, luecke_je_abgang):
    """P09-Sonderfall gleicher Dauer und gleicher Lücke je verdrängtem Platz."""
    for wert in (zusagen, besetzbar, abgang_nachbarort, luecke_je_abgang):
        _anzahl(wert, "Plätze bzw. Lückenminuten")
    if luecke_je_abgang > 7 * 1440:
        raise ValueError("Zusatzlücke größer als eine Woche")
    vergeben = min(zusagen, besetzbar)
    return {"zusagen": zusagen, "besetzbar": besetzbar, "abgang_nachbarort": abgang_nachbarort,
            "netto_plaetze": vergeben - abgang_nachbarort, "ohne_neuen_platz": zusagen - vergeben,
            "zusatzluecke_dritte": abgang_nachbarort * luecke_je_abgang}
