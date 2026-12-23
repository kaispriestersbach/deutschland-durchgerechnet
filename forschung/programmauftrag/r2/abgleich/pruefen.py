"""Veröffentlichte Prüfpunkte, gepaarte Rechnungen und Gegenproben zu #81."""
import argparse
import csv
from pathlib import Path
import sys

ORT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ORT.parents[2]))

from bevoelkerung.modell import haushalte
from programmauftrag.r1.konten import anteil, cent, fordere
from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.ausbau.register import register, parameter
from programmauftrag.r2.ausbau.regeln import Lauf, personen, rechnen
from programmauftrag.r2.haushalte.pruefen import auswertung, gruppen
from programmauftrag.r2.modell import Modell, PARTEIEN
from programmauftrag.r2.abgleich.tarife import konto, ZEW, IFO, PROGRAMM
from programmauftrag.r2.abgleich.wohnen import vorrang, wohngeld
from programmauftrag.r2.abgleich.transfers import KDU, Haushalt, anspruch, bedarf


def lesen(name):
    with (ORT/(name+".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def bmas():
    for z in lesen("bmas"):
        n = int(z["Erwachsene"])
        alter = tuple(map(int, z["Alter"].split(","))) if z["Alter"] else ()
        h = Haushalt(n, alter, KDU[n, len(alter)]*100, int(z["Vorschuss_Cent"]))
        betrag = anspruch(h, 0, 0, konto(0, 0, n, len(alter), "", ZEW), "", ZEW)
        fordere(bedarf(h) == int(z["Bedarf_Cent"]), "BMAS Bedarf")
        if z["Anspruch_Cent"]:
            fordere(betrag == int(z["Anspruch_Cent"]), "BMAS nach Anrechnung")
        yield dict(**z, Modellbedarf_Cent=bedarf(h),
                   Modellanspruch_Cent=betrag if z["Anspruch_Cent"] else None)


def bmwsb():
    for z in lesen("bmwsb"):
        geld = wohngeld(int(z["Personen"]), int(z["Miete_Cent"]), int(z["Einkommen_Cent"]),
                       ZEW, deckeln=False)
        fordere(geld == 100*int(z["Wohngeld_EUR"]), "BMWSB Wohngeld")
        yield dict(**z, Modell_EUR=geld//100)


def paar(lohn, kapital, n, k, p, quelle, h=None, quote=10000, kalt=None, gerade=False, beitraege_fest=False, *, zweit=0):
    posten = []
    betraege = []
    for q in ("", p):
        z = konto(lohn, kapital, n, k, q, quelle, gerade, beitraege_fest, zweit=zweit)
        soll = None
        if h is not None:
            fordere((n, k) == (h.n, len(h.alter)), "Abweichende Bedarfsgemeinschaft")
            if kalt is None:
                weg = (anspruch(h, lohn, kapital, z, q, quelle, zweit=zweit), 0, 0)
            else:
                weg = vorrang(h, lohn, kapital, z, q, quelle, kalt, zweit=zweit)
            soll = sum(weg)
            for key, x in zip(("Grundzahlung", "Wohngeld", "KiZ"), weg):
                z[key] = 12*anteil(x, quote)
        betraege.append(soll)
        posten.append(z)
    a, b = posten
    return {key: b[key]-a[key] for key in a}, *betraege


def beispiele():
    for z in lesen("zew"):
        n, k, lohn = (int(z[key]) for key in ("Erwachsene", "Kinder", "Brutto"))
        alter = ((), (9,), (7, 9))[k]
        miete = {(1, 0): 510, (1, 1): 630, (1, 2): 664, (2, 0): 630, (2, 2): 870}
        h = Haushalt(n, alter, miete[n, k]*100)
        for p in PARTEIEN:
            kalt = {(1, 0): 430, (1, 1): 530, (1, 2): 554, (2, 0): 530, (2, 2): 730}
            args = lohn*100, 0, n, k, p, ZEW, h
            m = kalt[n, k]*100
            einfach = sum(paar(*args, gerade=True)[0].values())
            getrennt = sum(paar(*args)[0].values())
            posten, a, b = paar(*args, kalt=m)
            wert = sum(posten.values())
            ziel = int(z[p]) if z[p] else None
            yield dict(Abb=z["Abb"], Erwachsene=n, Kinder=k, Brutto=lohn, Partei=p,
                       ZEW_EUR=ziel, Gerade_EUR=einfach/100, Zwei_Zonen_EUR=getrennt/100,
                       Modell_EUR=wert/100,
                       Fehler_EUR=(wert-100*ziel)/100 if ziel is not None else None,
                       Referenzanspruch_Monat=a/100, Reformanspruch_Monat=b/100,
                       **{key: x/100 for key, x in posten.items()})


def fehler(zeilen):
    for p in (*PARTEIEN, "Alle"):
        for name in ("Alle", "Ab 60000", "Unter 60000"):
            for feld in ("Gerade_EUR", "Zwei_Zonen_EUR", "Modell_EUR"):
                werte = [round(z[feld]-z["ZEW_EUR"], 2) for z in zeilen if z["ZEW_EUR"] is not None
                         and p in (z["Partei"], "Alle")
                         and (name == "Alle" or (name == "Ab 60000") == (z["Brutto"] >= 60000))]
                yield dict(Partei=p, Bereich=name, Vergleich=feld, Anzahl=len(werte),
                           Mittel_EUR=round(sum(werte)/len(werte), 2),
                           MAE_EUR=round(sum(map(abs, werte))/len(werte), 2),
                           Max_abs_EUR=max(map(abs, werte)))


def typ(n, k):
    if not k:
        return "Single" if n == 1 else "Paar"
    return ("AE" if n == 1 else "Paar")+("12" if k <= 2 else "3")


def ifo(profile):
    basis, *ziele = lesen("ifo")
    for ziel in ziele:
        p = ziel["Partei"]
        for art in list(basis)[1:]:
            for lauf in ("ifo fest", "ifo Vollbezug", "ifo Vorrang"):
                daten = [z for z in profile if z["Partei"] == p and z["Lauf"] == lauf
                         and art in ("Gesamt", z["Typ"])]
                gewicht = sum(z["Gewicht"] for z in daten)
                def mittel(feld):
                    return round(sum(z[feld]*z["Gewicht"] for z in daten)/(100*gewicht), 2) if gewicht else None
                effekt = mittel("Direkt")
                yield dict(Partei=p, Typ=art, Lauf=lauf, Profile=len(daten), Gewicht=gewicht,
                           ifo_Netto=int(basis[art]), EVS_Netto=mittel("Netto"),
                           ifo_EUR=int(ziel[art]), Modell_EUR=effekt,
                           Abstand_EUR=round(effekt-int(ziel[art]), 2) if gewicht else None)


LAEUFE = ("A", "Programm fest", "A Bezug", "Programm Bezug", "Vollbezug", "57 Prozent",
          "Ohne Karenz", "Wohnen +20", "Wohnen -20", "Jugendliche", "Lohnindex",
          "ifo fest", "ifo Vollbezug", "ZEW fest", "ZEW Vollbezug", "ifo Vorrang", "Vorrang",
          "Gerade fest", "Vorrang Lohnindex", "Beiträge fest")


def profil(h, p, name, alt, *, kdu=KDU, zweit=0):
    n, k = personen(h)
    lohn, kapital = alt["Lohn"], alt["Kapital"]
    quelle = IFO if name.startswith("ifo") else ZEW if name.startswith("ZEW") else PROGRAMM
    bg, quote = None, 10000
    if name.endswith("Lohnindex"):
        lohn = cent(lohn*100, 80)
    if not name.endswith("fest"):
        fordere(h.algii is not None and (not k or h.kindergeld_mittel is not None), "Transferangaben fehlen")
        sonst = h.oeffentlich-h.algii-(h.kindergeld_mittel if k else 0)
        alter = (15,)*k if name == "Jugendliche" else (4, 12, 15)[:k]
        miete = kdu[n, k]*{"Wohnen +20": 120, "Wohnen -20": 80}.get(name, 100)
        bg = Haushalt(n, alter, miete, 100*sonst, 100*h.geld, name != "Ohne Karenz")
        if name == "Programm Bezug" and not h.algii:
            quote = 0
        if name == "57 Prozent":
            quote = 5700
    kalt = anteil(bg.wohnen, 8400) if "Vorrang" in name else None
    delta, a, b = paar(lohn, kapital, n, k, p, quelle, bg, quote, kalt,
                       name == "Gerade fest", name == "Beiträge fest", zweit=zweit)
    direkt = sum(delta.values())
    for key in ("Grundzahlung", "Wohngeld", "KiZ"):
        delta.setdefault(key, None)
    preis = last = handel = ust = 0
    if quelle == PROGRAMM:
        preis, last, handel = alt["Preis"], alt["Vermögensteuer"], alt["Handel"]
        ust = -alt["Staat"]-alt["Nettoänderung"]
    vorteil = direkt+preis+last
    staat = -direkt-last-ust
    fordere(vorteil+staat+handel == 0, "Bilanz")
    return dict(Lauf=name, Partei=p, ID=h.id, Typ=typ(n, k), Gewicht=h.gewicht, Netto=alt["Netto"],
                Lohn=lohn, Kapital=kapital, Anspruch_alt_Monat=a, Anspruch_neu_Monat=b,
                Bezug_alt=None if a is None else 12*anteil(a, quote),
                Bezug_neu=None if b is None else 12*anteil(b, quote),
                **delta, Direkt=direkt, Preis=preis, Vermögensteuer=last, Vorteil=vorteil,
                Staat=staat, Handel=handel)


def verteilung(tab):
    m = Modell()
    m.w = parameter(register(), m.w)
    # Bruch zwischen externer Lesart und Programmlauf bei einer R0-Änderung melden.
    for key, wert in {"afd-49.1": 15000, "afd-52.1": 6672, "gruene-44.2": 1500,
                      "fdp-8.1": 1000, "fdp-8.2": 96600, "linke-12.1": 16800,
                      "linke-12.2": 53, "linke-12.3": 60, "linke-12.4": 75, "linke-4.1": 320,
                      "linke-23.1": 1400, "linke-25.4": 350, "linke-27.1": 379,
                      "linke-z016015.1": 2028}.items():
        fordere(m.w[key] == wert, f"Programmparameter {key} neu abgleichen")
    hh = list(haushalte())
    g = {key: val for key, val in gruppen(hh).items() if key[0] != "Nettoklasse"}
    for p in PARTEIEN:
        alt = {h.id: rechnen(h, p, m, Lauf(1)) for h in hh}
        bezug = {h.id: rechnen(h, p, m, Lauf(1, "Bezug")) for h in hh}
        for name in LAEUFE:
            rows = {}
            for h in hh:
                z = (alt if name == "A" or name.endswith("fest") else bezug)[h.id]
                if z["Lücke"] or name in ("A", "A Bezug"):
                    rows[h.id] = z
                    continue
                neu = profil(h, p, name, z)
                rows[h.id] = neu
                tab["profile"].append(neu)
            tab["gruppen"].extend(auswertung(rows, g, name, p))
            ok = [z for z in rows.values() if z["Vorteil"] is not None]
            gewicht = sum(z["Gewicht"] for z in ok)
            if ok[0].get("Anspruch_alt_Monat") is None:
                continue
            def masse(feld):
                return sum(z["Gewicht"] for z in ok if z[feld] > 0)
            def mittel(feld):
                return round(sum(z["Gewicht"]*z[feld] for z in ok)/(gewicht*100), 2)
            tab["anspruch"].append(dict(Lauf=name, Partei=p, Profile=len(ok), Gewicht=gewicht,
                Anspruch_alt=masse("Anspruch_alt_Monat"), Anspruch_neu=masse("Anspruch_neu_Monat"),
                Soll_alt_Monat=mittel("Anspruch_alt_Monat"), Soll_neu_Monat=mittel("Anspruch_neu_Monat"),
                Zahlung_alt_Jahr=mittel("Bezug_alt"), Zahlung_neu_Jahr=mittel("Bezug_neu"),
                BG_Jahr=mittel("Grundzahlung"), WG_Jahr=mittel("Wohngeld"),
                KiZ_Jahr=mittel("KiZ"), Vorteil_Jahr=mittel("Vorteil")))


def tabellen():
    tab = dict(bmwsb=list(bmwsb()), bmas=list(bmas()), zew=list(beispiele()), profile=[], gruppen=[], anspruch=[])
    tab["fehler"] = list(fehler(tab["zew"]))
    verteilung(tab)
    tab["ifo"] = list(ifo(tab["profile"]))
    return tab


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, zeilen in tabellen().items():
        pfad = ORT/"ergebnisse"/(name+".csv")
        daten = csv_bytes(zeilen)
        if args.schreiben:
            pfad.parent.mkdir(exist_ok=True)
            pfad.write_bytes(daten)
        fordere(pfad.read_bytes() == daten, f"Veralteter Abgleich {name}")
        print(f"R2 Abgleich {name} · {len(zeilen)} Zeilen")


if __name__ == "__main__":
    main()
