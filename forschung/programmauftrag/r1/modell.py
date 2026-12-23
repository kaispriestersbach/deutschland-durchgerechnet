"""Direkte Monatsrechnung für #80. Eurobeträge intern in ganzen Cent."""
import csv
from collections import Counter
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
import hashlib
import json
from pathlib import Path
from typing import Optional

from ..r0 import fallproben
from ..r0.p1 import proben as p1
from .konten import INLAND, OEFFENTLICH, DRITTE, Journal, anteil, cent, dienst, fordere, teile

ORT = Path(__file__).resolve().parent
P1 = ORT.parent / "r0/p1"
JAHRE = (2026, 2027, 2028, 2029)
WEGE = ("Offen", "Steuer", "Kürzung", "Kredit")
PAKET = ("Lohn", "Freibetrag", "Rente", "Auftrag")
OPTIONEN = PAKET + ("Geburt", "Versicherung", "Weiterarbeit", "Grenze", "Übertrag",
                     "Kapital", "Vermögen", "Abreise", "Prüfung", "Fonds", "Energie",
                     "P1-Projekt", "Wohnungen", "Rechtsprüfung")


@dataclass(frozen=True)
class Lauf:
    regeln: tuple = ()
    weg: str = "Offen"
    start: int = 2026
    rentenfolge: str = "Zuschlag zuerst"
    zielindex: bool = False
    zins: int = 300
    kreditgrenze: Optional[int] = None
    vermoegen: str = "Stufen"
    vorbeitraege: Optional[int] = None
    konzern: bool = False
    konsum_schuetzen: bool = False

    def __post_init__(self):
        fordere(len(set(self.regeln)) == len(self.regeln) and set(self.regeln) <= set(OPTIONEN),
                "Unbekannte oder doppelte Modellregel")
        fordere(self.weg in WEGE and self.start in (2026, 2027), "Unbekannter Weg oder Beginn")
        fordere(not self.konsum_schuetzen or self.weg == "Kürzung", "Schutz nur bei Rückforderung")
        fordere(self.start == 2026 or "Geburt" not in self.regeln, "Geburt vor Testbeginn")
        fordere(self.rentenfolge in ("Zuschlag zuerst", "Untergrenze zuerst")
                and self.vermoegen in ("Stufen", "Gesamtwert"), "Auslegung fehlt")
        fordere(type(self.zins) is int and self.zins >= 0 and
                all(x is None or (type(x) is int and x >= 0)
                    for x in (self.kreditgrenze, self.vorbeitraege)), "Fehlende oder ungültige Parameter")

    def limit(self, rahmen):
        return rahmen.g["Kreditgrenzen"]["Bund"] if self.kreditgrenze is None else self.kreditgrenze


def tabelle(datei, key):
    with datei.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    ergebnis = {z[key]: z for z in rows}
    fordere(len(rows) == len(ergebnis), "Doppelte Schlüssel")
    return ergebnis


class Rahmen:
    """Ein gemeinsamer, versionierter Satz Eingaben für Referenz und Reformen."""
    def __init__(self, referenzindex=False, entzug=6000):
        self.d = json.loads((ORT / "eingaben.json").read_text(encoding="utf-8"))
        self.pfad = tabelle(P1 / "pfad.csv", "Jahr")
        self.r = tabelle(P1 / "positionen.csv", "Regel")
        self.index = dict(p1.zeitpfad(self.pfad))
        self.referenzindex = referenzindex
        fordere(type(entzug) is int and 0 <= entzug <= 10000, "Entzugssatz fehlt")
        self.entzug = entzug
        self.hh, self.b = self.d["Haushalte"], self.d["Betriebe"]
        self.s, self.g = self.d["Sätze"], self.d["Staat"]
        self.konten = tuple(self.hh) + tuple(self.b) + OEFFENTLICH + DRITTE
        for z in self.r.values():
            z["Wert"] = z["Wert_im_Register"]
        fordere(self.d["Wissen"] == p1.SCHLUSS.isoformat() and self.d["Modus"] == "Wahl"
                and self.d["Preisbasis"] == 2025 and tuple(self.d["Vergleich"]) == JAHRE
                and self.d["Anschluss"] == [2035, 2045], "Fremder Referenzstand")
        fordere(len(set(self.konten)) == len(self.konten), "Mehrdeutige Konten")
        fordere(set(self.d["Kasse_2025"]) == set(self.konten) - set(DRITTE)
                and all(type(x) is int and x >= 0 for x in self.d["Kasse_2025"].values()),
                "Unbekannte Anfangsliquidität")
        for h in self.hh.values():
            fordere(all(type(h[k]) is int and h[k] >= 0 for k in
                        ("Stunden", "Lohn", "Rente", "Jahre", "Bedarf", "Korb"))
                    and (h["Betrieb"] in self.b if h["Stunden"] else h["Betrieb"] is None),
                    "Unvollständiger Haushalt")
        self.stand = self.fingerabdruck()

    def fingerabdruck(self):
        return hashlib.sha256(json.dumps(
            [self.d, self.pfad, self.r, self.referenzindex, self.entzug, self.index],
            sort_keys=True, default=str).encode()).hexdigest()

    def wert(self, regel):
        return int(fallproben.wert(self.r, regel) * 100)

    def frei(self, jahr, lauf, aktiv):
        if "Freibetrag" in aktiv:
            wert = self.wert("afd-49.1")
            index = lauf.zielindex
        else:
            wert = int(self.pfad[str(jahr)]["Grundfreibetrag_EUR"]) * 100
            index = self.referenzindex
        return round(wert * self.index[jahr] / self.index[2026]) if index else wert

    def real(self, betrag, jahr):
        return round(betrag * 100 / self.index[jahr])


