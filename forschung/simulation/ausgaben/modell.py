"""Zusätzliche Jahresausgaben gegenüber 2025, alle Konten in Mrd. Euro."""
from pathlib import Path
import re

from ..finanzierung.pruefen import lesen
from ..finanzierung.rechnung import STANDARD, nahe
from ..modell import JAHRE, summe, verteilen
from ..steuer.regeln import fordere
from ..steuer.vergleich import PARTEIEN

ORT = Path(__file__).resolve().parent
FAELLE = ("eng", "ansatz", "weit")
BIP = 4529.71
GEBURTEN = 654241
DEUTSCH = 564677
OHNE_DEUTSCHES_ELTERNTEIL = 51706
# Familienkasse, Tabelle 1.3, Kindergeldansprüche Dezember 2025 ab Alter 6
KINDER = (812146, 831010, 840733, 846126, 822574, 816730,
          790544, 789707, 781509, 795804, 784236, 803391)


def register():
    quelle = {r["ID"]: r for r in lesen(ORT.parents[1]/"programmauftrag/r0/regeln.csv")}
    aus, benutzt = {}, set()
    for r in lesen(ORT/"programm.csv"):
        ids = r["regeln"].split()
        zeilen = [quelle[k] for k in ids]
        p = zeilen[0]["Programm"]
        key = p, r["posten"]
        fordere(p in PARTEIEN and all(z["Programm"] == p for z in zeilen), "Programm")
        fordere(key not in aus and len(set(ids)) == len(ids) and not benutzt.intersection(ids),
                "Mehrfachbezug "+str(key))
        benutzt.update(ids)
        fordere(r["status"] in ("modell", "variante", "bestand", "kapital", "teil", "offen",
                                 "enthalten"), "Status")
        aus[key] = dict(partei=p, **r, pdf=" ".join(z["PDF"] for z in zeilen),
                        textteil=" ".join(z["Textteil"] for z in zeilen))
    return aus


def zahlensuche(regeln):
    """Suchfenster über alle R0-Lesarten. Jede Fundstelle erhält eine Einordnung."""
    status = {i: z["status"] for z in regeln.values() for i in z["regeln"].split()}
    muster = re.compile(r"(?:\d|eine).*?(?:Mrd\.|Milliard|Mio\.|Million|\d\.000 (?:weitere|zusätzlich)"
                        r"|% (?:der Wirtschaftsleistung|des (?:BIP|Brutto))|€)", re.I)
    for z in lesen(ORT.parents[1]/"programmauftrag/r0/regeln.csv"):
        if not muster.search(z["Lesart"]):
            continue
        key = z["ID"]
        if key in status:
            grund = status[key]
        elif z["Art"] == "Mehrfachnennung" or key == "linke-z023034.1":
            grund = "Mehrfachbeleg"
        elif z["Feld"] == "LO" or key == "linke-37.2":
            grund = "Lohnregel"
        elif key in ("union-z078008.1", "union-z078008.2", "fdp-z012027.1", "fdp-7.2", "linke-70.1"):
            grund = "Grenze oder Privatkosten"
        elif key.startswith("linke-z03403"):
            grund = "Teil der Sanierung"
        elif key == "linke-z006023.1":
            grund = "Mehrfachbeleg"
        else:
            fordere(re.search("steuer|freibetrag|pauschbetrag|abgabe|CO₂|preisobergrenze",
                              z["Lesart"], re.I), key)
            grund = "Abgabe"
        yield dict(regel=key, pdf=z["PDF"], lesart=z["Lesart"], einordnung=grund)


