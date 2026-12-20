"""Wiederverwendbare Fremdschlüsselprüfung für synthetische Haushalte."""


def _kennung(wert, art):
    if type(wert) is not str or not wert or wert != wert.strip() or not wert.isprintable():
        raise ValueError(f"{art} braucht einen nichtleeren Textschlüssel")
    return wert


def _index(werte, art):
    index = set()
    for wert in werte:
        if _kennung(wert, art) in index:
            raise ValueError(f"Doppelter Schlüssel für {art}")
        index.add(wert)
    return index


def pruefe_schluessel(haushalte: list[str], personen: list[dict], jobs: list[dict]) -> None:
    """IDs pro Tabelle eindeutig. Beziehungen Person→Haushalt und Job→Person vollständig."""
    if not all(isinstance(tabelle, list) for tabelle in (haushalte, personen, jobs)):
        raise ValueError("Für jede Tabelle eine Liste angeben")
    if any(not isinstance(zeile, dict) for tabelle in (personen, jobs) for zeile in tabelle):
        raise ValueError("Personen und Jobs erfordern Datensätze")
    h = _index(haushalte, "Haushalt")
    p = _index((person.get("id") for person in personen), "Person")
    _index((job.get("id") for job in jobs), "Job")
    for person in personen:
        if _kennung(person.get("haushalt"), "Person → Haushalt") not in h:
            raise ValueError("Person verweist auf unbekannten Haushalt")
    for job in jobs:
        if _kennung(job.get("person"), "Job → Person") not in p:
            raise ValueError("Job verweist auf unbekannte Person")
