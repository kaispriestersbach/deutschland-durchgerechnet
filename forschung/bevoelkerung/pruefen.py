"""Erstellt oder prüft die synthetischen Ausgangshaushalte und ihre Kontrolltabellen."""
import argparse
import json
from dataclasses import asdict
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bevoelkerung.modell import (Annahmen, ORT, TYPEN, dezile, haushalte, lesen,
                                  wert, zellen)
from programmauftrag.r1.konten import anteil, fordere
from programmauftrag.r1.pruefen import csv_bytes
from programmauftrag.r2.tarife import konsum


def gewicht(hh):
    return sum(h.gewicht for h in hh)


def mittel(hh, merkmal):
    n = gewicht(hh)
    return round(sum(getattr(h, merkmal)*h.gewicht for h in hh)/n, 2) if n else None


def median(hh):
    lauf = 0
    for h in sorted(hh, key=lambda x: x.bestand):
        lauf += h.gewicht
        if lauf*2 >= gewicht(hh):
            return h.bestand


def auswertung(hh):
    n = gewicht(hh)
    bekannt = [h for h in hh if h.algii is not None]
    bezug = [h for h in bekannt if h.algii]
    z = {}
    for h in hh:
        k = h.typ, h.ab
        z[k] = z.get(k, 0)+h.gewicht
    return dict(Quellzellen=len(z), Gewicht=n,
                Max_Zelle_pct=round(100*max(z.values())/n, 3) if n else None,
                Max_Profil_pct=round(100*max(h.gewicht for h in hh)/n, 3) if n else None,
                Netto=mittel(hh, "netto"), Brutto=mittel(hh, "brutto"),
                Konsum=mittel(hh, "konsum"), Nahrung=mittel(hh, "nahrung"),
                Wohnen=mittel(hh, "wohnen"), Rest=mittel(hh, "rest"),
                Vermoegen=mittel(hh, "bestand"), Median_V=median(hh),
                Grundbesitz_pct=round(100*gewicht(h for h in hh if h.immobilien)/n, 3) if n else None,
                Oeffentlich=mittel(hh, "oeffentlich"),
                ALGII_offen=n-gewicht(bekannt), ALGII_Bezug=gewicht(bezug) if bekannt else None,
                ALGII_Quote_bekannt_pct=round(100*gewicht(bezug)/gewicht(bekannt), 3) if bekannt else None,
                Vermoegen_Bezug=mittel(bezug, "bestand"),
                Teilkorb_offen=gewicht(h for h in hh if h.teilkorb_cent is None))


def gruppen(daten, klassenweise=False):
    rang = list(dezile(daten, klassenweise))
    for d in range(11):
        for typ in ("Alle", *TYPEN):
            hh = [h for i, h in rang if (not d or i == d) and (typ == "Alle" or typ == h.typ)]
            yield dict(Dezil=d or "Alle", Typ=typ, **auswertung(hh))


def abgleich(daten):
    basis = zellen()
    for z in lesen("raender"):
        def passt(typ, ab):
            return z["Typ"] in (typ, "Alle") and z["Ab"] in (str(ab), "alle")
        hh = [h for h in daten if passt(h.typ, h.ab)]
        anzahl = sum(wert(v["Erfasst"]) for k, v in basis.items() if passt(*k))
        for feld in ("Erfasst", "Tausend", "Brutto", "Netto", "Konsum", "Nahrung", "Wohnen", "Oeffentlich"):
            ist = (anzahl if feld == "Erfasst" else gewicht(hh)//1000 if feld == "Tausend"
                   else mittel(hh, feld.lower()))
            ziel = wert(z[feld])
            yield dict(Typ=z["Typ"], Ab=z["Ab"], Merkmal=feld,
                       Publiziert=ziel, Modell=ist, Differenz=round(ist-ziel, 2))


def szenarien():
    for name, a in [("Basis", Annahmen()), ("nur Typ", Annahmen(zuordnung="Typ")),
                    ("nur Rang", Annahmen(zuordnung="Rang")), ("gleiche Werte je Status", Annahmen(streuung=False)),
                    ("Rang nach Klasse", Annahmen()),
                    ("Bezug unabhängig", Annahmen(niedrige_zuerst=False)),
                    ("500 Euro", Annahmen(zahlung=500)), ("700 Euro", Annahmen(zahlung=700))]:
        daten = list(haushalte(a))
        for z in gruppen(daten, name == "Rang nach Klasse"):
            if z["Typ"] == "Alle" or z["Dezil"] == "Alle":
                yield dict(Variante=name, **z)


def preisprobe(daten):
    """Frei gewählte Abdeckung, keine Warenklassifikation. Euro pro Monat."""
    rang = list(dezile(daten))
    for d in range(1, 11):
        for typ in ("Alle", *TYPEN):
            hh = [h for i, h in rang if i == d and typ in ("Alle", h.typ)]
            if not hh:
                continue
            for teil in (5000, 10000):
                for weiter in (0, 5000, 10000):
                    plus = handel = ausfall = 0
                    for h in hh:
                        alt = anteil(h.nahrung*100, teil)
                        _, ust, netto = konsum(alt, 7, 7, 0)
                        preis, neu, erloes = konsum(alt, 7, 5, weiter)
                        plus += (alt-preis)*h.gewicht
                        handel += (erloes-netto)*h.gewicht
                        ausfall += (ust-neu)*h.gewicht
                    fordere(plus+handel == ausfall, "Kontenabweichung")
                    budget = sum(h.gewicht*h.konsum for h in hh)
                    nenner = 100*gewicht(hh)
                    yield dict(Dezil=d, Typ=typ, Anteil_bp=teil, Weitergabe_bp=weiter,
                               Vorteil_EUR=round(plus/nenner, 4), Konsum_pct=round(plus/budget, 4) if budget else None,
                               Handel_EUR=round(handel/nenner, 4), Ausfall_EUR=round(ausfall/nenner, 4))