def posten(p, jahr, fall="ansatz"):
    """Beträge vor Restfinanzierung. Quellen und Abgrenzungen siehe Methode.md."""
    fordere(jahr in JAHRE and p in PARTEIEN, "Programm oder Jahr")
    nato = fall == "nato"
    fordere(not nato or p in ("gruene", "fdp"), "NATO-Variante")
    stufe = FAELLE.index("ansatz" if nato else fall)
    t = jahr-2025

    def wahl(a, b, c):
        return (a, b, c)[stufe]

    zeilen = []

    def buche(name, brutto, art="leistung", bezug=""):
        # Brutto bezeichnet die zusätzliche Ausgabe vor modelliertem Abgabenrückfluss.
        fordere(brutto >= 0 and art in ("geld", "lohn", "leistung", "depot", "ausland"), name)
        rueck = brutto*(1-STANDARD.lohnnetto) if art == "lohn" else 0.
        zeilen.append(dict(posten=name, art=art, bezug=bezug, brutto=brutto,
                            rueckfluss=rueck, mehr=brutto-rueck))

    if p == "afd":
        # Keine rückwirkende Zahlung für die früheren Jahrgänge.
        # Bei gleichzeitiger Änderung des Staatsangehörigkeitsrechts entfällt ein Teil.
        kinder = DEUTSCH-OHNE_DEUTSCHES_ELTERNTEIL if fall != "weit" else DEUTSCH
        buche("baby", kinder*1200*(t-.5)/1e9, "depot")
        anspruch = GEBURTEN*20000/1e9
        anteil = wahl(0., .5, 1.)
        buche("geburt", anspruch*anteil, "geld", "babyzahl")
        zeilen[-1].update(anspruch=anspruch, neu_gestundet=anspruch*(1-anteil))
    if p in ("bsw", "union", "gruene"):
        ziel = 4 if p == "bsw" else 3.5
        buche("forschung", BIP*(ziel-3.17)/100*wahl(0., .298, .5)*t/5)
    if p == "bsw":
        buche("verein", KINDER[0]*150*wahl(.25, .5, 1.)/1e9)
    if p in ("bsw", "union", "fdp"):
        # Nur zusätzliche Sprachförderung, keine zweite Finanzierung bestehender Plätze.
        kinder = 803597 + (820031 if p == "fdp" else 0)
        bedarf = kinder*wahl(.15, .23, .49)
        buche("sprache", bedarf/20*.5*4600*12*wahl(0., .5, 1.)/1e9)
    if p in ("bsw", "spd", "linke"):
        # Teilnahmeszenario abzüglich geschätzter kommunaler Vorleistung.
        buche("mittag", max(0., (11.2+3.9)*190*5.40/1000*wahl(.25, .5, 1.)-1.))
    if p in ("union", "fdp", "spd"):
        buche("digital", 5/5*wahl(0., .5, 1.))
    if p == "union":
        buche("depot", sum(KINDER)*120/1e9, "depot")
        buche("sold", (203000-184194)*(8.978896+.270648)/184194*t/4, "lohn", "lohn_basis")
    if p in ("union", "linke"):
        buche("sport", max(0., (1/4 if p == "union" else 1)-wahl(.044, .044, 0.)))
    if p in ("gruene", "linke", "spd"):
        buche("oda", 26*(.7/.56-1)*wahl(t/4, 1., 1.), "ausland")
    if p in ("gruene", "spd"):
        # Eine Preisdifferenz mit und ohne Zuschuss im selben Tarifjahr.
        ziel = 3 if p == "spd" else 0
        buche("netz", (6.65-ziel)*5.525/(6.52-3.54)*wahl(.5, 1., 1.)
              if p != "spd" or t > 1 or fall == "weit" else 0.)
    if p == "gruene":
        buche("solar", 1e6*250/4/1e9*wahl(0., .5, 1.))
    if p in ("gruene", "linke"):
        preis = 49 if p == "gruene" else 9
        buche("ticket", (58-preis)*13.5*12/1000*wahl(.5, .75, 1.))
        # Mindestbetrag für bisherige Mindestbezieher und möglicher Zuwachs am Deckel.
        delta = (500-300)*.21+(2400-1800)*.17*wahl(0., .5, 1.) if p == "gruene" else (420-300)*.21
        buche("eltern", GEBURTEN*wahl(8, 12, 14)*delta/1e9, "geld", "klein")
    if p == "linke":
        # Im engen Fall ist auch das alte Brutto-Klimageld im 65er Rahmen.
        buche("ktf", 65-26.6-wahl(83.513*320/1000, 0., 0.))
        buche("wohnen", 20-wahl(3.5, 3.5, 0.))
        buche("bildung", 100/wahl(10, 8, 4))
        faktor = wahl(.5, .75, 1.)
        buche("pflege", 200000*4124*12/1e9*faktor*t/4, "lohn", "lohn_basis")
        buche("lehre", 160000*7000*12/1e9*faktor*t/5, "lohn", "lohn_basis")
    if p == "spd":
        buche("pass", KINDER[16-6]*500*wahl(.5, .75, 1.)/1e9)
        buche("heim", 2.)
        buche("eltern", 7.41*wahl(0., 2., 4.)/14, "geld", "klein")
    if nato:
        buche("abwehr", BIP*(3.5-2.39)/100*t/10)
    return zeilen


def anwenden(hh, vorher, zeilen):
    e = dict(vorher, staat=vorher["staat"].copy(), sonstige=0.)
    for z in zeilen:
        key = "ausgabe_"+z["posten"]
        fordere(key not in e["staat"], "Doppelbuchung "+key)
        betrag = z["mehr"]
        e["staat"][key] = -betrag
        if z["art"] in ("geld", "lohn"):
            verteilung = verteilen(hh, z["bezug"], betrag)
            for k in ("geld", "budget"):
                e[k] = [x+y for x, y in zip(e[k], verteilung)]
        elif z["art"] == "ausland":
            e["ausland"] += betrag
        else:
            # Gebundene Vorsorge und Leistungsempfänger außerhalb des Geldbudgets.
            e["sonstige"] += betrag
    mehr = sum(z["mehr"] for z in zeilen)
    nahe(sum(vorher["staat"].values())-sum(e["staat"].values()), mehr, "Mehrbedarf")
    for k in ("budget", "geld"):
        nahe(summe(hh, e[k])-summe(hh, vorher[k])+e["sonstige"]+e["ausland"]-vorher["ausland"],
             mehr, "Gegenkonten "+k)
    return e
