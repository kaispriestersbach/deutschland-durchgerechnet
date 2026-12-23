"""Ein Jahr, Geld in Cent. Identische Eingaben für Referenz und Reform."""
from dataclasses import dataclass
from ...r1.konten import anteil, cent, fordere
from ..tarife import konsum, tarif, vermoegen
from ..modell import grundzahlung, PARTEIEN
from ..haushalte.modell import GASTRO, Probe, preise, vergleich

KIND = 25900
FREI = 2*(3414+1464)*100


@dataclass(frozen=True)
class Lauf:
    stufe: int = 0        # -1 nur gemeinsamer Referenzumbau, 0 eng, 1/2 freie Varianten
    antrag: str = "fest"
    probe: str = ""

    def __post_init__(self):
        fordere(self.stufe in (-1, 0, 1, 2) and self.antrag in ("fest", "Bezug", "alle")
                and self.probe in ("", "Zwei Löhne", "Neuehe", "Kinderabzug", "Kein Kindergeld",
                                   "Kein Klima", "Kapital", "Vermögenstest", "Soli", "Satz",
                                   "Waren", "Vorschuss", "Zuschlag", "Anrechnung", "Ohne Ertrag",
                                   "Keine Weitergabe", "Gutschrift", "Stufentarif", "Geteilt", "CO₂-Rückgabe"), "Unbekannte Regelvariante")

    def wert(self, klein, gross):
        return {1: klein, 2: gross}.get(self.stufe, 0)


