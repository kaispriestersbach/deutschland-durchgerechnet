"""Wie überbrücken Kunsthaushalte einen Engpass? Rechenversuch mit Monatskonten in Cent."""
import argparse
import json
from pathlib import Path
from random import Random
from typing import NamedTuple

from . import dynamik, gruppen, leistungsverlauf as l, modell, soziales


class Mittel(NamedTuple):
    start_cent: int
    rahmen_cent: int
    miete_zuerst: bool


VARIANTEN = dict(null=Mittel(0, 0, False), puffer=Mittel(50000, 0, False),
                 kredit=Mittel(50000, 30000, False), miete_zuerst=Mittel(50000, 30000, True))
REGELN = ("sofort", "verzoegert", "bestand")


def konto(monatswerte, mittel, *, nachholquote=None):
    """Nach laufenden Ausgaben und Schuldentilgung optional Vormonatskäufe nachholen."""
    if nachholquote is not None and (type(nachholquote) is not int or not 0 <= nachholquote <= 100):
        raise ValueError("Nachholquote in ganzen Prozent erforderlich")
    if (not isinstance(mittel, Mittel) or type(mittel.miete_zuerst) is not bool
            or any(type(x) is not int or x < 0 for x in mittel[:2])
            or tuple(z["monat"] for z in monatswerte) != l.MONATE):
        raise ValueError("Gültige Anfangsmittel und lückenlose Monatsfolge erforderlich")
    stand = saldo = mittel.start_cent
    kredit = miete_alt = erstattung_alt = verschoben = 0
    zeilen = []
    for z in monatswerte:
        geld, soll, warm, faellig = (z[k] for k in (
            "verfuegbar_cent", "bedarf_cent", "warm_cent", "rueckzahlung_cent"))
        if (any(type(x) is not int for x in (geld, soll, warm, faellig))
                or not 0 <= warm <= soll or faellig < max(0, -geld)):
            raise ValueError("Bedarf, Miete oder Zufluss nach Erstattung unplausibel")

        differenz = geld-soll
        entnahme = min(stand, max(0, -differenz))
        aufnahme = min(mittel.rahmen_cent-kredit, max(0, -differenz-entnahme))
        kredit += aufnahme
        # Eine fällige Erstattung kann alle Einnahmen und liquiden Mittel aufzehren.
        nach_erstattung = geld+entnahme+aufnahme
        erstattung_neu = max(0, -nach_erstattung)
        frei = max(0, nach_erstattung)
        sonst = soll-warm
        if mittel.miete_zuerst:
            miete_neu = max(0, warm-frei)
        else:
            miete_neu = max(0, warm-max(0, frei-sonst))
        verzicht = max(0, soll-frei)-miete_neu

        plus = max(0, differenz)
        erstattung_nach = min(plus, erstattung_alt)
        miete_nach = min(plus-erstattung_nach, miete_alt)
        tilgung = min(plus-erstattung_nach-miete_nach, kredit)
        ersparnis = plus-erstattung_nach-miete_nach-tilgung
        nachkauf = min(verschoben, ersparnis)
        ersparnis -= nachkauf
        erstattung_alt += erstattung_neu-erstattung_nach
        miete_alt += miete_neu-miete_nach
        kredit -= tilgung
        stand += ersparnis-entnahme
        offen = miete_alt+erstattung_alt
        saldo += differenz+verzicht-nachkauf
        if (saldo != stand-kredit-offen or not 0 <= kredit <= mittel.rahmen_cent
                or min(stand, miete_alt, erstattung_alt) < 0 or not 0 <= verzicht <= sonst
                or (stand and (kredit or offen))):
            raise ArithmeticError("Haushaltskonto nicht geschlossen")
        zeilen.append(dict(
            monat=z["monat"], verfuegbar_cent=geld, bedarf_cent=soll, warm_cent=warm,
            entnahme_cent=entnahme, ersparnis_cent=ersparnis, ruecklage_cent=stand,
            aufnahme_cent=aufnahme, tilgung_cent=tilgung, kredit_cent=kredit,
            miete_neu_cent=miete_neu, miete_nach_cent=miete_nach, mietrueckstand_cent=miete_alt,
            erstattung_neu_cent=erstattung_neu, erstattung_nach_cent=erstattung_nach,
            erstattungsrest_cent=erstattung_alt, rueckstand_cent=offen,
            verzicht_cent=verzicht, konsum_cent=sonst-verzicht))
        if nachholquote is not None:
            neu = verzicht*nachholquote//100
            zeilen[-1].update(nachkauf_cent=nachkauf, verschoben_cent=neu,
                              entfallen_cent=verzicht-neu+verschoben-nachkauf)
            verschoben = neu
    return zeilen


