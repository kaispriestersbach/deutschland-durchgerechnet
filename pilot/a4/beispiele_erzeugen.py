"""A4 · Nur die abgeleiteten Beispiele und JSON-Schemata auffrischen."""

import json

import yaml

from dd_a4 import Ergebnis, FehlenderWert, Lauf, Massnahme, Nachweis, laden, rechnen
from dd_a4.kern import PROJEKT

MODELLE = {"massnahme": Massnahme, "lauf": Lauf, "ergebnis": Ergebnis,
           "nachweis": Nachweis, "fehlender_wert": FehlenderWert}


def schema(name):
    return {"$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": f"urn:dd:a4:v1:{name}", **MODELLE[name].model_json_schema()}


def main():
    ergebnis = rechnen(laden())
    for name in MODELLE:
        inhalt = json.dumps(schema(name), ensure_ascii=False, indent=2) + "\n"
        (PROJEKT / f"schemas/v1/{name}.json").write_text(inhalt, encoding="utf-8")
    for name, obj in (("ergebnis", ergebnis), ("nachweis", ergebnis.nachweis),
                      ("fehlender_wert", ergebnis.fehlend)):
        inhalt = yaml.safe_dump(obj.model_dump(mode="json"), allow_unicode=True, sort_keys=False)
        (PROJEKT / f"beispiele/v1/{name}.yaml").write_text(inhalt, encoding="utf-8")


if __name__ == "__main__":
    main()
