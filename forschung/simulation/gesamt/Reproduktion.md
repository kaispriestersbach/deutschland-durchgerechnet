# Rechenstand und Reproduktion

[Gesamtbilanz](README.md) · [Druckfassung](Gesamtbilanz.pdf) · [Prüfsummen](Stand.sha256) · [Rechnung](pruefen.py) · [Kontrolltests](../../test_gesamtbilanz.py)

**Stichtag 23. Dezember 2026.** Der [Rechenstand 227f882](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/227f8822591c5763843bf460f9d573bdf204b0cd) enthält die Eingaben, die Integration und die fünf Ergebnistabellen. Der nachfolgende Berichtscommit ergänzt Dokumentation, Druckfassung und Integritätsprüfung. Für die vollständige Reproduktion den Berichtscommit verwenden. Ein späterer Branchstand oder die spätere Fassung eines verlinkten Webdokuments kann abweichen.

## Neue Rechnung auf dem sechsten Steuerlauf

Die [Gesamtbilanz mit Lauf 6](lauf6/README.md) verbindet die sieben Hauptvarianten des Steuer- und Transfermodells samt Sozialversicherung mit den übrigen Jahresbausteinen. Wir berechnen 168 Jahreskonten und 30 Gruppen je Konto. Die früheren fünf Tabellen und die Druckfassung bleiben als Vergleich erhalten. Für die neuere Fassung gelten [eigene Konten und Quellen](lauf6/Methode.md). Die zusätzlichen Rechnungsschritte sind im Projektstamm separat aufrufbar.

```sh
python3 -B -m forschung.simulation.gesamt.lauf6.pruefen
python3 -B -m unittest forschung.test_gesamt_lauf6
python3 -B -m forschung.simulation.gesamt.lauf6.ansicht
```

## Ergänzungen bei der Zusammenführung in main

Für den exakten Berichtsstand gilt [9e91bc4 mit der ursprünglichen Prüfliste über 1.301 Dateien](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/9e91bc420734bd239f94da71e74dab920d3970d4/forschung/simulation/gesamt). Die Tabelle unten dokumentiert die Eingaben dieser Fassung. Der integrierte Stand enthält zusätzlich die folgenden Erweiterungen. Die Prüfliste im jeweiligen Checkout gehört zu dessen Dateistand.

* #104 bei `6084419` untersucht [Einkommensspitze und Vermögen](../steuer/spitze/README.md) mit 20.100 Profilen. Der mittlere absolute Abstand zum ifo sinkt über die sieben Gesamtwerte von 425 auf 377 Euro. Im oberen Zehntel steigt er von 602 auf 1.538 Euro.
* Der [sechste Steuerlauf](../steuer/versicherung/README.md) teilt die bisherigen Profile nach Kranken- und Rentenversicherung auf. `python3 -B -m forschung.simulation.steuer.versicherung.pruefen` prüft acht Tabellen für 71 Programmvarianten und 27 Gegenproben. Die Vergleichsrechnung mit dem bisherigen Maßnahmenumfang bleibt getrennt sichtbar.
* Der [fünfte Steuerlauf](../steuer/bandbreiten/README.md) verwendet dieselben Profile wie Lauf 4 und rechnet 29 Varianten sowie vier Gegenproben in je 17 Gruppen. `python3 -B -m forschung.simulation.steuer.bandbreiten.pruefen` prüft die zwölf Tabellen einschließlich der Folgekonten der neuen Hauptrechnungen.
* Der [Vergleich einzelner Regeländerungen](../steuer/lesarten/README.md) nutzt die Bevölkerung des vierten Steuerlaufs für Die Linke, AfD und BSW. Der Befehl `python3 -B -m forschung.simulation.steuer.lesarten.pruefen` reproduziert 32 Szenarien in jeweils 17 Gruppen und prüft die Ausgangswerte und den Nachbau gegen Lauf 4.
* Der [vierte Steuerlauf](../steuer/ueberleitung/README.md) vergleicht Steuerfälle und laufende Haushaltseinkommen. Er bewahrt die 13 oberen Steuerklassen und rechnet die sieben Programme auf 20.097 Profilen. Die ursprüngliche integrierte Prüfliste vor dieser Ergänzung steht in [46af140](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/46af1405926ae2d9b6fc86c793278cedd602f6f9/forschung/simulation/gesamt).
* #107 bei `ec967b0` untersucht [neun Finanzierungswege für Rente und Pflege](../alter/Finanzierung.md) bis 2070. Die Belastungen erfassen nur die Finanzierung. Die anschließende [Lebenszeitrechnung](../alter/Lebensbilanz.md) bei `24fbdf9` berücksichtigt angenommene Ansprüche und Pflegeleistungen in 21 Gruppen sowie Einzelfällen. Diese Barwerte sind keine Jahressalden. Der [Generationenvergleich](../alter/Generationen.md) bei `52908da` untersucht zusätzlich den Schuldendienst für die Geburtsjahrgänge 1925 bis 2110. Ab 2071 gelten eigene Fortschreibungsannahmen.

