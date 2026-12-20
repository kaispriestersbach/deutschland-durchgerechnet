"""Zwei synthetische Übergaben. Keine Hochrechnung oder empirische Verhaltensregel."""

from fractions import Fraction
from random import Random


AUSSENPFAD = {"exportnachfrage_index": 100, "importpreis_index": 100, "energiepreis_index": 100,
              "zinsveraenderung_basispunkte": 0, "partnerreaktion": "aus"}


def pruefe(ok, hinweis):
    if not ok:
        raise ValueError(f"P09 · {hinweis}")


def ganz(wert):
    return type(wert) is int and wert >= 0


def bestand(regel, nachbar, monat, vorher=None):
    """Ohne Vorzustand direkt zählen, sonst nur die Ereignisse dieses Monats buchen."""
    ort, rest = (0, nachbar) if vorher is None else vorher
    for start in regel["dienstantritte"]:
        m, neu, wechsel = (start[k] for k in ("monat", "plaetze", "aus_nachbarort"))
        pruefe(set(start) == {"monat", "plaetze", "aus_nachbarort"}
               and all(map(ganz, (m, neu, wechsel))) and wechsel <= neu and m <= 12,
               "Ungültiger Dienstantritt")
        if m == monat or (vorher is None and m < monat):
            ort += neu
            rest -= wechsel
    pruefe(rest >= 0, "Mehr Abgänge als Plätze im Nachbarort")
    return ort, rest


def zuteilen(g, regel, verfuegbar, modus, reihenfolge):
    grenze = min(regel["zusagen"], verfuegbar)
    if modus != "odd":
        return list(range(min(g["kinder"], grenze)))
    # Erst bei einem passenden Angebot die Reservierung übernehmen.
    von, bis = g["bedarf_minuten"]
    a, b = g["neu_minuten"]
    belegt = []
    for kind in reihenfolge:
        if len(belegt) == grenze:
            break
        if a <= von and b >= bis:
            belegt.append(kind)
    return belegt


def wochenluecke(bedarf, fenster):
    """Fünf identische Werktage, kein Bedarf am Wochenende."""
    for intervall in (bedarf, fenster):
        pruefe(isinstance(intervall, (list, tuple)) and len(intervall) == 2 and
               all(map(ganz, intervall)), "Zeitfenster in ganzen Minuten erwartet")
    a, b = bedarf
    c, d = fenster
    pruefe(0 <= a < b <= 1440 and 0 <= c < d <= 1440, "Unzulässiges Zeitfenster")
    return 5 * (b - a - max(0, min(b, d) - max(a, c)))


def abrechnen(zeit, satz):
    pruefe(ganz(zeit) and ganz(satz), "Ungültige Lohnangabe")
    betrag, rest = divmod(zeit * satz, 60)
    pruefe(not rest, "Keine Rundung für Bruchteile eines Cent vereinbart")
    return betrag


# Ein Beleg je Geschäftsvorfall mit genau einem Lieferanten und zwei Kontoseiten.
KONTEN = {"L1": ("Verdienst", "Betrieb", "Haushalt"),
          "zuschuss": ("Förderstelle", "Staat", "Träger"),
          "restetat": ("Haushaltsplanung", "Staat", "Alternativanbieter")}


def bilanz(belege, etat):
    konten, gesehen = {}, set()
    for art, modul, ausgabe, einnahme in belege:
        pruefe(art in KONTEN and art not in gesehen, "Fremde oder doppelte Buchung")
        lieferant, von, an = KONTEN[art]
        pruefe(modul == lieferant, "Fremdes Modul")
        pruefe(ganz(ausgabe) and ganz(einnahme) and ausgabe == einnahme, "Kontenabweichung")
        gesehen.add(art)
        konten[von] = konten.get(von, 0) - ausgabe
        konten[an] = konten.get(an, 0) + einnahme
    pruefe(gesehen == set(KONTEN) and konten["Staat"] == -etat, "Unvollständige Finanzierung")
    pruefe(sum(konten.values()) == 0, "Bilanzfehler")
    return konten


def fixpunkt(start_cent, schritt, grenzen):
    """Reiner Schnittstellentest für eine mögliche spätere Kopplung in Cent."""
    pruefe(type(start_cent) is int and ganz(grenzen["toleranz_cent"])
           and ganz(grenzen["max_schritte"]) and grenzen["max_schritte"] > 0, "Ungültige Iterationsgrenze")
    x = start_cent
    for _ in range(grenzen["max_schritte"]):
        y = schritt(x)
        pruefe(type(y) is int, "Kein gültiger Centwert")
        if abs(y - x) <= grenzen["toleranz_cent"]:
            return y
        x = y
    raise ValueError("P09 · Keine Konvergenz, Lauf gesperrt")


