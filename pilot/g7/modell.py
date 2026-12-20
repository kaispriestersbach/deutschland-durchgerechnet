"""G7 · Monatliche Vergabe in einem künstlichen Verbund. Keine empirische Entscheidungsregel."""
from random import Random

from forschung.p09.modell import bestand, wochenluecke


def fordere(ok, grund):
    if not ok:
        raise ValueError(f"G7 · {grund}")


def zeitbilanz(buchungen, erwartet):
    """Je Kind und Ort genau eine Änderung pro Stichtag, auch bei unverändertem Zustand."""
    gesehen = set()
    for ort, kind, wert in buchungen:
        key = (ort, kind)
        fordere(type(kind) is int and key in erwartet and key not in gesehen and type(wert) is int
                and wert == erwartet[key], "Fremde, doppelte oder falsche Zeitbuchung")
        gesehen.add(key)
    fordere(gesehen == set(erwartet), "Zeitbuchung fehlt")
    return sum(x[2] for x in buchungen)


def lauf(v, plan, modus, tausch, start, arm="reform"):
    fordere(modus in ("warteschlange", "los_fest", "agenten") and arm in ("basis", "reform"),
            "Unbekannte Regel")
    g, regel = v["gemeinsam"], v["regeln"][arm]
    n = g["kinder"]
    direkt, spaet = (plan["gruppen"][k] for k in ("direkt", "diensttausch"))
    fordere(sorted(direkt + spaet) == list(range(n)) and
            type(tausch) is int and 0 <= tausch <= len(spaet)
            and type(start) is int and start >= 0, "Gruppen, Diensttausch oder Losstart")
    fordere(v["monatsabstaende"] == list(range(len(plan["zeit"]))) and regel["zusagen"] <= n,
            "Zeitachse oder Zusagen")
    # Die einfache Regel reserviert vorab für die ersten Anmeldungen im Spätdienst.
    reserviert = set(sorted(spaet)[:tausch]) if modus != "agenten" else set()
    rang = list(range(n))
    if modus != "warteschlange":
        Random(start).shuffle(rang)
    alt, neu = [wochenluecke(g["bedarf_minuten"], g[k]) for k in ("alt_minuten", "neu_minuten")]
    fordere(alt > 0 and neu == 0, "Vollständig passendes neues Angebot erforderlich")
    zustand = (0, g["nachbarplaetze"])
    belegt, monate = {}, []
    for t, monat in enumerate(plan["zeit"]):
        vorher, rest_alt = zustand
        zustand = bestand(regel, g["nachbarplaetze"], t, zustand)
        ort, rest = zustand
        fordere(zustand == bestand(regel, g["nachbarplaetze"], t), "Fortschreibung weicht ab")
        plaetze = min(ort, regel["zusagen"])
        verlust = g["nachbarplaetze"] - rest
        anfragen, abgelehnt = [], []
        for kind in rang:
            if len(belegt) == plaetze:
                break
            if kind in belegt:
                continue
            anfragen.append(kind)
            if kind in spaet:
                if modus == "agenten" and len(reserviert) < tausch:
                    reserviert.add(kind)
                if kind not in reserviert:
                    abgelehnt.append(kind)
                    continue
            belegt[kind] = t
        benutzt = reserviert.intersection(belegt)
        fordere(len(belegt) <= plaetze and len(benutzt) <= tausch
                and set(belegt).intersection(spaet) == benutzt, "Überbelegung oder unzulässiger Tausch")
        # Die Kreisbilanz entsteht aus den Änderungen einzelner Kinder, nicht aus Zusagen.
        luecken = [neu if k in belegt else alt for k in range(n)]
        posten = [("Ort", k, alt - x) for k, x in enumerate(luecken)]
        posten += [("Nachbar", k, neu-alt if k < verlust else 0) for k in range(g["nachbarplaetze"])]
        soll = {("Ort", k): alt-neu if k in belegt else 0 for k in range(n)}
        soll.update({("Nachbar", k): neu-alt if k < verlust else 0 for k in range(g["nachbarplaetze"])})
        nettozeit = zeitbilanz(posten, soll)
        fordere(nettozeit == (len(belegt)-verlust)*(alt-neu), "Verdrängung doppelt gebucht")
        monate.append({"monat": monat, "t": t, "dienstantritte": ort-vorher,
                       "aus_nachbarort": rest_alt-rest, "plaetze": plaetze, "nachbarplaetze": rest,
                       "verdraengt": verlust, "netto": plaetze-verlust,
                       "vergabe": {"zugeteilt": len(belegt), "kinder": list(belegt),
                                   "neu": [k for k in belegt if belegt[k] == t],
                                   "angefragt": anfragen, "abgelehnt": abgelehnt,
                                   "tausch_genutzt": len(benutzt), "frei": plaetze-len(belegt),
                                   "offen": n-len(belegt), "netto_genutzt": len(belegt)-verlust,
                                   "luecke_minuten": sum(luecken)/n,
                                   "verlust_nachbar_minuten": verlust*(alt-neu),
                                   "entlastung_minuten": nettozeit}})
    return monate, [belegt.get(k) for k in range(n)]


def warteprofil(zeiten, ids):
    """Stichtag T+12. Noch offene Anträge sind rechtszensiert, keine erfundenen Zugänge."""
    ende = 12
    fordere(ids and len(ids) == len(set(ids)) and
            all(type(k) is int and 0 <= k < len(zeiten) for k in ids), "Leere oder falsche Gruppe")
    werte = [zeiten[k] for k in ids]
    fordere(all(x is None or (type(x) is int and 0 <= x <= ende) for x in werte), "Kein gültiger Zugang")
    n = len(werte)
    noch_offen = [sum(x is None or x > t for x in werte) for t in range(ende+1)]
    median = next((t for t, wartend in enumerate(noch_offen) if 2*wartend <= n), None)
    summe = sum(x if x is not None else ende for x in werte)
    fordere(summe == sum(noch_offen[:-1]), "Wartefläche")
    return {"n": n, "offen_je_stichtag": noch_offen, "zensiert": noch_offen[-1],
            "median_monate": median, "wartemonate_bis_t12": summe,
            "mittel_bis_t12": summe/n, "sofort": n-noch_offen[0], "bis_t6": n-noch_offen[6]}


def profile(zeiten, plan):
    gruppen = {"gesamt": list(range(len(zeiten))), **plan["gruppen"]}
    return {k: warteprofil(zeiten, ids) for k, ids in gruppen.items()}


def fehler(zeiten, kontrolle, plan):
    """Nur Vergleich der bekannten Kunstverläufe. Keine empirischen Gütegrenzen."""
    fordere(len(zeiten) == len(kontrolle) == 20, "Andere Ausgangsgruppe")
    x, y = profile(zeiten, plan), profile(kontrolle, plan)
    ergebnis = {}
    for gruppe in x:
        a, b = x[gruppe], y[gruppe]
        flaeche = sum(abs(i-j) for i, j in zip(a["offen_je_stichtag"][:-1], b["offen_je_stichtag"][:-1]))
        ergebnis[gruppe] = {"mittlere_wartezeit_fehler": (a["wartemonate_bis_t12"]-b["wartemonate_bis_t12"])/a["n"],
                            "abstand_verteilung_monate": flaeche / a["n"],
                            "offene_faelle_fehler": a["zensiert"]-b["zensiert"]}
    return ergebnis
