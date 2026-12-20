# F2 · Wie gut trafen die Erwartungen zum Wohngeld 2023?

[Auftrag #22](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/22) · [P10](../../forschung/p10/matrix.json) · [E4](../e4/README.md) · [Rechnung](pruefen.py) · [Tests](../test_f2.py)

**F2.1 vom 20.12.2026.** Die Arbeitsannahme eines unveränderten Bestands unterschätzt die Zahl der beziehenden Haushalte deutlich. Der Bundeshaushalt überschätzt die Ausgaben im betrachteten Titel. Für eine unabhängige Prüfung des Projektmodells fehlen eine archivierte Prognose mit passenden Zielgrößen und vorab festgelegte Toleranzen. Die Ergebnisse beschreiben Abstände und erlauben keine kausale Zurechnung.

## Was bis Ende 2022 bekannt war

Der Informationsschluss aus P10 ist der 31.12.2022. Die [Destatis-Mitteilung 514 vom 05.12.2022](https://www.destatis.de/DE/Presse/Pressemitteilungen/2022/12/PD22_514_22311.html) belegt den Stand **Ende 2021**. Die Regel für diese rückblickend konstruierte Referenz hält jeden damals belegten Wert unverändert bis 2023. Sie war seinerzeit keine abgegebene Projektprognose.

Der [Fraktionsentwurf vom 11.10.2022, BT 20/3936, S. 66–68](https://dserver.bundestag.de/btd/20/039/2003936.pdf#page=66) dokumentiert die IW-Simulation auf Basis der fortgeschriebenen EVS 2018. Die Tabelle zählt 600.000 Haushalte mit Bezug auch ohne Reform, 1.040.000 durch die Einkommensgrenze hinzukommende und 380.000 aus SGB II oder XII wechselnde Haushalte. Sie ergibt 2.020.000 Begünstigte im Reformjahr. Nur für die erste Gruppe stehen **180 € ohne und 370 € mit Reform** im Monatsdurchschnitt. Beide Beträge sind Modellwerte. Auch die 3.700 Mio. € zusätzlichen Wohngeldausgaben und die über mehrere Leistungen saldierten 3.039 Mio. € bezeichnen Änderungen gegenüber einer hypothetischen Welt ohne Reform. Sie taugen weder als Jahresausgaben noch als Vergleich mit deren beobachteter Veränderung.

## Gleich definierte Messwerte

[Q16, Destatis 373 vom 30.09.2024](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/09/PD24_373_22311.html) liefert den Jahresendbestand, die Monatsansprüche und die Jahresausgaben 2023. Beim absoluten relativen Fehler teilen wir den Betrag der Differenz zwischen Fortschreibung und Beobachtung durch die Beobachtung. Bei null bleibt das Ergebnis offen. Das Vorzeichen der separaten Differenz im JSON entspricht Ansatz minus Ist. Geldbeträge der Jahresausgaben stehen dort in Tausend Euro.

| Deutschland | Ende 2021 bzw. Jahr 2021 | Ende 2022 bzw. Jahr 2022, erst rückblickend | 2023 | Fehler ab 2021 | Fehler ab 2022, nur rückblickend |
|---|---:|---:|---:|---:|---:|
| Haushalte insgesamt am 31.12. | 595.290 | 651.825 | 1.173.550 | 49,27 % | 44,46 % |
| Monatsanspruch reine Haushalte | 192 € | 191 € | 297 € | 35,35 % | 35,69 % |
| Monatsanspruch Teilhaushalte | 177 € | 177 € | 247 € | 28,34 % | 28,34 % |
| Im Kalenderjahr gezahlt, Bund und Länder in Mio. € | 1.405,8 | 1.825,0 | 4.317,1 | 67,44 % | 57,73 % |

Die ersten beiden Zeilen entsprechen den Größen aus P10. Die anderen dienen der Kontrolle von Bezugsgruppe und Zeitraum. Jahresende und Kassenjahr werden getrennt ausgewertet. Das Produkt aus Bestand, Durchschnitt und zwölf Monaten wäre keine Jahresausgabe.

Die späteren [Bestandsreihen nach Haushaltsart](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Wohngeld/Tabellen/08-zv-wgh-insg-ab2005.html?view=main%5BPrint%5D) zeigen Ende 2023 1.148.095 reine Haushalte, in denen alle Mitglieder anspruchsberechtigt sind, und 25.455 Teilhaushalte. Ende 2022 waren es 630.965 und 20.860. Die Fallzahlen sind auf Vielfache von fünf gerundet. Der gerundete Anteil von 98 % aus Q16 ersetzt keine Zählung. Q16 nennt Zuwächse von 106 bzw. 70 € gegenüber 2022. Daraus folgen die beiden Vorjahresansprüche. Den Jahreswert 2022 belegt die [Ausgabenreihe](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Wohngeld/Tabellen/02-zv-bl-ausg-insg.html). Für diese Fassungen fehlt ein Beleg der Verfügbarkeit am 31.12.2022. Die strikte Fortschreibung sperrt sie.

## Zwei unterschiedliche Vergleiche

**Begünstigte.** Der [Bericht der Bundesregierung vom 08.10.2025, BT 21/2170, S. 151–152](https://dserver.bundestag.de/btd/21/021/2102170.pdf#page=152) stellt rund zwei Millionen simulierte Haushalte dem Bestand Ende 2023 gegenüber. Der rechnerische Abstand beträgt 826.450 Haushalte, 41,32 % der gerundeten Angabe oder 70,42 % des beobachteten Bestands. Mit dem Tabellenwert wären es 846.450. Der Entwurf belegt für die Begünstigten im Jahr keine identische Abgrenzung als Stichtagsbestand. Aus dem Abstand lässt sich deshalb auch keine Nichtabrufquote berechnen. Die Bundesregierung nennt selektive Antragstellung als mögliche Erklärung für einen höheren durchschnittlichen Anspruch als in ihrer Simulation. Ein Vergleich von 370 € mit 297 € verwechselte die bisherige Gruppe mit allen reinen Haushalten einschließlich Neuzugängen.

**Bundestitel.** Der [Bundestag vom 22.11.2022](https://www.bundestag.de/dokumente/textarchiv/2022/kw47-de-wohnen-stadtentwicklung-bauwesen-918140) nennt für 2023 ein Soll von 2.900 Mio. € gegenüber 895 Mio. € Soll 2022. [Einzelplan 25, Kapitel 2501, Titel 632 01, S. 9](https://www.bundeshaushalt.de/static/daten/2023/soll/epl25.pdf#page=9) enthält auch den Heizkostenzuschuss. Das [Ist 2023 in der Vergleichsspalte des Entwurfs 2025, S. 10](https://www.bundeshaushalt.de/static/daten/2025/soll/draft/epl25.pdf#page=10) beträgt 2.363,962 Mio. €. Der Plan liegt um 536,038 Mio. € darüber. Sein Fehler von 22,68 % fällt um 39,46 Prozentpunkte geringer aus als beim unveränderten Vorjahressoll mit 62,14 %. Das erst später belegte [Ist 2022, Einzelplan 2024, S. 10](https://www.bundeshaushalt.de/static/daten/2024/soll/epl25.pdf#page=10) von 1.042,929 Mio. € ergäbe 55,88 %. Dieser Vergleich prüft allein den Bundesansatz. Die zusätzliche Leistung und die Erstattung zwischen Ländern und Bund schließen eine einfache Verdopplung für Q16 aus.

## Welche Mechanismen sich unterscheiden lassen

| Kanal | Beleg und Gegenprobe | Offene Zuordnung |
|---|---|---|
| Recht | [BGBl. I 2022 S. 2160–2161, Ausgabe 08.12.2022, Archivkopie](https://fluechtlingsrat-berlin.de/wp-content/uploads/bgbl_wohngeldplusgesetz.pdf#page=2) und [§ 12 Abs. 6–7 WoGG](https://www.gesetze-im-internet.de/wogg/__12.html). Ab Januar 2023 ergeben für eine Person 14,40 € CO₂-Anteil und 96 € Zusatz zusammen 110,40 € Heizbetrag. Die Klimakomponente hebt die Mietobergrenze um 19,20 €. | Das sind Rechengrößen. Für den Leistungsunterschied dieselben Haushalte mit beiden Rechtsständen, Miete, Einkommen und Ausschlüssen rechnen. |
| Vollzug | [Pankow am 12.12.2023](https://www.berlin.de/ba-pankow/politik-und-verwaltung/bezirksamt/cornelius-bechtler/artikel.1488980.php) meldet 10,4 Wochen Bearbeitungszeit gegenüber 14,4 in Berlin mit 8,9 bis 22,3 Wochen je Bezirk. [BT 21/2170 S. 156](https://dserver.bundestag.de/btd/21/021/2102170.pdf#page=156) dokumentiert Einarbeitung, Stau und uneinheitliche vorläufige Bescheide. | Antragsmonat, Bescheid, rückwirkenden Leistungszeitraum, statistischen Nachmeldeschluss und Zahlung getrennt beobachten. Die lokale Dauer liefert keine bundesweite Zahl fehlender Bewilligungen. |
| Parallele Leistungen | [BT 20/4230 S. 3](https://dserver.bundestag.de/btd/20/042/2004230.pdf#page=3) erwartet Wechsel mit Kinderzuschlag. [BT 21/2170 S. 157](https://dserver.bundestag.de/btd/21/021/2102170.pdf#page=157) berichtet nach Auslaufen des Moratoriums für Grundsicherungsbeziehende zum 30.06.2023 einen zweiten Antragsanstieg. | Übergänge vor und nach Juli getrennt von erstmaligen Anträgen auswerten. Überlappungen, Einmalzuschuss und Antragsstau verhindern eine einfache Subtraktion. |
| Preise | [Destatis 020 vom 16.01.2024](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/01/PD24_020_611.html) meldet für Dezember 3,7 % gegenüber Dezember 2022 und im Jahresmittel 5,9 %. 297 € / 1,037 ergeben 286,40 € in Preisen von Dezember 2022. 4.317,1 Mio. € / 1,059 ergeben 4.076,58 Mio. € in Preisen des Jahres 2022. | Eine allgemeine Kaufkraftrechnung hält weder die Haushaltszusammensetzung noch Mieten, Heizkosten und Einkommen fest. |

## Prüfen und weiterarbeiten

```sh
python3 -B pilot/f2/pruefen.py --json
python3 -B -m unittest discover -s pilot -p test_f2.py
```

Der Offline-Lauf ab Python 3.9 verwendet manuell übernommene öffentliche Angaben und prüft Q16 gegen die Referenz aus E4. Er ruft keine aktuellen Quellen ab. E3 und E4 kannten die Ergebnisse bereits. In F2 wird kein Parameter angepasst. Die externe Prüfung bleibt gesperrt. P10 enthält weder Toleranz noch Mindestgewinn. Beide nach Kenntnis der Resultate zu setzen, würde die Prüfung entwerten.

Für einen neuen Zeitraum sind vor Einsicht in die Zielwerte Modell, Datenfassungen, Fortschreibung, zulässige Fehler und Mindestgewinn zu hinterlegen. Dann unabhängige Prüfverbünde gegen Entwicklung und Kalibrierung abgleichen, Nachmeldungen und Leistungswechsel klären und je Kennzahl Referenzfehler minus Modellfehler sowie Modellfehler minus Toleranz ausweisen. Ein passender Fehlerwert allein identifiziert keinen Reformeffekt.
