"""Jährliche Abrechnung. Bundesmittel und alternative Beiträge getrennt schließen."""
from .basis import ALTER, JAHRE, REGELN, Probe, erwerb, kohorten, referenz, rentenbestand
from .pflege import pflege
from .rente import rente
from ..steuer.regeln import fordere


def lauf(name, t=Probe(), bis=JAHRE[-1], *, wanderungsquelle=None):
    regel = REGELN[name]
    kapital = monate = 0.
    for j in range(JAHRE[0], bis+1):
        r = referenz(j)
        pop, mig_jobs, mig_lohn = kohorten(wanderungsquelle or name, j, t)
        mittel = ALTER[2, j]
        wachstum = r['lohn']/50500
        auslastung = 1+(t.arbeit-1)*(j-2025)/20
        jung = erwerb(ALTER[t.variante, j])/erwerb(mittel)*auslastung
        # Ab 2046 rechnet die Anschlussrechnung Wanderungsansprüche aus Punkten.
        alt = rentenbestand(pop if j <= 2045 else ALTER[t.variante, j])/rentenbestand(mittel)
        pf = pflege(pop, j, name, regel, t, wachstum)
        rv = rente(name, regel, j, ALTER[t.variante, j], t)
        # Beitragszahler als Erwerbsköpfe. Einbezug schon Erwerbstätiger erzeugt keine Stelle.
        bestand = 32.872179*auslastung*erwerb(ALTER[t.variante, j])/erwerb(ALTER[2, 2025])
        arbeit = mig_jobs+rv['frueh_jobs']+rv['neu']
        zahlende = bestand+arbeit
        monate += 12*zahlende
        # Frei werdende Familienzeit kann Stunden von Berufstätigen erhöhen.
        mehrlohn = mig_lohn*wachstum+(rv['frueh_jobs']+pf['arbeit_frei'])*.85*r['lohn']/1000
        beitrag_basis = (r['beitraege']/r['satz']*jung+mehrlohn+rv['neue_basis']+rv['deckel'])
        # Pflegekasse an RV. Der gemeinsame Sockel ist in B 2.5 enthalten.
        pf_rv = 4.8*wachstum*(pf['zeit']/ZEIT_2025)
        pf_sockel = pflege(mittel, j, 'referenz', REGELN['referenz'], Probe(), wachstum)
        pf_delta = pf_rv-4.8*wachstum*pf_sockel['zeit']/ZEIT_2025
        pf['pv_ausgaben'] += pf_rv-4.8*wachstum*(1+t.pflege_lohn)**(j-2025)*pf['ambulant']/5.161367
        beitraege = beitrag_basis*r['satz']+pf_delta-rv['ag_auszahlung']
        versorgung = r['renten']*alt*rv['niveau']/r['niveau']+sum(
            rv[k] for k in ('zugangskosten', 'neue_renten', 'deckelrente', 'mindest', 'pauschal'))
        ausgaben = (r['ausgaben']-r['renten']-r['kv']+versorgung*(1+r['kv']/r['renten']))
        zufluss = beitrag_basis*float(regel['fonds']) if t.fonds else 0.
        ertrag = kapital*t.rendite
        kapital += ertrag+zufluss
        # Referenz behält die publizierte Rücklagenänderung und Rundungsreste.
        rest = r['einnahmen']-r['beitraege']-r['zuschuss']-r['halt']-r['muetter']
        rv_bund = ausgaben+zufluss+r['reserve']-beitraege-rest
        rv_ref = r['zuschuss']+r['halt']+r['muetter']
        rv_satz = r['satz']+(rv_bund-rv_ref)/beitrag_basis

        # SPV, laufende Beitragseinnahmen aus Löhnen, Renten und übrigen Quellen.
        basis_lohn = 54.08*wachstum*auslastung*erwerb(ALTER[t.variante, j])/erwerb(ALTER[2, 2025])
        basis_rente = 12.53*versorgung/363.30335
        pv_kern = basis_lohn+.036*mehrlohn+basis_rente+5.84*wachstum
        pv_ein = pv_kern*(1+float(regel['mehrbasis'])*t.pflegebasis)
        steuer = t.steueranteil*pf['pv_ausgaben'] if name == 'bsw' else 0.
        pv_bund = max(steuer, pf['pv_ausgaben']-pv_ein, 0)
        pv_beitrag = min(pv_ein, pf['pv_ausgaben']-steuer) if steuer else pv_ein
        pv_reserve = pv_beitrag+pv_bund-pf['pv_ausgaben']
        pv_satz = .036*(pf['pv_ausgaben']-steuer)/pv_ein
        # BSW entlastet Beitragszahlende, sobald der Mindeststeueranteil bindet.
        fordere(abs(rv_bund+beitraege+rest-ausgaben-zufluss-r['reserve']) < 1e-8, 'RV')
        fordere(pv_reserve >= -1e-8 and pv_beitrag >= 0, 'Pflege')
        fordere(min(pop) >= 0 and zahlende > 0, 'Kohorte')
        aequivalent = r['aequivalent']+(beitraege-r['beitraege'])/r['satz']*1000/r['lohn']
        yield dict(aequivalent=aequivalent, partei=name, jahr=j, einwohner=sum(pop), ab67=sum(pop[67:]),
                   ab80=sum(pop[80:]), zahlende=zahlende, beitragsmonate_kumuliert=monate,
                   migration_jobs=mig_jobs, beitragsbasis=beitrag_basis, **rv, **pf,
                   pflege_an_rv=pf_rv, rv_beitraege=beitraege, rentenausgaben=versorgung,
                   rv_ausgaben=ausgaben, rv_ruecklage=r['reserve'], rv_rest=rest,
                   rv_zuschuss=r['zuschuss'], halt=r['halt'], muetter=r['muetter'],
                   rv_mehr=rv_bund-rv_ref, rv_bund=rv_bund,
                   rv_satz=100*r['satz'], rv_alternativ=rv_satz*100,
                   fonds_ein=zufluss, ertrag=ertrag, kapital=kapital,
                   pv_beitraege=pv_beitrag, pv_reserve=pv_reserve, pv_bund=pv_bund,
                   pv_alternativ=100*pv_satz, pv_effektiv=3.6*pv_beitrag/pv_ein,
                   dienstherr=rv['beamte']*1.1*r['lohn']/1000*r['satz']/2,
                   bund=rv_bund+pv_bund)


ZEIT_2025 = pflege(ALTER[2, 2025], 2025, 'referenz', REGELN['referenz'], Probe(), 1.)['zeit']
