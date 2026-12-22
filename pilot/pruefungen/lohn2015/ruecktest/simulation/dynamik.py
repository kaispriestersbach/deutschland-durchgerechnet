"""Zusätzliche Liquiditätsrechnung und gemeinsamer Offline-Bericht der beiden Kunstversuche."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from . import leistungsverlauf as l, schocktest as s


def reserve(monatswerte, anteil):
    """Kleinster Anfangsbestand ohne Kredit. Nur ganze Cent werden zurückgelegt."""
    if type(anteil) is not int or anteil not in (0, 50, 100) or not monatswerte:
        raise ValueError("Monatswerte und bekannte Sparannahme erforderlich")
    verlauf = []
    rest = 0
    for z in monatswerte:
        if any(type(z[k]) is not int for k in ("verfuegbar_cent", "bedarf_cent")) or z["bedarf_cent"] < 0:
            raise ValueError("Ganze Cent und nichtnegativer Bedarf erforderlich")
        differenz = z["verfuegbar_cent"] - z["bedarf_cent"]
        rest += min(0, differenz) + max(0, differenz)*anteil//100
        verlauf.append(rest)
    return max(0, -min(verlauf))


def beispiel(v):
    monate = v["monate"]
    if tuple(z["monat"] for z in monate) != l.MONATE:
        raise ValueError("Monate fehlen oder sind vertauscht")
    saldo = 0
    for z in monate:
        f = z["laufend_cent"]+z["nachzahlung_cent"]-z["rueckzahlung_cent"]
        saldo += z["bewilligt_cent"]-f
        if (z["verfuegbar_cent"] != z["netto_cent"]+z["kindergeld_cent"]+f
                or z["budget_cent"] != z["verfuegbar_cent"]-z["warm_cent"]
                or saldo != z["offen_cent"]-z["schuld_cent"]
                or z["anspruch_cent"] != z["bewilligt_cent"]+z["nicht_beantragt_cent"]):
            raise ValueError("Widersprüchliche Zahlungsreihe")
    r = {a: reserve(monate, a) for a in (0, 50, 100)}
    bilanz = l.bilanz(v)
    if (r[100] != bilanz["reserve_cent"] or r[0] != bilanz["luecke_cent"]
            or (r[100] > 50000) != bilanz["reserve_500_fehlt"]):
        raise ValueError("Rücklage passt nicht zum Panel")
    return dict(monate=monate, reserve=r)


def zaehler(b, n, zugelassen):
    werte = [b[k] for k in ("richtig", "falsch", "offen_trotz_wahl", "gesperrt")]
    if (any(type(x) is not int or x < 0 for x in werte) or b["alle"] != n
            or sum(werte) != n or sum(werte[:3]) != zugelassen):
        raise ValueError("Nenner oder Entscheidungen widersprüchlich")
    return werte


def schocks(bericht):
    n = bericht["n"]
    result = {}
    for u in s.UMGEBUNG:
        a = bericht["umgebungen"][u]
        t = a["zugelassen"]
        if sum(a["wahl"].values()) != n or not 0 < t <= n:
            raise ValueError("Auswahl unvollständig")
        methoden = {}
        for m in s.REGELN:
            roh = zaehler(a["kontrast_null"][m], n, t)
            if roh[0]:
                raise ValueError("Richtung bei Nullkontrast")
            wirkung = {}
            for g in s.v.GRENZEN:
                werte = {w: zaehler(a["wirkung"][m][g][w], n, t) for w in s.WELTEN}
                x, y = werte["plus"], werte["zwilling"]
                if x != [y[1], y[0], *y[2:]]:
                    raise ValueError("Beobachtungsgleiche Versuche inkonsistent")
                wirkung[g] = werte
            methoden[m] = dict(roh=roh[1], wirkung=wirkung)
        result[u] = dict(zugelassen=t, methoden=methoden)
    return result


def schreiben(ziel):
    def laden(name):
        daten = json.loads((ziel/name/"ergebnis.json").read_text(encoding="utf-8"))
        if daten["empirisch"] is not None or daten["freigabe"] is not False:
            raise ValueError("Nur künstliche Entwicklungsversuche")
        return daten
    a, b = laden("leistungen"), laden("schocks")
    if (a["panel"]["n"] != 4608 or b["n"] != s.N or b["unabhaengig_verblindet"] is not False
            or a["beispiele"] != l.beispiele()):
        raise ValueError("Beide vollständigen Standardläufe erforderlich")
    for datei in ("plan", "auswahl"):
        if sha256((ziel/"schocks"/(datei+".json")).read_bytes()).hexdigest() != b[datei+"_sha256"]:
            raise ValueError("Schockversuch wurde verändert")
    haushalte = {h: {r: beispiel(v) for r, v in hs.items()} for h, hs in a["beispiele"].items()}
    inhalt = dict(haushalte=haushalte, panel=a["panel"], n=b["n"], umgebungen=schocks(b))
    vorlage = Path(__file__).with_name("dynamik.html").read_text(encoding="utf-8")
    wert = json.dumps(inhalt, separators=(",", ":"), allow_nan=False).replace("<", r"\u003c")
    (ziel/"Dynamik.html").write_text(vorlage.replace("/*DATEN*/null", wert), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ziel", type=Path)
    schreiben(parser.parse_args().ziel)
