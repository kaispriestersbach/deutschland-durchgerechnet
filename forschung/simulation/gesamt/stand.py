"""Den versionierten Forschungsstand offline prüfen, ohne die Simulation zu starten."""
import hashlib
from pathlib import Path

ORT = Path(__file__).resolve().parent
WURZEL = ORT.parents[2]


def pruefen():
    pfade = set()
    for zeile in (ORT/"Stand.sha256").read_text(encoding="utf-8").splitlines():
        wert, name = zeile.split("  ", 1)
        datei = WURZEL/name
        if not datei.resolve().is_relative_to(WURZEL) or name in pfade:
            raise ValueError(name)
        if hashlib.sha256(datei.read_bytes()).hexdigest() != wert:
            raise ValueError("Abweichende Fassung "+name)
        pfade.add(name)
    if not {"forschung/simulation/gesamt/ergebnisse/jahre.csv", "forschung/simulation/gesamt/README.md",
            "pilot/pruefungen/lohnmodell/abschluss/Stand.sha256"} <= pfade:
        raise ValueError("Unvollständige Prüfliste")
    print(len(pfade), "Dateien unverändert")


if __name__ == "__main__":
    pruefen()
