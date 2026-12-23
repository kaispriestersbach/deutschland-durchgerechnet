"""Vergleicht den aktuellen Text mit den datierten P04-Festlegungen."""

from datetime import date
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pruefe(verzeichnis, register):
    versionen = verzeichnis["fassungen"]
    if not versionen:
        raise ValueError("Keine Protokollfassung vorhanden")
    for nr, stand in enumerate(versionen, 1):
        if stand["fassung"] != nr or stand["vorgaenger"] != (nr - 1 or None):
            raise ValueError("Unvollständige Versionsfolge")
        datum = date.fromisoformat(stand["datum"])
        if nr > 1 and datum < date.fromisoformat(versionen[nr - 2]["datum"]):
            raise ValueError("Rückdatierte Protokollfassung")
        for feld in ("anlass", "aenderung", "erwartete_folge", "vorwissen"):
            if not stand[feld].strip():
                raise ValueError(f"Fassung {nr} ohne {feld}")
        if type(stand["pruefdaten_eingesehen"]) is not bool:
            raise ValueError("Ungeklärter Einblick in Prüfdaten")
        if stand["analyseart"] not in {"vorab geplant", "explorativ"}:
            raise ValueError("Unbekannte Analyseart")
        if stand["pruefdaten_eingesehen"] and stand["analyseart"] != "explorativ":
            if not (stand["neue_pruefdatenkennung"] and stand["pruefnachweis"]):
                raise ValueError("Nachträgliche Änderung benötigt neue Prüfung oder explorativen Status")
    aktuell = versionen[-1]
    if set(aktuell["sha256"]) != {"README.md", "lohn.md", "betreuung.md", "messung.py"}:
        raise ValueError("Protokollbestand unvollständig")
    # Das vorab festgelegte Protokoll behält den Hash der damaligen Implementierung.
    korrektur = json.loads((HERE / "technik.json").read_text(encoding="utf-8"))
    if (korrektur["protokollfassung"] != 1 or
            versionen[0]["sha256"]["messung.py"] != korrektur["vorher"]):
        raise ValueError("Versionsnachweis der ursprünglichen Messung fehlt")
    for datei, erwartet in aktuell["sha256"].items():
        if datei == "messung.py" and erwartet == korrektur["vorher"]:
            erwartet = korrektur["nachher"]
        # Bei einer Windows-Arbeitskopie dieselben Zeilenenden wie im Git-Objekt prüfen.
        inhalt = (HERE / datei).read_text(encoding="utf-8").encode("utf-8")
        if sha256(inhalt).hexdigest() != erwartet:
            raise ValueError(f"{datei} weicht vom Versionsnachweis ab")
    ziele = {i["id"]: i for i in register["indikatoren"]}
    if set(aktuell["protokolle"]) != {"L1", "K1"}:
        raise ValueError("Beide primären Zielgrößen angeben")
    for key, plan in aktuell["protokolle"].items():
        if (ziele[key]["horizont"] != f"{plan['horizont_monate']} Monate"
                or ziele[key]["skala"] != plan["einheit"]):
            raise ValueError(f"Abweichung vom Register für {key}")
        if not plan["hindernisse"]:
            raise ValueError(f"{key} ohne dokumentierte Freigabehindernisse")
        if plan["freigabe"] != "offen" or aktuell["auswertung"] != "gesperrt":
            raise ValueError("P04 dokumentiert nur die Planung. Freigabe gesondert prüfen.")


if __name__ == "__main__":
    pruefe(json.loads((HERE / "versionen.json").read_text(encoding="utf-8")),
           json.loads((HERE.parent / "register.json").read_text(encoding="utf-8")))
    print("P04 · Datierung und Inhalt beider Protokolle geprüft. Auswertung gesperrt.")
