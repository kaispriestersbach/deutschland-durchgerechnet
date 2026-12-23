"""Besetzung der unteren Einkommensgruppen und Abgleich vor jeder Reform."""
from dataclasses import replace
from functools import lru_cache
from math import fsum

from ..bestand import (FAMILIEN, GRENZE, KINDER, MENSCHEN, SILC, ZIELE, bestand,
                       momente, referenz, reihe)
from ..regeln import auszahlen, fordere, rechnen
from ..vergleich import NULL
from .antrag import STANDARD
from .gewichte import kalibrieren

WOHN = 1.332365
GS = .764065
KIZ = .563655
WG_MITTEL = 296
VOLUMEN = {"Wohngeld Mrd. €": WOHN*WG_MITTEL*12/1000}
# Einheit der absoluten Werte ist Mio. oder Mrd. Euro.
GRUND = {**ZIELE, "Wohngeld Mio.": WOHN, "Grundsicherung Alter Personen Mio.": GS, **SILC,
         "SGB II Alleinerziehende Mio.": .509101,
         "SGB II Singles Mio.": 1.620716,
         "Wohngeld eine Person Mio.": .739190,
         "Wohngeld zwei Personen Mio.": .177545,
         "Wohngeld drei Personen Mio.": .102385,
         "Wohngeld vier Personen Mio.": .139935,
         "Minderjährige in SGB II Mio.": 1.750005,
         "Kinderzuschlag Empfänger Mio.": KIZ}
# Eurostat, ilc_di04 und ilc_li03. Personen, keine Haushaltsanteile.
# Median, Anteil unter 60 %, Mittel, Anteile unter 40, 50 und 70 % zum Abgleich.
TYPEN = {"Eineltern": (21745, .289, 23779, .086, .163, .421),
         "Paar1": (33525, .088, 38405, .027, .052, .137),
         "Paar2": (31328, .095, 35839, .028, .052, .156),
         "Paar3+": (23640, .237, 27789, .062, .133, .373)}


def haushalt(n, k):
    if not k:
        return ""
    return "Eineltern" if n == 1 else ("Paar1" if k == 1 else "Paar2" if k == 2 else "Paar3+")


TYPZIELE = {}
for typ, (_, quote, *_) in TYPEN.items():
    masse = fsum((n+k)*v for (n, k, _), v in FAMILIEN.items() if haushalt(n, k) == typ)
    TYPZIELE[typ+" unter 60 % Mio."] = masse*quote
    TYPZIELE[typ+" unter Typmedian Mio."] = masse*.5
# ilc_li02 und ilc_li03, MED_EI, B_40 und B_50.
RAND = {"Unter 40 % Mio.": MENSCHEN*.047, "Minderjährige unter 40 % Mio.": KINDER*.046,
        "Unter 50 % Mio.": MENSCHEN*.098, "Minderjährige unter 50 % Mio.": KINDER*.089}
TIEFE = {"Unter 78,3 % der Grenze Mio.": MENSCHEN*.161/2,
         "Minderjährige unter 80,8 % der Grenze Mio.": KINDER*.160/2}


def streuen(daten):
    """Teilprofile erben die Masse, den Erwerbstyp und das Vermögensband der Elternzelle."""
    for i, h in enumerate(daten, 1):
        f = h.fall
        if not f.alter or h.spitze or f.brutto > 2889000*f.skala:
            yield h
            continue
        # Drei Stützstellen je Ausgangsfall. Kalt-/Warmverhältnis bleibt erhalten.
        wechsel = 1 if reihe(i, 67) < .5 else -1
        for richtung, anteil in ((0, .50), (-1, .25), (1, .25)):
            if not richtung:
                yield replace(h, w=h.w*anteil)
                continue
            def lohn(x):
                return x+richtung*round(x*.25)
            erw = tuple(replace(a, lohn=lohn(a.lohn), gewinn=lohn(a.gewinn)) for a in f.erw)
            neu = replace(f, erw=erw, warm=f.warm+wechsel*richtung*round(f.warm*.30))
            yield replace(h, fall=neu, id=h.id+("a" if richtung < 0 else "b"), w=h.w*anteil)


