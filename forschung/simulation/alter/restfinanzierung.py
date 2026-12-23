"""Zusätzliche Regeln aus #80 einmal verbuchen und nur den Rest finanzieren."""
import argparse
from collections import defaultdict

from .basis import lesen
from .finanzstabilitaet import ausgabe
from .gegenfinanzierung import (
    DAUER, ERG, FELDER, KOMBIS, SOZIAL, SPALTEN, START, befristet, fordere, konten,
    profile, querschnitte, richtung, tabelle, tabellen)
from .jahrgaenge import ARBEIT, NETTOBASIS
from .steuerbruecke import (
    BAENDER, PARTEIEN, PHASEN, PROGRAMM, Paket, antragsmodell, bandwerte, gemeinsam,
    reaktion, referenzzeilen)
from ..deckung.modell import FTT, register


def anschluss():
    """Nur die zusätzlichen Buchungen, keine Salden oder Umlagen der alten Bevölkerung."""
    regeln = {(r['partei'], r['regel']): r['posten'] for r in register()
              if r['status'] == 'variante'}
    daten = defaultdict(list)
    for z in lesen('../deckung/ergebnisse/konten'):
        p, j = z['partei'], int(z['jahr'])
        art = regeln[p, z['regel']]
        fordere(art == z['posten'] or art == 'kapital' and p == 'gruene', 'Deckungsposten')
        fordere(abs(sum(float(z[k]) for k in ('oeffentlich', 'haushalte', 'betriebe', 'ausland')))
                < 2e-6, 'Gegenkonto #80')
        daten[p, j].append(z)
    for p in PARTEIEN:
        for j in range(2026, 2030):
            zeilen = daten[p, j]
            fordere({r['regel'] for r in zeilen} == {k for a, k in regeln if p == a}
                    and len({r['posten'] for r in zeilen}) == len(zeilen), 'Regelanschluss')
    return daten


def angleichung(daten):
    """Ersetze sowohl das Ausgangsprofil als auch die zwei benutzten Reaktionskurven."""
    p = 'gruene'
    paket = Paket(p, PROGRAMM, kapital_tarif=True)
    q = antragsmodell()
    zeilen = list(referenzzeilen(gemeinsam(), q))
    for z in bandwerte(zeilen, q, paket):
        phase, i = PHASEN.index(z['rentenbezug']), BAENDER.index(z['band'])
        key = p, phase, i
        daten[0][key] = {k: round(v, 6) if isinstance(v, float) else v for k, v in z.items()}
        for art in ((2, 'rente') if phase else (2,)):
            daten[1][key, str(art)] = [round(x, 6) for x in reaktion(p, phase, i, art, paket=paket)]


def schluessel(feld):
    werte = {(z['rentenbezug'], BAENDER.index(z['band'])): float(z[feld])
             for z in lesen('ergebnisse/rangprofile') if z['variante'] == 'basis'}
    def wert(a, i):
        q = ARBEIT[a]/NETTOBASIS[a]
        return q*werte['ohne', i]+(1-q)*werte['mit', i]
    return wert


def deckungsweg(p, daten, weitergabe=False):
    fordere(not weitergabe or p in FTT, 'Weitergabe nur bei Transaktionssteuer')
    gewicht = schluessel('kapital' if weitergabe else 'lohn')

    def deckung(j, zellen):
        if p == 'gruene':
            return zellen, 0.  # Bereits im neuen Steuerprofil.
        quelle = daten[p, min(j, 2029)]
        extern = -sum(float(z['betriebe'])+float(z['ausland']) for z in quelle)
        privat = -sum(float(z['haushalte']) for z in quelle)
        if weitergabe:
            privat, extern = privat+extern, 0.
        if not privat:
            return zellen, extern
        basis = sum(z[3]*gewicht(*z[:2]) for z in zellen)
        fordere(basis > 0., 'Fehlende Verteilungsbasis')
        neu, gesamt = [], 0.
        for z in zellen:
            last = 1000*privat*gewicht(*z[:2])/basis
            gesamt += z[3]*last
            # Nettoverlust im laufenden Budget und damit im öffentlichen Restbedarf.
            neu.append((*z[:7], (*z[7], -last), *z[8:]))
        fordere(abs(gesamt-1000*privat) < 1e-7, 'Haushaltslast #80')
        return neu, extern
    return deckung


def schluesseljahr(z):
    return tuple(str(z[k]) for k in ('partei', 'dauer', 'steuer', 'sozial', 'jahr'))


def finanzwege(daten, quelle, weitergabe=False, *, zusatz=None):
    ref = dict(profile('referenz', *daten))
    jahre, salden = [], []
    for p in FTT if weitergabe else PARTEIEN:
        direkt = dict(profile(p, *daten))
        deckung = deckungsweg(p, quelle, weitergabe)
        if zusatz is not None:
            deckung = zusatz(p, deckung)
        for dauer, n in zip(SPALTEN, (*DAUER, 0)):
            schnitte = list(befristet(p, START+n) if n else querschnitte(p))
            gruppen = defaultdict(dict)
            for w in SOZIAL:
                for key, s, x in konten(p, dauer, w, schnitte, direkt, ref, jahre, deckung=deckung):
                    gruppen[key][s, w] = x
            for (g, band), werte in gruppen.items():
                salden.append(dict(partei=p, dauer=dauer, geburt=g, band=band,
                                   **{k: werte[paar] for k, paar in zip(FELDER, KOMBIS)},
                                   **richtung(werte)))
            print(p, dauer, 'Weitergabe' if weitergabe else 'Basis', flush=True)
    return salden, jahre


def rechnung(daten, quelle, weitergabe=False):
    salden, jahre = finanzwege(daten, quelle, weitergabe)
    alt = {schluesseljahr(z): z for z in lesen('ergebnisse/gegenkonten')}
    for z in jahre:
        vorher = alt[schluesseljahr(z)]
        p, j = z['partei'], z['jahr']
        aktiv = z['dauer'] == 'dauerhaft' or j <= START+DAUER[SPALTEN.index(z['dauer'])]
        regeln = quelle[p, min(j, 2029)] if aktiv else []
        z['regeln'] = '|'.join(dict.fromkeys(r['regel'] for r in regeln))
        z['ohne80'] = float(vorher['luecke81'])
        z['differenz'] = z['ohne80']-z['luecke81']
        z['betriebe'] = 0. if weitergabe else sum(float(r['betriebe']) for r in regeln)
        z['ausland'] = sum(float(r['ausland']) for r in regeln)
        # Alle endogenen Rückwirkungen auf die Lücke laufen über die Haushalte.
        z['haushalte'] = -z['differenz']-z['betriebe']-z['ausland']
    return salden, jahre


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    args = parser.parse_args()

    def sichern(name, zeilen):
        pfad = ERG/(name+'.csv')
        text = tabelle(zeilen).encode()
        if args.schreiben:
            pfad.write_bytes(text)
        fordere(pfad.read_bytes() == text, name)
        print(name, len(zeilen), flush=True)

    daten, quelle = tabellen(), anschluss()
    angleichung(daten)
    for weitergabe, name in ((False, 'rest'), (True, 'weitergabe')):
        salden, jahre = rechnung(daten, quelle, weitergabe)
        sichern(name+'finanzierung', salden)
        sichern(name+'konten', jahre)
        sichern(name+'stabilitaet', list(ausgabe(name+'finanzierung')))


if __name__ == '__main__':
    main()
