"""Reproduzierbare Ausgabe des geprüften, künstlichen Vertragspaars."""
from datetime import date
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parent))

from p04.messung import zielmontag
from p09.modell import MESSUNG, lauf, marktprobe, vergleich
from p09.pruefen import pruefe_vertrag


def ausgabe():
    raw = (HERE / "vertrag.json").read_bytes()
    v = json.loads(raw)
    pruefe_vertrag(v)
    start = date.fromisoformat(v["start"])
    output = {key: v[key] for key in ("paar", "fassung", "status", "preisjahr",
                                      "informationsschluss", "quelle", "geltungsbereich")}
    output.update(vertrag_sha256=sha256(raw).hexdigest(),
                  start=v["start"], zielwoche_ab=zielmontag(start).isoformat(),
                  losstart=v["gemeinsam"]["losstart"], aussenpfad=v["gemeinsam"]["aussenpfad"],
                  freigabe=False, varianten={}, marktproben=[])
    for mode in v["varianten"]:
        delta = vergleich(v, mode)
        if all(value is None for value in delta.values()):
            output["varianten"][mode] = {"status": "gesperrt", "differenz": delta}
            continue
        base, reform = (lauf(v, arm, mode) for arm in ("basis", "reform"))
        results = {}
        for key, t in MESSUNG.items():
            modul, unit, lag = v["schnittstellen"][key]
            results[key] = {"modul": modul, "einheit": unit, "zeit": lag, "monatsabstand": t,
                            "basis": base[t][key], "reform": reform[t][key],
                            "differenz": delta[key]}
        output["varianten"][mode] = {"status": v["status"], "ergebnisse": results,
                                     "zuteilung_reform_monat_6": reform[6]["zuteilung"]}
    for reserve in v["marktprobe"]["reserven"]:
        for hypothesis in ("statisch", "nachfrage", "gleichgewicht"):
            probe = marktprobe(v, hypothesis, reserve)
            values = {k: {"wert": value, "einheit": v["schnittstellen"][k][1]}
                      for k, value in probe.items() if k not in MESSUNG}
            output["marktproben"].append({"reserve": reserve, "annahme": hypothesis,
                                          "status": v["marktprobe"]["status"], "werte": values})
    return output


def bruch(value):
    if isinstance(value, Fraction):
        return value.numerator if value.denominator == 1 else {
            "zaehler": value.numerator, "nenner": value.denominator}
    raise TypeError(type(value).__name__)


if __name__ == "__main__":
    print(json.dumps(ausgabe(), default=bruch, indent=2, ensure_ascii=False))
