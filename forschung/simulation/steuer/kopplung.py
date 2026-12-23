"""Zusatzlauf 2026–29. Eigenes Steuerkonto, keine unterstellte Arbeitsangebotsreaktion."""
from collections import defaultdict

from ..bestand import uebertragen
from ..modell import JAHRE, VARIANTEN, WEGE, finanzieren, summe, verteilung, weitere
from .regeln import PROGRAMM, Paket, fordere
from .vergleich import PARTEIEN, lauf, referenzzeilen


def haushalte(daten, zeilen):
    profile = {h.id: h for h in daten}
    hh = []
    # Mehrere Zeilen an Antrags- oder Ranggrenzen. Nur der Umlageschlüssel
    # begrenzt negative Ausgangsbeträge auf null. Die Schulden bleiben im Konto.
    for r in zeilen:
        h = profile[r["id"]]
        f = h.fall
        renten = sum(a.rente > 0 for a in f.erw)
        zahl = len(f.erw)+len(f.alter)
        rang = int(r["dezil"][1:])
        hh.append(dict(id=h.id, w=r["mio"], netto=r["netto"], erw=len(f.erw), personen=zahl,
                       rang=rang, brutto=f.brutto/100, renten=renten,
                       rentenwert=renten*max(0., min(2., r["netto"]/len(f.erw)/20000)),
                       essen=h.essen, energie=.5*h.konsum+6*f.warm/100,
                       sozial=zahl*(2 if rang <= 4 else 1 if rang <= 8 else 0),
                       lohngewicht=sum(0 < a.lohn <= 3600000 for a in f.erw)*max(.1, 1.1-rang/10)))
    masse = sum(h["w"] for h in hh)
    preis = 12*333.77*masse/sum(h["w"]*h["essen"] for h in hh)
    for h in hh:
        h["essen"] *= preis
    return hh


def folge(daten, einzel):
    hh = haushalte(daten, (r for r in einzel if r["partei"] == "afd"))
    masse = sum(h["w"] for h in hh)
    m = VARIANTEN["statisch"]
    for p in PARTEIEN:
        gruppe = [r for r in einzel if r["partei"] == p]
        fordere([(r["id"], r["mio"], r["netto"]) for r in gruppe] ==
                [(h["id"], h["w"], h["netto"]) for h in hh], "Wechsel der Bevölkerung")
        steuer = [r["saldo"] for r in gruppe]
        etat = summe(hh, [r["staat"] for r in gruppe])
        ag = -summe(hh, [r["ag"] for r in gruppe])
        # Abgaben auf den Bestand betreffen nur die Folgejahre. Ältere
        # Modellstände übertragen die Last aus dem separaten Vermögensraster.
        if any("abgabe_folge_euro" in r for r in gruppe):
            lasten = [-r["abgabe_folge_euro"] for r in gruppe]
        else:
            lasten = [-v for v in uebertragen(p, "mittel", hh)]
        schuld = defaultdict(float)
        for jahr in JAHRE:
            e = weitere(p, jahr, m, hh, steuer, etat, 0., ag, lasten)
            for weg in WEGE:
                zins = schuld[weg]*m.zins
                f = finanzieren(hh, e, m, weg, zins)
                schuld[weg] -= f["saldo"]
                fordere(abs(summe(hh, f["ende"])+e["firma"]+f["saldo"]+zins) < 1e-6,
                        "Konten im Folgelauf")
                fordere(min(f["last"]) >= 0, "Negative Umlage")
                def mittel(a):
                    return summe(hh, a)*1000/masse
                yield dict(partei=p, jahr=jahr, weg=weg, steuer=mittel(steuer), lohn=mittel(e["lohn"]),
                           rente=mittel(e["rente"]), preis=mittel(e["preis"]), klima=mittel(e["co2"]),
                           vermoegen=mittel(e["vermoegen"]), vor=mittel(e["budget"]),
                           umlage=mittel(f["last"]), nach=mittel(f["ende"]), staat_steuer=etat,
                           staat_gesamt=sum(e["staat"].values()), firmen=e["firma"], zins=zins,
                           saldo=f["saldo"], schuld=schuld[weg])

def sozialwirkung(daten, gruppen, bezugsmodell=None, *, haupt=None):
    """Feste und bewegliche Schwelle. Exakte gemeinsame Aufteilung beim Bezug."""
    basis = list(referenzzeilen(daten, bezugsmodell))
    for p in ("", *PARTEIEN):
        teile = []
        m = haupt[p] if p and haupt is not None else Paket(p, PROGRAMM)
        list(lauf(basis, m, teile, bezugsmodell))
        hh, betraege = zip(*teile)
        jahresmittel = summe(hh, betraege)*1000/sum(h["w"] for h in hh)
        ziel = next(r["saldo"] for r in gruppen if r["partei"] == p and r["gruppe"] == "Gesamt") if p else 0
        fordere(abs(jahresmittel-ziel) < 1e-6, "Änderung im Verteilungslauf")
        zahlen = verteilung(hh, betraege)
        yield dict(partei=p or "referenz", schwelle_monat=zahlen.pop("schwelle")/12, **zahlen)
