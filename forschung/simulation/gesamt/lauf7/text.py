"""Tabellen des Berichts aus den versionierten Ergebnissen erzeugen."""
import csv
from pathlib import Path

ORT = Path(__file__).resolve().parent
NAMEN = dict(afd="AfD", bsw="BSW", union="CDU/CSU", fdp="FDP", gruene="Grüne", linke="Die Linke", spd="SPD")
WEGE = ("netto", "schutz", "est")


def lesen(name):
    with open(ORT/"ergebnisse"/(name+".csv"), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def zahl(x, stellen=1):
    text = f"{abs(float(x)):,.{stellen}f}".replace(",", " ").replace(".", ",").replace(" ", ".")
    return ("−" if float(x) < 0 and text.strip("0,.") else "")+text


def jahre():
    return {(r["partei"], r["spalte"], r["jahr"], r["weg"]): r for r in lesen("jahre")}


def gewinn(jahr):
    """Anteile über 50 % fett. Vergleich auf ungerundeten Werten."""
    j = jahre()
    yield "| Gewinnende Kernfamilien in % | Netto, Kern | mit Zielen | Schutz, Kern | mit Zielen | Steuer, Kern | mit Zielen |"
    yield "|---|---:|---:|---:|---:|---:|---:|"
    for p, name in NAMEN.items():
        werte = [float(j[p, s, jahr, w]["gewinn"]) for w in WEGE for s in ("kern", "ziele")]
        yield "| "+name+" | "+" | ".join("**"+zahl(x)+"**" if x > 50 else zahl(x) for x in werte)+" |"


def luecke():
    j = jahre()
    yield "| Lücke in Mrd. € | Kern 2026 | mit Zielen 2026 | Kern 2029 | mit Zielen 2029 |"
    yield "|---|---:|---:|---:|---:|"
    for p, name in NAMEN.items():
        yield "| "+name+" | "+" | ".join(
            zahl(j[p, s, y, "netto"]["luecke"]) for y in ("2026", "2029") for s in ("kern", "ziele"))+" |"


def bericht():
    return {"gewinn2026": gewinn("2026"), "gewinn2029": gewinn("2029"), "luecke": luecke()}


def einsetzen(text):
    for name, zeilen in bericht().items():
        a, b = "<!-- "+name+" -->\n", "<!-- /"+name+" -->"
        vorn, rest = text.split(a)
        text = vorn+a+"\n".join(zeilen)+"\n"+b+rest.split(b)[1]
    return text


if __name__ == "__main__":
    pfad = ORT/"README.md"
    pfad.write_text(einsetzen(pfad.read_text(encoding="utf-8")), encoding="utf-8")
