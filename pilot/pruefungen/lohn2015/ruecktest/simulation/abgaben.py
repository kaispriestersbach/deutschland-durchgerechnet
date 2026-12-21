"""Historische Standardfälle. Laufender Monatslohn in Cent, West ohne Sachsen."""
from typing import NamedTuple


def pruefe(jahr, *werte):
    if (type(jahr) is not int or jahr not in (2015, 2016)
            or any(type(x) is not int or x < 0 for x in werte)):
        raise ValueError("Jahr 2015/16 und nichtnegative ganze Einheiten erforderlich")


def rund(x, teiler):
    return (2*x + teiler)//(2*teiler)


# § 32a EStG. Die erste Zeile gilt nur beim ursprünglichen Lohnsteuerabzug.
# Grenzen in Euro, Koeffizienten mit zwei Nachkommastellen als ganze Hundertstel.
TARIF = {
    "alt": (8354, 13469, 52881, 250730, 97458, 22874, 97100, 823900, 1576100),
    2015: (8472, 13469, 52881, 250730, 99760, 22874, 94868, 826129, 1578319),
    2016: (8652, 13669, 53665, 254446, 99362, 22540, 95248, 839414, 1602752),
}


def _tarif(fassung, x):
    g, m, o, s, a, b, c, d, e = TARIF[fassung]
    if x <= g:
        return 0
    if x <= m:
        y = x-g
        return (a*y*y + 1400*y*10**6)//10**10
    if x <= o:
        z = x-m
        return (b*z*z + 2397*z*10**6 + c*10**8)//10**10
    return (42*x-d)//100 if x <= s else (45*x-e)//100


