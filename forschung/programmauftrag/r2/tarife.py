"""R2 · Beträge in Cent. Tarifformeln für vorgegebene synthetische Bemessungsgrundlagen."""
from decimal import Decimal as D
from ..r1.konten import anteil, cent, fordere


def grund(x):
    """§ 32a Abs. 1 ab 2026, Eingang und Ergebnis in ganzen Euro."""
    fordere(type(x) is int and x >= 0, "Tarifbasis")
    if x <= 12348:
        return 0
    if x <= 17799:
        y = D(x-12348)/10000
        return int((D("914.51")*y+1400)*y)
    if x <= 69878:
        z = D(x-17799)/10000
        return int((D("173.10")*z+2397)*z+D("1034.87"))
    if x <= 277825:
        return (42*x-1113563)//100
    return (45*x-1947038)//100


def tarif(basis, partei, werte, alternativ=False):
    """Modellvarianten zwischen belegten Eckwerten, kein vollständiger Parteitarif."""
    x = max(0, basis//100)
    if partei == "afd":
        return grund(max(0, x-werte["afd-49.1"]+12348))*100
    if partei == "fdp":
        plus = werte["fdp-8.1"]
        grenze = werte["fdp-8.2"]
        a = 17799 + plus
        if alternativ or x <= a:
            return grund(max(0, x-plus))*100
        # Zweite Progressionszone strecken. Grenzsatz steigt von 23,97 auf 42 %.
        u = min(x, grenze)-a
        t = D("1034.87")+D("0.2397")*u+D("0.1803")*u*u/(2*(grenze-a))
        return 100*int(t+D("0.42")*max(0, x-grenze)+D("0.03")*max(0, x-277825))
    if partei == "linke":
        a, b = werte["linke-12.1"], 85000
        u = max(0, min(b, x)-a)
        if alternativ:
            # Alternativer linearer Grenzsatzanstieg von 14 auf 53 Prozent.
            t = D("0.14")*u + D("0.39")*u*u/(2*(b-a))
        else:
            t = grund(u+12348)
        for nr, unten, oben in [(2, b, 250000), (3, 250000, 1000000), (4, 1000000, x)]:
            t += D(werte[f"linke-12.{nr}"])*max(0, min(x, oben)-unten)/100
        return int(t)*100
    return grund(x)*100


def steuer(h, fall, partei, werte, alt=False):
    n = fall["Erwachsene"]
    lohn, rente = h["Lohn"], h["Rente"]
    if partei == "union" and fall["ID"] == "H5":
        lohn = max(0, lohn-12*100*werte["union-22.3"])
    if partei == "bsw" and lohn+h["Kapital"] == 0 and rente <= 1200*werte["N74"]:
        rente = 0
    pausch = werte["gruene-44.2"] if partei == "gruene" else 1230
    basis = max(0, lohn-100*pausch)+rente
    sparer = werte["afd-52.1"] if partei == "afd" else 1000
    kapital = max(0, h["Kapital"]-100*n*sparer)
    einzeln = n == 2 and (partei == "linke" or (partei == "gruene" and fall["Neuehe"]))
    faktor = 1 if einzeln else n

    def normal(x):
        if einzeln:
            x = max(0, x-100*(werte["linke-12.1"] if partei == "linke" else 12348))  # zweiter Erwachsener stets ohne eigene Einkünfte
        est = faktor*tarif(x//faktor, partei, werte, alt)
        soli = min(55*est//1000, 119*max(0, est-2035000*faktor)//1000)
        return est, 0, 0 if partei in ("afd", "fdp", "union") else soli

    progressiv = normal(basis+kapital)
    if partei in ("bsw", "linke", "spd"):
        return progressiv
    est, _, soli = normal(basis)
    abzug = anteil(kapital, 2500)
    getrennt = (est, abzug, soli+(0 if partei in ("afd", "fdp", "union") else 55*abzug//1000))
    return min((getrennt, progressiv), key=sum)


def vermoegen(privat, betrieb, partei, werte, alt=False, ausweichen=0):
    """Eine Eigentümerperson je steuerpflichtigem Fall. Keine Abgabe im Grundpfad."""
    fordere(0 <= ausweichen <= 10000 and betrieb >= 0, "Vermögensbasis")
    p, b = (anteil(v, 10000-ausweichen) for v in (privat, betrieb))
    if partei == "bsw":
        x = max(0, p+b)
        grenzen = (2500000000, 10000000000, 100000000000)
        saetze = werte["N10"]
        if alt:
            return anteil(x, 100*max([s for s, g in zip(saetze, grenzen) if x >= g] or [0]))
        return sum(anteil(max(0, min(x, hi)-lo), s*100)
                   for lo, hi, s in zip(grenzen, grenzen[1:]+(x,), saetze))
    if partei != "linke":
        return 0
    spitze = werte["linke-9.4"]*100
    x = max(0, p-100*werte["linke-9.1"])+max(0, b-100*werte["linke-9.2"])
    u = min(x, 4900000000)
    # Ansatz ab dem ersten steuerpflichtigen Euro. Alternativ Durchschnittssatz.
    if alt:
        return cent(x*4900000000+4*u*x, 490000000000) + anteil(max(0, x-99900000000), spitze-500)
    return (cent(u*4900000000+2*u*u, 490000000000)
            + anteil(max(0, min(x, 99900000000)-4900000000), 500)
            + anteil(max(0, x-99900000000), spitze))


def konsum(brutto, vorher, nachher, weitergabe):
    """Identische Menge. Rückgabe Endpreis, Umsatzsteuer und Nettoerlös."""
    fordere(0 <= weitergabe <= 10000 and brutto >= 0, "Konsum")
    ziel = cent(brutto*(100+nachher), 100+vorher)
    preis = brutto-anteil(brutto-ziel, weitergabe)
    ust = cent(preis*nachher, 100+nachher)
    return preis, ust, preis-ust
