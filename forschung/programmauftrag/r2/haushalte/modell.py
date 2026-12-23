"""#81 mit #92. Statischer Vergleich. Zahlungen in Jahrescent je Haushalt."""
from dataclasses import dataclass

from bevoelkerung.modell import Annahmen
from ...r1.konten import anteil, fordere
from ..kalibrierung.proben import PREIS
from ..kalibrierung.verteilung import EVS
from ..modell import PARTEIEN, grundzahlung, korbsaetze
from ..tarife import konsum, steuer, vermoegen

GASTRO = {z["Ab_Nettomonat"]: z["Verpflegung"] for z in EVS}


@dataclass(frozen=True)
class Probe:
    zins: int = 200
    korb: int = 5000
    weiter: int = 10000
    gastro: bool = False
    preis: str = "nominal"
    zwei_loehne: bool = False
    neuehe: bool = False
    zwei_eigentuemer: bool = False
    alternativ: bool = False
    bezug: str = "fest"
    struktur: Annahmen = Annahmen()

    def __post_init__(self):
        fordere(self.preis in PREIS and self.bezug in ("fest", "Antrag", "Voll", "Vorschuss"),
                "Unbekannte Annahme")
        fordere(all(type(x) is int and 0 <= x <= 10000 for x in
                    (self.zins, self.korb, self.weiter)), "Basispunkte")


PROBEN = {
    "Basis": Probe(),
    "Ohne Ertrag": Probe(zins=0),
    "Ertrag 4 %": Probe(zins=400),
    "Zwei gleiche Einkommen": Probe(zwei_loehne=True),
    "Neuehe": Probe(neuehe=True),
    "Geteiltes Eigentum": Probe(zwei_eigentuemer=True),
    "Tarifalternative": Probe(alternativ=True),
    "Kaufkraft": Probe(preis="Kaufkraft"),
    "Ganze Nahrung": Probe(korb=10000),
    "Keine Weitergabe": Probe(weiter=0),
    "Halbe Verpflegung": Probe(gastro=True),
    "Antrag bei Bezug": Probe(bezug="Antrag"),
    "Vollbezug": Probe(bezug="Voll"),
    "Mit Vorschuss": Probe(bezug="Vorschuss"),
    "Bezug unabhängig": Probe(bezug="Antrag", struktur=Annahmen(niedrige_zuerst=False)),
}


def luecke(h):
    if h.typ == "Sonstige":
        return "Steuereinheit offen"
    if h.erwerb is None:
        return "Erwerb offen"
    if h.vermoegenseinkommen is None:
        return "Vermögenseinkommen offen"
    return ""


def preise(h, p, w, v):
    """Ersparnis, Mehrerlös, Mindereinnahme. Teilkorb in Monatscent vor Preisprobe."""
    essen, lokal = korbsaetze(p, w, 19)
    nahrung = h.teilkorb_cent if h.teilkorb_cent is not None else anteil(100*h.nahrung, v.korb)
    gastro = 50*GASTRO[h.ab] if v.gastro else 0
    fordere(gastro <= 100*(h.konsum-h.nahrung-h.wohnen), "Verpflegung außerhalb des Budgets")
    plus = handel = ausfall = 0
    for korb, alt, neu in ((nahrung, 7, essen), (gastro, 19, lokal)):
        brutto = round(korb*PREIS[v.preis])
        _, ust, netto = konsum(brutto, alt, alt, 0)
        preis, steuerbetrag, erloes = konsum(brutto, alt, neu, v.weiter)
        plus += brutto-preis
        handel += erloes-netto
        ausfall += ust-steuerbetrag
    fordere(plus+handel == ausfall, "Preisbilanz")
    return 12*plus, 12*handel, 12*ausfall


