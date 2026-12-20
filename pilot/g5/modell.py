"""G5.1 · Kleine offene Testwirtschaft. Kein BIP-Modell."""
from pilot.g1.pruefen import pruefe_paar


# Konsumquote in Prozent, reale Mehrkapazität in Cent von 2025.
STRUKTUREN = {"statisch": (0, None), "festpreis": (60, None), "engpass": (60, 20000),
              "niedrig": (40, None), "hoch": (80, None)}
GRENZE = 20
TOLERANZ = 1
INLAND = 800000
IMPORT = 200000
SATZ = 2000  # Cent je Arbeitsstunde.
KONTEN = ("haushalte", "betriebe", "staat", "sozialkasse", "ausland")
WEGE = {
    "lohn": ("betriebe", "haushalte"),
    "steuer": ("haushalte", "staat"),
    "beitrag": ("haushalte", "sozialkasse"),
    "grundzahlung": ("staat", "haushalte"),
    "transfer": ("staat", "haushalte"),
    "konsum_inland": ("haushalte", "betriebe"),
    "konsum_import": ("haushalte", "ausland"),
    "export": ("ausland", "betriebe"),
    "energie": ("betriebe", "ausland"),
    "ersatzinvestition": ("betriebe", "ausland"),
    "zins": ("staat", "ausland"),
    "kredit": ("ausland", "staat"),
}


def fordere(ok, grund):
    if not ok:
        raise ValueError("G5 · " + grund)


def ganz(x):
    return type(x) is int and x >= 0


def runde(zaehler, nenner):
    fordere(ganz(zaehler) and ganz(nenner) and nenner > 0, "Ungültige Einheit")
    return (2 * zaehler + nenner) // (2 * nenner)


def fixpunkt(funktion):
    """Erst Stufengrenze, dann Residuum am tatsächlich übergebenen Betrag prüfen."""
    x = 0
    for nr in range(1, GRENZE + 1):
        y = funktion(x)
        fordere(ganz(y), "Rückgabe in ganzen Cent erforderlich")
        if abs(y - x) <= TOLERANZ:
            test = funktion(y)
            fordere(ganz(test) and abs(test - y) <= TOLERANZ, "Residuum zu groß")
            fordere(test != x or y == x, "Zweierzyklus trotz kleiner Änderung")
            return y, nr, test - y
        x = y
    raise ValueError("G5 · Keine Konvergenz. Vollständiges Paar verworfen.")


def buche(posten):
    """Genau eine Zahlung je Zweck und Jahr. Kredite sind Finanzierung, kein Erlös."""
    konten = dict.fromkeys(KONTEN, 0)
    gesehen = set()
    for art, wert in posten:
        fordere(art in WEGE and art not in gesehen and ganz(wert),
                "Unbekannte, doppelte oder ungültige Buchung")
        gesehen.add(art)
        von, an = WEGE[art]
        konten[von] -= wert
        konten[an] += wert
    fordere(gesehen == set(WEGE) and sum(konten.values()) == konten["staat"] == 0,
            "Unvollständige Buchungen oder Finanzierungslücke")
    return konten


