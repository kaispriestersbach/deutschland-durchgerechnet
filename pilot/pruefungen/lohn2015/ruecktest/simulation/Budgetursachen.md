# Warum sich die Budgets in 23 Schritten gegenläufig ändern

[Ausgangsrechnung](Vertiefung.md) · [Rekonstruktion](budgetursachen.py) · [Tests](../../../../test_budgetursachen2015.py)

**Alle 23 Differenzen lassen sich bis auf den Cent erklären.** Zweimal fällt das Wohngeld an verschiedenen Stellen weg. In 17 weiteren Fällen genügt es, die Stufen beim Kinderzuschlag durch eine lineare Kürzung zu ersetzen. Bei vier Schritten wirken mehrere Regeln zusammen. Einer davon hängt am Ende an einem Cent.

Wir betrachten die letzte Zeile des [Verbundvergleichs](Vertiefung.md). Das Projekt übernimmt dort die externe Steuer und prüft die Leistungen erneut. In EUROMOD sind Wohnanteil und Mehrbedarf der Eltern in der Zuschlagsgrenze angeglichen. Die 23 Schritte gehören zu diesen beiden **diagnostischen Varianten**. Für den ursprünglichen Vergleich mit 39 gegenläufigen Schritten gelten andere Annahmen.

## September 2015 · Ein Schritt zu früh oder zu spät

Die drei Haushalte haben ein vierjähriges Kind, 250 € Bruttokaltmiete und 335 € Warmmiete. Der Kinderzuschlag bleibt bei 140 €. Alle Beträge in Euro.

| Fall | Brutto | Einkommen in der Projektformel | Rohbetrag Wohngeld | Projektzahlung | Einkommen in der externen Formel | Externer Rohbetrag | Externe Zahlung |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10591 | 1.460 | 915 | 10,6443 | 11 | 913,6667 | 13,6566 | 13,66 |
| 10592 | 1.470 | 925 | 7,2264 | 0 | 920,6667 | 11,2451 | 11,25 |
| 10593 | 1.480 | 925 | 7,2264 | 0 | 927,6667 | 8,8267 | 0 |

Das Projekt setzt für Miete und Einkommen die Mitte des jeweiligen Zehn-Euro-Intervalls ein. Die Miete von 250 € gehört noch zum Intervall über 240 bis einschließlich 250 €, dessen Mitte 245 € ist. Die externe Rechnung verwendet 250 € und das ungerundete Einkommen. Im Projekt gilt die Mindesthöhe von 10 € nach der Rundung auf ganze Euro. Extern vergleichen wir den ungerundeten Betrag mit 10 €. In der Tabelle sind externe Zahlungen nur zur Darstellung auf Cent gerundet.

Der Unterschied zeigt sich besonders bei 1.470 €. Mit der exakten Miete allein ergibt die Projektformel 9,7488 €, gerundet 10 €. Dadurch dreht der erste Budgetschritt von −4,82 auf +3,18 €. Beim nächsten Lohn bleibt aber das eingesetzte Einkommen bei 925 € und damit die Zahlung bei 10 €. Erst mit beiden exakten Eingaben liegt der Betrag bei 1.480 € wieder unter der Grenze. Die externe Rechnung verliert dann 11,25 € Wohngeld. Aus 6,17 € zusätzlichem Netto werden im Budget rund 5,08 € weniger.

## Juli 2016 · Gleicher Entzugssatz, unterschiedliche Stufen

Im Projekt sinkt der Kinderzuschlag um 5 € je volle 10 € über der Bemessungsgrenze. Im angeglichenen EUROMOD sinkt er laufend um die Hälfte des Überschusses. Bei 1.510 → 1.520 € brutto (12716 → 12717) steigt das gerundete Projektnetto um 6,14 €. Gleichzeitig sinken das Wohngeld von 51 auf 48 € und der Zuschlag von 160 auf 155 €. Es bleiben −1,86 €. Allein der gleitende Entzug ergibt +0,07 €. Mit der externen Wohngeldformel ergibt sich zusätzlich ein kleinerer Zahlungsrückgang von rund 2,61 € und insgesamt +0,46 €.

Die letzten vier schwerer zuzuordnenden Fälle liegen zwischen 1.590 und 1.660 €. In drei davon genügen beide Änderungen zusammen. In **12730 → 12731** ergeben sie 1.208,60428 und 1.208,59528 €. Beide Konten runden auf 1.208,60 €. Extern sind es 1.208,60406 und 1.208,59498 €, gerundet ein Cent weniger im zweiten Fall. Schon der Wechsel der Bemessungsgrenze von 810,02 auf 810,016 € senkt bei gleitendem Entzug beide Budgets um je 0,002 €. Das zweite unterschreitet die Rundungsschwelle. Auch die ungerundete Steuer oder ungerundete Sozialbeiträge hätten einzeln nach dem kombinierten Wechsel genügt. Die Ursache des letzten Cents lässt sich deshalb keiner einzelnen Regel eindeutig zuweisen.

## Alle Änderungen in Cent

Jede Zeile beginnt beim angegebenen Fall und endet bei der nächsten Nummer mit 10 € mehr Bruttolohn. 2015 beträgt die Warmmiete 335 €, 2016 bis Fall 12731 dann 340 € und ab Fall 13010 schließlich 563 €. Wir wechseln ausgehend vom Projekt die Kürzung des Kinderzuschlags (KiZ), die Wohngeldrechnung (WG) oder beides und berechnen jeweils das gesamte Budget neu. Die letzte Spalte enthält die vollständig rekonstruierte externe Variante. Null ist eine eigene Kategorie.

