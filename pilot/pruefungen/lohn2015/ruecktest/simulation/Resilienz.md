# Was passiert, wenn der Puffer aufgebraucht ist?

[Zahlungsjournal](Leistungsverlauf.md) · [Nötige Anfangsreserve](Dynamik.md) · [Programm](resilienz.py) · [Tests](../../../../test_resilienz2015.py)

**Synthetischer Belastungstest für F1 von Januar 2015 bis Januar 2016.** Die alleinerziehende Person aus dem Zahlungsjournal wartet bis März auf die erste Leistung. Im Januar und Februar fehlen gegenüber dem Modellbedarf zusammen 849,34 €. Mit 500 € zu Beginn und 300 € Kredit bleiben 49,34 € ungedeckt. Welche Ausgabe schiebt der Haushalt auf?

- Bei Vorrang für den sonstigen Bedarf bleiben 49,34 € der Februar-Warmmiete offen. Im März kann der Haushalt den Rückstand begleichen, den Kredit vollständig tilgen und 1.280 € zurücklegen.
- Bei Vorrang für die Warmmiete fehlen im Februar 49,34 € für andere Ausgaben. Das Modell behandelt den Verzicht als endgültig. Ende März liegen 1.329,34 € auf dem Konto. Der höhere Kontostand geht hier mit weniger Konsum einher.

## Was die Reihenfolge der Zahlungen verändert

Das Panel übernimmt 4.608 gepaarte Kunstverläufe aus dem [Leistungsverlauf](Leistungsverlauf.md). In vier Läufen ab Startwert 2015 durchlaufen jeweils 1.152 Profile aus 24 Regionen unterschiedliche Erwerbsverläufe. Alle haben ein vierjähriges Kind und 550 € Warmmiete. Für die Tabelle nehmen wir die Lohnuntergrenze, die gesetzte Stundenkürzung und das erhöhte Austrittsrisiko an. In dieser Variante enden die im Januar bereits laufenden Bewilligungen gestaffelt. Für neue Anträge und Verlängerungen unterstellen wir zwei Monate Wartezeit.

| Startguthaben | Kreditrahmen | Zuerst gedeckt | Kredit genutzt | Rückstand bei der Warmmiete | Verzicht über 13 Monate | Kredit Ende Januar 2016 |
|---:|---:|---|---:|---:|---:|---:|
| 0 € | 0 € | Sonstiger Bedarf | 0 % | 58,88 % | 169,63 € | 0 € |
| 500 € | 0 € | Sonstiger Bedarf | 0 % | 43,84 % | 88,36 € | 0 € |
| 500 € | 300 € | Sonstiger Bedarf | 43,84 % | 34,59 % | 49,82 € | 2,41 € |
| 500 € | 300 € | Warmmiete | 43,84 % | 8,01 % | 178,62 € | 1,79 € |

Die Anteile zählen Profile mit mindestens einem entsprechenden Monatsendstand. Eurobeträge sind Mittelwerte über alle 4.608 Profile, auch die ohne Engpass. In den letzten beiden Zeilen reicht die Liquidität für dieselben 34,59 % mindestens einmal nicht aus. Wie viel davon als Rückstand sichtbar wird, hängt stark von der Reihenfolge ab. Ein Haushalt kann beides erleben. Das Addieren der Anteile würde solche Haushalte doppelt zählen.

## Wie sich die angenommenen Betriebsreaktionen auswirken

Ein Engpass bedeutet hier mindestens einen Monat mit rechnerischem Konsumverzicht oder Rückstand. Die Nutzung des Kredits allein zählt separat. In jeder Zeile gelten 500 € Anfangsguthaben, 300 € Kreditrahmen und Vorrang für den sonstigen Bedarf. Bei jedem Vergleich halten wir Profil, Zufallsziehungen und anfängliche Bewilligungsphase im Paar gleich.

| Zahlung | Ohne Reform | Nur Lohnanhebung | Zusätzlich Stundenkürzung und höheres Austrittsrisiko |
|---|---:|---:|---:|
| Sofort vollständig | 0 % | 0 % | 0 % |
| Alle beginnen mit Neuantrag | 63,04 % | 59,96 % | 65,23 % |
| Gestaffelter Bestand | 32,16 % | 30,23 % | 34,59 % |

Im Bestand entfällt bei bloßer Lohnanhebung für 89 Profile der Engpass, keines kommt hinzu. Mit beiden Betriebsreaktionen wechseln gegenüber der Welt ohne Reform 114 Profile in einen Engpass und zwei heraus. Das ergibt netto +2,43 Prozentpunkte. Der Wechsel der Annahme zum Antragsbeginn verändert die Anteile erheblich stärker. Die sofortige vollständige Zahlung ist eine Kontrollrechnung für die gewählte Miete und den Modellbedarf. Alle Ergebnisse beziehen sich auf das künstliche Panel, die tatsächliche historische Richtung bleibt offen.

## Rechenregeln und Grenzen

