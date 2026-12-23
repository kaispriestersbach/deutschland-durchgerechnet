"""Verteilungswirkungen unter gekreuzten Finanzierungen für #81 und #82."""
import argparse
from collections import defaultdict
from itertools import product

from .ansprueche import ENDE
from .auslauf import befristet
from .basis import REGELN, lesen
from .finanzlast import WEGE, finanzieren, grundlage
from .generationen import PLAENE, schuldendienst
from .jahrgaenge import GEBURTEN, querschnitte
from .kapitalpfad import jahr, jahresdaten, profile, tabellen
from .laufzeiten import DAUER, SPALTEN, START, kinder, stabil
from .pruefen import ERG, tabelle
from .steuerbruecke import BAENDER, P, fordere

STEUER = ('netto', 'kopf', 'frei', 'halb')
SOZIAL = ('mix', 'umlage', 'lohn', 'kredit')
KOMBIS = tuple(product(STEUER, SOZIAL))
FELDER = tuple(a+'_'+b for a, b in KOMBIS)
STICHTAGE = (2026, 2029, 2033, 2045, 2070, 2071, 2100, 2101, 2220)


class Teilkredit:
    """#81 bis 2070 hälftig finanzieren. Beträge in Mrd. Euro einschließlich Zins."""
    def __init__(self):
        self.rest = 0.
        self.plan = {}

    def __call__(self, j, luecke):
        anfang = self.rest
        zins = anfang*PLAENE['basis'][2]
        if j <= ENDE:
            umlage = .5*(luecke+zins)
            self.rest += umlage
            if j == ENDE:
                self.plan = {z['jahr']: z for z in schuldendienst('steuer', 'basis', self.rest)}
        else:
            rate = self.plan.get(j, {})
            umlage = luecke+rate.get('dienst', 0.)
            self.rest = rate.get('ende', 0.)
        fordere(abs(anfang+zins+luecke-umlage-self.rest) < 1e-8, 'Schuldenkonto #81')
        return umlage


def sozialpfad(p, schnitte, weg):
    """Ersetze allein die Finanzierung der bereits konsolidierten Primärlücke."""
    rest, plan = 0., {}
    for d in schnitte:
        j = d['jahr']
        if j <= ENDE:
            basis = {k: d["m"][k] for k in grundlage(p)[0]}
            m = finanzieren(basis, WEGE[weg], rest)
            rest = m['schuld']
            if weg == 'mix':
                fordere(abs(rest-d['m']['schuld']) < 1e-8, 'Schuldenanschluss #82')
            if j == ENDE:
                plan = {z['jahr']: z for z in schuldendienst(p, 'basis', rest)}
            privat, firma = m['umlage']+m['an'], m['ag']
        else:
            # jahresdaten verteilt ab 2071 die laufende Lücke und den Schuldendienst.
            rate = plan.get(j, {})
            rest = rate.get('ende', 0.)
            privat, firma = d['primaer']+rate.get('dienst', 0.), 0.
        yield dict(d, m=m, privat82=privat, firma82=firma, rest82=rest)