| Startfall | Brutto vorher in € | Projekt | Nur KiZ | Nur WG | Beides | Extern |
|---:|---:|---:|---:|---:|---:|---:|
| 10591 | 1460 | -482 | -482 | 377 | 377 | 377 |
| 10592 | 1470 | 617 | 617 | -508 | -508 | -508 |
| 12716 | 1510 | -186 | 7 | -147 | 46 | 46 |
| 12718 | 1530 | -189 | 5 | -152 | 43 | 43 |
| 12719 | 1540 | -191 | 5 | -155 | 40 | 40 |
| 12721 | 1560 | -195 | 3 | -161 | 36 | 36 |
| 12723 | 1580 | -98 | 101 | -167 | 32 | 32 |
| 12724 | 1590 | -200 | 0 | -169 | 30 | 30 |
| 12726 | 1610 | -103 | 98 | -175 | 26 | 26 |
| 12728 | 1630 | -206 | -3 | -181 | 22 | 22 |
| 12729 | 1640 | -232 | -16 | -208 | 8 | 8 |
| 12730 | 1650 | 352 | 76 | 276 | 0 | -1 |
| 13010 | 1800 | 175 | -113 | 202 | -85 | -86 |
| 13012 | 1820 | 275 | -13 | 200 | -88 | -88 |
| 13015 | 1850 | 174 | -113 | 195 | -92 | -92 |
| 13017 | 1870 | 273 | -13 | 192 | -94 | -95 |
| 13019 | 1890 | 172 | -114 | 189 | -97 | -98 |
| 13022 | 1920 | 169 | -116 | 181 | -103 | -102 |
| 13024 | 1940 | 169 | -116 | 180 | -105 | -105 |
| 13026 | 1960 | 168 | -116 | 176 | -108 | -108 |
| 13029 | 1990 | 168 | -116 | 172 | -111 | -111 |
| 13031 | 2010 | 167 | -117 | 169 | -114 | -114 |
| 13033 | 2030 | 166 | -117 | 166 | -117 | -117 |

## Wie wir die Rechnung prüfen

Die vier vollständigen Lohnreihen umfassen 1.060 künstliche Alleinerziehendenhaushalte mit 1.056 Nachbarschritten. Aus dem [Steuerabgleich](Steuerabgleich.md) stammen die ungerundete Steuer und die Information, ob laufende Lohnsteuer anfällt. Sozialbeiträge, anrechenbares Einkommen, Wohngeld, Kinderzuschlag und die Wahl zwischen Leistungen werden separat neu berechnet. Für die Bedarfsdeckung berücksichtigt die Projektvariante 2015 nur 184 der 188 € Kindergeld, die externe Variante 188 €. In allen 23 Schritten ist die SGB-II-Zahlung beiderseits null.

Mit den lokalen Referenzen stimmen sämtliche 1.060 Projektbudgets und die drei Leistungsposten auf Cent. Die externen Budgets, Steuern, Beiträge, Zuschlagsgrenzen und drei Leistungen stimmen bis auf höchstens 0,000000001 € mit den vier angeglichenen EUROMOD-Tabellen überein. Das prüft beobachtbare Ausgaben. Interne Zwischenwerte wie das potenzielle Wohngeld bei SGB-II-Bezug sind aus den Tabellen allein nicht identifizierbar. Der Vergleich mit allen 3.168 Schritten des Elternrasters prüft zusätzlich die vollständige Liste der 23 Fälle und die einzelnen Differenzbeiträge.

Für jeden Schritt ziehen wir die externe Budgetänderung von der Projektänderung ab. Der Abstand ergibt sich aus den Unterschieden der Änderungen von Wohngeld, Zuschlag und SGB II, dem Beitragsunterschied mit umgekehrtem Vorzeichen sowie der Rundung der externen Summe gegenüber der Summe der einzeln gerundeten Posten. Die letzten beiden Anteile zusammen erklären den bisherigen Rest von maximal zwei Cent. Beim Schritt ab 13022 tragen beide je −1 Cent bei. Die Rechnung bricht bei einem unerklärten Cent ab.

Die Rekonstruktion untersucht zwei Rechenverfahren mit gemeinsamen Eingaben. Sie bestätigt keine historische Bewilligungspraxis. Die [Quellen zu den Wohngeldregeln](Recht.md), [Gegenproben zu Rundungsgrenzen](Wohngeldgrenzen.md) und [offenen Annahmen zum Kinderzuschlag](Kizpruefung.md) bleiben für die fachliche Prüfung maßgeblich. Das Hauptmodell bleibt unverändert.

## Reproduktion

Vom Projektstamm mit Python ab 3.9. Der erste Lauf benötigt nur den Quellcode. Für den zweiten sind die Ergebnisse von [Versuch B](Budgetabgleich.md) und der [KiZ-Gegenrechnung](Kizpruefung.md) erforderlich.

```sh
M=pilot.pruefungen.lohn2015.ruecktest.simulation.budgetursachen
V=output/forschung/fortgang
python3 -B -m "$M" "$V/ohne-referenz"
python3 -B -m "$M" "$V/budget" --referenzen output/forschung/abc/b output/forschung/vertiefung/kiz
python3 -B -m unittest pilot.test_budgetursachen2015
```

In `ergebnis.json` kennzeichnet `referenz_geprueft` den erfolgreichen Abgleich mit den externen Tabellen. `konten.csv` enthält für alle elf Varianten Beträge in Euro einschließlich der Eingaben Miete und Einkommen (`m`, `y`) und des Wohngeldbetrags vor der Schlussrundung und Bedarfsprüfung (`roh`). Die Einzelvarianten wechseln nur Miete, Einkommensberechnung oder Rundung des Wohngeldes. Die Varianten `beide_basis`, `beide_steuer` und `beide_sv` verzichten zusätzlich zum kombinierten Wechsel auf die Cent-Rundung der jeweiligen Eingabe.
