"""Direkte Inzidenz, Gegenkonten und Restfinanzierung in konstanten Modell-Euro."""
from dataclasses import replace

from ..basis import quantil
from ..modell import KANAELE, VARIANTEN, finanzieren, summe, verteilung, weitere
from ..steuer.regeln import IFO, PROGRAMM, fordere
from ..steuer.vergleich import ALLE
from .faelle import VERMOEGEN, abgabe

STANDARD = VARIANTEN["statisch"]
GRUPPEN = (*ALLE, *VERMOEGEN, "Rentenbezug", "Transferbezug", "Ohne Transferbezug")
# Annahmen für die Aufteilung vor einem zentralen Ausgleich. In Prozent.
SCHLUESSEL = {
    "est": (50, 35, 15), "abgeltung": (100,), "soli": (100,), "gutschrift": (100,),
    "sv": (0, 0, 0, 100), "ag": (0, 0, 0, 100), "kg": (100,), "uv": (50, 25, 25),
    "bg": (80, 0, 20), "gs": (100,), "wg": (50, 50), "kiz": (100,), "funk": (0, 0, 0, 0, 100),
    "lohn": (25, 17.5, 7.5, 50), "essen": (50, 45, 5), "klima": (100,),
    "betrieb": (50, 50), "rente": (0, 0, 0, 100), "vermoegen": (0, 100)
}
EBENEN = ("bund", "laender", "kommunen", "kassen", "rundfunk")


def nahe(x, y, titel):
    fordere(abs(x-y) < 1e-6, f"{titel} {x} != {y}")


def paket(hh, p, jahr, steuer, m=STANDARD):
    netto, posten = steuer
    ag = posten["ag"]
    etat = ag-summe(hh, netto)
    last = abgabe(hh, p, m.spitze)
    if "steuer" not in m.kanaele:
        netto, etat, ag = [0.]*len(hh), 0., 0.
    if "vermoegen" not in m.kanaele:
        last = [0.]*len(hh)
    return weitere(p, jahr, m, hh, netto, etat, 0., -ag, last)


def buchungen(hh, p, jahr, e, posten):
    """Einnahme positiv. Gegenbuchungen vor der zusätzlichen Umlage in Mrd. Euro."""
    def zeile(k, h, firma, staat):
        nahe(h+firma+staat, 0., k)
        teile = SCHLUESSEL[k]
        nahe(sum(teile), 100., "Ebenen")
        ebenen = {a: staat*q/100 for a, q in zip(EBENEN, teile)}
        return dict(partei=p, jahr=jahr, posten=k, haushalte=h, betriebe=firma,
                    oeffentlich=staat, **{a: ebenen.get(a, 0.) for a in EBENEN})
    zeilen = [zeile(k, 0., -v, v) if k == "ag" else zeile(k, v, 0., -v) for k, v in posten.items()]
    for kanal, feld, betrag in (
            ("lohn", "lohn", -e["brutto"]), ("essen", "preis", e["handel"]),
            ("klima", "co2", -e["staat"]["klima"]-summe(hh, e["co2"])),
            ("betrieb", None, e["foerderung"]), ("rente", "rente", 0.),
            ("vermoegen", "vermoegen", 0.)):
        zeilen.append(zeile(kanal, summe(hh, e[feld]) if feld else 0., betrag, e["staat"][kanal]))
    for k, wert in (("haushalte", summe(hh, e["budget"])), ("betriebe", e["firma"]),
                    ("oeffentlich", sum(e["staat"].values()))):
        nahe(sum(r[k] for r in zeilen), wert, k)
    return zeilen


def gruppen(hh):
    result = {g: [] for g in GRUPPEN}
    for i, h in enumerate(hh):
        for g in ("Gesamt", h["d"], h["typ"], h["band"],
                  "Transferbezug" if h["bezug"] else "Ohne Transferbezug"):
            result[g].append(i)
        if h["renten"]:
            result["Rentenbezug"].append(i)
    return result


def vergleiche(hh, ids, delta, last):
    masse = sum(hh[i]["w"] for i in ids)
    def mittel(werte):
        return sum(hh[i]["w"]*werte[i] for i in ids)/masse
    def anteil(zeichen):
        return 100*sum(hh[i]["w"] for i in ids if zeichen*delta[i] >= .005)/masse
    netto = sum(hh[i]["w"]*hh[i]["netto"] for i in ids)/masse
    nach = mittel(delta)
    plus, minus = anteil(1), anteil(-1)
    median = quantil([(delta[i], hh[i]["w"]) for i in ids], .5)
    gewinne = sum(hh[i]["w"]*max(0., delta[i]) for i in ids)/1000
    verluste = sum(hh[i]["w"]*min(0., delta[i]) for i in ids)/1000
    nahe(gewinne+verluste, masse*nach/1000, "Verteilung der Lasten")
    return dict(mio=masse, netto_alt=netto, vor=nach+mittel(last), umlage=mittel(last),
                median=median, plus_mrd=gewinne, minus_mrd=verluste,
                nach=nach, prozent=100*nach/netto, gewinn=plus, verlust=minus, gleich=100-plus-minus)


