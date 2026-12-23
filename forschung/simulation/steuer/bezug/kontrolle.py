"""Anträge und Zahlungen sowie nicht angepasste Größen getrennt darstellen."""
from math import fsum

from ..bestand import FAMILIEN, GRENZE, bestand, lesen, referenz, schwellen
from ..regeln import HILFEN, PROGRAMM, Paket, fordere, rechnen
from ..vergleich import NULL, PARTEIEN, referenzzeilen
from .familien import (GRUND, RAND, TIEFE, TYPEN, TYPZIELE, VOLUMEN, haushalt, merkmale)


def bezug(daten, modell):
    """Ansprüche nach Auswahl und erwartete Zahlungen im bisherigen und neuen Modell."""
    for stand, faelle, q in (("alt", bestand(), None), ("neu", daten, modell)):
        for p in ("", *PARTEIEN):
            m = Paket(p, PROGRAMM) if p else NULL
            rechnungen = [(h, rechnen(h.fall, m) if p else referenz(h.fall)) for h in faelle]
            for gruppe in ("Alle", "Eineltern", "Paare"):
                summen = [[0.]*5 for _ in range(4)]
                gemeinsam = 0.
                for h, rechnung in rechnungen:
                    f = h.fall
                    if gruppe != "Alle" and (not f.alter or (len(f.erw) == 1) != (gruppe == "Eineltern")):
                        continue
                    hilfen = rechnung[1]
                    if not any(hilfen):
                        continue
                    if q is None:
                        anteil = schwellen(hilfen)
                        beide = min(anteil[2:])
                    else:
                        anteil = q.quoten(f, m, hilfen)
                        beide = fsum(b-a for a, b, ja in q(f, m, hilfen) if ja[2] and ja[3])
                    gemeinsam += h.w*beide
                    for i, betrag in enumerate(hilfen):
                        if not betrag:
                            continue
                        t = summen[i]
                        t[0] += h.w
                        t[1] += h.w*anteil[i]
                        t[2] += h.w*betrag/1e5
                        t[3] += h.w*betrag*anteil[i]/1e5
                        t[4] += h.w*len(f.alter)*anteil[i]
                for i, (anspruch, zahl, moeglich, ist, kinder) in enumerate(summen):
                    fordere(0 <= zahl <= anspruch+1e-8 and 0 <= ist <= moeglich+1e-8, "Antrag")
                    yield dict(stand=stand, partei=p or "referenz", gruppe=gruppe, leistung=HILFEN[i],
                               anspruch=anspruch, bezug=zahl, offen=anspruch-zahl,
                               quote=100*zahl/anspruch if anspruch else "", kinder=kinder,
                               potenzial=moeglich, zahlung=ist, beide=gemeinsam if i == 2 else "")


def quantil(werte, p):
    rest = p*fsum(w for x, w in werte)
    for x, w in sorted(werte):
        rest -= w
        # Bei exakt gebundenen Massen das untere Quantil wählen. Toleranz
        # in Mio. Personen, deutlich unter einer Person, auch bei Rundungsrauschen.
        if rest <= 1e-10:
            return x
    raise ValueError("Keine Gruppe für Quantil")


def werte(daten, modell, gini):
    zeilen = list(referenzzeilen(daten, modell))
    gruppen = {}
    for typ in ("Alle", "Kinder", *TYPEN):
        gruppe = []
        for z in zeilen:
            f = z.h.fall
            n, k = len(f.erw), len(f.alter)
            if typ in TYPEN and haushalt(n, k) != typ or typ == "Kinder" and not k:
                continue
            gruppe.append((z.netto/100/f.skala, z.w*(k if typ == "Kinder" else n+k)))
        masse = fsum(w for _, w in gruppe)
        arm = [(v, w) for v, w in gruppe if v < GRENZE-1e-8]
        gruppen[typ] = dict(mittel=fsum(x*w for x, w in gruppe)/masse, median=quantil(gruppe, .5),
                            luecke=100*(1-quantil(arm, .5)/GRENZE))
        for stufe in (40, 50, 60, 70):
            anzahl = fsum(w for x, w in gruppe if x < GRENZE*stufe/60-1e-8)
            gruppen[typ][stufe] = 100*anzahl/masse

    def zahl(i, mass=lambda f: 1):
        return fsum(z.w*mass(z.h.fall) for z in zeilen if z.konto[i])
    def monat(i):
        return fsum(z.w*z.konto[i] for z in zeilen)/1200

    bg = zahl(7)
    kinder = zahl(7, lambda f: len(f.alter))
    gs = zahl(8, lambda f: len(f.erw))
    konto = {
        "Einelternfamilien im SGB II": zahl(7, lambda f: bool(f.alter) and len(f.erw) == 1),
        "Paare mit Kindern im SGB II": zahl(7, lambda f: bool(f.alter) and len(f.erw) == 2),
        "Minderjährige im SGB II": kinder,
        "Bürgergeld ohne Sofortzuschlag": (monat(7)-kinder*25)/bg,
        "Wohngeldhaushalte": zahl(9), "Wohngeld je Haushalt": monat(9)/zahl(9),
        "Kinderzuschlag Empfänger": zahl(10), "Kinderzuschlag Volumen": monat(10)*12/1000,
        "KiZ-Kinder im Modell": zahl(10, lambda f: len(f.alter)),
        "Grundsicherung im Alter Personen": gs, "Grundsicherung je Person": monat(8)/gs,
        "Gini-Index": gini*100,
        "Einheiten ohne positives Netto": fsum(z.w for z in zeilen if z.netto <= 0),
    }
    return gruppen, konto