def einkommensteuer(jahr, zve_cent, *, splitting=False):
    """Tarifsteuer in Cent aus bereits ermitteltem zvE, vor weiteren Ermäßigungen."""
    pruefe(jahr, zve_cent)
    if type(splitting) is not bool:
        raise ValueError("Veranlagung unklar")
    faktor = 2 if splitting else 1
    return 100*faktor*_tarif(jahr, zve_cent//(100*faktor))


# § 39b, PAP MPARA. West, gesetzlich versichert, kassenindividueller Zusatz
# als Szenario in Basispunkten, standardmäßig damaliger Durchschnitt.
KV_ZUSATZ = {2015: 90, 2016: 110}
GRENZEN = {2015: (412500, 605000), 2016: (423750, 620000)}


def jahresabzug(jahr, brutto, klasse, kind, *, alt=False, zusatz=None):
    """Jahreslohnsteuer und SolZ in Cent nach PAP. Kein Faktor, ein Kind oder keins."""
    pruefe(jahr, brutto)
    if (type(klasse) is not int or klasse not in (1, 2, 4, 6)
            or type(kind) is not bool or (klasse == 2 and not kind)
            or type(alt) is not bool or (alt and jahr != 2015)):
        raise ValueError("Steuermerkmale außerhalb der Standardfälle")
    kvz = KV_ZUSATZ[jahr] if zusatz is None else zusatz
    pruefe(jahr, kvz)
    kv, rv = GRENZEN[jahr]
    # PAP UPEVP und MVSP. Centfelder abschneiden, erst die Summe auf Euro aufrunden.
    v1 = (min(brutto, rv*12)*(60 if jahr == 2015 else 64)//100)*935//10000
    v2 = min(190000, brutto*12//100)
    v3 = min(brutto, kv*12)*(7000 + kvz*10 + 1175 + (0 if kind else 250))//100000
    vorsorge = (v1 + max(v2, v3) + 99)//100
    if klasse == 6:
        if brutto > 540000:
            raise ValueError("Klasse VI nur für zweiten Kleinlohn bis 450 Euro monatlich")
        # PAP UP5-6. Selbst 1,25 × X bleibt unter dem Grundfreibetrag.
        # Damit greift die Mindeststeuer. Keine ANP, SAP, EFA oder Kinderfreibeträge.
        return 100*(max(0, brutto//100-vorsorge)*14//100), 0
    entlastung = (1308 if alt else 1908) if klasse == 2 else 0
    x = brutto//100 - 1000 - 36 - entlastung - vorsorge
    fassung = "alt" if alt else jahr
    steuer = _tarif(fassung, x)
    # Ein halber Freibetrag in I/II bzw. ZKF 1 in IV. Nur für den SolZ.
    kinderbetrag = (3504 if alt else 3576 if jahr == 2015 else 3624) if kind else 0
    basis = _tarif(fassung, x-kinderbetrag)
    soli = min(basis*55//10, max(0, basis-972)*20)
    return 100*steuer, soli


def lohnsteuer(jahr, monat, brutto, klasse, kind, *, zusatz=None):
    pruefe(jahr, monat, brutto)
    if not 1 <= monat <= 12:
        raise ValueError("Ungültiger Abrechnungsmonat")
    def pap(alt):
        return jahresabzug(jahr, brutto*12, klasse, kind, alt=alt, zusatz=zusatz)

    if jahr == 2015 and monat == 12:  # PAP MLST1215, vor der Monatsaufteilung
        return tuple(max(0, 12*n-11*a)//12 for n, a in zip(pap(False), pap(True)))
    return tuple(x//12 for x in pap(jahr == 2015))


class Beitraege(NamedTuple):
    kv: int
    pv: int
    rv: int
    av: int


def grundlage(jahr, lohn, *, teil=None):
    pruefe(jahr, lohn)
    if not 45000 < lohn <= 85000:
        raise ValueError("Kein regelmäßiges Gleitzonenentgelt")
    # Lineare Interpolation von F × 450 bis 850, vor Rundung in Cent.
    f = 7585 if jahr == 2015 else 7547
    basis = lohn*400000000 - (10000-f)*45000*(85000-lohn)
    if teil is None:
        return rund(basis, 400000000)
    if type(teil) is not int or not 0 < teil <= lohn:
        raise ValueError("Unzulässiges Teilentgelt")
    return rund(basis*teil, 400000000*lohn)


def sozial(jahr, lohn, kind, *, zusatz=None, befreit=False, hauptjob=False):
    """Ein regulärer Job oder gewerblicher Minijob. RV-Mindestbasis entfällt neben Hauptjob."""
    kvz = KV_ZUSATZ[jahr] if zusatz is None else zusatz
    pruefe(jahr, lohn, kvz)
    if any(type(x) is not bool for x in (kind, befreit, hauptjob)):
        raise ValueError("Versicherungsmerkmale unklar")
    if lohn <= 45000:
        basis = lohn if hauptjob else max(17500, lohn)
        rv = 0 if befreit or not lohn else rund(basis*187, 1000)-rund(lohn*15, 100)
        return Beitraege(0, 0, rv, 0)
    if befreit or hauptjob:
        raise ValueError("Minijobmerkmal bei versicherungspflichtigem Job")
    return pflicht(jahr, lohn, lohn, kind, kvz)


def pflicht(jahr, lohn, gesamt, kind, kvz):
    """Aufteilung nach DRV, Beispiel 16. Mehrere Kleinlöhne zusammen bis 900 Euro."""
    pruefe(jahr, lohn, gesamt, kvz)
    if not (0 < lohn <= gesamt and 45000 < gesamt and
            (gesamt == lohn or gesamt <= 90000)):
        raise ValueError("Unklarer versicherungspflichtiger Anteil")
    kv, rv = GRENZEN[jahr]
    basis = grundlage(jahr, gesamt, teil=lohn) if gesamt <= 85000 else lohn
    def anteil(satz, grenze):
        # Anteil je Zweig erst runden und verdoppeln, dann den AG-Anteil abziehen.
        return 2*rund(min(basis, grenze)*satz, 100000)-rund(min(lohn, grenze)*satz, 100000)
    return Beitraege(anteil(7300, kv)+rund(min(basis, kv)*kvz, 10000),
                     anteil(1175, kv)+(0 if kind else rund(min(basis, kv)*25, 10000)),
                     anteil(9350, rv), anteil(1500, rv))
