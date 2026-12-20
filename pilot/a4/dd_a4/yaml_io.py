"""Enger YAML-Teilumfang. Keine implizite Umdeutung von Datums- oder Zahlenformaten."""

import re
from pathlib import Path

import yaml


def lesen(pfad: Path):
    with pfad.open("rb") as quelle:
        daten = quelle.read(65537)
    if len(daten) > 65536:
        raise ValueError("YAML größer als 64 KiB")
    try:
        tiefe = 0
        for event in yaml.parse(daten, Loader=yaml.SafeLoader):
            if getattr(event, "anchor", None) or getattr(event, "tag", None):
                raise ValueError("YAML-Anker, Aliase und Tags sind gesperrt")
            if isinstance(event, yaml.events.CollectionStartEvent):
                tiefe += 1
            if isinstance(event, yaml.events.CollectionEndEvent):
                tiefe -= 1
            if tiefe > 20:
                raise ValueError("Zu viele YAML-Ebenen")
        wurzel = yaml.compose(daten, Loader=yaml.SafeLoader)
    except yaml.YAMLError:
        raise ValueError("Ungültiges YAML oder mehrere Dokumente") from None
    if not isinstance(wurzel, yaml.MappingNode):
        raise ValueError("YAML-Objekt erforderlich")
    return _wert(wurzel)


def _wert(node):
    if isinstance(node, yaml.MappingNode):
        daten = {}
        for key, value in node.value:
            if key.tag != "tag:yaml.org,2002:str":
                raise ValueError("Textschlüssel erforderlich, keine Zusammenführung")
            if key.value in daten:
                raise ValueError(f"Doppelter YAML-Schlüssel in Zeile {key.start_mark.line + 1}")
            daten[key.value] = _wert(value)
        return daten
    if isinstance(node, yaml.SequenceNode):
        return [_wert(kind) for kind in node.value]
    if node.tag == "tag:yaml.org,2002:str":
        return node.value
    if node.tag == "tag:yaml.org,2002:int" and re.fullmatch(r"-?(0|[1-9][0-9]*)", node.value):
        return int(node.value)
    if node.value in ("true", "false", "null"):
        return {"true": True, "false": False, "null": None}[node.value]
    raise ValueError(f"Unzulässiger YAML-Wert in Zeile {node.start_mark.line + 1}")
