"""Vermiedene Eigenzahlungen. Leistung und Geldzufluss bleiben getrennt."""
from pathlib import Path

from ..basis import quantil
from ..finanzierung.rechnung import nahe
from ..modell import summe, verteilen
from ..steuer.bestand import bestand
from ..steuer.regeln import fordere

ORT = Path(__file__).resolve().parent
KANAELE = ("kita", "schule", "ticket", "netz")
# Mio. Stück je Monat, BT 21/4498. Keine Annahme durchgehender Abos nötig.
ABOS = (13.6, 13.6, 13.9, 14.2, 14.2, 14.4, 14.3, 14.1, 14.6, 14.7, 14.7, 14.5)
# Erwartete Anteile der Schultage je Kind mit Angebot (RKI KIDA, Abb. 7).
TAGE = (.14*1.5 + .14*3.5 + .27*5)/5
KITA = 54.90*12*121.9/110.2
PREISE = (3.22*121.9/98.1, 3.45*121.9/98.1)


def merkmale(hh, daten=None):
    alter = {x.id: x.fall.alter for x in (bestand() if daten is None else daten)}
    median = quantil([(h["netto"]/h["skala"], h["w"]*h["personen"]) for h in hh], .5)
    result = []
    for h in hh:
        a = alter[h["id"]]
        rang = h["netto"]/h["skala"]/median
        result.append(dict(h, kwh=(2105, 3470, 5411)[min(3, h["personen"])-1],
                           kita=sum(.374*.856 if i < 3 else .916*.772 for i in a if i < 6),
                           jung=sum(6 <= i < 12 for i in a), alt=sum(12 <= i < 18 for i in a),
                           nutzung=.29 if rang < .6 else .61 if rang < 1.5 else .74))
    return result


def essen(hh, gradient=False):
    # Der DJI-Mittelwert enthält Befreite schon. Nur die Verteilung wird korrigiert.
    kinder = sum(h["w"]*h["kita"] for h in hh)
    zahlend = sum(h["w"]*h["kita"] for h in hh if not h["bezug"])
    fordere(zahlend > 0, "Keine zahlenden Kita-Familien")
    kita = [0. if h["bezug"] else h["kita"]*KITA*kinder/zahlend for h in hh]
    nahe(summe(hh, kita), kinder*KITA/1000, "Kita-Eigenanteil")
    # Altersprofil auf die mittlere Häufigkeit über alle Schüler normieren.
    n = sum(h["w"]*(h["jung"]+h["alt"]) for h in hh)
    roh = [(.81*h["jung"]+.33*h["alt"])*(h["nutzung"] if gradient else 1.) for h in hh]
    faktor = .73*TAGE*n/sum(h["w"]*x for h, x in zip(hh, roh))
    schule = []
    for h in hh:
        anteil = faktor*(h["nutzung"] if gradient else 1.)
        fordere(0 <= .81*anteil <= 1, "Schultage")
        preis = .81*h["jung"]*PREISE[0]+.33*h["alt"]*PREISE[1]
        schule.append(0. if h["bezug"] else 190*preis*anteil)
    return kita, schule


def volumen(p, z, weitergabe=.6, standard=.624):
    if z["posten"] == "netz":
        fordere(0 <= weitergabe <= 1, "Weitergabe")
        return z["mehr"]/5.525 * (82.5/3500) * 122.130 * weitergabe
    fordere(z["posten"] == "ticket" and p in ("gruene", "linke"), "Ticket")
    fordere(0 <= standard <= 1, "Anteil Tickets")
    preis = 49 if p == "gruene" else 9
    return min(z["mehr"], sum(ABOS)*standard*(58-preis)/1000)


def entlastung(hh, p, zeilen, mahlzeiten, weitergabe=.6, standard=.624, schluessel="erw"):
    """Beträge je Familie und Jahr in Euro. Nur bereits finanzierte Leistungen."""
    werte = {k: [0.]*len(hh) for k in KANAELE}
    gebucht = set()
    for z in zeilen:
        k = z["posten"]
        fordere(k not in gebucht, "Doppelbuchung "+k)
        gebucht.add(k)
        if k not in ("mittag", "ticket", "netz"):
            continue
        fordere(z["art"] == "leistung", "Art "+k)
        if k == "mittag":
            werte["kita"], werte["schule"] = mahlzeiten
            betrag = sum(summe(hh, x) for x in mahlzeiten)
        else:
            betrag = volumen(p, z, weitergabe, standard)
            werte[k] = verteilen(hh, "kwh" if k == "netz" else schluessel, betrag)
            nahe(summe(hh, werte[k]), betrag, k)
        fordere(0 <= betrag <= z["mehr"]+1e-9, "Ausgabenrahmen "+k)
    return werte


def anwenden(hh, vorher, werte):
    fordere("erspart" not in vorher and set(werte) == set(KANAELE), "Zuordnung")
    fordere(all(len(x) == len(hh) and min(x) >= 0 for x in werte.values()), "Eigenzahlungen")
    delta = [sum(x) for x in zip(*werte.values())]
    betrag = summe(hh, delta)
    rest = vorher["sonstige"]-betrag
    fordere(rest >= -1e-8, "Gegenkonto")
    return dict(vorher, erspart=betrag, sonstige=rest,
                budget=[a+b for a, b in zip(vorher["budget"], delta)])
