"""Leistungsbedarf nach Alter, Pflegegrad und Setting, getrennt von der Finanzierung."""
from .basis import ALTER, lesen

GRUPPEN = lesen('pflege')
GRENZEN = [int(g['ab']) for g in GRUPPEN]+[101]
STUNDEN = (3, 10, 18, 30, 45)


def bedarf(pop, risiko=1.):
    mengen = {k: 0. for k in GRUPPEN[0] if k != 'ab'}
    for g, a, b in zip(GRUPPEN, GRENZEN, GRENZEN[1:]):
        faktor = sum(pop[a:b])/sum(ALTER[2, 2025][a:b])*risiko
        # Eine Pflegequote kann in keiner Altersgruppe über eins liegen.
        faktor = min(faktor, sum(pop[a:b])*1e6/sum(int(g[k]) for k in mengen))
        for k in mengen:
            mengen[k] += int(g[k])*faktor/1e6
    return mengen


def summen(m):
    return tuple(sum(m[s+str(g)] for g in range(1, 6)) for s in 'ahe')


def pflege(pop, j, name, regel, t, wachstum):
    n = j-2025
    risiko = t.risiko**(n/20)
    if name == 'union' and t.praevention:
        risiko *= 1-.05*min(1, n/10)
    m = bedarf(pop, risiko)
    a, h, e = summen(m)
    privat = a*.354055/5.161367+h*.060120/.710674+e*.001116/.139226
    grad = {f'grad{i}': sum(m[k+str(i)] for k in 'ahe') for i in range(1, 6)}
    # Bedarf an Plätzen, rechnerische Lücke, keine fiktive Ausgabenkürzung.
    soll = h*.770794/.710674
    plaetze = .770794*(1+t.platzwachstum)**n
    luecke = max(0., soll-plaetze)
    intensiv = sum(m['a'+str(i)]*stunden for i, stunden in enumerate(STUNDEN, 1))
    zeit = intensiv*52
    entlastung = float(regel['hilfe']) if t.entlastung else 0
    frei = zeit*entlastung
    arbeit = frei*.25/1550
    lohn = wachstum*(1+t.pflege_lohn)**n
    # EEE nach den vorhandenen Leistungszuschlägen, vor der Programmänderung.
    anteile = [(1583, .35), (1303, .20), (931, .15), (466, .30)]
    deckel = {'normal': float('inf'), 'voll': 0, 'deckel': 1000}[regel['heim']]
    eigen = sum(w*x*lohn for x, w in anteile)
    rest = sum(w*min(x*lohn, deckel) for x, w in anteile)
    uebernahme = (eigen-rest)*h*.012
    ambulant = 0
    if regel['heim'] == 'voll':
        ambulant = a*.30*250*.012*lohn
    # Aufwand je Versorgungsform. 4,80 für soziale Sicherung bleiben darin enthalten.
    kasse = (a/5.161367*46.5+h/.710674*23.92+e/.139226*3.4)*lohn
    geld = {'bsw': 21.01*.25*a/5.161367, 'linke': a*.5*300*.012,
            'spd': a*.05*1000*.012}.get(name, 0.)*lohn
    hilfe = frei*32/1000*lohn
    return dict(**grad, ambulant=a, stationaer=h, eingliederung=e, privat=privat,
                bedarf=a+h+e+privat, heimbedarf=soll, plaetze=plaetze, fehlend=luecke,
                zeit=zeit-frei, ersatzstunden=frei, arbeit_frei=arbeit,
                pflege_fachkraefte=frei/1550, eigenanteil=rest, heimkosten=rest+1525*lohn,
                uebernahme=uebernahme, ambulant_extra=ambulant, pflegegeld=geld,
                ersatzpflege=hilfe, pv_ausgaben=kasse+uebernahme+ambulant+geld+hilfe)
