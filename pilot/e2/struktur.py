"""E2 · Nur vollständig konstruierte Modelle. Keine Eingabeschnittstelle für Erhebungsdaten."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from pilot.b4.faelle import haushalte

ZELLEN = tuple("-".join(teile) for teile in product("NS", "AF", "TV"))


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"E2 · {grund}")


def jahre(plan, daten):
    fordere(daten["art"] == plan["art"] == "synthetisch", "Ausschließlich synthetische Probe")
    for feld in ("erhebungsjahr", "einkommensjahr"):
        fordere(daten[feld] == plan[feld] and type(daten[feld]) is int, f"{feld} unvereinbar")
    fordere(set(daten["gruppen"]) == set(ZELLEN), "Vollständiges Zellraster erforderlich")


def schluessel(haushalt_ids, personen, jobs):
    """Prüft auch Haushaltstreue der Fall-IDs und Zuordnung aller Jobs."""
    def kennung(k):
        return type(k) is str and k.strip() == k and bool(k)

    fordere(all(kennung(h) for h in haushalt_ids), "Ungültige Haushaltskennung")
    haushalt = set(haushalt_ids)
    fordere(len(haushalt) == len(haushalt_ids) > 0, "Haushalt doppelt oder leer")
    personen_ids, kinder, job_ids = {}, set(), set()
    steuer, leistung = {}, {}
    for p, h, kind, s, l in personen:
        fordere(kennung(p) and p not in personen_ids and h in haushalt, "Person doppelt oder Haushalt fehlt")
        fordere(type(kind) is bool and kennung(s) and kennung(l),
                "Fallzuordnung fehlt")
        personen_ids[p] = h
        if kind:
            kinder.add(p)
        for fall, gruppe in ((s, steuer), (l, leistung)):
            fordere(gruppe.setdefault(fall, h) == h, "Ein Fall überschreitet Haushaltsgrenzen")
    fordere(set(personen_ids.values()) == haushalt, "Haushalt ohne Mitglieder")
    for j, p, h in jobs:
        fordere(kennung(j) and j not in job_ids and p not in kinder and p in personen_ids and personen_ids[p] == h,
                "Job doppelt oder Person und Haushalt unvereinbar")
        job_ids.add(j)
    return {"haushalte": len(haushalt), "personen": len(personen_ids), "jobs": len(job_ids),
            "steuerfaelle": len(steuer), "leistungsgemeinschaften": len(leistung)}


def b4_kontrolle():
    """Nur Schlüssel. Weder Geld noch Gewichte noch Verknüpfungen mit dem E2-Bestand."""
    faelle = haushalte()
    ergebnis = {}
    for monat in sorted({h["monat"] for h in faelle}):
        ids, personen, jobs = [], [], []
        for h in faelle:
            if h["monat"] != monat:
                continue
            key = h["id"]
            ids.append(key)
            personen.append((key + "-P1", key, False, key + "-S", key + "-L"))
            for k in range(len(h["kinder"])):
                personen.append((f"{key}-K{k+1}", key, True, key + "-S", key + "-L"))
            jobs.extend((j["id"], j["person"], key) for j in h["jobs"])
        ergebnis[monat] = schluessel(ids, personen, jobs)
    return ergebnis


def modell(muster):
    ids, personen, jobs = [], [], []
    for zelle, zeilen in muster["gruppen"].items():
        _, typ, umfang = zelle.split("-")
        for i, (stunden, gewicht, betrag) in enumerate(zeilen, 1):
            fordere(type(stunden) is int and stunden > 0 and (stunden < 30) == (umfang == "T"),
                    "Erwerbsumfang widersprüchlich")
            fordere(type(gewicht) is int and gewicht > 0, "Ungültiges Startgewicht")
            fordere(betrag is None or (type(betrag) is int and betrag >= 0), "Centbetrag fehlt")
            h = f"E-{zelle}-{i}"
            ids.append(h)
            personen.append((h + "-P1", h, False, h + "-S1", h + "-L"))
            if typ == "F":
                personen.extend([(h + "-P2", h, False, h + "-S2", h + "-L"),
                                 (h + "-K", h, True, h + "-S1", h + "-L")])
            jobs.append((h + "-J", h + "-P1", h))
    return schluessel(ids, personen, jobs)


def kalibrieren(muster, ziel):
    """Nur die vorgegebenen Regionsränder verwenden. Kein Zugriff auf die Prüfwerte."""
    roh = Counter()
    for k, zeilen in muster["gruppen"].items():
        roh[k[0]] += sum(gewicht for _, gewicht, _ in zeilen)
    fordere(set(ziel) == set(roh) and all(roh[r] > 0 and type(z) is int and z > 0
                                         for r, z in ziel.items()), "Regionsrand nicht erreichbar")
    faktor = {r: Fraction(z, roh[r]) for r, z in ziel.items()}
    zellen = {k: [(betrag, faktor[k[0]] * gewicht) for _, gewicht, betrag in zeilen]
              for k, zeilen in muster["gruppen"].items()}
    for r, z in ziel.items():
        fordere(sum(w for k, f in zellen.items() if k[0] == r for _, w in f) == z,
                "Rand nach Kalibrierung falsch")
    return zellen, {r: {"vorher": roh[r], "faktor": str(faktor[r]), "nachher": z}
                    for r, z in ziel.items()}


def quantile(paare, prozente):
    if not paare:
        return None
    geordnet = sorted(paare)
    gesamt = sum(w for _, w in paare)
    ausgabe = []
    for p in prozente:
        kumuliert = 0
        for x, w in geordnet:
            kumuliert += w
            if 100 * kumuliert >= p * gesamt:
                ausgabe.append(x)
                break
    return ausgabe


def kontrollweg(paare, prozente):
    """Unabhängige Rangkontrolle durch Auslegen kleiner ganzzahliger Prüfgewichte."""
    if not paare:
        return None
    fordere(all(w.denominator == 1 and 0 < w <= 50 for _, w in paare), "Keine Rangkontrolle")
    liste = sorted(x for x, w in paare for _ in range(int(w)))
    return [liste[(p * len(liste) + 99) // 100 - 1] for p in prozente]


def neff(paare):
    w = [gewicht for _, gewicht in paare]
    return sum(w)**2 / sum(x*x for x in w) if w else None


def gruppe(paare, pr, plan):
    grenzen = plan["testgrenzen"]
    gewichte = [w for _, w in paare]
    belegt = [(x, w) for x, w in paare if x is not None]
    fehler = []
    gesamt = sum(plan["kalibrierung"].values())
    diff = Fraction(sum(gewichte) - pr["masse"], gesamt) * 10000
    if abs(diff) > grenzen["abweichung_anteil_basispunkte"]:
        fehler.append("Zellanteil")
    extrem = sum(100 * w > grenzen["maximum_anteil_gewicht_prozent"] * sum(gewichte) for w in gewichte)
    if extrem:
        fehler.append("Extremgewicht")
    if len(paare) != len(belegt):
        fehler.append("Fehlwert")
    if not paare:
        fehler.append("Keine Überlappung")
    if len(belegt) < grenzen["minimum_haushalte"] or neff(belegt) < grenzen["minimum_n_eff"]:
        fehler.append("Zu kleine Prüfgruppe")
    vergleiche = {}
    if "Zu kleine Prüfgruppe" not in fehler:
        grenzen_x = [x for x, _ in belegt]
        varianten = [("vollstaendig", None)]
        if len(belegt) < len(paare):
            varianten.extend([("unten", min(grenzen_x)), ("oben", max(grenzen_x))])
        for name, ersatz in varianten:
            werte = belegt if ersatz is None else [(ersatz if x is None else x, w) for x, w in paare]
            q = quantile(werte, plan["quantile_prozent"])
            fordere(q == kontrollweg(werte, plan["quantile_prozent"]), "Rangkontrolle fehlgeschlagen")
            delta = [abs(x-y) for x, y in zip(q, pr["quantile_cent"])]
            if max(delta) > grenzen["abweichung_quantil_cent"]:
                fehler.append("Quantil " + name)
            vergleiche[name] = {"ist_cent": q, "soll_cent": pr["quantile_cent"],
                                "absoluter_fehler_cent": delta}
    return {"n": len(paare), "n_belegt": len(belegt), "fehlend": len(paare)-len(belegt),
            "n_eff": float(neff(paare)) if paare else None,
            "n_eff_belegt": float(neff(belegt)) if belegt else None,
            "gewicht_min_max": [float(min(gewichte)), float(max(gewichte))] if paare else None,
            "extremgewichte": extrem, "masse_test": float(sum(gewichte)), "masse_soll": pr["masse"],
            "abweichung_basispunkte": float(diff), "quantile": vergleiche, "sperrgruende": fehler,
            "synthetischer_test": "gesperrt" if fehler else "bestanden",
            "stichprobenintervall": None, "hochrechnung": False}


def gemeinsame_verteilung():
    """Zwei Vierertafeln mit gleichen eindimensionalen und paarweisen Rändern."""
    welten = [[x for x in product((0, 1), repeat=3) if sum(x) % 2 == rest] for rest in (0, 1)]
    for n in (1, 2):
        for spalten in combinations(range(3), n):
            a, b = [Counter(tuple(x[j] for j in spalten) for x in welt) for welt in welten]
            fordere(a == b, "Ränder widersprechen sich")
    return {"merkmale": ["Vollzeit", "Betreuungslücke", "materielle Belastung"],
            "synthetische_tafeln": welten,
            "dreifachanteil_prozent": [25 * welt.count((1, 1, 1)) for welt in welten],
            "reale_verteilung": None, "status": "nicht identifizierbar"}
