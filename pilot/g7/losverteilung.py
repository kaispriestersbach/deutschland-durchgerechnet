"""G7 · Exakte Losverteilung für die feste P09-Kapazitätsfolge."""
from collections import defaultdict
from fractions import Fraction as F
import json
from math import comb

from pilot.g7.pruefen import lade, WEGE
from pilot.g7.modell import fordere, lauf


def ziehung(n, k, m, x):
    if not (0 <= x <= k and 0 <= m-x <= n-k):
        return F()
    return F(comb(k, x)*comb(n-k, m-x), comb(n, m))


def gemeinsam(regel, rechte):
    """Wahrscheinlichkeit für x sofortige und y kumulierte Spätdienstplätze."""
    fordere(regel in WEGE and type(rechte) is int and 0 <= rechte <= 10, "Regel oder Rechte")
    if regel == "warteschlange":
        return {(0, min(2, rechte)): F(1)}
    k = rechte if regel == "los_fest" else 10
    n = 10 + k
    m = min(n, 12)
    result = defaultdict(F)
    for x in range(9):
        for z in range(m-8+1):
            p = ziehung(n, k, 8, x) * ziehung(n-8, k-x, m-8, z)
            if p:
                result[min(rechte, x), min(rechte, x+z)] += p
    fordere(sum(result.values()) == 1, "Wahrscheinlichkeitsmasse")
    return dict(result)


def auswertung(regel, rechte):
    a = gemeinsam(regel, rechte)
    endstand = min(10 + rechte, 12)
    sofort = sum(x*p for (x, y), p in a.items())
    spaet = sum(y*p for (x, y), p in a.items())
    warten = (4*(10-sofort) + 8*(10-spaet))/10
    direkt = (4*(2+sofort) + 8*(10-endstand+spaet))/10
    # Bei der Warteschlange gehen zuerst bis zu zwei Rechte an feste Kennungen.
    if regel == "warteschlange":
        anteile = [F(i < spaet) for i in range(10)]
    elif regel == "los_fest":
        anteile = [spaet/rechte if i < rechte else F() for i in range(10)]
    else:
        anteile = [spaet/10]*10
    fordere(sum(anteile) == spaet, "Anteile")
    return {"verteilung": [{"sofort": x, "bis_t12": y, "anteil": str(p)}
                            for (x, y), p in sorted(a.items())],
            "erwartete_wartemonate": {"direkt": str(direkt), "diensttausch": str(warten),
                                      "gesamt": str((direkt+warten)/2)},
            "chance_diensttausch_je_kind": list(map(str, anteile))}


def bericht():
    v, plan = lade("forschung/p09/vertrag.json"), lade("pilot/g7/plan.json")
    fordere(plan["gruppen"] == {"direkt": list(range(10)), "diensttausch": list(range(10, 20))},
            "Ausgangsrang")
    monate, _ = lauf(v, plan, "warteschlange", 3, 37)
    fordere([m["plaetze"] for m in monate] == [8]*4+[12]*9, "Anderer Kalender")
    return {"typ": "Kunstfall", "freigabe": False, "externe_pruefung": None,
            "rechte": {str(r): {w: auswertung(w, r) for w in WEGE} for r in range(11)}}


if __name__ == "__main__":
    print(json.dumps(bericht(), indent=2, ensure_ascii=False))
