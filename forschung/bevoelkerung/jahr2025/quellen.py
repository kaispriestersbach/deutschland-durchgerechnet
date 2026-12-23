"""Optionaler Neuabzug aus Eurostat JSON-stat und der EVS-Originalausgabe."""
import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
from subprocess import check_output
import sys
from urllib.request import urlopen

ORT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ORT.parents[1]))

from bevoelkerung.steuer.quelle import KLASSEN, SHA
from programmauftrag.r1.pruefen import csv_bytes

API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ABFRAGE = {
    "konten": "nasa_10_nf_tr?geo=DE&sector=S14&unit=CP_MEUR&lang=en&sinceTimePeriod=2018&direct=RECV&na_item=D11&na_item=D4&na_item=D62&na_item=B6N&na_item=B6G&na_item=D411",
    "bilanz": "nasa_10_f_bs?geo=DE&sector=S14&co_nco=NCO&na_item=F&na_item=F4&unit=MIO_EUR&lang=en&sinceTimePeriod=2017",
    "haus": "prc_hpi_q?geo=DE&purchase=TOTAL&lang=en&sinceTimePeriod=2017-Q4&unit=I15_Q",
    "hvpi": "prc_hicp_aind?geo=DE&unit=INX_A_AVG&lang=en&sinceTimePeriod=2018&coicop=CP01&coicop=CP04&coicop=CP00&coicop=CP041",
    "typ": "lfst_hhnhtych?geo=DE&lang=en&sinceTimePeriod=2018&agechild=TOTAL&n_child=TOTAL"
}
REIHEN = {
    "konten": ("na_item", {"B6N", "D11", "D4", "D62"}),
    "bilanz": ("na_item", {"F", "F4"}),
    "haus": ("purchase", {"TOTAL"}),
    "hvpi": ("coicop", {"CP00", "CP01", "CP04", "CP041"}),
    "typ": ("phhcomp", {"TOTAL", "A1_NCH", "A1_CH", "CPL_NCH", "CPL_CH", "OTH"}),
}


def eurostat(ordner=None):
    for name, query in ABFRAGE.items():
        if ordner:
            d = json.loads((ordner/name).read_bytes())
        else:
            with urlopen(API+query, timeout=60) as antwort:
                d = json.load(antwort)
        achse, codes = REIHEN[name]
        jahre = {"bilanz": ("2017", "2024"), "haus": ("2017-Q4", "2024-Q4")}.get(name, ("2018", "2025"))
        indizes = [d["dimension"][k]["category"]["index"] for k in d["id"]]
        werte = {}
        for i, kombi in enumerate(product(*(sorted(idx, key=idx.get) for idx in indizes))):
            z = dict(zip(d["id"], kombi))
            code, zeit = z[achse], z["time"]
            if code not in codes or zeit not in jahre:
                continue
            if name == "bilanz" and z["finpos"] != {"F": "ASS", "F4": "LIAB"}[code]:
                continue
            if z["geo"] != "DE" or (code, zeit) in werte:
                raise ValueError(z)
            werte[code, zeit] = d["value"][str(i)], d.get("status", {}).get(str(i), "")
        for code in sorted(codes):
            a, b = jahre
            x, alt = werte[code, a]
            y, neu = werte[code, b]
            yield dict(Quelle=name, Code=code, Start=a, Ende=b, Basis=x, Ziel=y,
                       Flag_alt=alt, Flag_neu=neu, Stand=d["updated"][:10])


def evs(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != SHA:
        raise ValueError("Andere Fassung von EVS 2018, Heft 4")
    seiten = check_output(["pdftotext", "-layout", str(pdf), "-"]).decode().split("\f")
    for s, typ in [(99, "Allein"), (105, "Alleinerziehend"), (115, "Paar"),
                   (117, "PaarMitKind"), (127, "Sonstige")]:
        zeilen = seiten[s-1].splitlines()
        def spalte(i, text):
            werte = re.split("  +", zeilen[i][77:].strip(" ."))
            if text not in zeilen[i] or len(werte) != 9:
                raise ValueError((s, i))
            return [x.replace(" ", "") for x in werte[1:]]
        for ab, miete, rente in zip(KLASSEN, spalte(24, "Mietzahlungen"), spalte(28, "Rentenversicherung")):
            yield dict(Seite=s, Typ=typ, Ab=ab, Mietwert=miete, GRV=rente)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--ordner", type=Path, help="Lokale JSON-Dateien statt API")
    parser.add_argument("--schreiben", action="store_true")
    args = parser.parse_args()
    for name, daten in (("evs", evs(args.pdf)), ("eurostat", eurostat(args.ordner))):
        pfad = ORT/(name+".csv")
        inhalt = csv_bytes(list(daten))
        if args.schreiben:
            pfad.write_bytes(inhalt)
        if pfad.read_bytes() != inhalt:
            raise ValueError(f"{name} abweichend, Datenstand prüfen")
        print(name, "bestätigt")