class Bilanz(NamedTuple):
    belastet: int
    entnahme_cent: int
    kredit_genutzt: int
    kredit_spitze_cent: int
    verzicht_cent: int
    verzicht_monate: int
    rueckstand_monate: int
    miete_offen: int
    erstattung_offen: int
    rueckstand_ende_cent: int
    kredit_ende_cent: int
    ruecklage_ende_cent: int


def bilanz(z):
    ende = z[-1]
    spitze = max(m["kredit_cent"] for m in z)
    monate = sum(m["verzicht_cent"] > 0 for m in z)
    offen = sum(m["rueckstand_cent"] > 0 for m in z)
    return Bilanz(int(monate+offen > 0), sum(m["entnahme_cent"] for m in z),
                  int(spitze > 0), spitze, sum(m["verzicht_cent"] for m in z), monate, offen,
                  int(any(m["mietrueckstand_cent"] for m in z)),
                  int(any(m["erstattungsrest_cent"] for m in z)),
                  ende["rueckstand_cent"], ende["kredit_cent"], ende["ruecklage_cent"])


def auswerten(konten, regel, phase):
    monate = l.verlauf(konten, regel, phase=phase)["monate"]
    grenze = dynamik.reserve(monate, 100)
    werte = {}
    for name, mittel in VARIANTEN.items():
        b = bilanz(konto(monate, mittel))
        if b.belastet != (grenze > mittel.start_cent+mittel.rahmen_cent):
            raise ArithmeticError("Widerspruch zur kleinsten Anfangsreserve")
        werte[name] = b
    return werte


def verlaeufe(regionen, laeufe):
    if any(type(x) is not int or x < 2 for x in (regionen, laeufe)):
        raise ValueError("Mindestens zwei Regionen und Läufe nötig")
    profile = tuple(gruppen.profile(regionen))
    for nr in range(laeufe):
        umfeld = modell.schocks(2015+nr, regionen)
        phasen = Random(f"bestand/{nr}")
        for profil in profile:
            phase = phasen.randrange(12)
            for pfad, regel in soziales.PFADE.items():
                loehne, _ = soziales.biografie(profil, 2015+nr, umfeld, regel)
                konten = [soziales.abrechnung("ein_elternteil", m, x, "guenstig")
                          for m, x in zip(l.MONATE, loehne)]
                yield pfad, konten, phase
    soziales.abrechnung.cache_clear()


def versuch(regionen=24, laeufe=4):
    panel = {r: {v: {p: [] for p in soziales.PFADE} for v in VARIANTEN} for r in REGELN}
    for pfad, konten, phase in verlaeufe(regionen, laeufe):
        for r in REGELN:
            for v, b in auswerten(konten, r, phase).items():
                panel[r][v][pfad].append(b)
    vergleich = {r: {v: {p: soziales.bilanz(list(zip(pfade["ohne"], werte)), laeufe)
                         for p, werte in pfade.items() if p != "ohne"}
                     for v, pfade in varianten.items()} for r, varianten in panel.items()}
    beispiele = {typ: {r: {v: konto(d["monate"], m) for v, m in VARIANTEN.items()}
                       for r, d in regeln.items()} for typ, regeln in l.beispiele().items()}
    return dict(freigabe=False, empirisch=None, monate=l.MONATE, lebenszufriedenheit=None,
                varianten={k: v._asdict() for k, v in VARIANTEN.items()}, beispiele=beispiele,
                panel=dict(n=len(panel["bestand"]["kredit"]["ohne"]), regionen=regionen, laeufe=laeufe, startwert=2015,
                           typ="ein_elternteil", miete="guenstig", vergleich=vergleich))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, required=True)
    parser.add_argument("--kurz", action="store_true")
    args = parser.parse_args()
    daten = versuch(2, 2) if args.kurz else versuch()
    args.ausgabe.mkdir(parents=True, exist_ok=True)
    (args.ausgabe/"ergebnis.json").write_text(json.dumps(
        daten, indent=2, allow_nan=False, ensure_ascii=False)+"\n", encoding="utf-8")
