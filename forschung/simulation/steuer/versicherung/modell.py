"""Festlegung der Versicherungsregeln, vor Einlesen der ifo-Ergebnisse."""
from dataclasses import dataclass

from ..bandbreiten.modell import szenarien
from ..regeln import fordere
from .beitraege import PaketSV, Regel


@dataclass(frozen=True)
class Variante:
    code: str
    titel: str
    paket: PaketSV
    art: str
    vorher: bool = False   # gleicher Umfang der betrachteten Maßnahmen wie in Lauf 5
    basis: str = "normal"


def varianten(daten):
    alt, _ = szenarien(daten)
    for p, auswahl in alt.items():
        union = p == "union"
        einbezug = p in ("linke", "bsw", "gruene", "spd")
        phasen = [("ziel", "Einkommensbeitrag" if einbezug else
                   "Kein neuer gesetzlicher Beitrag", Regel())]
        if union or einbezug:
            phasen.append(("regel", "Neue Fälle bis Regelbeitrag", Regel(rente="regel")))
        if union:
            phasen.append(("pflicht", "Gesetzlicher Einkommensbeitrag", Regel(rente="pflicht")))
        if einbezug:
            phasen.append(("bestand", "Bisherige Versichertenkreise", Regel("bestand", False)))
        haupt = None
        for v in auswahl:
            if v.art == "probe":
                continue
            for code, text, regel in phasen:
                zentral = v.code == "kapital_1000" if p == "gruene" else v.art == "haupt"
                art = "haupt" if code == "ziel" and zentral else "band"
                if art == "haupt":
                    haupt = v.paket
                titel = v.titel+" · "+text if len(phasen) > 1 else v.titel
                yield p, Variante(v.code+"_"+code, titel, PaketSV(v.paket, regel), art,
                                  code == ("bestand" if einbezug else "ziel"))
        fordere(haupt is not None, "Hauptrechnung "+p)
        if p in ("linke", "bsw"):
            yield p, Variante("nur_wechsel", "Wechsel der PKV ohne Rentenreform",
                              PaketSV(haupt, Regel("bestand")), "probe")
        if p in ("linke", "gruene"):
            yield p, Variante("voll", "Voller Satz auf neu einbezogenes Kapital",
                              PaketSV(haupt, Regel(kapital="voll")), "probe")
            yield p, Variante("ohne_neu", "Nur bisher beitragspflichtige Kapitalerträge",
                              PaketSV(haupt, Regel(kapital="ohne_neu")), "probe")
        for basis, name, satz in (("tief", "Private Prämien −20 %", 80),
                                  ("hoch", "Private Prämien +20 %", 120),
                                  ("tausch", "Andere Zuordnung innerhalb der Schichten", 100)):
            yield p, Variante(basis, name, PaketSV(haupt, Regel(praemie=satz)), "probe", basis=basis)
