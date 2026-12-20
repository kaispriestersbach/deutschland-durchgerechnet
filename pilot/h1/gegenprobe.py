"""Alternative Rechnung ohne Imports aus den verglichenen Fachmodulen."""
from decimal import Decimal, ROUND_HALF_UP


def fordere(ok, text):
    if not ok:
        raise ValueError("H1 · " + text)


def rund(n, d):
    return int((Decimal(n) / Decimal(d)).to_integral_value(rounding=ROUND_HALF_UP))


def loesung(quote, engpass, transfer, rahmen):
    x, imp, _, _, _, prod, _ = rahmen
    sockel = 800000 + 26000*x

    def lohn(menge):
        brutto = rund((sockel + menge)*50, prod)
        steuer = rund(brutto, 5)
        return brutto, steuer, brutto - steuer - rund(brutto, 10)

    alt, t0, netto = lohn(0)
    # Ungerundete geometrische Summe. Beim Engpass begrenzt das Angebot die Lohnsumme.
    mitte = rund(transfer*quote*prod, 100*prod - 28*quote)
    if engpass:
        mitte = min(mitte, rund(quote*(transfer*prod + 700000), 100*prod))
    treffer = []
    for c in range(max(0, mitte - 5), mitte + 6):
        lokal = c - rund(c, 5)
        menge = min(lokal, 20000) if engpass else lokal
        brutto, steuer, neu = lohn(menge)
        if c != rund(quote*(transfer + neu - netto), 100):
            continue
        preis = rund(10000*(800000 + lokal), 800000 + menge)
        real = rund(20000000, rund(4*preis + 100*imp, 5))
        real0 = rund(20000000, 8000 + 20*imp)
        treffer.append((c, brutto-alt, real-real0, steuer-t0))
    fordere(treffer, "Kein exakter Fixpunkt im Suchfenster")
    return treffer


def jahre(plan, pfad):
    quoten = plan["g5"]["quoten_prozent"]
    schulden = dict.fromkeys(quoten, 0)
    ausgabe = {}
    for j in range(2025, 2046):
        rahmen = plan["w2"]["bruch_ab_2030" if j >= 2030 and pfad == "bruch" else "konstant"]
        x, _, _, zusatz, i, _, bruch = rahmen
        transfer = 100000 if j >= 2026 else 0
        zinsen = rund(schulden["statisch"]*(200 + zusatz), 10000)
        g5, g6 = {}, {}
        for v, q in quoten.items():
            treffer = loesung(q, v == "engpass", transfer, rahmen)
            c, lohn, real, steuer = treffer[0]
            schulden[v] += transfer + rund(schulden[v]*(200 + zusatz), 10000) - steuer
            g5[v] = {"wert": {"konsum_cent": c, "lohn_cent": lohn, "reallohn_cent_je_stunde": real,
                               "schuld_ende_cent": schulden[v]}, "fixpunkte_cent": [r[0] for r in treffer]}
        for v in plan["g6"]["wege"]:
            partner = bruch and v in ("partner", "beide")
            investor = bruch and v in ("investoren", "beide")
            g6[v] = {"basis": {"exportmenge_stueck": x*(4 if partner else 5),
                                "investition_cent": i*(7000 if investor else 10000),
                                "transfer_cent": 0, "zusatzimporte_cent": 0, "zinskosten_cent": 0},
                     "reform_minus_basis": {"transfer_cent": transfer, "zusatzimporte_cent": transfer*3//25,
                                            "exportmenge_stueck": 0, "investition_cent": 0,
                                            "zinskosten_cent": zinsen}}
        ausgabe[str(j)] = {"G5": g5, "G6": g6}
    return ausgabe


def vergabe(rang, tausch, modus):
    fordere(sorted(rang) == list(range(20)) and modus in ("warteschlange", "los_fest", "agenten")
            and tausch in (3, 10), "Losfolge oder Kapazität")
    reihe = list(range(20)) if modus == "warteschlange" else rang
    spaet = [i for i in reihe if i >= 10]
    erlaubt = set((spaet if modus == "agenten" else sorted(spaet))[:tausch])
    zugang = [i for i in reihe if i < 10 or i in erlaubt]
    # Bei unveränderter Rangfolge ergeben sich Eintrittsmonate aus zwei Schnitten.
    zeiten = {i: (0 if i in zugang[:8] else 4 if i in zugang[:12] else None) for i in range(20)}
    gruppen = {}
    for name, ids in (("direkt", range(10)), ("diensttausch", range(10, 20)), ("gesamt", range(20))):
        gruppen[name] = {"wartemonate_bis_t12": sum(12 if zeiten[i] is None else zeiten[i] for i in ids),
                         "zensiert": sum(zeiten[i] is None for i in ids)}
    monate = {}
    for t in range(13):
        n = len(zugang[:8 if t < 4 else 12])
        monate[f"{2026 + t//12}-{t%12+1:02}"] = {
            "zugeteilt": n, "offen": 20-n, "luecke_minuten": 300 - 15*n,
            "entlastung_minuten": 300*(n - (4 if t >= 4 else 0))}
    return {"gruppen": gruppen, "monate": monate}


def vorzeichen(a, b):
    fordere(type(a) is int and type(b) is int, "Zwei vollständige Werte erforderlich")
    if a*b < 0:
        return "Wechsel"
    if (a == 0) != (b == 0):
        return "Nullübergang"
    return "gleiches Vorzeichen"


def gegenprobe(plan):
    rang = plan["g7"]["los37"]
    g7 = {k: {m: vergabe(los, tausch, m) for m in ("warteschlange", "los_fest", "agenten")}
          for k, los, tausch in (("haupt", rang, 10), ("knapp", rang, 3), ("zusatz", rang[::-1], 10))}
    for fall in g7.values():
        for d in fall.values():
            gruppen = d["gruppen"]
            d["tausch_minus_direkt_wartemonate"] = (gruppen["diensttausch"]["wartemonate_bis_t12"]
                                                     - gruppen["direkt"]["wartemonate_bis_t12"])
    return {"pfade": {p: jahre(plan, p) for p in ("konstant", "bruch")}, "G7": g7}