Berichtsdateien und die fünf Ergebnistabellen bleiben unverändert. Die oben aufgeführten Ergänzungen ändern die Jahreskonten der eingefrorenen Fassung nicht. Die neue Integration verwendet dafür eigene Ergebnistabellen. Der Prüflauf für Alter umfasst nun auch die Finanzierung. Die zusätzlichen Steuerrechnungen lassen sich mit `python3 -B -m forschung.simulation.steuer.spitze.pruefen` und `python3 -B -m forschung.simulation.steuer.ueberleitung.pruefen` prüfen.

**Numerische Reproduktion.** Die Erweiterung zur Einkommensspitze nutzt `math.fsum` für die Summierung der Gewichte und Ranggrenzen. Eine Übernahme in die frühere Finanzierungsrechnung veränderte beim Integrationstest die Datei `gruppen.csv`. Deshalb verwenden die gemeinsamen Finanzierungsläufe einschließlich #108 und #109 für diese Schritte weiterhin `sum` wie im Berichtsstand. Der Vergleich prüft alle fünf Dateien ohne Lockerung der Genauigkeit. Für bytegleiche Vergleiche die unten genannte Python-Version verwenden.

## Welche Fassungen gehören dazu?

| Stand | Aufgabe | Git-Commit |
|---|---|---|
| main | Ausgangspunkt einschließlich der eingefrorenen Vorarbeiten | `c2697b206553c979c5cba20ee7977f355fbf6d60` |
| #103 | Wanderung und Arbeitsmarkt | `78f432009885d88616247db479b82aeedc133675` |
| #104 | Zweite Bevölkerung und Leistungsbezug | `55709c761844f46274956c3c98510ec22bc2cc0e` |
| #105 | Deckung aus den Programmen | `cf5fdfe17154449334fda9573c62faf6a3c7b029` |
| #106 | Zusätzliche Ausgaben | `a303e26a10fe6a7c9bdacbe4753c12eb2e7292b9` |
| #107 | Alter, Pflege, Dienstherren und Restlasten | `329cd8c96ec479501cca6add435ce2483418627c` |
| #108 | Private Eigenzahlungen mit der ersten Bevölkerung | `d1b8ec4e8d05f05dbff0e83746fc0cf0a2e8af9a` |
| Gesamt | Gemeinsamer Lauf mit der zweiten Bevölkerung und Vergleich | `227f8822591c5763843bf460f9d573bdf204b0cd` |

#108 enthält #105 und #106. #107 enthält #103. Die Integration verbindet beide Linien und #104. Für den amtlichen und wissenschaftlichen Quellenstand gelten die in den verlinkten Methoden dokumentierten Jahrgänge und Definitionen. Die Prüfliste sichert die versionierten Dateien unter `forschung`, `pilot`, `konzept` und die Projekt-README mit Ausnahme der Prüfliste selbst. Onlinequellen und lokale Arbeitsprodukte sind nicht Teil der Prüfung.

## Prüfungen

Im Projektstamm mit Python 3.9 oder neuer und Standardbibliothek arbeiten. Geprüft mit CPython 3.9.6. Die erste Prüfung vergleicht nur Dateiinhalte. Die zweite prüft Tabellenidentitäten. Die dritte rechnet die zweite Bevölkerung durch und vergleicht die fünf Tabellen byteweise. Die Läufe nacheinander ausführen.

```sh
python3 -B -m forschung.simulation.gesamt.stand
python3 -B -m unittest forschung.test_gesamtbilanz
python3 -B -m forschung.simulation.gesamt.pruefen
```

Die erste Bevölkerung und die beiden demografischen Vorstufen werden im gemeinsamen Lauf aus fixierten Tabellen gelesen. Um auch diese wieder zu berechnen und den Gesamtbestand der Forschungstests zu prüfen, aus dem Projektstamm ausführen.

```sh
export PYTHONPATH="$PWD:$PWD/forschung"
python3 -B -m forschung.simulation.nutzen.pruefen
python3 -B -m forschung.simulation.migration.pruefen
python3 -B -m forschung.simulation.alter.pruefen
python3 -B -m unittest discover -s forschung
python3 -B pilot/pruefungen/lohnmodell/abschluss/pruefen.py
```

Für Q.4 gilt die [gesonderte Anleitung](../../../pilot/pruefungen/lohnmodell/abschluss/README.md). Der zusätzliche Schalter `--ergebnisse` benötigt die dort genannten lokalen Ausgaben. Die Gesamtbilanz braucht diese Dateien nicht. Abweichungen vor einer Änderung untersuchen. Der Schalter `--schreiben` der Simulation überschreibt Sollwerte und gehört nicht zur Prüfung. Für neue Fragestellungen einen neuen Stand anlegen und die bisherigen Referenzen erhalten.

