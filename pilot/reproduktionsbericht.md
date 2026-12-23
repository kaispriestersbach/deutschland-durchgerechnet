# Wiederholung der technischen Fassung C3.2

**Nachtrag 23.12.2026** · [D2.2](d2/bestand.json) mit korrigiertem Lohnimport. Die 114 Pakettests und vier Exporte stimmen. Internes ZIP `f447c9d847abc2d64d65791760e3d12362c26d4853905a9fcb297b6e05523dc5`. Keine externe Prüfung.

20.12.2026 · [Quellstand 7ff7ac7](https://github.com/kaispriestersbach/deutschland-durchgerechnet/commit/7ff7ac7e5c1d18ec93013d765853d545861a33e9) · [D2-Anleitung](d2/README.md) · [Stand des Verständlichkeitstests](d1/README.md) · [externer Auftrag](dp/README.md)

**Ergebnis.** Die öffentlichen Beispiele sind auf dem Testrechner wiederholbar. Der Lauf erfolgte aus einem neuen lokalen Git-Klon ohne übernommene Arbeitsdateien. Er ist keine unabhängige Replikation. Die Übergabe an D-P bleibt bis nach D1 und erneuter Prüfung gesperrt.

## Umfang und Ergebnisse

- Auf macOS ARM64 liefen im fixierten Quellstand 116 Tests für Phase 0 und 121 für die Pilotvorarbeiten mit Python 3.9.6. A4 lief getrennt mit Python 3.12.16, uv 0.13.14 und gesperrtem Abhängigkeitsstand aus dem lokalen Cache. Alle elf A4-Tests bestanden. Die Befehle stehen im [Prüfablauf](README.md) und in der [Anleitung zu A4](a4/README.md).
- B4 lieferte dieselben 24 konstruierten Haushalte. Alle 875 Einträge der CSV wurden einzeln mit dem JSON abgeglichen. Die 86 fehlenden Werte enthielten Grund und Prüfschritt. Die sechs Dateien für A4, den gemeinsamen Abgleich, B4, C1 und Q27 stimmten bytegenau mit den Ausgaben für PR #56 überein. Das C4-Paket stimmte mit PR #57 überein und bestand die Prüfung in einem separaten Verzeichnis.
- [C3](c3/README.md) mit Node 26.3.0, npm 11.16.0, lokalem Chrome und Abhängigkeiten aus dem Lockfile. Der neue Build ergab genau die gespeicherte HTML-Datei. Geprüft wurden alle 20 Einstellungen, Tastatur, Rücksetzen, Überbreite und ausgewählte axe-Regeln bei 320, 390, 768 und 1.280 Pixeln, zwei Druckproben zu je drei Seiten und alle 43 Zeilen mit je 24 Feldern des Musterexports. Bei der PDF-Prüfung zählt der Inhalt, keine Bytegleichheit wechselnder Druckmetadaten.
- Die 17 Belege führen zu acht verschiedenen Zeilenbereichen und vier Studien. Die Zielseiten waren erreichbar, die Dokumenttitel passend. Nach Umstellung auf die Quelltextansicht lag die jeweilige erste Zeile aller acht Bereiche in Chrome im sichtbaren Fenster. Spätere Änderungen externer Angebote sind möglich.
- D2.1 (historisch, vor Korrektur der Jobdaten) ergänzt die Werkzeuge zum Prüfen der fixierten Datei-Auswahl. Das separat erzeugte interne ZIP enthält 142 Einträge. SHA-256 `20b524a57f2cdb9be1bcdfdf3855445c7510d06ffd9e91b96f8a12da67fcec66`. Die 114 Tests im isolierten Paket sind eine Teilmenge. Sie werden bei jedem Neuaufbau wiederholt.

## Befunde und Nachprüfung

| Beobachtung | Änderung | Kontrolle |
|---|---|---|
| Beim Sprung zur Formel ging der Fokus verloren. | Der geöffnete Abschnitt erhält den Fokus. | Tastaturtest mit Eingabetaste in C3.1 und C3.2 bestanden. |
| Der Ausdruck enthielt eine weitere Seite nur mit der Fußzeile. | Umbruch im Druckstil korrigiert. | Vorgabe und geänderte Auswahl jeweils drei Seiten. |
| Ein erreichbarer Markdown-Link öffnete das Dokument am Anfang. | C3.2 verlangt die GitHub-Quelltextansicht mit Zeilenbereich. | Direkter Aufruf aller acht Ziele und Prüfung der URL-Struktur. |
| Im ersten C3.2-Build stand noch C3.1 im Fuß. | Versionsangabe aus den Daten übernehmen. | Automatischer Vergleich im Browser. HTML und Browser-CSV gegenüber C3.1 nur bei Versionsnummer und Zeilenlinks geändert. |

## Welche Daten wurden gesichtet?

Der Test umfasste 210 versionierte Dateien des genannten Stands und zehn lokale Dateien aus dem Lauf. Darunter waren das zusammengeführte Prüfprotokoll, die sechs Modellausgaben, zwei Druckproben und die Browser-CSV. Geprüft wurden die Auswahl der Datendateien, Herkunft und Zweck der synthetischen Profile, die Exportspalten, Textwarnzeichen und PDF-Anhänge. Die drei PNG-Dateien sind Titelgrafiken und wurden separat angesehen. Die Git-Historie, private Arbeitsverzeichnisse und externe Systeme waren nicht Teil des Tests.

Es gab keinen Hinweis auf geschützte Mikrodaten oder personenbezogene Testprotokolle. In Literaturangaben und auf Titelbildern erscheinen öffentliche Autorennamen. Das lokale Werkzeugprotokoll nennt temporäre Verzeichnisse. Es gehört ebenso wenig in das Weitergabepaket wie Browserbilder, unkontrollierte Logs oder die Programmvolltexte. D2 übernimmt nur den festgelegten Bestand. Vor jeder neuen Weitergabe müssen insbesondere neue Datendateien, Freitexte, Bilder und Ergebnisse erneut geprüft werden. Der [Suchtest](ausgabentest.py) erkennt nur bestimmte Muster. Er kann die Herkunft von Daten und eine manuelle Prüfung nicht ersetzen.

Nach dem Browserlauf im Projektstamm mit Poppler im Suchpfad ausführen. Weitere selbst erzeugte Textausgaben und Protokolle können als zusätzliche Dateipfade angefügt werden.

```sh
python3 pilot/ausgabentest.py --git --csv pilot/c3/build/probe.csv pilot/c3/build/vergleich.pdf pilot/c3/build/probe.pdf
```

Die Tests messen weder die Verständlichkeit noch die tatsächliche Wirkung einer politischen Maßnahme. Die vier Abweichungen in [B2](b2/README.md) bleiben erhalten.