def haushalt(r, lauf, j, h, aktiv, zustand):
    """Jahressummen für die Steuer aus den tatsächlich modellierten Monaten."""
    jahr, d, s = j.jahr, r.hh[h], r.s
    frei = r.frei(jahr, lauf, aktiv)
    if h == "H2" and "Übertrag" in aktiv:
        frei *= 2
    rentenbetrag = d["Rente"]
    if "Rente" in aktiv and rentenbetrag:
        rentenbetrag = int(fallproben.mindestrente(
            r.r, d["Jahre"], Decimal(rentenbetrag) / 100, reihenfolge=lauf.rentenfolge) * 100)
    grenze = s["Grenze"]
    if "Grenze" in aktiv:
        grenze *= int(r.r["linke-24.3"]["Wert"])
    if h == "H2" and "Geburt" in aktiv and jahr == 2026:
        leistung = r.wert("N70")
        vorher = d["Vorbeiträge"] if lauf.vorbeitraege is None else lauf.vorbeitraege
        if vorher >= leistung:
            j.buche(1, "Erstattung", "Bund", h, leistung)
        else:
            zustand["Guthaben"] = leistung
    steuerbasis = gezahlt = monate = stunden = 0
    for m in range(1, 13):
        if h == "H7" and "Abreise" in aktiv and (jahr, m) >= (2027, 7):
            continue  # Außerhalb der beobachteten Bevölkerung. Kein Einkommenswert.
        monate += 1
        arbeitslos = h == "H6" and jahr == 2029
        zeit = 0 if arbeitslos else d["Stunden"]
        stunden += zeit
        lohn = d["Lohn"]
        if "Lohn" in aktiv:
            lohn = max(lohn, r.wert("spd-26.1"))
        brutto = lohn * zeit
        if brutto:
            if h == "H6":
                zustand["Beitragsmonate"] += 1
            j.buche(m, "Lohn", d["Betrieb"], h, brutto)
            beitrag = anteil(min(grenze, brutto), s["Beitrag_je_Seite"])
            gutschrift = min(beitrag, zustand["Guthaben"]) if h == "H2" else 0
            if gutschrift:
                zustand["Guthaben"] -= gutschrift
                j.buche(m, "Beitragsersatz", "Bund", "Kassen", gutschrift, beleg=h)
            j.buche(m, "AN-Beitrag", h, "Kassen", beitrag - gutschrift)
            j.buche(m, "AG-Beitrag", d["Betrieb"], "Kassen", beitrag, beleg=h)
        j.buche(m, "Rente", "Kassen", h, rentenbetrag)
        alg = 0
        if arbeitslos:
            dauer = (p1.anspruch(zustand["Beitragsmonate"], date(2026, 1, 1), r.r)
                     if "Versicherung" in aktiv else 12)
            if m <= dauer:
                alg = anteil(zustand["Letztes_Netto"], s["ALG"])
            j.buche(m, "ALG", "Kassen", h, alg)
        aussch = d.get("Ausschüttung", 0) if m == 12 else 0
        tariflohn = brutto
        if h == "H5" and "Weiterarbeit" in aktiv:
            tariflohn = max(0, brutto-r.wert("union-22.3"))
        steuerbasis += tariflohn + rentenbetrag
        if aussch:
            j.buche(m, "Ausschüttung", "B2", h, aussch)
            einbehalten = anteil(aussch, s["Kapital"])
            j.buche(m, "Kapitalabzug", h, "Bund", einbehalten)
            if "Kapital" in aktiv:
                steuerbasis += aussch
                gezahlt += einbehalten
        # Monatlicher Abschlag mit Jahresausgleich. Vorauszahlungen nur einmal anrechnen.
        soll = anteil(max(0, steuerbasis - cent(frei*m, 12)), s["Tarif"])
        differenz = soll - gezahlt
        for k, betrag in teile(abs(differenz), {"Bund": 50, "Länder": 35, "Kommunen": 15}).items():
            if differenz < 0:
                j.buche(m, "Tarif", k, h, betrag)
            else:
                j.buche(m, "Tarif", h, k, betrag)
        gezahlt = soll
        if h == "H6" and jahr == 2028 and m == 12:
            zustand["Letztes_Netto"] = brutto - beitrag - differenz
        entzug = r.entzug if h == "H1" else s["Entzug"]
        transfer = max(0, d["Bedarf"] - anteil(brutto + rentenbetrag, entzug) - alg)
        j.buche(m, "Grundzahlung", "Kommunen", h, transfer)
        korb = round(d["Korb"] * r.index[jahr] / 100)
        importwert = anteil(korb, s["Import"])
        j.buche(m, "Konsum", h, "B1", korb - importwert)
        j.buche(m, "Import", h, "Ausland", importwert)
    if h == "H4" and "Vermögen" in aktiv:
        stufen = {"bsw-21."+str(i): {"Wert": w}
                  for i, w in enumerate(r.r["N10"]["Wert"].split("/"), 1)}
        last = fallproben.vermoegen(stufen, d["Vermögen"] // 100, variante=lauf.vermoegen)
        j.buche(12, "Vermögensteuer", h, "Länder", int(last*100))
    return dict(Monate=monate, Stunden=stunden, Freibetrag=frei, Tarifbasis=steuerbasis,
                Guthaben=zustand["Guthaben"] if h == "H2" else 0)

def wirtschaft(r, lauf, j, aktiv):
    g, jahr = r.g, j.jahr
    for m in range(1, 13):
        for b, d in r.b.items():
            j.buche(m, "Export", "Ausland", b, d["Export"])
            j.buche(m, "Vorleistung", b, "Ausland", d["Vorleistung"])
        for k in INLAND[:3]:
            j.buche(m, "Beschaffung", k, "B2", g["Kauf_" + k])
        j.buche(m, "Zuschuss", "Bund", "Kassen", g["Zuschuss_Kassen"])
        j.buche(m, "Zuschuss", "Bund", "Kommunen", g["Zuschuss_Kommunen"])

    # Grundauftrag wird ersetzt. Kofinanzierung schafft keinen zweiten Auftrag.
    neu = "Auftrag" in aktiv and jahr == lauf.start
    j.buche(6, "Bau", "Kommunen", "B2", g["Projekt_neu" if neu else "Projekt_alt"], "Investition")
    if neu:
        j.buche(6, "EU-Anteil", "EU", "Kommunen", g["EU"])
        j.buche(6, "Landesanteil", "Länder", "Kommunen", g["Land"])
    # Separater Rückvergleich mit dem kleinen Q02-Beispiel, hier 1 Einheit = 1 Euro.
    probe = "P1-Projekt" in aktiv and jahr == lauf.start
    j.buche(6, "Kleinauftrag", "Bund", "B1", 12000 if probe else 2000, "Investition")
    if probe:
        j.buche(6, "Projektanteil", "EU", "Bund", 1000)
        j.buche(6, "Projektanteil", "Länder", "Bund", 1000)
        j.buche(6, "Projektanteil", "H4", "Bund", 1000)

    energie = "Energie" in aktiv
    j.buche(12, "CO₂", "B1", "Bund", g["CO2"])
    j.buche(12, "Vorbindung", "Bund", "B2", g["Gebunden"])
    j.buche(12, "Stromsteuer", "B1", "Bund", 0 if energie else g["Stromsteuer"])
    j.buche(12, "Netzhilfe", "Bund", "B1", g["Netz"] if energie else 0)
    if "Fonds" in aktiv:
        if jahr == lauf.start:
            j.buche(12, "Förderdarlehen", "Bund", "B2", g["Darlehen"], "Darlehen")
            j.buche(12, "Anteilserwerb", "Bund", "B2", g["Beteiligung"], "Beteiligung")
        for a in dienst(lauf.start, g["Darlehen"], 200, 2):
            if a["Jahr"] == jahr:
                j.buche(12, "Rückfluss", "B2", "Bund", a["Tilgung"], "Rückfluss")
                j.buche(12, "Zinsertrag", "B2", "Bund", a["Zins"], "Darlehenszins")
    alt = list(dienst(2025, g["Alt_Bund"], g["Zins"], g["Laufzeit"]))[jahr-2026]
    j.buche(12, "Altzins", "Bund", "Kapitalmarkt", alt["Zins"], "Zins")
    j.buche(12, "Alttilgung", "Bund", "Kapitalmarkt", alt["Tilgung"], "Tilgung")


def finanzieren(r, lauf, j, basis, plan, kasse):
    """Erst die direkte Änderung sichern, dann zusätzliche Finanzierung buchen."""
    vorher = {k: j.saldo[k] for k in r.konten}
    direkt = {k: vorher[k] - basis[k] for k in INLAND}
    bedarf = -sum(direkt.values())
    # Modellwahl: die übrigen Inlandsebenen auf ihre Referenzkasse zurückführen.
    for k in INLAND[1:]:
        if direkt[k] > 0:
            j.buche(12, "Ausgleich", k, "Bund", direkt[k])
        else:
            j.buche(12, "Ausgleich", "Bund", k, -direkt[k])
    schuldendienst = 0
    for rate in plan:
        if rate["Jahr"] == j.jahr:
            for art in ("Zins", "Tilgung"):
                j.buche(12, art, "Bund", "Kapitalmarkt", rate[art], art, str(rate["Aufnahme"]))
                schuldendienst += rate[art]
    offen = max(0, bedarf + schuldendienst)
    art = lauf.weg
    ausfall = 0
    if art in ("Steuer", "Kürzung"):
        # Nachgelagerte Jahresabrechnung ohne erneute Anrechnung als Einkommen.
        posten = ("Lohn", "Ausschüttung") if art == "Steuer" else ("Grundzahlung",)
        gewichte = {h: sum(j.fluss[h, p] for p in posten) for h in r.hh}
        limit = (anteil(sum(gewichte.values()), 1000) if art == "Steuer"
                 else sum(gewichte.values()))
        for h, zahlung in teile(min(offen, limit), gewichte).items():
            if art == "Kürzung":
                if lauf.konsum_schuetzen:
                    einziehbar = min(zahlung, max(0, kasse[h] + vorher[h]))
                    ausfall += zahlung - einziehbar
                    zahlung = einziehbar
                j.buche(12, "Rückforderung", h, "Kommunen", zahlung, "Ausgabenkorrektur")
            else:
                j.buche(12, art, h, "Bund", zahlung)
        if art == "Kürzung":
            j.buche(12, art, "Kommunen", "Bund", min(offen, limit)-ausfall)
    elif art == "Kredit":
        # Keine Anschlusskredite für Zinsen oder fällige Tilgung.
        neu = min(max(0, bedarf), lauf.limit(r))
        if neu:
            j.buche(12, "Kredit", "Kapitalmarkt", "Bund", neu, "Kredit")
            plan.extend(dienst(j.jahr, neu, lauf.zins, r.g["Laufzeit"]))
    rest = sum(j.saldo[k] - basis[k] for k in INLAND)
    fordere(all(j.saldo[k] == basis[k] for k in INLAND[1:]), "Ebenenausgleich")
    fordere(rest == -bedarf - schuldendienst + sum(j.fluss["Bund", t] for t in WEGE[1:]),
            "Fehlerhafte Deckung")
    return vorher, dict(Bedarf=bedarf, Schuldendienst=schuldendienst, Ausfall=ausfall,
                        Zusatzsteuer=j.fluss["Bund", "Steuer"], Kürzung=j.fluss["Bund", "Kürzung"],
                        Neu=j.fluss["Bund", "Kredit"], Lücke=max(0, -rest), Frei=max(0, rest))


def private_konten(r, j, vorher, personen):
    haushalte, betriebe = {}, {}
    for h, z in personen.items():
        def fluss(*titel):
            return sum(j.fluss[h, t] for t in titel)
        kosten = -fluss("Konsum", "Import")
        netto = j.saldo[h] + kosten
        fordere(netto == fluss("Lohn", "Rente", "ALG", "Ausschüttung", "Grundzahlung", "Erstattung",
                               "AN-Beitrag", "Tarif", "Kapitalabzug", "Vermögensteuer",
                               "Steuer", "Rückforderung", "Projektanteil"), "Haushaltsbudget")
        haushalte[h] = dict(**z, Lohn=fluss("Lohn"), Rente=fluss("Rente"), ALG=fluss("ALG"),
                            Leistung=fluss("Grundzahlung"), Erstattung=fluss("Erstattung"),
                            Kapital=fluss("Ausschüttung"), Beitrag=-fluss("AN-Beitrag"),
                            Einkommensteuer=-fluss("Tarif", "Kapitalabzug"), Vermögensteuer=-fluss("Vermögensteuer"),
                            Projektanteil=-fluss("Projektanteil"), Vorher=vorher[h]+kosten,
                            Zusatzlast=vorher[h]-j.saldo[h], Netto=netto, Real=r.real(netto, j.jahr),
                            Korb=kosten, Rest=j.saldo[h])
    for b in r.b:
        def fluss(*titel):
            return sum(j.fluss[b, t] for t in titel)
        umsatz = fluss("Konsum", "Beschaffung", "Bau", "Kleinauftrag", "Vorbindung", "Export")
        kosten = -fluss("Lohn", "AG-Beitrag", "Vorleistung", "CO₂", "Stromsteuer")
        operativ = umsatz - kosten + fluss("Netzhilfe")
        finanzen = fluss("Förderdarlehen", "Anteilserwerb", "Rückfluss", "Zinsertrag")
        fordere(operativ + finanzen + fluss("Ausschüttung") == j.saldo[b], "Betriebssaldo")
        betriebe[b] = dict(Umsatz=umsatz, Lohn=-fluss("Lohn"), Arbeitgeber=-fluss("AG-Beitrag"),
                           Vorleistung=-fluss("Vorleistung"), Energie=-fluss("CO₂", "Stromsteuer", "Netzhilfe"),
                           Operativ=operativ, Ausschüttung=-fluss("Ausschüttung"), Finanzierung=finanzen,
                           Kassenänderung=j.saldo[b])
    return haushalte, betriebe

@dataclass
class Ergebnis:
    stand: str
    lauf: Lauf
    jahre: dict
    plan: list


def liquiditaet(j, kasse, personen):
    """Monatsende nach Saldierung. Fehlbeträge sind Warnungen, keine neuen Kredite."""
    monate = [Counter() for _ in range(12)]
    for z in j.zeilen:
        monate[z.monat-1][z.von] -= z.betrag
        monate[z.monat-1][z.an] += z.betrag
    ergebnis = {}
    for konto, anfang in kasse.items():
        wert = tief = anfang
        erster = None
        beobachtet = personen[konto]["Monate"] if konto in personen else 12
        for nr, monat in enumerate(monate, 1):
            fordere(sum(monat.values()) == 0, "Monat nicht ausgeglichen")
            wert += monat[konto]
            if nr <= beobachtet:
                tief = min(tief, wert)
                if wert < 0 and erster is None:
                    erster = nr
        fordere(wert-anfang == j.saldo[konto], "Jahresbewegung fehlt")
        kasse[konto] = wert
        ergebnis[konto] = dict(Anfang=anfang if beobachtet else None,
                               Ende=wert if beobachtet == 12 else None,
                               Minimum=tief if beobachtet else None, Erster_Fehler=erster,
                               Fehlbetrag=max(0, -tief) if beobachtet else None)
    return ergebnis


def rechnen(r, lauf=Lauf(), referenz=None):
    fordere(r.stand == r.fingerabdruck(), "Geänderte Ausgangsdaten")
    if referenz is None:
        fordere(lauf == Lauf(), "Erst die Referenz rechnen")
    else:
        fordere(referenz.stand == r.stand and referenz.lauf == Lauf(), "Inkompatible Referenz")
    plan, jahre = [], {}
    kasse = r.d["Kasse_2025"].copy()
    zustand = dict(Guthaben=0, Beitragsmonate=0)
    schuld, forderung, anteile = r.g["Alt_Bund"], 0, 0
    for jahr in JAHRE:
        aktiv = set(lauf.regeln) if jahr >= lauf.start else set()
        j = Journal(jahr, r.konten)
        personen = {h: haushalt(r, lauf, j, h, aktiv, zustand) for h in r.hh}
        wirtschaft(r, lauf, j, aktiv)
        basis = referenz.jahre[jahr]["Journal"].saldo if referenz else j.saldo.copy()
        vorher, finanz = finanzieren(r, lauf, j, basis, plan, kasse)
        haushalte, betriebe = private_konten(r, j, vorher, personen)
        liquid = liquiditaet(j, kasse, personen)
        staat = {}
        for k in OEFFENTLICH + ("Inland",):
            gruppe = INLAND if k == "Inland" else [k]
            z = j.auszug(gruppe)
            direkt = sum(vorher[t] - basis[t] for t in gruppe)
            delta = sum(j.saldo[t] - basis[t] for t in gruppe)
            grenze = lauf.limit(r) if k in ("Bund", "Inland") else r.g["Kreditgrenzen"].get(k)
            fordere(grenze is None or z["Kredit"] <= grenze, "Synthetische Kreditgrenze")
            staat[k] = dict(**z, Direkt=direkt, Delta=delta, Offen=max(0, -delta) if k != "EU" else None,
                            Kreditgrenze=grenze, Kasse_Anfang=sum(liquid[t]["Anfang"] for t in gruppe),
                            Kasse_Ende=sum(liquid[t]["Ende"] for t in gruppe))
        innen = staat["Inland"]
        for titel in ("Primärsaldo", "Finanzierungssaldo", "Nettokredit", "Kassenänderung"):
            fordere(innen[titel] == sum(staat[k][titel] for k in INLAND), "Konsolidierung " + titel)
        fordere(innen["Offen"] == finanz["Lücke"] and sum(j.saldo.values()) == 0, "Gesamtabgleich")
        anfang = schuld
        schuld += innen["Nettokredit"]
        forderung += innen["Darlehen"] - innen["Rückfluss"]
        anteile += innen["Beteiligung"]
        folge = [x for x in plan if x["Jahr"] > jahr]
        rest = sum(x["Tilgung"] for x in folge)
        alt = list(dienst(2025, r.g["Alt_Bund"], r.g["Zins"], r.g["Laufzeit"]))[jahr-2026]
        fordere(schuld == alt["Rest"] + rest and forderung >= 0, "Bestand und Bewegung")
        frei, fehl = p1.co2(r.g["CO2"], r.g["Gebunden"],
                           r.g["Stromsteuer"] if "Energie" in aktiv else 0,
                           r.g["Netz"] if "Energie" in aktiv else 0)
        wohnungen = None
        if "Wohnungen" in aktiv:
            wohnungen = p1.wohnungen([set(range(1600)), set(range(1600, 3001))],
                                     int(r.r["linke-7.3"]["Wert"]), lauf.konzern)
        z = dict(**finanz, Schuld_Anfang=anfang, Schuld_Ende=schuld, Zusatzschuld=rest,
                 Künftige_Zinsen=sum(x["Zins"] for x in folge), Forderung=forderung, Anteile=anteile,
                 CO2_Rest=frei, CO2_Fehlbetrag=fehl, Wohnungen=wohnungen,
                 Rechtsstand=p1.gesetz("Rechtsprüfung" in aktiv, False, False),
                 Monate=sum(h["Monate"] for h in haushalte.values()),
                 Netto=sum(h["Netto"] for h in haushalte.values()),
                 Betriebssaldo=sum(b["Operativ"] for b in betriebe.values()))
        jahre[jahr] = dict(Journal=j, Haushalte=haushalte, Betriebe=betriebe, Staat=staat,
                           Liquidität=liquid, Ergebnis=z)
    return Ergebnis(r.stand, lauf, jahre, plan)


def status(ergebnis):
    """Technischer Deckungsstatus. Keine fachliche oder rechtliche Freigabe."""
    luecke = sum(j["Ergebnis"]["Lücke"] for j in ergebnis.jahre.values())
    folge = sum(z["Zins"] + z["Tilgung"] for z in ergebnis.plan if z["Jahr"] > JAHRE[-1])
    if "Rechtsprüfung" in ergebnis.lauf.regeln:
        stand = "ohne Geldbewertung"
    elif "Wohnungen" in ergebnis.lauf.regeln:
        stand = "Bewertung offen"
    elif luecke or folge:
        stand = "Deckung offen"
    elif any(x["Fehlbetrag"] for j in ergebnis.jahre.values() for x in j["Liquidität"].values()):
        stand = "Liquidität fehlt"
    else:
        stand = "im Ausschnitt gedeckt"
    return stand, luecke, folge
