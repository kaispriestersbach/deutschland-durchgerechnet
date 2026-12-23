# Was bleibt vom Verteilungsvergleich belastbar?

**Zwischenstand für #72, #81 und #92 · 23. Dezember 2026 · intern**

Wir frieren die [EVS-Fortschreibung und Paarannahmen](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/3473c50e02c0d43657890bc67a97c7d0dc756806/forschung/bevoelkerung) bei `3473c50` ein. Die bisherigen Regel- und Ergebnisdateien bleiben unverändert. Die folgenden Gegenproben verwenden zusätzlich die [Kernfamilienrechnung](../../simulation/steuer/README.md) aus #100, die [Inventur](../../inventur/README.md) aus #101 und die [Finanzierung](../../simulation/finanzierung/README.md) aus #102. Wir ändern keine Parameter.

**Ergebnis für das Gesamtprojekt.** Die Richtung einzelner Gruppenmittel hält über viele Annahmen. Für keinen der sieben Programmausschnitte ist die Richtung des Gesamtdurchschnitts 2026 über beide Modellstände und alle vier Finanzierungswege stabil. Eine Rangfolge der Wahlprogramme, eine nationale Hochrechnung der EVS-Profile und kausale Aussagen über tatsächlich eintretende Gewinne bleiben offen.

## 1. Was ändert die Lohnaufteilung im selben Haushalt?

Wir vergleichen alle sechs [Lohnaufteilungen](../paare/Methode.md) jeweils mit Bürgergeld bei Vollbezug sowie mit Vorrang von Wohngeld und Kinderzuschlag bei voller Antragstellung. Gesamtbrutto und Gewicht bleiben je Ausgangsprofil erhalten. Zuerst mitteln wir die Jahresbeträge der Teilprofile nach Gewicht innerhalb ihres Ausgangsprofils. Dann prüfen wir dessen Vorzeichen in allen zwölf Varianten vor zusätzlicher Finanzierung. Damit messen wir die Stabilität des Profilmittels. Unterschiedliche Wirkungen innerhalb eines Profils bleiben möglich.

[Ergebnisse 2025](profile.csv) in Euro pro Modellhaushalt und Jahr und in Prozent des auswertbaren Gewichts. Strikter Wechsel bedeutet mindestens ein Plus und ein Minus. Die Spalte „mit Null“ enthält alle übrigen Profile mit mindestens einer Null. Rundungsdifferenzen sind möglich.

| Ausschnitt | Spanne des Mittels | Immer positiv | Immer negativ | Wechsel | Mit Null |
|---|---:|---:|---:|---:|---:|
| AfD | 2.027 bis 2.123 | 69,76 | 0,00 | 1,37 | 28,87 |
| BSW | 3.584 bis 4.207 | 100,00 | 0,00 | 0,00 | 0,00 |
| CDU/CSU | 1.040 bis 1.108 | 89,05 | 4,55 | 6,40 | 0,00 |
| FDP | 1.833 bis 2.180 | 78,89 | 8,41 | 12,63 | 0,07 |
| Grüne | 217 bis 259 | 69,65 | 1,23 | 0,25 | 28,87 |
| Linke | 1.768 bis 3.234 | 79,59 | 4,47 | 15,94 | 0,00 |
| SPD | 398 bis 411 | 98,05 | 1,48 | 0,47 | 0,00 |

Bei einer zusätzlichen, frei gewählten Schwelle von mehr als 100 € auf beiden Seiten der Null bleiben für die Linke 15,94 %, für die FDP 3,21 % und für die Union 1,55 %. Alle 84 Mittel reproduzieren den [eingefrorenen Vergleich](../paare/ergebnisse/vergleich.csv).

**Auswahlgrenze.** 183 von 303 Profilen decken 75,714 % des Ausgangsgewichts ab. Die [196 Profile mit äußeren Grenzen](../paare/ergebnisse/grenzen.csv) und die 208 bei festgehaltenen Transfers haben andere Nenner. Die Fortschreibung unterschätzt den Anteil unter 2.000 € Monatsnetto im [Mikrozensusvergleich](../paare/README.md) um 9,1 Prozentpunkte. Ein stabiles Vorzeichen im Ausschnitt erlaubt keine Aussage für die fehlenden Profile.

## 2. Was bestätigen die Studienvergleiche?

