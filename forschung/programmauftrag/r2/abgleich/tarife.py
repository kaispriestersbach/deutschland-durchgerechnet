"""Historische Referenzen und getrennte Studienlesarten. Alle Geldflüsse in Cent."""
from functools import lru_cache

from ...r1.konten import anteil, cent, fordere
from ..modell import PARTEIEN

ZEW, IFO, PROGRAMM = "ZEW", "ifo", "Programm"


def referenz(euro, quelle):
    """§ 32a Grundtarif. Koeffizienten mit zwei Nachkommastellen als ganze Zahlen."""
    if quelle == ZEW:
        a, b, c = 11604, 17005, 66760
        u, v, t, s, r = 92298, 18119, 102538, 1060213, 1893688
    else:
        fordere(quelle in (IFO, PROGRAMM), "Unbekannte Referenz")
        a, b, c = 12096, 17443, 68480
        u, v, t, s, r = 93230, 17664, 101513, 1091192, 1924667
    if euro <= a:
        return 0
    if euro <= b:
        y = euro-a
        return (u*y+140000*10000)*y//10**10
    if euro <= c:
        z = euro-b
        return ((v*z+239700*10000)*z+t*10**8)//10**10
    if euro <= 277825:
        return (42*euro-s)//100
    return (45*euro-r)//100


@lru_cache(None)
def ecken(p, quelle):
    """Grenzsätze in Basispunkten. Nach den linearen Zonen folgen Sprungstellen."""
    fordere(quelle in (ZEW, IFO, PROGRAMM) and p in PARTEIEN, "Unbekannter Tarif")
    alt = quelle == ZEW
    b = 17005 if alt else 17443
    spitze = ((295328 if alt and p in ("union", "fdp") else 277825, 4500),)
    if p == "spd":
        return ((13230 if alt else 13542, 1400), (b+1446, 2397),
                (77021 if alt else 77200, 4500)), ((210000, 4700),)
    if p == "union":
        return ((11704 if alt else 12096, 1400), (b if alt else 17444, 2100 if alt else 2000),
                (80000, 4200)), spitze
    if p == "gruene":
        return ((12500 if alt else 13306, 1400), (b, 2397), (73500, 4650)), (
            (100000, 4800), (250000, 5000))
    if p == "fdp":
        return ((12604 if alt else 13096, 1400), (96600, 4200)), spitze
    if p == "afd":
        d = 100 if quelle == IFO else 0
        return ((15000, 1400-d), (b if alt else 20347, 2397-d),
                (66760 if alt else 71384, 4200-d)), ((277825, 4500-d),)
    if p == "bsw":
        if alt:
            return ((16600, 1400), (b, 2397), (56630, 4200)), spitze
        return ((18204, 1400), (82176, 4200)), spitze
    return ((16800, 1400), (85000 if quelle == PROGRAMM else 70000, 5300)), (
        (260533 if alt else 250000, 6000), (1000000, 7500))


