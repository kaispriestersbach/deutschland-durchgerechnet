"""R2 · Gemeinsame Fälle, Jahresveranlagung und monatliche Leistungen in Cent."""
import hashlib
import json
from pathlib import Path
from dataclasses import dataclass

from ..r1 import modell as r1
from ..r1.konten import INLAND, Journal, anteil, cent, fordere, teile
from .tarife import konsum, steuer, vermoegen

ORT = Path(__file__).resolve().parent
PARTEIEN = r1.tabelle(ORT / "regeln.csv", "Partei")
VARIANTEN = ("Direkt", "Tarifalternative", "Vermögenstarif", "Keine Weitergabe", "Basis minus 20 %",
             "Vollbezug", "Kein Antrag H1", "Arbeitsverweigerung", "Zugang 9 Jahre",
             "Zugang 10 Jahre", "Rücklage H7", "Gastro schon 7 %", "Steuer", "Kürzung", "Kredit")


def eigentum(name, anteile, werte, pfad=()):
    fordere(name not in pfad, "Zirkuläre Beteiligung")
    if name in werte:
        fordere(name not in anteile, "Doppelte Bewertung")
        return werte[name]
    return sum(anteil(eigentum(ziel, anteile, werte, pfad+(name,)), bp)
               for ziel, bp in anteile[name].items())


class Modell:
    def __init__(self):
        register = r1.tabelle(ORT.parent / "r0/konsens/register.csv", "ID")
        self.regeln, self.w = {}, {}
        for partei, felder in PARTEIEN.items():
            for feld, ids in felder.items():
                if feld in ("Partei", "Offen"):
                    continue
                for nr in ids.split():
                    z = register[nr]
                    fordere(z["Programm"] == partei and nr not in self.regeln, nr)
                    self.regeln[nr] = z
                    if z["Wert"].isdigit():
                        self.w[nr] = int(z["Wert"])
        self.w["N10"] = tuple(map(int, register["N10"]["Wert"].split("/")))
        self.f = r1.tabelle(ORT / "faelle.csv", "ID")
        r = self.r = r1.Rahmen()
        kasse = r.d["Kasse_2025"]
        kasse.update(H8=400000, H9=300000, H10=1000000, H11=10000000, H12=100000)
        r.b["B2"]["Export"] += 2550000
        self.bestand = {}
        for i, f in self.f.items():
            f.update({k: int(v) for k, v in f.items() if k not in ("ID", "Typ") and v})
            if i not in r.hh:
                lohn = f["Monatslohn"]
                r.hh[i] = dict(Typ=f["Typ"], Betrieb="B2" if lohn else None,
                               Stunden=100 if lohn else 0, Lohn=lohn, Rente=100*f["Monatsrente"],
                               Jahre=0, Bedarf=125000 if i == "H12" else 0, Korb=100*f["Korb"])
                r.konten += (i,)
            fordere((f["Fix"]+f["Nahrung"]+f["Gastro"])*100 <= r.hh[i]["Korb"], i)
            privat = kasse[i]+100*(f["Immobilie"]+f["Depot"]-f["Schuld"])
            firma = eigentum(i, {"H4": {"Holding": 10000}, "Holding": {"B2": 5000}},
                             {"B2": 23600000000}) if i == "H4" else 0
            self.bestand[i] = privat, firma
        fordere(sum(self.bestand["H4"]) == r.hh["H4"]["Vermögen"] and
                set(self.f) == set(r.hh), "Bestand")
        r.stand = r.fingerabdruck()
        self.basis = r1.rechnen(r).jahre
        self.stand = self.fingerabdruck()

    def fingerabdruck(self):
        basis = [(jahr, t["Haushalte"], [vars(z) for z in t["Journal"].zeilen])
                 for jahr, t in self.basis.items()]
        daten = (self.r.fingerabdruck(), self.r.konten, self.f, self.w, self.bestand, basis)
        return hashlib.sha256(json.dumps(daten, sort_keys=True, default=str).encode()).hexdigest()


def grundzahlung(bedarf, lohn, rente, sonst, mittel, schon, entzug=6000):
    if mittel > schon:
        return 0
    return max(0, bedarf-anteil(lohn+rente, entzug)-sonst)


