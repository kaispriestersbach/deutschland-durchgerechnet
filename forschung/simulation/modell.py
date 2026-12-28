"""Gekoppelte Szenarien in konstanten Modell-Euro. Ströme jährlich in Mrd. Euro."""
from dataclasses import dataclass, replace
from functools import lru_cache

from .basis import PAKETE, RENTEN, population, pruefe, quantil, steuerimpuls
from .bestand import abgabe

JAHRE = (2026, 2027, 2028, 2029)
WEGE = ("kredit", "netto", "kopf", "mix")
KANAELE = ("steuer", "lohn", "essen", "klima", "betrieb", "rente", "vermoegen")


@dataclass(frozen=True)
class Modell:
    reaktion: float = 1.0
    preis: float = .7
    korb: float = .5
    breite: float = 1.
    kind: float = .3
    verteilung: str = "beide"
    tempo: tuple = (1., 1., 1., 1.)
    zins: float = .01
    abschreibung: float = .10
    weiter: float = .6
    invest: float = .2
    ertrag: float = .1
    lohnnetto: float = .6
    exponiert: float = .5
    klima: float = 1.
    firmenbasis: float = .8
    spitze: str = "mittel"
    rentenquote: float = .8
    konsumprofil: str = "phf"
    kanaele: tuple = KANAELE
    kst_basis: float = 39.164161/.15  # Mrd. Euro, Kassenaufkommen 2025 durch Satz
    renten: float = RENTEN            # Mio. Renten mit Zuschlag
    zahlbetrag: float = 1195.         # Euro im Monat, Grundlage der Anhebung der Linken

    def __post_init__(self):
        werte = (self.reaktion, self.preis, self.korb, self.breite, self.weiter, self.invest,
                 self.ertrag, self.lohnnetto, self.exponiert, self.klima, self.firmenbasis,
                 self.abschreibung, self.zins, self.rentenquote, *self.tempo)
        pruefe(all(0 <= x <= 1 for x in werte) and len(self.tempo) == 4 and
               tuple(sorted(self.tempo)) == self.tempo and .3 <= self.kind <= .5 and
               self.verteilung in ("beide", "gradient", "typ") and set(self.kanaele) <= set(KANAELE)
               and self.spitze in ("mittel", "flach", "konzentriert")
               and self.konsumprofil in ("phf", "hoch", "konstant")
               and len(self.kanaele) == len(set(self.kanaele))
               and min(self.kst_basis, self.renten, self.zahlbetrag) > 0, "Ungültige Parameter")


STANDARD = Modell()
VARIANTEN = {
    "reaktion": STANDARD,
    "statisch": replace(STANDARD, reaktion=0.),
    "stufen": replace(STANDARD, reaktion=.5, tempo=(.5, .75, 1., 1.)),
    "spaeter": replace(STANDARD, tempo=(0., 1., 1., 1.)),
    "typ": replace(STANDARD, verteilung="typ"),
    "gradient": replace(STANDARD, verteilung="gradient"),
    "eng": replace(STANDARD, kanaele=("steuer",)),
    "ohne_klima": replace(STANDARD, klima=0.),
    "ohne_preis": replace(STANDARD, preis=0.),
    "voll_preis": replace(STANDARD, preis=1., korb=1.),
    "lohn_oben": replace(STANDARD, exponiert=1.),
    "struktur": replace(STANDARD, breite=.5, kind=.5),
    "investition": replace(STANDARD, firmenbasis=.5, invest=.05),
    "zins": replace(STANDARD, zins=.03),
    "flach": replace(STANDARD, spitze="flach"),
    "konzentriert": replace(STANDARD, spitze="konzentriert"),
    "ohne_rente": replace(STANDARD, rentenquote=0.),
    "ohne_vermoegen": replace(STANDARD, kanaele=KANAELE[:-1]),
    "ohne_lohn": replace(STANDARD, exponiert=0.),
    "ohne_firmen": replace(STANDARD, kanaele=tuple(k for k in KANAELE if k != "betrieb")),
    "ohne_steuer": replace(STANDARD, kanaele=KANAELE[1:]),
    "ohne_essen": replace(STANDARD, kanaele=tuple(k for k in KANAELE if k != "essen")),
    "ohne_rueckfluss": replace(STANDARD, ertrag=0.),
    "ohne_reaktion_firmen": replace(STANDARD, invest=0.),
    "konsum_hoch": replace(STANDARD, konsumprofil="hoch"),
    "konsum_gleich": replace(STANDARD, konsumprofil="konstant"),
}


