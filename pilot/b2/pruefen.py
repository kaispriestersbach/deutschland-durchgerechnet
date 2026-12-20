"""B2 · Regeltests offline prüfen oder mit GETTSIM 1.4.0 wiederholen."""
import argparse
from decimal import Decimal as D
import json
from pathlib import Path

if __package__:
    from .adapter import gettsim_lauf
    from .soll import GRUPPEN, cent, soll
else:
    from adapter import gettsim_lauf
    from soll import GRUPPEN, cent, soll

DATEI = Path(__file__).with_name("freigabeliste.json")
KOPF = {
    "fassung": "B2.1",
    "erstellt": "2026-12-20",
    "modell": "gettsim 1.4.0 / ttsim-backend 1.4.0 / numpy",
    "unabhaengige_fachpruefung": False,
    "pilotfreigabe": False,
    "nettofreigabe": False,
    "euromod_lauf": False,
}
EINHEIT = {"Mini": "ja/nein", "Midi": "ja/nein", "ESt": "EUR/Jahr"}
EINGABE = {"ESt": "zvE EUR/Jahr", "KG": "Ansprüche", "PV": "Kinder unter 25",
           "WG": "Y EUR/Monat"}


def lade():
    return json.loads(DATEI.read_text(encoding="utf-8"))


def auswerten(referenz, roh, beitrag):
    if type(referenz) is bool:
        if type(roh) is not bool:
            raise ValueError("Für die Einstufung ist ein Wahrheitswert erforderlich")
        return {"soll": referenz, "ist": roh, "abweichung": roh != referenz,
                "entscheidung": "Abweichung" if roh != referenz else "Punkt bestätigt"}
    if type(roh) not in (int, float) or not D(str(roh)).is_finite():
        raise ValueError("Kein endlicher Modellwert")
    # Nur numerisches Rauschen unterhalb der neunten Nachkommastelle abfangen.
    ist = D(str(roh)).quantize(D("0.000000001"))
    vergleichswert = cent(ist) if beitrag else ist
    differenz = vergleichswert - referenz
    status = "Nur nach Cent-Rundung" if ist != vergleichswert else "Punkt bestätigt"
    return {"soll": format(referenz, ".2f"), "ist": roh,
            "vergleichswert": format(vergleichswert, ".2f"),
            "abweichung": format(differenz, ".2f") if differenz == cent(differenz) else str(differenz),
            "entscheidung": "Abweichung" if differenz else status}


def vergleich(lauf):
    """Übergebe nur Regel, Rechtsdatum und Eingaben. Die Sollrechnung bleibt getrennt."""
    gruppen = []
    for regel, datum, wissen, grenze, eingaben in GRUPPEN:
        werte = eingaben.split()
        ergebnisse = list(lauf(regel, datum, werte.copy()))
        if len(werte) != len(ergebnisse):
            raise ValueError(f"{regel} · falsche Zahl von Ergebnissen")
        faelle = []
        for x, roh in zip(werte, ergebnisse):
            referenz = soll(regel, datum, wissen, x)
            faelle.append({"eingabe": x, **auswerten(referenz, roh, regel in {"RV", "AV", "KV", "PV"})})
        status = {f["entscheidung"] for f in faelle}
        entscheidung = ("Gesperrt wegen Abweichung" if "Abweichung" in status else
                        "Nur Test mit Cent-Rundung" if "Nur nach Cent-Rundung" in status else
                        "Nur Testpunkte bestätigt")
        gruppen.append({"regel": regel, "rechtsdatum": datum, "wissensgrenze": wissen,
                        "grenze": grenze, "eingabeeinheit": EINGABE.get(regel, "Brutto EUR/Monat"),
                        "ausgabeeinheit": EINHEIT.get(regel, "EUR/Monat"),
                        "entscheidung": entscheidung, "nettofreigabe": False, "faelle": faelle})
    return gruppen


def pruefe(daten):
    """Prüft die archivierten Ist-Werte gegen die unabhängige Dezimalrechnung."""
    gruppen = daten["gruppen"]
    if len(gruppen) != len(GRUPPEN):
        raise ValueError("Prüfgruppen unvollständig")
    quelle = iter(gruppen)

    def archiv(regel, datum, werte):
        return [f["ist"] for f in next(quelle)["faelle"]]

    erwartet = dict(KOPF, gruppen=vergleich(archiv))
    if json.dumps(daten, sort_keys=True) != json.dumps(erwartet, sort_keys=True):
        raise ValueError("Freigabeliste, Reihenfolge, Sollwert oder Entscheidung verändert")
    return gruppen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="GETTSIM neu berechnen und abgleichen")
    parser.add_argument("--ausgabe", action="store_true", help="Neuen Lauf als JSON auf stdout")
    args = parser.parse_args()
    if args.ausgabe:
        print(json.dumps(dict(KOPF, gruppen=vergleich(gettsim_lauf)), ensure_ascii=False,
                         allow_nan=False, indent=2))
        return
    gruppen = pruefe(lade())
    if args.live:
        neu = vergleich(gettsim_lauf)
        for alt, jetzt in zip(gruppen, neu):
            if jetzt != alt:
                raise ValueError(f"Modelllauf verändert · {jetzt['regel']} · {jetzt['grenze']}")
    faelle = [f for g in gruppen for f in g["faelle"]]
    fehler = sum(f["entscheidung"] == "Abweichung" for f in faelle)
    nach = sum(f["entscheidung"] == "Nur nach Cent-Rundung" for f in faelle)
    quelle = "GETTSIM reproduziert" if args.live else "Archiv geprüft"
    print(f"{quelle} · {len(faelle)} Fälle · {fehler} Abweichungen · "
          f"{nach} nur nach Cent-Rundung bestätigt · keine Nettofreigabe.")


if __name__ == "__main__":
    main()