def lauf(vertrag, arm, modus):
    g = vertrag["gemeinsam"]
    regel = vertrag["regeln"][arm]
    pruefe(set(g) == {"kinder", "nachbarplaetze", "losstart", "bedarf_minuten", "alt_minuten",
                      "neu_minuten", "stundenlohn_cent", "bezahlte_minuten", "etat_cent", "aussenpfad"},
           "Unzulässiger gemeinsamer Zusatzpfad")
    pruefe(g["aussenpfad"] == AUSSENPFAD, "Ungeprüfter Außenpfad")
    monate = vertrag["monatsabstaende"]
    pruefe(vertrag["start"] == "2026-01-01" and monate == list(range(13))
           and all(map(ganz, monate)), "Messkalender")
    pruefe(ganz(g["kinder"]) and g["kinder"] > 0 and ganz(g["nachbarplaetze"]), "Ausgangsbestand")
    pruefe(ganz(g["stundenlohn_cent"]) and ganz(g["etat_cent"]) and ganz(g["losstart"]),
           "Ausgangswerte")
    pruefe(regel["untergrenze_cent"] is None or ganz(regel["untergrenze_cent"]), "Lohnsatz")
    alt = wochenluecke(g["bedarf_minuten"], g["alt_minuten"])
    neu = wochenluecke(g["bedarf_minuten"], g["neu_minuten"])
    pruefe(alt > 0 and neu == 0, "Fester Ausgangsbedarf und passende neue Fenster erforderlich")
    pruefe(set(regel) == {"untergrenze_cent", "zusagen", "zuschuss_cent", "dienstantritte"},
           "Unzulässiger Zusatzpfad")
    pruefe(modus in ("einfach", "bestand", "odd") and not vertrag["rueckkopplung"]["aktiv"],
           "Ungeprüfte Modellkopplung")
    pruefe(ganz(regel["zusagen"]) and ganz(regel["zuschuss_cent"]), "Ungültige Förderung")
    satz = g["stundenlohn_cent"]
    if regel["untergrenze_cent"] is not None:
        satz = max(satz, regel["untergrenze_cent"])
    lohn = abrechnen(g["bezahlte_minuten"], satz)
    los = list(range(g["kinder"]))
    Random(g["losstart"]).shuffle(los)
    zustand = (0, g["nachbarplaetze"])
    monate = []
    for t in vertrag["monatsabstaende"]:
        zustand = bestand(regel, g["nachbarplaetze"], t, None if modus == "einfach" else zustand)
        ort, rest = zustand
        kinder = zuteilen(g, regel, ort, modus, los)
        n = len(kinder)
        pruefe(n == len(set(kinder)) and n <= min(ort, regel["zusagen"]), "Überbelegung")
        foerderung = n * regel["zuschuss_cent"]
        uebrig = g["etat_cent"] - foerderung
        pruefe(uebrig >= 0, "Finanzierungslücke")
        konten = bilanz([("L1", "Verdienst", lohn, lohn),
                         ("zuschuss", "Förderstelle", foerderung, foerderung),
                         ("restetat", "Haushaltsplanung", uebrig, uebrig)], g["etat_cent"])
        verlust = g["nachbarplaetze"] - rest
        minuten = (g["kinder"] - n) * alt + n * neu
        monate.append({"bestand": zustand, "zuteilung": kinder, "konten": konten,
                       "L1": lohn, "K1": Fraction(minuten, g["kinder"]),
                       "dritte": verlust * (alt - neu), "netto_plaetze": n - verlust,
                       "offen": g["kinder"] - n, "zuschuss": foerderung, "restetat": uebrig,
                       "staat": konten["Staat"], "bilanz": sum(konten.values())})
    return monate


MESSUNG = {"L1": 12, "K1": 6, "dritte": 6, "netto_plaetze": 6, "offen": 6,
           "zuschuss": 6, "restetat": 6, "staat": 6, "bilanz": 6}


def vergleich(vertrag, modus):
    """Beide Läufe lesen dieselben äußeren Bedingungen und dieselbe Ausgangsgruppe."""
    if modus in ("nachfrage", "gleichgewicht"):
        return {key: None for key in MESSUNG}
    basis, reform = (lauf(vertrag, arm, modus) for arm in ("basis", "reform"))
    return {key: reform[t][key] - basis[t][key] for key, t in MESSUNG.items()}


def marktprobe(vertrag, annahme, reserve):
    """Isolierter künstlicher Mengen- und Preistest. Keine Rückgabe ins Haushaltsmodell."""
    probe = vertrag["marktprobe"]
    pruefe(probe["status"] == "isolierter Rechentest"
           and ganz(probe["cent_pro_impuls"]) and probe["cent_pro_impuls"] > 0
           and ganz(probe["cent_pro_verdraengter_einheit"])
           and probe["cent_pro_verdraengter_einheit"] > 0, "Unzulässige Testannahme")
    pruefe(ganz(reserve) and annahme in ("statisch", "nachfrage", "gleichgewicht")
           and reserve in probe["reserven"], "Unbekannte Marktprobe")
    delta = vergleich(vertrag, "bestand")
    pruefe(delta["zuschuss"] == -delta["restetat"] and delta["staat"] == 0,
           "Kein gemeinsam finanzierter Impuls")
    impuls, rest = divmod(delta["zuschuss"], probe["cent_pro_impuls"])
    pruefe(rest == 0, "Impuls nicht ganzzahlig")
    menge = 0 if annahme == "statisch" else min(impuls, reserve)
    offen = impuls - menge
    verdraengt = offen if annahme == "gleichgewicht" else 0
    preis = verdraengt * probe["cent_pro_verdraengter_einheit"]
    return {**delta, "alternativmenge": -impuls, "marktmenge": menge, "marktpreis": preis, "ueberhang": offen - verdraengt,
            "verdraengt": verdraengt}