def abgaben(h, p, w, v, lohn, kapital, n):
    def tarif(personen, l, k):
        fall = dict(ID=h.id, Erwachsene=personen, Neuehe=v.neuehe)
        return steuer(dict(Lohn=l, Kapital=k, Rente=0), fall, p, w, v.alternativ)

    if n == 2 and v.zwei_loehne:
        # Gleiche Hälften als zwei Einzelfälle, Centrest bei der zweiten Person.
        a = tarif(1, lohn//2, kapital//2)
        b = tarif(1, lohn-lohn//2, kapital-kapital//2)
        return tuple(x+y for x, y in zip(a, b))
    return tarif(n, lohn, kapital)


def leistung(h, p, w, v, lohn, kapital, n):
    """Bedingte Nachrechnung, keine Ableitung von Ansprüchen aus der EVS-Zahlung."""
    allein = h.typ == "Allein"
    bedarf = (w["linke-23.1"] if p == "linke" else 1250) if allein else 1250*n
    bedarf += 550*int(h.kinder.rstrip("+"))
    vorschuss = 0
    if v.bezug == "Vorschuss" and h.typ == "Alleinerziehend" and h.kinder == "1":
        vorschuss = 45000-anteil(25000, 100*w["gruene-z083005.1"] if p == "gruene" else 10000)
    # Der öffentliche Rest ist bereits einschließlich Kindergeld erfasst.
    sonst = (h.oeffentlich-h.algii)*100+kapital//12+vorschuss
    schon = (1500000 if p == "union" else 4000000)*n
    anspruch = grundzahlung(100*bedarf, lohn//12, 0, sonst, h.geld*100, schon)
    bezug = anspruch if h.algii or v.bezug == "Voll" else 0
    return 12*anspruch, 12*bezug, 12*vorschuss


def mehrnetto(h, z, p, w, v, s):
    """120 Euro zusätzlicher Jahreslohn bei gleicher Bezugsannahme, vor Umlage."""
    if z["Lücke"] or not z["Lohn"]:
        return None
    fordere(v.preis == "nominal" and not v.zwei_loehne, "Grenzprobe nur für einen Lohn")
    n = 2 if h.typ in ("Paar", "PaarMitKind") else 1
    lohn, kapital = z["Lohn"], z["Kapital"]
    beitrag = anteil(min(1000, max(0, s["Grenze"]-lohn//12)), s["Beitrag_je_Seite"])

    def rest(x):
        steuerlast = sum(abgaben(h, p, w, v, x, kapital, n))
        bezug = leistung(h, p, w, v, x, kapital, n)[1] if v.bezug != "fest" else 0
        return x-steuerlast+bezug

    return rest(lohn+12000)-rest(lohn)-12*beitrag


def vergleich(h, p, w, v=Probe()):
    fordere(p in PARTEIEN, "Programm")
    preis, handel, ust = preise(h, p, w, v)
    n = 2 if h.typ in ("Paar", "PaarMitKind") else 1
    privat = 100*h.bestand
    if v.zwei_eigentuemer and n == 2:
        last = 2*vermoegen(privat//2, 0, p, w)
    else:
        last = vermoegen(privat, 0, p, w)
    # Beträge ohne gemeinsame Steuerbasis bleiben einzeln einsehbar.
    faktor = PREIS[v.preis]
    netto = round(1200*h.netto*faktor)
    z = dict(ID=h.id, Typ=h.typ, Kinder=h.kinder, Gewicht=h.gewicht, Partei=p,
             Netto=netto, Vermögen=h.bestand, ALGII=h.algii, Lücke=luecke(h),
             Lohn=None, Kapital=None, ESt=None, Abzug=None, Soli=None, Vermögensteuer=-last,
             Preis=preis, Handel=handel, USt_Ausfall=ust, Anspruch_alt=None, Anspruch_neu=None,
             Bezug_alt=None, Bezug_neu=None, Vorschuss=None, Transfer=None, Nettoänderung=None,
             Vorteil=None, Netto_pct=None, Staat=None, Nach_Wohnen=None, Rest=None)
    if z["Lücke"]:
        return z
    lohn = round(1200*h.erwerb*faktor)
    kapital = min(anteil(100*h.geld, v.zins), round(1200*max(0, h.vermoegenseinkommen)*faktor))
    alt, neu = (abgaben(h, q, w, v, lohn, kapital, n) for q in ("", p))
    est, kap, soli = (a-b for a, b in zip(alt, neu))
    z.update(Lohn=lohn, Kapital=kapital, ESt=est, Abzug=kap, Soli=soli)
    transfer = 0
    if v.bezug != "fest":
        fordere(v.preis == "nominal", "Transferprobe nur nominal")
        if h.kinder == "Anzahl offen":
            z["Lücke"] = "Kinderzahl offen"
            return z
        if h.algii is None:
            z["Lücke"] = "Bezugsstatus offen"
            return z
        a, b, u = leistung(h, "", w, v, lohn, kapital, n)
        x, y, t = leistung(h, p, w, v, lohn, kapital, n)
        transfer = y-b+t-u
        z.update(Anspruch_alt=a, Anspruch_neu=x, Bezug_alt=b, Bezug_neu=y, Vorschuss=t-u)
    delta = est+kap+soli-last+transfer
    z.update(Transfer=transfer, Nettoänderung=delta, Vorteil=delta+preis,
             Netto_pct=round(100*(delta+preis)/netto, 4) if netto > 0 else None,
             Staat=-delta-ust, Nach_Wohnen=netto+delta-round(1200*h.wohnen*faktor),
             Rest=netto+delta-round(1200*h.konsum*faktor)+preis)
    fordere(z["Vorteil"]+handel+z["Staat"] == 0, "Kontensaldo")
    return z
