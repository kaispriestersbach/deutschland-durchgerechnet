"""Rekonstruktion der beiden angeglichenen Varianten für die Alleinerziehenden im Raster."""
import argparse
from collections import Counter
import csv
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING
import json
from pathlib import Path

from . import budgetabgleich as b, kizpruefung, steuerabgleich, zusammenspiel


def runden(x, stellen=2):
    return D(x).quantize(D(1).scaleb(-stellen), rounding=ROUND_HALF_UP)


def cent(x):
    return int(100*runden(runden(x, 9)))


def mitte(x):
    return (D(x)/10).to_integral_value(rounding=ROUND_CEILING)*10-5


def wohngeld(alt, m, y, *, miete=False, einkommen=False, stetig=False):
    """Schalter aktivieren jeweils die externe Konvention. Beträge in Euro."""
    if alt and not miete:
        m = mitte(m)
    if not einkommen:
        y = mitte(runden(y)) if alt else max(D(679), runden(y))
    if alt:
        faktor, a, b1, c = map(D, ("1.08", ".057", ".0005761", ".00006431"))
    else:
        faktor, a, b1, c = map(D, ("1.15", ".03", ".00044", ".000103"))
    def zwischen(x):
        return x if stetig else runden(x, 10)
    abzug = zwischen(zwischen(a+b1*m+c*y)*y)
    roh = zwischen(faktor*(m-abzug))
    betrag = roh if stetig else runden(roh, 0)
    return dict(m=m, y=y, roh=roh, wg=betrag if betrag >= 10 else D(0))


