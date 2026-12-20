"""Jahresrechnung ausschließlich für die sieben erfundenen Erwachsenen in G2.1."""
from collections import defaultdict
from typing import NamedTuple

from pilot.b1.kern import wochenplan
from pilot.e2.struktur import quantile
from pilot.e4.pruefen import skala_zehntel


class Fall(NamedTuple):
    jahrgang: int
    haushalt: str
    jahreslohn_cent: int


FAELLE = {"A": Fall(1968, "H1", 3600000), "B": Fall(1978, "H1", 3000000),
          "T": Fall(1955, "H2", 2400000), "D": Fall(1968, "H3", 2700000),
          "E": Fall(1978, "H4", 3000000), "F": Fall(1988, "H5", 3600000),
          "G": Fall(1990, "H6", 4200000)}
WEGE = ("A", "B", "geteilt")
HISTORIEN = ("mit_lohn", "ohne_lohn")
TOD = (2033, 2046)


def fordere(ok, grund):
    if not ok:
        raise ValueError("G2 · " + grund)


def teile(cent, nenner):
    fordere(type(cent) is int and cent >= 0 and cent % nenner == 0,
            "Betrag nicht in ganzen Cent darstellbar")
    return cent // nenner


def woche(fenster):
    return [list(fenster) for _ in range(5)] + [[], []]


def pflegeweg(weg):
    """Eine vollständige technische Woche. Die Personen arbeiten ab 12 Uhr."""
    fordere(weg in WEGE, "Unbekannte Verteilung")
    minuten = {}
    abdeckung = [[] for _ in range(7)]
    for p in ("A", "B"):
        if weg == "geteilt":
            aktiv = [(480, 600)] if p == "A" else [(600, 720)]
        else:
            aktiv = [(480, 660), (600, 720)] if p == weg else []
        arbeit = [] if p == weg else [(720, 960 if weg == "geteilt" else 1200)]
        probe = wochenplan(woche(aktiv), woche(arbeit))
        fordere(probe["passend"] == 0, "Gleichzeitige Erwerbsarbeit und Pflege")
        minuten[p] = probe["bedarf_minuten"]
        for tag, einsatz in zip(abdeckung, woche(aktiv)):
            tag.extend(einsatz)
    probe = wochenplan(woche([(480, 720)]), abdeckung)
    fordere(probe["passend"] == sum(minuten.values()) == 1200, "Pflegebedarf abgleichen")
    return minuten


def biografie(person, weg, historie, gutschrift, zugang, tod):
    """Die Vorgeschichte beginnt mit dem 20. Lebensjahr, vor 2025 ohne Kassenbuch."""
    fordere(person in FAELLE and historie in HISTORIEN and type(gutschrift) is bool
            and type(zugang) is int and zugang in (65, 67)
            and type(tod) is int and tod in TOD, "Unvollständige Biografieannahmen")
    f = FAELLE[person]
    pflege = pflegeweg(weg).get(person, 0)
    rentenjahr = f.jahrgang + (67 if person == "T" else zugang)
    jahre = {}
    anspruch = beitragsjahre = erwerbsjahre = 0
    for j in range(f.jahrgang + 20, 2046):
        if person == "T" and j >= tod:
            break
        minuten = pflege if 2026 <= j <= 2028 else 0
        ruhestand = j >= rentenjahr
        unbekannt = person == "D" and 1998 <= j <= 2007
        pause = unbekannt and historie == "ohne_lohn"
        ausfall = teile(f.jahreslohn_cent * minuten, 1200)
        brutto = 0 if ruhestand or pause else f.jahreslohn_cent - ausfall
        ersatz = teile(ausfall, 2) if gutschrift else 0
        an = ag = teile(brutto, 10)
        staat = teile(ersatz, 5)
        beitragsjahre += int(an + ag + staat > 0)
        erwerbsjahre += int(brutto > 0)
        anspruch += teile(brutto + ersatz, 100)
        leistung = anspruch if ruhestand else 0
        jahre[j] = {
            "status": "Rente" if ruhestand else "Pflegepause" if minuten == 1200 else
                      "Teilzeit" if minuten else "Lücke" if pause else "Vollzeit",
            "vorgeschichte_offen": unbekannt, "rentenzugang": j == rentenjahr,
            "erwerbsjahre": erwerbsjahre, "beitragsjahre": beitragsjahre,
            "pflege_minuten_woche": minuten, "lohn": brutto, "an": an, "ag": ag,
            "pflegebeitrag_staat": staat, "anwartschaft": anspruch, "rente": leistung,
            "einkommen": brutto - an + leistung,
        }
    return jahre


