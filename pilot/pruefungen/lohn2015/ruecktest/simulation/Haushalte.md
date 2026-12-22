# Was bleibt dem Haushalt nach der Reform?

[Modell](README.md) · [Erwerbsprofile](Gruppen.md) · [Rechnung](haushalte.py) · [Tests](../../../../test_haushalte2015.py) · [Messregeln P07](../../../../../forschung/p07/README.md)

**Explorativer Versuch mit erfundenen Haushalten und Regeln.** Im Januar 2016 vergleichen wir die gleichen Erwerbsprofile mit und ohne Mindestlohn. Im Mittelpunkt stehen das Budget nach Fixkosten gemäß S2 und die Zeit jeder erwachsenen Person. Die [historischen Standardfälle](Recht.md) werden separat abgerechnet. Der Versuch liefert keine Schätzung für Deutschland.

**Vorschlag für eine externe Prüfung.** Mit der [Einkommens- und Verbrauchsstichprobe (EVS)](../Machbarkeit.md#was-evs-und-mikrozensus-beitragen-können) ließen sich etwa die angesetzten Wohnkosten für Alleinerziehende vergleichen. Dafür müssten Kinderzahl, Wohnform, Einkommensgruppe, Kostenbestandteile und Preisstand übereinstimmen. Ein Vergleich mit der EVS 2023 wäre eine eigene Prüfung der Modellannahmen. Er würde keinen Wohnkostenwert für Januar 2016 belegen.

## Ausprobieren

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek starten.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation --haushalte --ausgabe output/forschung/lohnlabor-haushalte
python3 -B -m unittest pilot.test_haushalte2015
```

In `Simulation.html` oben **Zum Haushaltsbudget** wählen. Bei Alleinerziehenden mit beiden Betriebsreaktionen und 80 % Anrechnung zuerst nur den Betreuungstarif wechseln. Danach zur stundenweisen Zahlung zurückkehren und den Transfer auf »keine Auszahlung« stellen. Die letzten zwei aufklappbaren Tabellen im Abschnitt zeigen alle Rechnungsposten. Der Schalter `--voll` berechnet zusätzlich die früheren Methodenversuche. Ein erneuter Lauf ersetzt die Dateien im Ausgabeordner.

## Wie sich das Vorzeichen ändern kann

Bei einer bindenden Untergrenze sinkt in diesem Szenario das Stundenangebot um 10 %. Eine Lücke im bisherigen Hauptjob erhöht außerdem das monatliche Austrittsrisiko um 0,7 Prozentpunkte. Für alle vier Haushaltstypen geht das Brutto der ersten Person im Mittel um 26,54 € zurück. Bei identischen Erwerbsverläufen ergeben sich folgende **mittlere Budgetänderungen je Monat**.

| Haushalt | 80 % Anrechnung, 3 €/h | 80 % Anrechnung, Pauschale | 40 % Anrechnung, 3 €/h | Keine Auszahlung, 3 €/h |
|---|---:|---:|---:|---:|
| Alleinlebend | −0,92 € | −0,92 € | −8,58 € | −16,17 € |
| Alleinerziehend | +12,81 € | −1,00 € | +5,23 € | −2,36 € |
| Zwei Eltern, zweites Brutto 1.000 € | +9,32 € | −0,91 € | +1,64 € | −5,94 € |
| Zwei Eltern, zweites Brutto 2.600 € | −4,79 € | −15,02 € | +1,64 € | −5,94 € |

**Erste Spalte, alleinerziehend.** Die Beiträge sinken um 5,31 €, die Steuer um 2,26 €. Der Transfer steigt um 15,17 €. Das verfügbare Einkommen fällt dadurch um 3,79 €. Die Ausgaben für Wege sinken um 2,80 € und für Betreuung um 13,81 €. Das mittlere Budget steigt von 233,23 € auf 246,04 €. Die Modellrechnung verwendet Cent vor der Mittelung. Bei den angezeigten Mittelwerten sind Rundungsabweichungen möglich.

Der Mittelwert von +12,81 € hat einen Monte-Carlo-Standardfehler von 0,35 €. **Der Median liegt bei null.** 42,06 % der gepaarten Fälle haben mehr Geld übrig, 57,16 % gleich viel und 0,78 % weniger. In 38,44 % der Fälle haben die Änderungen von Brutto und Budget entgegengesetzte Vorzeichen. Bei einer festen Betreuungsgebühr entfällt die Ersparnis von 13,81 € und die mittlere Budgetänderung wird negativ.

Bei stundenweiser Betreuung sinkt die bezahlte Arbeitszeit um 5,44 Stunden und die Wegezeit um 0,70 Stunden. Die erste Person übernimmt 4,60 Stunden zusätzliche Betreuung. Die rechnerische Restzeit steigt nur um 1,53 Stunden. Die zusätzliche Sorgearbeit wird nicht in Geld umgerechnet. Ein höheres Restbudget erlaubt kein Urteil über den Nutzen des Jobverlusts, die Qualität der Betreuung oder das Wohlbefinden.

## Versuchsaufbau

1. Der [Gruppenversuch](Gruppen.md) liefert 1.152 feste Erwerbsprofile aus 24 Regionen. Wir verwenden alle Profile einschließlich späterer Austritte. Das ursprüngliche Panel mit 1.584 Personen bleibt getrennt. Es gibt je Haushalt genau eine Person aus dem Gruppenversuch. Das zweite Einkommen bleibt in beiden Welten konstant.
2. Jedes Profil wird einmal je Haushaltstyp und Annahmenkombination gerechnet. Die vier Typen sind alternative Zuordnungen desselben Panels. Ihre Fallzahlen dürfen nicht addiert werden. Alle Arbeitspfade nutzen dieselben Ereignislose wie der Gruppenversuch. Die früheren Regler für angenommene Konflikthäufigkeiten wirken hier nicht zusätzlich.
3. Der Kandidat für B ist Oktober 2013. Wir zeigen sein Budget mit denselben synthetischen Regeln als Orientierung. Die Wirkungsrechnung vergleicht ausschließlich die beiden Welten im Januar 2016, jeweils nach der monatsweisen Erwerbssimulation. Für die Haushalte selbst gibt es zwei Stichtage. Es gibt keine Rückwirkung von Gebühren oder Transferbezug auf die Jobwahl und keine Fortschreibung von Ersparnissen oder Schulden.
4. Die 32 Läufe mit Zufallsstarts von 2015 bis 2046 ergeben je Variante 36.864 gepaarte Rechnungen. Wir mitteln innerhalb des Laufs über alle Profile und danach über Läufe. Der Simulationsfehler ist die Stichprobenstreuung der Laufmittel geteilt durch √32. Für den Abstand zu Alleinerziehenden bilden wir erst die Differenz im selben Lauf. Die Fehler sagen nichts über die Güte der Annahmen aus.
5. Die neun Dezile der Budgetänderung sind die kleinsten Werte mit einem kumulierten Anteil von mindestens 10 %, 20 %, …, 90 % über alle gleich gewichteten Paare. Negative Budgets unter Reform und Verluste gegenüber der Gegenwelt sind getrennte Größen. Die individuelle Gewinnverteilung hängt von der angenommenen Paarung beider Welten ab.

## Rechenregeln und Begründung

Die Trennung von Lohnpfad und anschließender Steuer-Transfer-Rechnung orientiert sich an einer [Mindestlohnstudie des europäischen Joint Research Centre mit EUROMOD](https://joint-research-centre.ec.europa.eu/system/files/2021-05/jrc125191.pdf#page=13). Für die Einnahmenseite dient die [Abgrenzung des Haushaltsnettoeinkommens bei Destatis](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Glossar/haushaltsnettoeinkommen-evs-lwr.html) als Orientierung. Alle folgenden Parameter sind frei gesetzte Prüfwerte. Die Quellen belegen keine dieser Höhen. Die konkrete Ausgestaltung dient dazu, Schwellen, fehlende Zahlungen und veränderliche Kosten isoliert zu prüfen.

| Parameter im Monat | Alleinlebend | Alleinerziehend | Zwei Eltern A | Zwei Eltern B |
|---|---:|---:|---:|---:|
| Kinder | 0 | 1 | 1 | 1 |
| Brutto Person 2 | entfällt | entfällt | 1.000 € | 2.600 € |
| Bezahlte Stunden Person 2 | entfällt | entfällt | 96 | 160 |
| Warmmiete | 550 € | 750 € | 950 € | 950 € |
| Transfersockel | 850 € | 1.150 € | 1.450 € | 1.450 € |

- **Individuell** je Person alle abhängigen Jobs summieren. Beiträge betragen 20 % des Bruttos. Die Steuer beträgt 20 % des Bruttoanteils über 800 €. Auf ganze Cent kaufmännisch runden. Für Minijobs und Paare gelten in diesem Test dieselben Regeln wie für alle anderen. Fehlende Jobbestände sind gesperrt. Nur ein vollständig simulierter leerer Bestand bedeutet null.
- **Haushalt** Die Nettoverdienste addieren. Der Modellanspruch ist der positive Rest aus Sockel minus 80 % oder 40 % dieser Summe, mindestens null. Die dritte Variante lässt den Anspruch bei 80 % Anrechnung bestehen und setzt die Zahlung auf null. Nur die Zahlung geht ins verfügbare Einkommen ein. Sonstige Einkünfte und Transfers sind im Versuch null.
- **S2** Vom verfügbaren Einkommen Warmmiete, Arbeitswege beider Personen und selbst getragene Betreuung jeweils einmal abziehen. Ein Wegpaar kostet 4 € je angefangenen acht Arbeitsstunden pro Person. Externe Betreuung kostet 3 € pro genutzter Stunde oder pauschal 240 € pro Monat mit Kind, auch wenn keine Stunde genutzt wird. Ein negatives Budget bleibt stehen. Weitere Lebenshaltungskosten sind offen.
- **Zeit** Pro erwachsener Person stehen nach acht Stunden Schlaf und drei Stunden Grundbedarf täglich 403 Stunden in einem Monat mit 31 Tagen zur Verfügung. Ein Wegpaar dauert eine Stunde. Bei einem Kind setzen wir 240 Stunden Bedarf an. 75 % der Arbeit und Wege der ersten Person überschneiden sich mit diesem Bedarf, insgesamt höchstens 240 Stunden. Ein zweiter Elternteil übernimmt 60 Stunden, vorrangig in der Überschneidung. Externe Betreuung deckt die verbleibende Überschneidung vollständig. Den Rest des Bedarfs übernimmt die erste Person. Arbeit, Wege, eigene Sorge und Restzeit ergeben pro Person wieder 403 Stunden. Die Betreuungssumme beider Eltern plus externe Zeit muss den Bedarf decken.
- **Grenze der Zeitrechnung** Die Monatssummen unterstellen passende Dienstpläne und ein verfügbares Angebot. Sie prüfen keine täglichen Überschneidungen. Die Restzeit umfasst auch Hausarbeit und Arbeitssuche. Für echte Zeitverwendung wären [Tagebücher wie bei Destatis](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Zeitverwendung/Methoden/zeitverwendung.html) und die Tagesprüfungen in P07 erforderlich. K1, Z1–Z6, Armutsrisiko und Lebenszufriedenheit bleiben offen.

## Nachrechnen und weiter prüfen

Eine isolierte Handrechnung für Alleinerziehende setzt 100 Stunden mit 1.000 € Brutto und 90 Stunden mit 900 € Brutto an. Sie prüft ausschließlich die Budgetformel. Bei 80 % Anrechnung sinkt das verfügbare Einkommen von 1.302 € auf 1.290 €. Die Wege kosten 52 € und 48 €, die stundenweise Betreuung 254,25 € und 229,50 €. Nach 750 € Warmmiete steigt das Budget von 245,75 € auf 262,50 €. Bei 240 € Pauschale sinkt es von 260 € auf 252 €. Die [automatischen Tests](../../../../test_haushalte2015.py) prüfen beide Ergebnisse, Mehrfachjobs, Nullverdienst, fehlende Zahlungen, Zeitkonten und die unveränderten Gruppenresultate.

In `Bericht.json` stehen die Ergebnisse unter `gruppenversuch.haushalte`. Beispiel für die erste Tabellenspalte bei Alleinerziehenden ist `varianten.hoch_stunden.ein_elternteil.pfade.beides.delta_cent`. In `basis`, `ohne` und `mit` stehen Mittelwerte je Haushalt in Cent und Minuten. Der zweite Zeitblock ist bei einer erwachsenen Person strukturell null. Die CSV des Grundversuchs enthält keine Haushalte.

Vor einer historischen Verwendung brauchen wir unabhängig geprüfte Steuer- und Sozialregeln für beide Zeitpunkte, belegten Leistungsbezug und Zahlungsmonat, verknüpfte Haushaltsmitglieder einschließlich Trennungen, tatsächliche Wohn- und Wegeausgaben sowie Gebührenverträge und Betreuungszeiten. Zuerst wären einzelne Abrechnungen gegen unabhängige Referenzfälle zu prüfen, anschließend die Verteilungen nach Haushaltstyp und Ausgangseinkommen. Bis dahin bleiben die empirische Freigabe und die Prüfung des historischen Rücktests offen.