def rechnung(f, steuer, *, lohnsteuer, extern=False, gleitend=False, wg=False, miete=False,
             einkommen=False, stetig=False, basis_genau=False,
             steuer_genau=False, sv_genau=False):
    """Nur vier Reihen mit einem vierjährigen Kind und einem regulären Arbeitsverhältnis."""
    alt = f.jahr == 2015
    if (f.typ != "ein_elternteil" or f.stufe != 3 or len(f.jobs) != 1
            or type(f.jobs[0]) is not int or f.jobs[0] % 1000 or not 86000 <= f.jobs[0] <= 350000
            or (f.jahr, f.monat) not in ((2015, 9), (2016, 7))
            or f.kalt not in (25000, 40200 if alt else 47300)
            or f.warm != f.kalt+(8500 if alt else 9000)
            or type(lohnsteuer) is not bool
            or not isinstance(steuer, D) or not steuer.is_finite() or steuer < 0):
        raise ValueError("Nur Alleinerziehendenraster und rekonstruierte externe Steuer in Euro")
    g, m, w = (D(x)/100 for x in (f.jobs[0], f.kalt, f.warm))
    sv = [g*s/100000 for s in (7300, 900 if alt else 1100, 1175, 9350, 1500)]
    abzug = steuer if extern or steuer_genau else runden(steuer)
    beitraege = sum(sv) if extern or sv_genau else sum(map(runden, sv))
    netto = g-abzug-beitraege
    frei = 100+min(g-100, 900)/D(5)+max(0, min(g-1000, 500))/D(10)
    anrechnung = netto-frei
    eltern = D(399 if alt else 404)*136/100
    basis = eltern+w*(7675 if alt else 7664)/10000
    if not (extern or basis_genau):
        basis = runden(basis)
    maximum = 140 if alt else 160
    ueber = max(D(0), anrechnung-basis)
    minderung = ueber/2 if extern or gleitend else (ueber//10)*5
    kiz = maximum-minderung if ueber <= maximum else D(0)
    # Bei allen Zeilen mit ausgezahltem Wohngeld gilt der 30-Prozent-Abzug.
    steuerpflicht = steuer > 0 if extern or wg or einkommen else lohnsteuer
    y = ((g*12-1000)*(70 if steuerpflicht else 80)/100-(600 if alt else 1320))/12
    wohn = wohngeld(alt, m, y, miete=extern or wg or miete,
                    einkommen=extern or wg or einkommen, stetig=extern or wg or stetig)
    kg = 188 if alt else 190
    alg = eltern+(234 if alt else 237)+w-anrechnung-(184 if alt and not extern else kg)
    if alg > kiz+wohn["wg"]:
        kiz = wohn["wg"] = D(0)
    else:
        alg = D(0)
    budget = netto+kg+alg+kiz+wohn["wg"]-w
    return dict(**wohn, steuer=abzug, sv=beitraege, basis=basis, anrechnung=anrechnung,
                kiz=kiz, alg=alg, budget=budget)


VARIANTEN = dict(projekt={}, extern=dict(extern=True), kiz=dict(gleitend=True),
                 wg=dict(wg=True), beide=dict(gleitend=True, wg=True),
                 nur_miete=dict(miete=True), nur_einkommen=dict(einkommen=True),
                 nur_auszahlung=dict(stetig=True),
                 beide_basis=dict(gleitend=True, wg=True, basis_genau=True),
                 beide_steuer=dict(gleitend=True, wg=True, steuer_genau=True),
                 beide_sv=dict(gleitend=True, wg=True, sv_genau=True))


def raster():
    daten = {}
    for i, (art, f) in b.panel().items():
        if art == "raster" and f.typ == "ein_elternteil":
            stufen, werte = steuerabgleich.rechnung(f)
            daten[i] = f, {k: rechnung(f, werte["ils_tax"], lohnsteuer=stufen["monat"] > 0, **kw)
                           for k, kw in VARIANTEN.items()}
    return daten


def kontrollieren(daten, quelle, kiz):
    """Vergleich gegen die Verbundrechnung und ungerundete externe Haushaltskonten."""
    zeilen = zusammenspiel.zeilen(quelle, kiz)
    paare = zusammenspiel.pruefen(zeilen, "neu", "angeglichen")["paare"]
    original = zusammenspiel.beitrag(zeilen, paare)
    referenz = {r["id"]: r for r in zeilen if r["typ"] == "ein_elternteil"}
    if set(referenz) != set(daten):
        raise ValueError("Unvollständige Rasterreihen")
    for jahr, stufe, teil in kizpruefung.gruppen():
        with (kiz/f"{jahr}-{int(stufe)}-beides.tsv").open(encoding="utf-8") as datei:
            tabelle = b.summieren(teil, csv.DictReader(datei, delimiter="\t"))
        for i in referenz.keys() & teil.keys():
            f, v = daten[i]
            p, e = v["projekt"], v["extern"]
            r, t = referenz[i], tabelle[i]
            soll = dict(steuer=t["ils_tax"], sv=t["ils_sicdy"], kiz=t["bchot_s"],
                        wg=t["bho00_s"], alg=t["bunnc_s"]+t["bsaot_s"],
                        budget=t["ils_dispy"]-D(f.warm)/100, basis=t["temp_77_s"]-(140 if jahr == 2015 else 160))
            if (any(abs(e[k]-x) > D("1e-9") for k, x in soll.items())
                    or any(cent(p[k]) != r[k+"_neu"] for k in ("wg", "kiz", "alg"))
                    or cent(p["budget"]) != r["neu"] or cent(p["anrechnung"]) != r["nach"]):
                raise ValueError(f"Rekonstruktion widerspricht Fall {i}")
    return original


def zerlegen(von, bis, daten):
    f, a = daten[von]
    g, z = daten[bis]
    if f._replace(jobs=(f.jobs[0]+1000,)) != g:
        raise ValueError("Kein Nachbarschritt derselben Reihe")
    def delta(modell, posten):
        return cent(z[modell][posten])-cent(a[modell][posten])
    schritt = {k: delta(k, "budget") for k in VARIANTEN}
    p, e = schritt["projekt"], schritt["extern"]
    if p*e >= 0:
        return None
    d = {k: delta("projekt", k)-delta("extern", k) for k in ("wg", "kiz", "alg")}
    # Einzeln gerundete Beträge ergeben nicht immer die gerundete Summe.
    sv = delta("extern", "sv")-delta("projekt", "sv")
    def rundungsdifferenz(x):
        t = x["extern"]
        teile = ("wg", "kiz", "alg", "steuer", "sv")
        vorzeichen = (1, 1, 1, -1, -1)
        return sum(s*cent(t[k]) for k, s in zip(teile, vorzeichen))-cent(
            sum(s*t[k] for k, s in zip(teile, vorzeichen)))
    rundung = rundungsdifferenz(z)-rundungsdifferenz(a)
    if p-e != sum(d.values())+sv+rundung:
        raise ArithmeticError("Ungeschlossene Budgetdifferenz")
    passend = [k for k in ("kiz", "wg") if schritt[k]*e > 0]
    return dict(von=von, bis=bis, jahr=f.jahr, kalt_cent=f.kalt, brutto_cent=f.jobs[0],
                projekt_cent=p, extern_cent=e, beitraege_cent=d, rest_cent=sv+rundung,
                sv_cent=sv, summenrundung_cent=rundung, varianten_cent=schritt,
                einzeln="+".join(passend) or "keine")


def bilanz(daten, original=None):
    if len(daten) != 1060:
        raise ValueError("Vier vollständige Reihen erforderlich")
    faelle = []
    for i, (f, _) in daten.items():
        if f.jobs[0] < 350000:
            fall = zerlegen(i, i+1, daten)
            if fall:
                faelle.append(fall)
    if original is not None:
        keys = ("von", "bis", "projekt_cent", "extern_cent", "beitraege_cent", "rest_cent")
        def auszug(zeilen):
            return [{k: z[k] for k in keys} for z in zeilen]
        if auszug(faelle) != auszug(original):
            raise ValueError("Abweichende Zerlegung gegenüber dem gesamten Elternraster")
    return dict(freigabe=False, empirisch=None, referenz_geprueft=original is not None,
                n=len(daten), schritte=1056, gegenlaeufig=len(faelle),
                einzeln=dict(Counter(x["einzeln"] for x in faelle)),
                beide_passend=sum(x["varianten_cent"]["beide"]*x["extern_cent"] > 0 for x in faelle),
                faelle=faelle)


def laufen(ziel, referenzen=None):
    daten = raster()
    original = kontrollieren(daten, *referenzen) if referenzen else None
    bericht = bilanz(daten, original)
    ziel.mkdir(parents=True, exist_ok=True)
    with (ziel/"konten.csv").open("w", newline="", encoding="utf-8") as datei:
        writer = csv.writer(datei, delimiter=";")
        writer.writerow(["id", "variante", *next(iter(daten.values()))[1]["projekt"]])
        for i, (_, varianten) in daten.items():
            for k, werte in varianten.items():
                writer.writerow([i, k, *(str(v) for v in werte.values())])
    (ziel/"ergebnis.json").write_text(json.dumps(bericht, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ziel", type=Path)
    parser.add_argument("--referenzen", type=Path, nargs=2, metavar=("B", "KIZ"))
    args = parser.parse_args()
    laufen(args.ziel, args.referenzen)
