"""Einzelregeln auf dem festen Stand von Lauf 4. Beträge intern in Cent."""
from dataclasses import dataclass, replace
from itertools import combinations

from ....programmauftrag.r2.abgleich.tarife import ecken, zonentarif
from ..regeln import (BLOECKE, PROGRAMM, Paket, ansprueche, cent, fordere, kindersatz,
                      rechnen, sozial, unterhalt, veranlagen)
from ..ueberleitung.steuer import NETTO

# Genau die Schritte vom bisherigen Hauptlauf zum bisherigen Nachbau.
# BSW-Kindergeld und steuerliche Prüfung variieren unabhängig voneinander.
REGELN = {
    "linke": {"schwelle": "53 % ab 70.000 statt 85.000 €",
              "anrechnung": "Kindergeld aufs Bürgergeld anrechnen"},
    "afd": {"satz": "Alle Grenzsätze um 1 Prozentpunkt senken",
            "kinderfrei": "12.000 € Kinderfreibetrag mit Günstigerprüfung",
            "parallel": "Wohngeld neben Grundsicherung im Alter zulassen"},
    "bsw": {"kindergeld": "Kindergeld auf 379 € im Monat erhöhen",
            "pruefung": "9.600 € Kinderfreibetrag mit Günstigerprüfung"},
}
BLOECKE_NACHBAU = {"schwelle": "tarif", "anrechnung": "hilfe", "satz": "tarif",
                   "kinderfrei": "familie", "parallel": "hilfe"}
# Weitere Alternativen beziehen sich immer auf den unveränderten Hauptlauf.
PROBEN = {
    "linke": {"gerade": "Grenzsatz linear von 14 auf 53 % bis 85.000 €",
              "erstattung": "2.028 € Gutschrift auch über die Steuerschuld hinaus",
              "staffel": "Kinderzuschlag nach Alter bis 379 € staffeln",
              "uv_frei": "Kindergeld beim Unterhaltsvorschuss ganz freistellen",
              "vorschuss": "Unterhaltsvorschuss bis 25 mit angenommener Bezugsquote"},
    "afd": {"bestand": "9.600 € Kinderfreibetrag mit Günstigerprüfung",
            "zusatz": "12.000 € Freibetrag zusätzlich zum vollen Kindergeld",
            "vorher": "Parallelbezug auf bereits vor der Reform Berechtigte begrenzen",
            "zuverdienst": "Rentenfreibetrag nur auf Erwerbseinkommen"},
    "bsw": {"ohne_soli": "360 € Kindergeld ohne weiteren Freibetrag",
            "unterhalt": "379 € Kindergeld bei festem Mindestunterhalt",
            "fest_pruefung": "379 € bei festem Mindestunterhalt und Günstigerprüfung",
            "grenze": "2.000 € Bruttorente als Freigrenze",
            "beitrag": "Beitragsfreibetrag auch für Renten",
            "grund": "Grundfreibetrag an fortgeschriebener EU-SILC-Schwelle",
            "spitze": "42 % erst ab 103.060 €"},
}


@dataclass(frozen=True)
class Lesart(Paket):
    wechsel: tuple = ()
    probe: str = ""

    def kinderwerte(self, n, k):
        kg, frei, hinzu = super().kinderwerte(n, k)
        if self.partei == "bsw":
            hoch = "kindergeld" in self.wechsel or self.probe in ("unterhalt", "fest_pruefung")
            kg = (37900 if hoch else 36000 if self.probe == "ohne_soli" else 25500)*k
            frei = 960000*k if "pruefung" in self.wechsel or self.probe == "fest_pruefung" else 0
            hinzu = (6 if n == 1 else 12)*kg
        if self.probe == "bestand":
            frei = 960000*k
        if self.probe == "zusatz":
            frei, hinzu = 1200000*k, 0
        return kg, frei, hinzu

    def mindestunterhalt(self, satz, kindergeld):
        if self.probe in ("unterhalt", "fest_pruefung"):
            return satz
        return super().mindestunterhalt(satz, kindergeld)

    def uv_anrechnung(self, kg):
        return 0 if self.probe == "uv_frei" else super().uv_anrechnung(kg)

    def parallel(self, f):
        if self.probe == "vorher":
            basis = Paket()
            konto, _ = veranlagen(f, basis)
            uv = unterhalt(f, basis, konto["kg"])
            return ansprueche(f, basis, konto, uv, vor_vorrang=True)[1] > 0
        return super().parallel(f)

    def gutschrift(self, kredit, steuer):
        if self.probe == "erstattung":
            return kredit
        return super().gutschrift(kredit, steuer)

    def hoechstbetraege(self, alter):
        if self.probe == "staffel":
            return tuple(max(29700, cent(37900*kindersatz(j), 47100)) for j in alter)
        return super().hoechstbetraege(alter)

    def rentenabzug(self, a, rente, lohn):
        if self.probe == "zuverdienst":
            return min(lohn, 1200000)
        if self.probe == "grenze":
            return rente if a.rente <= 2400000 and not (a.lohn or a.kapital) else 0
        return super().rentenabzug(a, rente, lohn)

    def beitraege(self, a, k):
        if self.probe == "beitrag":
            return sozial(a, k, self.p("sv"), self.mini_regel(), rente_frei=True)
        return super().beitraege(a, k)

    def steuer(self, x):
        if self.probe in ("grund", "spitze"):
            ((a, s), (b, t)), stufen = ecken("bsw", PROGRAMM)
            if self.probe == "grund":
                a = round(17334*NETTO)
            else:
                b = round(68480*a/12096)
            return zonentarif(max(0, x//100), ((a, s), (b, t)), stufen)
        return super().steuer(x)


def paket(p, wechsel=(), probe=""):
    fordere(p in REGELN and set(wechsel) <= REGELN[p].keys()
            and len(set(wechsel)) == len(wechsel)
            and (not probe or not wechsel and probe in PROBEN[p]), "Unbekannte Kombination")
    aus = {BLOECKE_NACHBAU.get(k) for k in wechsel}
    return Lesart(p, PROGRAMM, programmteile=tuple(b for b in BLOECKE if b not in aus),
                  wechsel=tuple(wechsel), probe=probe, gerade=probe == "gerade")


def szenarien(p):
    regeln = REGELN[p]
    for n in range(len(regeln)+1):
        for w in combinations(regeln, n):
            art = ("basis" if not n else "einzeln" if n == 1 else
                   "nachbau" if n == len(regeln) else "paar")
            yield art, "+".join(w) or "basis", paket(p, w)
    for probe in PROBEN[p]:
        yield "zusatz", probe, paket(p, probe=probe)


def mehrbetrag(f, m):
    """Weiterleitung an externe volljährige Kinder. Isoliert nur die UV-Differenz."""
    if not f.volljaehrig or len(f.erw) != 1:
        return 0.
    v = replace(f, vorschuss=True)
    mit = rechnen(v, replace(m, vorschuss_volljaehrig=True))
    ohne = rechnen(v, m)
    return .38*(mit[0][-1]-ohne[0][-1])/100
