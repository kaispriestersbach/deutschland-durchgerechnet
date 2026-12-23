"""Getrennte Einheiten. Steuerfälle, Konsumhaushalte und PHF-Ränge nie addieren."""
from math import fsum

from ..modell import PARTEIEN, korbsaetze
from ..tarife import konsum, steuer, tarif, vermoegen
from ...r1.konten import fordere
from .verteilung import EVS, PHF, lesen

# Separate Preisprobe, keine Schätzung von Lohn- oder Vermögenswachstum.
PREIS = {"nominal": 1., "Kaufkraft": 119.3/98.1*1.024*1.021}
TOP = (10, 1, .1)


def anteil(x, gesamt):
    return round(100*x/gesamt, 4) if gesamt > 0 else ""


def klassen(variante):
    """Je Klasse gleicher Mittelwert oder zwei Randpunkte bei gleicher Fall- und Einkommenssumme."""
    fordere(variante in ("Mittel", "Rand"), "Klassenprobe")
    for n in (1, 2):
        daten = [z for z in lesen("steuer") if z["Faktor"] == n]
        for j, z in enumerate(daten):
            zahl, lo = z["Fälle"], z["Ab"]
            x = 1000*z["ZVE_Tausend"]/zahl
            hi = daten[j+1]["Ab"]-1 if j+1 < len(daten) else 2*x-lo
            fordere(lo <= x <= hi, "Klassenmittel")
            if variante == "Mittel":
                yield n, x, zahl
            else:
                w = (x-lo)/(hi-lo)
                yield n, lo, zahl*(1-w)
                yield n, hi, zahl*w


def steuerprobe(w):
    # Veranlagung konstant, nur der §32a-Tarif. Keine zusätzliche Soli- oder Kapitalrechnung.
    for zeit, faktor in PREIS.items():
        for form in ("Mittel", "Rand"):
            faelle = sorted(klassen(form), key=lambda x: -x[1])
            for p in ("afd", "fdp", "linke"):
                for alt in ((False, True) if p != "afd" else (False,)):
                    liste = []
                    for n, x, zahl in faelle:
                        basis = round(x*faktor*100)//n
                        d = n*(tarif(basis, "", w)-tarif(basis, p, w, alt))/100
                        liste.append((x, zahl, d))
                    for top in TOP:
                        yield dict(Preis=zeit, Klasse=form, Partei=p, Tarif="Alternative" if alt else "Ansatz",
                                   **obere(liste, top))


def obere(liste, top):
    """Gleiche Ausgangswerte auch an der Schnittstelle proportional berücksichtigen."""
    liste = list(liste)
    gesamt = fsum(n for _, n, _ in liste)
    fordere(gesamt > 0 and all(n >= 0 for _, n, _ in liste), "Fallgewichte")
    rest = gesamt*top/100
    plus = minus = gewinner = verlierer = 0.
    for x in sorted({x for x, _, _ in liste}, reverse=True):
        gruppe = [(n, d) for y, n, d in liste if x == y]
        zahl = fsum(n for n, _ in gruppe)
        if not zahl:
            continue
        bruch = min(rest/zahl, 1.)
        plus += bruch*fsum(n*max(d, 0) for n, d in gruppe)
        minus += bruch*fsum(n*max(-d, 0) for n, d in gruppe)
        gewinner += bruch*fsum(n for n, d in gruppe if d > 0)
        verlierer += bruch*fsum(n for n, d in gruppe if d < 0)
        rest -= zahl*bruch
        if rest <= 1e-8:
            break
    fordere(abs(rest) < 1e-6 and 0 < top <= 100, "Rangmasse")
    return dict(Obere_pct=top, Vorteil_je_Fall=round((plus-minus)/(gesamt*top/100), 2),
                Gewinner_in_Gruppe_pct=anteil(gewinner, gesamt*top/100),
                Verlierer_in_Gruppe_pct=anteil(verlierer, gesamt*top/100),
                Anteil_Gewinn_pct=anteil(plus, fsum(n*max(d, 0) for _, n, d in liste)),
                Anteil_Last_pct=anteil(minus, fsum(n*max(-d, 0) for _, n, d in liste)))


def warenkorb(w):
    for p in PARTEIEN:
        essen, lokal = korbsaetze(p, w, 19)
        for probe, deckung, weitergabe in (("voll", 1., 10000), ("halb", .5, 10000),
                                            ("keine Weitergabe", 1., 0)):
            zeilen = []
            for z in EVS:
                vorteil = 0
                for feld, alt, neu in (("Nahrung_Getränke", 7, essen), ("Verpflegung", 19, lokal)):
                    vorher = round(100*z[feld]*deckung)
                    preis, _, _ = konsum(vorher, alt, neu, weitergabe)
                    vorteil += vorher-preis
                zeilen.append((z, vorteil))
            summe = sum(z["Tausend"]*d for z, d in zeilen)
            for z, d in zeilen:
                yield dict(Partei=p, Probe=probe, Netto_ab=z["Ab_Nettomonat"],
                           Preisvorteil_Monat=d/100, Anteil_Konsum_pct=anteil(d, 100*z["Konsum"]),
                           Anteil_Vorteil_pct=anteil(d*z["Tausend"], summe))


