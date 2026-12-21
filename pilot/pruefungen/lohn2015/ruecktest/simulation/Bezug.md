# Wie verändert Nichtbezug das Haushaltsbudget?

[Historische Standardfälle](Recht.md) · [Berechnung](bezug.py) · [Auswertung](recht.py) · [Gegenproben](../../../../test_bezug2015.py)

**Szenarioanalyse mit synthetischen Haushalten.** Wir untersuchen, wie empfindlich die simulierte Mindestlohnwirkung auf die Annahmen zum Bezug von ALG II einschließlich Sozialgeld, Wohngeld und Kinderzuschlag reagiert. Für diese Haushalte liegen keine beobachteten Anträge, Bescheide oder Zahlungseingänge vor. Die Kennzahl [P07 R7](../../../../../forschung/p07/messblaetter.json) bleibt gesperrt.

## Ausprobieren

Im Projektstamm mit Python ab 3.9 ausführen.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation --recht --ausgabe output/forschung/lohnlabor-bezug
python3 -B -m unittest pilot.test_bezug2015 pilot.test_recht2015
```

In `Simulation.html` oben „Historische Regeln 2015/16 und Leistungsbezug“ auswählen. Die Auswahl „Inanspruchnahme der Leistungen“ gilt für beide Welten und alle vier Balken. Die Vergleichstabelle hält Monat, Haushalt, Miete und Betriebsreaktion fest. Der Standard in der Ansicht ist der Versuch mit festen Quoten. „Vollständiger Bezug“ reproduziert die frühere Rechnung. Bei der Ausgangsmiete kommen im Standardlauf kaum verschiedene Leistungswege vor. Für die Kombination von Wohngeld und Kinderzuschlag im Januar 2016 bei Alleinerziehenden die Miete um 200 € senken.

## Woraus die Annahmen stammen

[Bruckmeier und Wiemers, Tabelle 2 und Abschnitt 4.1](https://ecomod.net/system/files/BruckmeierWiemers2017.pdf?cookies=1#page=12) vergleichen simulierte Berechtigungen und berichteten Bezug im SOEP für 2013. Die Nenner unterscheiden sich je Leistung. Die Studie betrachtet auch Überschneidungen und alternative Leistungswege. Abweichende Zusammensetzung, Fehler in den Einkommensangaben und unvollständig rekonstruierbare Berechtigungen begrenzen die Übertragung. Die Werte nach der Reform zu bestimmen und als Vorwissen einer Prognose von 2014 auszugeben, wäre unzulässig.

| Szenario | ALG II und Sozialgeld | Wohngeld | Kinderzuschlag |
|---|---:|---:|---:|
| Vollständiger Bezug | 100 % | 100 % | 100 % |
| Feste Quoten aus Tabelle 2 | 56,9 % | 13,4 % | 11,8 % |
| Betragstest, Anker für die festen Quoten | 631 € | 88 € | 242 € |
| Höherer Bezug | 66 % | 50 % | 50 % |
| Kein Bezug dieser Leistungen | 0 % | 0 % | 0 % |

Die höhere Variante kombiniert die oberen Bezugsanteile aus den in der [IAB-Übersicht, S. 16](https://doku.iab.de/forschungsbericht/2018/fb0918.pdf#page=16) genannten Spannweiten. Die Kombination ist frei gewählt. Die Szenarien ergeben kein Konfidenzintervall. Keines ist als repräsentative Schätzung für 2015/16 ausgewählt.

**Betragstest.** Die Motivation für einen Zusammenhang zwischen Höhe und Bezug liefern Abschnitt 4.1 der ersten Studie und die [Untersuchung zur endogenen Inanspruchnahme](https://microsimulation.pub/articles/00115). Wir wählen eine eigene, ungeschätzte Funktion. Für einen positiven monatlichen Anspruch x, den mittleren simulierten Anspruch a aus Tabelle 2 und die dortige feste Quote q als Anteil gilt

```text
p(x) = q · x / (q · x + (1 − q) · a)
```

Bei x = a gilt p = q. Verdoppelt sich x, verdoppelt sich das Verhältnis p/(1 − p). Die Kurve dient als Belastungstest. Die Studienmittel stammen aus anderen Haushaltsstrukturen. Insbesondere liegt der Anker von 242 € für den Kinderzuschlag oberhalb der bei einem Kind im Panel erreichbaren 140 €. Entsprechend liegt die Quote im Betragstest dort immer unter 11,8 %. Die Modellquoten werden auf ganze Promille gerundet. Ein Anspruch von null zählt nie zum Nenner.

## Von Ansprüchen zu Zahlungen

1. Die bestehende [Haushaltsrechnung](transfers.py) bestimmt die positiven Modellansprüche im jeweiligen Monat. Diese Auswahl bleibt unabhängig vom späteren Bezug. ALG II und vorrangige Leistungen schließen sich hier aus. Kindergeld fließt mit der bisherigen zeitlichen Zuordnung vollständig. Es gibt keinen automatischen Wechsel auf einen anderen Leistungsweg, keine Rückwirkung auf die Erwerbsverläufe und keine Fortschreibung von Bewilligungen.
2. Für jede Leistung gewichten wir volle Zahlung und Ausbleiben. Bei gemeinsamem Anspruch nehmen wir eine gemeinsame Zugangsschwelle an. Kinderzuschlag fließt in diesem Fall nur zusammen mit Wohngeld. Wir begrenzen seine Bezugswahrscheinlichkeit auf die des Wohngelds. Die drei möglichen Zustände sind beide Leistungen, nur Wohngeld oder keine der beiden. Das ist eine bewusste Vereinfachung des Antragsverhaltens. Bei alleinigem Anspruch bleibt der Kinderzuschlag separat möglich.
3. Je Zustand berechnen wir verfügbares Einkommen V aus Nettoverdienst, Kindergeld und Zahlungen sowie das Budget nach Warmmiete. Für den Anteil unter Bedarf zählen wir V < B, für die Lücke den positiven Teil von B − V, jeweils vor der Gewichtung. B ist der Modellbedarf einschließlich anerkannter Warmmiete. Diese soziale Kennzahl ist weder die gesetzliche Hilfebedürftigkeitsprüfung mit Freibeträgen noch eine relative Armutsquote. Die Lücke mitteln wir über alle Fälle, auch solche mit null Lücke.
4. Wir summieren mit den Wahrscheinlichkeiten über die möglichen Zahlungszustände. Eine erwartete Zahlung von 18,89 € bei 141 € Wohngeld und 13,4 % Bezug entsteht aus 141 € oder null. Der Haushalt erhält keine anteilige Auszahlung. Die erwarteten Bezugsfälle können Nachkommastellen haben. Die Zahl der Berechtigten zählt Profil-Lauf-Paare, keine unabhängigen Befragten. Beim Bezug zweier Leistungen taucht derselbe Fall in beiden Zeilen auf.
5. Die Reformwirkung vergleicht dieselben Erwerbsprofile mit und ohne Mindestlohn bei gleicher Bezugsregel. Der bedingte Erwartungswert wird ohne weitere Zufallsziehungen berechnet. Der Monte-Carlo-Standardfehler erfasst nur die Streuung der gepaarten Laufdifferenzen. Unsicherheit über die Quoten und das gemeinsame Verhalten ist damit nicht abgedeckt. Bei ungeklärten Abrechnungen bleibt die Gesamtwirkung gesperrt.

## Beispiel aus dem vollständigen Lauf

Januar 2016, alleinerziehend mit einem vierjährigen Kind, 550 € Warmmiete, Startwert 2015, 32 Läufe mit jeweils 1.152 Profilen. Wir vergleichen die monatliche Budgetänderung gegenüber dem Pfad ohne zusätzliche Lohnuntergrenze. In der letzten Spalte sinkt bei Bindung das Stundenangebot um 10 %. Bei einer Lohnlücke im bisherigen Hauptjob steigt das monatliche Austrittsrisiko um 0,7 Prozentpunkte.

| Annahme | Nur Lohnerhöhung | Beide Betriebsreaktionen |
|---|---:|---:|
| Vollständiger Bezug | +2,97 € | −5,84 € |
| Feste Quoten | +5,91 € | −10,00 € |
| Betragstest | +4,42 € | −7,27 € |
| Höherer Bezug | +5,85 € | −10,00 € |
| Kein Bezug dieser Leistungen | +12,84 € | −20,30 € |

Bei beiden Betriebsreaktionen mit Reform haben 2.666 der 36.864 Profil-Lauf-Paare einen modellierten Anspruch auf Wohngeld und Kinderzuschlag. Mit festen Quoten ergeben sich im Erwartungswert rund 357 Fälle mit Wohngeld, davon 315 auch mit Kinderzuschlag. Die übrigen 34.198 Paare fallen im Modell unter das SGB II. Wer eine Leistung schon ohne Reform nicht erhält, kann durch einen Lohnanstieg weniger davon verlieren. Umgekehrt federn ausbleibende Leistungen einen Verdienstausfall weniger ab. Die Zahlen hängen an den gesetzten Annahmen und der künstlichen Zusammensetzung des Panels.

## Weiterverwendung

In `Bericht.json` stehen die Parameter unter `gruppenversuch.recht.bezugsszenarien`. Unter `monate → Monat → Haushalt → Mietvariante` bleiben die bisherigen Felder für Vollbezug erhalten. Unter `bezugsvarianten` liegen die vier weiteren Rechnungen. Jede Variante liefert `mittel_cent`, `budget_delta_cent`, `gesamtwirkung_cent` und `bezugsstatistik`. Die Statistik enthält pro Pfad erwartete Fälle und Bezugsquoten je Leistung, den durchschnittlichen nicht bezogenen Betrag, den Anteil unter Bedarf und die durchschnittliche Lücke. Die Quote ist bei leerem Nenner `null`.

Für eine historische Schätzung brauchen wir unabhängig geprüfte Ansprüche und Zahlungseingänge für denselben Leistungsmonat, die Abgrenzung offener Anträge, Bezugsdauer, Erst- und Folgeanträge sowie mögliche Wechsel zwischen Leistungen. Nachzahlungen sind dem Anspruchsmonat und getrennt dem Zufluss zuzuordnen. Vor dem Test wären Einkommens-, Haushalts- und Betragsgruppen, Schätzverfahren, Informationsstand und ein unabhängiger Prüfdatensatz festzulegen.
