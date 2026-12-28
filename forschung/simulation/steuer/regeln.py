"""Direkte Jahresrechnung 2025 in Cent. Keine Reformergebnisse als Eingabe."""
from dataclasses import dataclass
from functools import lru_cache
from itertools import product

from ...programmauftrag.r1.konten import anteil, cent, fordere
from ...programmauftrag.r2.abgleich.tarife import (IFO, PROGRAMM, PARTEIEN, familie, tarif)
from ...programmauftrag.r2.abgleich.transfers import Haushalt, bedarf, frei, kindersatz
from ...programmauftrag.r2.abgleich.wohnen import auswahl, eltern_minderung, kiz_zugang, wohngeld, zuschlag


@dataclass(frozen=True)
class Person:
    lohn: int = 0
    gewinn: int = 0
    rente: int = 0
    kapital: int = 0
    ausbildung: bool = False

    def __post_init__(self):
        fordere(min(self.lohn, self.gewinn, self.rente, self.kapital) >= 0
                and not (self.gewinn and (self.lohn or self.rente)), "Erwerbsform")

    @property
    def brutto(self):
        return self.lohn+self.gewinn+self.rente+self.kapital


@dataclass(frozen=True)
class Fall:
    erw: tuple
    alter: tuple = ()
    ehe: bool = False
    warm: int = 55000             # monatlich
    geld: int = 0                 # liquider Bestand
    betreuung: int = 0            # jährlich je Kind unter 14
    vorschuss: bool = False
    sonst: int = 0                # anrechenbare, steuerfreie Einkommen
    wohnung: bool = True          # eigene beitragspflichtige Wohnung
    karenz: bool = True
    stufe: int = 3
    volljaehrig: int = 0         # weiterer Kindergeldanspruch, eigene Einkommenseinheit

    def __post_init__(self):
        fordere(len(self.erw) in (1, 2) and (len(self.erw) == 2 or not self.ehe)
                and 1 <= self.stufe <= 7 and self.volljaehrig in (0, 1) and len(self.alter) <= 4 and all(0 <= j < 18 for j in self.alter)
                and min(self.warm, self.geld, self.betreuung, self.sonst) >= 0, "Familie")

    @property
    def brutto(self):
        return sum(a.brutto for a in self.erw)+self.sonst

    @property
    def typ(self):
        n = len(self.erw)
        if not self.alter:
            return "Single" if n == 1 else "Paar"
        return ("Eineltern" if n == 1 else "Familie")+("12" if len(self.alter) < 3 else "3")

    @property
    def skala(self):
        return 1+.5*(len(self.erw)-1)+sum(.3 if j < 14 else .5 for j in self.alter)


# Reformteile können einzeln auf Referenz zurückgestellt werden.
BLOECKE = ("tarif", "familie", "kapital", "soli", "sv", "mini", "rente", "hilfe", "funk")


