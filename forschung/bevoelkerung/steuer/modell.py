"""Verfeinerung von #92 für die Steuer- und Transferrechnung, Monatswerte in Euro."""
from collections import defaultdict
import csv
from dataclasses import dataclass, replace
from pathlib import Path

from bevoelkerung.modell import Haushalt, haushalte, wert
from programmauftrag.r1.konten import cent, fordere, teile

ORT = Path(__file__).resolve().parent
FELDER = {"Erwerb": "erwerb", "Kapital": "vermoegenseinkommen", "Brutto": "brutto",
          "Netto": "netto", "Kindergeld": "kindergeld_mittel", "Oeffentlich": "oeffentlich"}


def lesen(name):
    with (ORT/(name+".csv")).open(encoding="utf-8") as datei:
        return list(csv.DictReader(datei, delimiter=";"))


@dataclass(frozen=True)
class Fall:
    quelle: str
    gruppe: str
    h: Haushalt
    null_belegt: bool = False


def aufteilen(daten, tab):
    """Erhalte jedes Profilgewicht und die Summe der angenommenen Zahlungen."""
    allein = defaultdict(list)
    for h in daten:
        if h.typ == "Allein":
            allein[h.ab].append(h)
        else:
            gruppe = {"Alleinerziehend": "AE", "PaarMitKind": "PK"}.get(h.typ)
            g = gruppe+h.kinder if gruppe and h.kinder != "Anzahl offen" else ""
            yield Fall(h.id, g, h)


    for ab, haushalt in allein.items():
        gruppen = ("F", "M")
        anteile = {g: wert(tab[g, ab]["Tausend"]) for g in gruppen}
        fordere(all(anteile.values()), "Fehlendes Gewicht Alleinlebende")
        gesamt = teile(sum(h.gewicht for h in haushalt), anteile)
        empfang = sum(h.gewicht for h in haushalt if h.algii)
        mittel = {g: wert(tab[g, ab]["ALGII"]) for g in gruppen}
        basis = anteile
        if empfang and None not in mittel.values():
            # Der angenommene Zahlbetrag ist in der Ausgangszelle konstant.
            basis = {g: anteile[g]*mittel[g] for g in gruppen}
        mit = teile(empfang, basis)
        ohne = {g: gesamt[g]-mit[g] for g in gruppen}
        for h in haushalt:
            for g, w in teile(h.gewicht, mit if h.algii else ohne).items():
                if w:
                    yield Fall(h.id, g, replace(h, id=h.id+"-"+g, gewicht=w))


def zielwerte(block, tab, spalte, feld):
    """Erhalte das Elternmittel auf den Gruppen mit publizierter Angabe."""
    mittel = getattr(block[0].h, feld)
    anteile = defaultdict(int)
    ziel = {}
    for f in block:
        z = tab.get((f.gruppe, f.h.ab))
        if z and wert(z[spalte]) is not None and wert(z["Tausend"]):
            anteile[f.gruppe] += f.h.gewicht
            ziel[f.gruppe] = wert(z[spalte])
    if mittel is None or len(ziel) < 2:
        return {}
    # Absolute Unterschiede der veröffentlichten Untergruppen erhalten.
    korrektur = cent(sum((mittel-ziel[g])*w for g, w in anteile.items()), sum(anteile.values()))
    return {g: x+korrektur for g, x in ziel.items()}


def verteile_rest(faelle, betrag):
    """Öffentliche Zahlungen dürfen die bereits zugeordneten Komponenten nicht unterschreiten."""
    offen = {f.h.id: f.h for f in faelle}
    rest = betrag*sum(h.gewicht for h in offen.values())
    minimum = {i: (h.algii or 0)+(h.kindergeld_mittel or 0) for i, h in offen.items()}
    ausgabe = {}
    while offen:
        niveau = cent(rest, sum(h.gewicht for h in offen.values()))
        fest = [i for i in offen if minimum[i] > niveau]
        if not fest:
            ausgabe.update(dict.fromkeys(offen, niveau))
            break
        for i in fest:
            ausgabe[i] = minimum[i]
            rest -= minimum[i]*offen.pop(i).gewicht
        fordere(rest >= 0, "Öffentlicher Gesamtbetrag zu niedrig")
    return ausgabe


def fein(daten=None, ohne_klammern=False):
    """Identische Ursprungsgewichte. Keine Schätzung unterdrückter Einzelbeträge."""
    tab = {(z["Gruppe"], int(z["Ab"])): z for z in lesen("untergruppen")}
    fordere(len(tab) == 72, "EVS-Tabellen unvollständig")
    if ohne_klammern:
        tab = {k: {s: "/" if x.startswith("(") else x for s, x in z.items()} for k, z in tab.items()}
    bloecke = defaultdict(list)
    for f in aufteilen(haushalte() if daten is None else daten, tab):
        bloecke[f.h.typ, f.h.ab].append(f)
    for block in bloecke.values():
        ziele = {feld: zielwerte(block, tab, spalte, feld) for spalte, feld in FELDER.items()}
        for g in sorted({f.gruppe for f in block}):
            faelle = [f for f in block if f.gruppe == g]
            werte = {feld: z[g] for feld, z in ziele.items() if g in z}
            # Untergrenzen für die bestehende Zuordnung beim Ändern beider Felder beachten.
            oeffentlich = werte.pop("oeffentlich", faelle[0].h.oeffentlich)
            kg = werte.pop("kindergeld_mittel", faelle[0].h.kindergeld_mittel)
            temporaer = [replace(f, h=replace(f.h, kindergeld_mittel=kg,
                         oeffentlich=max(oeffentlich, (kg or 0)+(f.h.algii or 0)))) for f in faelle]
            zahlungen = verteile_rest(temporaer, oeffentlich)
            for ursprung, f in zip(faelle, temporaer):
                h = replace(f.h, **werte, oeffentlich=zahlungen[f.h.id])
                rest = ursprung.h.sonstiges_brutto
                if rest is not None:
                    # Verschiedene fehlende Untergruppen je Komponente. Brutto konsistent bilden.
                    h = replace(h, brutto=h.erwerb+h.vermoegenseinkommen+h.oeffentlich+rest)
                zeile = tab.get((g, h.ab))
                belegt = bool(h.algii is None and zeile and wert(zeile["Tausend"])
                               and zeile["ALGII"] == "–")
                yield replace(f, h=h, null_belegt=belegt)
