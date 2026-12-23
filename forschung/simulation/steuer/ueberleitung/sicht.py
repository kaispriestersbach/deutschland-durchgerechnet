"""Freie Kontrollen und eine getrennte Beobachtungsgewichtung auf denselben Fällen."""
from collections import defaultdict
from math import fsum

from ..bestand import MENSCHEN
from ..regeln import FELDER, fordere
from ..spitze.modell import antragsmodell, gemeinsam
from ..spitze.steuerfall import STEUER, basis, kapital, klasse
from ..vergleich import referenzzeilen
from .abgleich import ANKER, SILC, verteilung
from .haushalt import Einheit, Haushalt, einheiten, haushalte
from .steuer import NETTO, bestand


def beobachtet(hh):
    """Erforderliche Gewichte einer hypothetischen Erhebung, keine geschätzten Antwortquoten."""
    a, b = [SILC[p][0]*NETTO for p in (98, 99)]
    unten = fsum(z.w*z.personen*z.wert for z in hh if z.wert <= a)
    mitte = [(z.wert, z.w*z.personen) for z in hh if a < z.wert <= b]
    oben = [(z.wert, z.w*z.personen) for z in hh if z.wert > b]
    faktor = MENSCHEN*.01/fsum(w for x, w in mitte)
    rest = unten+faktor*fsum(x*w for x, w in mitte)
    ziel = SILC[99][1]/100

    def kippen(beta):
        werte = [(x, w*(x/b)**(-beta)) for x, w in oben]
        norm = MENSCHEN*.01/fsum(w for x, w in werte)
        summe = norm*fsum(x*w for x, w in werte)
        return summe/(summe+rest), norm

    l, r = 0., 10.
    fordere(kippen(l)[0] > ziel > kippen(r)[0], "Erhebungsgewichtung nicht erreichbar")
    for _ in range(52):
        beta = (l+r)/2
        anteil, norm = kippen(beta)
        if anteil > ziel:
            l = beta
        else:
            r = beta
    fordere(abs(anteil-ziel) < 1e-10, "Einkommensanteil der oberen 1 %")
    def gewicht(x):
        return 1. if x <= a else faktor if x <= b else norm*(x/b)**(-beta)
    neu = tuple(z._replace(w=z.w*gewicht(z.wert)) if z.wert > a else z for z in hh)
    return neu, dict(exponent=beta, faktor_98_99=faktor, faktor_p99=norm,
                     faktor_250000=gewicht(250000), faktor_million=gewicht(1000000))


def gewichte(hh, oben=False):
    """Auf Teilfälle zurückführen. D10 im Haushalt ist durch die feste 90-%-Grenze bestimmt."""
    x = defaultdict(float)
    for z in hh:
        if oben and z.wert <= SILC[90][0]*NETTO:
            continue
        x[z.a.id, z.a.unten] += z.w
        if z.b:
            x[z.b.id, z.b.unten] += z.w
    return x


def stufen(hh, abzug, sicht):
    # Alle Größen bis auf die erste Zeile mit vergleichbaren 2025er Schwellen.
    def direkt(faelle, name):
        teile = tuple(einheiten(faelle, {}))
        return verteilung(haushalte(faelle, teile, {}, ()), name)

    def zeilen():
        for z in referenzzeilen(gemeinsam(), antragsmodell()):
            f = z.h.fall
            yield Haushalt(Einheit(z.h.id, len(f.erw)+len(f.alter), f.skala,
                                   z.netto/100, 1., z.unten), None, z.w)
    yield from verteilung(zeilen(), "vorher")
    yield from direkt(bestand(False, True), "fortschreibung")
    vor = bestand()
    yield from direkt(vor, "kinder")
    yield from verteilung(haushalte(vor, einheiten(vor, abzug), {}, ()), "laufend")
    # Aus unveränderten Verbindungen und den neuen freien Massen den Zwischenstand gewinnen.
    frei = [z.a for z in hh if z.b is None]
    fix = defaultdict(float)
    zusammen = [z for z in hh if z.b]
    for z in zusammen:
        fix[z.a.id] += z.w
        fix[z.b.id] += z.w
    yield from verteilung(haushalte(vor, frei, fix, zusammen), "haushalt")
    yield from verteilung(hh, "neu", ANKER)
    yield from verteilung(sicht, "erhebung", (*ANKER, 99))


def kontrolle(daten, hh, name, abzug):
    gruppen = {h.id: h for h in daten}
    w = defaultdict(float)
    for (i, _), v in gewichte(hh).items():
        w[i] += v
    oben = [h for h in daten if h.spitze]
    schwelle = SILC[99][0]*NETTO
    fest = fsum(z.w*z.personen for z in hh if z.wert > schwelle and (z.b or gruppen[z.a.id].spitze))
    fordere(set(w) == set(gruppen) and min(w.values()) > 0, "Fehlende Teilfälle")
    if name != "erhebung":
        fordere(all(abs(w[h.id]-h.w) < 1e-8 for h in daten), "Einkommensgewichte")
    return dict(stand=name, profile=len(daten), einheiten_mio=fsum(w.values()),
                haushalte_mio=fsum(z.w for z in hh), steuerfaelle=fsum(w[h.id]*1e6 for h in oben),
                zve_mrd=fsum(w[h.id]*basis(h.fall)/1e5 for h in oben),
                einmalig_mrd=fsum(w[h.id]*abzug[h.id]/1000 for h in oben),
                ueber_p99_fest_prozent=100*fest/MENSCHEN,
                effektiv=fsum(w.values())**2/fsum(v*v for v in w.values()),
                max_mio=max(w.values()))


def steuerkonto(daten, abzug):
    """Von der Steuerbemessung zum laufenden Netto der Teilfamilie vor Zusammenlegung."""
    gruppen = defaultdict(list)
    for z in referenzzeilen(daten, antragsmodell()):
        if z.h.spitze:
            gruppen[z.h.zelle].append(z)
    for r in STEUER:
        i = klasse(r)
        sub = gruppen[i]
        def mrd(wert):
            return fsum(z.w*wert(z) for z in sub)/1e5
        zve = mrd(lambda z: basis(z.h.fall))
        brutto = mrd(lambda z: z.h.fall.brutto)
        ertrag = mrd(lambda z: kapital(z.h.fall))
        sonst = brutto-zve-ertrag
        einmal = mrd(lambda z: abzug[z.h.id]*100)
        konto = {k: mrd(lambda z: z.konto[j]) for j, k in enumerate(FELDER)}
        steuer = fsum(konto[k] for k in ("est", "abgeltung", "soli", "gutschrift"))
        familien = fsum(konto[k] for k in ("kg", "uv", "bg", "gs", "wg", "kiz"))
        netto = mrd(lambda z: z.netto)
        laufend = netto-einmal-konto["funk"]
        fordere(abs(brutto+steuer+konto["sv"]+familien-einmal-laufend) < 1e-8, "Überleitung "+i)
        yield dict(klasse=i, zve=zve, hinzurechnung=sonst, kapital=ertrag, brutto=brutto,
                   steuer=steuer, sv=konto["sv"], familie=familien, rundfunk=konto["funk"],
                   netto=netto, einmalig=einmal, laufend=laufend)
