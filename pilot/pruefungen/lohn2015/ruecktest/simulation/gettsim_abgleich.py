"""Optionaler Komponentenvergleich mit GETTSIM 1.4.0. Nur synthetische Eingaben."""
import argparse
import csv
import json
from decimal import Decimal, ROUND_HALF_UP
from importlib.metadata import version
from itertools import product
from pathlib import Path

from pilot.b2.adapter import SV, ZIELE, eingabe
from . import abgaben, transfers

ZIELE_2015 = {
    **ZIELE,
    "BG": "arbeitslosengeld_2__anrechnungsfreies_einkommen_m",
    "KV": SV+"kranken__beitrag__betrag_versicherter_aus_erwerbseinkommen_m",
    "PV": SV+"pflege__beitrag__betrag_versicherter_aus_erwerbseinkommen_m",
}
DATEN = ("2015-12-01", "2016-01-01")
FELDER = ("datum", "regel", "eingaben", "eigen_cent_oder_bool", "gettsim_euro_oder_bool",
          "vergleich_cent_oder_bool", "befund")


def extern(datum, regeln, zeilen):
    """Nur die Eingaben, keine Modellergebnisse oder Erwartungen an GETTSIM senden."""
    import gettsim
    daten = {k: [z[k] for z in zeilen] for k in zeilen[0]}
    daten["p_id"] = list(range(len(zeilen)))
    werte = gettsim.main(
        main_target="results__qname", policy_date_str=datum, rounding=True,
        backend="numpy", include_warn_nodes=False, include_fail_nodes=True,
        input_data=gettsim.InputData.qname(daten),
        tt_targets=gettsim.TTTargets.qname([ZIELE_2015[r] for r in regeln]),
    )
    return {r: werte[ZIELE_2015[r]].tolist() for r in regeln}


def lohnfall(cent, kind):
    euro = cent/100
    z = eingabe("BG", euro) | eingabe("RV", euro) | eingabe("AV", euro)
    z.update(wohnort_ost_hh=False, familie__anzahl_kinder_bis_17_bg=int(kind),
             einkommensteuer__einkünfte__ist_hauptberuflich_selbstständig=False,
             sozialversicherung__kranken__beitrag__betrag_selbstständig_m=0.0,
             sozialversicherung__pflege__beitrag__betrag_selbstständig_m=0.0,
             sozialversicherung__pflege__beitrag__zahlt_zusatzbetrag_kinderlos=not kind)
    return z


def faelle(jahr):
    # Ganze Euro als zvE, einschließlich der unmittelbaren Tarifgrenzen.
    grenzen = (8472, 13469, 52881, 250730) if jahr == 2015 else (8652, 13669, 53665, 254446)
    zve = sorted(set(range(0, 300001, 10)) | {g+i for g in grenzen for i in (-1, 0, 1)})
    yield ("ESt",), [eingabe("ESt", x) for x in zve], [
        ((x,), (abgaben.einkommensteuer(jahr, x*100),)) for x in zve]

    yield ("KG",), [eingabe("KG", 1)], [((1,), (transfers.kindergeld(jahr, 1)[0],))]

    # Nur die Basisformel. Intervallmitten, oberhalb der jeweiligen Untergrenzen
    # und unter den Höchstmieten für Stufe I. Kein Nachbau der GETTSIM-Formel.
    mieten = [(n, m, y) for n, m0, m1, y0, y1 in (
        (1, 105, 285, 405, 1105), (2, 155, 345, 685, 1505), (3, 205, 415, 915, 1805))
        for m in range(m0, m1+1, 10) for y in range(y0, y1+1, 10)]
    yield ("WG",), [dict(wohngeld__anzahl_personen_wthh=n, wohngeld__miete_m_wthh=float(m),
                         wohngeld__einkommen_m_wthh=float(y)) for n, m, y in mieten], [
        ((n, m, y), (transfers.wohngeld(jahr, n, 1, m*100, y*100),)) for n, m, y in mieten]

    kanten = (10000, 17500, 45000, 85000, 100000, 120000, 150000, 412500, 423750, 605000, 620000)
    loehne = sorted(set(range(100, 700001, 100)) | {g+i for g in kanten for i in (-1, 0, 1)})
    faelle_lohn = list(product(loehne, (False, True)))
    yield ("Mini", "Midi", "BG", "KV", "PV", "RV", "AV"), [
        lohnfall(x, k) for x, k in faelle_lohn], [
        ((x, k), (x <= 45000, 45000 < x <= 85000, transfers.freibetrag(x, k),
                  *abgaben.sozial(jahr, x, k))) for x, k in faelle_lohn]


def abstand(regel, eigen, roh):
    if regel in ("Mini", "Midi"):
        if type(roh) is not bool or type(eigen) is not bool:
            raise ValueError("Status fehlt")
        return roh, "gleich" if roh == eigen else "abweichung"
    if type(roh) not in (int, float) or type(eigen) is not int or not Decimal(str(roh)).is_finite():
        raise ValueError("Betrag fehlt")
    normal = Decimal(str(roh)).quantize(Decimal("1e-9"), rounding=ROUND_HALF_UP)*100
    cent = int(normal.to_integral_value(rounding=ROUND_HALF_UP))
    if regel == "WG" and 0 < cent < 1000 and eigen == 0:
        return cent, "basis_unter_10"
    if eigen != cent:
        return cent, "abweichung"
    return cent, "gleich" if normal == eigen else "erst_nach_rundung"


