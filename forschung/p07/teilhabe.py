"""S7, R3/R4 und G3. Eingaben aus getrennten Instrumenten, keine Wirkungsschätzung."""
from datetime import date, timedelta
from math import fsum, isfinite


HAUSHALT = ("unerwartet", "urlaub", "zahlungen", "mahlzeit", "waerme", "fahrzeug", "moebel")
PERSON = ("internet", "kleidung", "schuhe", "eigener_betrag", "freizeit", "treffen")
ANTWORT = {"zu_teuer": True, "verfuegbar": False, "anderer_grund": False, None: None}


def _antworten(daten, fragen):
    if (not isinstance(daten, dict) or set(daten) != set(fragen)
            or any(v is not None and (type(v) is not str or v not in ANTWORT) for v in daten.values())):
        raise ValueError("Je Merkmal genau ein begründeter Status oder null erforderlich")
    return [ANTWORT[daten[k]] for k in fragen]


def _status(h, p, kind):
    def erreicht(ersetze):
        haushalt = sum(ersetze if x is None else x for x in h)
        person = sum(ersetze if x is None else x for x in p)
        return (not kind or haushalt >= 3) and haushalt + person >= 7
    return True if erreicht(False) else None if erreicht(True) else False


def _uebertragen(antworten, ausfallgrenze):
    if not antworten:
        return None
    n = len(antworten)
    ja = antworten.count(True)
    offen = antworten.count(None)
    if ausfallgrenze:
        return True if 2*ja >= n else False if 2*(ja+offen) < n else None
    return 2*ja >= n-offen if n > offen else None


def s7(haushalte):
    """Je Haushalt sieben Items und vollständige Mitgliederliste. Nur Personengewichte."""
    zeilen = []
    ids = set()
    for haushalt in haushalte:
        if set(haushalt) != {"merkmale", "mitglieder"} or not haushalt["mitglieder"]:
            raise ValueError("Sieben gemeinsame Merkmale und alle Haushaltsmitglieder erforderlich")
        h = _antworten(haushalt["merkmale"], HAUSHALT)
        mitglieder = []
        for x in haushalt["mitglieder"]:
            if set(x) != {"id", "alter", "gewicht", "merkmale"}:
                raise ValueError("Unerwartete Personenfelder")
            i, a, g = x["id"], x["alter"], x["gewicht"]
            if (not isinstance(i, str) or not i.strip() or i in ids or type(a) is not int or a < 0
                    or type(g) not in (int, float) or not isfinite(g) or g <= 0):
                raise ValueError("Eindeutige Kennung, gültiges Alter und positives Gewicht erforderlich")
            ids.add(i)
            if a < 16 and x["merkmale"] is not None:
                raise ValueError("Unter 16 nur Haushaltszuordnung zulässig")
            p = None if a < 16 else _antworten(x["merkmale"], PERSON)
            mitglieder.append((g, p))
        erwachsene = [p for _, p in mitglieder if p is not None]
        for gewicht, p in mitglieder:
            werte = []
            for streng in (False, True):
                angaben = p if p is not None else [
                    _uebertragen([e[j] for e in erwachsene], streng) for j in range(len(PERSON))]
                werte.append(_status(h, angaben, p is None))
            zeilen.append((gewicht, p is None, *werte))

    def bilanz(kind, index):
        gruppe = [z for z in zeilen if kind is None or z[1] == kind]
        gesamt = fsum(z[0] for z in gruppe)
        sicher = fsum(z[0] for z in gruppe if z[index] is True)
        moeglich = fsum(z[0] for z in gruppe if z[index] is not False)
        return dict(n=len(gruppe), gewicht=gesamt, offen=sum(z[index] is None for z in gruppe),
                    grenzen=[sicher/gesamt, moeglich/gesamt] if gesamt else None)
    if not zeilen:
        raise ValueError("Leere Erhebung")
    return {name: {art: bilanz(kind, i) for art, kind in
                   (("alle", None), ("unter16", True), ("ab16", False))}
            for name, i in (("beantwortet", 2), ("ausfallgrenze", 3))}


def r3(guthaben_cent, bargeld_cent, faellig_cent):
    """Disjunkte verfügbare Bestände und unverzüglich fällige Rückstände."""
    werte = (guthaben_cent, bargeld_cent, faellig_cent)
    if any(v is not None and (type(v) is not int or v < 0) for v in werte):
        raise ValueError("Nichtnegative Centbeträge oder null erwartet")
    return None if None in werte else guthaben_cent+bargeld_cent-faellig_cent


def _tag(wert):
    if not isinstance(wert, str) or date.fromisoformat(wert).isoformat() != wert:
        raise ValueError("Datum im Format JJJJ-MM-TT erforderlich")
    return date.fromisoformat(wert)


def r4(stichtag, posten, *, vollstaendig):
    """Fälligkeiten im Fenster (Vorjahrestag, Stichtag]. Am 29. Februar ab 1. März."""
    ende = _tag(stichtag)
    start = ende.replace(year=ende.year-1, day=28 if (ende.month, ende.day) == (2, 29) else ende.day)
    if type(vollstaendig) is not bool:
        raise ValueError("Vollständigkeit dokumentieren")
    offen, rueckstand, ids = not vollstaendig, False, set()
    for z in posten:
        if (set(z) != {"id", "art", "frist", "bezahlt", "geldmangel"}
                or z["art"] not in ("wohnen", "energie") or not isinstance(z["id"], str)
                or not z["id"].strip() or z["id"] in ids
                or (z["geldmangel"] is not None and type(z["geldmangel"]) is not bool)):
            raise ValueError("Posten oder Ausfallgrund unzulässig")
        ids.add(z["id"])
        frist = _tag(z["frist"]) if z["frist"] is not None else None
        bezahlt = _tag(z["bezahlt"]) if z["bezahlt"] is not None else None
        if bezahlt and bezahlt > ende:
            raise ValueError("Zahlung nach dem Stichtag")
        if frist is None:
            offen = True
        elif start < frist <= ende and (bezahlt is None or bezahlt > frist):
            rueckstand |= z["geldmangel"] is True
            offen |= z["geldmangel"] is None
    return True if rueckstand else None if offen else False


def g3(befragung, tage):
    """Eindeutige Tage, keine doppelte Zählung paralleler digitaler und lokaler Teilnahme."""
    ende = _tag(befragung)
    if {_tag(d) for d in tage} != {ende-timedelta(days=i) for i in range(1, 29)}:
        raise ValueError("Vier volle Wochen vor dem Befragungstag erforderlich")
    werte = dict(vor_ort=[], digital=[], gemeinsam=[])
    for paar in tage.values():
        if (type(paar) not in (tuple, list) or len(paar) != 2 or
                any(x is not None and type(x) is not bool for x in paar)):
            raise ValueError("Zwei Angaben je Tag, jeweils wahr, falsch oder null")
        werte["vor_ort"].append(paar[0])
        werte["digital"].append(paar[1])
        werte["gemeinsam"].append(True if True in paar else None if None in paar else False)
    return {k: [v.count(True), 28-v.count(False)] for k, v in werte.items()}