def lohnkurve(satz):
    """Monatliche Bruttoänderung in Mio. gegenüber 12,82. Zwei Destatis-Anker."""
    x = max(0., satz-12.82)
    # Affine Dichte der betroffenen Stunden bis 14,60, oberhalb davon
    # konstante Steigung als konservative Fortsetzung der letzten Tangente.
    b = (590/1.78-275/1.08)/.70
    a = 275/1.08-1.08*b
    z = min(x, 1.78)
    return z*(a+b*z) + (x-z)*(a+2*b*z)


def betrieb(regel, jahr, m):
    """Kassenänderung zugunsten der Betriebe. Keine automatische BIP-Wirkung."""
    basis = m.kst_basis
    kst = .15 - max(0, jahr-2027)*.01
    if regel == "erhoehen":
        return -(0.25-kst)*basis
    if regel in ("einbehalten", "senken"):
        ziel = .25 if regel == "einbehalten" else .249
        dauer = (jahr-2025)/4 if regel == "einbehalten" else 1.
        anteil = .5 if regel == "einbehalten" else 1.
        return max(0., kst+.15-ziel)*basis*anteil*dauer
    if regel == "praemie":
        return .1*270.716*m.firmenbasis
    pruefe(regel == "", "Unbekannte Unternehmensregel")
    return 0.


def klima(regel, hh, m):
    """Budget aus 294 Mio. nationalen Zertifikaten zu 55 Euro. Keine freien Erlöse."""
    pruefe(regel in ("", "entfall", "waerme", "kopf", "sozial", "rest"), "Unbekannte Klimaregel")
    topf = .294*55*m.klima
    entfall = {"entfall": 1., "waerme": .5}.get(regel, 0.)*topf
    # Rest der Mittel war im Ausgangswert bereits anderweitig gebunden.
    rueckgabe = {"kopf": 1., "sozial": .75, "rest": .25}.get(regel, 0.)*topf
    verteilung = "sozial" if regel == "sozial" else "personen"
    if regel == "waerme":
        # Zusätzliche Auszahlung, pauschal 20 % Steuerabzug, kein zweiter Topf.
        rueckgabe = sum(h["personen"]*h["w"] for h in hh)*320*.8/1000*m.klima
    return entfall*m.weiter, entfall*(1-m.weiter), rueckgabe, verteilung


def summe(hh, x):
    pruefe(len(hh) == len(x), "Unvollständige Verteilung")
    return sum(h["w"]*v for h, v in zip(hh, x))/1000


def verteilen(hh, feld, betrag):
    skala = sum(h["w"]*h[feld] for h in hh)
    return [h[feld]*(1000*betrag/skala) for h in hh]


@lru_cache(maxsize=256)
def eingriff(p, jahr, m):
    """Je Wirkung eine Buchung. Echte Reste aus unterschiedlichen Abgrenzungen bleiben sichtbar."""
    pruefe(p in PAKETE and jahr in JAHRE, "Programm oder Jahr")
    hh = population(15, m.breite, m.kind)
    z = PAKETE[p]
    tempo = m.tempo[jahr-2026]
    def faktor(k):
        return tempo if k in m.kanaele else 0.
    stat, dyn = (steuerimpuls(p, j, m.breite, m.kind, m.verteilung) for j in (1, 2))
    steuer = [faktor("steuer")*(a+m.reaktion*(b-a)) for a, b in zip(stat, dyn)]
    etat = faktor("steuer")*((1-m.reaktion)*float(z["Staat_fix"])+m.reaktion*float(z["Staat_reaktion"]))
    rest = -etat-summe(hh, steuer)
    vermoegen = [-faktor("vermoegen")*v for v in abgabe(p, m.spitze, m.breite, m.kind)]
    return weitere(p, jahr, m, hh, steuer, etat, rest, 0., vermoegen)


