# Lohn und Kita im Vergleich

[Auftrag #11](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/11) · [Einzeldatei](vergleich.html) · [Daten](daten.json) · [Rechenwege](daten.py) · [Szenarien](../c4/README.md)

**Lokal öffnen.** Die Datei `pilot/c3/vergleich.html` aus der Arbeitskopie im Browser öffnen. Auf GitHub die Datei zunächst herunterladen. Sie enthält die Daten, das Skript und alle Stile. Die Berechnung braucht keine Verbindung. Nur beim Öffnen einer Quelle wird die verlinkte Seite aufgerufen. Die Prüfversion ist von der Projektwebsite ausgenommen.

## Was die beiden Pakete vergleichen

Eine alleinerziehende Mutter verdient im Modell 13,50 € je Stunde bei monatlich 100 Stunden. Der Bedarf des Kindes schließt die Wegezeit ein. Eine Verwandte überbrückt die Lücke. Die vorgegebene Basis und die [Handrechnungen](../a1/README.md) bleiben unverändert. Wissensschluss ist der 22.02.2025. Die Lohnprobe betrifft Januar 2027, die Zeitprobe die Woche ab 06.07.2026.

- **Kita A** bietet 7–14 Uhr an. Bei fünf Öffnungstagen passen 30 der 35 Stunden. Ohne den Mittwoch sind es 24. Das ist eine Stunde weniger als in der Basis. Dann würde die Verwandte unter der Modellannahme eine zusätzliche Stunde helfen.
- **Kita B** bietet 8–15 Uhr an. An fünf Tagen deckt das den Bedarf genau. Ohne den Mittwoch bleiben sieben Stunden offen.
- **Geld und Zeit** bleiben getrennt. Beide Pakete setzen 15 € je Stunde an. Wer 90 Stunden wählt, erhält denselben Bruttobetrag wie in der Basis. Die Zahl der Arbeitsstunden folgt aus der Auswahl. Die Zeit der Verwandten ist kein zweiter Freizeitgewinn der Mutter.

Für jedes Paket wählt der Browser aus zehn vorberechneten Varianten. Die Steuerelemente kennzeichnen eigene Änderungen. Eine Warnung macht unterschiedliche Bedingungen kenntlich. Zurücksetzen stellt beide Vorgaben wieder her. In der Tabelle führt der Link der jeweiligen Kennzahl zur Formel, der gewählten Maßnahme und ihrem Beleg. Netto, Arbeitsdruck, freie Zeit, Befinden der Mutter und Kindeswohl bleiben mit Begründung und nächstem Prüfschritt offen. Die [Studien](../b3/README.md) sind getrennt als Beobachtungen oder Schätzungen eingeordnet. Keine der Varianten wird einer Partei zugeschrieben.

**Export.** Die UTF-8-CSV verwendet Semikolon als Trennzeichen und Dezimalkomma. Jede Zeile enthält Haushaltskontext, Informationsstand, Messzeiten und Grenzen. Fehlende Zahlen bleiben leer und erhalten den Status »offen«. Null ist eine Zahl. Die Druckansicht zeigt die ausgewählten Werte und klappt alle Belege auf. Das Drucken verändert die vorherige Auswahl nicht.

## Prüfen und bauen

Im Projektstamm mit Python ab 3.9 prüfen. Nur bei einer absichtlichen Neuberechnung `--schreiben` verwenden. Die Tests vergleichen alle 20 Varianten auch mit den getrennten Soll- und Istwerten aus C4.

```sh
python3 pilot/c3/pruefen.py
python3 -m unittest discover -s pilot -p 'test_c3*.py'
```

Der folgende Schritt baut die Einzeldatei neu. Getestet mit Node 26, npm 11 und lokal installiertem Chrome. Die Paketversionen stehen in [package-lock.json](package-lock.json). Bei leerem Cache benötigt die Installation Netzwerkzugriff. Die Browserprüfung selbst läuft offline.

```sh
cd pilot/c3
npm ci --ignore-scripts --no-audit --no-fund
npm test
git diff --exit-code -- vergleich.html
```

[Browserprüfung](browser.cjs) mit Playwright und axe bei 320, 390, 768 und 1.280 Pixeln Breite. Geprüft werden Datenstand und Tabellenwerte, Tastaturfokus zur Formel, Variantenwechsel, Rücksetzen, CSV, Quelldestinationen und die Wiederherstellung der geöffneten Abschnitte nach Druck. Die Testdateien liegen lokal unter `build/`. Die Druckproben enthalten die Vorgabe sowie die Kombination A mit Schließtag und B mit 85 Arbeitsstunden. Die automatische Prüfung ausgewählter WCAG-Regeln deckt nur einen Teil der Barrierefreiheit ab. Die [Verständlichkeitstests](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/13) mit Menschen stehen aus.
