"""Alternative zum Bürgergeld bei konstantem Monatseinkommen und vorgegebener Mietstufe."""
from ...r1.konten import anteil, cent, fordere
from .tarife import ZEW
from .transfers import anrechenbar, anspruch, bedarf, kindersatz


def wohngeld(personen, kalt, einkommen, quelle, p="", deckeln=True, stufe=3):
    """Eingaben pro Monat in Cent. M und Y mit Nachkommastellen rechnen."""
    fordere(1 <= personen <= 5, "Haushaltsgröße")
    fordere(type(stufe) is int and 1 <= stufe <= 7, "Mietstufe für Jahr fehlt")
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
        grenze = ((361, 408, 456, 511, 562, 615, 677),
                  (437, 493, 551, 619, 680, 745, 820),
                  (521, 587, 657, 737, 809, 887, 975),
                  (608, 686, 766, 858, 946, 1035, 1139),
                  (694, 782, 875, 982, 1080, 1183, 1302))[i][stufe-1]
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


def sechs_monate(werte):
    """Sechs Zuflussmonate vor Bewilligungsbeginn, jeweils in Cent. Nullmonate mitzählen."""
    fordere(len(werte) == 6 and all(type(x) is int and x >= 0 for x in werte), "Monatsreihe")
    return cent(sum(werte), 6)


def eltern_minderung(arbeit, sonst, eltern):
    """Überhang zuerst aus Erwerbseinkommen, Rest voll anrechnen."""
    ueber = max(0, arbeit+sonst-eltern)
    return anteil(min(arbeit, ueber), 4500)+max(0, ueber-arbeit)


def vermoegensabzug(betrag, ueberhang, monat):
    """Bei Ablehnung kein automatischer Bewilligungszeitraum. Neuantrag separat prüfen."""
    fordere(type(monat) is int and 1 <= monat <= 6 and min(betrag, ueberhang) >= 0, "Bewilligungsmonat")
    if ueberhang >= betrag:
        return 0
    return betrag-ueberhang if monat == 1 else betrag


def zuschlag(h, brutto, arbeit, sonst, maximum, kindeseinkommen=(), *,
             kindvermoegen=None, monat=1):
    """Brutto bezeichnet alle für das Mindesteinkommen relevanten Einnahmen vor Abzügen."""
    k = len(h.alter)
    fordere(not kindeseinkommen or len(kindeseinkommen) == k and min(kindeseinkommen) >= 0,
            "Kindeseinkommen je Kind erforderlich")
    if kindvermoegen is not None:
        fordere(k == 1 and 0 <= kindvermoegen <= h.geld, "Nur eindeutig zugeordnetes Einzelkind")
    if not k or brutto < (60000 if h.n == 1 else 90000):
        return 0
    wohnanteil = ((77, 63, 53) if h.n == 1 else (83, 71, 62))[k-1]
    kinder = sum(map(kindersatz, h.alter))
    eltern = bedarf(h)-kinder-h.wohnen+anteil(h.wohnen, 100*wohnanteil)
    minderung = eltern_minderung(arbeit, sonst, eltern)
    # Altersgestaffelte Höchstbeträge vor der Minderung je Kind anwenden.
    maxima = maximum if isinstance(maximum, tuple) else (maximum,)*k
    fordere(len(maxima) == k and min(maxima) >= 0, "Höchstbeträge je Kind")
    betrag = sum(max(0, grenze-anteil(x, 4500))
                 for grenze, x in zip(maxima, kindeseinkommen or (0,)*k))
    if kindvermoegen is None:
        return max(0, cent(betrag-minderung, 100)*100)
    # Freie Beträge der anderen Seite übertragen. Kind vor, Eltern nach Einkommensminderung.
    rest_kind = kindvermoegen-1500000
    rest_eltern = h.geld-kindvermoegen-4000000-1500000*(h.n-1)
    betrag = vermoegensabzug(betrag, max(0, rest_kind+min(0, rest_eltern)), monat)
    betrag = vermoegensabzug(max(0, betrag-minderung), max(0, rest_eltern+min(0, rest_kind)), monat)
    return cent(betrag, 100)*100


