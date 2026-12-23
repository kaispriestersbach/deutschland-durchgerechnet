"""Zusätzliche öffentliche Ausgaben und direkte Nettozahlungen vor der Restumlage."""
import argparse
from collections import defaultdict
from functools import lru_cache

from .ansprueche import ENDE
from .basis import lesen
from .gegenfinanzierung import DAUER, ERG, SPALTEN, START, fordere, tabelle
from .jahrgaenge import ARBEIT, JAHRE, NETTOBASIS, personen
from .restfinanzierung import (
    PARTEIEN, angleichung, anschluss, finanzwege, schluesseljahr, tabellen)
from .steuerbruecke import BAENDER, P, antragsmodell, gemeinsam, referenzzeilen
from .vermoegensrang import aufteilen
from ..ausgaben.modell import register
from ..nutzen.modell import essen, merkmale, volumen

# Dauer ab 2026 für begrenzte Vorhaben. Beträge in Mrd. Euro 2025.
FRIST = {'digital': 5, 'solar': 4}
ELTERN = {'geburt': 0, 'eltern': .5, 'kita': 3, 'schule': 11, 'schule_einkommen': 11}
KANAELE = ('lohn', *ELTERN, 'ticket', 'ticket_personen', 'netz')


def laufzeit(p, k, j, fall):
    """Faktor relativ zum Stand 2029 bei fortgesetztem Programm."""
    t = j-2025
    if k == 'sport':
        return float(t <= (4 if p == 'union' else 15))
    if k == 'bildung':
        return float(t <= {'eng': 10, 'ansatz': 8, 'weit': 4}[fall])
    if k in FRIST:
        return float(t <= FRIST[k])
    if k in ('forschung', 'lehre'):
        return min(t, 5)/4
    if k == 'baby':
        return min(t-.5, 18)/3.5
    return 1.


@lru_cache(None)
def quellen(fall):
    regeln = {key: r['regeln'] for key, r in register().items() if r['status'] == 'modell'}
    privat = {(r['partei'], int(r['jahr']), r['posten']): r
              for r in lesen('../nutzen/ergebnisse/konten')}
    teile = {(r['partei'], int(r['jahr'])): r for r in lesen('../nutzen/ergebnisse/jahre')
             if r['weg'] == 'kredit'}
    daten = defaultdict(dict)
    for r in lesen('../ausgaben/ergebnisse/konten'):
        if r['fall'] != fall:
            continue
        p, j, k = r['partei'], int(r['jahr']), r['posten']
        z = privat.pop((p, j, k))
        fordere((fall != 'ansatz' or z['aufwand'] == r['mehr']) and z['art'] == r['art'],
                'Leistungskonto '+k)
        fordere(k not in daten[p, j], 'Doppelte Ausgabe')
        daten[p, j][k] = dict(r, regeln=regeln[p, k], erspart=float(z['erspart']))
    fordere(not privat and len(daten) == 28 and sum(map(len, daten.values())) == 4*len(regeln),
            'Ausgabenregister')
    return daten, teile


@lru_cache(None)
def plan(p, j, fall='ansatz'):
    """Bei der SPD ist der Eigenanteilsdeckel bereits im Pflegepfad enthalten."""
    daten, teile = quellen(fall)
    key = p, min(j, 2029)
    z = defaultdict(float)
    for k, r in daten[key].items():
        faktor = laufzeit(p, k, j, fall) if j > 2029 else 1.
        x = float(r['mehr'])*faktor
        if (p, k) == ('spd', 'heim'):
            z['schon_pflege'] += x
            continue
        z['brutto'] += float(r['brutto'])*faktor
        z['rueckfluss'] += float(r['rueckfluss'])*faktor
        z['mehr'] += x
        if r['art'] == 'geld':
            z[k] += x
            z['gestundet'] += float(r['neu_gestundet'] or 0)
        elif r['art'] == 'leistung':
            z['leistung'] += x
        else:
            z[r['art']] += x
        if k == 'mittag':
            # Auch im engen Ausgabenfall maximal die finanzierte Mahlzeit anrechnen.
            q = min(1., x/r['erspart'])
            for art in ('kita', 'schule'):
                z[art] = q*float(teile[key][art])
            fordere(abs(z['kita']+z['schule']-q*r['erspart']) < 2e-6, 'Mittagessen')
        elif k in ('ticket', 'netz'):
            z[k] = r['erspart'] if fall == 'ansatz' else volumen(p, dict(posten=k, mehr=x))
            z[k+'_voll'] = volumen(p, dict(posten=k, mehr=x), 1., 1.)
        else:
            fordere(not r['erspart'], 'Unbekannte Eigenzahlung')
    z['direkt'] = sum(z[k] for k in ('lohn', 'geburt', 'eltern'))
    z['erspart'] = sum(z[k] for k in ('kita', 'schule', 'ticket', 'netz'))
    z['extern'] = z['leistung']+z['depot']+z['ausland']
    fordere(abs(z['mehr']-z['direkt']-z['extern']) < 1e-8 and
            abs(z['mehr']-z['brutto']+z['rueckfluss']) < 1e-5 and
            z['erspart'] <= z['leistung'], 'Ausgabensumme')
    return dict(z)


