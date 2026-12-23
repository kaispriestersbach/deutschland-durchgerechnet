"""Gezielte Gegenrechnungen, bei denen beide Rechtsstände dieselben Fälle sehen."""
from dataclasses import replace
from math import fsum

from .bestand import FAMILIEN, GRENZE, SILC, ZIELE, bestand, momente, referenz, schwellen
from .regeln import BLOECKE, PROGRAMM, Paket, rechnen, fordere
from .vergleich import PARTEIEN, NULL, referenzzeilen

# Einträge mit materiell unterschiedlichen Studien- und Programmregeln.
SCHRITTE = {"afd": ("tarif", "familie", "hilfe"), "bsw": ("familie",), "fdp": ("funk",),
            "union": ("hilfe",), "linke": ("tarif", "hilfe")}


def erwartung(f, m, modus="standard"):
    fix, ansprueche, ag = referenz(f) if m == NULL else rechnen(f, m)
    q = schwellen(ansprueche, modus)
    bezahlt = sum(v*p for v, p in zip(ansprueche, q))
    frei = (m.p("funk") == "afd" or
            m.p("funk") == "fdp" and m.quelle("funk") == PROGRAMM and all(a.ausbildung for a in f.erw))
    funk = 22032*(1-max(q[:2])) if f.wohnung and not frei else 0
    return (sum(fix)+bezahlt-funk)/100


def tausch(h, test):
    f = h.fall
    if test == "einlohn" and len(f.erw) == 2 and all(a.lohn and not a.rente for a in f.erw):
        a, b = f.erw
        return replace(f, erw=(replace(a, lohn=a.lohn+b.lohn), replace(b, lohn=0)))
    if test == "nur_klein" and f.volljaehrig:
        return replace(f, volljaehrig=0)
    if test == "kapital":
        return replace(f, erw=tuple(replace(a, kapital=0) for a in f.erw))
    if test == "vermögen":
        return replace(f, geld=0)
    if test == "miete":
        return replace(f, warm=round(.85*f.warm))
    if test == "spitze" and h.spitze:
        faktor = min(1., 25000000/f.brutto)
        return replace(f, erw=tuple(replace(a, lohn=round(a.lohn*faktor), gewinn=round(a.gewinn*faktor),
                                           kapital=round(a.kapital*faktor)) for a in f.erw))
    if test == "mehrarbeit" and f.erw[0].lohn and not f.erw[0].rente:
        return replace(f, erw=(replace(f.erw[0], lohn=f.erw[0].lohn+120000), *f.erw[1:]))
    return f


def diagnose(daten, tabelle):
    haupt = {r["partei"]: r for r in tabelle if r["gruppe"] == "Gesamt"}
    gesamt = sum(h.w for h in daten)
    beitraege, alternativen, pfade, anreiz = [], [], [], []
    roh = {h.id: h.w for h in bestand(kalibriert=False)}
    fein = bestand(54)
    ohne_silc = bestand(silc=False)
    fordere([h.id for h in daten] == [h.id for h in ohne_silc], "Referenzfälle")
    for p in PARTEIEN:
        m = Paket(p, PROGRAMM)
        start = haupt[p]["saldo"]
        diff = {h.id: erwartung(h.fall, m)-erwartung(h.fall, NULL) for h in daten}
        def mittel(paket):
            return fsum(h.w*(erwartung(h.fall, paket)-erwartung(h.fall, NULL)) for h in daten)/gesamt
        fordere(abs(fsum(h.w*diff[h.id] for h in daten)/gesamt-start) < 1e-6,
                "Abweichung bei getrennt integrierten Leistungen")
        stand = haupt[p]["nachbau"]
        pfad = ()
        for schritt in SCHRITTE.get(p, ()):
            pfad += (schritt,)
            wert = mittel(replace(m, programmteile=pfad))
            pfade.append(dict(partei=p, block=schritt, vorher=stand, nachher=wert, beitrag=wert-stand))
            stand = wert
        fordere(abs(stand-start) < 1e-6, "Auslegungen nicht vollständig übergeleitet")
        for k in BLOECKE:
            allein = mittel(replace(m, aktiv=(k,)))
            ohne = mittel(replace(m, aktiv=tuple(b for b in BLOECKE if b != k)))
            beitraege.append(dict(partei=p, block=k, allein=allein, ohne=ohne,
                                  paket=start, beitrag=start-ohne))
        for test in ("voll", "ohne_hilfe", "einlohn", "nur_klein", "kapital", "vermögen", "miete", "spitze",
                     "gewicht", "ohne_silc", "fein", "rentensatz", "gerade", "getrennt"):
            if test == "gerade" and p != "linke" or test == "getrennt" and p != "fdp":
                continue
            if test == "gewicht":
                wert = fsum(roh[h.id]*diff[h.id] for h in daten)/gesamt
            elif test == "ohne_silc":
                wert = fsum(h.w*diff[h.id] for h in ohne_silc)/gesamt
            elif test == "fein":
                wert = fsum(h.w*(erwartung(h.fall, m)-erwartung(h.fall, NULL)) for h in fein)/gesamt
            elif test in ("getrennt", "gerade"):
                wert = mittel(replace(m, gerade=test == "gerade",
                                      zugang="getrennt" if test == "getrennt" else "normal"))
            elif test in ("voll", "ohne_hilfe", "rentensatz"):
                modus = "voll" if test == "voll" else "standard"
                def rechnen_mit(option):
                    if test == "rentensatz":
                        return replace(option, rentenquote=8350)
                    if test == "ohne_hilfe":
                        return replace(option, zugang="ohne")
                    return option
                vor, nach = rechnen_mit(NULL), rechnen_mit(m)
                wert = fsum(h.w*(erwartung(h.fall, nach, modus)-erwartung(h.fall, vor, modus))
                            for h in daten)/gesamt
            else:
                def ersatz(h):
                    x = tausch(h, test)
                    return diff[h.id] if x is h.fall else erwartung(x, m)-erwartung(x, NULL)
                wert = fsum(h.w*ersatz(h) for h in daten)/gesamt
            alternativen.append(dict(partei=p, test=test, standard=start, variante=wert,
                                     aenderung=wert-start))
        varianten = {}
        if p == "gruene":
            varianten = {"kapital_sv": replace(m, kapital_sv_frei=100000),
                         "kapital_sv_hoch": replace(m, kapital_sv_frei=667200),
                         "neue_ehen": replace(m, neue_ehen=True)}
        elif p == "spd":
            varianten = {"umwandlung": replace(m, mini_uebergang=True)}
        for test, option in varianten.items():
            wert = mittel(option)
            alternativen.append(dict(partei=p, test=test, standard=start, variante=wert,
                                     aenderung=wert-start))
        if p == "linke":
            # 18–24-Jährige mit Anspruch und einem Elternteil. Der Status fehlt.
            # Für die Probe dieselbe Bezugsannahme wie für Minderjährige verwenden.
            def mehr(h):
                f = h.fall
                if not f.volljaehrig or len(f.erw) != 1:
                    return 0.
                v = replace(f, vorschuss=True)
                return .38*(erwartung(v, replace(m, vorschuss_volljaehrig=True))-erwartung(v, m))
            d = fsum(h.w*mehr(h) for h in daten)/gesamt
            alternativen.append(dict(partei=p, test="vorschuss", standard=start, variante=start+d,
                                     aenderung=d))
        for h in daten:
            f = tausch(h, "mehrarbeit")
            if f is h.fall:
                continue
            vor = 1200+erwartung(f, NULL)-erwartung(h.fall, NULL)
            nach = 1200+erwartung(f, m)-erwartung(h.fall, m)
            anreiz.append(dict(partei=p, id=h.id, typ=f.typ, mio=h.w, netto_alt=vor, netto_neu=nach,
                               grenzlast_alt=100-vor/12, grenzlast_neu=100-nach/12))
    return beitraege, alternativen, pfade, anreiz