def vermoegensabgleich(daten):
    for z in lesen("bestand"):
        if z["S2"] != "34":
            continue
        hh = [h for h in daten if h.typ == z["Gruppe"]]
        for feld, merkmal in [("Geld", "geld"), ("Immobilien", "immobilien"),
                               ("Schulden", "schulden"), ("Netto", "bestand"), ("Median", None)]:
            ist = mittel(hh, merkmal) if merkmal else median(hh)
            ziel = int(z[feld])*100
            yield dict(Typ=z["Gruppe"], Merkmal=feld, EVS_EUR=ziel, Modell_EUR=ist,
                       Differenz=round(ist-ziel, 2), Verwendet="ja" if feld in
                       ("Geld", "Immobilien", "Schulden") else "nein")


def tabellen():
    daten = list(haushalte())
    fordere(len(set(h.id for h in daten)) == len(daten), "Kennungen")
    for k, z in zellen().items():
        gruppe = [h for h in daten if (h.typ, h.ab) == k]
        fordere(gewicht(gruppe) == wert(z["Tausend"])*1000, "Zellgewicht")
        a = wert(z["ALGII"])
        if a is None:
            fordere(all(h.algii is None for h in gruppe), "Unbekannter Bezug")
        else:
            fordere(abs(mittel(gruppe, "algii")-a) <= .02, "Zellmittel ALG II")
    quelle = zellen()
    return dict(haushalte=[dict(**asdict(h), nettovermoegen=h.bestand, nach_konsum=h.rest,
                                sonstiges_brutto=h.sonstiges_brutto, abzug_saldo=h.brutto-h.netto,
                                algii_zellwert=quelle[h.typ, h.ab]["ALGII"],
                                kleine_zelle=quelle[h.typ, h.ab]["Erfasst"].startswith("("))
                           for h in daten],
                raenge=[dict(id=h.id, Dezil=d, Teilgewicht=h.gewicht) for d, h in dezile(daten)],
                gruppen=list(gruppen(daten)), abgleich=list(abgleich(daten)),
                vermoegen=list(vermoegensabgleich(daten)),
                varianten=list(szenarien()), preisprobe=list(preisprobe(daten)))


def gegenprobe(tab):
    """Optional mit der Fallstudie aus #93 im selben Checkout."""
    from bevoelkerung.modell import fallstudie
    try:
        from machbarkeit import studie
    except ModuleNotFoundError as e:
        raise SystemExit("Für --mit-studie wird die Fallstudie aus #93 benötigt.") from e
    daten = list(haushalte())
    roh = list(fallstudie(daten))
    fordere(all(x.beguenstigt is None for x in roh), "Unerwartete Warenzuordnung")
    try:
        list(studie.probe(roh, 10000))
    except ValueError as e:
        fordere("Teilkorb" in str(e), "Unerwarteter Abbruch")
    else:
        raise ValueError("Fehlender Teilkorb akzeptiert")
    for teil in (5000, 10000):
        muster = list(fallstudie(daten, teil))
        for weiter in (0, 5000, 10000):
            werte = {z["id"]: z for z in studie.probe(muster, weiter)}
            for t in tab["preisprobe"]:
                if (t["Anteil_bp"], t["Weitergabe_bp"]) != (teil, weiter):
                    continue
                gruppe = [werte[h.kennung] for h in muster if h.dezil == t["Dezil"]
                          and t["Typ"] in ("Alle", h.typ)]
                for a, b in [("ersparnis_cent", "Vorteil_EUR"), ("mehrerloes_cent", "Handel_EUR"),
                             ("ausfall_cent", "Ausfall_EUR")]:
                    gesamt = sum(z[a]*z["gewicht"] for z in gruppe)
                    n = sum(z["gewicht"] for z in gruppe)
                    fordere(n > 0 and round(gesamt/(100*n), 4) == t[b], "Abweichung "+b)
    print("#92 · Fallstudie, fehlende Teilkörbe und Preisgruppen gegengeprüft.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schreiben", action="store_true")
    parser.add_argument("--lokal", action="store_true", help="Offline-Ansicht im Ausgabeordner")
    parser.add_argument("--mit-studie", action="store_true", help="Anschluss an #93 prüfen")
    args = parser.parse_args()
    ordner = ORT / "ergebnisse"
    if args.schreiben:
        ordner.mkdir(exist_ok=True)
    tab = tabellen()
    if args.mit_studie:
        gegenprobe(tab)
    for name, rows in tab.items():
        p = ordner / (name+".csv")
        data = csv_bytes(rows)
        if args.schreiben:
            p.write_bytes(data)
        fordere(p.read_bytes() == data, "Abweichung "+str(p))
    if args.lokal:
        ausgabe = ORT.parents[1] / "output" / "forschung" / "haushalte-92" / "index.html"
        ausgabe.parent.mkdir(exist_ok=True, parents=True)
        html = (ORT / "ansicht.html").read_text(encoding="utf-8")
        for key, daten in [("__PROFILE__", tab["haushalte"]), ("__QUELLE__", lesen("zellen"))]:
            html = html.replace(key, json.dumps(daten).replace("<", "\\u003c"))
        ausgabe.write_text(html, encoding="utf-8")
        print(ausgabe)
    print("#92 · Synthetische EVS-Profile, Zuordnungen und Preisproben geprüft. Ohne Hochrechnung.")


if __name__ == "__main__":
    main()
