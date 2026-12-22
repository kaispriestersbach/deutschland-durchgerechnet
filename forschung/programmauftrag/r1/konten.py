"""R1 · Zahlungsjournal in Cent. Eine Zahlung verändert immer zwei Konten."""
from collections import Counter
from dataclasses import dataclass

INLAND = ("Bund", "Länder", "Kommunen", "Kassen")
OEFFENTLICH = INLAND + ("EU",)
DRITTE = ("Ausland", "Kapitalmarkt")
FINANZ = ("Darlehen", "Rückfluss", "Beteiligung", "Kredit", "Tilgung")
ZINS = ("Zins", "Darlehenszins")


def fordere(ok, grund):
    if not ok:
        raise ValueError(grund)


def cent(zaehler, nenner=1):
    """Kaufmännisch, auch bei einer negativen Differenz."""
    fordere(type(zaehler) is int and type(nenner) is int and nenner > 0, "Ungültige Einheit")
    betrag = (2 * abs(zaehler) + nenner) // (2 * nenner)
    return betrag if zaehler >= 0 else -betrag


def anteil(wert, bp):
    return cent(wert * bp, 10000)


def teile(betrag, gewichte):
    """Centgenaue Aufteilung nach größten Resten, bei Gleichheit nach Kennung."""
    fordere(type(betrag) is int and betrag >= 0 and
            all(type(x) is int and x >= 0 for x in gewichte.values()), "Unzulässige Verteilung")
    basis = sum(gewichte.values())
    if not betrag:
        return dict.fromkeys(gewichte, 0)
    fordere(basis > 0, "Keine positive Basis")
    teile = {k: betrag * v // basis for k, v in gewichte.items()}
    reste = sorted(teile, key=lambda k: (-(betrag * gewichte[k] % basis), k))
    for k in reste[:betrag-sum(teile.values())]:
        teile[k] += 1
    return teile


@dataclass(frozen=True)
class Zahlung:
    monat: int
    titel: str
    von: str
    an: str
    betrag: int
    art: str
    beleg: str


class Journal:
    def __init__(self, jahr, konten):
        self.jahr = jahr
        self.konten = set(konten)
        self.zeilen = []
        self.schluessel = set()
        self.saldo = Counter()
        self.fluss = Counter()

    def buche(self, monat, titel, von, an, betrag, art="Laufend", beleg=""):
        fordere(type(betrag) is int and betrag >= 0 and type(monat) is int and 1 <= monat <= 12,
                f"Ungültige Zahlung {titel}")
        fordere(von != an and {von, an} <= self.konten, f"Fehlendes Gegenkonto {titel}")
        fordere(art in FINANZ + ZINS + ("Laufend", "Investition", "Ausgabenkorrektur"),
                f"Unbekannte Zahlungsart {art}")
        key = (monat, titel, von, an, beleg)
        fordere(key not in self.schluessel, f"Doppelte Zahlung {key}")
        self.schluessel.add(key)
        if not betrag:
            return
        self.zeilen.append(Zahlung(monat, titel, von, an, betrag, art, beleg))
        for konto, x in ((von, -betrag), (an, betrag)):
            self.saldo[konto] += x
            self.fluss[konto, titel] += x

    def auszug(self, gruppe):
        """Binnenströme aus Einnahmen und Ausgaben entfernen, einmal nachweisen."""
        gruppe = set(gruppe)
        fordere(gruppe and gruppe <= self.konten, "Unbekannte Ebene")
        ein = aus = intern = invest = 0
        posten = Counter()
        for z in self.zeilen:
            if z.von in gruppe and z.an in gruppe:
                intern += z.betrag
                continue
            x = z.betrag * ((z.an in gruppe) - (z.von in gruppe))
            if z.art in FINANZ + ZINS:
                posten[z.art] += x
            elif z.art == "Ausgabenkorrektur":
                aus -= x
            else:
                ein += max(0, x)
                aus += max(0, -x)
                if z.art == "Investition":
                    invest -= x
        primaer = ein - aus
        saldo = primaer + posten["Zins"] + posten["Darlehenszins"]
        aktiva = -sum(posten[k] for k in ("Darlehen", "Rückfluss", "Beteiligung"))
        netto = posten["Kredit"] + posten["Tilgung"]
        bar = saldo - aktiva + netto
        fordere(bar == sum(self.saldo[k] for k in gruppe), "Kassenabgleich")
        return dict(Einnahmen=ein, Laufend=aus-invest, Investition=invest, Intern=intern,
                    Primärsaldo=primaer, Zins=-posten["Zins"], Zinsertrag=posten["Darlehenszins"],
                    Finanzierungssaldo=saldo, Darlehen=-posten["Darlehen"], Rückfluss=posten["Rückfluss"],
                    Beteiligung=-posten["Beteiligung"], Kredit=posten["Kredit"],
                    Tilgung=-posten["Tilgung"], Nettokredit=netto, Kassenänderung=bar)


def dienst(start, kapital, bp, dauer):
    """Aufnahme Ende des Startjahrs, erste Zahlung Ende des Folgejahrs."""
    fordere(all(type(x) is int and x >= 0 for x in (kapital, bp, dauer)) and dauer > 0,
            "Kreditparameter fehlen")
    rest = kapital
    for nr in range(1, dauer+1):
        tilgung = cent(kapital * nr, dauer) - cent(kapital * (nr-1), dauer)
        yield dict(Aufnahme=start, Jahr=start+nr, Anfang=rest, Zins=anteil(rest, bp),
                   Tilgung=tilgung, Rest=rest-tilgung)
        rest -= tilgung
