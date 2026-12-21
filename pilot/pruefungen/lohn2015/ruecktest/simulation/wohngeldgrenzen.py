"""Einkommensgrenzen für Wohngeld 2016 bei ausgeschöpfter Höchstmiete, 1–3 Personen."""
import argparse
from importlib.metadata import version
import json
from math import isqrt

from . import transfers
from .wohngeldabgleich import ORIENTIERUNG

# Separat aus § 12 und Anlage 1 WoGG zum 1.1.2016 übertragen, a, b, c in Millionsteln.
PARAMETER = {
    1: (40000, 630, 138, (312, 351, 390, 434, 482, 522)),
    2: (30000, 440, 103, (378, 425, 473, 526, 584, 633)),
    3: (20000, 380, 83, (450, 506, 563, 626, 695, 753)),
}


def grenze(n, stufe, schwelle=950):
    """Größtes Einkommen in Cent mit ungerundetem Wohngeld >= Schwelle in Cent."""
    if (type(n) is not int or n not in PARAMETER or type(stufe) is not int
            or not 1 <= stufe <= 6 or type(schwelle) is not int or schwelle not in (950, 1000)):
        raise ValueError("Unbekannter Grenzfall")
    a, b, c, mieten = PARAMETER[n]
    m = mieten[stufe-1]
    # A*y² + B*y <= D, y in Cent. Positive Nullstelle ohne Gleitkommarechnung.
    A = 115*c
    B = 115*(a+b*m)*100
    D = (115*m-schwelle)*10**10
    return (isqrt(B*B+4*A*D)-B)//(2*A)


def basis(n, m, y):
    """Gerundeter Betrag in ganzen Euro im engen Prüfbereich nahe der Mindesthöhe."""
    a, b, c, _ = PARAMETER[n]
    wert = m*10**10 - ((a+b*m)*100+c*y)*y
    if wert < 0:
        raise ValueError("Außerhalb des Prüfbereichs")
    z4 = (115*wert+50)//100
    return (z4+5*10**9)//10**10


def pruefen(rechner=None):
    zeilen, faelle, soll = [], [], []
    for stufe, tabelle in enumerate(ORIENTIERUNG, 1):
        for n, angabe in enumerate(tabelle, 1):
            m = PARAMETER[n][3][stufe-1]
            y = grenze(n, stufe)
            zeilen.append(dict(stufe=stufe, personen=n, miete_euro=m, tabelle_euro=angabe,
                               einkommensgrenze_cent=y, differenz_euro=y//100-angabe,
                               basis_tabelle_euro=basis(n, m, angabe*100),
                               basis_folge_euro=basis(n, m, (angabe+1)*100),
                               ohne_rundung_cent=grenze(n, stufe, 1000)))
            for cent in range(y-300, y+301):
                betrag = basis(n, m, cent)
                if (betrag >= 10) != (cent <= y):
                    raise ArithmeticError("Widerspruch zwischen Formel und Rundung")
                faelle.append((n, stufe, m, cent))
                soll.append(betrag)

    def zeige(i, wert):
        n, stufe, m, cent = faelle[i]
        return dict(n=n, stufe=stufe, miete_euro=m, einkommen_cent=cent,
                    basis_euro=soll[i], vergleich_euro=wert)

    anders = []
    for i, (n, stufe, m, cent) in enumerate(faelle):
        # Auch die Deckelung testen. GETTSIM erhält dagegen direkt die Höchstmiete.
        betrag = transfers.wohngeld(2016, n, stufe, (m+100)*100, cent)
        if betrag != (soll[i]*100 if soll[i] >= 10 else 0):
            anders.append(zeige(i, betrag/100))
    extern = None
    if rechner is not None:
        eingaben = [dict(wohngeld__anzahl_personen_wthh=n, wohngeld__miete_m_wthh=float(m),
                         wohngeld__einkommen_m_wthh=y/100) for n, _, m, y in faelle]
        werte = rechner("2016-01-01", ("WG",), eingaben)["WG"]
        if len(werte) != len(soll) or any(type(x) not in (int, float) or not float(x).is_integer()
                                           or x < 0 for x in werte):
            raise ValueError("Externe Basisbeträge fehlen oder sind ungültig")
        fehler = [zeige(i, x) for i, x in enumerate(werte) if x != soll[i]]
        extern = dict(n=len(werte), abweichungen=len(fehler), beispiele=fehler[:5])
    return dict(empirisch=None, freigabe=False, grenzen=zeilen, gettsim_basis=extern,
                projekt=dict(n=len(soll), abweichungen=len(anders), beispiele=anders[:5]),
                abweichungen_broschuere=sum(z["differenz_euro"] != 0 for z in zeilen),
                abweichungen_ohne_rundung=sum(z["ohne_rundung_cent"]//100 != z["tabelle_euro"]
                                               for z in zeilen))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gettsim", action="store_true")
    args = parser.parse_args()
    if args.gettsim:
        from .gettsim_abgleich import extern
        if version("gettsim") != "1.4.0" or version("ttsim-backend") != "1.4.0":
            parser.error("GETTSIM und ttsim-backend 1.4.0 erforderlich")
        bericht = pruefen(extern)
        bericht["gettsim_basis"]["version"] = version("gettsim")
    else:
        bericht = pruefen()
    print(json.dumps(bericht, indent=2, allow_nan=False))
    if bericht["projekt"]["abweichungen"] or (args.gettsim and bericht["gettsim_basis"]["abweichungen"]):
        raise SystemExit(1)
