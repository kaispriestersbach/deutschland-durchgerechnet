# Mindestlohn 2015 · Was ändert sich, wenn Zeit eine Rolle spielt?

[Zahlungsjournal und Rechtsquellen](Leistungsverlauf.md) · [Schocks und Methoden](Schocktest.md) · [Offline-Bericht](dynamik.py) · [Tests](../../../../test_dynamik2015.py)

**Zwei getrennte synthetische Versuche für F1.** Die Haushaltsrechnung verfolgt monatlich, wann die Mittel verfügbar sind. Der Schocktest prüft die Zuordnung einer Verdienständerung zur Reform über längere Zeitfenster. Seine Branchen- und Regionalschocks sind keine Eingaben in die Haushaltsrechnung. Beide Versuche verwenden künstliche Daten. Die historischen Wirkungen bleiben offen.

## Kann eine spätere Zahlung die Lücke überbrücken?

Eine alleinerziehende Person mit einem Kind hat bei 900 € brutto im Januar 2015 nach Abzügen und Kindergeld 901,97 € verfügbar. In der Variante mit zwei Monaten Bearbeitungszeit kommt die erste Zahlung im März. Gegenüber dem Modellbedarf von 1.326,64 € fehlen im Januar und im Februar je 424,67 €. Die im März nachgezahlten 1.369,34 € sind die Summe der beiden Leistungsbeträge. Die Höhe der Leistung unterscheidet sich von der Lücke, unter anderem weil das Modell bei der Anrechnung des Erwerbseinkommens Freibeträge berücksichtigt.

Wie groß muss das Guthaben zu Beginn sein, damit der Haushalt in keinem der 13 Monate unter den angesetzten Bedarf fällt? Für jede Überschussquote probieren wir denselben Zahlungsweg durch. Die Warmmiete ist bereits im Bedarf enthalten.

1. Pro Monat die Differenz aus verfügbaren Mitteln einschließlich Zahlungen abzüglich Rückzahlungen und Bedarf bilden.
2. Fehlbeträge vollständig vom Guthaben abziehen. Bei einem Überschuss den gewählten Anteil auf volle Cent abrunden und gutschreiben. Der übrige Teil steht in den Folgemonaten nicht mehr zur Verfügung.
3. Bei null starten. Der Betrag des tiefsten negativen Kontostands ist die kleinste nötige Anfangsreserve, bei durchgängig nichtnegativem Stand genügt null. Die Tests prüfen, dass ein Cent weniger bei jeder positiven Mindestreserve eine Lücke hinterlässt.

| Zurückgelegter Anteil des Überschusses | Nötige Anfangsreserve im Beispiel |
|---|---:|
| 100 % | 849,34 € |
| 50 % | 1.995,86 € |
| 0 % | 3.146,44 € |

