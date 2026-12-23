# Eingefrorener Stand Q.4

**23. Dezember 2026 · Deutschland durchgerechnet · Mindestlohn 2015 und Oktober 2022**

[Wissenschaftlicher Abschlussbericht](../Abschlussbericht.md) · [Druckfassung](Mindestlohn-Abschlussbericht-Q4.pdf) · [Ergebnisse Q.4](../Stufen.md)

Die Entwicklung dieser Fassung ist abgeschlossen. Neue Evidenz und künftige Regeländerungen werden in einer eigenen Fassung dokumentiert. Die Prüfsummen von Q.4 bleiben als Vergleich erhalten. Eine Abweichung kann auch durch eine geänderte Dokumentation entstehen. Der Dateipfad zeigt, welche Fassung sich geändert hat.

## Umfang

- [Stand.sha256](Stand.sha256) fixiert 140 Dateien einschließlich der importierten Python-Module, Eingabetabellen, sechs zugehörigen Testmodule, früherer Modellberichte und des Messprotokolls. Ausgangspunkt war der Arbeitsbaum auf Basis von `a6a014f5bff2dbbf75f443e8d87b9efe5127f4c9` einschließlich der damals noch unversionierten Q-Dateien. Die Prüfliste bezeichnet den tatsächlichen Stand.
- [Ausgaben.sha256](Ausgaben.sha256) fixiert zehn bereits erzeugte Ergebnisdateien aus `output/forschung/lohnkern/`. Dazu gehören `Stufen.json` mit Zeitprofilen und Raster, `Stufen.csv` mit 542 Zeilen und `Stufen.html` als lokale Ansicht. Die Ergebnisdateien sind im lokalen ZIP enthalten. Der Projektordner `output` bleibt außerhalb von Git.
- [Bericht.sha256](Bericht.sha256) sichert den Abschlussbericht, die PDF-Fassung, die Prüfanleitung, das Prüfprogramm und die beiden Listen. Die Prüfsummen dienen der Erkennung von Änderungen. Sie sind keine digitale Signatur oder physische Schreibsperre.

Das ZIP enthält den für Q.4 ausgewählten Projektteil. Externe Studien sind verlinkt. Frühere Einzelberichte verweisen teils auf weitere Projektdateien außerhalb dieses Archivs. Der Abschlussbericht selbst und seine lokalen Ziele sind enthalten.

## Ohne Simulation prüfen

Vom Projektstamm oder im entpackten Archiv mit Python 3 ausführen. Die Prüfung verwendet nur die Standardbibliothek und schreibt keine Modelldateien.

```sh
python3 -B pilot/pruefungen/lohnmodell/abschluss/pruefen.py
```

Im vollständigen Archiv zusätzlich die zehn Ergebnisse und die Tabellenbeziehungen prüfen.

```sh
python3 -B pilot/pruefungen/lohnmodell/abschluss/pruefen.py --ergebnisse
```

Die Prüfung vergleicht unter anderem Mittelwerte nach Ausgangsform und Zufallsfolge, Bruttodifferenzen, Rastergrößen, Vorzeichen, Placebo und Jahressummen. Bei absichtlich geänderten Dateien muss die Prüfung fehlschlagen. Für eine unveränderte Referenz das Originalarchiv neu entpacken.

## Rechenweg für eine spätere Replikation

Für die Entwicklungsrechnung wurden Python 3.12.16 und NumPy 2.3.5 verwendet. Die acht Startwerte sind 11, 23, 37, 53, 67, 79, 97 und 109. Die [Anleitung zur Reproduktion](../Stufen.md#reproduktion-und-kontrollen) gilt für eine separate Arbeitskopie, weil die dortigen Befehle Ergebnisdateien schreiben. Die Abschlussprüfung selbst hat keine neue Reformrechnung ausgeführt. Eine identische fachliche Rechnung in einer anderen Umgebung kann bei Rundung oder Dateiformat von den gespeicherten Bytes abweichen.

Der Stand ist für Methodenprüfung und bedingte Szenarien dokumentiert. Eine unabhängige fachliche Freigabe und eine kausale Validierung stehen aus.
