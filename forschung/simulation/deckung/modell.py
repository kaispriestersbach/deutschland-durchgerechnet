"""Zusätzliche Programmregeln vor der Finanzierung der verbleibenden Lücke."""
from collections import defaultdict
from pathlib import Path

from ..finanzierung.pruefen import lesen
from ..finanzierung.rechnung import EBENEN, STANDARD, buchungen, nahe, paket
from ..modell import JAHRE, summe, verteilen
from ..steuer.regeln import fordere
from ..steuer.vergleich import PARTEIEN

ORT = Path(__file__).resolve().parent
KASSA = 1755.67  # Deutsche Börse 2025, Mrd. Euro, einfach gezählt
MEDIA = .05996  # Bundestagsdrucksache 21/6939, Mrd. Euro
FTT = ("bsw", "linke", "spd")


def register():
    quelle = {r["ID"]: r for r in lesen(ORT.parents[1]/"programmauftrag/r0/regeln.csv")}
    aus = {}
    for r in lesen(ORT/"programm.csv"):
        key = r["regel"]
        z = quelle[key]
        fordere(key not in aus and r["partei"] == z["Programm"], "Programmbezug "+key)
        aus[key] = dict(**r, pdf=z["PDF"], textteil=z["Textteil"])
    for p in PARTEIEN:
        aktiv = [r["posten"] for r in aus.values() if r["partei"] == p and r["status"] == "variante"]
        fordere(aktiv and len(set(aktiv)) == len(aktiv), "Doppelte Deckung "+p)
    return list(aus.values())


def mittel():
    betrag = defaultdict(float)
    titel = set()
    for r in lesen(ORT/"titel.csv"):
        k = r["kapitel"]
        key = k, r["titel"]
        fordere(key not in titel, "Doppelter Titel")
        titel.add(key)
        wert = int(r["soll_tsd"])/1e6
        betrag[r["gruppe"]] += wert
        if r["gruppe"] == "ressort" and k not in ("0612", "1412"):
            betrag["zivil"] += wert
    return betrag


def proben(p):
    if p == "afd":
        return ["gering", "hoch", "nur_werbung"]
    if p in FTT:
        return ["halber_umsatz", "viertel_umsatz", "weitergabe"] + (["parteiwert"] if p == "linke" else ["halber_satz"])
    if p in ("union", "fdp"):
        return ["sofort", "ersatzarbeit"] + (["fuenf_prozent"] if p == "fdp" else [])
    return ["ohne_angleichung"]


def anwenden(hh, p, jahr, vorher, steuer_alt, tarif, basis, regeln, fall="teil"):
    """Beträge in Mrd. Euro, individuelle Änderungen in Jahres-Euro."""
    fordere(jahr in JAHRE and fall in ["teil", "null", *proben(p)], "Variante")
    anteil = (jahr-2025)/4
    e = dict(vorher, staat=vorher["staat"].copy(), ausland=0.)
    konten = []
    ids = {r["posten"]: r["regel"] for r in regeln
           if r["partei"] == p and r["status"] == "variante"}

    def buche(name, brutto, rueckfluss=0., feld=None, ausland=0.):
        netto = brutto-rueckfluss
        hh_wert = -netto if feld else 0.
        betrieb = -netto-hh_wert-ausland
        if feld:
            last = verteilen(hh, feld, netto)
            for k in ("geld", "budget"):
                e[k] = [x-y for x, y in zip(e[k], last)]
        e["staat"][name] = netto
        e["firma"] += betrieb
        e["ausland"] += ausland
        ebenen = dict.fromkeys(EBENEN, 0.)
        ebenen["bund"] = brutto
        # Aufteilung des verlorenen Steuer- und Beitragsrückflusses wie beim Lohnkanal.
        for k, q in zip(EBENEN, (.25, .175, .075, .5)):
            ebenen[k] -= rueckfluss*q
        konten.append(dict(regel=ids[name], posten=name, brutto=brutto, ausfall=rueckfluss,
                           oeffentlich=netto, haushalte=hh_wert, betriebe=betrieb,
                           ausland=ausland, **ebenen))

    if fall in ("null", "ohne_angleichung"):
        return e, []
    if p == "afd":
        werbung, hilfe = {"gering": (.25, .1), "hoch": (.75, .5),
                          "nur_werbung": (.5, 0.)}.get(fall, (.5, .25))
        buche("werbung", MEDIA*werbung)
        betrag = basis["zuschuss"]*hilfe*anteil
        buche("zuschuss", betrag, ausland=-betrag)
    elif p in ("union", "fdp"):
        lohn = basis["zivil"] if p == "fdp" else basis["ressort"]+basis["bundestag"]
        brutto = lohn*(.05 if fall == "fuenf_prozent" else .1)*(1 if fall == "sofort" else anteil)
        # Alternativ gleich bezahlte Arbeit bei privaten Betrieben, unveränderte Abgaben.
        if fall == "ersatzarbeit":
            buche("personal", brutto)
        else:
            buche("personal", brutto, brutto*(1-STANDARD.lohnnetto), "lohn_basis")
    elif p in FTT:
        wert = KASSA*(.0005 if fall == "halber_satz" else .001)
        wert *= {"halber_umsatz": .5, "viertel_umsatz": .25}.get(fall, 1.)
        if fall == "parteiwert":
            wert = 36.
        buche("ftt", wert, feld="anlage_basis" if fall == "weitergabe" else None)
    else:
        fordere(p == "gruene", "Kein Deckungsweg")
        e = dict(paket(hh, p, jahr, tarif), ausland=0.)
        alt = buchungen(hh, p, jahr, vorher, steuer_alt[1])
        neu = buchungen(hh, p, jahr, e, tarif[1])
        for a, b in zip(alt, neu):
            fordere(a["posten"] == b["posten"], "Kontenfolge")
            delta = {k: b[k]-a[k] for k in ("oeffentlich", "haushalte", "betriebe", *EBENEN)}
            if any(abs(x) > 1e-10 for x in delta.values()):
                konten.append(dict(regel=ids["kapital"], posten=a["posten"], ausland=0.,
                                   brutto=delta["oeffentlich"], ausfall=0., **delta))
    for k in konten:
        nahe(sum(k[f] for f in EBENEN), k["oeffentlich"], "Ebenen")
        nahe(sum(k[f] for f in ("oeffentlich", "haushalte", "betriebe", "ausland")), 0., "Gegenkonto")
    for k, diff in (("haushalte", summe(hh, e["budget"])-summe(hh, vorher["budget"])),
                    ("betriebe", e["firma"]-vorher["firma"]), ("ausland", e["ausland"]),
                    ("oeffentlich", sum(e["staat"].values())-sum(vorher["staat"].values()))):
        nahe(sum(r[k] for r in konten), diff, k)
    return e, konten
