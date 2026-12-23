"""Öffentliche Gruppenmittel und separate Modellversuche. Kein personenbezogener Rücktest."""
import argparse
from dataclasses import asdict
from itertools import product
import json
from math import exp, log, sqrt
from pathlib import Path
from statistics import mean, stdev

from .modell import (FORMEN, GRENZE, MECHANISCH, OHNE, REAKTION, T, Job, Mobilitaet,
                     abrechnung, brutto, panel, schocks, verlauf)
from .vergleich import schichten
from .versuch import betroffene

DATEN = Path(__file__).with_name("oeffentlich.json")
WOCHEN = 4.345
LERNJAHRE = ("2012", "2013")
TESTJAHRE = ("2014", "2015")


def anpassen(e6, e12, b6, b12):
    """Quoten als Anteile. Stationäres Zweizustandsmodell, kein Rückweg zum alten Betrieb."""
    if not (0 < e12 < e6 < 1 and 0 < b12 <= b6 <= e6 and b12 <= e12):
        raise ValueError("Unplausible Verbleibsquoten")
    # Verlust nach zwölf Monaten = Verlust nach sechs Monaten mal (1 + lambda**6).
    r = (e6 - e12) / (1 - e6)
    if not 0 < r < 1:
        raise ValueError("Keine zulässige monatliche Dynamik")
    summe = 1 - r ** (1 / 6)
    ab = summe * (1 - e6) / (1 - r)
    ein = summe - ab
    # Kleinste Quadrate in log(B_t) = t * log(p), ohne Konstante.
    p = exp((6 * log(b6) + 12 * log(b12)) / (6**2 + 12**2))
    wechsel = 1 - p / (1 - ab)
    if min(ab, ein, wechsel) < 0:
        raise ValueError("Negative Übergangsrate")
    a, e, w = (round(x * 10000) for x in (ab, ein, wechsel))
    return Mobilitaet(a, a, e, w)


def erwartung(raten):
    """Erwartungswerte exakt zur Übergangslogik ohne Reform. Anfangs je 1/3 pro Form."""
    # Verteilung je Form und Kennzeichen 'noch im ursprünglichen Hauptbetrieb'.
    zustand = {(f, alt): float(alt) / len(FORMEN) for f in FORMEN for alt in (True, False)}
    aus = 0.
    ziele = []
    w, f, e = (x / 10000 for x in (raten.wechsel, raten.formwechsel, raten.ein))
    for monat in range(1, 13):
        neu = dict.fromkeys(zustand, 0.)
        pause = aus * (1 - e)
        for form in FORMEN:
            neu[form, False] += aus * e / len(FORMEN)
        for (form, alt), masse in zustand.items():
            verlust = masse * raten.abgang(form) / 10000
            pause += verlust
            rest = masse - verlust
            neu[form, alt] += rest * (1 - w) * (1 - f)
            for ziel in FORMEN:
                neu[ziel, False] += rest * w / len(FORMEN)
                neu[ziel, alt] += rest * (1 - w) * f / len(FORMEN)
        aus, zustand = pause, neu
        if monat in (6, 12):
            ziele.append((sum(neu.values()), sum(neu[k, True] for k in FORMEN)))
    return [ziele[0][0], ziele[1][0], ziele[0][1], ziele[1][1]]


