"""Überprüfbare Ränder, nicht zur Anpassung benutzte Verteilungen und Spitzengruppen."""
from collections import defaultdict
from math import fsum

from ..bestand import PHF, referenz
from ..bezug.kontrolle import quantil
from ..regeln import fordere
from ..vergleich import PARTEIEN, referenzzeilen
from .modell import BERUFE, FZ, MASSE, P, PHF23, RASTER, WZ, antragsmodell, status
from .steuerfall import INDEX, STEUER, basis, kapital, klasse

BAENDER = ("0–20", "20–40", "40–60", "60–80", "80–90", "90–100")
OBEN = {"Brutto10": .10, "Brutto1": .01, "Brutto01": .001}


def netto(h, alt):
    # Der vorherige Lauf enthielt nur das PHF-Band, keinen individuellen Nettobestand.
    return PHF[h.rang]["Nettovermögen"] if alt else RASTER[h.rang].netto


def band(h, alt):
    return h.rang if alt else RASTER[h.rang].gruppe


def anteile(daten, key, grenzen):
    """Schneide Gewichte an den Ranggrenzen, gleiche Werte immer proportional."""
    gruppen = defaultdict(list)
    for h in daten:
        gruppen[key(h)].append(h)
    masse = fsum(h.w for h in daten)
    kum = 0.
    teile = [dict() for _ in grenzen]
    for _, zeilen in sorted(gruppen.items()):
        gewicht = fsum(h.w for h in zeilen)
        start = 0.
        for ziel, gruppe in zip(grenzen, teile):
            q = min(1., max(0., (ziel*masse-kum)/gewicht))
            if q > start:
                gruppe.update({h.id: q-start for h in zeilen})
            start = q
        kum += gewicht
    return teile


def mittel(faelle, wert):
    w = fsum(w for h, w in faelle)
    return fsum(w*wert(h) for h, w in faelle)/w


def verteilung(daten, alt):
    gruppen = anteile(daten, lambda h: h.fall.brutto, (.2, .4, .6, .8, .9, 1.))
    for i, gruppe in enumerate(gruppen):
        sub = [(h, h.w*gruppe[h.id]) for h in daten if h.id in gruppe]
        reich = [(h, h.w) for h in daten if band(h, alt) == i]
        fordere(abs(fsum(w for _, w in sub)-MASSE*P[i]) < 1e-8, "Einkommensband")
        if not alt:
            fordere(abs(fsum(w for _, w in reich)-MASSE*P[i]) < 1e-8, "Vermögensband")
        yield dict(gruppe=BAENDER[i], netto_vermoegen=mittel(sub, lambda h: netto(h, alt)),
                   median_vermoegen=quantil([(netto(h, alt), w) for h, w in sub], .5),
                   finanz=mittel(sub, lambda h: h.fall.geld/100),
                   median_finanz=quantil([(h.fall.geld/100, w) for h, w in sub], .5),
                   kapital=mittel(sub, lambda h: kapital(h.fall)/100),
                   brutto_nach_vermoegen=mittel(reich, lambda h: h.fall.brutto/100),
                   median_brutto=quantil([(h.fall.brutto/100, w) for h, w in reich], .5),
                   finanz_nach_vermoegen=mittel(reich, lambda h: h.fall.geld/100))


def abgleich(alt, neu):
    for i, (a, b, r) in enumerate(zip(verteilung(alt, True), verteilung(neu, False), PHF23)):
        for k, original, ziel in (
            ("netto_vermoegen", r["Vermögen_nach_Brutto"], WZ[i]),
            ("finanz", r["Finanz_nach_Brutto"], FZ[i]),
            ("finanz_nach_vermoegen", r["Finanz"]*r["Finanzquote"]/100, r["Finanz"]*r["Finanzquote"]/100),
            ("median_vermoegen", r["Median_Vermögen"], None),
            ("median_finanz", r["Median_Finanz"], None),
            ("brutto_nach_vermoegen", r["Brutto_nach_Vermögen"], None),
            ("median_brutto", r["Median_Brutto"], None),
            ("kapital", None, None),
        ):
            if ziel is not None:
                fordere(abs(b[k]-ziel) < .01, "PHF-Bedingung "+k)
            yield dict(gruppe=b["gruppe"], merkmal=k, vorher=a[k], neu=b[k],
                       phf=original, ziel=ziel, art="Ziel" if ziel is not None else
                       ("Kontrolle" if original else "Diagnose"))
    for s, ziel in BERUFE.items():
        def gruppe(d, vor):
            return mittel([(h, h.w) for h in d if status(h.fall) == s], lambda h: netto(h, vor))
        x = gruppe(neu, False)
        fordere(abs(x-ziel) < .01, "PHF-Status")
        yield dict(gruppe=s, merkmal="netto_vermoegen", vorher=gruppe(alt, True), neu=x,
                   phf=ziel, ziel=ziel, art="Ziel")