def kalibrierung(daten, sozial):
    def werte(profil):
        result = {f"{n} Erw. {k} Kinder {('Ehe' if e else 'ohne Ehe')} Mio.":
                  sum(h.w for h in profil if h.gruppe == g) for g in FAMILIEN for n, k, e in (g,)}
        for name, spalte in zip({**ZIELE, **SILC}, zip(*map(momente, profil))):
            result[name] = sum(h.w*v for h, v in zip(profil, spalte))
        return result
    vorher, nachher = werte(bestand(kalibriert=False)), werte(daten)
    ziele = [*FAMILIEN.values(), *ZIELE.values(), *SILC.values()]
    ohne_silc = werte(bestand(silc=False))
    for name, ziel in zip(nachher, ziele):
        fordere(abs(nachher[name]/ziel-1) < 1e-8, name)
        yield dict(merkmal=name, ziel=ziel, vorher=vorher[name], ohne_silc=ohne_silc[name],
                   modell=nachher[name], art="Kalibrierung")
    zeilen = list(referenzzeilen(daten))
    wg = sum(z.w*z.konto[9] for z in zeilen)/1.3/1200
    kg = sum(z.w*z.konto[5] for z in zeilen)/1e5
    # Verteilungstiefe unter der amtlichen Grenze bleibt außerhalb der Anpassung.
    def luecke(kinder):
        paare = sorted((z.netto/z.h.fall.skala/100,
                        z.w*(len(z.h.fall.alter)+(0 if kinder else len(z.h.fall.erw))))
                       for z in zeilen if z.netto < round(GRENZE*100*z.h.fall.skala))
        rest = sum(w for _, w in paare)/2
        for netto, w in paare:
            rest -= w
            if rest <= 0:
                return 100*(1-netto/GRENZE)
        raise ValueError("Keine Haushalte unter der Schwelle")
    for name, ziel, modell in (("Wohngeld € monatlich", 296, wg),
                               ("Kindergeld Mrd. €", 55.32395, kg),
                               ("Gini-Index", 30.1, 100*sozial["gini"]),
                               ("Relative Armutslücke %", 21.7, luecke(False)),
                               ("Relative Armutslücke Minderjährige %", 19.2, luecke(True))):
        yield dict(merkmal=name, ziel=ziel, vorher="", modell=modell, art="Vergleich")


def gewichtung(daten, einzel):
    """Über identische Teilfälle die beiden zusätzlichen Verteilungsauflagen prüfen."""
    original = {h.id: h.w for h in daten}
    for variante, population in (("ohne_silc", bestand(silc=False)), ("standard", daten),
                                 ("tiefe", bestand(tiefe=True))):
        faktor = {h.id: h.w/original[h.id] for h in population}
        fordere(len(faktor) == len(original), "Fehlende Gewichte")
        gesamt = fsum(h.w for h in population)
        konzentration = gesamt**2/fsum(h.w**2 for h in population)
        maximum = max(h.w for h in population)
        for p in PARTEIEN:
            teile = [(r, r["mio"]*faktor[r["id"]]) for r in einzel if r["partei"] == p]
            fordere(abs(fsum(w for _, w in teile)-gesamt) < 1e-8, "Antragsgewichte")
            def summe(k):
                return fsum(r[k]*w for r, w in teile)
            yield dict(partei=p, variante=variante, saldo=summe("saldo")/gesamt,
                       nachbau=summe("nachbau")/gesamt, staat=summe("staat")/1000,
                       max_mio=maximum, effektiv=konzentration, max_faktor=max(faktor.values()))