@lru_cache(None)
def profile():
    """Haushaltsmerkmale vor der Reform auf denselben Rängen wie die Steuerprofile."""
    daten = gemeinsam()
    zeilen = list(referenzzeilen(daten, antragsmodell()))
    hh = []
    for z in zeilen:
        f = z.h.fall
        hh.append(dict(id=z.h.id, w=z.w, netto=z.netto/100, skala=f.skala,
                       personen=len(f.erw)+len(f.alter), bezug=any(z.konto[7:11])))
    hh = merkmale(hh, daten)
    kita, schule = essen(hh)
    gradient = essen(hh, gradient=True)[1]
    gruppen = [defaultdict(lambda: defaultdict(float)) for _ in range(2)]
    for z, h, ki, sc, gr in zip(zeilen, hh, kita, schule, gradient):
        f = z.h.fall
        n = len(f.erw)
        familie = dict(geburt=f.alter.count(0), eltern=sum(a < 2 for a in f.alter),
                       kita=ki, schule=sc, schule_einkommen=gr, ticket=n,
                       ticket_personen=h['personen'], netz=h['kwh'])
        for a in f.erw:
            b = gruppen[int(a.rente > 0)][z.h.rang]
            b['mio'] += z.w
            b['lohn'] += z.w*a.lohn/100
            for k, x in familie.items():
                b[k] += z.w*x/n
    return [[{k: z[k]/z['mio'] for k in KANAELE} for z in aufteilen(g)] for g in gruppen]


@lru_cache(None)
def gewichte(k, elternalter=31):
    ohne, mit = profile()
    forderung = {}
    for a in range(20, len(ARBEIT)):
        q = ARBEIT[a]/NETTOBASIS[a]
        for i in range(len(P)):
            if k in ELTERN:
                x = max(0., 12-abs(a-elternalter-ELTERN[k]))*ohne[i][k]
            else:
                x = q*ohne[i][k]+(1-q)*mit[i][k]
            if x:
                forderung[a, i] = x
    return forderung


@lru_cache(None)
def verteilen(k, j, elternalter=31):
    """Euro je Person für eine Mrd. Euro. Die Verteilung ist ab 2070 konstant."""
    w = gewichte(k, elternalter)
    pop = personen(j)
    basis = sum(pop[a]*P[i]*x for (a, i), x in w.items())
    fordere(basis > 0, 'Zuordnung '+k)
    return {key: x*1000/basis for key, x in w.items()}


def ergaenzen(p, deckung, fall='ansatz'):
    def ausgabe(j, zellen):
        zellen, extern = deckung(j, zellen)
        z = plan(p, j, fall)
        if z['direkt']:
            teile = [(z[k], verteilen(k, min(j, ENDE))) for k in ('lohn', 'geburt', 'eltern') if z[k]]
            neu, gesamt = [], 0.
            for r in zellen:
                x = sum(betrag*w.get(r[:2], 0.) for betrag, w in teile)
                gesamt += r[3]*x
                neu.append((*r[:7], (*r[7], x), *r[8:]))
            fordere(abs(gesamt/1000-z['direkt']) < 1e-8, 'Direktzahlung')
            zellen = neu
        # Der private Nettozufluss steckt schon im Finanzbedarf der Haushalte.
        return zellen, extern-z['extern']
    return ausgabe


def sichern(name, zeilen, schreiben):
    pfad = ERG/(name+'.csv')
    text = tabelle(zeilen).encode()
    if schreiben:
        pfad.write_bytes(text)
    fordere(pfad.read_bytes() == text, name)
    print(name, len(zeilen), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    schreiben = parser.parse_args().schreiben
    quelle, daten = anschluss(), tabellen()
    sichern('ausgabenjahre', [dict(partei=p, jahr=j, **plan(p, j))
                              for p in PARTEIEN for j in JAHRE], schreiben)
    profile()
    angleichung(daten)
    for weitergabe, name, alt in ((False, 'ausgaben', 'rest'), (True, 'anleger', 'weitergabe')):
        vorher = {schluesseljahr(z): z for z in lesen('ergebnisse/'+alt+'konten')}
        salden, jahre = finanzwege(daten, quelle, weitergabe, zusatz=ergaenzen)
        for z in jahre:
            j = z['jahr']
            d = z['dauer']
            aktiv = d == 'dauerhaft' or j <= START+DAUER[SPALTEN.index(d)]
            z['vorher'] = float(vorher[schluesseljahr(z)]['luecke81'])
            z['mehr'] = plan(z['partei'], j)['mehr'] if aktiv else 0.
            z['rueckwirkung'] = z['luecke81']-z['vorher']-z['mehr']
        sichern(name+'geld', salden, schreiben)
        sichern(name+'konten', jahre, schreiben)


if __name__ == '__main__':
    main()