def steuerklassen(daten, index=INDEX, niveau=1.):
    for r in STEUER:
        d = [h for h in daten if h.spitze and h.zelle == klasse(r)]
        def total(wert):
            return fsum(h.w*wert(h.fall) for h in d)*1e6
        anzahl = total(lambda f: 1)
        betrag = total(basis)/100
        anteil = total(lambda f: sum(a.lohn for a in f.erw))/total(lambda f: f.brutto-kapital(f))
        zahl = total(lambda f: bool(kapital(f)))
        steuer = -total(lambda f: referenz(f)[0][1])/100
        fordere(abs(anzahl-r["Fälle"]) < 1e-6 and abs(zahl-r["Kapitalfälle"]) < 1e-6, "Steuerfallzahl")
        fordere(abs(betrag-r["ZVE"]*index) < anzahl*.006, "Klassenbetrag")
        fordere(abs(anteil-r["Lohn"]/r["Summe"]) < 1e-9, "Lohnanteil")
        fordere(abs(steuer-r["Steuer32d"]*index*niveau) < zahl*.007, "Kapitalsteuer")
        sub = [(h, h.w) for h in d]
        yield dict(klasse=klasse(r), anzahl=anzahl, zve_mrd=betrag/1e9,
                   lohn_prozent=100*anteil, kapitalfaelle=zahl, steuer32d_mio=steuer/1e6,
                   vermoegen=mittel(sub, lambda h: netto(h, False)),
                   finanz=mittel(sub, lambda h: h.fall.geld/100),
                   kapital=mittel(sub, lambda h: kapital(h.fall)/100))


def spitze(daten, alt):
    for name, p in OBEN.items():
        oben = anteile(daten, lambda h: h.fall.brutto, (1-p, 1.))[-1]
        sub = [(h, h.w*oben[h.id]) for h in daten if h.id in oben]
        fordere(abs(fsum(w for h, w in sub)-MASSE*p) < 1e-8, "Spitzenmasse")
        yield name, sub
    yield "Steuer", [(h, h.w) for h in daten if h.spitze]
    yield "Vermoegen10", [(h, h.w) for h in daten if band(h, alt) == 5]


def rand(alt, neu):
    for stand, daten in (("vorher", alt), ("neu", neu)):
        vor = stand == "vorher"
        for name, sub in spitze(daten, vor):
            yield dict(stand=stand, gruppe=name, gewicht=fsum(w for h, w in sub),
                       ab=min(h.fall.brutto for h, w in sub)/100,
                       brutto=mittel(sub, lambda h: h.fall.brutto/100),
                       vermoegen=mittel(sub, lambda h: netto(h, vor)),
                       finanz=mittel(sub, lambda h: h.fall.geld/100),
                       kapital=mittel(sub, lambda h: kapital(h.fall)/100),
                       vermoegend=100*mittel(sub, lambda h: band(h, vor) == 5),
                       anteil_kapital=100*fsum(w*kapital(h.fall) for h, w in sub)
                       /fsum(h.w*kapital(h.fall) for h in daten))


