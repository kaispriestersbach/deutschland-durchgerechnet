# P05 · Nachsuche zu den beiden Berichten ohne DOI-Link

[Verfahren](berichte.py) · [Prüfungen](../test_berichte.py) · [Vorheriger Suchlauf](README.md) · [Auswahlregeln](suchplan.md)

Diese explorative Ergänzung nach Kenntnis der Suchlücken hält alle 468 + 580 bisherigen Zeilen unverändert. **92 weitere Zeilen** ergeben 1.140 zu sichtende Fundstellen je Person vor der Zusammenführung. Das ist eine Zahl von Verweisen. Die Zahl unabhängiger Studien ist offen. Keine Stimme abgegeben, keine Daten ins Modell übernommen.

- [Q38, PDF-Seiten 38–41](https://www.dji.de/fileadmin/user_upload/dasdji/publikationen/Broschueren_2026/DJI_Preprint_1-2026_Qualitaetskrise.pdf#page=38) liefert 23, 25, 22 und 16 Einträge. Die Kennung enthält PDF-Seite und laufende Position auf der Seite. Das Programm übernimmt den vorigen Namen bei Wiederholungsstrichen. Titel, Umbrüche und DOI am Original prüfen. Vier DOI treffen auf Z-0186, Z-0104, Z-0062 und Z-0106. Bei 38-16 und 39-01 bezeichnen die Literaturangaben trotz gleicher DOI einen Beitrag und den Sammelband.
- [N06, PDF-Seite 10](https://www.dji.de/fileadmin/user_upload/KiBS/Publikationen2025/kindertagesbetreuung-kompakt-2025.pdf#page=10) hat kein aufgefundenes geschlossenes Verzeichnis. Nach Durchsicht der 15 nummerierten Fußnoten werden sechs Literaturhinweise über die Anmerkungen 6, 7, 11, 12 und 14 mit Kurzbezeichnungen erschlossen. Anmerkung 12 führt zur Vorfassung und zum Korrekturbericht. Anmerkung 14 mit Q38 38-02 vergleichen. Die Datenquellen Destatis 22541, 22543, 12411 und KiBS aus den Anmerkungen 2–4 separat prüfen. Bei der Bevölkerungsfortschreibung ist die Zensusbasis zu protokollieren. Der Programmhinweis in Anmerkung 15 ist kein zusätzlicher Literaturtitel. Quellenzeilen von Abbildungen auf weitere Datenfassungen prüfen.
- [N06, Anmerkungen 12–13](https://www.dji.de/fileadmin/user_upload/KiBS/Publikationen2025/kindertagesbetreuung-kompakt-2025.pdf#page=52) und [DJI-Erratum, S. 33, Tabellen A1 und A2](https://www.dji.de/fileadmin/user_upload/KiBS/Publikationen2025/Kinderbetreuungsreport_2025_Studie8_Methoden.pdf#page=33) betreffen Begründungen für ungeplante Schließtage in Ausgabe 09 von 2024, Erhebung 2023. Beispielsweise wurden für kurzfristigen Personalmangel bundesweit bei unter Dreijährigen 67 auf 85 Prozent und bei Drei- bis Fünfjährigen 66 auf 82 Prozent korrigiert. Auch die Fallzahlen ändern sich. Keine Umrechnung anderer Größen mit diesen Verhältnissen. In den Karten Q38 und N06 sowie B3 wurde keine Übernahme dieser Anteile festgestellt. Dauer und Elternurteil sowie Öffnungszeiten getrennt halten. Für historische Analysen die ursprüngliche Veröffentlichung und die spätere Korrektur mit getrenntem Datum archivieren. Keine rückwirkende Verwendung der korrigierten Werte als damaliges Wissen.

## Wiederholen

Die drei oben verlinkten Originaldateien als Q38.pdf, N06.pdf und Methoden.pdf in einem eigenen Ordner ablegen. Die SHA-256-Werte stehen in [berichte.py](berichte.py). Python ab 3.9 und Poppler mit pdftotext werden für die Extraktion benötigt. Im Projektstamm ausführen, beide Variablen auf bestehende Ordner setzen, neue Dateien außerhalb des Repositories verwenden.

```sh
set -C
: "${QUELLEN:?PDF-Ordner}" "${SICHTUNG:?geschützter Ordner}"
python3 -B pilot/literatur/berichte.py "$QUELLEN" > "$SICHTUNG/herkunft-r.json"
python3 -B pilot/literatur/berichte.py "$QUELLEN" --bogen > "$SICHTUNG/leer-r.csv"
```

Der Bogen geht getrennt an A und B, die Herkunftsdatei verbleibt bei der Koordination. Alle Spalten als Text importieren. Für die spätere Auflösung dieselben Optionen wie bei [abgleich.py](README.md) verwenden, jeweils mit eigenem Verzeichnis je Suchlauf. Berichtsschlüssel aus verschiedenen Durchläufen nur zusammen mit der Laufkennung verwenden. Auswertung bei geändertem PDF oder abweichender Seitenaufteilung anhalten. Die 134 Verweise ohne DOI im vorherigen Crossref-Abruf, weitere Repositorien und die systematische internationale Suche sind durch diesen Zusatz nicht abgedeckt.
