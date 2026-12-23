#!/usr/bin/env python3
"""Zusätzliche Gegenproben zum Peer-Review 0.3. Aus dem Projektstamm starten.

Nur Standardbibliothek und lokale Projektmodule. Gibt JSON auf stdout aus.
Keine Schreibzugriffe auf die Modelle. Alle Haushalte und Lohnpfade sind künstlich.
"""
import csv
import json
import math
import re
import sys
from decimal import Decimal
from pathlib import Path
from statistics import mean

ROOT = Path.cwd()
sys.path[:0] = [str(ROOT), str(ROOT / "forschung")]
from p04 import messung as mess
from programmauftrag.r2 import modell as r


def check(ok, text):
    if not ok:
        raise ValueError(text)


def messung():
    l1 = []
    for werte in ([150000, 20000], [150000, None], []):
        zeile = {"jobs_cent": werte, "liste_cent": mess.monatsbrutto(werte, vollstaendig=True)}
        try:
            zeile["iterator_cent"] = mess.monatsbrutto(iter(werte), vollstaendig=True)
        except (ValueError, TypeError) as err:
            zeile["iterator_abgelehnt"] = type(err).__name__
        l1.append(zeile)
    bedarf = [[(480, 900)]] * 5 + [[], []]
    angebot = [[(420, 840)]] * 5 + [[], []]
    k1 = {}
    for typ, mi in [("regulaer", [(420, 840)]), ("geschlossen", []),
                    ("ersatz", [(540, 780)]), ("unbekannt", None)]:
        angebot[2] = mi
        k1[typ] = mess.wochenluecke(bedarf, angebot)
    k1["unbekannt_minus_regulaer"] = mess.differenz(k1["unbekannt"], k1["regulaer"])
    # Zusatz zu P09. Je ein Mittwoch ist bei m der 12 vollständig versorgten
    # Kinder unbekannt. Die anderen 8, Basis und Nachbarort bleiben sicher.
    def plus(*paare):
        return tuple(sum(column) for column in zip(*paare))
    versorgt = mess.wochenluecke(bedarf, bedarf)
    mi_fehlt = mess.wochenluecke(bedarf, bedarf[:2] + [None] + bedarf[3:])
    alt = k1["regulaer"]
    neu = []
    for m in range(13):
        ziel = plus(*([mi_fehlt]*m + [versorgt]*(12-m) + [alt]*8))
        ausbau = mess.differenz(ziel, plus(*([alt]*20)))
        verbund = plus(ausbau, *([mess.differenz(alt, versorgt)]*4))
        neu.append(dict(unbekannte_mittwoche=m, ort_summe=ausbau,
                        K1_aenderung=[v/20 for v in ausbau], verbund_summe=verbund))
    return {"L1": l1, "K1_minuten": k1, "P09_zusatz_minuten": neu}


def demo():
    text = (ROOT / "demo.html").read_text(encoding="utf-8")
    data = json.loads(re.search(r"const data=(\[.*?\]);", text, re.S).group(1))
    pop = int(re.search(r"const population=(\d+);", text).group(1))
    check("4-6+Number(billion.value)" in text and "v*1e9*n*fraction/population" in text,
          "Demoregel prüfen")
    base = data[0][3][3]
    check(base == -32, "Demodaten prüfen")
    # Aus dem HTML übertragene Formel, keine Ausführung der Oberfläche.
    out = []
    for mrd in [3.6, 4.0, 4.4]:
        wert = base + mrd * 1e9 * 0.70 / pop
        out.append(dict(mrd=mrd, euro=wert, anzeige_euro=math.floor(wert+0.5)))
    return dict(zellen=sum(len(z) for f in data for z in f),
                leer=sum(v is None for f in data for z in f for v in z),
                fall="Single, 80000 Euro, Grüne, 70 Prozent", basis_euro=base,
                nenner=pop, rundungsprobe=out)


