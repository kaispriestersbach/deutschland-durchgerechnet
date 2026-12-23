"""Direktkonten aus #81 je Erwachsenenrang und lokale Änderungen durch neue Rücklagen."""
import csv
from collections import defaultdict
from dataclasses import replace
from functools import lru_cache

from .basis import ORT
from .vermoegensrang import BAENDER, GRENZEN, P, aufteilen
from ..bestand import tarifwerte
from ..steuer.regeln import FELDER, PROGRAMM, Paket, auszahlen, fordere, rechnen
from ..steuer.spitze.abgabe import betrag
from ..steuer.spitze.modell import MASSE, PHF23, RASTER, antragsmodell, gemeinsam
from ..steuer.vergleich import PARTEIEN, lauf, referenzzeilen
from ...programmauftrag.r2.tarife import vermoegen

PHASEN = ('ohne', 'mit')
# Zusätzliche liquide Mittel je Erwachsenem in Euro. Im oberen Bereich größere Schritte.
PUNKTE = (0, 2500, 5000, 10000, 15000, 20000, 30000, 40000, 60000, 90000,
          150000, 300000, 500000, 600000, 800000, 1000000, 1500000, 2500000, 5000000, 10000000)
RENTEN = (-12000, -6000, -2000, 0, 1000, 3000, 6000, 12000, 24000, 48000, 96000)
NORM = 40.683/MASSE