def tarif(x, p, quelle, gerade=False):
    """Integral der Grenzsätze. Einmal pro Tarifeinheit auf volle Euro abrunden."""
    x = max(0, x//100)
    if not p:
        return 100*referenz(x, quelle)
    zonen, stufen = ecken(p, quelle)
    if p == "linke" and not gerade:
        # Gleiche Breite der ersten Progressionszone wie in der jeweiligen Referenz.
        zweite = 16800+(5401 if quelle == ZEW else 5347)
        zonen = (zonen[0], (zweite, 2397), zonen[1])
    return zonentarif(x, zonen, stufen)


def zonentarif(x, zonen, stufen):
    """Eingang in vollen Euro, Eckwerte in Euro und Basispunkten, Ergebnis in Cent."""
    a, s = zonen[0]
    if x <= a:
        return 0
    doppelt = 0
    for b, t in zonen[1:]:
        u = min(x, b)-a
        doppelt += 2*s*u+(t-s)*u*u//(b-a)
        if x <= b:
            return 100*(doppelt//20000)
        a, s = b, t
    for b, t in stufen:
        doppelt += 2*s*(min(b, x)-a)
        if x <= b:
            return 100*(doppelt//20000)
        a, s = b, t
    return 100*((doppelt+2*s*(x-a))//20000)


def sozial(lohn, k, p, quelle):
    """Ein Lohn, West, außerhalb Sachsens. Rückgabe Beitrag und Vorsorgeabzug."""
    alt = quelle == ZEW
    rv, kv = (9060000, 6210000) if alt else (9660000, 6615000)
    gesundheit = 815 if alt else 855
    pflege = (170 if alt else 180)+(60 if not k else -25*min(4, k-1))
    frei = 0
    if not alt and p == "bsw":
        frei, rv, kv, gesundheit = 12*55600, rv*13//10, kv*13//10, 730
    if not alt and p == "linke":
        rv, kv, gesundheit = 2*rv, lohn, 635
    r, g = (max(0, min(lohn, grenze)-frei) for grenze in (rv, kv))
    def beitrag(wert):
        if not alt and p in ("fdp", "union"):
            return cent(wert*4000, 4190*10000)
        return cent(wert, 10000)
    return (beitrag(r*1060+g*(gesundheit+pflege)),
            beitrag(r*930+g*(gesundheit-30+pflege)))


def familie(n, k, p, quelle):
    alt = quelle == ZEW
    kg, frei = (25000, 9312) if alt else (25500, 9600)
    allein, kredit = 4260, 0
    if p == "union":
        kg, frei, allein = (26000, 11000, 4500) if alt else (28815, 10848, 5000)
    if p == "afd":
        frei = 0 if quelle == PROGRAMM else 12000
    if p == "linke":
        kg = 37900 if alt else 35000
    if p == "bsw" and quelle == IFO:
        kg = 37900
    if p == "bsw" and quelle == PROGRAMM:
        frei = 0
    if n == 1 and k:
        allein += 240*(k-1)
        if not alt and p in ("linke", "spd", "gruene"):
            allein = 0
            kredit = 202800 if p == "linke" else 202200
    else:
        allein = 0
    return kg*k, 100*frei*k, 100*allein, kredit


def konto(lohn, kapital, n, k, p, quelle, gerade=False, beitraege_fest=False, *, halb=False, zweit=0):
    alt = quelle == ZEW
    kg, frei, abzug, kredit = familie(n, k, p, quelle)
    # Geldzufluss ungeteilt. Steuerliche Hinzurechnung folgt dem Freibetragsanteil.
    fordere(not halb or n == 1 and k > 0, "Halber Kinderfreibetrag nur bei getrennten Eltern")
    if halb:
        frei //= 2
    fordere(zweit == 0 or n == 2 and 0 < zweit < lohn and quelle == PROGRAMM, "Zweiter Jahreslohn")
    loehne = (lohn-zweit, zweit) if zweit else (lohn,)
    sozialposten = [sozial(x, k, "" if beitraege_fest else p, quelle) for x in loehne]
    beitrag = sum(b for b, v in sozialposten)
    klima = 0
    if alt and p in ("spd", "fdp", "gruene"):
        klima = 13600*(n+k)
    if p == "linke" and quelle != IFO:
        klima = 32000*(n+k)
    pausch = 1500 if p == "gruene" else 2000 if alt and p == "afd" else 1230
    arbeit = [max(0, x-100*pausch)-v for x, (_, v) in zip(loehne, sozialposten)]
    basis = sum(arbeit)-3600*n-abzug
    if quelle == PROGRAMM:
        basis += klima
    faktor = n+(k if p == "afd" else 0)
    if n == 2 and p == "linke" and not alt:
        faktor, basis = 1, basis-1680000
    sparer = {"afd": 2400 if alt else 6672, "fdp": 2000 if alt else 1500}.get(p, 1000)
    ertrag = max(0, kapital-100*n*sparer)

    if zweit and p == "linke":
        # Einzelbesteuerung mit Übertrag nur des ungenutzten Grundfreibetrags.
        # Kapital, Klimageld und Kinderfreibeträge je zur Hälfte. Gemeinsame Günstigerprüfung.
        zusatz = klima+ertrag
        def einzeln(freibetrag):
            rest = zusatz-freibetrag
            a, b = sorted((max(0, x-3600+y) for x, y in
                           zip(arbeit, (rest-rest//2, rest//2))))
            return (tarif(a, p, quelle, gerade),
                    tarif(max(0, b-max(0, 1680000-a)), p, quelle, gerade))
        kinder = einzeln(frei)
        est = min(sum(einzeln(0)), sum(kinder)+12*kg)
        soli = sum(min(55*t, 119*max(0, t-1995000))//1000 for t in kinder)
        return dict(Tarif=-est, Kapitalsteuer=0, Soli=-soli, Gutschrift=0,
                    Beiträge=-beitrag, Kindergeld=12*kg, Klimageld=klima)

    def weg(progressiv):
        x = basis+(ertrag if progressiv else 0)
        t = faktor*tarif(x//faktor, p, quelle, gerade)
        kinder = faktor*tarif((x-frei)//faktor, p, quelle, gerade)
        est = min(t, kinder+(6 if halb else 12)*kg)
        kap = 0 if progressiv else anteil(ertrag, 2500)
        g = min(est, kredit)
        soli = 0
        if p not in ("union", "fdp", "afd", "gruene"):
            grenze = 21189 if p == "spd" else 18130 if alt else 19950
            schuld = max(0, kinder-g)
            soli = min(55*schuld, 119*max(0, schuld-100*grenze*faktor))//1000+55*kap//1000
        return dict(Tarif=-est, Kapitalsteuer=-kap, Soli=-soli, Gutschrift=g)
    steuer = weg(True)
    if ertrag and p not in ("spd", "bsw", "linke") and not (alt and p == "gruene"):
        steuer = max((weg(False), steuer), key=lambda z: sum(z.values()))
    return dict(**steuer, Beiträge=-beitrag, Kindergeld=12*kg, Klimageld=klima)