def r2():
    m = r.Modell()
    direkt = r.rechnen(m)
    variante = "Kein Antrag H1"
    richtig = r.rechnen(m, v=variante)
    kontrast = {}
    for name, ref in [("passend", richtig), ("unpassend", direkt)]:
        try:
            jahr = r.rechnen(m, "gruene", variante, ref)[2026]
        except (ValueError, AssertionError) as err:
            if name == "passend":
                raise
            kontrast[name] = {"abgelehnt": type(err).__name__}
            continue
        def rest(t):
            return t.hh["H1"]["Rest"] / 100
        kontrast[name] = dict(referenz=rest(ref[2026]), reform=rest(jahr),
                             vorteil=round(rest(jahr)-rest(ref[2026]), 2),
                             bedarf=jahr.staat["Bedarf"]/100)
    with (r.ORT / "ergebnisse" / "varianten.csv").open(encoding="utf-8") as f:
        csv_werte = {(z["Partei"], z["ID"], z["Variante"]): int(100 * Decimal(z["Vorteil"]))
                     for z in csv.DictReader(f, delimiter=";") if z["Jahr"] == "2026"}
    check(csv_werte["gruene", "H1", variante] == round(kontrast["passend"]["vorteil"]*100),
          "H1-Ausgabe abweichend")
    # Nur die nachgelagerte Verteilung des Jahres 2026 variieren. Keine Folgerunden.
    steuervgl = r.rechnen(m, v="Steuer")
    ergebnisse = {}
    for p in r.PARTEIEN:
        t = r.rechnen(m, p, "Direkt", direkt)[2026]
        s = r.rechnen(m, p, "Steuer", steuervgl)[2026]
        bedarf = max(0, t.staat["Bedarf"])
        def last(posten):
            w = {i: sum(t.journal.fluss[i, n] for n in posten) for i in m.r.hh}
            return r.teile(min(bedarf, r.anteil(sum(w.values()), 1000)), w)
        normal = last(["Lohn", "Ausschüttung"])
        probe = last(["Lohn"])
        check(sum(normal.values()) == sum(probe.values()) == bedarf, "Deckungsbetrag")
        faelle = {}
        for i in m.r.hh:
            brutto = t.hh[i]["Rest"] - direkt[2026].hh[i]["Rest"]
            a, b = brutto-normal[i], brutto-probe[i]
            check(a == s.hh[i]["Rest"]-steuervgl[2026].hh[i]["Rest"]
                  == csv_werte[p, i, "Steuer"], "Steuervergleich " + i)
            faelle[i] = dict(vor_finanzierung=brutto/100, mit_kapital=a/100,
                             nur_lohn=b/100, wechsel=a*b < 0)
        ergebnisse[p] = dict(zu_decken=bedarf/100, haushalte=faelle,
                            wechsel=sum(z["wechsel"] for z in faelle.values()))
    return dict(einheit="Euro, 2026", referenzfall=kontrast, finanzierung=ergebnisse,
                vorzeichenwechsel=sum(z["wechsel"] for z in ergebnisse.values()))


def lohn():
    from pilot.pruefungen.lohnmodell import mobilitaet as m
    a = m.a
    def lesedaten(p):
        return json.loads(p.read_bytes())
    full, raw = lesedaten(m.ZIEL), lesedaten(m.p.AUS/"Pfade.json")
    ep, fp = lesedaten(a.e.PLAN), lesedaten(a.f.PLAN)
    gew = a.d.gewichte(a.g.w.eingaben()[0])
    gew["april"] = {4: 1.0}
    y, key = "2022", "dauer"
    z = full[y]
    check(ep["d"][y]["art"] == "sofort", "Startprofil prüfen")
    jobs = a.f.zieljobs(fp, y)
    erw = (sum(x*b for x,b,_ in jobs), sum(x*math.log(b) for x,b,_ in jobs))
    daten = a.lesen(raw, y, key, m.p.pfad)
    pfade = {}
    for art in ("sofort", "rueckgang"):
        q = a.d.Verlauf(ep["d"][y]["wert"], art)
        vals = {p: a.m.auswerten(t["test"], y, q, gew, z["eta"][key],
                                z["regeln"][key][p], erw, False) for p,t in daten.items()}
        for p, out in vals.items():
            check(out["fenster"] == z["profile"][key][p]["fenster"], "Kurzfristfenster")
        euro = {p: v["t12"]["alle"]["euro"] for p,v in vals.items()}
        if art == "sofort":
            check(math.isclose(mean(euro.values()), z["mittel"][key]["t12"]["alle"]["euro"]),
                  "Basis stimmt nicht überein")
        pfade[art] = dict(gewicht_monat_3=q(3), gewicht_monat_13=q(13),
                          profile_euro=euro, mittel_euro=mean(euro.values()),
                          fenster_identisch=True, logpunkte={
                            n: mean(v["fenster"][n]["alle"]["monat"] for v in vals.values())
                            for n in a.d.FENSTER[y]})
    fehler = {}
    for k in ["L", "dauer"]:
        def mae(jahr, fenster):
            return mean(abs(v["fenster"][n]["alle"]["monat"]-full["ziele"][n]["monat"])
                        for v in full[jahr]["profile"][k].values() for n in fenster)
        teile = {jahr: mae(jahr, namen) for jahr,namen in a.d.FENSTER.items()}
        basis = mean(teile.values())
        check(math.isclose(basis, full["mae"][k]), "Referenzfehler")
        ohne = (mae("2015", ["welle15"]) + teile["2022"]) / 2
        fehler[k] = dict(je_reform=teile, kombiniert=basis, ohne_welle16=ohne)
    return dict(persistenz=pfade, mae_logpunkte=fehler)


def quellenprobe():
    # Werte von Hand aus den angegebenen Originaltabellen übernommen.
    return dict(bonin_tab_8_9={"aufstieg_gesamt_pct": 17.88+16.37,
                 "aufstieg_beschaeftigt_pct": 100*(17.88+16.37)/(59.19+17.88+16.37)},
                bossler_tab_B1_spalte_2_logpunkte=[
                    round(100*(k-0.0035), 2) for k in [0.0489, 0.0448, 0.0503]])


if __name__ == "__main__":
    daten = dict(messung=messung(), demo=demo(), r2=r2(), quellenprobe=quellenprobe())
    if (ROOT / "pilot/pruefungen/lohnmodell/mobilitaet.py").is_file() and (
            ROOT / "output/forschung/lohnmobilitaet/Ergebnisse.json").is_file():
        daten["M1"] = lohn()
    else:
        daten["M1"] = {"offen": "Lokale Erweiterung oder Ergebnisse fehlen."}
    print(json.dumps(daten, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False))