def budget(m, i, h, p, v, jahr):
    """Konstante Monatseinkünfte. Anspruch vor Bezugshürden, Leistung nach Hürden."""
    f, w, d = m.f[i], m.w, m.r.hh[i]
    est, kap, soli = steuer(h, f, p, w, v == "Tarifalternative")
    last = vermoegen(*m.bestand[i], p, w, v == "Vermögenstarif",
                     2000 if v == "Basis minus 20 %" else 0)
    kind = 25000*f["Kinder"]
    uv = 0
    if i == "H1":
        uv = 45000-anteil(kind, 100*w["gruene-z083005.1"] if p == "gruene" else 10000)
    bedarf = d["Bedarf"]
    if p == "linke" and bedarf and f["Erwachsene"]+f["Kinder"] == 1:
        bedarf = w["linke-23.1"]*100
    mittel = m.r.d["Kasse_2025"][i]+100*f["Depot"]
    if v == "Rücklage H7" and i == "H7":
        mittel += 1400100  # zusätzliches Depot, keine Zinsen
    schon = (1500000 if p == "union" or jahr > 2026 else 4000000)*f["Erwachsene"]
    anspruch = grundzahlung(bedarf, h["Lohn"]//12, h["Rente"]//12,
                             (h["ALG"]+h["Kapital"])//12+kind+uv, mittel, schon)
    if i == "H7" and p == "afd" and v.startswith("Zugang"):
        jahre = int(v.split()[1])
        if jahre < w["afd-24.2"] or jahr-2026 >= w["afd-24.3"]:
            anspruch = 0
    antrag = (f["Antrag"] or v == "Vollbezug" or (v == "Arbeitsverweigerung" and i == "H12")) and not (i == "H1" and v == "Kein Antrag H1")
    warte = f["Wartezeit"] if jahr == 2026 and v != "Vollbezug" else 0
    sperre = (p == "union" and v == "Arbeitsverweigerung" and not f["Ausnahme"]
              and (i == "H7" or f["Verstoß"]))
    monate = 12-warte if antrag and not sperre and anspruch else 0
    netto = (h["Lohn"]+h["Rente"]+h["Kapital"]+h["ALG"]-h["Beitrag"]-est-kap-soli-last
             + 12*(kind+uv)+monate*anspruch)
    return dict(ESt=est, Kapitalsteuer=kap, Soli=soli, Vermögensteuer=last, Kind=12*kind,
                Vorschuss=12*uv, Anspruch=12*anspruch, Bezug=monate*anspruch,
                Ausfallmonate=12-monate if anspruch else 0, Netto=netto)


def korbsaetze(p, w, gastro):
    essen = {"bsw": w["bsw-39.1"], "linke": 0, "spd": w["spd-29.4"]}.get(p, 7)
    lokal = {"afd": w["afd-46.2"], "bsw": w["bsw-39.2"], "fdp": w["fdp-11.1"],
             "union": w["union-8.2"]}.get(p, gastro)
    return essen, lokal


def haushalt(m, j, i, p, v, letztes):
    jahr, r, w, f = j.jahr, m.r, m.w, m.f[i]
    alt = m.basis[jahr]
    h = {k: alt["Haushalte"][i][k] for k in ("Lohn", "Rente", "Beitrag", "Kapital")}
    h["Kapital"] += 100*f["Zins"]
    j.buche(12, "Ausschüttung", "Ausland", i, 100*f["Zins"])
    satz = 100*w["linke-41.1"] if p == "linke" else r.s["ALG"]
    h["ALG"] = 12*anteil(letztes, satz) if i == "H6" and jahr == 2029 else 0
    b = budget(m, i, h, p, v, jahr)
    for k, zahlung in teile(b["ESt"], {"Bund": 50, "Länder": 35, "Kommunen": 15}).items():
        j.buche(12, "Tarif", i, k, zahlung)
    j.buche(12, "Kapitalabzug", i, "Bund", b["Kapitalsteuer"])
    j.buche(12, "Soli", i, "Bund", b["Soli"])
    j.buche(12, "Vermögensteuer", i, "Länder", b["Vermögensteuer"])
    gastro = 7 if v == "Gastro schon 7 %" else 19
    essen, lokal = korbsaetze(p, w, gastro)
    def preis(k):
        return round(f[k]*r.index[jahr])
    rabatt = ust = 0
    for k, vorher, neu in (("Nahrung", 7, essen), ("Gastro", gastro, lokal)):
        endpreis, steuerbetrag, _ = konsum(preis(k), vorher, neu, 0 if v == "Keine Weitergabe" else 10000)
        rabatt += preis(k)-endpreis
        ust += steuerbetrag
    inland = -alt["Journal"].fluss[i, "Konsum"]//12
    fordere(preis("Nahrung")+preis("Gastro") <= inland, "Korb")
    for monat in range(1, 13):
        j.buche(monat, "ALG", "Kassen", i, h["ALG"]//12)
        j.buche(monat, "Kind", "Bund", i, b["Kind"]//12)
        j.buche(monat, "Vorschuss", "Kommunen", i, b["Vorschuss"]//12)
        if monat > b["Ausfallmonate"]:
            j.buche(monat, "Grundzahlung", "Kommunen", i, b["Anspruch"]//12)
        j.buche(monat, "Konsum", i, "B1", inland-rabatt)
        j.buche(monat, "USt", "B1", "Bund", ust, beleg=i)
    korb = alt["Haushalte"][i]["Korb"]-12*rabatt
    fordere(j.saldo[i]+korb == b["Netto"], "Haushaltsbudget "+i)
    plus = None
    if h["Lohn"]:
        # Zehn Euro mehr je Monat, vor Finanzierung, mit derselben Beitragsgrenze.
        beitrag = anteil(min(1000, max(0, r.s["Grenze"]-h["Lohn"]//12)), r.s["Beitrag_je_Seite"])
        probe = dict(h, Lohn=h["Lohn"]+12000, Beitrag=h["Beitrag"]+12*beitrag)
        plus = budget(m, i, probe, p, v, jahr)["Netto"]-b["Netto"]
    return dict(**h, **b, USt=12*ust, Preisvorteil=12*rabatt, Korb=korb,
                Fix=12*preis("Fix"), Mehrnetto=plus)


@dataclass
class Jahr:
    stand: str
    partei: str
    variante: str
    journal: Journal
    hh: dict
    staat: dict
    kasse: dict


def rechnen(m, p="", v="Direkt", ref=None):
    fordere((p in PARTEIEN and ref is not None or not p and ref is None)
            and v in VARIANTEN, "Unbekannter Lauf")
    fordere(m.stand == m.fingerabdruck(), "Geänderte R2-Eingaben")
    if p:
        fordere(isinstance(ref, dict) and tuple(ref) == r1.JAHRE and all(
            isinstance(t, Jahr) and t.stand == m.stand and not t.partei and t.variante == v
            and t.journal.jahr == jahr for jahr, t in ref.items()), "Unpassende R2-Referenz")
    r, pfad, plan = m.r, {}, []
    kasse = r.d["Kasse_2025"].copy()
    lauf = r1.Lauf(weg=v if v in r1.WEGE else "Offen")
    for jahr in r1.JAHRE:
        j = Journal(jahr, r.konten)
        for z in m.basis[jahr]["Journal"].zeilen:
            if z.titel not in ("Tarif", "Kapitalabzug", "Grundzahlung", "Konsum", "ALG"):
                j.buche(z.monat, z.titel, z.von, z.an, z.betrag, z.art, z.beleg)
        letztes = cent(pfad[2028].hh["H6"]["Netto"], 12) if jahr == 2029 else 0
        hh = {i: haushalt(m, j, i, p, v, letztes) for i in m.f}
        basis = ref[jahr].journal.saldo if ref else j.saldo.copy()
        vorher, finanz = r1.finanzieren(r, lauf, j, basis, plan, kasse)
        liquid = r1.liquiditaet(j, kasse, m.basis[jahr]["Haushalte"])
        for i, a in hh.items():
            a["Zusatzlast"] = vorher[i]-j.saldo[i]
            a["Netto"] -= a["Zusatzlast"]
            a["Nach_Fixkosten"] = a["Netto"]-a["Fix"]
            a["Rest"] = a["Netto"]-a["Korb"]
            fordere(a["Rest"] == j.saldo[i], "Finanzierung")
        finanz["Tilgung_später"] = sum(x["Tilgung"] for x in plan if x["Jahr"] > jahr)
        finanz["Zins_später"] = sum(x["Zins"] for x in plan if x["Jahr"] > jahr)
        j.auszug(INLAND)
        fordere(sum(j.saldo.values()) == 0, "Jahressaldo")
        pfad[jahr] = Jahr(m.stand, p, v, j, hh, finanz, liquid)
    return pfad