def grenze(hh, ids, e, luecke):
    """Anteil der Lücke, bei dem der Gruppensaldo null wird. Stückweise linear bis zur Kappung."""
    ziel = sum(hh[i]["w"]*e["budget"][i] for i in ids)
    if ziel <= 0 or luecke <= 0:
        return None
    basis = sum(h["w"]*max(0., h["netto"]) for h in hh)
    steigung, ende = 0., []
    for i in ids:
        h = hh[i]
        soll = luecke*1000*max(0., h["netto"])/basis
        if soll:
            steigung += h["w"]*soll
            deckel = max(0., h["netto"]+e["geld"][i])
            if deckel < soll:
                ende.append((deckel/soll, h["w"]*soll))
    links = 0.
    for rechts, abzug in sorted(ende)+[(1., 0.)]:
        if steigung > 0 and ziel <= steigung*(rechts-links):
            return 100*(links+ziel/steigung)
        ziel -= steigung*(rechts-links)
        steigung -= abzug
        links = rechts
    return None


def nach_finanzierung(hh, p, jahr, e, weg, schuld, basis):
    zins = schuld*STANDARD.zins
    f = finanzieren(hh, e, STANDARD, weg, zins)
    direkt = sum(e["staat"].values())
    haushalt = summe(hh, f["ende"])
    empfaenger = e["firma"]+e.get("ausland", 0.)+e.get("sonstige", 0.)
    nahe(haushalt+empfaenger+f["saldo"]+zins, 0, "Sektoren mit Zins")
    nahe(direkt-zins+f["umlage"], f["saldo"], "Staat")
    geld = [x-y for x, y in zip(e["geld"], f["last"])]
    sozial = verteilung(hh, geld)
    return f, dict(partei=p, jahr=jahr, weg=weg, direkt=direkt, betriebe=e["firma"],
                   haushalte=haushalt, zins=zins, luecke=max(0., zins-direkt), umlage=f["umlage"],
                   ausfall=f["ausfall"], saldo=f["saldo"], schuld=schuld-f["saldo"],
                   arm_fix=sozial["arm_fix"]-basis["arm_fix"], arm_rel=sozial["arm"]-basis["arm"],
                   kinder_fix=sozial["kinder"]-basis["kinder"], gini=sozial["gini"]-basis["gini"])


def gegenproben(hh, p, steuern, haupt, gruppen_ids):
    """Nur 2026. Immer dieselben Fälle, Mischfinanzierung nach Neuberechnung der Lücke."""
    def proben():
        yield "haupt", haupt
        yield "nachbau", paket(hh, p, 2026, steuern[IFO])
        for name, argumente in (
                ("flach", dict(spitze="flach")), ("konzentriert", dict(spitze="konzentriert")),
                ("halbe_basis", dict(firmenbasis=.4)), ("volle_basis", dict(firmenbasis=1.)),
                ("keine_preisweitergabe", dict(preis=0.)), ("volle_preisweitergabe", dict(preis=1.))):
            yield name, paket(hh, p, 2026, steuern[PROGRAMM], replace(STANDARD, **argumente))
        for kanal in KANAELE:
            for allein in (False, True):
                aktiv = tuple(k for k in KANAELE if (k == kanal) == allein)
                name = ("nur_" if allein else "ohne_")+kanal
                yield name, paket(hh, p, 2026, steuern[PROGRAMM], replace(STANDARD, kanaele=aktiv))
        yield "null", paket(hh, p, 2026, steuern[PROGRAMM], replace(STANDARD, kanaele=()))
    for name, e in proben():
        f = finanzieren(hh, e, STANDARD, "mix", 0.)
        nahe(summe(hh, f["ende"])+e["firma"]+f["saldo"], 0., "Gegenprobe")
        if name == "null":
            fordere(not any(f["ende"]) and not any(e["staat"].values()) and not e["firma"], "Nullpaket")
        for g, ids in gruppen_ids.items():
            gew = sum(hh[i]["w"] for i in ids)
            yield dict(partei=p, annahme=name, gruppe=g, direkt=sum(e["staat"].values()),
                       betriebe=e["firma"], umlage=f["umlage"], saldo=f["saldo"],
                       nach=sum(hh[i]["w"]*f["ende"][i] for i in ids)/gew)