def iab_vergleich(gruppen):
    ergebnis = {}
    for name, jahre in gruppen.items():
        for j in LERNJAHRE + TESTJAHRE:
            if len(jahre[j]) != 4 or any(type(x) is not int or not 0 <= x <= 1000 for x in jahre[j]):
                raise ValueError("Je vier Quoten in Promille erforderlich")
        training = [jahre[j] for j in LERNJAHRE]
        mittel = [mean(x) / 1000 for x in zip(*training)]
        raten = anpassen(*mittel)
        # 0,1 Prozentpunkte Druckgenauigkeit. Eckwerte sind keine Vertrauensgrenzen.
        ecken = [anpassen(*(x + y for x, y in zip(mittel, delta)))
                 for delta in product((-.0005, .0005), repeat=4)]
        spannweite = {}
        for feld in ("ab_kurz", "ein", "wechsel"):
            werte = [getattr(v, feld) for v in ecken]
            spannweite[feld] = [min(werte), max(werte)]
        modelle = dict(kunst=erwartung(Mobilitaet()), angepasst=erwartung(raten),
                       mittel=mittel, letzter=[x / 1000 for x in training[-1]])
        test = {j: [x / 1000 for x in jahre[j]] for j in TESTJAHRE}
        fehler = {k: [100 * (a - b) for zeile in test.values()
                      for a, b in zip(prognose, zeile)] for k, prognose in modelle.items()}
        ergebnis[name] = dict(raten_je_10000=asdict(raten), rundungsecken=spannweite,
                              anteile=modelle, beobachtet=test,
                              fehler_pp=fehler, mae_pp={k: mean(map(abs, v)) for k, v in fehler.items()})
    return ergebnis


def lohn_test(d):
    """Frühere Gruppenstunden mit für den jeweiligen Termin vorgegebenem Lohnboden."""
    monate = d["monate"]
    lernen = [f"{j}-04" for j in range(2015, 2020)]
    testen = ["2022-04", "2022-07", "2022-10"] + [f"{j}-04" for j in range(2023, 2027)]
    if monate != ["2014-04"] + lernen + testen or set(d["formen"]) != set(FORMEN):
        raise ValueError("Unerwartete Gruppen oder Zeitpunkte")
    if (len(d["untergrenze_cent"]) != len(monate)
            or any(type(x) is not int or x <= 0 for x in d["untergrenze_cent"][1:])):
        raise ValueError("Lohnpfad unvollständig")
    ergebnis = {}
    for form, daten in d["formen"].items():
        if any(len(daten[k]) != len(monate) or any(type(x) is not int or x <= 0 for x in daten[k])
               for k in ("woche_zehntel", "monat_euro", "stunde_cent")):
            raise ValueError("Zeitreihe unvollständig")
        wochen = [x / 10 for x in daten["woche_zehntel"]]
        std = dict(kunst=FORMEN[form], angepasst=WOCHEN * mean(wochen[1:6]),
                   letzter=WOCHEN * wochen[5])
        # Alle drei festen Profile erhalten dieselben gesetzlichen Stundensätze.
        ausgabe = []
        for i in range(6, len(monate)):
            lohn = d["untergrenze_cent"][i] / 100
            modell = {k: h * lohn for k, h in std.items()}
            # Gesonderter Vergleich mit laufender Aktualisierung, kein fester Stand von 2019.
            modell["fortlaufend"] = WOCHEN * wochen[i-1] * lohn
            modell["brutto_unveraendert"] = daten["monat_euro"][i-1]
            if i >= 9:
                # Zusätzliche Gegenprobe, trainiert nur auf April, Juli und Oktober 2022.
                modell["fest_2022"] = WOCHEN * mean(wochen[6:9]) * lohn
            ist = daten["monat_euro"][i]
            ausgabe.append(dict(monat=monate[i], ist=ist, modell=modell,
                                fehler={k: v - ist for k, v in modell.items()}))
        ergebnis[form] = dict(stunden=std, pruefwerte=ausgabe,
                              mae_euro={k: mean(abs(z["fehler"][k]) for z in ausgabe)
                                        for k in ausgabe[0]["modell"]},
                              mae_ab_2023={k: mean(abs(z["fehler"][k]) for z in ausgabe[3:])
                                           for k in ausgabe[-1]["modell"]})
    return ergebnis