@dataclass(frozen=True)
class Paket:
    partei: str = ""
    leseart: str = IFO
    aktiv: tuple = BLOECKE
    gerade: bool = False
    rentenquote: int = 7500
    zugang: str = "normal"
    programmteile: tuple = BLOECKE
    vorschuss_volljaehrig: bool = False
    kapital_sv_frei: int = -1  # -1 lässt die zusätzliche Beitragsbasis aus
    neue_ehen: bool = False
    mini_uebergang: bool = False
    kapital_tarif: bool = False  # Zusatzlauf zur Angleichung von Arbeit und Kapital
    kern: bool = False  # in gemischten Blöcken nur Teile, deren Höhe das Programm festlegt

    def __post_init__(self):
        fordere((not self.partei or self.partei in PARTEIEN) and self.leseart in (IFO, PROGRAMM)
                and set(self.aktiv) <= set(BLOECKE) and set(self.programmteile) <= set(BLOECKE)
                and self.zugang in ("normal", "ohne", "getrennt")
                and 0 <= self.rentenquote <= 10000 and self.kapital_sv_frei >= -1
                and (self.kapital_sv_frei == -1 or self.partei == "gruene")
                and (not self.kapital_tarif or self.partei == "gruene" and "kapital" in self.aktiv)
                and (not self.neue_ehen or self.partei == "gruene")
                and (not self.mini_uebergang or self.partei == "spd"), "Paket")

    def mini_regel(self):
        # Endzustand der Umwandlung mit denselben Ausnahmen wie bei den Grünen.
        return "gruene" if self.p("mini") == "spd" and self.mini_uebergang else self.p("mini")

    def quelle(self, block):
        return self.leseart if block in self.programmteile else IFO

    def p(self, block):
        return self.partei if block in self.aktiv else ""

    def kinderwerte(self, n, k):
        kg, frei_k, _, _ = familie(n, k, self.p("familie"), self.quelle("familie"))
        return kg, frei_k, (6 if n == 1 else 12)*kg

    def rentenabzug(self, a, rente, lohn):
        if self.p("rente") == "bsw" and not (a.lohn or a.kapital):
            return min(rente, 2400000)
        return 1200000 if self.p("rente") == "afd" else 0

    def steuer(self, x):
        return tarif(x, self.p("tarif"), self.quelle("tarif"), self.gerade)

    def hoechstbetraege(self, alter):
        return (37900 if self.p("hilfe") == "linke" else 29700,)*len(alter)

    def gutschrift(self, kredit, steuer):
        return min(steuer, kredit)

    def mindestunterhalt(self, satz, kindergeld):
        return cent(satz*kindergeld, 25500)

    def uv_anrechnung(self, kg):
        # Die Linke nennt keinen Anteil. Die Hälfte ist bei ihr eine Annahme.
        halb = ("gruene",) if self.kern else ("gruene", "linke")
        return cent(kg, 2) if self.p("familie") in halb else kg

    def parallel(self, f):
        return self.p("hilfe") == "afd" and self.quelle("hilfe") == IFO

    def beitraege(self, a, k):
        return sozial(a, k, self.p("sv"), self.mini_regel(), self.kapital_sv_frei)


@lru_cache(120000)
def sozial(a, k, sv, mini, kapital_sv_frei=-1, *, rente_frei=False, linke_kv=None,
           ziel=True, kern=False):
    """AN, Vorsorge, AG (ohne interne Transfers RV an KV), pauschalierter Minilohn."""
    rv, kv, gesund, frei_sv = 9660000, 6615000, 855, 0
    if sv == "bsw":
        # Ohne Zusatzbeitrag. Freibetrag und höhere Grenzen sind Annahmen.
        gesund = 730
        if not kern:
            rv, kv, frei_sv = 12558000, 8599500, 667200
    if sv == "linke":
        rv, kv, gesund = 19320000, a.brutto, 635
    ag_gesund = 695 if sv == "linke" else gesund
    selbst_gesund = 2*gesund
    if linke_kv is not None:
        # Ab Lauf 5 bei Selbständigen beide Anteile ansetzen. Historische
        # Läufe bleiben mit ihrem doppelten Versichertenanteil reproduzierbar.
        fordere(sv == "linke" and 0 < linke_kv < 1330, "Aufteilung der Krankenversicherung")
        gesund, ag_gesund = linke_kv, 1330-linke_kv
        selbst_gesund = gesund+ag_gesund
    # Marke von 40 % bei Union und FDP. ziel=False behält den bisherigen Satz.
    scale = 4000 if ziel and sv in ("union", "fdp") else 4190
    pv = 180+(60 if not k and not a.rente and not a.ausbildung else -25*min(4, max(0, k-1)))
    grenze = 667200
    if mini == "spd" or mini == "gruene" and (a.rente or a.ausbildung):
        grenze = 780000
    elif mini in ("gruene", "linke", "bsw"):
        grenze = 0
    lohn = a.lohn
    pauschal = lohn if lohn <= grenze else 0
    ag = anteil(pauschal, 2800)
    x = lohn-pauschal
    # Zwei verschiedene Bemessungsgrundlagen im Übergangsbereich.
    an = ges = x
    if grenze < x < 2400000:
        an = cent(2400000*(x-grenze), 2400000-grenze)
        ges = an + cent(grenze*2800*(2400000-x), scale*(2400000-grenze))
    def beitrag(wert):
        return cent(wert*scale, 4190*10000)
    r = max(0, min(an, rv)-frei_sv)
    g = max(0, min(an, kv)-frei_sv)
    # Altersvollrente nach Regelaltersgrenze, keine AN-RV/ALV auf Zuverdienst.
    an_r = 0 if a.rente else r
    selbst = a.gewinn
    mindest = 0 if sv == "fdp" else 1497996
    freiwillig = min(kv, max(mindest, selbst+a.kapital)) if selbst else 0
    rente = min(max(0, kv-x), a.rente)
    if rente_frei:
        fordere(sv == "bsw", "Beitragsfreibetrag auf Renten")
        rente = max(0, rente-max(0, frei_sv-an))
    mehr = a.kapital if sv == "linke" and not selbst else 0
    if sv == "gruene" and kapital_sv_frei >= 0 and not selbst:
        # Nur Arbeitnehmerseite, vorhandene Deckel und bereits verbeitragte
        # Einkünfte beachten. Bei Selbständigen ist Kapital bereits enthalten.
        mehr = min(max(0, kv-x-rente), max(0, a.kapital-kapital_sv_frei))
    krank = (g+mehr)*(gesund+pv)+rente*(gesund+pv+180)+freiwillig*(selbst_gesund+pv+180)
    an_sv = beitrag(an_r*1060+krank)
    vorsorge = beitrag(an_r*930+krank-30*g-60*freiwillig)
    ag += beitrag(min(ges, rv)*1060+min(ges, kv)*(ag_gesund+180))
    if an != ges:
        ag += beitrag((ges-an)*(1060+gesund+180))
    return an_sv, vorsorge, ag, pauschal


