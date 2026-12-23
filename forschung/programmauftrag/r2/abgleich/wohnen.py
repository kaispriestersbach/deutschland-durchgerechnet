"""Alternative zum Bürgergeld bei konstantem Monatseinkommen und vorgegebener Mietstufe."""
from ...r1.konten import anteil, cent, fordere
from .tarife import ZEW
from .transfers import anrechenbar, anspruch, bedarf, kindersatz


def wohngeld(personen, kalt, einkommen, quelle, p="", deckeln=True, stufe=3):
    """Eingaben pro Monat in Cent. M und Y mit Nachkommastellen rechnen."""
    fordere(1 <= personen <= 5, "Haushaltsgröße")
    fordere(1 <= stufe <= 7 and (quelle == ZEW or stufe == 3), "Mietstufe für Jahr fehlt")
    i = personen-1
    if quelle == ZEW:
        b = (4991, 3716, 3035, 2251, 1985)[i]
        c = (462, 345, 278, 200, 195)[i]
        grenze = ((347, 392, 438, 491, 540, 591, 651),
                  (420, 474, 530, 595, 654, 716, 788),
                  (501, 564, 631, 708, 778, 853, 937),
                  (584, 659, 736, 825, 909, 995, 1095),
                  (667, 752, 841, 944, 1038, 1137, 1251))[i][stufe-1]
        minimum = (350, 600, 800, 1000, 1200)[i]
    else:
        b = (4797, 3571, 2917, 2163, 1907)[i]
        c = (408, 304, 245, 176, 172)[i]
        grenze = (456, 551, 657, 766, 875)[i]
        minimum = (396, 679, 906, 1132, 1358)[i]
    klima = (1920, 2480, 2960, 3440, 3920)[i]
    if p == "gruene" and quelle != ZEW:
        klima = anteil(klima, 11000)
    m = min(kalt, grenze*100+klima) if deckeln else kalt
    m += (11040, 14260, 17020, 19780, 22540)[i]
    y = max(100*minimum, einkommen)
    # a + b*M + c*Y in Milliardsteln. Nur den Endbetrag auf Euro runden.
    z = (4-i)*10**7+b*m+c*y
    euro = cent(115*(m*10**9-z*y), 10**13)
    return 100*euro if euro >= 10 else 0


def zuschlag(h, brutto, arbeit, sonst, maximum, kindeseinkommen=()):
    """Erst jedes Kind, dann den verbleibenden Anspruch gegen Elterneinkommen prüfen."""
    k = len(h.alter)
    fordere(not kindeseinkommen or len(kindeseinkommen) == k and min(kindeseinkommen) >= 0,
            "Kindeseinkommen je Kind erforderlich")
    if not k or brutto < (60000 if h.n == 1 else 90000):
        return 0
    wohnanteil = ((77, 63, 53) if h.n == 1 else (83, 71, 62))[k-1]
    kinder = sum(map(kindersatz, h.alter))
    eltern = bedarf(h)-kinder-h.wohnen+anteil(h.wohnen, 100*wohnanteil)
    ueber = max(0, arbeit+sonst-eltern)
    minderung = anteil(min(arbeit, ueber), 4500)+max(0, ueber-arbeit)
    betrag = sum(max(0, maximum-anteil(x, 4500)) for x in kindeseinkommen or (0,)*k)
    return max(0, cent(betrag-minderung, 100)*100)


def optionen(h, lohn, kapital, konto, p, quelle, kalt, *, kindeseinkommen=(),
             abgesenkt=False, normaltarif=False, nettolohn=None, stufe=3):
    """Rechnerische Alternativen vor Vorrangprüfung. Alle Beträge monatlich."""
    k = len(h.alter)
    fordere(not kindeseinkommen or len(kindeseinkommen) == k and min(kindeseinkommen) >= 0,
            "Kindeseinkommen je Kind erforderlich")
    bg = anspruch(h, lohn, kapital, konto, p, quelle, kindeseinkommen=sum(kindeseinkommen),
                  abgesenkt=abgesenkt, normaltarif=normaltarif, nettolohn=nettolohn)
    if p == "fdp" and quelle != ZEW:
        return bg, 0, 0
    wk = 1500 if p == "gruene" else 2000 if quelle == ZEW and p == "afd" else 1230
    einkommen = anteil(max(0, lohn-100*wk), 7000 if konto["Tarif"]+konto["Gutschrift"] < 0 else 8000)
    y = cent(einkommen+kapital, 12)+h.rest+sum(kindeseinkommen)-(11000 if h.n == 1 and k else 0)
    wg = 0 if p == "fdp" else wohngeld(h.n+k, kalt, y, quelle, p, stufe=stufe)
    # Änderungen der Bürgergeld-Freibeträge nicht ungeprüft auf den KiZ übertragen.
    arbeit, sonst, _ = anrechenbar(h, lohn, kapital, konto, "", quelle, nettolohn=nettolohn)
    maximum = 29200 if quelle == ZEW else 37900 if p == "linke" else 29700
    kiz = zuschlag(h, cent(lohn, 12), arbeit, sonst, maximum, kindeseinkommen)
    if h.geld > 4000000+1500000*(h.n+k-1):
        kiz = 0
    if h.geld > 6000000+3000000*(h.n+k-1):
        wg = 0
    return bg, wg, kiz


def auswahl(bg, wg, kiz):
    if wg+kiz >= bg:
        return 0, wg, kiz
    return bg, 0, 0


def vorrang(h, lohn, kapital, konto, p, quelle, kalt, **varianten):
    """Tupel aus Bürgergeld, Wohngeld und KiZ. Keine gleichzeitige Zahlung beider Wege."""
    return auswahl(*optionen(h, lohn, kapital, konto, p, quelle, kalt, **varianten))