def merkmale(h, modell, *, basis=NULL):
    """Nur Ausgangsrecht. Zahlungen von WG und KiZ können einzeln auftreten."""
    f = h.fall
    n, k = len(f.erw), len(f.alter)
    rechnung = referenz(f) if basis is NULL else rechnen(f, basis)
    bg, gs, wg, kiz = modell.quoten(f, basis, rechnung[1])
    typ = haushalt(n, k)
    median = TYPEN[typ][0] if typ else 0
    arm = kind = halb = tief = kind_tief = unter_typ = unter40 = unter50 = 0.
    for a, b, bezug in modell(f, basis, rechnung[1]):
        netto = f.brutto+sum(auszahlen(f, basis, rechnung, bezug)[0])
        def unter(schwelle):
            return b-a if netto < round(schwelle*100*f.skala) else 0.
        arm += (n+k)*unter(GRENZE)
        kind += k*unter(GRENZE)
        halb += (n+k)*unter(GRENZE/.6)
        unter_typ += (n+k)*unter(median)
        unter40 += unter(GRENZE*2/3)
        unter50 += unter(GRENZE*5/6)
        tief += (n+k)*unter(GRENZE*.783)
        kind_tief += k*unter(GRENZE*.808)
    x = momente(h, silc=False)
    return (*x[:6], bg, bg*bool(k), gs*n, wg, kiz*rechnung[1][3]/1e5,
            *x[11:], arm, kind, halb, bg*(n == 1 and k > 0), bg*(n == 1 and k == 0),
            wg*(n+k == 1), wg*(n+k == 2), wg*(n+k == 3), wg*(n+k == 4),
            k*bg, kiz, *(v*(typ == t) for t in TYPEN for v in (arm, unter_typ)),
            (n+k)*unter40, k*unter40, (n+k)*unter50, k*unter50,
            tief, kind_tief, wg*rechnung[1][2]/1e5)


@lru_cache(None)
def population(modell, tiefe=False, streuung=True, volumen=True, rand=True, typen=True,
               *, summieren=fsum):
    roh = bestand(kalibriert=False, summieren=summieren)
    if streuung:
        roh = tuple(streuen(roh))
    ziele = {**GRUND, **(TYPZIELE if typen else {}), **(RAND if rand else {}),
             **(TIEFE if tiefe else {})}
    if volumen:
        ziele.update(VOLUMEN)
    auswahl = [i for i, k in enumerate({**GRUND, **TYPZIELE, **RAND, **TIEFE, **VOLUMEN}) if k in ziele]
    x = [tuple(row[i] for i in auswahl) for row in (merkmale(h, modell) for h in roh)]
    daten = kalibrieren(roh, x, list(ziele.values()))
    fordere(len(set(h.id for h in daten)) == len(daten), "Doppelte Profile")
    for spalte, ziel in zip(zip(*x), ziele.values()):
        fordere(abs(fsum(v*h.w for h, v in zip(daten, spalte))-ziel) < 1e-7, "Randbedingung")
    return daten


@lru_cache(None)
def antragsmodell(tiefe=False, streuung=True, rand=True, typen=True, *, summieren=fsum):
    """Wohngeldkurve aus Fallzahl und mittlerem Monatsbetrag auf dem Vorlauf."""
    vorlauf = population(STANDARD, tiefe, streuung, volumen=False, rand=rand, typen=typen,
                        summieren=summieren)
    anspruch = [(h.w, referenz(h.fall)[1][2]/1200) for h in vorlauf if referenz(h.fall)[1][2]]
    masse = fsum(w for w, x in anspruch)
    potenzial = fsum(w*x for w, x in anspruch)
    faktor = fsum(w*x/(x+220) for w, x in anspruch)
    wechsel = fsum(w*x*x/(x+220) for w, x in anspruch)
    b = WOHN*(WG_MITTEL-potenzial/masse)/(wechsel-faktor*potenzial/masse)
    a = (WOHN-b*faktor)/masse
    return replace(STANDARD, wg_basis=a, wg_anstieg=b)