def bestand(punkt, betriebe):
    """Private und betriebliche Beträge in Cent. Firmenbesitz als eigene Teilmasse."""
    z = PHF[punkt.gruppe]
    q = z["Betriebsquote"]/100 if betriebe else 0
    wert = round(punkt.euro*100)
    if q:
        # Gleicher relativer Anteil innerhalb einer Gruppe. Bei kleinen Vermögen keine
        # höheren Firmenwerte als das Netto zulassen.
        firma = min(wert, round(wert*z["Betriebswert"]/z["Nettovermögen"]))
        yield q, wert-firma, firma
    yield 1-q, wert, 0


def haushalte(v, e, matrix, w, variante):
    """Stilisierte Erwerbshaushalte. Keine Schätzung von Transferanspruch oder Bezug."""
    fordere(variante in ("Standard", "Paar", "nur privat", "ohne Ertrag", "hoher Ertrag"),
            "Unbekannte Haushaltsvariante")
    rendite = {"ohne Ertrag": 0, "hoher Ertrag": .04}.get(variante, .02)
    fall = dict(ID="Probe", Erwachsene=2 if variante == "Paar" else 1, Neuehe=False)
    for i, wert in enumerate(v):
        z = PHF[wert.gruppe]
        finanz = z["Finanzquote"]/100*z["Finanzwert"]
        for j, einkommen in enumerate(e):
            brutto = round(100*einkommen.euro)
            kapital = min(brutto, round(100*rendite*finanz))
            h = dict(Lohn=brutto-kapital, Kapital=kapital, Rente=0)
            basis = sum(steuer(h, fall, "", w))
            est = {p: basis-sum(steuer(h, fall, p, w)) for p in PARTEIEN}
            for quote, privat, firma in bestand(wert, variante != "nur privat"):
                d = {p: (est[p]-vermoegen(privat, firma, p, w))/100 for p in PARTEIEN}
                yield wert, einkommen, matrix[i][j]*quote, d


def gruppen(v, e, matrix, w):
    daten = list(haushalte(v, e, matrix, w, "Standard"))
    for p in PARTEIEN:
        for achse in ("Vermögen", "Brutto"):
            for g, z in enumerate(PHF):
                gruppe = [(n, d[p]) for a, b, n, d in daten
                          if (a if achse == "Vermögen" else b).gruppe == g]
                masse = fsum(n for n, _ in gruppe)
                plus = fsum(n*max(d, 0) for n, d in gruppe)
                minus = fsum(n*max(-d, 0) for n, d in gruppe)
                yield dict(Partei=p, Achse=achse, Bis=z["Bis"], Masse_pct=round(100*masse, 6),
                           Vorteil_je_Fall=round((plus-minus)/masse, 2) or 0.,
                           Gewinner_pct=anteil(fsum(n for n, d in gruppe if d > 0), masse),
                           Verlierer_pct=anteil(fsum(n for n, d in gruppe if d < 0), masse),
                           Anteil_Gewinn_pct=anteil(plus, fsum(n*max(d[p], 0) for _, _, n, d in daten)),
                           Anteil_Last_pct=anteil(minus, fsum(n*max(-d[p], 0) for _, _, n, d in daten)))


def verteilung(v, e, matrix, w, name, variante="Standard"):
    daten = list(haushalte(v, e, matrix, w, variante))
    for p in PARTEIEN:
        for achse in ("Vermögen", "Brutto"):
            liste = [((a if achse == "Vermögen" else b).euro, n, d[p]) for a, b, n, d in daten]
            for top in TOP:
                yield dict(Verknüpfung=name, Annahme=variante, Partei=p, Achse=achse,
                           **obere(liste, top))


def historisch(x):
    """Tarif 2018 in ganzen Euro vor Ermäßigungen und Sonderfällen."""
    x = int(x)
    if x <= 9000:
        return 0
    if x <= 13996:
        y = x-9000
        return (99780*y*y+1400000000*y)//10**10
    if x <= 54949:
        z = x-13996
        return (22013*z*z+2397000000*z+9484900000000)//10**10
    if x <= 260532:
        return (42*x-862175)//100
    return (45*x-1643770)//100


def ruecktest():
    for n in (1, 2):
        beobachtet = 1000*sum(z["Steuer_Tausend"] for z in lesen("steuer") if z["Faktor"] == n)
        for form in ("Mittel", "Rand"):
            modell = fsum(n*historisch(x/n)*zahl for k, x, zahl in klassen(form) if k == n)
            yield dict(Faktor=n, Klasse=form, Beobachtet_EUR=beobachtet, Modell_EUR=round(modell),
                       Fehler_pct=round(100*(modell/beobachtet-1), 4))
