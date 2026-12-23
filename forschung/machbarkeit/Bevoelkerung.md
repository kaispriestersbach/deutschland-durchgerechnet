# Deutschland im Ausgangszustand

**[Teilauftrag #92](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/92) zu [E2](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/18) · 23.12.2026 · Explorativ.** Die Fallstudie beginnt bei privaten Haushalten in Deutschland. Jeder Haushalt zählt mit seinem Haushaltsgewicht. Die Verteilung der Bevölkerung in Einrichtungen und die Zahl einzelner Personen brauchen andere Bezugsgrößen.

## Welchen Anhaltspunkt haben wir?

Laut [Destatis, EVS 2023, Tabellenstand 30.03.2026](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Tabellen/privater-konsum-EVS-dezil-eur.html) gaben Haushalte im untersten Zehntel der Haushaltsnettoeinkommen monatlich 217 € für Nahrungsmittel, Getränke und Tabakwaren aus. Im obersten Zehntel waren es 706 €, im Mittel aller Haushalte 436 €. Die [zehn Werte](evs.json) dienen der späteren Plausibilitätskontrolle. Diese Tabellenfassung liegt nach dem Informationsschluss der Wahlrechnung. Ihr Sammelposten lässt sich keinem einheitlichen Steuersatz zuordnen.

Die [Feinanschreibung 2023](evs2023/README.md) liefert getrennte [Profile](evs2023/Profile.md) nach Einkommensklasse, Haushaltstyp und Kinderzahl. Die Klassen sind unterschiedlich groß. Ein Widerspruch bei der Haushaltszahl verhindert eine ungeprüfte Übernahme.

Die bereits gesehenen Zahlen eignen sich weder als verdeckte Prüfwerte noch als Ersatz für den begünstigten Teilkorb. Ein Monat mit belegtem Nullkonsum und ein fehlender Kaufnachweis bleiben getrennt. Es liegen hier keine zugelassenen Einzeldaten oder Hochrechnungsgewichte vor.

## Welche Daten wir brauchen

| Stufe | Verbindung und Prüfung | Abbruchgrund |
|---|---|---|
| 1 · Verbrauch | Datenstelle und #17 klären Erhebungsjahr, Beobachtungsdauer, Haushaltskennung, Gewicht, Nettoeinkommen, Typ, Produktcode und Bruttoausgaben. Haupt- und Feinaufzeichnung nur bei belegter Zuordnung verbinden. | Fehlende Rechte, unklare Beobachtungseinheit oder unauflösbare Warenklasse |
| 2 · Zusammensetzung | Einkommen vor Eingriff ohne Bedarfsgewichtung sortieren. Dezilgrenzen mit Gewichten und Regel für Gleichstände vorab festlegen. Haushaltsgröße und Kinder getrennt erfassen. | Nicht abgedeckte Gruppen oder nicht vergleichbare Einkommen |
| 3 · Überprüfung | Zielwerte für die Anpassung von unabhängigen Prüfwerten trennen. Fallzahl, Gewichtssumme, größten Gewichtsanteil, fehlendes Gewicht und Ausgaben pro Dezil, Typ und Kreuzung prüfen. | Passende Ränder bei unbekannter gemeinsamer Verteilung reichen nur für Randvergleiche |
| 4 · Ausbau | Erwerb, Steuern, Transfers, Miete, Vermögen, Schulden, Kapitalerträge und Region erst bei nachgewiesenen Zusammenhängen verbinden. Oberste Ränge und fehlende Kapitaleinkünfte getrennt prüfen. | Zuordnung allein nach Rang erlaubt keine individuelle Zuschreibung |

Vor der Dateneinsicht legen Statistik und externe Fachprüfung Stichprobeneinheit, Mindestbesetzung, maximale Gewichtskonzentration, Ausfallregeln und zulässige Abweichung je Zielgröße mit Begründung fest. Diese Grenzen sind noch offen. Bei einer Verletzung die betroffene Aussage aussetzen und einen engeren Geltungsbereich neu prüfen. Alle Anpassungen protokollieren und geöffnete Prüfwerte anschließend als Entwicklungsdaten behandeln.

[Technische Gegenprobe](../test_machbarkeit.py) · Werden die Haushaltstypen zweier künstlicher Haushalte vertauscht, bleiben die einzelnen Verteilungen von Einkommen, Typ und Ausgaben gleich. Die Kreuztabelle ändert sich. Der Code akzeptiert nur positive ganzzahlige Häufigkeiten für Kunstfälle. Für Stichprobengewichte, Schichtung und Varianzschätzung braucht es die Unterlagen der jeweiligen Datenstelle.