## Datenwörterbuch

Alle fünf CSV-Dateien verwenden UTF-8, Semikolon als Trenner und Dezimalpunkt. Die Angaben sind einzeln gerundet. Bei der Haushaltsrechnung gilt die Kaufkraft des Modelljahrs 2025. Positive Änderungen begünstigen jeweils das genannte Konto. Bedarf und Schulden sind als positive Beträge ausgewiesen.

* [Bausteine](ergebnisse/bausteine.csv) mit 28 Zeilen. Sieben Ausgangssalden in Milliarden Euro je Programm und Jahr ergeben `grund`. Wir addieren `deckung` und ziehen den zusätzlichen Nettoaufwand `mehr` ab. Die vier privaten Ersparnisse ergeben `erspart`. Diese Umverteilung vom Gegenkonto an die Familien verändert den Staatssaldo nicht.
* [Jahreskonten](ergebnisse/jahre.csv) mit 112 Zeilen. Die vier Wege heißen `kredit`, `mix`, `netto` und `kopf`. Der unmittelbare Staatssaldo `direkt` abzüglich Vorjahresschuld mal 1 % zuzüglich erhobener Umlage ergibt `saldo`. Eine wegen Kappung nicht erhobene Umlage steht in `ausfall`. Der Schuldenstand ist die Vorjahresschuld abzüglich Saldo. Beträge in Milliarden Euro außer den Familienmitteln in Euro. `arm_fix`, `arm_rel` und `kinder_fix` sind Änderungen in Prozentpunkten. Für Gini-Punkte `gini` mit 100 multiplizieren. `direkt_alt` und `schuld_alt` beziehen sich auf #108.
* [Gruppen](ergebnisse/gruppen.csv) mit 2.912 Zeilen. Pro Jahreskonto 26 überlappende Gruppen. `bisher` ist das Mittel aus #108 und `neu` das entsprechende Mittel mit #104 einschließlich Eigenzahlungen. `differenz` ist neu minus bisher. `ohne_ersparnis` zieht nur die ersparten Eigenzahlungen aus dem neuen Mittel ab. `eng`, `weit` und `umverteilt` variieren Umfang bzw. Zurechnung dieser Ersparnisse bei festem Staatssaldo. Alle Mittel in Euro je Kernfamilie und Jahr. `wechsel_bezug` vergleicht beide Modellstände beim selben Weg.
* [Robustheit](ergebnisse/robustheit.csv) mit 728 Zeilen. Minimum und Maximum über beide Bevölkerungen und vier Wege. Die vier Einzelspalten zeigen die zweite Bevölkerung. Für `wechsel_alt`, `wechsel_neu` und `wechsel_beide` ist die Bedingung jeweils Minimum unter −0,005 und Maximum über +0,005 Euro. 1 bedeutet erfüllt. Zur Kontrolle in Kapitel 11 auf 2026 sowie D1 bis D10 oder die sechs Familientypen filtern und die Indikatoren summieren.
* [Demografie](ergebnisse/demografie.csv) mit sieben Zeilen. Personen und Erwerbstätige als Bestandsdifferenzen in Personen Ende 2029, öffentlicher Saldo im Jahr 2029 in Millionen Euro. Kassen und konsolidierter Saldo 2045 sowie Barwerte zum Ende 2025 in Milliarden Euro. Restlasten sind vom Barwert der Zahlungen abzuziehen. Die Zuordnung läuft nur über den Programmschlüssel.

## Reichweite der Zusammenführung

Die neue Berechnung übernimmt die Antragsneigung aus dem [Bezugsmodell](../steuer/bezug/Methode.md) und zerlegt Gewichte vor Umlage und Mittelbildung. Die [Fallbildung](../finanzierung/faelle.py) gibt denselben erweiterten Bestand an Ausgaben und Nutzung weiter. Jede der 119 Steuer- und Transferzellen wird auf Wirkung und Gewicht geprüft. Die Kontrollen schließen die sieben öffentlichen Steuerkonten, die Finanzierung samt Zins, die Gegenkonten der Haushalte und sämtliche Gruppen des früheren Laufs ein.

Alternativrechnungen aus den Einzelstudien sind dort dokumentiert. Die [erste Simulation](../README.md) übernahm ifo-Werte. Die dort offenen Abgrenzungsreste fließen nicht in die heutige Deckung ein. Die [EVS-Prüfung](../../bevoelkerung/bilanz/README.md), [Q.4](../../../pilot/pruefungen/lohnmodell/Abschlussbericht.md) und die [Prüfungen zur Teilhabe](../../README.md) dienen der Einordnung. Die Tests belegen keine externe Validierung. Die [Projektentscheidung](../../../konzept/Projektentscheidung.md) und die offenen [Prüfaufträge](../../p11/README.md) bleiben bestehen.
