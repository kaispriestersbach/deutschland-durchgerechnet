"""Nur lesender Import der festgelegten Destatis-Arbeitsmappe (Python 3.9+)."""
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ORT = Path(__file__).resolve().parent
QUELLE = ORT / "EVS-2023.xlsx"
SHA = "7511a6c997cadbd66b03119d4fc096f05c3b92e32720c17f9cbff804f83910f4"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
ACHSEN = {"02": "Größe", "03": "Erwerbsstatus", "04": "Nettoeinkommen",
          "05": "Haushaltstyp", "06": "Kinder", "07": "Gebietsstand", "08": "Land"}
ANZAHL = dict(zip(ACHSEN, (6, 7, 9, 9, 9, 3, 16)))


def check(ok, grund):
    if not ok:
        raise ValueError(f"EVS 2023 · {grund}")


def lesen(pfad=QUELLE):
    """Feste Blattreihenfolge und XML-Formate ausschließlich für diese Prüfsumme."""
    check(sha256(pfad.read_bytes()).hexdigest() == SHA, "Abweichende Quelldatei")
    with ZipFile(pfad) as z:
        def xml(name):
            return ET.fromstring(z.read("xl/" + name + ".xml"))
        texte = ["".join(t.text or "" for t in s.iter(NS+"t")).strip()
                 for s in xml("sharedStrings")]
        blaetter = {}
        for nr, blatt in enumerate(xml("workbook").iter(NS+"sheet"), 1):
            name = blatt.get("name")
            if "63231-" not in name:
                continue
            tab = {}
            for c in xml(f"worksheets/sheet{nr}").iter(NS+"c"):
                wert = c.findtext(NS+"v")
                if wert in (None, ""):
                    continue
                check(c.get("t", "n") in ("s", "n"), "Unbekannter Zelltyp")
                feld, zeile = re.fullmatch(r"([A-Z]+)([0-9]+)", c.get("r")).groups()
                tab.setdefault(int(zeile), {})[feld] = (texte[int(wert)]
                    if c.get("t") == "s" else Decimal(wert))
            blaetter[name] = tab
    return blaetter


def zahl(x, faktor=1):
    if isinstance(x, str):
        x = Decimal("".join(x.split()))
    wert = x * faktor
    check(abs(wert-round(wert)) < Decimal("0.000001"), "Genauigkeit prüfen")
    return round(wert)


def abgleich(wert, zeichen, druck, faktor=100):
    """In der Drucktabelle sind eingeklammerte Beträge intern teils negativ."""
    if zeichen in ("-", "/"):
        check(wert == druck == zeichen, "Fehlwert widerspricht Anzeige")
        return None
    check(zeichen in ("", "()") and isinstance(wert, Decimal) and wert >= 0,
          "Qualitätszeichen oder Betrag")
    n = zahl(wert, faktor)
    anzeige = zahl(druck, faktor)
    check(anzeige == n or (zeichen == "()" and anzeige == -n), "Widerspruch zum Tabellenwert")
    return n


def basis(b):
    tab, maschine = b["63231-b01"], b["csv-63231-b01"]
    daten, abweichung = {}, []
    for i in range(5, 41):
        a, c = tab[i], maschine[i-3]
        check(c["D"] == 2023, "Jahr Basis")
        for feld, spalte, f in [("B", "E", 1), ("C", "G", 1), ("D", "I", 10)]:
            x, y = zahl(a[feld], f), zahl(c[spalte], f)
            if x != y:
                abweichung.append((feld+str(i), spalte+str(i-3), x, y))
        daten[i] = dict(merkmal=a["A"], n=zahl(a["B"]), tausend=zahl(a["C"]),
                        tausend_csv=zahl(c["G"]), quellenkonflikt=zahl(a["C"]) != zahl(c["G"]),
                        personen_zehntel=zahl(a["D"], 10))
    check(abweichung == [("C12", "G9", 2341, 3241)], "Basisdaten erneut bewerten")
    return daten


def produkte(b):
    tab = b["63231-01"]
    zeilen = [i for i in range(4, 198) if "C" in tab[i]]
    check(len(zeilen) == 191, "Zeilen der Feinanschreibung")
    for nr, i in enumerate(zeilen, 2):
        c, a = b["csv-63231-01"][nr], tab[i]
        check(c["D"] == 2023, "Berichtsjahr")
        check(c["E"] == a["B"] or (i == 166 and c["E"] == "X" and a["B"] == "g"),
              "Einheit der Feinanschreibung")
        yield dict(zeile=i, csv_zeile=nr, ware=" ".join(a["A"].split()),
                   cent=abgleich(c["F"], c.get("G", ""), a["C"]), status=c.get("G", ""),
                   prozent_zehntel=abgleich(c["H"], c.get("I", ""), a["D"], 10),
                   status_anteil=c.get("I", ""), einheit=a["B"], einheit_csv=c["E"],
                   menge_zehntel=abgleich(c["J"], c.get("K", ""), a["E"], 10),
                   status_menge=c.get("K", ""))


def gruppen(b):
    for id_, achse in ACHSEN.items():
        name = "63231-" + id_
        tab, maschine = b[name], b["csv-"+name]
        check(len(maschine) == 1 + 25 * ANZAHL[id_], name)
        for j in range(ANZAHL[id_]):
            spalte = chr(ord("B")+j)
            start = 2+j*25
            gruppe = maschine[start]["E"]
            for k in range(25):
                c = maschine[start+k]
                check(c["D"] == 2023 and c["E"] == gruppe and
                      c["C"] == b["csv-63231-04"][k+2]["C"], "Zuordnung " + name)
                yield dict(tabelle=name, zelle=spalte+str(5+k), achse=achse,
                           gruppe=gruppe, ware=" ".join(tab[5+k]["A"].split()),
                           cent=abgleich(c["F"], c.get("G", ""), tab[5+k][spalte]),
                           status=c.get("G", ""),
                           prozent_zehntel=abgleich(c["H"], c.get("I", ""),
                                                    tab[31+k][spalte], 10),
                           status_anteil=c.get("I", ""))
