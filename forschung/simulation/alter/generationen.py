"""Tilgung der Differenzschuld und erwarteter Lebenssaldo je Geburtsjahr."""
from collections import defaultdict

from .basis import REGELN
from .finanzlast import HAUPT, pfad
from .ansprueche import ENDE, MAXALTER, ueberleben
from .jahrgaenge import (ALTERSJAHRE, GEBURTEN, NETTOBASIS, personen, privat,
                        querschnitte, schluessel, verteilen)
from .lebenslauf import NETTO, START, ZINS, risiko
from ..steuer.regeln import fordere

# Laufzeit, Verteilung der Rückzahlung, realer Kreditzins ab 2026.
PLAENE = {'basis': (30, 'netto', .01), 'kurz': (10, 'netto', .01),
          'lang': (60, 'netto', .01), 'arbeit': (30, 'arbeit', .01),
          'teuer': (30, 'netto', .03)}
PROBEN = ('saldo','kurz','lang','arbeit','teuer','sofort','profil2070','ohne_lohn',
          'ohne_pflege','mit_firma','demografie','zins0','zins4','rollend','fonds','zeit')


def rate(name, plan, j, anfang, neu, tilgung, zins, art='netto'):
    anteile = schluessel(min(j, ENDE))[art]
    kosten = tilgung+zins
    alt = sum(w for a, w in enumerate(anteile) if j-a <= START)
    kinder = sum(w for a, w in enumerate(anteile) if START-17 <= j-a <= START)
    return dict(partei=name, plan=plan, jahr=j, anfang=anfang, neu=neu, tilgung=tilgung,
                zins=zins, dienst=kosten, ende=anfang+neu-tilgung, erwachsene=kosten*(alt-kinder),
                kinder=kosten*kinder, spaeter=kosten*(1-alt))


def rollend(name):
    """Jede Primärlücke separat, Tilgung und Zinsen ab Folgejahr aus Einkommen."""
    kredite = {m['jahr']: m['primaer']-.5*max(0., m['primaer']) for m in pfad(name, 'mix')}
    rest = 0.
    for j in range(START+1, ENDE+31):
        tilgung = sum(kredite.get(j-n, 0.)/30 for n in range(1, 31))
        z = rate(name, 'rollend', j, rest, kredite.get(j, 0.), tilgung, .01*rest)
        rest = z['ende']
        yield z
    fordere(abs(rest) < 1e-8, 'Offene Kreditjahrgänge')


def schuldendienst(name, plan, betrag):
    """Gleiche reale Tilgung. Negative Differenz wird symmetrisch zurückgegeben."""
    dauer, art, zins = PLAENE[plan]
    rest = betrag
    for n in range(1, dauer+1):
        j = ENDE+n
        tilgung = betrag/dauer if n < dauer else rest
        yield rate(name, plan, j, rest, 0., tilgung, rest*zins, art)
        rest -= tilgung


def nachwelt():
    # Gegenprobe für den Schuldendienst mit geschlossener Bevölkerung ab 2071.
    # Keine Nettozuwanderung, konstant viele Geburten und heutige Sterbetafel.
    pop = personen(ENDE)
    for j in range(ENDE+1, ENDE+31):
        pop = (pop[0],)+tuple(pop[a]*ueberleben(a, a+1) for a in range(MAXALTER))
        yield j, tuple(w/n for w, n in zip(verteilen(pop, NETTOBASIS), pop))


def last(d, a, betraege, demografie):
    """Zusätzliche Finanzierung in Mrd. Euro gegenüber dem Hauptlauf vor Tilgung."""
    j, s = d['jahr'], d['anteil']
    u, l = s['netto'][a], s['arbeit'][a]
    if j <= ENDE:
        m, t = d['m'], d['teuer']
        # Ohne Kredit wird der Primärbedarf jedes Jahr unmittelbar gedeckt.
        # Die Hälfte positiver Lücken bleibt im bisherigen Mix. Keine Kreditzinsen.
        bedarf = m['primaer']
        aufschlag = max(0., bedarf)
        sofort = u*(bedarf-.25*aufschlag)+l*.25*aufschlag/(2-HAUPT.oeffentlich)
        mix = u*m['umlage']+l*m['an']
        rolle = sofort-mix+u*(betraege['rollend',j]-(bedarf-.5*aufschlag))
        return dict(basis=0., kurz=0., lang=0., arbeit=0., demografie=0., rollend=rolle, fonds=0.,
                    teuer=u*t['umlage']+l*t['an']-mix, sofort=sofort-mix)
    kosten = {k: betraege.get((k, j), 0.)*s[art][a] for k, (_, art, _) in PLAENE.items()}
    kosten['sofort'] = 0.
    kosten['rollend'] = betraege.get(('rollend',j), 0.)*u
    frei = min(max(0., d['m']['schuld']), d['m']['fonds'])
    kosten['fonds'] = kosten['basis']*(1-frei/d['m']['schuld']) if frei else kosten['basis']
    kosten['demografie'] = (betraege['basis', j]*demografie[j][a]*personen(j)[a]
                            if j in demografie else 0.)
    return kosten


