"""Regel C. Erwartungswerte eines einmaligen Eingriffs in den jeweiligen Hauptjob."""
from collections import Counter
from dataclasses import dataclass
from math import expm1, log


@dataclass(frozen=True)
class Regel:
    q: float  # Wahrscheinlichkeit einer vollen Anhebung auf den Boden
    eta: float  # Anteil der Log-Lücke, um den sich die Log-Stunden verringern
    deckel: bool = True
    anlauf: int = 1

    def __post_init__(self):
        if not (0 <= self.q <= 1 and 0 <= self.eta <= 1 and self.anlauf >= 1):
            raise ValueError("Unzulässige Reaktion")

    def arbeit(self, monat):
        return self.eta * min(1., max(0., monat/self.anlauf))

    def effekt(self, angebot, monat):
        """Unbedingte Änderung in Euro und Stunden, inklusive Monate ohne Job."""
        if monat < 1 or angebot is None:
            return 0., 0.
        g, d = angebot.luecken()
        kuerzung = max(g*self.arbeit(monat), d if self.deckel else 0.)
        return (self.q*angebot.brutto*expm1(g-kuerzung)/100,
                self.q*angebot.stunden*expm1(-kuerzung))


@dataclass(frozen=True)
class Angebot:
    brutto: int  # Cent im Pfad ohne den untersuchten Reformschritt
    stunden: int
    mini: bool
    boden: int
    grenze: int

    def luecken(self):
        if self.brutto <= 0 or self.stunden <= 0 or self.grenze < 45000:
            raise ValueError("Fehler im Angebot oder sinkende Minijobgrenze")
        g = max(0., log(self.boden*self.stunden/self.brutto))
        if not self.mini or g == 0:
            return g, 0.
        # Ausgangsbeträge über 450 Euro durch Monatsschwankungen nicht rückwirkend kürzen.
        d = max(0., g + log(min(self.brutto, 45000)/self.grenze))
        return g, d


class Kontrast:
    """Differenz unteres Band minus Vergleich. Nur die beiden Komponenten des Logeffekts."""
    def __init__(self):
        self.n = [0, 0]
        self.summe = [0., 0.]
        self.bindung = [Counter(), Counter()]
        self.alt = [0, 0]

    def add(self, oben, kurz, angebot):
        i = int(oben)
        g, d = angebot.luecken()
        self.n[i] += 1
        self.summe[i] += 100*g
        if d > 0:
            self.bindung[i][g, d] += 1
        if not oben:
            self.alt[int(kurz)] += 1

    def linear(self):
        if not all(self.n):
            raise ValueError("Leere Vergleichszelle")
        return self.summe[0]/self.n[0] - self.summe[1]/self.n[1]

    def komponenten(self):
        # Bündeln für viele Auswertungen von max(eta*g, d).
        rest = Counter()
        for i in range(2):
            for (g, d), n in self.bindung[i].items():
                rest[d/g] += (-1)**i * 100*g*n/self.n[i]
        return self.linear(), tuple(rest.items())

    def vorher(self, paar):
        w, h = (100*sum(n*k[i] for n, k in zip(self.alt, paar))/self.n[0] for i in (0, 1))
        return w, h


def antwort(teile, regel, monat):
    if monat < 1:
        return 0., 0.
    g, zusatz = teile
    a = regel.arbeit(monat)
    druck = sum(w*max(0., x-a) for x, w in zusatz) if regel.deckel else 0.
    return regel.q*g, -regel.q*(a*g + druck)


def anpassen(studien):
    """Je Reform Liste (Gesamtlücke, Lohnziel, Zeitzeilen). Keine Monatsziele."""
    zeilen = list(studien)
    n = sum(g*g for g, _, _ in zeilen)
    if n <= 0:
        raise ValueError("Keine Exposition")
    q = min(1., max(0., sum(g*w for g, w, _ in zeilen)/n))
    def verlust(eta):
        regel = Regel(q, eta)
        return sum(sum(((antwort(t, regel, 1)[1]-h)/se)**2 for t, h, se in zeit)
                   / sum(se**-2 for _, _, se in zeit) for _, _, zeit in zeilen)
    eta = min((i/1000 for i in range(1001)), key=verlust)
    return Regel(q, eta)
