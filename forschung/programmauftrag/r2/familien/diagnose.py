"""Gepaarte Mechanismenproben. Kein Parametersuchlauf über Zielbeträge."""

from ...r1.konten import cent, fordere
from ..abgleich.pruefen import beispiele, lesen
from ..abgleich.tarife import konto, ZEW
from ..abgleich.transfers import Haushalt
from ..abgleich.wohnen import auswahl, optionen

# Reihenfolge der Brücke. Weitere Proben werden einzeln gegen den Pfad ausgewiesen.
STUFEN = ("Bisher", "Vorschuss", "Freibetrag", "Bedarf")
PROBEN = ("Nur Halbteilung", "Nur Bedarf", "Standardentzug", "Miete tief", "Miete hoch",
          "Feste WG-Quote", "Kein Bezug")
MIETE = {(1, 0): (430, 80), (1, 1): (530, 100), (1, 2): (554, 110),
         (2, 0): (530, 100), (2, 2): (730, 140)}
ZAHLUNGEN = ("BG", "WG", "KiZ")


def fall(n, k, brutto, p, variante):
    fordere(variante in STUFEN+PROBEN, "Unbekannte Gegenprobe")
    allein = n == 1 and k > 0
    uv = allein and variante not in ("Bisher", "Nur Halbteilung", "Nur Bedarf")
    halb = allein and variante not in ("Bisher", "Vorschuss", "Nur Bedarf")
    kalt, heizung = MIETE[n, k]
    kalt *= {"Miete tief": 80, "Miete hoch": 120}.get(variante, 100)
    h = Haushalt(n, ((), (9,), (7, 9))[k], kalt+100*heizung)
    z = konto(brutto, 0, n, k, p, ZEW, halb=halb)
    # Alle Beispielkinder sind zwischen sechs und elf. Ein voller Vorschuss pro Kind.
    kinder = (max(0, 55100-z["Kindergeld"]//(12*k)),)*k if uv else ()
    abgesenkt = p == "fdp" and variante not in ("Bisher", "Vorschuss", "Freibetrag", "Nur Halbteilung")
    moeglich = optionen(h, brutto, 0, z, p, ZEW, kalt, kindeseinkommen=kinder,
                        abgesenkt=abgesenkt, normaltarif=variante == "Standardentzug")
    if variante == "Feste WG-Quote" and p and p != "fdp":
        # Nur die 10-Prozent-Pauschale für ESt einfrieren, kein Eingriff in BG oder KiZ.
        ref = konto(brutto, 0, n, k, "", ZEW, halb=halb)
        fix = dict(z, Tarif=ref["Tarif"], Gutschrift=ref["Gutschrift"])
        wg = optionen(h, brutto, 0, fix, p, ZEW, kalt, kindeseinkommen=kinder)[1]
        moeglich = (moeglich[0], wg, moeglich[2])
    zahlung = (0, 0, 0) if variante == "Kein Bezug" else auswahl(*moeglich)
    z["UV"] = 12*sum(kinder)
    z.update({key: 12*x for key, x in zip(ZAHLUNGEN, zahlung)})
    return z, moeglich


def weg(z):
    return "+".join(key for key in ZAHLUNGEN if z[key]) or "ohne"


def diagnose():
    for z in beispiele():
        p = z["Partei"]
        werte, konten = {}, {}
        args = z["Erwachsene"], z["Kinder"], 100*z["Brutto"]
        for v in STUFEN+PROBEN:
            (a, alt), (b, neu) = (fall(*args, q, v) for q in ("", p))
            werte[v] = sum(b.values())-sum(a.values())
            konten[v] = a, b, alt, neu
        fordere(werte["Bisher"] == round(100*z["Modell_EUR"]), "Altstand nicht reproduziert")
        basis = werte["Bedarf"]
        a, b, alt, neu = konten["Bedarf"]
        ziel = z["ZEW_EUR"]
        diff = None if ziel is None else basis-ziel*100
        transfer = any(konten[v][j][key] for v in ("Bisher", "Bedarf")
                       for j in (0, 1) for key in ZAHLUNGEN)
        d = dict(Abb=z["Abb"], Erwachsene=args[0], Kinder=args[1], Brutto=z["Brutto"],
                 Partei=p, Transferfall=int(transfer), Familie=int(args[1] > 0),
                 Eineltern=int(args[0] == 1 and args[1] > 0), Ziel=ziel, Bisher=werte["Bisher"]/100,
                 Fehler_bisher=z["Fehler_EUR"], Pfad=basis/100,
                 Rest=None if diff is None else diff/100,
                 Vorzeichenwechsel=None if ziel is None else int(basis*ziel < 0))
        for vor, nach in zip(STUFEN, STUFEN[1:]):
            d["Schritt_"+nach] = (werte[nach]-werte[vor])/100
        d["Interaktion_UV_halb"] = (werte["Freibetrag"]-werte["Vorschuss"]
                                     -werte["Nur Halbteilung"]+werte["Bisher"])/100
        for v in PROBEN:
            ref = werte["Bisher"] if v.startswith("Nur") else basis
            d[v] = (werte[v]-ref)/100
        for key in a:
            d["Delta_"+key] = (b[key]-a[key])/100
        for name, konto_alt, konto_neu, links, rechts in (
                ("Referenz", konten["Bisher"][0], a, konten["Bisher"][2], alt),
                ("Reform", konten["Bisher"][1], b, konten["Bisher"][3], neu)):
            d[name+"_vorher"] = weg(konto_alt)
            d[name+"_nachher"] = weg(konto_neu)
            for i, leistung in enumerate(ZAHLUNGEN):
                d[name+"_"+leistung+"_vorher_Monat"] = links[i]/100
                d[name+"_"+leistung+"_nachher_Monat"] = rechts[i]/100
        yield d


def bilanz(zeilen):
    for achse in ("Alle", "Abb", "Partei", "Kinder", "Familie", "Eineltern", "Transferfall"):
        for wert in (["alle"] if achse == "Alle" else sorted({z[achse] for z in zeilen})):
            alle = [z for z in zeilen if achse == "Alle" or z[achse] == wert]
            x = [z for z in alle if z["Ziel"] is not None]
            def mae(key):
                return cent(sum(abs(round(100*z[key])) for z in x), len(x))/100
            yield dict(Achse=achse, Gruppe=wert, N=len(x), Leer=len(alle)-len(x),
                       MAE_bisher=mae("Fehler_bisher"), MAE_Pfad=mae("Rest"),
                       Besser=sum(abs(z["Rest"]) < abs(z["Fehler_bisher"]) for z in x),
                       Schlechter=sum(abs(z["Rest"]) > abs(z["Fehler_bisher"]) for z in x),
                       Alt_gegen_Ziel=sum(z["Bisher"]*z["Ziel"] < 0 for z in x),
                       Neu_gegen_Ziel=sum(z["Vorzeichenwechsel"] for z in x),
                       Rest_ab_500=sum(abs(z["Rest"]) >= 500 for z in x),
                       Rest_ab_1000=sum(abs(z["Rest"]) >= 1000 for z in x))


def ifo_bruecke():
    """Vom breiten festen Lauf zur engeren Stichprobe und erst danach zum Transfer."""
    sample = {}
    for z in lesen("ergebnisse/profile"):
        if z["Lauf"].startswith("ifo "):
            sample.setdefault((z["Partei"], z["Lauf"]), {})[z["ID"]] = z
    for z in lesen("ergebnisse/ifo"):
        if z["Lauf"] != "ifo fest":
            continue
        p, typ = z["Partei"], z["Typ"]
        breit, bg, vorrang = (sample[p, "ifo "+name] for name in ("fest", "Vollbezug", "Vorrang"))
        fordere(bg.keys() == vorrang.keys() and bg.keys() < breit.keys(), "Population")
        def gruppe(daten):
            return [i for i in daten if typ in ("Gesamt", daten[i]["Typ"])]
        ids = gruppe(bg)
        def mittel(lauf, faelle):
            return cent(sum(int(lauf[i]["Direkt"])*int(lauf[i]["Gewicht"]) for i in faelle),
                        sum(int(lauf[i]["Gewicht"]) for i in faelle)) if faelle else None
        a, b, c, d = mittel(breit, gruppe(breit)), mittel(breit, ids), mittel(bg, ids), mittel(vorrang, ids)
        ziel = int(z["ifo_EUR"])
        yield dict(Partei=p, Typ=typ, ifo_EUR=ziel, N_breit=len(gruppe(breit)), N_eng=len(ids),
                   Fest=a/100, Auswahl=(b-a)/100 if ids else None, BG=(c-b)/100 if ids else None,
                   Leistungswahl=(d-c)/100 if ids else None, Modell=d/100 if ids else None,
                   Rest=(d-100*ziel)/100 if ids else None)