def bilanz(name):
    generation = {g: defaultdict(float) for g in GEBURTEN}
    dienst, jahreswerte = list(rollend(name)), []
    betraege = {('rollend', z['jahr']): z['dienst'] for z in dienst}
    demografie = dict(nachwelt())
    for d in querschnitte(name):
        j, m = d['jahr'], d['m']
        if j == ENDE:
            for plan in PLAENE:
                schuld = (d['teuer'] if plan == 'teuer' else m)['schuld']
                for z in schuldendienst(name, plan, schuld):
                    betraege[plan, z['jahr']] = z['dienst']
                    dienst.append(z)
        pop = personen(j)
        kontrollen = defaultdict(float, vor1925_mrd=0.)
        for a in ALTERSJAHRE:
            geb = j-a
            rente, pflege, lohn, direkt, laufend, firma = privat(d, a)
            zahl = last(d, a, betraege, demografie)
            for k, v in (('direkt', direkt), ('laufend', laufend), ('firma', firma),
                         ('pflege', pflege), ('dienst', zahl['basis'])):
                kontrollen[k] += v
            if geb not in generation:
                fordere(zahl['basis'] == 0., 'Jahrgang fehlt in Tilgung')
                if geb < GEBURTEN.start:
                    kontrollen['vor1925_mrd'] += (betraege.get(('rollend', j), 0.)
                                                   *d['anteil']['netto'][a])
                continue
            b = generation[geb]
            # Steueranteile sind Summen aller zu diesem Zeitpunkt Anwesenden.
            # Keine zweite Sterblichkeitsgewichtung auf Bevölkerungssummen.
            b['dienst_mrd'] += zahl['basis']
            b['arbeit_mrd'] += zahl['arbeit']
            b['lang_mrd'] += zahl['lang']
            b['rollend_mrd'] += betraege.get(('rollend', j), 0.)*d['anteil']['netto'][a]
            start = max(START, geb)
            n = j-start
            w = 1000*ueberleben(start-geb, a)/pop[a]
            bw = w/(1+ZINS)**n
            vor = rente+pflege+lohn-direkt-laufend
            saldo = vor-zahl['basis']
            for k, x in (('rente', rente), ('pflege', pflege), ('verdienst', lohn),
                         ('direkt', direkt), ('laufend', laufend), ('firma', firma),
                         ('schuldendienst', zahl['basis']), ('vor_tilgung', vor),
                         ('saldo', saldo), ('nach2070', saldo if j > ENDE else 0.)):
                b[k] += bw*x
            for k in ('kurz','lang','arbeit','teuer','sofort','demografie','rollend','fonds'):
                b[k] += bw*(vor-zahl[k])
            fest = NETTO*(d['letzte'][a]*d['f']-d['neu'][a])+d['reifung']*d['anteil']['netto'][a]
            b['profil2070'] += bw*(saldo+fest)
            # Das Stundenprofil ist bereits je Person angegeben.
            stunden = risiko(a)[2]*float(REGELN[name]['hilfe'])
            b['zeit'] += bw*(saldo+15*stunden*pop[a]/1000)
            b['zins0'] += w*saldo
            b['zins4'] += w*saldo/1.04**n
        fordere(abs(kontrollen['direkt']-m['privat_direkt']*d['f']) < 1e-7, 'Direkte Last')
        fordere(abs(kontrollen['pflege']-(d['heim']+d['ambulant'])*d['f']) < 1e-7, 'Pflege')
        fordere(abs(kontrollen['dienst']-betraege.get(('basis',j),0.)) < 1e-7, 'Schuldendienst')
        luecke = m['umlage']+m['an'] if j <= ENDE else d['primaer']
        fordere(abs(kontrollen['laufend']-luecke) < 1e-7, 'Primärdeckung')
        jahreswerte.append(dict(partei=name, jahr=j, primaer=d['primaer'], reifung=d['reifung'],
                                **kontrollen))
    for plan, feld in [('basis', 'dienst_mrd'), ('lang', 'lang_mrd'),
                       ('arbeit', 'arbeit_mrd'), ('rollend', 'rollend_mrd')]:
        soll = sum(z['dienst'] for z in dienst if z['plan'] == plan)
        ist = sum(b[feld] for b in generation.values())
        if plan == 'rollend':
            ist += sum(z['vor1925_mrd'] for z in jahreswerte)
        fordere(abs(soll-ist) < 1e-7, 'Schuldendienst je Geburtsjahr')
    ergebnis = []
    for g, b in generation.items():
        b['ohne_lohn'] = b['saldo']-b['verdienst']
        b['ohne_pflege'] = b['saldo']-b['pflege']
        b['mit_firma'] = b['saldo']-.5*b['firma']
        b['barwert2025'] = b['saldo']/(1+ZINS)**max(0, g-START)
        werte = [b[k] for k in PROBEN]
        stabil = 'plus' if min(werte) > .005 else 'minus' if max(werte) < -.005 else 'offen'
        ergebnis.append(dict(partei=name, geburt=g, start=max(START, g), **b, stabil=stabil))
    return ergebnis, dienst, jahreswerte


def ausgaben():
    gruppen, dienste, jahre = [], [], []
    for name in REGELN:
        g, d, j = bilanz(name)
        gruppen.extend(g)
        dienste.extend(d)
        jahre.extend(j)
    return dict(jahrgaenge=gruppen, schuldendienst=dienste, generationenkonten=jahre)