def konten(p, dauer, weg, schnitte, daten, ref, jahre, *, deckung=None, steuerwege=STEUER, folge=None):
    bis = None if dauer == 'dauerhaft' else START+DAUER[SPALTEN.index(dauer)]
    pfad = list(sozialpfad(p, schnitte, weg))
    wechsel = (bis, ref) if bis else None
    alt = defaultdict(lambda: defaultdict(float))
    bestand = {s: {} for s in steuerwege}
    salden = {s: defaultdict(lambda: defaultdict(float)) for s in steuerwege}
    kredit = Teilkredit()
    verlauf = jahresdaten(p, daten, pfad=pfad, wechsel=wechsel)
    for d, (j, skala, zellen) in zip(pfad, verlauf):
        extern = 0.
        if deckung is not None and (bis is None or j <= bis):
            zellen, extern = deckung(j, zellen)
        # Investitionen können noch nach dem letzten Ausgabenjahr wirken.
        if folge is not None:
            zellen, zusatz = folge(j, zellen)
            extern += zusatz
        kinder(p, d, alt)
        for _, i, g, _, bw, _, zahlung, *_ in zellen:
            if g in GEBURTEN:
                alt[g, i]['alt'] += bw*zahlung
        for s in steuerwege:
            teil = kredit if s == 'halb' else None
            bestand[s], z = jahr(p, s, j, skala, zellen, bestand[s], salden[s], None,
                                 bis=bis, kredit=teil, extern=extern)
            if j in STICHTAGE:
                jahre.append(dict(partei=p, dauer=dauer, steuer=s, sozial=weg, jahr=j,
                                  luecke81=z['haushalte_mrd']-z['beitrag_ag_mrd']-extern,
                                  umlage81=z['umlage_mrd'], schuld81=teil.rest if teil else 0.,
                                  primaer82=d['primaer'], privat82=d['privat82'],
                                  firma82=d['firma82'], schuld82=d['rest82']))
    for g in GEBURTEN:
        for s in steuerwege:
            werte = [alt[g, i]['alt']+salden[s][g, i]['zusatz'] for i in range(len(P))]
            for band, wert in zip(BAENDER, werte):
                yield (g, band), s, wert
            yield (g, 'Mittel'), s, sum(q*x for q, x in zip(P, werte))
            yield (g, 'Oben minus unten'), s, werte[-1]-werte[0]


def richtung(werte):
    """Vollständiger Vergleich und isolierte Änderungen ab dem bisherigen Hauptlauf."""
    steuer = [werte[s, 'mix'] for s in STEUER]
    sozial = [werte['netto', w] for w in SOZIAL]
    alle = list(werte.values())
    return dict(nur_steuer=stabil(steuer), nur_sozial=stabil(sozial),
                alle=stabil(alle), ab_1000=stabil(alle, 1000),
                spannweite=max(alle)-min(alle))


def ausgaben():
    daten = tabellen()
    ref = dict(profile('referenz', *daten))
    alt = {(z['partei'], int(z['geburt']), z['band']): z for z in lesen('ergebnisse/laufzeiten')}
    kopf = {(z['partei'], int(z['geburt']), z['band']): float(z['kopf'])
            for z in lesen('ergebnisse/lebenskonten')}
    jahre, salden = [], []
    for p in REGELN:
        direkt = dict(profile(p, *daten))
        for dauer, n in zip(SPALTEN, (*DAUER, 0)):
            schnitte = list(befristet(p, START+n) if n else querschnitte(p))
            gruppen = defaultdict(dict)
            for w in SOZIAL:
                for key, s, x in konten(p, dauer, w, schnitte, direkt, ref, jahre):
                    gruppen[key][s, w] = x
            for (g, band), werte in gruppen.items():
                key = p, g, band
                fordere(abs(werte['netto', 'mix']-float(alt[key][dauer])) < 2e-6, 'Laufzeitanschluss')
                if not n and band in BAENDER:
                    fordere(abs(werte['kopf', 'mix']-kopf[key]) < 2e-6, 'Kopfanschluss')
                if p == 'referenz':
                    fordere(max(map(abs, werte.values())) < 1e-7, 'Nullpfad')
                salden.append(dict(partei=p, dauer=dauer, geburt=g, band=band,
                                   **{k: werte[paar] for k, paar in zip(FELDER, KOMBIS)},
                                   **richtung(werte)))
            print(p, dauer, 'geprüft', flush=True)
    return dict(gegenfinanzierung=salden, gegenkonten=jahre)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schreiben', action='store_true')
    args = parser.parse_args()
    for name, daten in ausgaben().items():
        pfad = ERG/(name+'.csv')
        text = tabelle(daten).encode()
        if args.schreiben:
            pfad.write_bytes(text)
        fordere(pfad.read_bytes() == text, name)
        print(name, len(daten), flush=True)


if __name__ == '__main__':
    main()