def quelle(name):
    with (ORT.parent/'steuer/spitze/ergebnisse'/(name+'.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter=';'))


def doppelt(a, kinder):
    """Überlappende AN- und AG-Mehrbeiträge der Linken in Euro im Ausgangsprofil."""
    # Bei der Linken gibt es im Programm keinen Minijob-Freibetrag. Oberhalb
    # der alten Grenzen sind die Übergangsformeln bereits ausgelaufen.
    lohn, rente = a.lohn/100, a.rente/100
    rv = .093*min(96600., max(0., lohn-96600))
    pv = .018+(.006 if not kinder and not rente and not a.ausbildung
               else -.0025*min(4, max(0, kinder-1)))
    x = max(0., lohn-66150)
    r = rente-min(rente, max(0., 66150-lohn))
    if a.gewinn:
        basis = max(14979.96, (a.gewinn+a.kapital)/100)
        mehr = min(basis, a.brutto/100)-min(66150., basis)
    else:
        mehr = a.kapital/100
    return (rv if not rente else 0.)+pv*x+(pv+.018)*r+pv*mehr+(.018*mehr if a.gewinn else 0.), rv+.018*x


def bandwerte(zeilen, q, paket):
    p = paket.partei
    gruppen = [defaultdict(lambda: defaultdict(float)) for _ in PHASEN]
    for z, r in zip(zeilen, lauf(zeilen, paket, bezugsmodell=q)):
        f, punkt = z.h.fall, RASTER[z.h.rang]
        n = len(f.erw)
        for a in f.erw:
            b = gruppen[int(a.rente > 0)][z.h.rang]
            b['mio'] += z.w
            for k in (*FELDER, 'ag'):
                b[k] += z.w*r[k]/n
            an, ag = doppelt(a, len(f.alter)+f.volljaehrig) if p == 'linke' else (0., 0.)
            b['korrektur_an'] += z.w*an
            b['korrektur_ag'] += z.w*ag
            b['abgabe'] += z.w*betrag(p, punkt)*NORM/n
    band = []
    for phase, gruppe in zip(PHASEN, gruppen):
        for name, z in zip(BAENDER, aufteilen(gruppe)):
            band.append(dict(partei=p, rentenbezug=phase, band=name, mio=z['mio'],
                             **{k: v/z['mio'] for k, v in z.items() if k != 'mio'}))
    return band


@lru_cache(None)
def direkt():
    q = antragsmodell()
    zeilen = list(referenzzeilen(gemeinsam(), q))
    ziel = {z['partei']: z for z in quelle('vergleich') if z['gruppe'] == 'Gesamt'}
    steuern = {z['partei']: float(z['mrd']) for z in quelle('abgabe') if z['variante'] == 'mittel'}
    ergebnis = []
    for p in PARTEIEN:
        band = bandwerte(zeilen, q, Paket(p, PROGRAMM))
        for k in (*FELDER, 'ag', 'abgabe'):
            wert = sum(z['mio']*z[k] for z in band)
            soll = steuern.get(p, 0.)*1000 if k == 'abgabe' else float(ziel[p][k])*MASSE
            fordere(abs(wert-soll) < .001, 'Anschluss #81 '+p+' '+k)
        ergebnis.extend(band)
    return ergebnis


@lru_cache(None)
def auswahl(phase, i):
    """Exakte Aufteilung gleicher Bestände wie in vermoegensrang.aufteilen."""
    daten = defaultdict(list)
    for h in gemeinsam():
        for nr, a in enumerate(h.fall.erw):
            if bool(a.rente) == phase:
                daten[h.rang].append((h, nr))
    gesamt = sum(h.w for gruppe in daten.values() for h, _ in gruppe)
    start, ergebnis = 0., []
    for rang, gruppe in sorted(daten.items()):
        ende = start+sum(h.w for h, _ in gruppe)/gesamt
        breite = min(ende, GRENZEN[i+1])-max(start, GRENZEN[i])
        if breite > 0:
            faktor = breite/(ende-start)/gesamt/P[i]
            ergebnis.extend((h.fall, nr, rang, h.w*faktor) for h, nr in gruppe)
        start = ende
    fordere(abs(sum(z[-1] for z in ergebnis)-1) < 1e-8, 'Ranggewicht')
    return ergebnis


def stichprobe(daten, n):
    """Systematische Mittelpunkte der gewichteten Einkommensverteilung."""
    j, ende = 0, 0.
    for f, nr, _, w in sorted(daten, key=lambda x: x[0].brutto):
        ende += w
        while j < n and (j+.5)/n < ende:
            yield f, nr
            j += 1
    fordere(j == n, 'Unvollständige Stützfälle')


def steuerwert(f, m, rente=False):
    werte = rechnen(f, m)
    netto = 0.
    for a, b, bezug in antragsmodell()(f, m, werte[1]):
        konto, _ = auszahlen(f, m, werte, bezug)
        # Die Rentenänderung von #82 ist bereits um Sozialbeiträge vermindert.
        netto += (b-a)*(sum(konto)-(konto[4] if rente else 0))/100
    return netto


def reaktion(p, phase, i, art, n=48, *, paket=None):
    """Zusatzwirkung in Euro je Person. Keine zweite Buchung der Ausgangserträge."""
    m = paket or Paket(p if p != 'referenz' else '', PROGRAMM)
    rente = art == 'rente'
    punkte = RENTEN if rente else PUNKTE
    werte = [0.]*len(punkte)
    for f, nr in stichprobe(auswahl(phase, i), n):
        vorher = steuerwert(f, m, rente)
        a = f.erw[nr]
        for j, x in enumerate(punkte):
            if x == 0:
                continue
            if rente:
                neu = replace(a, rente=max(1, a.rente+x*100))
            else:
                neu = replace(a, kapital=a.kapital+x*art)
            fall = replace(f, erw=f.erw[:nr]+(neu,)+f.erw[nr+1:],
                           geld=f.geld+(0 if rente else x*100))
            werte[j] += (steuerwert(fall, m, rente)-vorher)/n
    return tuple(werte)


def bestandskurve(p, phase, i):
    """Nichtlinearität an der Spitze erhalten. Zusatzvermögen je Erwachsenem."""
    if p not in ('bsw', 'linke'):
        return (0.,)*len(PUNKTE)
    teile = defaultdict(float)
    for f, _, rang, w in auswahl(phase, i):
        teile[rang, len(f.erw)] += w
    werte = [0.]*len(PUNKTE)
    for (rang, n), w in teile.items():
        punkt = RASTER[rang]
        r = PHF23[punkt.gruppe]
        cent = round(100*punkt.netto)
        firma = max(0, round(cent*r['Betriebswert']/r['Vermögen']))
        q = r['Betriebsquote']/100
        for j, x in enumerate(PUNKTE):
            v = cent+x*100*n
            last = (q*vermoegen(v-firma, firma, p, tarifwerte())
                    +(1-q)*vermoegen(v, 0, p, tarifwerte()))
            werte[j] += w*NORM*last/(100*n)
    return tuple(werte)


def kurven(n=48):
    for p in ('referenz', *PARTEIEN):
        for phase, name in enumerate(PHASEN):
            for i, band in enumerate(BAENDER):
                for art in (0, 2, 4, 'bestand', 'rente'):
                    if art == 'rente' and not phase:
                        continue
                    werte = (bestandskurve(p, phase, i) if art == 'bestand'
                             else reaktion(p, phase, i, art, n))
                    for x, y in zip(RENTEN if art == 'rente' else PUNKTE, werte):
                        yield dict(partei=p, rentenbezug=name, band=band, art=str(art),
                                   basis=x, euro=y)
