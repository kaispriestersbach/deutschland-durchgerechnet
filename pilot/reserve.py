"""Wann reicht der Kassenbestand im Kunstfall? Eine Probe ohne Kredit- oder Verhaltensmodell."""
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pilot.e3.pruefen import bericht, pruefe


def kasse(rest_cent, sonstige_cent, anfang_cent=0):
    monate = ["2025-02", "2025-03", "2025-04"]
    if set(rest_cent) != set(monate) or set(sonstige_cent) != set(monate):
        raise ValueError("Drei vollständige Monate erforderlich")
    if type(anfang_cent) is not int or anfang_cent < 0:
        raise ValueError("Startreserve in ganzen Cent angeben")
    stand = anfang_cent
    saldo = {}
    for monat in monate:
        ein, aus = rest_cent[monat], sonstige_cent[monat]
        if (ein is not None and type(ein) is not int) or type(aus) is not int or aus < 0:
            raise ValueError("Beträge in ganzen Cent angeben")
        stand = stand + ein - aus if stand is not None and ein is not None else None
        saldo[monat] = stand
    bekannt = [x for x in saldo.values() if x is not None]
    bedarf = max([0] + [-x for x in bekannt])
    return {"saldo_cent": saldo, "zusaetzliche_reserve_cent": bedarf if stand is not None else None,
            "bereits_belegter_mindestbedarf_cent": bedarf,
            "grund": None if stand is not None else "Fehlender Monatsbeleg unterbricht die Saldenfolge"}


def probe():
    e3 = pruefe(bericht())
    return {"annahme": "Weitere, noch nicht abgezogene Ausgaben. Keine Aussage über den Bedarf in Deutschland.",
            "leistungsmonat": e3["monatsszenario"]["leistungsmonat"], "faelle": {
                key: {str(kosten): kasse(fall["rest_cent"], dict.fromkeys(fall["rest_cent"], kosten))
                      for kosten in (56000, 62000, 65000)}
                for key, fall in e3["verlaeufe"].items()}}


if __name__ == "__main__":
    print(json.dumps(probe(), ensure_ascii=False, indent=2))