Bei vollständiger Übertragung kann das Guthaben nach der März-Zahlung wieder wachsen. So lässt sich auch der spätere Engpass von 1.142,64 € im August mit einer kleineren Anfangsreserve überbrücken. Das Modell unterstellt einen Ausgleich innerhalb des Monats ohne Kredit, Zinsen oder Anpassungen der Ansprüche an das Vermögen. Es sagt nichts über das tatsächliche Sparverhalten oder die Reihenfolge der Abbuchungen aus. Der [OECD-Indikator zur finanziellen Unsicherheit](https://www.oecd.org/en/publications/society-at-a-glance-2024_918d8db3-en/full-report/income-poverty_53d4eac1.html) bezieht liquide Mittel auf eine relative Einkommensgrenze und drei Monate. Die hier berechnete Größe ist ein eigener Test auf Deckung des Modellbedarfs entlang eines vorgegebenen Zahlungswegs.

### Warum der Stand vor Januar wichtig ist

Im separaten Panel mit beiden angenommenen Betriebsreaktionen rechnen wir 4.608 gepaarte Profile von Alleinerziehenden bei 550 € Warmmiete und vollständiger Übertragung. Die Werte beziehen sich auf die Welt mit Lohnuntergrenze. Das feste Guthaben von 500 € ist eine frei gewählte Vergleichsgröße. Wir berechnen den Mindestbetrag zuerst für jedes Profil und mitteln anschließend.

| Zahlungsszenario | Mittlere nötige Anfangsreserve | Anteil über 500 € |
|---|---:|---:|
| Sofortige vollständige Zahlung | 0,00 € | 0,00 % |
| Neuanträge mit Wartezeit | 1.045,95 € | 72,48 % |
| Gestaffelter Bestand | 570,09 € | 43,84 % |
| Spätere Antragstellung | 1.643,92 € | 83,79 % |
| Feste Bezugsquoten | 3.443,73 € | 82,53 % |
| Kein Bezug der drei Leistungen | 6.534,55 € | 95,31 % |

In der Bestandsvariante laufen zu Beginn schon Bewilligungen. Die Restlaufzeiten sind verteilt. Die Neuantragsvariante erzeugt bei zeitgleichem Anspruchsbeginn gemeinsame Wartezeiten. Welche Variante näher an der damaligen Praxis liegt, lässt sich ohne Startbestände, Antragsdaten und Zahlungszeitpunkte nicht sagen. Für laufende Wohngeldbescheide ist die [rechtliche Fortschreibung noch unvollständig](Leistungsverlauf.md). Die Quoten sind Szenarioannahmen. Eine empirische Messung der tatsächlichen Inanspruchnahme steht aus.

## Warum der Ort eines Schocks zählt

Der [Schocktest](Schocktest.md) kreuzt acht Regionen und acht Branchen über fünf aufeinanderfolgende Fenster zu je 27 Monaten. In der Variante mit zusätzlichen zeitlichen und gemeinsamen Störungen bestehen 3.195 von 5.000 Verläufen die Vorprüfung. Die anderen 1.805 erhalten ein Veto.

- **Fehlalarme im Gruppenvergleich.** Bei einem wahren Kontrast von null meldet die reine Branchenrechnung in 1.335 der 3.195 zugelassenen Fälle eine Abweichung. Bei gemeinsamer Betrachtung von Branchen und Regionen sind es 222. Ein allen gemeinsamer Schock bleibt in der Streuung zwischen Gruppen schwer erkennbar.
- **Richtung der Wirkung.** Hier zählen alle 5.000 Läufe einschließlich Vetos. Die Zeitkorrektur erkennt bei ±20 € zulässigem Trend und 0 bis 30 € Übertragung eine Wirkung von +40 € in 2.008 Läufen. Das vorsichtigere Verfahren, das zwei zeitliche Annahmen und eine gemeinsame Streuung bis 12 € berücksichtigt, erkennt sie in 72 Läufen.
- **Unbemerkter Bruch.** Ein zusätzlicher Trend von +35 € bei Nullwirkung verletzt die enge Annahme. Er erzeugt bei der Zeitkorrektur 1.339 Fehlalarme und im vorsichtigeren Verfahren 15. Verteilt sich die Veränderung mit demselben Mittel auf vier von acht Regionen, sinken die Zahlen auf einen bzw. keinen Fehlalarm. Der Bruch fällt nun durch die größere Streuung auf. Eine beobachtete Null ist keine Garantie.

Die Zeitkorrektur kennt die eingebaute zeitliche Abhängigkeit. Bei einer zulässigen Trendabweichung von ±80 € lassen alle Verfahren die Richtung in sämtlichen getesteten Szenarien offen. Es fehlen insbesondere eine unabhängige Chronik konkurrierender Ereignisse in beiden Märkten, belegte Trendgrenzen und historische Vergleichsdaten.

## Wiederholen und die Offline-Ansicht öffnen

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek arbeiten. Bei geändertem Schockversuch einen frischen Ausgabeordner verwenden.

```sh
M=pilot.pruefungen.lohn2015.ruecktest.simulation
V=output/forschung/dynamik
python3 -B -m "$M.leistungsverlauf" --ausgabe "$V/leistungen"
python3 -B -m "$M.schocktest" --ausgabe "$V/schocks"
python3 -B -m "$M.dynamik" "$V"
python3 -B -m unittest pilot.test_leistungsverlauf2015 pilot.test_schocktest2015 pilot.test_dynamik2015
```

Die erzeugte Datei `Dynamik.html` funktioniert offline. Im ersten Abschnitt sind die Monate anklickbar. Die Übersicht der Buchungen zeigt auch am Stichtag offene Zahlungen. Im zweiten Abschnitt lassen sich die vier Umgebungen, neun Zielwelten und zwei Trendgrenzen vergleichen. Auswahl und Versuchsplan stehen unter `schocks`. Die Prüfsummen dienen zur Kontrolle der Zuordnung. Eine unabhängige Registrierung und eine empirische Freigabe fehlen weiterhin.
