"""Empirische Gruppenmittel und strikt getrennte Rechenproben."""
from collections import defaultdict
from fractions import Fraction

from machbarkeit.studie import wirkung
from . import quelle, steuer
from .quelle import check

# Blatt und Spalte bestimmen die Gruppe. Untergruppen haben eigene Zeilen in b01.
BASIS = {"02": [5, 6, 7, 8, 9, 10], "03": [5, 35, 36, 37, 38, 39, 40],
         "04": [5, *range(11, 19)], "05": [5, *range(19, 27)],
         "06": [5, *range(27, 35)], "07": [5, None, None], "08": [None]*16}
# Jedes dieser drei Systeme zerlegt dieselbe Gesamtheit genau einmal.
ZERLEGUNG = {"02": "CDEFG", "04": "CDEFGHIJ", "05": "CFHIJ"}


def profil(blatt, spalte, daten, basis):
    check(set(daten) == set(range(5, 30)), "Unvollständige Gruppe")
    nr = BASIS[blatt][ord(spalte)-ord("B")]
    z = basis.get(nr, {})
    essen = daten[7]
    check(essen["cent"] is not None and not essen["status"], "Nahrungsmittel unsicher")
    return dict(tabelle=essen["tabelle"], spalte=spalte, achse=essen["achse"],
                gruppe=essen["gruppe"], basiszeile=nr, n=z.get("n"),
                tausend=z.get("tausend"), tausend_csv=z.get("tausend_csv"),
                quellenkonflikt=z.get("quellenkonflikt"), personen_zehntel=z.get("personen_zehntel"),
                kontrollgruppe=spalte in ZERLEGUNG.get(blatt, ""),
                ngt_cent=daten[5]["cent"], nahrung_cent=essen["cent"],
                getreide_cent=daten[8]["cent"], getreide_status=daten[8]["status"],
                ausland_ngt_cent=daten[29]["cent"], ausland_status=daten[29]["status"],
                beguenstigt_inland_cent=None)


def kontrolle(profile, gesamt):
    """Prüft nur die veröffentlichten Ränder. Rundungsintervall je Zelle ±500 Haushalte."""
    ergebnis = {}
    for blatt, spalten in ZERLEGUNG.items():
        teil = [p for p in profile if p["tabelle"] == "63231-"+blatt and p["kontrollgruppe"]]
        check(sorted(z["spalte"] for z in teil) == list(spalten), "Fehlende oder doppelte Gruppe")
        check(sum(z["n"] for z in teil) == gesamt["n"], "Fallzahl")
        w = sum(z["tausend"] for z in teil)
        check(2*abs(w-gesamt["tausend"]) <= len(teil)+1, "Hochrechnung widersprüchlich")
        mittel = Fraction(sum(z["tausend"]*z["nahrung_cent"] for z in teil), w)
        # 0,5 Cent je Seite plus mögliche Rundung der Gewichte in Tausend.
        grenze = 1 + Fraction(sum(abs(z["nahrung_cent"]-33377) for z in teil), 2*w)
        check(abs(mittel-33377) <= grenze, "Gewichtetes Monatsmittel")
        ergebnis[blatt] = {"tausend": w, "mittel_cent": round(float(mittel), 4)}
    return ergebnis


def szenarien(profile, regeln):
    """Zwei nicht additive Diagnosekörbe, keine Schätzung des betroffenen Korbs."""
    check(regeln[8]["reform"] == "Kandidat" and regeln[8]["satz_prozent"] == 7,
          "Getreidegruppe neu prüfen")
    for p in profile:
        if p["tabelle"] not in ("63231-04", "63231-05", "63231-06"):
            continue
        if p["spalte"] == "B" and p["tabelle"] != "63231-04":
            continue
        for feld, zeile in [("getreide_cent", 8), ("nahrung_cent", 7)]:
            check(not p["getreide_status"] and p[feld] is not None, "Ungeeigneter Prüfwert")
            for q in (0, 5000, 10000):
                plus, netto, ausfall = wirkung(p[feld], q)
                yield dict(tabelle=p["tabelle"], zelle=p["spalte"]+str(zeile),
                           gruppe=p["gruppe"], fiktiv_voll_beguenstigt=feld,
                           brutto_cent=p[feld], weitergabe_bp=q, ersparnis_cent=plus,
                           mehrerloes_cent=netto, ausfall_cent=ausfall)


def auswerten():
    b = quelle.lesen()
    basis = quelle.basis(b)
    regeln = steuer.regeln()
    waren = list(quelle.produkte(b))
    check({w["zeile"] for w in waren} == regeln.keys(), "Lücke im Rechtsabgleich")
    for w in waren:
        w.update(regeln[w["zeile"]])
    details = {w["zeile"]: w for w in waren}
    daten = defaultdict(dict)
    gruppen = list(quelle.gruppen(b))
    for z in gruppen:
        blatt, spalte, i = z["tabelle"][-2:], z["zelle"][0], int(z["zelle"][1:])
        ziel = daten[blatt, spalte]
        check(i not in ziel, "Doppelte Position")
        ziel[i] = z
        z["detailzeile"] = steuer.GRUPPEN[i-5]
        detail = details[z["detailzeile"]]
        check(detail["ware"].lower().removeprefix("darunter ") == z["ware"].lower(),
              "Warengruppen nicht vergleichbar")
        if spalte == "B" and blatt != "08":
            check(detail["cent"] == z["cent"], "Gesamtausgaben je Warengruppe")
        z["reform"] = detail["reform"]
    profile = [profil(k, s, v, basis) for (k, s), v in daten.items()]
    check(len(profile) == 59 and all(p["nahrung_cent"] == waren[2]["cent"] == 33377
          for p in profile if p["basiszeile"] == 5), "Gesamtwerte")
    return {"basis": [dict(zeile=i, **r) for i, r in basis.items()],
            "waren": waren, "gruppen": gruppen, "profile": profile,
            "szenarien": list(szenarien(profile, regeln))}, kontrolle(profile, basis[5])
