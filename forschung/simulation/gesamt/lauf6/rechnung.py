"""Jährliche Kassenrechnung und Verteilung der verbleibenden Finanzierungslücke."""
from math import fsum

from ...ausgaben import modell as ausgaben
from ...deckung import modell as deckung
from ...finanzierung.rechnung import STANDARD, nahe
from ...modell import summe, weitere
from ...nutzen import modell as nutzen
from ...steuer.regeln import fordere

VOLL = ("netto", "schutz", "est")
WEGE = (*VOLL, "mix", "kopf", "kredit")


def ohne_einkommen(posten, rueckfluss=True):
    """Lohn neuer Stellen als Aufwand ohne zusätzliches Einkommen der Familien."""
    for z in posten:
        if z["art"] == "lohn":
            z = dict(z, art="leistung")
            if not rueckfluss:
                z.update(rueckfluss=0., mehr=z["brutto"])
        yield z


def jahrespaket(hh, p, jahr, netto, k, last, titel, regeln, essen, m=STANDARD, stellen="",
                wahl=None, fall="teil"):
    # Die private Seite ist ein eigenes Gegenkonto. Sie beeinflusst weder die
    # Verteilung der Steuern noch die Programmdeckung.
    start = weitere(p, jahr, m, hh, netto[p], k["steuer"], -k["privat"], -k["ag"], last)
    if p == "gruene":
        # Der alte Deckungslauf würde die SV-Regeln durch den alten Tarif ersetzen.
        # Beide neuen Veranlagungen behalten hier die Kapitalbeiträge aus Lauf 6.
        fordere(any(r["partei"] == p and r["posten"] == "kapital" and r["status"] == "variante"
                    for r in regeln), "Deckungsregister")
        delta = [y-x for x, y in zip(netto[p], netto["angleichung"])]
        beitrag = -summe(hh, delta)
        gedeckt = dict(start, staat=dict(start["staat"], angleichung=beitrag), ausland=0.)
        for feld in ("geld", "budget"):
            gedeckt[feld] = [x+y for x, y in zip(start[feld], delta)]
    else:
        gedeckt, buch = deckung.anwenden(hh, p, jahr, start, None, None, titel, regeln, fall)
        beitrag = fsum(z["oeffentlich"] for z in buch)
    posten = ausgaben.posten(p, jahr)
    if wahl is not None:
        posten = list(wahl(posten))
    if stellen:
        fordere(stellen in ("stellen", "stellen_voll"), "Neue Stellen")
        posten = list(ohne_einkommen(posten, stellen == "stellen"))
    brutto = ausgaben.anwenden(hh, gedeckt, posten)
    eigen = nutzen.entlastung(hh, p, posten, essen)
    e = nutzen.anwenden(hh, brutto, eigen)
    mehr = fsum(z["mehr"] for z in posten)
    grund = fsum(start["staat"].values())
    nahe(grund+beitrag-mehr, fsum(e["staat"].values()), "Primärsaldo vor Wechselkosten")
    teile = dict(**k, **{a: b for a, b in start["staat"].items() if a != "steuer"},
                 grund=grund, deckung=beitrag, mehr=mehr,
                 **{a: summe(hh, v) for a, v in eigen.items()}, erspart=e["erspart"])
    return e, teile


def kassen(e, k, kostenfaktor=1., binden=False):
    """Übernommener Leistungsaufwand und gegebenenfalls gebundene Beiträge."""
    kosten = k["kosten"]*kostenfaktor
    reserve = max(0., k["rv_zugang"]) if binden else 0.
    frei = fsum(e["staat"].values())-kosten-reserve
    # Die früheren Träger geben die Deckung ab. Auf der privaten Seite sind
    # vermiedene Leistungskosten zum gleichen Modellwert gegengerechnet.
    return dict(direkt=frei, wechselkosten=kosten, reserve=reserve,
                versicherung=kosten-k["privat"], betriebe=e["firma"],
                sonstige=e["sonstige"], ausland=e["ausland"])


def verteilschluessel(hh):
    return dict(netto=[max(0., h["netto"]) for h in hh],
                schutz=[max(0., h["netto"]-h["frei"]) for h in hh],
                est=[h["est_basis"] for h in hh], kopf=[h["erw"] for h in hh])


def umlage(hh, geld, basis, ziel, weg):
    """Gleicher Satz auf die aktive Basis. Kappungen bei Vollfinanzierung umlegen."""
    fordere(weg in WEGE and len(hh) == len(basis) == len(geld) and min(basis) >= 0
            and ziel >= 0, "Umlage")
    if not ziel:
        return [0.]*len(hh), 0., 0.
    frei = weg == "schutz"
    limit = [max(0., h["netto"]+v-(h["frei"] if frei else 0.)) for h, v in zip(hh, geld)]
    betrag = summe(hh, basis)
    fordere(betrag > 0, "Keine Umlagebasis")
    satz = ziel/betrag
    if weg in VOLL:
        # Sortiere nur bei bindenden Grenzen. Sobald eine Familie an ihre
        # Grenze stößt, fällt ihre Basis für den Rest der Umlage weg.
        if any(satz*x > cap for x, cap in zip(basis, limit)):
            kanten = sorted((cap/x, h["w"]*x/1000) for h, x, cap in zip(hh, basis, limit) if x)
            rest = ziel
            for grenze, anteil in kanten:
                if satz <= grenze:
                    break
                betrag -= anteil
                rest -= grenze*anteil
                fordere(betrag > 1e-10, "Lücke mit dieser Basis nicht schließbar")
                satz = rest/betrag
    last = [min(satz*x, cap) for x, cap in zip(basis, limit)]
    ist = summe(hh, last)
    if weg in VOLL:
        nahe(ist, ziel, "Vollfinanzierung")
    return last, satz, max(0., ziel-ist)


def finanzieren(hh, e, konto, weg, schuld, schluessel):
    zins = schuld*STANDARD.zins
    bedarf = max(0., zins-konto["direkt"])
    anteil = {"kredit": 0., "mix": .5}.get(weg, 1.)
    basis = schluessel[weg if weg in schluessel else "netto"]
    last, satz, ausfall = umlage(hh, e["geld"], basis, anteil*bedarf, weg)
    ende = [x-y for x, y in zip(e["budget"], last)]
    ist, privat = summe(hh, last), summe(hh, ende)
    saldo = konto["direkt"]-zins+ist
    gegen = fsum(konto[k] for k in ("versicherung", "betriebe", "ausland", "sonstige", "reserve"))
    nahe(privat+gegen+saldo+zins, 0., "Sektoren nach Zins")
    nahe(ist+ausfall, anteil*bedarf, "Umlage")
    if weg in VOLL:
        nahe(saldo, max(0., konto["direkt"]-zins), "Jahresabschluss")
    return ende, last, dict(**konto, haushalte=privat, zins=zins, luecke=bedarf,
                            satz=satz, umlage=ist, ausfall=ausfall, saldo=saldo,
                            schuld=schuld-saldo)