def bilanz(zeilen, reserve):
    fordere(type(reserve) is int and reserve >= 0, "Anfangsreserve")
    fordere(set(zeilen) in (set(FAELLE), set(FAELLE) - {"T"}), "Personenkreis")
    for p, r in zeilen.items():
        minuten = r["pflege_minuten_woche"]
        fordere(type(minuten) is int and minuten in (0, 600, 1200)
                and (not minuten or p in ("A", "B")), "Pflegezuordnung")
        ausfall = teile(FAELLE[p].jahreslohn_cent * minuten, 1200)
        fordere(r["pflegebeitrag_staat"] in (0, teile(ausfall, 10))
                and r["rente"] == (r["anwartschaft"] if r["status"] == "Rente" else 0)
                and r["lohn"] == (0 if r["status"] == "Rente" else FAELLE[p].jahreslohn_cent - ausfall)
                and r["an"] == r["ag"] == teile(r["lohn"], 10)
                and r["einkommen"] == r["lohn"] - r["an"] + r["rente"]
                and all(type(r[k]) is int and r[k] >= 0
                        for k in ("an", "ag", "einkommen", "pflegebeitrag_staat", "rente")),
                "Personenkonto prüfen")
    b = {k: sum(z[k] for z in zeilen.values())
         for k in ("lohn", "an", "ag", "pflegebeitrag_staat", "rente", "einkommen")}
    vor_zuschuss = reserve + b["an"] + b["ag"] + b["pflegebeitrag_staat"] - b["rente"]
    zuschuss = max(0, -vor_zuschuss)
    ende = vor_zuschuss + zuschuss
    konten = {"betriebe": -b["lohn"] - b["ag"], "haushalte": b["einkommen"],
              "staat": -zuschuss - b["pflegebeitrag_staat"], "kasse": ende - reserve}
    fordere(sum(konten.values()) == 0, "Ungedeckte Buchung")
    return dict(b, reserve_anfang=reserve, reserve_ende=ende, zuschuss=zuschuss,
                konten=konten, rest=sum(konten.values()))


def verteilung(jahr, zeilen, fest):
    haushalte = defaultdict(list)
    for p in zeilen:
        haushalte[FAELLE[p].haushalt].append(p)
    konten = {}
    for h, personen in haushalte.items():
        betrag = sum(zeilen[p]["einkommen"] for p in personen)
        skala = skala_zehntel([jahr - FAELLE[p].jahrgang for p in personen])
        wert = teile(10 * betrag, skala)
        konten[h] = {"einkommen": betrag, "aequivalenz_cent": wert, "personen": personen}
        for p in personen:
            zeilen[p]["aequivalenz_cent"] = wert
    median, = quantile([(z["aequivalenz_cent"], 1) for z in zeilen.values()], [50])
    grenze = teile(3 * median, 5)
    if fest is None:
        fest = grenze
    gruppen = {}
    for geb in sorted({f.jahrgang for f in FAELLE.values()}):
        ids = [p for p in zeilen if FAELLE[p].jahrgang == geb]
        aeltere = [p for p in ids if jahr - geb >= 65]
        gruppe = {"lebend": len(ids), "ab65": len(aeltere),
                  "pflege_minuten_woche": sum(zeilen[p]["pflege_minuten_woche"] for p in ids)}
        for name, schwelle in (("fest", fest), ("beweglich", grenze)):
            betroffen = [p for p in aeltere if zeilen[p]["aequivalenz_cent"] < schwelle]
            gruppe[name] = {"personen": betroffen,
                            "risiko": [len(betroffen), len(aeltere)] if aeltere else None}
        gruppen[str(geb)] = gruppe
    return {"fest": fest, "beweglich": grenze, "median": median,
            "haushalte": konten, "kohorten": gruppen}


def lauf(weg, historie, gutschrift, zugang, tod):
    folgen = {p: biografie(p, weg, historie, gutschrift, zugang, tod) for p in FAELLE}
    reserve, fest = 0, None
    ergebnis = {}
    for jahr in range(2025, 2046):
        zeilen = {p: reihe[jahr] for p, reihe in folgen.items() if jahr in reihe}
        b = bilanz(zeilen, reserve)
        v = verteilung(jahr, zeilen, fest)
        fordere(sum(h["einkommen"] for h in v["haushalte"].values()) == b["einkommen"],
                "Haushaltseinkommen abgleichen")
        reserve, fest = b["reserve_ende"], v["fest"]
        ergebnis[str(jahr)] = {"personen": zeilen, "bilanz": b, **v}
    return ergebnis
