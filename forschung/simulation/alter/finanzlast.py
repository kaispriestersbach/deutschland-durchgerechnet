"""Private Finanzierungsbeiträge und zusätzliche Staatsschuld, in Mrd. Euro 2025."""
from dataclasses import dataclass
from functools import lru_cache

from .ansprueche import jahrespfad
from .basis import ALTER, REGELN, erwerb, referenz
from .konsolidierung import Annahme, pflegebeitraege, vergleich
from ..steuer.regeln import fordere


@dataclass(frozen=True)
class Weg:
    umlage: float
    lohn: float
    zins: float = .01
    weitergabe: float = 0.
    abzug_priv: float = 0.
    abzug_firma: float = 0.

    def __post_init__(self):
        fordere(0 <= self.umlage and 0 <= self.lohn and self.umlage+self.lohn <= 1, 'Deckung')
        fordere(0 <= self.abzug_priv < 1 and 0 <= self.abzug_firma < 1, 'Steuerrückwirkung')
        fordere(0 <= self.weitergabe <= 1 and self.zins > -1, 'Finanzierungsannahmen')


WEGE = {
    'mix': Weg(.25, .25), 'wie_80': Weg(.5, 0), 'umlage': Weg(1, 0),
    'lohn': Weg(0, 1), 'kredit': Weg(0, 0), 'halb_weiter': Weg(.25, .25, weitergabe=.5),
    'abzug': Weg(.25, .25, abzug_priv=.20, abzug_firma=.25),
    'zins_null': Weg(.25, .25, 0), 'zins_drei': Weg(.25, .25, .03),
}
ZIELE = (2035, 2045, 2070)
HAUPT = Annahme()


def direkt(z, k):
    """Nur Änderungen der Finanzierung bei gegebenem Erwerbsstatus. Schon in #82 gebucht."""
    j, name = z['jahr'], z['partei']
    r = referenz(j)
    selbst = (z['neu']-z['beamte'])*.8*r['lohn']/1000*r['satz']
    an_rv = z['deckel']*r['satz']/2
    ag_rv = an_rv-k['ag_tarif_rv']
    # Trenne zusätzlichen Einzug bzw. Beitragssenkung vom Mengen- und Renteneffekt.
    ein, beitrag, _, _ = pflegebeitraege(z, k['renten_neu']-k['ersetzt_altansatz'], HAUPT)
    pv_delta = beitrag-ein/(1+float(REGELN[name]['mehrbasis']))
    ag_pv = k['ag_tarif_pv']*(1-HAUPT.oeffentlich)/HAUPT.oeffentlich
    privat_pv = pv_delta-ag_pv-k['ag_tarif_pv']
    auszahlung = z['ag_auszahlung']
    privat = selbst+an_rv+privat_pv-auszahlung
    firma = ag_rv+ag_pv
    # Dienstherr erstattet im Hauptlauf genau den neuen Arbeitnehmerbeitrag.
    fordere(abs(k['ag_beamte']-k['besoldungsausgleich']) < 1e-8, 'Eigenanteil Beamte')
    fordere(abs(privat+firma+k['ag_tarif_rv']+k['ag_tarif_pv']
                -(selbst+2*an_rv+pv_delta-auszahlung)) < 1e-7, 'Direkte Last')
    return dict(selbst=selbst, an_rv=an_rv, privat_pv=privat_pv, auszahlung=auszahlung,
                ag_rv=ag_rv, ag_pv=ag_pv, privat_direkt=privat, firma_direkt=firma)


@lru_cache(None)
def grundlage(name):
    daten = []
    for z, k in zip(jahrespfad(name, HAUPT.pfad), vergleich(name)):
        j = k['jahr']
        basis = erwerb(ALTER[2, j])/erwerb(ALTER[2, 2025])*referenz(j)['lohn']/50500
        daten.append(dict(partei=name, jahr=j, primaer=-k['entlastung'],
                          fonds=k['kapital'], lohnfaktor=basis, **direkt(z, k)))
    return daten


def finanzieren(z, w, vorher):
    zins = vorher*w.zins
    vor_steuer = z['primaer']+zins
    # Optionale Steuerminderung. Ein Teil der Aufschläge senkt selbst wieder die
    # Einnahmen, deshalb die Lücke gleichzeitig mit dem Finanzierungsbetrag lösen.
    q = 1-HAUPT.oeffentlich
    privat = z['privat_direkt']+w.weitergabe*z['firma_direkt']
    betrieb = (1-w.weitergabe)*z['firma_direkt']
    start = vor_steuer+w.abzug_priv*privat+w.abzug_firma*betrieb
    rueck = w.lohn/(1+q)*(w.abzug_priv*(1+w.weitergabe*q)+w.abzug_firma*(1-w.weitergabe)*q)
    bedarf = start/(1-rueck) if start > 0 else start
    # Ein Überschuss reduziert den relativen Schuldenstand. Keine negative Umlage.
    basis = max(0., bedarf)
    umlage = basis*w.umlage
    # Paritätische Sonderabgabe ohne zusätzliche Punkte. Arbeitgeber im öffentlichen
    # Dienst zahlen an den eigenen Sektor. Nur private Arbeitgeber bringen netto Geld.
    an = basis*w.lohn/(1+q)
    intern = an*HAUPT.oeffentlich
    ag = an-intern
    neu = bedarf-umlage-an-ag
    weiter = (z['firma_direkt']+ag)*w.weitergabe
    firma = z['firma_direkt']+ag-weiter
    abzug_priv = w.abzug_priv*(z['privat_direkt']+an+weiter)
    abzug_firma = w.abzug_firma*firma
    netto = -z['privat_direkt']-umlage-an-weiter+abzug_priv
    fordere(abs(bedarf-vor_steuer-abzug_priv-abzug_firma) < 1e-8, 'Steuerwirkung')
    fordere(abs(-netto+firma-abzug_firma+neu-z['privat_direkt']-z['firma_direkt']-vor_steuer)
            < 1e-7, 'Finanzierung ohne doppelte Beiträge')
    # Preis einer gegebenen Lohnsumme ohne Beschäftigungs- und Stundenänderungen.
    lohn = 2032.072*z['lohnfaktor']*(1-HAUPT.oeffentlich)
    return dict(**z, zins=zins, bedarf=bedarf, umlage=umlage, an=an, ag=ag, intern=intern,
                weiter=weiter, abzug_priv=abzug_priv, abzug_firma=abzug_firma,
                netto=netto, firma=firma, je_1000=1000*firma/lohn,
                neu=neu, schuld=vorher+neu, abzueglich_fonds=vorher+neu-z['fonds'])


def pfad(name, weg):
    schuld = 0.
    for z in grundlage(name):
        r = finanzieren(z, WEGE[weg], schuld)
        yield dict(weg=weg, **r)
        schuld = r['schuld']