def wg_lohn(lohn, wk, steuer, kv_pv=True, rv=True):
    """Jahreslohn und Werbungskosten in Cent, drei getrennte Abzüge nach § 16 WoGG."""
    abgaben = (steuer, kv_pv, rv)
    fordere(min(lohn, wk) >= 0 and all(type(x) is bool for x in abgaben), "Abzugsmerkmale")
    return anteil(max(0, lohn-wk), 10000-1000*sum(abgaben))


def kiz_zugang(luecke, wg, kiz, *, abzug=None, sgb_bezug_oder_antrag=None):
    """§ 6a Abs. 1 Nr. 3 und Abs. 1a BKGG. Monatscent, alle übrigen Kriterien vorausgesetzt.

    luecke ist der ungedeckte Bedarf vor WG und KiZ, nicht die tatsächliche BG-Zahlung.
    abzug umfasst nur Erwerbsabsetzbeträge der Eltern nach § 11b Abs. 2 bis 3 SGB II.
    """
    fordere(min(luecke, wg, kiz) >= 0 and (abzug is None or abzug >= 0)
            and (sgb_bezug_oder_antrag is None or type(sgb_bezug_oder_antrag) is bool),
            "Ungültige Angaben zum Zugang")
    rest = luecke-wg-kiz
    if not kiz or rest > 10000:
        return "nein"
    if rest <= 0:
        return "regulär"
    if sgb_bezug_oder_antrag or (abzug is not None and abzug < 10000):
        return "nein"
    if abzug is None or sgb_bezug_oder_antrag is None:
        return "offen"
    return "erweitert"


def optionen(h, lohn, kapital, konto, p, quelle, kalt, *, kindeseinkommen=(),
             abgesenkt=False, normaltarif=False, nettolohn=None, stufe=3, wg_abgaben=None,
             kindvermoegen=None, monat=1, kiz_monate=None, zweit=0):
    """Rechnerische Alternativen vor Vorrangprüfung. Alle Beträge monatlich."""
    k = len(h.alter)
    fordere(not kindeseinkommen or len(kindeseinkommen) == k and min(kindeseinkommen) >= 0,
            "Kindeseinkommen je Kind erforderlich")
    bg = anspruch(h, lohn, kapital, konto, p, quelle, kindeseinkommen=sum(kindeseinkommen),
                  abgesenkt=abgesenkt, normaltarif=normaltarif, nettolohn=nettolohn, zweit=zweit)
    if p == "fdp" and quelle != ZEW:
        return bg, 0, 0
    wk = 1500 if p == "gruene" else 2000 if quelle == ZEW and p == "afd" else 1230
    if wg_abgaben is None:
        wg_abgaben = (konto["Tarif"]+konto["Gutschrift"] < 0, True, True)
    fordere(len(wg_abgaben) == 3, "Steuer, KV/PV und RV getrennt angeben")
    loehne = (lohn-zweit, zweit) if zweit else (lohn,)
    einkommen = sum(wg_lohn(x, 100*wk, *wg_abgaben) for x in loehne)
    y = cent(einkommen+kapital, 12)+h.rest+sum(kindeseinkommen)-(11000 if h.n == 1 and k else 0)
    wg = 0 if p == "fdp" else wohngeld(h.n+k, kalt, y, quelle, p, stufe=stufe)
    # Änderungen der Bürgergeld-Freibeträge nicht ungeprüft auf den KiZ übertragen.
    arbeit, sonst, _ = anrechenbar(h, lohn, kapital, konto, "", quelle, nettolohn=nettolohn, zweit=zweit)
    maximum = 29200 if quelle == ZEW else 37900 if p == "linke" else 29700
    brutto = cent(lohn, 12)
    if kiz_monate is not None:
        # Drei vollständige Reihen der Eltern, getrennt von laufendem Einkommen für BG und WG.
        fordere(len(kiz_monate) == 3, "Mindesteinkommen, bereinigte Arbeit und Sonstiges")
        brutto, arbeit, sonst = map(sechs_monate, kiz_monate)
    kiz = zuschlag(h, brutto, arbeit, sonst, maximum, kindeseinkommen,
                   kindvermoegen=kindvermoegen, monat=monat)
    if kindvermoegen is None and h.geld > 4000000+1500000*(h.n+k-1):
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
