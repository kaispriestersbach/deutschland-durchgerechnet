"""Eigenständige Kunstwelten. Kein Aufruf des geprüften Modells oder der Auswertung."""
from random import Random

WELTEN = ("untergrenze", "austritte", "krise", "boom", "luecken",
          "vorziehen", "ausstrahlung", "zwilling")


def basis():
    # 24 Regionen, je fünf Einzeljobs. Reihenfolge ist der Personenschlüssel.
    return [{"region": r, "satz": s, "stunden": [99, 101, 100] * 4}
            for r in range(24) for s in (790, 830, 860, 910, 960)]


def ziehen(seed, laeufe):
    """Je Wiederholung gemeinsame Zufallszahlen. Nur die Prüfstelle erhält den Schlüssel."""
    personen = basis()
    tief = [i for i, p in enumerate(personen) if p["satz"] < 850]
    rng = Random(f"kunstverlauf/{seed}")
    reihenfolge = Random(f"folge/{seed}")
    for lauf in range(laeufe):
        branche = [round(rng.gauss(0, 2400)) for _ in range(8)]
        umfeld = [rng.randint(-1800, 1800) for _ in range(24)]
        rest = [rng.randint(-1200, 1200) for _ in personen]
        vor = [p["satz"]*100 + rng.randint(-1200, 1200) for p in personen]
        abgang = set(rng.sample(tief, 4))
        verluste = set(sorted(tief, key=lambda i: rest[i])[:6])
        faelle = list(WELTEN)
        reihenfolge.shuffle(faelle)
        for fall in faelle:
            ziel, ohne, mit = [], [], []
            dezember = vor.copy()
            for i, p in enumerate(personen):
                r, s = p["region"], p["satz"]
                alt = s*100 + umfeld[r] + rest[i]
                if s < 850:
                    alt += branche[r//3]
                if fall == "krise":
                    alt -= 10000 + (3500 if s < 850 else 0)
                if fall == "boom" and s < 850 and r < 12:
                    alt += 8000
                neu = alt
                if s < 850:
                    if fall != "krise":
                        neu += (850-s)*100
                    if fall == "austritte" and i in abgang:
                        neu = 0
                    if fall == "vorziehen":
                        dezember[i] += (850-s)*100
                    if fall == "zwilling":
                        # Die alternative Gegenwelt ändert nur den unbeobachteten Pfad.
                        alt += 8000
                    ohne.append(alt)
                    mit.append(neu)
                elif fall == "ausstrahlung" and s < 935:
                    neu += 3000
                if fall == "luecken" and i in verluste:
                    ziel.append(None)
                elif fall == "luecken" and s < 850 and rest[i] > 600:
                    ziel.append(neu + 5000)
                else:
                    ziel.append(neu)
            wahrheit = dict(lauf=lauf, fall=fall, brutto_cent=sum(mit)/len(mit),
                             wirkung_cent=(sum(mit)-sum(ohne))/len(mit))
            yield {"2014-12": dezember, "2016-01": ziel}, wahrheit
