"""Finanzierungswege, Preis einer gegebenen Lohnsumme und private Verteilung."""
from .basis import REGELN
from .finanzlast import WEGE, ZIELE, pfad
from .haushaltslast import verteilen


def ausgaben():
    konten, gruppen, varianten = [], [], []
    for name in REGELN:
        for weg in WEGE:
            for z in pfad(name, weg):
                konten.append(z)
                if z['jahr'] not in ZIELE:
                    continue
                reihen = verteilen(z)
                alle = next(reihen)
                fix = None
                if weg == 'mix':
                    gruppen.append(alle)
                    gruppen.extend(reihen)
                    fix = next(verteilen(z, statisch=True))
                varianten.append(dict(**z, einheiten=alle['mio'], mittel=alle['netto'],
                                      median=alle['median'], prozent=alle['prozent'],
                                      direkt_euro=alle['direkt'], zusatz_euro=alle['zusatz'],
                                      statisch=fix['netto'] if fix else ''))
    return dict(finanzwege=konten, finanzgruppen=gruppen, finanzvergleich=varianten)
