# A4 · Ein Leerlauf für Lohn und Betreuungszeit

[Auftrag #4](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/4) · [Lauf](beispiele/v1/lauf.yaml) · [Ergebnis](beispiele/v1/ergebnis.yaml) · [Tests](tests/test_a4.py)

**Synthetische Vorarbeit, Version 0.1.0.** Was muss der Rechner liefern, wenn sich am Haushalt und an den Regeln überhaupt nichts ändert? Beide Seiten müssen die [Handwerte aus A1](../a1/referenzen.json) einzeln treffen. Würde der Rechner zweimal denselben Fehler machen, wäre die Differenz ebenfalls null.

| Größe | Basis | Reform | Reform minus Basis | Herleitung |
|---|---:|---:|---:|---|
| L1 · Januar 2027, Cent je Ausgangsperson | 135.000 | 135.000 | 0 | Ein Job mit 6.000 bezahlten Minuten zu 1.350 Cent je Stunde. |
| K1 · 6.–12. Juli 2026, Minuten je Ausgangskind | 600 | 600 | 0 | Montag bis Freitag von 8 bis 15 Uhr Bedarf einschließlich Wegen, von 8 bis 13 Uhr nutzbare Betreuung. Täglich fehlen 120 Minuten. |
| S1 · Lebenszufriedenheit | offen | offen | offen | Die Übertragbarkeit wurde nicht nachgewiesen. Der Export enthält einen fehlenden Wert samt Grund, Fundstelle und nächstem Prüfschritt. |

Die Nullen sind exakt unter den festgelegten Annahmen. Verhalten, Netto, Hochrechnung und soziale Wirkungen bleiben gesperrt. [P12](../../forschung/p12/README.md) enthält keinen Startbeschluss und kein unabhängiges Votum. Die [historische Demo](../../demo.html) arbeitet weiterhin separat.

## Lokal nachrechnen

In einer frischen Arbeitskopie mit unveränderten Dateibytes und LF-Zeilenenden aus dem Projektstamm starten. Die eigene Umgebung verwendet Python 3.12.16 und [uv.lock](uv.lock), getestet mit uv 0.13.14. Der erste Schritt im Unterverzeichnis lädt bei Bedarf Python und die festgelegten Pakete herunter.

```sh
cd pilot/a4
uv sync --locked
uv run --offline --locked python -m unittest discover -s tests -v
uv run --offline --locked python -m dd_a4 beispiele/v1/lauf.yaml
```

Der letzte Befehl schreibt ein JSON-Dokument einschließlich Prüfnachweis auf die Standardausgabe. Um den vollständigen Lauf zu speichern, ergänze `--ausgabe ergebnis.json`. Vorhandene Dateien bleiben unverändert. Eingabefehler führen zu einem Fehlerstatus. Lege eigene Ergebnisse außerhalb der versionierten Dateien ab.

Die Bibliothek lässt sich im selben Verzeichnis mit `uv run --offline --locked python` aufrufen.

```python
from dd_a4 import laden, rechnen, exportieren

lauf = laden("beispiele/v1/lauf.yaml")
ergebnis = rechnen(lauf)
print(ergebnis.L1.differenz, ergebnis.K1.differenz)
json_text = exportieren(ergebnis)
```

Der [gemeinsame Vergleich mit B1](../abgleich.py) führt die Rechnung auch über die getrennt implementierten Lohn- und Zeitfunktionen aus. Der Leerlauf selbst benötigt B1 nicht.

## Was der Rechner akzeptiert

| Objekt | YAML | JSON Schema, Fassung 1 |
|---|---|---|
| Maßnahme mit Fundstelle und Geltung | [Bestand](beispiele/v1/massnahme.yaml) | [Massnahme](schemas/v1/massnahme.json) |
| Lauf mit gemeinsamem Haushalt und zwei Armen | [Eingabe](beispiele/v1/lauf.yaml) | [Lauf](schemas/v1/lauf.json) |
| Lohn, Zeit, offene Wirkung und Nachweis | [Ausgabe](beispiele/v1/ergebnis.yaml) | [Ergebnis](schemas/v1/ergebnis.json) |
| Parameter, Quellenstand und Prüfgrenzen | [Nachweis](beispiele/v1/nachweis.yaml) | [Nachweis](schemas/v1/nachweis.json) |
| Unbelegte Wirkung ohne Zahlenwert | [Offener Wert](beispiele/v1/fehlender_wert.yaml) | [FehlenderWert](schemas/v1/fehlender_wert.json) |

- **Eingangsgrenze.** Der öffentliche Rechner liest ausschließlich den mitgelieferten Leerlauf. Er besitzt keinen Importweg für Forschungsdaten. Solche Daten, Kennungen und Verknüpfungen bleiben in der genehmigten Umgebung. YAML-Anker, Aliase, Tags, Zusammenführungen, Mehrfachdokumente, doppelte Schlüssel und mehrdeutige Skalare sind gesperrt. Datum und Versionskennung stehen in Anführungszeichen.
- **Prüfungen.** JSON Schema prüft die Struktur. Die [Pydantic-Modelle](dd_a4/modelle.py) prüfen zusätzlich die Zuordnung von Job, Person und Haushalt, exakte Centbeträge, sieben vollständige Tageslisten in Minuten und identische Arme. Für Zeitintervalle zählt der Anfang, das Ende ist ausgeschlossen. Eine leere Liste bestätigt, dass kein Fenster vorliegt. Eine fehlende Meldung sperrt diesen Leerlauf.
- **Mehrere Haushalte.** [pruefe_schluessel](dd_a4/schluessel.py) kann unabhängig vom festen Testfall beliebige synthetische Textkennungen prüfen. Übergeben werden eine Liste von Haushaltskennungen, Personen mit `id` und `haushalt` sowie Jobs mit `id` und `person`. Kennungen sind je Tabelle eindeutig. Mehrere Jobs je Person sind zulässig. Eine bestandene Schlüsselprüfung erweitert den zugelassenen Leerlauf nicht.

## Herkunft und Wiederholung

Der [P09-Vertrag](../../forschung/p09/vertrag.json) liefert je Größe das verantwortliche Modul, die Einheit und den Übergabezeitpunkt. Für das Paar A4-LEER-01 gelten Informationsschluss 22.02.2025, Modellstart 01.01.2026 und Preisjahr 2025 mit konstantem Index 100. Die Modellfamilie hat ein anderes Zeitfenster als die 20 Kinder im Ausbauort in P09. Hier gelten [A1](../a1/plan.json) und der Ausgangsfall mit einem Kind. Beide Arme teilen Stichtag, externen Pfad und Haushalt. L1 gehört zur erwachsenen Person, K1 zum Kind. Ein Losverfahren findet nicht statt, der Zufallsstart bleibt leer.

Der [Rechenkern](dd_a4/kern.py) prüft die festgehaltenen SHA-256-Werte der Eingabe, der A1-Handwerte und des Prüfstands P09, P10 und P12. Die Dateiwerte beziehen sich auf Originalbytes. Die separate Laufkennung ist SHA-256 über das vollständig validierte JSON in UTF-8 mit sortierten Schlüsseln ohne zusätzliche Leerzeichen. Der Nachweis enthält außerdem Versionen der Laufzeitpakete und die Prüfsummen von Python-Quellen, Projektdatei und Paketbindung. Für eine andere Codefassung kann der Nachweis daher abweichen.

Der Export wiederholt die Rechnung und vergleicht den vollständigen Nachweis, einschließlich Änderungen an verschachtelten Listen. Ein veraltetes Ergebnis oder eine geänderte Quelle stoppt die Ausgabe. Die Prüfsummen dienen dem Versionsvergleich. Für eine neue Fassung erst Quellen und Handwerte unabhängig klären, Änderungen versionieren und anschließend mit `uv run --locked python beispiele_erzeugen.py` die abgeleiteten Beispiele und Schemata neu erstellen. Die Tests vergleichen sie mit den eingecheckten Fassungen.