def jahr(aussen, struktur, transfer, schuld):
    fordere(struktur in STRUKTUREN and ganz(transfer) and transfer in (0, 100000)
            and ganz(schuld), "Unzulässige Eingaben")
    quote, grenze = STRUKTUREN[struktur]
    export = 26000 * aussen["exportnachfrage_index"]
    energie = 1000 * aussen["energiepreis_index"]
    invest = 15 * aussen["investitionsindex"] * aussen["importpreis_index"]
    zins = runde(schuld * (200 + aussen["zinsveraenderung_basispunkte"]), 10000)

    def produktion(konsumplus):
        importe = runde(konsumplus, 5)
        lokal = konsumplus - importe
        menge = lokal if grenze is None else min(grenze, lokal)
        lohn = runde((INLAND + export + menge) * 50, aussen["produktivitaetsindex"])
        steuer = runde(lohn, 5)
        beitrag = runde(lohn, 10)
        return importe, lokal, menge, lohn, steuer, beitrag

    _, _, _, l0, t0, b0 = produktion(0)

    def reaktion(konsumplus):
        _, _, _, l, t, b = produktion(konsumplus)
        zusatz = transfer + (l - l0) - (t - t0) - (b - b0)
        return runde(zusatz * quote, 100)

    if quote:
        plus, nr, residuum = fixpunkt(reaktion)
    else:
        plus, nr, residuum = 0, 0, 0
    importe, lokal, menge, lohn, steuer, beitrag = produktion(plus)
    kredit = transfer + zins - (steuer - t0)
    # Der inländische Güterpreis räumt den begrenzten Markt. Index 100 = 10.000 bp.
    preis = runde(10000 * (INLAND + lokal), INLAND + menge)
    korb = runde(4 * preis + 100 * aussen["importpreis_index"], 5)
    zahlungen = {"lohn": lohn, "steuer": steuer, "beitrag": beitrag, "grundzahlung": t0,
                 "transfer": transfer, "konsum_inland": INLAND + lokal,
                 "konsum_import": IMPORT + importe, "export": export, "energie": energie,
                 "ersatzinvestition": invest, "zins": zins, "kredit": kredit}
    konten = buche(zahlungen.items())
    konsum = INLAND + IMPORT + plus
    einkommen = lohn - steuer - beitrag + t0 + transfer
    fordere(konten["haushalte"] == einkommen - konsum
            and konten["betriebe"] == INLAND + lokal + export - lohn - energie - invest
            and konten["ausland"] == IMPORT + importe + energie + invest + zins - export - kredit
            and konten["sozialkasse"] == beitrag, "Sektoren stimmen nicht überein")
    return {"transfer_cent": transfer, "erstkonsum_cent": reaktion(0),
            "erstimporte_cent": runde(reaktion(0), 5), "zusatzimporte_cent": importe,
            "schuld_anfang_cent": schuld, "kredit_cent": kredit, "zins_cent": zins,
            "schuld_ende_cent": schuld + kredit, "steuer_rueckfluss_cent": steuer - t0,
            "konsum_cent": konsum, "lohn_cent": lohn, "stunden": lohn / SATZ,
            "einkommen_cent": einkommen, "preisindex_bp": korb, "inlandspreis_bp": preis,
            "reallohn_cent_je_stunde": runde(SATZ * 10000, korb),
            "menge_zusatz_cent_2025": menge, "importe_cent": IMPORT + importe + energie + invest,
            "export_cent": export, "investition_cent": invest, "zahlungen_cent": zahlungen,
            "konten": konten, "rest": sum(konten.values()),
            "iterationen": nr, "residuum_cent": residuum}


def lauf(basis, reform, struktur, *, zusaetze=()):
    pfad = pruefe_paar(basis, reform)
    fordere(zusaetze == () and pfad["variante"] == "W2" and pfad["kopplung"] is False,
            "Externe Zusatzbuchung oder nicht freigegebene Kopplung")
    schulden = {"basis": 0, "reform": 0}
    vermoegen = {arm: dict.fromkeys(KONTEN, 0) for arm in schulden}
    paare = {}
    for j, aussen in pfad["jahre"].items():
        paar = {}
        for arm in schulden:
            transfer = 100000 if arm == "reform" and int(j) >= 2026 else 0
            d = jahr(aussen, struktur, transfer, schulden[arm])
            # Vom Zahlungssaldo zum Nettogeldvermögen. Eine Kreditaufnahme
            # schafft beim Gläubiger eine Forderung und beim Staat eine Schuld.
            anfang = vermoegen[arm]
            ende = {k: anfang[k] + saldo for k, saldo in d["konten"].items()}
            ende["staat"] -= d["kredit_cent"]
            ende["ausland"] += d["kredit_cent"]
            fordere(sum(ende.values()) == 0 and ende["staat"] == -d["schuld_ende_cent"],
                    "Bestandsbilanz")
            d["geldvermoegen_ende_cent"] = ende
            d["oeffentlich_netto_cent"] = ende["staat"] + ende["sozialkasse"]
            vermoegen[arm] = ende
            schulden[arm] = d["schuld_ende_cent"]
            paar[arm] = d
        delta = {k: paar["reform"][k] - paar["basis"][k]
                 for k in ("konsum_cent", "lohn_cent", "einkommen_cent", "preisindex_bp",
                           "reallohn_cent_je_stunde", "importe_cent", "schuld_ende_cent")}
        delta["stunden"] = delta["lohn_cent"] / SATZ
        paar["differenz"] = delta
        paare[j] = paar
    return paare