def matrix(datum, lauf=extern):
    for regeln, zeilen, paarliste in faelle(int(datum[:4])):
        werte = lauf(datum, regeln, zeilen)
        if (len(paarliste) != len(zeilen) or set(werte) != set(regeln)
                or any(len(v) != len(zeilen) for v in werte.values())):
            raise ValueError("Unvollständige GETTSIM-Gegenprobe")
        for i, (fall, eigen) in enumerate(paarliste):
            for j, regel in enumerate(regeln):
                roh = werte[regel][i]
                vergleich, befund = abstand(regel, eigen[j], roh)
                yield datum, regel, fall, eigen[j], roh, vergleich, befund


def tarifdiagnose(jahr, x, eigen, vergleich):
    """Prüfe Zone c nach BMF und die Wirkung beider GETTSIM-Parameter einzeln."""
    g, m, o, b, c = {
        2015: (8472, 13469, 52881, "228.74", "948.68"),
        2016: (8652, 13669, 53665, "225.40", "952.48"),
    }[jahr]
    if not m < x <= o:
        return "andere_zone"
    z = Decimal(x-m)/10000
    def tarif(krumm, konstante):
        return 100*int((krumm*z+2397)*z+konstante)
    # Koeffizienten aus BMF-Tabelle 23/24 vs. kontinuierlich fortgeschriebener Tarif.
    b, c = Decimal(b), Decimal(c)
    b_modell = Decimal("0.1803")*10**8/(2*(o-m))
    c_modell = Decimal("0.3797")*(m-g)/2
    if tarif(b, c) != eigen or tarif(b_modell, c_modell) != vergleich:
        return "ungeklärt"
    nur_b = tarif(b_modell, c) == vergleich
    nur_c = tarif(b, c_modell) == vergleich
    if nur_b and nur_c:
        return "beide_einzeln"
    if nur_b:
        return "krümmung"
    if nur_c:
        return "konstante"
    return "erst_gemeinsam"


def beitragsdiagnose(jahr, cent, kind, regel, roh):
    """Erklärt das Weglassen der Zwischenrundungen den externen Rohbetrag?"""
    f, zusatz, kv, rv = {
        2015: (Decimal("0.7585"), Decimal("0.009"), 4125, 6050),
        2016: (Decimal("0.7547"), Decimal("0.011"), Decimal("4237.5"), 6200),
    }[jahr]
    x = Decimal(cent)/100
    if x <= 450:
        wert = max(175, x)*Decimal("0.187")-x*Decimal("0.15") if regel == "RV" else 0
    else:
        lohn = min(x, kv if regel in ("KV", "PV") else rv)
        extra = {"KV": zusatz, "PV": 0 if kind else Decimal("0.0025"), "RV": 0, "AV": 0}[regel]
        satz = Decimal({"KV": "0.073", "PV": "0.01175", "RV": "0.0935", "AV": "0.015"}[regel])
        basis = 450*f+(850-450*f)*(x-450)/400 if x <= 850 else lohn
        wert = basis*(2*satz+extra)-lohn*satz
    if abs(Decimal(str(roh))-wert) <= Decimal("1e-9"):
        return "ohne_zwischenrundung_reproduziert"
    return "ungeklärt"


def bilanz(zeilen, writer=None):
    tab = {}
    for z in zeilen:
        datum, regel, fall, eigen, roh, vergleich, befund = z
        if writer:
            writer.writerow(z)
        gruppe = tab.setdefault(datum, {}).setdefault(regel, dict(
            n=0, gleich=0, erst_nach_rundung=0, basis_unter_10=0, abweichung=0,
            max_cent=None, beispiel=None))
        gruppe["n"] += 1
        gruppe[befund] += 1
        if befund == "abweichung":
            if regel == "ESt":
                ursache = tarifdiagnose(int(datum[:4]), fall[0], eigen, vergleich)
                diagnosen = gruppe.setdefault("tarifdiagnose", {})
                diagnosen[ursache] = diagnosen.get(ursache, 0)+1
            if regel in ("KV", "PV", "AV", "RV"):
                ursache = beitragsdiagnose(int(datum[:4]), *fall, regel, roh)
                diagnosen = gruppe.setdefault("beitragsdiagnose", {})
                diagnosen[ursache] = diagnosen.get(ursache, 0)+1
            d = None if type(eigen) is bool else abs(eigen-vergleich)
            if gruppe["beispiel"] is None or (d is not None and d > gruppe["max_cent"]):
                gruppe["max_cent"] = d
                gruppe["beispiel"] = dict(fall=fall, eigen=eigen, gettsim_roh=roh, vergleich=vergleich)
    return tab


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", type=Path, help="Einzelvergleiche als CSV")
    args = parser.parse_args()
    versionen = {p: version(p) for p in ("gettsim", "ttsim-backend")}
    if set(versionen.values()) != {"1.4.0"}:
        raise ValueError("GETTSIM und ttsim-backend 1.4.0 gemäß P02 erforderlich")
    zeilen = (z for datum in DATEN for z in matrix(datum))
    if args.details:
        with args.details.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, delimiter=";")
            writer.writerow(FELDER)
            tab = bilanz(zeilen, writer)
    else:
        tab = bilanz(zeilen)
    print(json.dumps(dict(versionen=versionen, freigabe=False, empirisch=None,
                          vergleich=tab), indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
