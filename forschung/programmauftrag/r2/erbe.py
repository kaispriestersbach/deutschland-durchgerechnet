"""Isolierte Gegenproben 2026. Eingang in Euro, Steuer und Zahlung in Cent."""
from dataclasses import dataclass
from ..r1.konten import Journal, anteil, cent, fordere


@dataclass(frozen=True)
class Erwerb:
    name: str
    id: str
    wert: int
    art: str = "Erbe"
    vorher: int = 0
    abstand: int = 3
    gleicher_geber: bool = True
    kind: bool = True
    flaeche: int = 0
    betrieb: bool = False


FAELLE = (
    Erwerb("Geld", "H2", 600000),
    Erwerb("Geschenk", "H2", 600000, "Schenkung"),
    Erwerb("Gleicher Elternteil", "H2", 300000, vorher=300000),
    Erwerb("Anderer Elternteil", "H2", 300000, vorher=300000, gleicher_geber=False),
    Erwerb("Nach elf Jahren", "H2", 300000, vorher=300000, abstand=11),
    Erwerb("Bereits besteuerte Schenkung", "H2", 300000, vorher=600000),
    Erwerb("Freundin", "H8", 600000, kind=False),
    Erwerb("Haus 200", "H9", 600000, flaeche=200),
    Erwerb("Haus 201", "H9", 600000, flaeche=201),
    Erwerb("Firmenanteil", "H6", 5000000, betrieb=True),
    Erwerb("Geld statt Firma", "H6", 5000000),
    Erwerb("Kleine Übertragung", "H7", 50000),
)


def klasse(x, kind):
    """§ 19 I und III im Testbereich. x in ganzen Euro nach Abrundung."""
    fordere(0 <= x <= 6000000, "Außerhalb des Erbtests")
    if not kind:
        return 30*x
    alt = unten = 0
    for oben, satz in ((75000, 7), (300000, 11), (600000, 15), (6000000, 19)):
        if x <= oben:
            return min(x*satz, alt+50*(x-unten))
        alt, unten = oben*satz, oben


def berechnen(e, p, w, alternative=False):
    """Alle Erwerbe sind unabhängige Experimente. Ein früherer Erwerb je Fall."""
    geschenk = e.art == "Schenkung"
    frei = 400000 if e.kind else 20000
    vor = e.vorher if e.gleicher_geber and e.abstand < 10 else 0
    rabatt = 0
    if e.betrieb:
        rabatt = 8500
        if p in ("linke", "bsw") or (p == "gruene" and alternative):
            rabatt = 0
        if p == "spd":
            rabatt = 0 if alternative else 5000
    if e.flaeche:
        grenze = w["linke-13.3"] if p == "linke" else 200
        rabatt = min(10000, 10000*grenze//e.flaeche)
        if p == "linke" and not alternative and e.flaeche > grenze:
            rabatt = 0
    if p == "linke":
        frei = w["linke-13.1"] if e.kind else w["linke-13.2"]
    if p == "gruene" and not geschenk:
        frei = 800000 if alternative else 400000
        vor = e.vorher
    if p in ("union", "spd") and not geschenk:
        frei = anteil(frei, 12500 if alternative else 11000)
    if p == "fdp":
        frei = anteil(frei, 11000 if alternative else 10210)

    def schuld(brutto):
        x = max(0, brutto-frei)//100*100
        if p == "afd" and (not geschenk or alternative):
            return 0
        if p == "linke":
            a, b = w["linke-11.4"], w["linke-11.5"]
            u = min(x, 3000000)
            if alternative:
                return a*x+cent((b-a)*u*x, 3000000)
            return a*u+cent((b-a)*u*u, 6000000)+b*(x-u)
        if p == "bsw" and alternative and not geschenk:
            return 20*x
        return klasse(x, e.kind)

    basis = anteil(e.wert, 10000-rabatt)
    betrag = schuld(vor+basis)-schuld(vor)
    dauer = w["linke-13.4"] if p == "linke" and not geschenk else 1
    rate = cent(betrag, dauer)
    journal = Journal(2026, ("Geber", e.id, "Länder"))
    journal.buche(1, e.art, "Geber", e.id, e.wert*100)
    journal.buche(1, "Erwerbsteuer", e.id, "Länder", rate)
    rest = betrag-rate
    fordere(journal.saldo[e.id]-rest == e.wert*100-betrag and
            journal.saldo["Länder"]+rest == betrag, "Übertragung")
    return dict(Freibetrag=frei*100, Angerechnet=vor*100, Ansatz=basis*100, Steuerschuld=betrag,
                Erste_Zahlung=rate, Forderung_Länder=rest, Letzte_Rate=betrag-(dauer-1)*rate,
                Jahre=dauer, Nettoerwerb=e.wert*100-betrag)
