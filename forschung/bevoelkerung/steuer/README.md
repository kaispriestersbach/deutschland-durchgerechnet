# Wie die Auswahl der Haushalte die Transferrechnung verändert

**Interne Gegenrechnung für [#92](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/92) und [#81](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/81) · 23. Dezember 2026**

Bisher schloss die Transferrechnung einen Haushalt aus, wenn die EVS den Betrag für ALG II und Sozialgeld in seiner Gruppe nicht auswies. Das betraf auch Haushalte, deren modellierter Anspruch bei jedem möglichen Betrag null bleibt. Für das oberste Einkommensfünftel fehlte dadurch der gesamte Vergleich.

Die neue Rechnung erreicht **68,97 % des ursprünglichen Modellgewichts** gegenüber 40,40 % bisher. Für weitere 17,58 % weisen wir Grenzen aus. Die höhere Abdeckung verändert die Zusammensetzung erheblich. Die Beträge gelten für synthetische Haushalte aus dem jeweiligen Ausschnitt. Die Modellgewichte sind keine Fallzahlen.

[Haushalte](ergebnisse/haushalte.csv) · [Vergleiche aller sieben Ausschnitte](ergebnisse/vergleich.csv) · [Ergebnisse je Profil](ergebnisse/transfer.csv) · [Abweichungen zur EVS](ergebnisse/kontrolle.csv) · [Prüfprogramm](pruefen.py)

## Wie viel die feinere Gliederung erklärt

Die [bisherige Bevölkerung](../Methode.md) hält 267 Profile aus 35 Gruppen fest. Der neue Aufruf `bevoelkerung.steuer.modell.fein()` liefert 303 Teilprofile mit Rückverweis auf diese 267 Ursprünge. Für Alleinlebende werden Frauen und Männer innerhalb jeder Einkommensklasse getrennt. Bei Familien fließen zusätzlich die veröffentlichten Einkommen und Zahlungen nach Kinderzahl ein. Die Unterteilung ändert keine Summe der ursprünglichen Gewichte. Es gibt keine zusätzlichen Befragten.

Wir vergleichen die neu gebildeten Gruppen mit den Übersichten 1.5 und 1.6 aus [Destatis, EVS 2018, Heft 4](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Publikationen/Downloads-Konsumausgaben/evs-einnahmen-ausgaben-privater-haushalte-2152604189004.pdf?__blob=publicationFile&v=4#page=29). Dafür unterscheiden wir alleinlebende Frauen und Männer, Alleinerziehende mit einem oder mindestens zwei Kindern sowie Paare mit einem, zwei oder mindestens drei Kindern. Jede der sieben Gruppen zählt bei der Mittelung gleich. Die Zielwerte stammen aus derselben Erhebung. Die Kontrolle zeigt, wie viel Information aus den Tabellen erhalten bleibt. Sie kann keine individuelle Beziehung zwischen Verdienst und Leistungsbezug bestätigen.

| Mittlere absolute Abweichung vom veröffentlichten Gruppenmittel, Euro je Monat | Bisher | Verfeinert |
|---|---:|---:|
| Erwerbseinkommen | 321,61 | 98,52 |
| Öffentliche Transfers insgesamt | 152,41 | 16,88 |
| Kindergeld einschließlich Kinderzuschlag | 97,83 | 6,26 |
| Haushaltseinkommen brutto | 188,23 | 124,02 |
| Haushaltseinkommen netto | 64,08 | 61,41 |
| Einnahmen aus Vermögen einschließlich unterstellter Mieten | 30,07 | 20,20 |

Beim Nettoeinkommen bleibt der Fortschritt klein. Bei Paaren mit mindestens drei Kindern steigt der Abstand sogar von 266 auf 293 € monatlich. Unterdrückte Gruppen fehlen teilweise. In der Kontrolltabelle stehen daher nutzbare Masse und EVS-Gewicht nebeneinander. Die eingeschränkt beobachteten ALG-II-Beträge vergleichen wir nur zur Diagnose. Für die früher zusammengefassten Alleinlebenden nutzt schon die Spalte Alt die neue Zuordnung zu Frauen und Männern, jedoch die alten Einkommenswerte.

Als zeitlich getrennte Gegenprobe vergleichen wir die [Haushaltstypen mit der EVS-Feinanschreibung 2023](ergebnisse/zeitvergleich.csv). Paare ohne Kinder haben 28,85 % Modellgewicht gegenüber 27,39 % in dieser [Destatis-Tabelle](../../machbarkeit/evs2023/README.md). Andere Erhebungsjahre und Stichproben erlauben keine direkte Ersetzung der Gewichte. Beträge bleiben in Euro von 2018, die [R2-Regeln](../../programmauftrag/r2/abgleich/Methode.md) folgen dem Vergleich für 2025.

## Wer neu hinzukommt

| Ursprüngliches Einkommensfünftel | Steuerrechnung | Transfer bisher | Transfer erweitert |
|---|---:|---:|---:|
| 1 · niedrigstes | 95,80 % | 95,80 % | 95,80 % |
| 2 | 90,65 % | 46,25 % | 59,66 % |
| 3 | 91,13 % | 41,62 % | 46,50 % |
| 4 | 85,65 % | 18,31 % | 72,53 % |
| 5 · höchstes | 71,25 % | 0,00 % | 70,34 % |

Jede Zahl beschreibt den auswertbaren Anteil **innerhalb** des Fünftels. Zwei ursprüngliche [Haushaltsnettodezile](../ergebnisse/raenge.csv) bilden ein Fünftel. Teilgewichte bei Grenzfällen werden proportional übernommen. Die Einteilung bleibt auch nach einer Verfeinerung fest. Sie berücksichtigt keine Bedarfsgewichte.

- 96 Ursprungsprofile ergeben 124 Teilprofile mit derselben bisherigen Auswahl.
- 6,86 Prozentpunkte kommen hinzu, weil in der feineren Tabelle ein Strich ausdrücklich für nichts vorhanden steht. Ein Schrägstrich bleibt unbekannt.
- 21,71 Prozentpunkte kommen hinzu, weil selbst beim höchstmöglichen alten ALG-II-Betrag sämtliche neu berechneten Ansprüche null sind. Das gilt jeweils für Referenz und Reform, beide Leistungswege und alle sieben Ausschnitte.
- Die gemeinsame Punktschätzung umfasst damit 178 Teilprofile aus 145 Ursprüngen. Bei weiteren 18 Teilprofilen kann der Betrag relevant sein. Zusammen lässt sich für 86,55 % ein Bereich angeben. Die restlichen Fälle scheitern unter anderem an unbekannter Steuereinheit, fehlenden Einkommensbestandteilen oder nicht unterstützter Haushaltsgröße. [Alle Ausfallgründe](ergebnisse/auswahl.csv).

## Was sich am Ergebnis ändert

Gewichtete Änderung in Euro je Modellhaushalt und Jahr vor zusätzlicher Finanzierung. Der Weg »Vorrang« berücksichtigt die modellierte Wahl zwischen Bürgergeld und Wohngeld mit Kinderzuschlag einschließlich der jeweiligen Programmannahmen. »Vollbezug« modelliert nur den Bürgergeldantrag. Die Steuerrechnung mit festgehaltenen Transfers verwendet weiterhin 86,90 % des Gewichts.

| Ausschnitt, jeweils Vorrang | Bisher | Gleiche Auswahl, feinere Werte | Erweiterte Auswahl |
|---|---:|---:|---:|
| AfD | 220 | 246 | 1.709 |
| BSW | 1.719 | 1.752 | 3.119 |
| CDU/CSU | 201 | 196 | 853 |
| FDP | −42 | −17 | 1.250 |
| Grüne | 113 | 95 | 215 |
| Linke | 3.863 | 3.878 | 3.240 |
| SPD | 129 | 112 | 351 |

**Die letzte Spalte verändert den Nenner.** Bei der FDP verändert die Verfeinerung den Jahresbetrag um rund 25 €, die neue Auswahl anschließend um rund 1.267 €. Bei der Union im Weg Vollbezug lauten die drei Werte −32,61 €, −19,83 € und +728,95 €. Die höheren Mittel spiegeln vor allem die zusätzlichen Haushalte mit höheren Einkommen wider. Aus ihnen folgt keine Entlastungsprognose für Deutschland oder Rangfolge der Programme.

Beim Weglassen jeweils eines Ursprungsprofils gab es vorher vier Vorzeichenwechsel über beide Transferwege und sieben Ausschnitte. Bei Verfeinerung allein sind es zehn. Nach Erweiterung gibt es keinen, auch beim Weglassen einer ganzen Kombination aus Typ und Einkommensklasse. Das größte Ursprungsgewicht sinkt durch die breitere Auswahl von 12,47 auf 7,33 %. Das ist ein Einflussmaß für diese Modellrechnung. Annahmen zu Vermögen, Erwerbsverteilung, zeitlicher Fortschreibung und tatsächlicher Inanspruchnahme bleiben zu prüfen. [Einzelne Vorzeichenwechsel](ergebnisse/wechsel.csv).

## Daten und Verfahren

- **Quelle.** Statistisches Bundesamt, Fachserie 15, Heft 4, EVS 2018, korrigierte Ausgabe, Tabellen 6.2–6.3, 6.5–6.7 und 6.11–6.14, Zeilen 1, 2, 3, 8, 11, 17, 19, 35 und 43. [72 Untergruppen](untergruppen.csv) und [sieben Randwerte](vergleich.csv) mit Seitenzahlen. »Kapital« ist Zeile 8, keine steuerliche Bemessungsgrundlage. Die zweite Probe ignoriert geklammerte Werte der neuen Untertabellen. Frühere Eingaben aus #92 bleiben fest.
- **Zuordnung.** Die Gewichte der Alleinlebenden werden nach größten Resten geteilt. Bei veröffentlichten ALG-II-Mitteln beider Untergruppen folgt die zugeordnete Empfängermasse deren Zahlungsvolumen. Innerhalb des jeweiligen Bezugsstatus unterstellen wir dieselbe Aufteilung über die Vermögensprofile. Die Kindergewichte bleiben wie in #92. Wo mindestens zwei Untergruppen einen Wert ausweisen, verschieben wir beide bzw. alle verfügbaren Mittel um denselben gerundeten Betrag zum bisherigen gewichteten Klassenmittel. Sonst bleibt der alte Ansatz bestehen. Unterdrückte Zahlbeträge werden nicht aus Resten rückgerechnet.
- **Konsistenz.** Kindergeld und zugeordnete Grundsicherung sind bereits im öffentlichen Gesamtbetrag enthalten. Sie bilden individuelle Untergrenzen, der Rest wird innerhalb der Untergruppe ausgeglichen. Wenn alle Bestandteile vorliegen, folgt das Brutto aus Erwerb, Vermögenseinnahmen, öffentlichen Zahlungen und dem bisherigen sonstigen Brutto. Die ursprünglichen Klassenmittel weichen durch Rundung um weniger als einen Euro ab. Der Nettoansatz wird separat kalibriert. Die Einkommen bleiben synthetische Mittel.
- **Fehlende Zahlung.** Der alte ALG-II-Anteil liegt im Modell zwischen null und öffentlicher Zahlung abzüglich des bekannten Kindergeldmittels. Mit steigendem Anteil fällt das sonstige anrechenbare Einkommen. Bürgergeld, Wohngeld, Kinderzuschlag und das Maximum der Alternativen können bei den hier festen Regeln nur steigen oder gleich bleiben. Die Differenz beider Welten kann sich in beide Richtungen bewegen. Für die äußeren Grenzen prüfen wir Abschnitte von höchstens 10 € monatlich. Pro Abschnitt kombinieren wir den kleinsten Reformanspruch mit dem größten Referenzanspruch und umgekehrt. Die Extrema je Profil werden gewichtet und nach außen gerundet. Das sind konservative Grenzen allein für diesen fehlenden Eingangswert, keine Konfidenzintervalle.
- **Reproduktion.** Im Projektstamm prüft `python3 -B forschung/bevoelkerung/steuer/pruefen.py` acht Ergebnistabellen. Die Option `--schreiben` erneuert diese. [quelle.py](quelle.py) vergleicht mit dem angegebenen lokalen Original-PDF über dessen SHA-256 und pdftotext. Die Haushaltstabelle enthält monatliche Euro und Vermögensbestände in Euro. Die Transferdatei enthält Jahrescent. Der bisherige R2-Abgleich und der separate Simulationsentwurf bleiben als Vergleich erhalten.