def einfuehrung(d):
    """Statische R1-Rechnung am 2014er Jobmix, keine Fortschreibung individueller Jobs."""
    out = {}
    for form, z in d["formen"].items():
        satz = z["stunde_cent"][0]
        if not 0 < satz < GRENZE:
            raise ValueError("Ausgangsgruppe muss unter dem Lohnboden liegen")
        # Benachbarte ganzzahlige Jobstunden mischen, um den Mittelwert exakt zu erreichen.
        stunden = z["woche_zehntel"][0] / 10 * WOCHEN
        h = int(stunden)
        def betrag(zeit):
            return abrechnung(Job("H", "A", form, satz, zeit), T, MECHANISCH).brutto / 100
        modell = (1 - (stunden - h)) * betrag(h) + (stunden - h) * betrag(h + 1)
        out[form] = dict(stunden=stunden, modell=modell, april_2014=z["monat_euro"][0],
                         april_2015=z["monat_euro"][1], april_2016=z["monat_euro"][2],
                         jobs_tsd=z["jobs_tsd_april_2014"])
    gesamt = sum(z["jobs_tsd"] for z in out.values())
    return dict(formen=out, festes_gewicht={k: sum(z["jobs_tsd"] * z[k] for z in out.values()) / gesamt
                for k in ("modell", "april_2014", "april_2015", "april_2016")})

def szenarien(iab, laeufe=16, seed=2015, regionen=24):
    """Übertragung jeweils eines ganzen Ratenprofils auf dieselben synthetischen Personen."""
    if laeufe < 2:
        raise ValueError("Für Streuung mindestens zwei Starts")
    personen = list(panel(seed, regionen))
    ids = set(betroffene(schichten(personen)))
    zielgruppe = [p for p in personen if p.id in ids]
    profile = {"kunst": Mobilitaet(), **{k: Mobilitaet(**v["raten_je_10000"]) for k, v in iab.items()}}
    resultate = {}
    for name, raten in profile.items():
        werte = []
        for start in range(seed, seed + laeufe):
            umfeld = schocks(start, regionen)
            def monatswert(regel):
                return mean(brutto(tuple(verlauf(p, start, regel, umfeld, mobilitaet=raten))[-1])
                            for p in zielgruppe) / 100
            werte.append(monatswert(REAKTION) - monatswert(OHNE))
        resultate[name] = dict(mittel_euro=mean(werte), mcse_euro=stdev(werte)/sqrt(laeufe),
                               laeufe_euro=werte)
    return dict(n=len(ids), starts=[seed, seed + laeufe - 1], regionen=regionen, profile=resultate)


def bericht(daten, laeufe=16):
    iab = iab_vergleich(daten["iab"]["gruppen"])
    lohn = lohn_test(daten["destatis"])
    return dict(status="Retrospektiver Gruppenvergleich und synthetische Sensitivität",
                freigabe=False, personenbezogener_januarverdienst=None, reformbeitrag=None,
                iab=iab, lohn=lohn, einfuehrung=einfuehrung(daten["destatis"]),
                mae_euro={k: mean(v["mae_euro"][k] for v in lohn.values())
                          for k in lohn["voll"]["mae_euro"]},
                mae_ab_2023={k: mean(v["mae_ab_2023"][k] for v in lohn.values())
                             for k in lohn["voll"]["mae_ab_2023"]},
                szenarien=szenarien(iab, laeufe))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ausgabe", type=Path, default=Path("output/forschung/kalibrierung"))
    parser.add_argument("--laeufe", type=int, default=16)
    args = parser.parse_args()
    ergebnis = bericht(json.loads(DATEN.read_text(encoding="utf-8")), args.laeufe)
    args.ausgabe.mkdir(exist_ok=True, parents=True)
    (args.ausgabe / "Ergebnisse.json").write_text(
        json.dumps(ergebnis, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print("Fehler in Euro", ergebnis["mae_euro"])
    for k, v in ergebnis["iab"].items():
        print(k, "Fehler in Prozentpunkten", v["mae_pp"])
