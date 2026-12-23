"""Trenne den Einfluss des Ausgabenpakets, der Eigenzahlungen und der Finanzierung."""
import argparse

from .ausgabenpfad import sichern
from .basis import lesen
from .gegenfinanzierung import SPALTEN, fordere, stabil
from .lebensbudget import PROBEN
from .restvergleich import FTT, index, wechsel


def ergebnis(alt, geld, anleger, ersparnis, band):
    haupt = [x+ersparnis['erspart'] for x in geld]
    varianten = [x+y for y in ersparnis.values() for x in (*geld, *anleger)]
    return varianten, dict(vorher=stabil(alt), geld=stabil(geld), budget=stabil(haupt),
                ab_1000=stabil(haupt, 1000), wechsel_ausgaben=wechsel(alt, geld),
                wechsel_ersparnis=wechsel(geld, haupt), wechsel_gesamt=wechsel(alt, haupt),
                minimum=min(haupt), maximum=max(haupt), netto_mix=haupt[0],
                nutzung=stabil(varianten), aufwand=stabil(band),
                zusammen=stabil(varianten+band), tief=min(*varianten, *band), hoch=max(*varianten, *band))


def vergleich():
    alt, geld, anleger = index('rest'), index('ausgaben', 'geld'), index('anleger', 'geld')
    def key(r):
        return r['partei'], int(r['geburt']), r['band'], r['dauer']
    def tabelle(name):
        daten = lesen('ergebnisse/'+name)
        werte = {key(r): r for r in daten}
        fordere(len(werte) == len(daten) == len(geld)*len(SPALTEN), 'Umfang '+name)
        return werte
    budget, band = tabelle('lebensbudget'), tabelle('ausgabenband')
    fordere(alt.keys() == geld.keys() and anleger.keys() == {k for k in geld if k[0] in FTT},
            'Paarung der Geldsalden')
    for k in geld:
        p, g, b = k
        lauf, varianten, aufwand = [], [], []
        for d in SPALTEN:
            z = budget[k+(d,)]
            probe = {f: float(z[f]) for f in PROBEN}
            kosten = [float(band[k+(d,)][f]) for f in ('eng', 'ansatz', 'weit')]
            werte, r = ergebnis(alt[k][d], geld[k][d], anleger.get(k, {}).get(d, ()), probe, kosten)
            fordere(abs(r['netto_mix']-kosten[1]) < 2e-6, 'Übergang zum Hauptlauf')
            lauf.append(r)
            varianten.extend(werte)
            aufwand.extend(kosten)
            yield dict(partei=p, geburt=g, band=b, dauer=d, **r)

        # Bei Nullnähe müssen beide Extremwerte aus allen vier Läufen geprüft werden.
        def grenzen(a, b):
            return min(r[a] for r in lauf), max(r[b] for r in lauf)
        lo, hi = grenzen('minimum', 'maximum')
        tief, hoch = grenzen('tief', 'hoch')
        yield dict(partei=p, geburt=g, band=b, dauer='alle',
                   vorher=stabil([x for d in SPALTEN for x in alt[k][d]]),
                   geld=stabil([x for d in SPALTEN for x in geld[k][d]]),
                   budget=stabil([lo, hi]), ab_1000=stabil([lo, hi], 1000),
                   **{f: sum(r[f] for r in lauf)
                      for f in ('wechsel_ausgaben', 'wechsel_ersparnis', 'wechsel_gesamt')},
                   minimum=lo, maximum=hi, netto_mix='', nutzung=stabil(varianten),
                   aufwand=stabil(aufwand), zusammen=stabil([tief, hoch]), tief=tief, hoch=hoch)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    schreiben = parser.parse_args().schreiben
    sichern('budgetvergleich', list(vergleich()), schreiben)
