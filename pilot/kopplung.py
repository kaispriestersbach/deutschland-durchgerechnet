"""G5–G7 · Alternativen gegen ihre jeweilige Referenz, ohne gemeinsame Wirkung."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pilot.g1 import pruefen as g1
from pilot.g4 import pruefen as g4
from pilot.g5 import pruefen as g5
from pilot.g6 import pruefen as g6
from pilot.g7 import pruefen as g7


def fordere(ok, text):
    if not ok:
        raise ValueError(f"Vergleich G5–G7 · {text}")


def kennung(d):
    return sha256(json.dumps(d, ensure_ascii=False, sort_keys=True, allow_nan=False,
                             separators=(",", ":")).encode()).hexdigest()


def differenz(basis, reform, felder):
    fordere(all(type(d[k]) is int for d in (basis, reform) for k in felder),
            "Nur vollständige ganzzahlige Beträge in der jeweiligen Einheit")
    return {k: reform[k] - basis[k] for k in felder}


def strukturen(d, referenz):
    """Wie stark ändert sich die jeweilige Modellantwort bei anderer Struktur?"""
    return {v: {"wert": r, "abstand_zur_referenz": differenz(d[referenz], r, r.keys())}
            for v, r in d.items()}


def makro(varianten, j):
    felder = ["konsum_cent", "lohn_cent", "reallohn_cent_je_stunde", "schuld_ende_cent"]
    zeilen = {}
    for typ in ("statisch", "festpreis", "engpass", "niedrig", "hoch"):
        r = varianten[typ][j]
        fordere(all(r[arm]["rest"] == 0 for arm in ("basis", "reform")), "Bilanz")
        z = differenz(r["basis"], r["reform"], felder)
        fordere(g1.gleich(z, {k: r["differenz"][k] for k in felder}), "Salden")
        zeilen[typ] = z
    return strukturen(zeilen, "statisch")


def impuls(faelle, handel, j):
    """Überlappende Zahlungen nur einmal ausweisen. Keine weiteren Konten anlegen."""
    rechts = handel["einfach"]
    links = faelle["festpreis"][j]
    starr = faelle["statisch"][j]
    for arm in ("basis", "reform"):
        x, y = links[arm], rechts[arm]
        soll = 100000 if j >= "2026" and arm == "reform" else 0
        fordere(x["transfer_cent"] == y["transfer_cent"] == soll and
                x["erstimporte_cent"] == y["zusatzimporte_cent"] == soll*12//100,
                "Transfer oder erste Einfuhr nicht vergleichbar")
        fordere(starr[arm]["zins_cent"] == y["zinskosten_cent"], "Finanzierung")
    einmal = differenz(rechts["basis"], rechts["reform"], ["transfer_cent", "zusatzimporte_cent"])
    spaeter = differenz(links["basis"], links["reform"], ["zusatzimporte_cent", "zins_cent"])
    return {"transfer_cent": einmal["transfer_cent"],
            "importe_erste_runde_cent": einmal["zusatzimporte_cent"],
            "importe_weitere_runden_g5_cent": spaeter["zusatzimporte_cent"] - einmal["zusatzimporte_cent"],
            "zinsen_ohne_rueckfluss_cent": rechts["reform"]["zinskosten_cent"] - rechts["basis"]["zinskosten_cent"],
            "zinsen_mit_rueckfluss_g5_cent": spaeter["zins_cent"]}


def markt(handel):
    felder = ["transfer_cent", "zusatzimporte_cent", "exportmenge_stueck",
              "investition_cent", "zinskosten_cent"]
    zeilen = {}
    for typ in ("einfach", "partner", "investoren", "beide"):
        r = handel[typ]
        zeilen[typ] = differenz(r["basis"], r["reform"], felder)
    # Eine im gleichen Jahr beide Arme betreffende Änderung fällt in der Differenz weg.
    niveau = {typ: {k: handel[typ]["basis"][k] for k in felder} for typ in zeilen}
    return {"reform_minus_basis": strukturen(zeilen, "einfach"),
            "basis": strukturen(niveau, "einfach")}


def kapazitaet(monatsdaten, pfade):
    """Eine Wochenmessung je Stichtag. Kein Hochzählen zu einem Jahreswert."""
    felder = ["zugeteilt", "offen", "luecke_minuten", "entlastung_minuten"]
    monate = {}
    fordere(len(monatsdaten) == 13, "13 Monatsstände erwartet")
    for t, d in enumerate(monatsdaten):
        monat = f"{2026 + t//12}-{t%12+1:02}"
        fordere(d["monat"] == monat and d["t"] == t, "Monat")
        jahr = monat[:4]
        fordere(g1.gleich(pfade["konstant"]["jahre"][jahr],
                          pfade["bruch"]["jahre"][jahr]), "Kein vorgezogener Bruch")
        fordere((d["plaetze"], d["verdraengt"], d["netto"]) ==
                ((8, 0, 8) if t < 4 else (12, 4, 8)), "Vorlauf oder Verdrängung")
        zeilen = {}
        for typ in ("warteschlange", "agenten"):
            r = d[typ]
            fordere(0 <= r["zugeteilt"] <= d["plaetze"], "Kapazitätsgrenze")
            zeilen[typ] = {k: r[k] for k in felder}
            luecke = r["luecke_minuten"]
            fordere(luecke == r["offen"] * 15 and
                    r["entlastung_minuten"] == (r["zugeteilt"] - d["verdraengt"]) * 300,
                    "Kinder und Nachbarort nicht konsistent")
            zeilen[typ]["luecke_minuten"] = int(luecke)
        monate[monat] = strukturen(zeilen, "warteschlange")
    return monate


def abgleich(m, a, k):
    fordere(m["freigabe"] is m["kopplung"] is False and m["bip"] is None
            and all(m["module"]["G"+str(i)]["freigabe"] is False for i in range(1,8)),
            "Fachvoten und Kopplung sind offen")
    fordere(k["freigabe"] is False, "Auswahl der Zuteilung ist offen")
    pfade, paare = {}, {}
    for p in ("konstant", "bruch"):
        neu = g1.aussenpfad("W2", p)
        rahmen = g1.pruefe_paar(neu, m["pfade"][p]["aussenpfad"])
        h = a["paare"][p]
        fordere(h["kennung"] == rahmen["kennung"] and h["preisjahr"] == 2025
                and h["kopplung"] is False and h["gesamtwirkung"] is None,
                "Außenwirtschaft")
        energie = g4.uebergabe(neu, rahmen)
        werte = {(r["schluessel"][2], r["schluessel"][3]): r["energieausgaben_cent"]
                 for r in energie["zeilen"]}
        fordere(len(werte) == 42 and set(h["jahre"]) == set(rahmen["jahre"]),
                "Nicht deckungsgleicher Zeitraum")
        pfade[p] = rahmen
        jahre = {}
        for j, umfeld in rahmen["jahre"].items():
            fall = h["jahre"][j]
            fordere(g1.gleich(umfeld, fall["aussenpfad"]), "Externe Annahmen")
            fordere(fall["g4"]["erneut_gebucht_cent"] == 0 and
                    all(fall["g4"][arm+"_cent"] == werte[j, arm] for arm in ("basis", "reform")),
                    "Energie wird nur in G4 gebucht")
            jahre[j] = {"G5": makro(m["pfade"][p]["varianten"], j),
                        "G6": markt(fall["strukturen"]),
                        "abgleich": impuls(m["pfade"][p]["varianten"], fall["strukturen"], j)}
        paare[p] = {"kennung": neu["kennung"], "pfad_sha256": kennung(neu),
                    "jahre": jahre}
    for jahr in range(2025, 2030):
        fordere(g1.gleich(*(paare[p]["jahre"][str(jahr)] for p in paare)),
                "Unterschied vor dem Strukturbruch")
    return {"fassung": "G5–G7.1", "preisjahr": 2025, "daten": "Kunstfälle",
            "ausgaben_sha256": {"G5": kennung(m), "G6": kennung(a), "G7": kennung(k)},
            "paare": paare, "G7_monatsstaende": kapazitaet(k["monate"], pfade),
            "G7_ab_februar_2027": None, "kopplung": False, "freigabe": False,
            "bip": None, "gesamtwirkung": None, "gewichtung": None}


def bericht():
    return abgleich(*(modul.pruefe(modul.bericht()) for modul in (g5, g6, g7)))


def pruefe(daten):
    fordere(g1.gleich(daten, bericht()), "Geänderter Vergleich")
    return daten


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    d = bericht()
    if args.json:
        print(json.dumps(d, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    else:
        print("G5–G7 · 42 Jahresvergleiche und 13 Monatsstände. Keine Wirkungsfreigabe.")
        print("Juli 2026 · Agenten gegenüber Warteschlange",
              d["G7_monatsstaende"]["2026-07"]["agenten"]["abstand_zur_referenz"])
