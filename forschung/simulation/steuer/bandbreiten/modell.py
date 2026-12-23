"""Fünfter Steuerlauf. Festlegung der Regeln vor dem Vergleich mit dem ifo."""
from dataclasses import dataclass, replace

from ..lesarten.modell import paket
from ..regeln import BLOECKE, PROGRAMM, Paket, fordere
from ..vergleich import PARTEIEN
from .linke import Linke, aufteilung, zwischenpunkt


@dataclass(frozen=True)
class Variante:
    code: str
    titel: str
    paket: Paket
    art: str = "band"    # haupt und band bilden die Spanne, probe nur zur Diagnose


@dataclass(frozen=True)
class Kinderbetrag(Paket):
    partei: str = "bsw"
    leseart: str = PROGRAMM
    monat: int = 360
    fest: bool = False

    def __post_init__(self):
        super().__post_init__()
        fordere(self.partei == "bsw" and self.leseart == PROGRAMM
                and self.monat in (255, 360, 379), "Kindergeldvariante des BSW")

    def kinderwerte(self, n, k):
        kg = 100*self.monat*k
        return kg, 0, (6 if n == 1 else 12)*kg

    def mindestunterhalt(self, satz, kindergeld):
        return satz if self.fest else super().mindestunterhalt(satz, kindergeld)


def hauptlauf():
    """Aktuelles Regelwerk. Frühere Stände verwenden weiter die damaligen Pakete."""
    return {**{p: Paket(p, PROGRAMM) for p in PARTEIEN},
            "linke": Linke(),
            "afd": paket("afd", ("kinderfrei",)),
            "bsw": Kinderbetrag()}


def linke(anteile):
    punkt = zwischenpunkt()
    for kurve, text, bp in (("zonen", "Zwei Zonen wie bisher", 2397),
                            ("paar", "Zwischenwert aus Paarbeispiel", punkt),
                            ("linear", "Eine lineare Zone", 0)):
        for r in anteile:
            kv = r["kv_bp"]
            name = r["aufteilung"]
            satz = str(round(kv/100, 2)).replace(".", ",")
            yield Variante(kurve+"_"+name, text+" · "+satz+" % KV-Anteil",
                           Linke(knick=bp, kv=kv),
                           "haupt" if (kurve, name) == ("zonen", "geteilt") else "band")
    yield Variante("ohne_kapital", "Kontrolle ohne KV und Pflege auf Kapital",
                   Linke(kontrolle="ohne_kapital"), "probe")
    yield Variante("rv_gewinn", "Volle Rentenbeiträge auf sämtliche Gewinne",
                   Linke(kontrolle="rv_gewinn"), "probe")


def afd():
    # Der separate Bundestagsantrag ist die Quelle des Betrags. Die zusätzliche
    # volle Entlastung neben dem Kopfsplitting bleibt eine äußere Gegenprobe.
    for familie, text, m in (
            ("pruefung", "12.000 € mit Günstigerprüfung", paket("afd", ("kinderfrei",))),
            ("koepfe", "Nur Familiensplitting", paket("afd")),
            ("bestand", "9.600 € mit Günstigerprüfung", paket("afd", probe="bestand")),
            ("zusatz", "12.000 € zusätzlich zum Kindergeld", paket("afd", probe="zusatz"))):
        for senkung in (False, True):
            tarif = " · Sätze −1 Prozentpunkt" if senkung else " · bisherige Sätze"
            aktiv = tuple(k for k in m.programmteile if not (senkung and k == "tarif"))
            art = ("probe" if familie == "zusatz" else
                   "haupt" if familie == "pruefung" and not senkung else "band")
            yield Variante(familie+("_satz" if senkung else ""), text+tarif,
                           replace(m, programmteile=aktiv), art)


def bsw():
    for kg in (360, 255, 379):
        for fix in (False, True):
            if kg == 255 and fix:
                continue  # identischer Mindestunterhalt beim Ausgangsbetrag
            titel = str(kg)+" € Kindergeld"
            if kg != 255:
                titel += " · Mindestunterhalt "+("fest" if fix else "angepasst")
            yield Variante("kg"+str(kg)+("_fest" if fix else ""), titel,
                           Kinderbetrag(monat=kg, fest=fix),
                           "haupt" if kg == 360 and not fix else "band")


def szenarien(daten):
    anteile = list(aufteilung(daten))
    alle = {"linke": list(linke(anteile)), "afd": list(afd()), "bsw": list(bsw())}
    haupt = hauptlauf()
    for p, standard, weitere in (
        ("union", "Vermögenskarenz entfällt",
         [("karenz", "Übergang mit bisheriger Karenz",
           dict(programmteile=tuple(b for b in BLOECKE if b != "hilfe")))]),
        ("fdp", "Integrierte Leistung für Erwerbsfähige",
         [("getrennt", "Wohngeld und Kinderzuschlag getrennt", dict(zugang="getrennt"))]),
        ("gruene", "Keine zusätzlichen Beiträge auf Kapital",
         [("kapital_"+str(f), "KV und Pflege auf Kapital ab "+format(f, ",").replace(",", ".")+" €",
           dict(kapital_sv_frei=100*f)) for f in (1000, 6672)]),
        ("spd", "Übergang mit 650 € Minijobgrenze",
         [("umwandlung", "Umwandlung außer bei Rente und Ausbildung", dict(mini_uebergang=True))])):
        alle[p] = [Variante("standard", standard, haupt[p], "haupt")]
        alle[p].extend(Variante(k, t, replace(haupt[p], **argumente)) for k, t, argumente in weitere)
    fordere(alle.keys() == PARTEIEN.keys(), "Parteien")
    for p, auswahl in alle.items():
        fordere([v.paket for v in auswahl if v.art == "haupt"] == [haupt[p]]
                and len({v.code for v in auswahl}) == len(auswahl)
                and all(v.paket.partei == p and v.art in ("haupt", "band", "probe")
                        for v in auswahl), "Szenarien "+p)
    return alle, anteile
