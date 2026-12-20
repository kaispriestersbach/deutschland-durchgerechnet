"""Gemeinsame JSON-Lesehilfe für die Offline-Tests."""
import json
from pathlib import Path


def lade(pfad):
    return json.loads((Path(__file__).resolve().parent / pfad).read_text(encoding="utf-8"))
