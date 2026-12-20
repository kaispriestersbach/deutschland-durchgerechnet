# Arbeitsunterlagen zu Phase 0

[Zwölf Aufträge und Abnahmekriterien](../konzept/Phase-0.md) · [Entwicklungsplan](../konzept/Entwicklungsplan.md) · [Register](register.json) · [Literatur](../konzept/quellen.json)

Stand 0.2 ist ein Ausgangsentwurf. Die Pfeile sind zu prüfende Hypothesen. Die Quellenkennungen beziehen sich auf die Reihenfolge im Literaturverzeichnis, beginnend mit Q01. Eine Quelle kann die Messung beschreiben oder die Suche anstoßen, ohne die Wirkung zu belegen. Kein Parameter ist zur Simulation freigegeben.

## Mindestlohn

```mermaid
flowchart LR
  A[Lohnregel] --> L2[Bezahlte Zeit L2]
  A --> L3[Arbeitsdruck L3]
  A --> L4[Erwerbsstatus L4]
  A --> R[Stundenlohn]
  R --> L1[Brutto L1]
  L2 --> L1
  L4 --> L1
  L1 --> S2[Budget S2]
  S2 --> S1[Zufriedenheit S1]
  L3 --> S3[Belastung S3]
  B[Branchentrend vor der Reform] -.-> L2
  B -.-> L3
```

Der Bruttobetrag eines vollständig erfassten Jobs lässt sich rechnen. Die künftige Stundenzahl ist dafür eine Eingabe. Erst ein eigener Wirkungsnachweis erlaubt dem Modell, die Stunden als Reaktion auf die Regel zu verändern. Die Gruppe für L1 wird vor der Reform definiert. Bei fehlendem Folgestatus weder null einsetzen noch stillschweigend nur Erwerbstätige vergleichen.

## Betreuung

```mermaid
flowchart LR
  A[Kitaangebot] --> K1[Zeitlücke K1]
  K4[Schließungen K4] --> K1
  K1 --> K2[Informelle Hilfe K2]
  K1 --> L2[Bezahlte Zeit L2]
  A --> K3[Entwicklung des Kindes K3]
  A --> S1[Zufriedenheit der Eltern S1]
  B[Personal vor Ausbau] -.-> K4
  B -.-> A
```

Für den Gesamteffekt auf S1 dürfen Teilpfade über Arbeitszeit und Einkommen keine zweite Buchung erzeugen. Das Diagramm zeigt eine Auswahl. Die gestrichelten Pfeile markieren mögliche Störgrößen. Für die spätere Schätzung jeden Pfad datieren, die Analyseebene festlegen und konkurrierende Erklärungen dokumentieren.

## Welche Unterlagen das Team anlegt

Die folgenden Vorlagen pro Vorgang kopieren. Noch nicht geprüfte Felder ausdrücklich als offen markieren. Vor dem Zugriff auf Prüfergebnisse die Fassung mit Commit und Datum fixieren. Ein nachträglich verändertes Ziel bekommt eine neue Fassung.

| Dokument | Pflichtangaben |
|---|---|
| Suche | Frage, Datenbank, Abfrage im Wortlaut, Datum, Filter, Treffer, Duplikate, geprüfte Volltexte, Ausschlussgründe, Prüfer und Dissens |
| Datenblatt | Kennung, Variablenname, Welle, Veröffentlichung, Rechte, Population, Gewicht, Einheit, Messfehler, Ausfallcode, Kosten, Ansprechpartner, Ausgabeprüfung und Alternative |
| Evidenzkarte | Eingriff, Zielgröße, Vergleichsgruppe, Zeitfenster, Design, Effektschätzer und Unsicherheit, Plausibilitätsprüfungen, Fallzahl, Überschneidungen, Finanzierung, Übertragbarkeit, abweichendes Votum |
| Wirkungsweg | Quelle, Ziel, Mechanismus, zeitliche Reihenfolge, Alternativerklärung, Gesamteffekt oder Teilpfad, Test und verantwortliches Modul |
| Entscheidung | Lauf und Version, Beleg, erlaubter Kontext, offene Einwände, zuständige und unabhängige Person, Ausschluss, Datum, Wiederholungsprüfung |

## Entwurf der Prüfmatrix

| Test | Referenz | Grenze | Wenn der Test scheitert |
|---|---|---|---|
| Lohnrechnung L1 bei festen Stunden | 100 h × 13,50 € gegen 90 h × 15 € | Differenz exakt 0 Cent | Regel sperren |
| Zeitfenster K1 | Bedarf 8–15 Uhr, Angebot 7–14 Uhr an fünf Tagen | 300 fehlende Minuten | Zeitrechnung sperren |
| Kapazität | 20 Zusagen, 12 besetzbar, 4 Verluste im Nachbarort | Höchstens 8 zusätzliche Plätze im Verbund | Bilanz und räumliche Abgrenzung prüfen |
| Historischer Wahlvergleich | Informationsschluss 22.02.2025 | Keine spätere Quelle als damalige Eingabe | Lauf zurückweisen und Wissensstand korrigieren |
| Prognose von L1 | Unbenutzte Periode gegen einfache Fortschreibung | Vorab Mindestverbesserung in Euro und zulässige Gruppenfehler anhand Messpräzision bestimmen | Keine Freigabe mit offener Grenze |
| Übertragung von S1 | Zielpopulation gegen Studiengruppe | Vergleichbares Instrument, Eingriff und ausreichende Überlappung belegt | Nur historischen Befund ausweisen |

Die ersten drei Zeilen sind konstruierte Rechenproben. Sie prüfen keine realen Verhaltensänderungen. Die späteren Zeilen verlangen neue Nachweise. Eine bestandene Strukturprüfung mit `python3 forschung/pruefen.py` ersetzt diese Arbeit nicht.