1. Der [Leistungsverlauf](leistungsverlauf.py) liefert den monatlichen Zufluss einschließlich Nachzahlungen abzüglich fälliger Erstattungen. Die Warmmiete steckt einmal im Bedarf. Noch ausstehende Leistungen und erst später fällige Erstattungen bleiben im ursprünglichen Journal und gehen erst bei Fälligkeit in diese Rechnung ein.
2. Bei einer Lücke verbraucht der Haushalt zuerst seine Rücklage und dann den noch freien Anteil der zinsfreien Kreditlinie. Ein negativer Zufluss kann nach einer fälligen Erstattung auftreten. Reichen die Mittel dafür nicht, führen wir den unbezahlten Rest als eigenen Rückstand. Das Journal gibt hier die Fälligkeit vor, die zusätzliche Rechnung erfasst die spätere Begleichung.
3. Das restliche Geld deckt entweder zuerst die laufende Warmmiete oder zuerst den übrigen Modellbedarf. Ungedeckte Warmmiete wird zur Schuld. Den Fehlbetrag beim übrigen Bedarf zählen wir als erzwungene Konsumeinschränkung im Modell. Es fehlen beobachtete Warenkörbe und aufschiebbare Ausgaben. Die beiden extremen Reihenfolgen sind frei gesetzte Gegenproben.
4. Übersteigt der Zufluss den laufenden Bedarf, begleicht der Haushalt zunächst alte Erstattungsreste, dann alte Warmmietschulden und dann den Kredit. Getilgte Beträge stehen als Kreditrahmen wieder zur Verfügung. Den Rest spart der Haushalt vollständig. Die hohe Sparannahme begünstigt die Überbrückung späterer Lücken.
5. Für jeden Monat prüfen wir auf den Cent, dass die Änderung der Rücklage abzüglich der Änderungen von Kredit und Rückständen dem Zufluss minus Bedarf plus Verzicht entspricht. Zusätzlich muss der erste Engpass genau dann im Zeitraum auftreten, wenn die [nötige Anfangsreserve bei voller Übertragung](dynamik.py) größer ist als Startguthaben plus Kreditrahmen. Die Rechnung endet im Januar 2016 mit allen dann noch offenen Salden.

Die [OECD-Studie zu Einkommensschwankungen](https://www.oecd.org/en/publications/on-shaky-ground-income-instability-and-economic-insecurity-in-europe_9bffeba6-en.html) behandelt liquide Mittel, Kredite, private Hilfen und Konsumeinschränkungen als mögliche Reaktionen. [Eurostat erläutert für EU-SILC](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=EU_statistics_on_income_and_living_conditions_%28EU-SILC%29_methodology_-_economic_strain) getrennte Fragen zu finanziell bedingten Zahlungsrückständen bei Miete oder Hypothek, Versorgungsrechnungen und Krediten in den vergangenen zwölf Monaten. Unsere 13 Monatsstände bündeln die Warmmiete und messen keine Befragungsquote. Der Kredit hat keine feste Rate. Sein Bestand sagt daher nichts über Zahlungsverzug bei Kreditraten aus.

Die Quellen motivieren die Unterscheidung der Reaktionen. Sie kalibrieren weder die Beträge noch die Reihenfolge. Für eine Prüfung brauchen wir Anfangsbestände, tatsächliche Zahlungsfristen, Kreditbedingungen, private Hilfe und getrennte Angaben zu Konsum und Rückständen. Zinsen, Mahnkosten, Vermögensprüfung, tagesgenaue Fälligkeiten, Wohnungsverlust und Rückwirkungen auf Erwerbsverläufe fehlen. Die Stände erlauben keine Aussage über Lebenszufriedenheit, Kindeswohl oder wahrgenommenen Stress. P07 R7 und die empirische Freigabe bleiben offen.

## Reproduktion

Mit Python ab 3.9 und der Standardbibliothek im Projektstamm ausführen. Für zwei Regionen und zwei Läufe einen separaten Ausgabeordner und `--kurz` verwenden.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.resilienz --ausgabe output/forschung/folgen/resilienz
python3 -B -m unittest pilot.test_resilienz2015
```

In `ergebnis.json` stehen die Monatskonten für zwei Beispielfälle unter `beispiele`. Diese Einzelbeispiele verwenden die Zahlungsvarianten des Journals. Das Panel hat zusätzlich gestaffelte Startphasen und beschränkt sich auf sofortige, verzögerte und bereits laufende Leistungen. Unter `panel.vergleich.bestand.kredit.beides.belastet` findet sich der letzte Vergleich der zweiten Tabelle. `ohne` und `mit` sind Anteile zwischen 0 und 1, `delta` die mittlere Paardifferenz und `anzahl` zählt Richtungswechsel und Gleichstände. `mcse` misst nur die Streuung des geschätzten Mittels aus vier Simulationsläufen. Beträge mit `_cent` sind in Cent. `entnahme_cent` summiert alle Rücklagenentnahmen einschließlich erneut angesparter Beträge. `rueckstand_monate` zählt Monatsenden mit offenem Saldo, auch wenn derselbe Rückstand weiterbesteht.
