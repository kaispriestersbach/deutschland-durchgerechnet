"""Rechne Übergang, Stichtagsbilanz und Sensitivitäten für alle sieben Ausschnitte."""
from dataclasses import replace
from .basis import Probe, REGELN
from .konsolidierung import Annahme, barwert, restrechte, vergleich
from ..steuer.regeln import fordere

VARIANTEN = {
    'haupt': Annahme(),
    'kein_ausgleich': Annahme(ausgleich=0),
    'halber_ausgleich': Annahme(ausgleich=.5),
    'halbe_anrechnung': Annahme(anrechnung=.5),
    'keine_anrechnung': Annahme(anrechnung=0),
    'nur_einstellungen': Annahme(pfad=Probe(nur_einstellungen=True)),
    'ohne_beamte': Annahme(pfad=Probe(beamte=False)),
    'ohne_erweiterung_rv': Annahme(pfad=Probe(kreis=0)),
    'ohne_wanderungsdifferenz': Annahme(pfad=Probe(migration=False)),
    'tarif_null': Annahme(oeffentlich=0),
    'tarif_20': Annahme(oeffentlich=.2),
    'zins_0': Annahme(zins=0),
    'zins_4': Annahme(zins=.04),
    'laengerer_bezug': Annahme(sterblichkeit=.8),
    'kuerzerer_bezug': Annahme(sterblichkeit=1.2),
    'pflege_teurer': Annahme(pfad=Probe(pflege_lohn=.01)),
}


def proben(name):
    yield from VARIANTEN.items()
    if name in ('afd', 'bsw', 'union'):
        yield 'niveau_48', Annahme(pfad=Probe(niveau=48))
    if name == 'fdp':
        for s, r in [('minus_eins', -.01), ('vier', .04)]:
            yield 'rendite_'+s, Annahme(pfad=Probe(rendite=r))
        yield 'ohne_fonds', Annahme(pfad=Probe(fonds=False))


def ausgaben():
    jahre, bilanz, sens, rest, wechsel = [], [], [], [], []
    for name in REGELN:
        pfad = vergleich(name)
        jahre.extend(pfad)
        for bis in (2045, 2070):
            bilanz.append(barwert(name, bis=bis))
            rest.extend(restrechte(name, Annahme(), bis))
        haupt = bilanz[-1]
        for variante, a in proben(name):
            b = barwert(name, a)
            sens.append(dict(variante=variante, saldo_2045=vergleich(name, a)[19]['entlastung'],
                             differenz=b['nach_restlast']-haupt['nach_restlast'], **b))
        # Die jährliche Entlastung hängt linear vom Ausgleich des Eigenanteils ab.
        for z in pfad:
            ag = z['ag_beamte']
            if ag and z['jahr'] in (2035, 2045, 2070):
                null = z['entlastung']+ag
                q = null/ag
                if 0 < q < 1:
                    probe = replace(Annahme(), ausgleich=q)
                    fordere(abs(vergleich(name, probe)[z['jahr']-2026]['entlastung']) < 1e-8,
                            'Ausgleichsschwelle')
                    wechsel.append(dict(partei=name, jahr=z['jahr'], ohne=null, voll=z['entlastung'],
                                        anteil=q))
    return dict(oeffentlich=jahre, barwerte=bilanz, nachlauf=rest,
                langfristproben=sens, ausgleichsschwellen=wechsel)