def kontrolle(daten, modell, sozial):
    gini_alt = float(lesen("simulation/steuer/ergebnisse/sozial.csv")[0]["gini"])
    vor, alt = werte(bestand(), None, gini_alt)
    nach, neu = werte(daten, modell, sozial[0]["gini"])
    for typ, ziele in {"Alle": (28891, .161, 33324, .047, .098, .240),
                       "Kinder": (None, .16, None, .046, .089, .246), **TYPEN}.items():
        median, arm, mittel, arm40, arm50, arm70 = ziele
        kriterien = {"median": median, "mittel": mittel, 40: arm40*100, 50: arm50*100,
                     60: arm*100, 70: arm70*100, "luecke": {"Alle": 21.7, "Kinder": 19.2}.get(typ)}
        for k, ziel in kriterien.items():
            if ziel is None:
                continue
            gebunden = k in ("median", 60) or typ in ("Kinder", "Alle") and k in (40, 50)
            yield dict(gruppe=typ, merkmal=str(k), einheit="€ pro Jahr" if k in ("median", "mittel") else "%",
                       ziel=ziel, vorher=vor[typ][k], neu=nach[typ][k],
                       art="Ziel" if gebunden else "Kontrolle")
    for name, ziel, einheit, art in (
        ("Einelternfamilien im SGB II", .509101, "Mio.", "Ziel"),
        ("Paare mit Kindern im SGB II", .397606, "Mio.", "Restgröße"),
        ("Minderjährige im SGB II", 1.750005, "Mio.", "Ziel"),
        ("Bürgergeld ohne Sofortzuschlag", 1127.65, "€ pro Monat", "Kontrolle"),
        ("Wohngeldhaushalte", 1.332365, "Mio.", "Ziel"),
        ("Wohngeld je Haushalt", 296, "€ pro Monat", "Ziel"),
        ("Kinderzuschlag Empfänger", .563655, "Mio.", "Ziel"),
        ("Kinderzuschlag Volumen", 3.27906, "Mrd. €", "Ziel"),
        ("KiZ-Kinder im Modell", 1.384609, "Mio.", "andere Abgrenzung"),
        ("Grundsicherung im Alter Personen", .764065, "Mio.", "Ziel"),
        ("Grundsicherung je Person", 672, "€ pro Monat", "Kontrolle"),
        ("Gini-Index", 30.1, "Punkte", "Kontrolle"),
        ("Einheiten ohne positives Netto", "", "Mio.", "Diagnose"),
    ):
        yield dict(gruppe="Konten", merkmal=name, einheit=einheit, ziel=ziel,
                   vorher=alt[name], neu=neu[name], art=art)


def vorgaben(daten, modell, *, basis=NULL):
    for (n, k, e), ziel in FAMILIEN.items():
        wert = fsum(h.w for h in daten if h.gruppe == (n, k, e))
        yield dict(merkmal=f"{n} Erw. {k} Kinder {('Ehe' if e else 'ohne Ehe')} Mio.", ziel=ziel, wert=wert)
    matrix = [merkmale(h, modell, basis=basis) for h in daten]
    for (name, ziel), spalte in zip({**GRUND, **TYPZIELE, **RAND, **TIEFE, **VOLUMEN}.items(), zip(*matrix)):
        if name not in TIEFE:
            yield dict(merkmal=name, ziel=ziel, wert=fsum(h.w*v for h, v in zip(daten, spalte)))
