"""Vergleich von Kassen und öffentlichen Arbeitgebern. Positiv bedeutet Entlastung."""
from dataclasses import dataclass

from .ansprueche import ENDE, MAXALTER, dienst, nachlauf_zugang, rechte, ueberleben, zahlungen, wert
from .basis import ALTER, REGELN, Probe, differenz, erwerb, referenz, rentenbestand
from ..steuer.regeln import fordere


@dataclass(frozen=True)
class Annahme:
    pfad: Probe = Probe()
    ausgleich: float = 1.  # öffentliche Übernahme des Arbeitnehmeranteils als separater Transfer
    anrechnung: float = 1.  # neue gesetzliche Rente mindert die ergänzende Pension
    oeffentlich: float = .10  # Anteil der übrigen betroffenen Lohnsumme
    zins: float = .02
    sterblichkeit: float = 1.


def pflegebeitraege(z, diff, a):
    name = z["partei"]
    # SPV berücksichtigt neue Rentenbeiträge und ggf. einen bindenden Steueranteil.
    sockel = z['pv_beitraege']*3.6/z['pv_effektiv']
    ein = sockel+diff*12.53/363.30335*(1+float(REGELN[name]['mehrbasis'])*a.pfad.pflegebasis)
    steuer = a.pfad.steueranteil*z['pv_ausgaben'] if name == 'bsw' else 0.
    pv = max(steuer, z['pv_ausgaben']-ein, 0.)
    beitrag = min(ein, z['pv_ausgaben']-steuer) if steuer else ein
    reserve = beitrag+pv-z['pv_ausgaben']
    return ein, beitrag, pv, reserve


def konten(z, ref, zahl, ersetzbar, a):
    j, name = z['jahr'], z['partei']
    r = referenz(j)
    # Die alten Näherungen für zusätzliche Renten vollständig ersetzen.
    altansatz = z['neue_renten']+z['deckelrente']
    # Ab Alter 60 hat der erste Lauf schon einen anteiligen Rentenbestand angesetzt.
    if j <= 2045:
        anteil = rentenbestand(differenz(name, j, a.pfad)[0])/rentenbestand(ALTER[2, j])
        altansatz += anteil*r['renten']*z['niveau']/r['niveau']
    neu = sum(zahl.values())
    diff = neu-altansatz
    rv = z['rv_bund']+diff*(1+r['kv']/r['renten'])
    ein, beitrag, pv, reserve = pflegebeitraege(z, diff, a)
    alt, pension, hinter = dienst(j, a.sterblichkeit)
    ersetzt = ersetzbar*a.anrechnung
    fordere(0 <= ersetzt <= pension+1e-8, 'Geschützte Pensionen')
    versorgung = alt+pension+hinter-ersetzt
    # Zusätzlich zum Dienstherrnanteil der Beamten ändert sich bei Tarifbeschäftigten
    # der Arbeitgeberanteil oberhalb der alten RV-Grenze und bei geändertem SPV-Satz.
    tarif_rv = z['deckel']*r['satz']/2*a.oeffentlich
    lohn = 43.21*r['lohn']/50500*erwerb(ALTER[2, j])/erwerb(ALTER[2, 2025])
    tarif_pv = lohn*(beitrag/ein-1)*a.oeffentlich/2
    ag = z['dienstherr']+tarif_rv+tarif_pv
    kompensation = z['dienstherr']*a.ausgleich
    bisher = ref['bund']-z['bund'] if j <= 2045 else ''
    kasse = ref['bund']-rv-pv+reserve-ref['pv_reserve']
    rente = ref['rv_bund']-rv-z['dienstherr']-tarif_rv-kompensation+ersetzt
    pflege = ref['pv_bund']-pv+reserve-ref['pv_reserve']-tarif_pv
    netto = rente+pflege
    referenzkosten = ref['bund']-ref['pv_reserve']+alt+pension+hinter
    kosten = rv+pv-reserve+versorgung+ag+kompensation
    fordere(abs(referenzkosten-kosten-netto) < 1e-8, 'Konsolidierung')
    return dict(partei=name, jahr=j, bisher=bisher, ersetzt_altansatz=altansatz,
                **zahl, renten_neu=neu, rv_bund_neu=rv, pv_bund_neu=pv, pv_reserve=reserve,
                kassenentlastung=kasse, ag_beamte=z['dienstherr'], ag_tarif_rv=tarif_rv,
                ag_tarif_pv=tarif_pv, arbeitgeber=ag, besoldungsausgleich=kompensation,
                pension_alt=alt, pension_zugaenge=pension, hinterbliebene=hinter,
                anrechnung=ersetzt, versorgung=versorgung, referenzkosten=referenzkosten,
                kosten=kosten, saldo_rente=rente, saldo_pflege=pflege, entlastung=netto, fonds_ein=z['fonds_ein'], kapital=z['kapital'])