def veranlagen(f, m):
    """Beiträge pro Person, danach Günstigerprüfung pro Veranlagung."""
    n, k = len(f.erw), len(f.alter)
    fam, kap, zus = m.p("familie"), m.p("kapital"), m.p("soli")
    # Grüne: Höhe von Gutschrift und Betreuungsabzug fehlt im Programm.
    fest = "" if m.kern and fam == "gruene" else fam
    _, _, allein, kredit = familie(n, k, fest, m.quelle("familie"))
    kinder = k+f.volljaehrig
    kg, frei_k, ansetzen = m.kinderwerte(n, kinder)
    wk = 150000 if fam == "gruene" else 123000
    deckel = {"gruene": 900000, "fdp": 750000}.get(fest, 600000)
    betreuung = anteil(min(deckel, f.betreuung), 8000)*sum(j < 14 for j in f.alter)
    if fam == "union":
        kredit = anteil(min(deckel, f.betreuung), 3000)*sum(j < 14 for j in f.alter)
        betreuung = 0
    spar = {"afd": 667200, "fdp": 150000}.get(kap, 100000)
    basis, kapital, sv, ag = [], [], 0, 0
    for a in f.erw:
        an, vorsorge, traeger, mini = m.beitraege(a, k+f.volljaehrig)
        sv += an
        ag += traeger
        lohn = a.lohn-mini
        rent = max(0, anteil(a.rente, m.rentenquote)-10200)
        if a.rente and m.p("rente") == "union":
            lohn = max(0, lohn-2400000)
        x = max(0, lohn-wk)+a.gewinn+rent-vorsorge-3600
        if a.rente:
            x -= m.rentenabzug(a, rent, max(0, lohn-wk)+a.gewinn)
        basis.append(x)
        kapital.append(a.kapital)
    if n == 1 and kinder:
        # Der andere Elternteil erhält die zweite Hälfte.
        frei_k //= 2
    basis[0] -= allein
    individuell = fam == "linke" or (fam == "gruene" and m.neue_ehen)
    gemeinsam = (f.ehe and not individuell) or (fam == "afd" and k > 0)
    if gemeinsam:
        basis, kapital = [sum(basis)-betreuung], [sum(kapital)]
    else:
        basis = [x-cent(betreuung, n) for x in basis]
    teile = len(basis)
    faktor = n+k if fam == "afd" and k else n if gemeinsam else 1
    frei_k = cent(frei_k, teile)
    hinzu = ansetzen//teile
    kredit = cent(kredit, teile)
    ertrag = [max(0, x-spar*(n if gemeinsam else 1)) for x in kapital]
    def steuer(x):
        return faktor*m.steuer(x//faktor)
    def weg(x, pauschal):
        t = steuer(x)
        kinder = steuer(x-frei_k)
        est = min(t, kinder+hinzu)
        g = m.gutschrift(kredit, est)
        soli = 0
        if zus not in ("union", "fdp", "afd", "gruene"):
            schuld = max(0, kinder-g)
            grenze = (2118900 if zus == "spd" else 1995000)*faktor
            soli = min(55*schuld, 119*max(0, schuld-grenze))//1000+55*pauschal//1000
        return -est, -pauschal, -soli, g
    # Bei Übertragung hängt der freie Grundbetrag davon ab, welcher Teil
    # des Kapitals beim anderen Partner in die Bemessungsgrundlage eingeht.
    moeglich = []
    for x, y in zip(basis, ertrag):
        wahl = [(max(0, x+y), 0)]
        if y and not m.kapital_tarif and kap not in ("spd", "linke", "bsw"):
            wahl.insert(0, (max(0, x), anteil(y, 2500)))
        moeglich.append(wahl)
    if f.ehe and individuell:
        def ehepaar(option):
            z, pauschal = map(list, zip(*option))
            i = int(z[1] > z[0])
            grenze = 1680000 if fam == "linke" else 1330600
            z[i] = max(0, z[i]-max(0, grenze-z[1-i]))
            return tuple(map(sum, zip(*(weg(x, y) for x, y in zip(z, pauschal)))))
        est, abg, soli, g = max(map(ehepaar, product(*moeglich)), key=sum)
    else:
        teile_steuer = [max((weg(x, y) for x, y in wahl), key=sum) for wahl in moeglich]
        est, abg, soli, g = map(sum, zip(*teile_steuer))
    return dict(est=est, abgeltung=abg, soli=soli, gutschrift=g, sv=-sv, kg=12*kg), ag


def unterhalt(f, m, kg):
    if len(f.erw) > 1 or not f.vorschuss:
        return (0,)*len(f.alter)
    anteilig = kg//max(1, 12*(len(f.alter)+f.volljaehrig))
    anrechnung = m.uv_anrechnung(anteilig)
    # Folgeanpassung als Annahme. Antrag und fehlender privater Unterhalt vorausgesetzt.
    def betrag(j):
        if j >= 12 and f.erw[0].lohn+f.erw[0].gewinn < 720000:
            return 0
        satz = 48200 if j < 6 else 55400 if j < 12 else 64900
        return max(0, m.mindestunterhalt(satz, anteilig)-anrechnung)
    return tuple(map(betrag, f.alter))


def wohngeld_sechs(kalt, y, stufe, p):
    """Ergänzung für Paare mit vier Kindern. WoGG § 12, Anlagen 1 bis 3."""
    deckel = (776, 876, 981, 1101, 1209, 1332, 1465)[stufe-1]
    m = min(kalt, 100*deckel+(4840 if p == "gruene" else 4400))+25300
    y = max(y, 158500)
    z = -10**7+1722*m+166*y
    euro = cent(115*(m*10**9-z*y), 10**13)
    return 100*euro if euro >= 10 else 0


def ansprueche(f, m, konto, uv, *, vor_vorrang=False):
    """Monatliche Werte. BG oder Grundsicherung, Wohngeld und Kinderzuschlag."""
    n, k = len(f.erw), len(f.alter)
    if m.zugang == "ohne":
        return 0, 0, 0, 0
    p = m.p("hilfe")
    alt = all(a.rente for a in f.erw)
    h = Haushalt(n, f.alter, f.warm, geld=f.geld, karenz=f.karenz)
    # Union: Karenzzeit entfällt laut Programm, die Freibeträge sind eine Annahme.
    satz = "" if alt or m.kern and p == "union" else p
    brutto = sum(a.lohn+a.gewinn for a in f.erw)
    lohn = [cent(a.lohn+a.gewinn, 12) for a in f.erw]
    eink = cent(f.brutto+sum(konto.values())-konto["kg"], 12)
    sonst = min(max(0, eink), cent(f.brutto-brutto+konto["abgeltung"], 12))
    def arbeit(u):
        abz = sum(frei(x, k, u, m.quelle("hilfe")) for x in lohn)
        if alt:
            abz = min(28150, anteil(sum(lohn), 3000))
        return max(0, eink-sonst-abz)
    schon = (n+k)*1500000
    if f.karenz and not (p == "union" and m.quelle("hilfe") == PROGRAMM):
        schon += 2500000
    if alt:
        schon = n*1000000
    # Das Modell ordnet die Weiterleitung für volljährige Kinder außerhalb der
    # Bedarfsgemeinschaft an. Für die Haushaltsrechnung gilt der erste Empfänger.
    kg_intern = konto["kg"]*k//max(1, 12*(k+f.volljaehrig))
    anrechnung = 0 if p == "linke" and m.quelle("hilfe") == PROGRAMM else kg_intern
    luecke = max(0, bedarf(h, satz)-arbeit(satz)-sonst-anrechnung-sum(uv))
    bg = luecke if f.geld <= schon else 0
    if bg and not alt:
        bg += 2500*k  # Sofortzuschlag, gleiche Anspruchseinheit für alle Kinder angenommen.
    if p == "fdp" and m.zugang != "getrennt" and not alt:
        return bg, 0, 0, 0
    wg = kiz = 0
    if f.geld <= 6000000+3000000*(n+k-1):
        einkommen = 0
        for a in f.erw:
            abz = 1000*int(konto["est"]+konto["gutschrift"] < 0)
            _, _, _, mini = m.beitraege(a, k+f.volljaehrig)
            abz += 1000*int(bool(a.rente or a.gewinn or a.lohn > mini))
            abz += 1000*int(a.lohn > mini and not a.rente)
            wert = max(0, a.lohn-(150000 if m.p("familie") == "gruene" else 123000))
            einkommen += anteil(wert+a.gewinn+max(0, a.rente-10200)+a.kapital, 10000-abz)
        y = cent(einkommen+f.sonst, 12)+sum(uv)-(11000 if n == 1 and k else 0)
        kalt = anteil(f.warm, 8000)
        if n+k == 6:
            wg = wohngeld_sechs(kalt, max(0, y), f.stufe, p)
        else:
            wg = wohngeld(n+k, kalt, max(0, y), IFO, p, stufe=f.stufe)
    if k and f.geld <= 4000000+1500000*(n+k-1):
        maxima = m.hoechstbetraege(f.alter)
        if k == 4:
            if cent(f.brutto, 12) >= (60000 if n == 1 else 90000):
                anteil_miete = anteil(h.wohnen, 4600 if n == 1 else 5500)
                eltern = bedarf(h)-sum(map(kindersatz, h.alter))-h.wohnen+anteil_miete
                abzug = eltern_minderung(arbeit(""), sonst, eltern)
                betrag = sum(max(0, grenze-anteil(x, 4500)) for grenze, x in zip(maxima, uv))
                kiz = max(0, cent(betrag-abzug, 100)*100)
        else:
            kiz = zuschlag(h, cent(f.brutto, 12), arbeit(""), sonst, maxima, uv)
        if kiz_zugang(luecke, wg, kiz, abzug=sum(frei(x, k) for x in lohn),
                      sgb_bezug_oder_antrag=bool(bg)) == "nein":
            kiz = 0
    if alt and bg and (vor_vorrang or m.parallel(f)):
        return 0, bg, wg, 0
    bg, wg, kiz = auswahl(bg, wg, kiz)
    return (0, bg, wg, kiz) if alt else (bg, 0, wg, kiz)


FELDER = ("est", "abgeltung", "soli", "gutschrift", "sv", "kg", "uv", "bg", "gs", "wg", "kiz", "funk")
HILFEN = ("bg", "gs", "wg", "kiz")


def rechnen(f, m):
    konto, ag = veranlagen(f, m)
    uv = unterhalt(f, m, konto["kg"])
    hilfen = ansprueche(f, m, konto, uv)
    # Gegenprobe für den Vorschuss bis 25. Die zusätzliche Zahlung geht an
    # außerhalb der Bedarfsgemeinschaft lebende Kinder, wie das weitergereichte KG.
    extra = 0
    if (m.vorschuss_volljaehrig and m.p("familie") == "linke" and f.volljaehrig
            and len(f.erw) == 1 and f.vorschuss):
        extra = cent(64900*350, 255)-17500
    konto.update(uv=12*(sum(uv)+extra))
    return tuple(konto.values()), tuple(x*12 for x in hilfen), ag


def auszahlen(f, m, rechnung, bezug):
    fix, hilfen, ag = rechnung
    zahlung = tuple(v if ja else 0 for v, ja in zip(hilfen, bezug))
    befreit = (m.p("funk") == "afd" or any(zahlung[:2]) or
               (m.p("funk") == "fdp" and m.quelle("funk") == PROGRAMM and all(a.ausbildung for a in f.erw)))
    funk = -22032 if f.wohnung and not befreit else 0
    return fix+zahlung+(funk,), ag