def tarifteil(x, p, w, v):
    """Je Tarifeinheit in Cent. Zwischenwerte sind explizite Modellannahmen."""
    x = max(0, x)
    if p == "fdp" and v.stufe >= 0 and v.probe != "Stufentarif":
        a, b = 12348+w["fdp-8.1"], w["fdp-8.2"]
        y = x//100
        u = max(0, min(b, y)-a)
        # Integral des linear steigenden Grenzsatzes 14 bis 42 Prozent.
        return 100*((14*u*(b-a)+14*u*u+
                    (42*max(0, y-b)+3*max(0, y-277825))*(b-a))//(100*(b-a)))
    if v.stufe > 0 and p in ("union", "bsw"):
        # R2-Funktion mit anderen, frei gewählten Eckpunkten wiederverwenden.
        ecken = {"fdp-8.1": v.wert(500, 1500), "fdp-8.2": 69878+v.wert(5000, 15000)}
        return tarif(x, "fdp", ecken)
    if p == "gruene":
        x = max(0, x-100*v.wert(500, 1500))
    t = tarif(x, p, w, v.probe == "Satz")
    if p == "spd" and v.stufe > 0:
        # Freier Entlastungskeil mit Auslauf 60–90 Tsd. und Zuschlag oberhalb.
        basis = min(6000000-1234800, max(0, x-1234800))
        entlastung = cent(anteil(basis, v.wert(100, 200))*min(3000000, max(0, 9000000-x)), 3000000)
        t = max(0, t-entlastung)+anteil(max(0, x-9000000), v.wert(200, 400))
    return t


def familie(n, k, p, w, v):
    """Kindergeld monatlich, Steuerfreibetrag und Alleinerziehendenregeln jährlich."""
    kg, frei = KIND, FREI
    abzug = (426000+24000*(k-1)) if n == 1 and k else 0
    kredit = 0
    if p == "union" and v.stufe > 0:
        frei += anteil(1234800-FREI, v.wert(5000, 10000))
        kg = cent(KIND*frei, FREI)
        if abzug:
            abzug += 100*v.wert(500, 1500)
    if p == "linke" and v.stufe >= 0:
        kg = 100*w["linke-25.4"]
        if abzug:
            betrag = abzug if v.probe == "Gutschrift" else 100*w["linke-z016015.1"]
            kredit, abzug = anteil(betrag, 4500), 0
    if p == "bsw" and v.stufe > 0:
        frei = 0
    if p == "afd" and v.stufe >= 0:
        frei = FREI+100000 if v.probe == "Kinderabzug" else 0
        if v.probe == "Kein Kindergeld":
            kg = 0
    if p in ("spd", "gruene") and v.stufe > 0 and abzug:
        kredit, abzug = anteil(abzug, v.wert(2500, 4000)), 0
    return kg*k, frei*k, abzug, kredit


def steuern(lohn, kapital, n, k, klima, p, w, v, oben):
    """Einzel- oder gemeinsame Veranlagung, günstigerer Kapital- und Kinderpfad."""
    kg, frei, abzug, kredit = familie(n, k, p, w, v)
    zwei = n == 2 and v.probe == "Zwei Löhne"
    pausch = 100*(w["gruene-44.2"] if p == "gruene" else 1230)
    basis = max(0, lohn-(2 if zwei else 1)*pausch)+klima
    sparer = w["afd-52.1"] if p == "afd" else 1000
    if p in ("gruene", "fdp"):
        sparer += v.wert(250, 500)
    ertrag = max(0, kapital-100*n*sparer)
    faktor = n
    if p == "afd" and v.stufe >= 0:
        faktor += k
    if n == 2 and not zwei and (p == "linke" or p == "gruene" and v.probe == "Neuehe"):
        faktor = 1
        abzug += 100*(w["linke-12.1"] if p == "linke" else 12348+v.wert(500, 1500))
    ohne_soli = p in ("afd", "union", "fdp") or (v.probe == "Soli" and p == "linke" and not oben)

    def weg(progressiv):
        x = basis+(ertrag if progressiv else 0)-abzug
        def est(grundlage):
            return faktor*tarifteil(grundlage//faktor, p, w, v)
        # Kinderzahlung fließt separat. Familienfreibetrag nur mit Hinzurechnung.
        t = min(est(x), est(x-frei)+12*kg)
        kap = 0 if progressiv else anteil(ertrag, 2500)
        soli = min(55*t//1000, 119*max(0, t-2035000*faktor)//1000)+55*kap//1000
        g = min(t, kredit) if p == "spd" else kredit
        return t, kap, 0 if ohne_soli else soli, -g

    progressiv = weg(True)
    if p in ("linke", "bsw", "spd") or p == "gruene" and v.probe == "Kapital":
        return progressiv
    return min((weg(False), progressiv), key=sum)


def leistungen(h, lohn, kapital, n, k, p, w, v):
    """Monatsrechnung, beide Pfade mit demselben Antrag. Kein Anspruch aus unbekanntem Status."""
    kg = familie(n, k, p, w, v)[0]
    if v.antrag == "fest":
        return kg, None, None, 0, 0, 0
    fordere(h.algii is not None, "Bezugsstatus fehlt")
    beantragt = bool(h.algii) or v.antrag == "alle"
    bedarf = 125000*n+55000*k
    if p == "linke" and n+k == 1:
        bedarf = 100*w["linke-23.1"]
    schon = (1500000 if p == "union" else 4000000)*n
    entzug = 6000
    if p in ("fdp", "union"):
        entzug -= v.wert(1000, 2000)
    # Bei Familien das Zellmittel durch denselben modellierten Anspruch wie im Steuerteil ersetzen.
    rest = h.oeffentlich-h.algii
    if k:
        fordere(h.kindergeld_mittel is not None and h.kindergeld_mittel <= rest, "Kindergeld im Rest")
        rest -= h.kindergeld_mittel
    uv = 0
    if v.probe == "Vorschuss" and n == k == 1:
        quote = {"gruene": 100*w["gruene-z083005.1"], "linke": 5000}.get(p, 10000)
        uv = max(0, 45000-anteil(kg, quote))
    anrechnung = 0 if p == "linke" and v.stufe >= 0 else kg
    sonst = 100*rest+kapital//12+uv+anrechnung
    def anspruch(extra):
        return grundzahlung(bedarf, lohn//12, 0, sonst+extra, 100*h.geld, schon, entzug)
    soll = anspruch(0)
    g = 0
    if p == "gruene" and beantragt and soll and lohn:
        g = min(anteil(lohn//12, 1000), v.wert(5000, 10000))
    if v.probe == "Anrechnung":
        soll = anspruch(g)
    zusatz = 100*w["linke-27.1"]*k if p == "linke" and v.probe == "Zuschlag" and h.algii else 0
    return kg, soll, soll if beantragt else 0, uv, g, zusatz


def konto(h, lohn, kapital, n, k, p, m, v, oben):
    w, s = m.w, m.r.s
    klima = 100*w["linke-4.1"]*(n+k) if p == "linke" and v.stufe >= 0 and v.probe != "Kein Klima" else 0
    est, kap, soli, kredit = steuern(lohn, kapital, n, k, klima, p, w, v, oben)
    kg, soll, bezug, uv, g, zusatz = leistungen(h, lohn, kapital, n, k, p, w, v)
    grenze, freibetrag = s["Grenze"], 0
    if p == "bsw":
        grenze += v.wert(50000, 150000)
        freibetrag = v.wert(10000, 30000)
    personen = 2 if n == 2 and v.probe == "Zwei Löhne" else 1
    basis = max(0, min(grenze, lohn//(12*personen))-freibetrag)
    beitrag = 12*personen*anteil(basis, s["Beitrag_je_Seite"])
    last = vermoegen(100*h.bestand, 0, p, w)
    if p in ("spd", "gruene") and v.probe == "Vermögenstest":
        last = max(0, h.bestand-1000000)
    if v.probe == "Geteilt" and n == 2:
        last = 2*vermoegen(50*h.bestand, 0, p, w)
    posten = dict(Tarif=-est, Kapitalsteuer=-kap, Soli=-soli, Gutschrift=-kredit,
                  Vermögensteuer=-last, Beiträge=-beitrag, Kindergeld=12*kg, Klimageld=klima,
                  Grundzahlung=12*(bezug or 0), Vorschuss=12*uv, Erwerbsgutschrift=12*g,
                  Kinderzuschlag=12*zusatz)
    return posten, None if soll is None else 12*soll


def personen(h):
    return (2 if h.typ.startswith("Paar") else 1), int(h.kinder.rstrip("+"))


def klimabudget(hh, profile, p, erloes=20000):
    """Gemeinsames Erlösszenario. Nur auf der vollständig bekannten Teilpopulation."""
    masse = {}
    schluessel = {}
    for h in hh:
        if profile[h.id]["Lücke"]:
            continue
        anzahl = sum(personen(h))
        masse[h.id] = anzahl*h.gewicht
        # Rein hypothetische Staffel nach Haushaltsnetto pro Kopf.
        stufe = 2 if h.netto <= 1500*anzahl else int(h.netto <= 3000*anzahl)
        schluessel[h.id] = anzahl*(stufe if p == "gruene" else 1)
    kopf = sum(masse.values())
    topf = kopf*erloes
    ziel = anteil(topf, {"fdp": 10000, "gruene": 7500, "union": 2500}.get(p, 0))
    teiler = sum(f*profile[i]["Gewicht"] for i, f in schluessel.items())
    aus = {i: cent(ziel*f, teiler) if ziel else 0 for i, f in schluessel.items()}
    direkt = sum(x*profile[i]["Gewicht"] for i, x in aus.items())
    fordere(abs(direkt-ziel)*2 <= sum(profile[i]["Gewicht"] for i in aus), "Rundung")
    # Bei der Linken steht die feste Bruttozahlung schon in konto().
    if p == "linke":
        direkt = sum(profile[i]["Klimageld"]*profile[i]["Gewicht"] for i in aus)
    return aus, dict(Partei=p, Personenmasse=kopf, Erlös_je_Kopf_EUR=erloes/100,
                     Direkt_je_Kopf_EUR=round(direkt/kopf/100, 4),
                     Rest_je_Kopf_EUR=round((topf-direkt)/kopf/100, 4))


def rechnen(h, p, m, v, oben=False, bonus=0):
    fordere(p in PARTEIEN, "Unbekannte Partei")
    alt = vergleich(h, p, m.w, Probe(bezug={"fest":"fest", "Bezug":"Antrag", "alle":"Voll"}[v.antrag]))
    grund = alt["Lücke"] or ("Kinderzahl offen" if h.kinder == "Anzahl offen" else "")
    z = dict(ID=h.id, Partei=p, Typ=h.typ, Kinder=h.kinder, Gewicht=h.gewicht, Netto=1200*h.netto,
             Vermögen=h.bestand, ALGII=h.algii, Lücke=grund, Bisher=None, Vorteil=None)
    if grund:
        return z
    n, k = personen(h)
    lohn, kapital = alt["Lohn"], 0 if v.probe == "Ohne Ertrag" else alt["Kapital"]
    def paar(brutto):
        a, vorher = konto(h, brutto, kapital, n, k, "", m, v, oben)
        b, nachher = konto(h, brutto, kapital, n, k, p, m, v, oben)
        if p == "spd" and v.stufe > 0 and not a["Soli"]:
            b["Soli"] = 0
        return a, b, vorher, nachher

    a, b, vorher, nachher = paar(lohn)
    if bonus:
        fordere(v.probe == "CO₂-Rückgabe" and p in ("gruene", "fdp", "union"), "Klimabonus doppelt")
        b["Klimageld"] += bonus
    delta = {key: b[key]-a[key] for key in a}
    preis, handel, ust = preise(h, p, m.w, Probe(gastro=v.probe == "Waren",
                                                 weiter=0 if v.probe == "Keine Weitergabe" else 10000))
    if v.probe == "Waren" and k and p in ("linke", "afd"):
        korb = min(3000*k, 100*(h.konsum-h.nahrung-h.wohnen)-50*GASTRO[h.ab])
        neu = m.w["afd-94.2"] if p == "afd" else 7
        endpreis, steuer, netto = konsum(korb, 19, neu, 10000)
        _, davor, erloes = konsum(korb, 19, 19, 0)
        preis += 12*(korb-endpreis)
        handel += 12*(netto-erloes)
        ust += 12*(davor-steuer)
    plus = sum(delta.values())
    z.update(**delta, Lohn=lohn, Kapital=kapital, Anspruch_alt=vorher, Anspruch_neu=nachher,
             Bezug_alt=None if vorher is None else a["Grundzahlung"],
             Bezug_neu=None if nachher is None else b["Grundzahlung"], Preis=preis, Handel=handel,
             Staat=-plus-ust, Bisher=alt["Vorteil"], Nettoänderung=plus, Vorteil=plus+preis,
             Rest=1200*h.rest+plus+preis, Netto_pct=round(100*(plus+preis)/z["Netto"], 4))
    if lohn and not v.probe:
        alt_mehr, neu_mehr, _, _ = paar(lohn+12000)
        z["Mehrnetto_alt"] = 12000+sum(alt_mehr.values())-sum(a.values())
        z["Mehrnetto_neu"] = 12000+sum(neu_mehr.values())-sum(b.values())
    fordere(z["Vorteil"]+handel+z["Staat"] == 0, "Bilanz")
    return z
