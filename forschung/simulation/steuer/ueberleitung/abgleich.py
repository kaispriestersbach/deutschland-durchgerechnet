"""EU-SILC-Schwellen in der Haushaltssicht, Steuerstatistik in den Kernfamilien."""
from collections import defaultdict
from math import fsum

from ..bestand import MENSCHEN
from ..regeln import fordere
from ..spitze.modell import grundlage, verbinden
from .haushalt import GROESSEN, einheiten, einmalig, haushalte, paare
from .steuer import NETTO, bestand, roh

# Eurostat, ilc_di01, DE, EU-SILC 2025 (Einkommen 2024). Anteile summierter Perzentile gerundet.
SILC = {90: (54971, 23.9), 95: (67391, 14.9), 96: (71865, 12.8),
        97: (78553, 10.6), 98: (89380, 8.1), 99: (111693, 5.1)}
ANKER = (90, 95, 98)


def verteilung(hh, name, anker=(), faktor=NETTO):
    paare = sorted(((z.wert, z.w*z.personen) for z in hh), reverse=True)
    total = fsum(x*w for x, w in paare)
    masse = fsum(w for _, w in paare)
    fordere(abs(masse-MENSCHEN) < 1e-7, "Personenzahl")
    for p, (grenze, anteil) in SILC.items():
        cut = grenze*faktor
        menge = fsum(w for v, w in paare if v > cut)
        rest = masse*(100-p)/100
        oben = 0.
        for i, (v, w) in enumerate(paare):
            teil = min(rest, w)
            oben += teil*v
            rest -= teil
            if rest <= 1e-10:
                # Unteres Quantil auch bei einem Intervall ohne Beobachtungen.
                grenzwert = v if w-teil > 1e-10 else paare[i+1][0]
                break
        if p in anker:
            fordere(abs(menge-masse*(100-p)/100) < 1e-7, "Ziel P"+str(p))
        yield dict(stand=name, rang=p, gebunden=int(p in anker), grenze_2024=grenze,
                   grenze_ziel=cut, grenze_modell=grenzwert, ueber_prozent=100*menge/masse,
                   anteil_silc=anteil, anteil_modell=100*oben/total,
                   mittel_modell=total/masse, mittel_ziel=33324*faktor,
                   mittel_oben=oben/(masse*(100-p)/100))


def pruefe_haushalte(hh, daten, teile):
    summen = defaultdict(float)
    nummern = {h.id: h.w for h in daten}
    for t in hh:
        summen[t.a] += t.w
        if t.b:
            fordere(t.b.personen == 1, "Zusätzliche Person")
            summen[t.b] += t.w
    for z in teile:
        fordere(abs(summen[z]-nummern[z.id]*z.anteil) < 1e-9, "Teilfall verloren")
    kosten = fsum(z.anteil*nummern[z.id]*z.netto for z in teile)
    fordere(abs(fsum(t.w*t.einkommen for t in hh)-kosten) < 1e-5, "Einkommen verloren")
    for i, ziel in enumerate(GROESSEN, 1):
        sub = [t for t in hh if min(5, t.personen) == i]
        menge = fsum(t.w for t in sub)
        fordere(abs(menge-ziel) < 1e-8, "Haushaltsgröße")
        yield dict(groesse=i, ziel_mio=ziel, haushalte_mio=menge,
                   personen_mio=fsum(t.w*t.personen for t in sub),
                   verbunden_mio=fsum(t.w for t in sub if t.b),
                   netto_mrd=fsum(t.w*t.einkommen for t in sub)/1000)


def kalibriert(vor, quelle, teile, fix, zusammen, anker, faktor):
    # Die bereits gepaarten Teilgewichte bleiben in der Gewichtung fixiert.
    # Der Beitrag in den linearen Nebenbedingungen wird auf gemeinsame Haushalte umgestellt.
    x = defaultdict(lambda: [0.]*len(anker))
    ziele = []
    for j, p in enumerate(anker):
        grenze = SILC[p][0]*faktor
        for z in teile:
            if z.netto > z.skala*grenze:
                x[z.id][j] += z.personen*z.anteil
        sonder = fsum(t.w*t.personen for t in zusammen if t.wert > grenze)
        ersetzt = fsum(x[k][j]*w for k, w in fix.items())
        ziele.append(MENSCHEN*(100-p)/100-sonder+ersetzt)

    def neu(_, werte, zusatz):
        reserve = {h.id: fix[h.id] for h in vor if not h.spitze and h.id in fix}
        return grundlage(vor, werte+ziele, lambda h: (*zusatz(h), *x[h.id]), reserve=reserve)
    return verbinden(*quelle, abgleich=neu)


def modell(*, einheitlich=False, pauschal=False, anker=ANKER, gewinn=1., verkauf=0.,
           getrennt=False, neutral=False, stufen=4, faktor=NETTO):
    vor = bestand(einheitlich, pauschal)
    abzug = einmalig(vor, gewinn, verkauf)
    teile = tuple(einheiten(vor, abzug))
    fix, zusammen = ({}, ()) if getrennt else paare(vor, teile, neutral, stufen)
    daten = vor
    if anker:
        daten = kalibriert(vor, roh(einheitlich, pauschal), teile, fix, zusammen, anker, faktor)
    hh = tuple(haushalte(daten, teile, fix, zusammen))
    return daten, hh, teile, abzug
