"""Vergleiche die Prüftabellen dreier lokal vorliegender BMF-Programmablaufpläne."""
import argparse
from hashlib import sha256
from pathlib import Path
from subprocess import check_output

from .abgaben import jahresabzug

TABELLEN = (
    (2015, True, "2014-11-26-PAP-2015-anlage-1",
     "49cfa9d5fe27a8a86ab497d442a19b13cc3c42cb18e0b52252d4e122842af260"),
    (2015, False, "2015-09-08-PAP-dezember-2015-anlage-1",
     "02ae73aeed6b84836808f3ec7433f9ba70566718a71b34d89ad08b4e7bff6fd2"),
    (2016, False, "2015-11-16-PAP-2016-anlage-1",
     "ad61fe7ab1d19059bdbcfd0a9cc66d1d2a4103e63bca45bc058055600352c6c4"),
)


def abgleich(ordner):
    for jahr, alt, name, soll in TABELLEN:
        datei = ordner / (name+".pdf")
        if sha256(datei.read_bytes()).hexdigest() != soll:
            raise ValueError(f"{name} · abweichende PDF-Fassung, Quelle prüfen")
        text = check_output(["pdftotext", "-layout", str(datei.resolve()), "-"]).decode()
        tabelle = text.split("Allgemeine maschinelle Jahreslohnsteuer")[-1]
        zeilen = []
        for zeile in tabelle.split("Allgemeine Lohnsteuer ist")[0].splitlines():
            felder = zeile.replace(".", "").split()
            if len(felder) == 7 and all(x.isdigit() for x in felder):
                zeilen.append(list(map(int, felder)))
        if [z[0] for z in zeilen] != list(range(5000, 80001, 2500)):
            raise ValueError(f"{name} · Prüftabelle unvollständig")
        for z in zeilen:
            for klasse in (1, 2, 4):
                lst, _ = jahresabzug(jahr, z[0]*100, klasse, klasse == 2, alt=alt)
                if lst != z[klasse]*100:
                    raise ArithmeticError(f"{name} · {z[0]} Euro · Klasse {klasse}")
        print(f"{name} · {len(zeilen)*3} Jahreslohnsteuerwerte stimmen überein")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path)
    abgleich(parser.parse_args().ordner)