def vergleich(name, a=Annahme(), bis=ENDE):
    pfad, basis, bestand = rechte(name, a.pfad, a.sterblichkeit, bis)
    return [konten(z, ref, *zahlungen(bestand, z['jahr'], name, a.pfad), a)
            for z, ref in zip(pfad, basis)]


def restrechte(name, a, bis):
    # Keine Punkte oder Rentenzugänge aus Jahren nach dem Stichtag zulassen.
    pfad, _, bestand = rechte(name, a.pfad, a.sterblichkeit, bis)
    zugang = nachlauf_zugang(name, bis, a.pfad, a.sterblichkeit)
    r = referenz(bis)
    # Konstante marginale KV- und SPV-Faktoren am Stichtag.
    pv = 12.53/363.30335*(1+float(REGELN[name]['mehrbasis'])*a.pfad.pflegebasis)
    faktor = 1+r['kv']/r['renten']-(0 if name == 'bsw' else pv)
    # Zusatzprobe für die am Stichtag laufenden höheren Bestandsleistungen.
    pop = ALTER[2, bis][65:]
    letzte = pfad[-1]
    niveauplus = r['renten']*(letzte['niveau']/r['niveau']-1)
    fest = letzte['pauschal']+letzte['mindest']
    for j in range(bis+1, bis+MAXALTER-20+1):
        weiter = sum(n*ueberleben(x, x+j-bis, a.sterblichkeit)
                     for x, n in enumerate(pop, 65))/sum(pop)
        bestandplus = weiter*(fest+niveauplus*(1.03/1.02)**(j-bis))*faktor
        zahl, grenze = zahlungen(bestand, j, name, a.pfad)
        vorzug = zugang.get(j, 0.)*wert(j, name, a.pfad)
        brutto = (sum(zahl.values())+vorzug)*faktor
        minderung = grenze*a.anrechnung
        yield dict(partei=name, stichtag=bis, jahr=j, **zahl, zugang=vorzug,
                   mit_kassen=brutto, anrechnung=minderung, rest=brutto-minderung, bestandplus=bestandplus)


def barwert(name, a=Annahme(), bis=ENDE):
    jahre = vergleich(name, a, bis)
    rest = list(restrechte(name, a, bis))

    def wert(zeilen, k):
        return sum(z[k]/(1+a.zins)**(z['jahr']-2025) for z in zeilen)

    saldo = wert(jahre, 'entlastung')
    last = wert(rest, 'rest')
    kapital = jahre[-1]['kapital']/(1+a.zins)**(bis-2025)
    return dict(partei=name, bis=bis, zins=a.zins, jahr_entlastung=jahre[-1]['entlastung'],
                kassen=wert(jahre, 'kassenentlastung'), ag=wert(jahre, 'arbeitgeber'),
                ausgleich=wert(jahre, 'besoldungsausgleich'), anrechnung=wert(jahre, 'anrechnung'),
                zahlungsbilanz=saldo, spaetere_renten=wert(rest, 'mit_kassen'),
                spaetere_anrechnung=wert(rest, 'anrechnung'), restlast=last,
                nach_restlast=saldo-last, fondsbestand=kapital, mit_fondsbestand=saldo-last+kapital,
                mit_bestandsplus=saldo-last-wert(rest, 'bestandplus'))
