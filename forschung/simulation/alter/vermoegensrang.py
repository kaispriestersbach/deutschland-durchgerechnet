"""Erwachsene in den Profilen aus #81. Vermögensränge innerhalb zweier Lebensphasen."""
from collections import defaultdict
from functools import lru_cache
from itertools import accumulate
from math import fsum

from ..steuer.regeln import fordere
from ..steuer.spitze.modell import P, RASTER, antragsmodell, gemeinsam
from ..steuer.spitze.vergleich import PROBEN
from ..steuer.vergleich import referenzzeilen

BAENDER = ('0–20', '20–40', '40–60', '60–80', '80–90', '90–100')
GRENZEN = (0., *accumulate(P))


def aufteilen(bloecke):
    """Gleiche Stützstelle stets proportional teilen, auch an mehreren Grenzen."""
    gesamt = fsum(b['mio'] for b in bloecke.values())
    start = 0.
    zellen = [defaultdict(float) for _ in P]
    for _, block in sorted(bloecke.items()):
        ende = start+block['mio']/gesamt
        for z, links, rechts in zip(zellen, GRENZEN, GRENZEN[1:]):
            anteil = max(0., min(ende, rechts)-max(start, links))/(ende-start)
            if anteil:
                for k, v in block.items():
                    z[k] += v*anteil
        start = ende
    for z, p in zip(zellen, P):
        fordere(abs(z['mio']/gesamt-p) < 1e-9, 'Vermögensband')
    for k in zellen[0]:
        fordere(abs(fsum(z[k] for z in zellen)-fsum(b[k] for b in bloecke.values())) < 1e-6,
                'Ranggrenze '+k)
    return zellen


def betraege(z, a):
    """Jahresbeträge je Erwachsenem, wie in haushaltslast.schluessel."""
    n = len(z.h.fall.erw)
    lohn = a.lohn/100 if a.lohn > 667200 else 0.
    gewinn, rente, kapital = a.gewinn/100, a.rente/100, a.kapital/100
    bestand = RASTER[z.h.rang].netto
    return dict(mio=1., vermoegen=bestand, positiv=max(0., bestand)/n,
                netto=max(0., z.netto/100)/n, lohn=min(96600., lohn),
                selbst=min(96600., gewinn), grenze=min(96600., max(0., lohn-96600.)),
                rente=rente, klein=max(0., 12*1400-rente) if rente else 0.,
                weiter=lohn if rente else 0., kapital=kapital,
                pflege=min(lohn, 66150)/2+min(gewinn, 66150)+min(rente, 66150),
                mehr=kapital+sum(max(0., x-66150) for x in (lohn, gewinn, rente)))


@lru_cache(None)
def profile(variante):
    daten = gemeinsam(**({} if variante == 'basis' else PROBEN[variante]))
    phasen = [defaultdict(lambda: defaultdict(float)) for _ in range(2)]
    for z in referenzzeilen(daten, antragsmodell()):
        for a in z.h.fall.erw:
            b = phasen[int(a.rente > 0)][z.h.rang]
            for k, v in betraege(z, a).items():
                b[k] += z.w*v
    ergebnis = []
    for phase, bloecke in zip(('ohne', 'mit'), phasen):
        for band, p, z in zip(BAENDER, P, aufteilen(bloecke)):
            ergebnis.append(dict(variante=variante, rentenbezug=phase, band=band, anteil=p,
                                 mio=z['mio'], **{k: v/z['mio'] for k, v in z.items() if k != 'mio'}))
    return ergebnis
