# Sieben Programme nach Thema und Quelle prüfen

[Ansicht herunterladen](programme.html) · [Daten und Grenzen](../f4/README.md) · [Ursprüngliche Fundstellen](../a2/README.md) · [Unabhängige Prüfung](../f5/README.md)

Die HTML-Datei lokal öffnen. Sie funktioniert ohne Server und ohne externe Skripte. Die Oberfläche bleibt aus der Projektwebsite ausgeschlossen. Wer einen Beleg öffnet, ruft die PDF-Datei des Herausgebers in einem neuen Tab auf. Die Webfassung eines Programms kann sich später ändern. Zum Abgleich mit den archivierten Dateien dienen die [Prüfsummen im Register](../a2/register.json).

## Einen Unterschied nachvollziehen

1. **Arbeit** auswählen. Die Ansicht zeigt die sieben Programme in derselben Reihenfolge mit demselben Bezugswert. In der SPD-Langfassung werden ein Stundenbetrag und eine Orientierung für die Kommission genannt. Die Passage der Union benennt das Verfahren. Ein Betrag für diese Passage bleibt offen.
2. **Details öffnen**. Prüfe, was die Umsetzung voraussetzt, wann die Regel greifen könnte und welche Finanzierung belegt ist. Die Texte fassen die Passagen in eigenen Worten zusammen. Die Einigungsvarianten sind hypothetisch. Die Zahl der teilweise bestimmbaren Felder misst weder die Qualität des Programms noch seine Umsetzbarkeit.
3. **Auswahl drucken**. Die Druckfassung öffnet die Details aller ausgewählten Felder und lässt das eigene Rechenbeispiel weg. Nach dem Druck stellt der Browser den vorherigen Zustand wieder her. Ohne JavaScript bleiben die 21 Abschnitte lesbar. Dann müssen Details vor dem Drucken manuell geöffnet werden.

Der Wissensschluss für den Wahlvergleich ist der 22.02.2025. Die früheste Verfügbarkeit der genauen PDF-Fassungen ist ungeklärt. Die nachgelagerte Quellenprüfung ersetzt keine unabhängige Doppelkodierung. Den Stand der Befunde und fehlenden Voten zeigt [C2](../c2/README.md).

## Neu erzeugen und prüfen

Im Projektstamm mit Python 3.9 oder neuer ausführen. Die Erzeugung prüft die Eingaben gegen F4 und akzeptiert keine nachträglich eingesetzten Wirkungszahlen.

```sh
python3 pilot/programmvergleich/bauen.py
python3 -m unittest pilot.test_programmvergleich
git diff --exit-code -- pilot/programmvergleich/programme.html
```

Für die [Browserprüfung](browser.cjs) zunächst den [C3-Build](../c3/README.md) samt npm-Abhängigkeiten installieren. Dann vom Projektstamm `node pilot/programmvergleich/browser.cjs` ausführen. Geprüft werden 21 Filterkombinationen, 49 PDF-Verweise gegen A2, Tastaturwechsel, Rücksetzen, Auf- und Zuklappen sowie ausgewählte axe-Regeln bei 320, 390, 768 und 1.280 Pixeln Breite. Die PDF-Proben liegen anschließend in `pilot/c3/build/`. Sie umfassen in der geprüften Chrome-Fassung drei Seiten für ein Programm und 21 Seiten für die Gesamtansicht. Die automatischen Prüfungen ersetzen keinen Nutzertest.
