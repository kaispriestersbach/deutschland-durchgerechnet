# Zuerst die Auswirkungen der sieben Wahlprogramme simulieren

## Öffentlicher Zwischenstand vom 29. Dezember 2026

Ich veröffentliche „Deutschland durchgerechnet“ als Experiment mit KI. Kann ich als Einzelner einen belastbaren Vergleich politischer Maßnahmen aufbauen, bei dem andere Menschen die Quellen, die Modellentscheidungen und die Ergebnisse prüfen können? Seit dem 23. Dezember gilt die Feiertagspause. Am 28. und 29. Dezember kam noch Lauf 7 der Gesamtbilanz hinzu. Die Veröffentlichung gibt Einblick in den Versuch. Eine unabhängige fachliche Beurteilung steht weiterhin aus.

### Wo ich nach der Pause anknüpfen kann

* **Ausgangsstand.** Die [eingefrorene Bilanz bei 46af140](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/46af1405926ae2d9b6fc86c793278cedd602f6f9/forschung/simulation/gesamt) bleibt einschließlich ihrer Druckfassung als frühere Vergleichsrechnung erhalten.
* **Aktueller Jahresvergleich.** [Lauf 7 der Gesamtbilanz bei 83c97a8](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/83c97a808a8f838824a0ebac867d4481dd3e441d/forschung/simulation/gesamt/lauf7) ist über [#116](https://github.com/kaispriestersbach/deutschland-durchgerechnet/pull/116) in den Hauptzweig übernommen. Er rechnet jedes Programm zweimal, einmal nur mit festgelegten Vorhaben und einmal mit Zielen und Annahmen. Keine der beiden Spalten ist die richtige. Die Basis der Körperschaftsteuer und die Zahl der Renten sind korrigiert. 168 Jahreskonten, 2.520 Gruppenergebnisse und 228 Gegenproben lassen sich mit dem [Prüflauf](../forschung/simulation/gesamt/lauf7/Methode.md#wie-prüfen-wir-den-lauf) nachrechnen.
* **Vorgänger mit sechs Finanzierungswegen.** [Steuerlauf 6 bei 80b2c7f](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/80b2c7f49eaf08aa07bb7b7fe30b6e12dcc51c08/forschung/simulation/steuer/versicherung) und [Gesamtbilanz bei 441a01f](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/441a01fa7456a94199eda7c9cc866a5146721063/forschung/simulation/gesamt/lauf6) sind über [#110](https://github.com/kaispriestersbach/deutschland-durchgerechnet/pull/110) und [#112](https://github.com/kaispriestersbach/deutschland-durchgerechnet/pull/112) in den Hauptzweig übernommen. 168 Jahreskonten, 5.040 Gruppenergebnisse und 1.350 Gegenproben lassen sich aus den [Anweisungen zur Reproduktion](../forschung/simulation/gesamt/lauf6/README.md#reproduktion) wiederherstellen. Der technische Wiederholungslauf ergab für die sieben Tabellen identische Dateien.
* **Getrennte Langfristperspektive.** Mit [#111](https://github.com/kaispriestersbach/deutschland-durchgerechnet/pull/111) stehen auch die [Lebenszeitkonten nach Vermögen](../forschung/simulation/alter/Lebenskonten.md) und die Ansätze für spätere Erträge von Investitionen im [gemeinsamen Stand 8f45a8f](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/8f45a8f450c1c6baa7e6e37c3384574c80c31a7f). Die [Jahresrechnung](../forschung/simulation/gesamt/lauf6/Methode.md) und diese [Modellvariante](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/1dac70f52ca81ddbcca00ab2bf7e69fe9736fc57/forschung/simulation/alter/Investitionen.md) verwenden unterschiedliche Zeiträume und Annahmen. Wer Ergebnisse addiert, kann Zahlungen doppelt zählen.
* **Offene Frage.** Wie viel von den zusätzlichen Rentenbeiträgen Selbständiger steht heute tatsächlich für andere Ausgaben zur Verfügung? Der [Vergleich mit gebundenen Beiträgen](../forschung/simulation/gesamt/lauf6/README.md#versicherungskosten-und-rücklagen) zeigt, warum sich eine Verknüpfung mit späteren Ansprüchen lohnen könnte. In Lauf 7 verliert das BSW 2026 im Kern bei zwei von drei Umlagen seine Mehrheit, wenn die Beiträge als [Rücklage](../forschung/simulation/gesamt/lauf7/README.md#was-kann-das-ergebnis-noch-kippen) gebunden sind. Die Entscheidung über weitere Modellläufe bleibt offen.

## Ziel der laufenden Phase

**Beschlossen am 23.12.2026** · Oberstes Projektziel dieser Phase ist eine vollständige interne Simulation der ökonomischen und sozialen Folgen der Programmentscheidungen. Wir wollen die Ergebnisse in einem oder mehreren plausiblen, begründeten und kalibrierten Modellen sehen. Der [Arbeitsplan 0.4](Entwicklungsplan-0.4.md) setzt die Reihenfolge. Die [ersten Läufe](../forschung/simulation/README.md) sind ein Zwischenstand. Über ein Paper wird erst später entschieden.

Wir arbeiten ohne externe Hilfe mit vorhandenen Unterlagen, veröffentlichten Daten und ausdrücklich gekennzeichneten Annahmen. Alle weiteren externen Anfragen bleiben ausgesetzt. Das gilt auch für kostenfreie Auskünfte, Nachfragen in laufenden Gesprächen und die Ansprache möglicher Partner, Betreuender oder Prüfender. Es werden keine Daten bestellt, Anträge eingereicht oder Kosten zugesagt.

Diese Entscheidung hat Vorrang vor früheren Arbeitsplänen, Fristen und vorbereiteten Anschreiben. Für die Lebensmittelsteuer bleiben die Sonderauswertung bei Destatis und der Zugang zu Mikrodaten beim Forschungsdatenzentrum offen. Kostenschätzungen sind keine Budgetzusagen. Eingehende Antworten können intern ausgewertet werden.

## Welche Form kann das Projekt später haben?

Die folgenden Möglichkeiten betreffen die Zeit nach der Simulation. Der bisherige [Entwicklungsplan](Entwicklungsplan-0.3.md) beschreibt den fachlichen Umfang. Aus ihm ergibt sich noch keine Trägerschaft.

| Möglicher Schwerpunkt | Woran wäre ein erster Erfolg erkennbar? | Was müsste dafür geklärt sein? |
|---|---|---|
| Öffentliche Orientierung | Interessierte können für einen konkreten Haushalt nachvollziehen, wie Warenkorb, Preisweitergabe und Finanzierung das Ergebnis verändern. | Wer verantwortet verständliche Darstellung, Aktualisierung und Korrekturen? Welche Aussagen tragen öffentlich verfügbare Daten? |
| Wissenschaftliche Untersuchung | Eine eng gefasste Forschungsfrage lässt sich mit einem begründeten Verfahren prüfen. Auch ein negativer Befund ist verwertbar. | Was ist der eigene wissenschaftliche Beitrag? Ist eine Qualifikationsarbeit beabsichtigt und welche Betreuung wäre dafür nötig? |
| Dauerhaftes gemeinsames Modell | Mehrere Beteiligte können einen geprüften Vergleich reproduzieren und bei einer Regeländerung gemeinsam aktualisieren. | Wer trägt den Betrieb, entscheidet bei Dissens und sichert dauerhaft Ressourcen, Datenzugang und Unabhängigkeit? |
| Vorhaben ruhen lassen | Arbeitsstand, Grenzen und offene Fragen sind für einen späteren Wiedereinstieg nachvollziehbar. | Welcher Anlass rechtfertigt eine Wiederaufnahme? |

Ein öffentlicher Rechner und eine wissenschaftliche Arbeit können später aufeinander aufbauen. Die Abgrenzung zwischen interner Szenariorechnung und empirisch geprüfter Aussage bleibt erhalten.

## Was die Projektleitung festhält

| Entscheidung | Leitfrage | Stand |
|---|---|---|
| Ziel dieser Phase | Wie wirken die Entscheidungen einzeln und gemeinsam auf Haushalte, Unternehmen, Staat und Teilhabe? | Beschlossen. Vollständige interne Simulation mit Ergebnisvergleich. |
| Ziele und Maßnahmen ohne Höhe | Was zählt als Inhalt des Programms, was als unsere Annahme? | Beschlossen am 28.12.2026, vier Grenzfälle am 29.12.2026. [Regel und Grenzfälle](../forschung/simulation/gesamt/Zielregel.md). Die übrigen Zuordnungen sind nicht einzeln bestätigt. |
| Projektträger | Wer verantwortet fachliche Entscheidungen, Verträge, Datenhaltung, Finanzierung und Veröffentlichung? Was kann in eigener Verantwortung bleiben? | Offen |
| Kooperationspartner | Welche Beiträge fehlen intern? Wer soll Daten auswerten, Methoden entwickeln oder unabhängig prüfen? | Offen |
| Betreuung | Braucht das Vorhaben formale wissenschaftliche Betreuung, punktuelle Beratung oder ausschließlich eine unabhängige Prüfung? | Offen |
| Ressourcen und Fortsetzung | Welche Zeit und welches Budget stehen zur Verfügung? Wann wird das Vorhaben begrenzt oder pausiert? | Offen |

Für die interne Entscheidung reichen zunächst die benötigten Rollen und Bedingungen. Zusagen möglicher Partner oder Betreuender können erst nach Freigabe eingeholt werden. Die [unabhängige Fachprüfung](../forschung/p11/README.md) und die [Entscheidung über den Methodenpilot](../forschung/p12/README.md) bleiben eigene Schritte.

## Vor einer erneuten Kontaktaufnahme

Die Leitung dokumentiert die gewählte Richtung, den Umfang und die Verantwortlichkeiten. Sie legt fest, welche Kontakte zu welchem Zweck aufgenommen werden dürfen. Eine Auskunft, ein Datenantrag und ein kostenpflichtiger Auftrag sind getrennte Entscheidungen. Ein abgeschlossener Rechentest oder die Aufnahme dieser Vorlage ins Repository löst keinen Versand aus.