def kontrolle(daten, alt):
    """Eurostat-Querschnitt ohne Äquivalenzgewicht. Eurostat gewichtet nach dem Matching."""
    zeilen = list(referenzzeilen(daten, antragsmodell()))
    # Eine Profil-ID kann mehrere Bezugszustände haben. Netto-Rang direkt auf diesen Teilmassen.
    rest = MASSE*.1
    reich = volumen = 0.
    gruppen = defaultdict(list)
    for z in zeilen:
        gruppen[z.netto].append(z)
    for _, teil in sorted(gruppen.items(), reverse=True):
        w = fsum(z.w for z in teil)
        q = min(1., rest/w)
        reich += q*fsum(z.w for z in teil if band(z.h, alt) == 5)
        volumen += q*fsum(z.w*netto(z.h, alt) for z in teil)
        rest -= q*w
        if rest <= 1e-10:
            break
    return dict(stand="vorher" if alt else "neu", beide_prozent=100*reich/MASSE,
                anteil_vermoegen=100*volumen/fsum(h.w*netto(h, alt) for h in daten),
                kapital_mrd=fsum(h.w*kapital(h.fall) for h in daten)/1e5,
                steuer_mrd=-fsum(h.w*referenz(h.fall)[0][1] for h in daten)/1e5,
                effektiv=MASSE**2/fsum(h.w*h.w for h in daten),
                max_mio=max(h.w for h in daten))


def gruppeneffekt(alt, neu, einzel_alt, einzel_neu):
    for stand, daten, einzel in (("vorher", alt, einzel_alt), ("neu", neu, einzel_neu)):
        gruppen = list(spitze(daten, stand == "vorher"))
        for p in PARTEIEN:
            betrag = defaultdict(float)
            for r in einzel:
                if r["partei"] == p:
                    betrag[r["id"]] += r["mio"]*r["saldo"]
            for name, sub in gruppen:
                x = mittel(sub, lambda h: betrag[h.id]/h.w)
                yield dict(stand=stand, partei=p, gruppe=name, saldo=x,
                           beitrag=x*fsum(w for h, w in sub)/MASSE)


def silc(daten, stand):
    """Personen nach Nettoäquivalenzeinkommen. Eurostat ilc_di01."""
    paare = [(z.netto/100/z.h.fall.skala, z.w*(len(z.h.fall.erw)+len(z.h.fall.alter)))
             for z in referenzzeilen(daten, antragsmodell())]
    masse = fsum(n for _, n in paare)
    total = fsum(v*n for v, n in paare)
    for rang, grenze, anteil in ((90, 54971, 23.9), (95, 67391, 14.9), (99, 111693, 5.1)):
        rest = masse*(1-rang/100)
        oben = 0.
        for v, n in sorted(paare, reverse=True):
            oben += min(rest, n)*v
            rest -= min(rest, n)
            if rest <= 1e-10:
                break
        quote = fsum(n for v, n in paare if v > grenze)*100/masse
        if stand == "befragung":
            fordere(abs(quote-(100-rang)) < 1e-6 and
                    (rang == 95 or abs(100*oben/total-anteil) < 1e-6), "SILC-Oberrand")
        yield dict(stand=stand, rang=rang, grenze_silc=grenze, grenze_modell=quantil(paare, rang/100),
                   prozent_ueber_silc=quote, anteil_silc=anteil, anteil_modell=100*oben/total,
                   steuerfaelle=fsum(h.w*1e6 for h in daten if h.spitze),
                   zve_mrd=fsum(h.w*basis(h.fall)/1e5 for h in daten if h.spitze))


def kreuztabelle(alt, neu, befragung):
    """Verteilung der Vermögensgruppen je Bruttogruppe. Obere Teilgruppen überlappen."""
    for stand, daten in (("vorher", alt), ("neu", neu), ("befragung", befragung)):
        vor = stand == "vorher"
        schnitte = anteile(daten, lambda h: h.fall.brutto, (.2, .4, .6, .8, .9, 1.))
        gruppen = {k: [(h, h.w*z[h.id]) for h in daten if h.id in z]
                   for k, z in zip(BAENDER, schnitte)}
        gruppen.update({k: v for k, v in spitze(daten, vor)
                        if k in ("Brutto1", "Brutto01", "Steuer")})
        for name, faelle in gruppen.items():
            total = fsum(w for _, w in faelle)
            for i, vermoegen in enumerate(BAENDER):
                w = fsum(w for h, w in faelle if band(h, vor) == i)
                yield dict(stand=stand, brutto=name, vermoegen=vermoegen,
                           gewicht_mio=w, prozent_der_gruppe=100*w/total,
                           prozent_gesamt=100*w/MASSE)
