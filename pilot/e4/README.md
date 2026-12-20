# E4 · Wie wirkt sich die Wahl der Armutsgrenze aus?

[Auftrag #20](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/20) · [Prüfplan und Handwerte](plan.json) · [Kunstfälle](faelle.json) · [Rechnung](pruefen.py) · [Tests](../test_e4.py)

**Ergebnis der technischen Probe vom 20.12.2026.** Für zehn erfundene Haushalte ergeben sich 18 Personen-Gewichtseinheiten. Davon liegen anfangs vier unter der Armutsgefährdungsschwelle. Im Folgejahr sind es sieben unter der neu berechneten Schwelle und vier unter der preisbereinigt festen Schwelle. Selbst bei gleicher Zahl sind andere Haushalte betroffen. Alle Beträge und Preisannahmen der Probe sind erfunden. Eine Hochrechnung für Deutschland ist gesperrt.

## Was angezeigt werden darf

| Herkunft und Gruppe | Zulässige Ausgabe | Grenze |
|---|---|---|
| [E2](../e2/README.md) N-A-T, N-A-V | Technische Monatsquantile P10, P50 und P90 in Cent je Haushalt im Dezember 2024 | Kein Verlauf, keine Armutsquote und keine Zusammenfassung der beiden Zellen |
| E2 N-F-T, N-F-V, S-A-T, S-A-V, S-F-T, S-F-V | Ausschließlich Sperrgründe | Keine Quantile oder Zahlen zur Abweichung im E4-Bericht. Prüfdiagnosen stehen in E2. |
| E4 alle, unter und ab dem Ausgangsmedian | Jahresquantile, reale Veränderungen und Armutsgefährdung als getrenntes Rechenbeispiel | Feste Kunstpopulation ohne Verbindung zu E2 oder E3 |
| [E1](../e1/README.md) und [E3](../e3/README.md) | Öffentliche Messwerte mit Zeitbezug und Einheit | Keine Kalibrierung, externe Prüfung oder Verknüpfung von Fällen |
| Empfänger, Ausgaben, Verteilung, Gewinne und Verluste, Armutsgefährdung, Wohnkosten nach E2-Gruppe | Keine eigene empirische Zahl | Kein Mikrodatenzugang und keine Freigabe |

E2 übergibt die beiden bestandenen Gruppen ohne Kennungen. In N-A-T stimmen alle drei Quantile mit den künstlichen Prüfbeträgen überein. In N-A-V weicht P10 um 10 € ab, genau an der Grenze des [E2-Prüfplans](../e2/plan.json). Beide Zellanteile haben null Basispunkte Fehler. E4 kontrolliert die Quantile mit dem Rangverfahren und übernimmt jede Sperre. Eine nicht beobachtete Kombination wie S-F-V bleibt leer.

## Das Jahresbeispiel nachrechnen

Die an [Destatis](https://www.destatis.de/Europa/DE/Thema/Bevoelkerung-Arbeit-Soziales/Soziales-Lebensbedingungen/Armutsgefaehrdung-Definition.html) angelehnte Rechnung teilt das verfügbare Jahreseinkommen nach Transfers durch die modifizierte OECD-Skala. Die erste erwachsene Person zählt 1, jede weitere Person ab 14 Jahren 0,5 und jüngere Kinder 0,3. Jedes Mitglied erhält rechnerisch dasselbe Äquivalenzeinkommen. Für die Verteilung zählt dann jede Person mit dem Haushaltsgewicht. Die Skala dient nur zur Umrechnung des Einkommens.

Die Tabelle zeigt **Euro pro Person und Jahr nach dieser Umrechnung**. Die Eingaben sind dagegen ganze Cent pro Haushalt. Beispiel M02 mit einem achtjährigen Kind hat im Ausgangsjahr 14.300 € / 1,3 = 11.000 €. M04 hat ein 14-jähriges Kind und damit den Divisor 1,5. Im Folgejahr sind alle ein Jahr älter.

| Fall | Personen × Gewicht | 2024 | 2025 | Veränderung in Preisen von 2024 | Unter welcher Grenze? |
|---|---:|---:|---:|---:|---|
| M01 | 1 × 2 | 9.000 | 9.900 | 0 | alle drei |
| M02 | 2 × 1 | 11.000 | 13.200 | +1.000 | Basis, beweglich |
| M03 | 1 × 1 | 12.000 | 13.750 | +500 | beweglich |
| M04 | 2 × 1 | 13.500 | 12.650 | −2.000 | beweglich, fest |
| M05 | 1 × 1 | 16.000 | 25.300 | +7.000 | keine |
| M06 | 2 × 1 | 20.000 | 24.200 | +2.000 | keine |
| M07 | 1 × 1 | 21.000 | 22.000 | −1.000 | keine |
| M08 | 2 × 1 | 24.000 | 26.400 | 0 | keine |
| M09 | 1 × 1 | 30.000 | 31.900 | −1.000 | keine |
| M10 | 2 × 2 | 40.000 | 44.000 | 0 | keine |

**Quantile.** Die technische Konvention wählt den kleinsten Betrag, bei dem der kumulierte Gewichtsanteil das gewünschte Quantil erreicht. Eine zweite Rechnung wiederholt die Beträge mit ihrer ganzzahligen Personenmasse und liest die aufgerundete Rangposition ab. Die Ränge 2, 9 und 17 liefern 2024 die Werte 9.000, 20.000 und 40.000 €. 2025 sind es nach neuer Sortierung 9.900, 24.200 und 44.000 €. Die Quantile der Veränderung werden aus den paarweisen Differenzen ermittelt.

**Grenzen.** Strikt unter 60 % des Medians der gesamten Kunstpopulation bedeutet 2024 unter 12.000 € und 2025 unter 14.520 €. Die alternative feste Schwelle wahrt die Kaufkraft des Ausgangsjahres. [Eurostat, Abschnitt 7](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=EU_statistics_on_income_and_living_conditions_%28EU-SILC%29_methodology_-_monetary_poverty) verwendet dafür jährliche harmonisierte Verbraucherpreisindizes. Hier sind 100 und 110 frei gesetzte Testwerte. Die feste Grenze beträgt damit 12.000 × 110 / 100 = 13.200 €. M03 liegt genau auf der Ausgangsgrenze und M02 genau auf der festen Folgegrenze. Beide zählen beim jeweiligen Vergleich nicht als gefährdet. Der Bericht weist die Quoten exakt als Paar aus Zähler und Nenner aus.

**Ausgangsgruppen.** Für Gewinne und Verluste wird der Folgebetrag mit 100 / 110 auf Basispreise zurückgerechnet und der Ausgangsbetrag abgezogen. M07 verliert trotz nominalen Zuwachses real 1.000 €. M05 und M07 wechseln die Rangfolge, bleiben aber in ihren ursprünglichen Gruppen. Die Schwellen sind für beide Gruppen identisch.

| Ausgangslage | Gewinn | Gleich | Verlust | Gefährdet Basis | Beweglich | Fest |
|---|---:|---:|---:|---:|---:|---:|
| Unter 20.000 € | 4 | 2 | 2 | 4/8 | 7/8 | 4/8 |
| Ab 20.000 € | 2 | 6 | 2 | 0/10 | 0/10 | 0/10 |
| Insgesamt | 6 | 8 | 4 | 4/18 | 7/18 | 4/18 |

## Prüfgrenzen und offene Nachweise

Der über SHA-256 gebundene E4-Plan verlangt exakte Übereinstimmung mit den Handwerten. In jeder Modellgruppe müssen mindestens drei verschiedene Haushalte vertreten sein, die effektive Fallzahl muss mindestens drei erreichen und ein Haushalt darf höchstens die Hälfte des Personengewichts tragen. Für die effektive Fallzahl wird wie in E2 die quadrierte Summe der Gewichte durch die Summe ihrer Quadrate geteilt. Hier zählt je Haushalt sein gesamter Beitrag zur Personenmasse. Das begrenzt die Gewichtskonzentration. Alle drei geprüften Gruppen bestehen. Diese Grenzen dienen ausschließlich den erfundenen Testfällen.

Die Handwerte waren bei der Entwicklung bekannt. Null Abweichung im Kunstfall sagt nichts über empirische Genauigkeit aus. Stichprobenunsicherheit und externe Prüfung bleiben für jede Gruppe offen (`null`). Die [P10-Matrix](../../forschung/p10/matrix.json) enthält für STRUKTUR und WOHNEN noch keine empirische Toleranz oder Mindestdifferenz. Beides bleibt unbestimmt. Das Programm hat keinen Schalter für eine Hochrechnung.

Zwei veröffentlichte Vergleichswerte sind bereits bekannt und für eine spätere unabhängige Prüfung daher hier ausgeschlossen.

- [Destatis PM 147 vom 10.04.2024](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/04/PD24_147_63.html) meldet im EU-SILC-Erstergebnis 2023 für das Einkommensjahr 2022 eine Armutsgefährdungsquote von 14,3 %. Ein Vergleich mit der künstlichen Quote wäre unbegründet.
- [Destatis PM 373, Länderübersicht und Anspruch](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/09/PD24_373_22311.html) nennt 1.173.550 Wohngeldhaushalte zum 31.12.2023, 297 € Monatsanspruch im Mittel nur für reine Wohngeldhaushalte und 4.317,1 Mio. € Jahresausgaben laut BMWSB. Stichtagsbestand, Teilgruppe und Zahlungsjahr bleiben getrennt.

Für eine spätere empirische Auswertung sind vor der Sichtung unbenutzte Referenzen festzulegen. Empfängerbestände erfordern dieselbe Haushaltsdefinition und denselben Stichtag, Ausgaben dasselbe Zahlungsjahr einschließlich Nachzahlungen und Verteilungen dieselbe Abgrenzung von Personen, Einkommen und Zeitraum. Für Jahresausgaben ist ein eigener Prüfplan erforderlich. Je Kennzahl und Gruppe fehlen Stichprobenintervalle unter Berücksichtigung des Erhebungsdesigns, begründete Fehlergrenzen, ausreichende gemeinsame Beobachtungen, ein Vergleich mit der Vorperiodenfortschreibung und eine unabhängige Entscheidung. Bis dahin bleibt jeder dieser Ausgabepfade gesperrt.

## Offline ausführen

Im Projektstamm ab Python 3.9 mit der Standardbibliothek.

```sh
python3 -B pilot/e4/pruefen.py
python3 -B pilot/e4/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_e4.py'
```

`from pilot.e4.pruefen import bericht, pruefe` und `d = pruefe(bericht())` liefern die geprüften Bereiche `e2`, `modell`, `referenzen` und `empirisch`. Änderungen oder zusätzliche Ausgabefelder scheitern beim Vergleich mit der vollständigen Neuberechnung. Die Prüfung kontrolliert die technische Wiederholbarkeit. Eine fachliche Abnahme steht aus.