def weitere(p, jahr, m, hh, steuer, etat, rest, arbeitgeber, vermoegen):
    """Steuerrechnung und weitere Entscheidungen auf identischen Einheiten verbinden."""
    z = PAKETE[p]
    tempo = m.tempo[jahr-2026]
    def faktor(k):
        return tempo if k in m.kanaele else 0.
    # Änderungen der Beitragsgrenzen sind im Steuerbaustein enthalten.
    rentenplus = {"bsw": 120., "linke": m.zahlbetrag*(53/48-1)}.get(p, 0.)
    betrag = rentenplus*12*m.renten/1000*faktor("rente")*m.rentenquote
    rente = verteilen(hh, "renten" if p == "bsw" else "rentenwert", betrag)
    # Nominelle Zielwerte werden gegen die jeweilige Referenz geprüft.
    mindest = (13.90, 14.60, 14.60*1.019, 14.60*1.019**2)[jahr-2026]
    ziel = float(z["Lohnziel"] or 0)
    if p == "linke":
        ziel *= 1.019**(jahr-2026)
    brutto = faktor("lohn")*m.exponiert*12*max(0., lohnkurve(ziel)-lohnkurve(mindest))/1000
    lohn = verteilen(hh, "lohngewicht", brutto*m.lohnnetto)
    # Gleicher Warenkorb. Steueränderung umfasst auch den geänderten Nettoerlös.
    satz = int(z["USt_Korb"])
    pruefe(satz in (0, 5, 7), "Steuersatz")
    bruttopreise = [h["essen"]*m.korb for h in hh]
    preis = [faktor("essen")*b*(7-satz)/107*m.preis for b in bruttopreise]
    handel = summe(hh, [faktor("essen")*(b*100/(100+satz)-b*100/107)-v*100/(100+satz)
                         for b, v in zip(bruttopreise, preis)])
    ersparnis, energie_firma, direkt, key = klima(z["CO2"], hh, m)
    dividende = verteilen(hh, key, faktor("klima")*direkt)
    co2 = [a+b for a, b in zip(verteilen(hh, "energie", faktor("klima")*ersparnis), dividende)]
    energie_firma *= faktor("klima")
    firma = betrieb(z["Unternehmen"], jahr, m)*faktor("betrieb")
    kosten = firma-brutto+handel+energie_firma+arbeitgeber
    staat = dict(steuer=etat, lohn=brutto*(1-m.lohnnetto), essen=-summe(hh, preis)-handel,
                 klima=-summe(hh, co2)-energie_firma, betrieb=-firma,
                 rente=-summe(hh, rente), vermoegen=-summe(hh, vermoegen))
    budget = [sum(b) for b in zip(steuer, lohn, preis, co2, rente, vermoegen)]
    geld = [sum(b) for b in zip(steuer, lohn, rente, dividende)]
    pruefe(abs(summe(hh, budget)+kosten+rest+sum(staat.values())) < 1e-8, "Sektoren")
    return dict(steuer=steuer, lohn=lohn, preis=preis, co2=co2, budget=budget, staat=staat,
                geld=geld, rente=rente, vermoegen=vermoegen,
                firma=kosten, foerderung=firma, rest=rest, brutto=brutto, handel=handel,
                angebot=faktor("steuer")*m.reaktion*float(z["Angebot_tsd"]) if m.reaktion else 0.,
                teilnahme=faktor("steuer")*m.reaktion*float(z["Teilnahme_tsd"]) if m.reaktion else 0.)


def konsumquoten(hh, m):
    # PHF 2017 als Größenordnung für einen einmaligen Zufluss. Die Anwendung
    # auf wiederkehrende Beträge und Verluste ist eine Modellannahme.
    if m.konsumprofil == "hoch":
        return [m.reaktion*(.9-.5*(h["rang"]-1)/9) for h in hh]
    mitte = sum(h["rang"]*h["w"] for h in hh)/sum(h["w"] for h in hh)
    span = .06 if m.konsumprofil == "phf" else 0.
    return [m.reaktion*(.51+span*(mitte-h["rang"])/9) for h in hh]


def finanzieren(hh, e, m, weg, zins):
    """Gleichzeitige Lösung von Umlage, marginalem Konsum und Rückfluss."""
    pruefe(weg in WEGE, "Finanzierung")
    anteil = {"kredit": 0., "mix": .5, "kopf": 1., "netto": 1.}[weg]
    basis = "erw" if weg == "kopf" else "netto"
    # Konsumquote nach Rang. Ausschließlich Reaktion auf die Änderung.
    q = konsumquoten(hh, m)
    mittel = sum(e["staat"].values())-zins
    bedarf = max(0., -mittel)
    schluessel = hh
    if basis == "netto" and any(h["netto"] < 0 for h in hh):
        schluessel = [dict(h, netto=max(0., h["netto"])) for h in hh]
    einheit = verteilen(schluessel, basis, 1.)
    for _ in range(25):
        soll = [v*bedarf*anteil for v in einheit]
        last = [min(x, max(0., h["netto"]+v)) for h, x, v in zip(hh, soll, e["geld"])]
        end = [v-k for v, k in zip(e["budget"], last)]
        # Die Vermögensteuer wird aus dem Bestand bezahlt.
        konsum = summe(hh, [k*(x-v) for k, x, v in zip(q, end, e["vermoegen"])])
        rueck = konsum*m.ertrag
        neu = max(0., -mittel-rueck)
        if abs(neu-bedarf) < 1e-9:
            break
        bedarf = neu
    else:
        raise ValueError("Keine Konvergenz im Budget")
    umlage = summe(hh, last)
    rest = mittel+rueck+umlage
    return dict(ende=end, last=last, konsum=konsum, rueck=rueck, umlage=umlage,
                ausfall=max(0., summe(hh, soll)-umlage), saldo=rest)