Die separate Rechnung für 5.243 synthetische Kernfamilien einschließlich Alleinstehender hat eine andere Einheit, Gewichtung und Regelauswahl. Wir addieren die Steuerblöcke nicht. Die [Mittelwerte 2025](mittelwerte.csv) sind für AfD, BSW, Union, FDP und SPD in Hauptlauf, 91 über die sieben Ausschnitte verteilten Einzelproben, Studiennachbau und [ifo-Tabellen 3–9](https://www.ifo.de/DocDL/sd-2025-digital-02-bloemer-etal-bundestagswahl-2025-wahlprogramme-ZEIT.pdf) positiv. Bei den Grünen stehen −28 € im Hauptlauf +22 € beim ifo gegenüber, bei der Linken +281 € gegenüber −718 €. Schon eigene Einzelproben liefern jeweils beide Richtungen.

[Abweichungen](studien.csv) in Euro jährlich, jeweils gleich gewichtete Vergleichszellen. Der mittlere absolute Abstand misst die Größenordnung unabhängig vom Vorzeichen. Überschneidende Gruppen sind keine unabhängigen Beobachtungen.

| Vergleich | Zellen | Mittlerer absoluter Abstand | Strikt entgegengesetzt |
|---|---:|---:|---:|
| ifo, eigene Auslegung | 112 | 670,66 | 8 |
| ifo, Nachbau | 112 | 412,94 | 6 |
| ZEW, bisherige Rechnung | 168 | 356,43 | 6 |
| ZEW, Diagnoseannahmen | 168 | 215,11 | 5 |
| Darunter Transferfälle, Diagnoseannahmen | 37 | 638,23 | 3 |

Beim ifo zählen je Partei zehn Zehntel und sechs Familientypen, das Gesamtmittel wird separat geprüft. Bei der FDP beträgt der Abstand im Gesamtmittel nur rund 3 €, über die 16 Gruppen im Mittel absolut 385 €. Zwei Gruppen haben entgegengesetzte Vorzeichen.

Die [ZEW-Beispiele, Abb. 33–37](https://ftp.zew.de/pub/zew-docs/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf#page=47) beruhen auf einem Lohn und einer anderen Referenz (Juli 2024). Sieben unbezifferte BSW-Fälle bleiben außen vor. Die [Diagnoseannahmen](../../programmauftrag/r2/familien/README.md) wurden unter Kenntnis der Vergleichswerte untersucht. Der geringere Fehler ist keine unabhängige Validierung. Beide Studien vergleichen Modellrechnungen, keine beobachteten Reformfolgen.

## 3. Welche Gruppen behalten ihre Richtung nach Finanzierung?

[Alle 119 Vergleiche](gruppen.csv) für 2026. Wir prüfen Kredit, halbe und volle Umlage nach positivem Ausgangsnetto sowie volle Umlage je erwachsener Person. Der erste Stand verwendet den übernommenen ifo-Block, der zweite die eigene Rechnung. Gleiche Gruppenbezeichnungen erlauben einen Richtungsvergleich. Bevölkerung, Verknüpfungen und Reaktionen unterscheiden sich zwischen den Ständen. Die Differenz isoliert keinen dieser Einflüsse.

| Geprüfte Mittel | Wechsel im ersten Stand | Wechsel im zweiten Stand | Wechsel über beide Stände | Durchgehend positiv | Durchgehend negativ |
|---|---:|---:|---:|---:|---:|
| Gesamt | 4/7 | 6/7 | 7/7 | 0 | 0 |
| Einkommenszehntel | 38/70 | 44/70 | 46/70 | 21 | 3 |
| Familientypen | 21/42 | 25/42 | 28/42 | 12 | 2 |

Die sechs wechselnden Gesamtmittel des zweiten Stands, 36 Zehntel und 25 Familientypen überschreiten auf beiden Seiten 100 €. Bei der Linken ist das Mittel im ersten Stand stets negativ und im zweiten stets positiv. Im zweiten Stand genügt jedoch auch bei halber Umlage eine stärkere Vermögenskonzentration an der Spitze für einen Wechsel von +824 auf −31 €.

**Ein stabiler Teilbefund.** Im obersten Zehntel bleibt das Mittel bei AfD, Union und FDP positiv, bei Grünen, Linken und SPD negativ. Beim BSW bleibt die Richtung offen. Im untersten Zehntel ist allein das positive Mittel der Linken stabil. Die zusätzlichen [Proben bei halber Umlage](../../simulation/finanzierung/ergebnisse/annahmen.csv) ändern diese Einordnung und die Zahl stabiler Gruppen nicht. Wir berücksichtigen Hauptlauf, Studiennachbau und je zwei Varianten zu Vermögensspitze, Investitionsbasis und Preisweitergabe. Nullpaket und ausgelassene oder isolierte Maßnahmen beantworten andere Fragen. Die Proben bilden kein vollständiges Kreuzprodukt und keine Wahrscheinlichkeiten.

## 4. Arbeitsentscheidung

Der [Entwicklungsplan](../../../konzept/Entwicklungsplan-0.4.1.md) priorisiert #80 mit #84, #92 und #88. Die vier allgemeinen Finanzierungswege sind jetzt gerechnet. Als Nächstes sind für jede bezifferte programmbezogene Deckung Quelle, Jahr, Zahler, Empfänger und gegebenenfalls verdrängte Leistung zu belegen. Nur die Restlücke darf in die gemeinsamen Szenarien eingehen. Zuerst prüfen wir, welche der 46 wechselnden Zehntel dadurch eine eindeutige Richtung erhalten. Die Inventur erfasste 179 offene von 245 Themenfeldern im damaligen Stand. Diese Zählung misst keine finanziellen Anteile.

#81 bleibt pausiert. Eine erneute Kalibrierung braucht einen konkreten Regel- oder Rechenfehler, neue unabhängige Daten zur gemeinsamen Verteilung von Partnerlöhnen, Mieten und Leistungsbezug oder eine klar abgegrenzte entscheidungsrelevante Frage. Q.4 bleibt unverändert. Für externe Anfragen und eine wissenschaftliche Freigabe ergibt sich aus der technischen Reproduktion kein Auftrag.

## Nachrechnen

Im Projektstamm mit `python3 -B forschung/bevoelkerung/bilanz/pruefen.py` alle vier Tabellen aus den vorhandenen Eingaben prüfen. Der Standardlauf liest die gespeicherten Tabellen und vergleicht sie bytegenau mit der Neuberechnung. Nur `--schreiben` ersetzt diese vier Ausgaben. Die übrigen Modellläufe haben eigene Prüfungen.