def verteilung(hh, aenderung):
    gew = [h["w"]*h["personen"] for h in hh]
    werte = [(h["netto"]+v)/h["skala"] for h, v in zip(hh, aenderung)]
    paare = sorted(zip(werte, gew))
    mittel = sum(v*w for v, w in paare)
    n = sum(gew)
    grenze = quantil(paare, .5)*.6
    anker = quantil([(h["netto"]/h["skala"], w) for h, w in zip(hh, gew)], .5)*.6
    flaeche = stand = 0.
    for v, w in paare:
        flaeche += (2*stand+v*w)*w
        stand += v*w
    arm = sum(w for v, w in paare if v < grenze)
    fix = sum(w for v, w in paare if v < anker)
    luecke = sum(max(0., anker-v)*w for v, w in paare)/n
    kinder = sum(h["kinder"]*h["w"] for h in hh)
    kind = sum(h["kinder"]*h["w"] for h, v in zip(hh, werte) if v < anker)
    return dict(schwelle=grenze, arm=100*arm/n, arm_fix=100*fix/n, kinder=100*kind/kinder,
                luecke=luecke, gini=1-flaeche/(n*mittel))


@lru_cache(None)
def referenz(breite, kind):
    hh = population(15, breite, kind)
    return verteilung(hh, [0.]*len(hh))


def jahrgang(p, jahr, m, weg, schuld=0., kapital=0.):
    hh = population(15, m.breite, m.kind)
    e = eingriff(p, jahr, m)
    zins = schuld*m.zins
    f = finanzieren(hh, e, m, weg, zins)
    # Guthaben und Staatsschulden haben entgegengesetzte Vorzeichen.
    schulden = schuld-f["saldo"]
    invest = m.reaktion*m.invest*e["firma"]
    netto = [v-k for v, k in zip(e["geld"], f["last"])]
    pruefe(min(h["netto"]+v for h, v in zip(hh, netto)) >= -1e-7, "Negatives Geldeinkommen")
    basis = referenz(m.breite, m.kind)
    sozial = verteilung(hh, netto)
    delta = {k: sozial[k]-basis[k] for k in sozial}
    gewicht = sum(h["w"] for h in hh)
    mittel = lambda x: summe(hh, x)*1000/gewicht
    wechsel = sum(h["w"] for h, v, w in zip(hh, e["budget"], f["ende"]) if v*w < 0)
    # Der Definitionsrest ist keine Unternehmensrendite. Zinsgläubiger und
    # zusätzliche Verbrauchsteuer werden getrennt von Firmenimpulsen geführt.
    differenz = (summe(hh, f["ende"])+e["firma"]+e["rest"]+f["saldo"]+zins-f["rueck"])
    pruefe(abs(differenz) < 1e-7 and abs(schulden-schuld+f["saldo"]) < 1e-7, "Kontenfehler")
    norm = dict(partei=p, jahr=jahr, weg=weg, vor=mittel(e["budget"]), nach=mittel(f["ende"]),
                netto=mittel(netto), steuer=mittel(e["steuer"]), lohn=mittel(e["lohn"]),
                rente=mittel(e["rente"]), vermoegen=mittel(e["vermoegen"]),
                preis=mittel(e["preis"]), klima=mittel(e["co2"]), beitrag=mittel(f["last"]),
                wechsel=100*wechsel/gewicht, staat=sum(e["staat"].values()), zins=zins,
                schuld=schulden, umlage=f["umlage"], ausfall=f["ausfall"], saldo=f["saldo"],
                brutto=e["brutto"], firma=e["firma"], handel=e["handel"], rest=e["rest"],
                angebot=e["angebot"], teilnahme=e["teilnahme"], invest=invest,
                kapital=kapital*(1-m.abschreibung)+invest, konsum=f["konsum"], rueck=f["rueck"],
                inland=(f["konsum"]-f["rueck"])*.75+invest*.6,
                **{"staat_"+k: v for k, v in e["staat"].items()}, **delta)
    gruppen = {}
    for h, v, x, u in zip(hh, e["budget"], f["ende"], f["last"]):
        for gruppe in (h["d"], h["typ"]):
            werte = gruppen.setdefault(gruppe, [0.]*6)
            for i, val in enumerate((1, h["netto"], v, x, u, x < -1e-7)):
                werte[i] += val*h["w"]
    norm["gruppen"] = {k: [z/v[0] for z in v[1:]] for k, v in gruppen.items()}
    return norm


def lauf(p, m=STANDARD, weg="mix"):
    pruefe(p in PAKETE, "Paket")
    schuld = kapital = kumuliert = 0.
    for jahr in JAHRE:
        z = jahrgang(p, jahr, m, weg, schuld, kapital)
        schuld, kapital = z["schuld"], z["kapital"]
        kumuliert += z["nach"]
        z["kumuliert"] = kumuliert
        yield z
