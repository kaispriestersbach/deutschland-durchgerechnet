# Was hält dem Vergleich mit externen Rechnungen stand?

**Vertiefung zu #81** · [Familien und Transferfälle](../familien/README.md) · [Prüfplan für SOEP und PASS](../familien/Datenplan.md)

**#81 · Kalibrierte Arbeitsfassung für 2025 · 23. Dezember 2026**

Ein Paar mit zwei Kindern und einem Jahresbrutto von 40.000 € zeigt, warum wir die Leistungen zusammen prüfen müssen. In der FDP-Variante nach [ZEW, Abb. 37](https://ftp.zew.de/pub/zew-docs/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf#page=51) beträgt die Veränderung **−1.518 €**. Mit Bürgergeld allein berechnet unser Modell **+5.994 €**. Im Ausgangszustand kann die Familie stattdessen monatlich 380 € Wohngeld und 344 € Kinderzuschlag erhalten. Im Reformfall ist in dieser Auslegung das Wohngeld abgeschafft und Bürgergeld günstiger. Die Modellrechnung ergibt dann **−2.694 €**. Das Vorzeichen stimmt, der Betrag weicht noch um 1.176 € ab. Unter anderem fehlen die abgesenkten Regelsätze des ZEW-Szenarios.

[Rechenweg und Quellen](Methode.md) · [Einzelbeispiele](ergebnisse/zew.csv) · [Gruppen](ergebnisse/gruppen.csv) · [Anspruch und Auszahlung](ergebnisse/anspruch.csv) · [Vorherige Modellversion](../ausbau/README.md)

## Kalibrierung und Gegenprobe

Die ZEW-Rechnung nutzt Juli 2024, die [ifo-Studie](https://www.ifo.de/DocDL/sd-2025-digital-02-bloemer-etal-bundestagswahl-2025-wahlprogramme-ZEIT.pdf#page=5) 2025. Jede Variante vergleicht Reform und Referenz desselben Jahres. Die Werte der Studien beziehen sich auf teils andere Programmstände, Haushalte und Reformpakete. Wir haben öffentlich dokumentierte Parameter und aggregierte Ergebnisse genutzt. Uns liegen für diese Rechnung keine SOEP- oder PASS-Einzeldaten vor.

* **Tarifform.** Beide Studien setzen bei der Linken 53 % ab 70.000 € an. Die [Endfassung, S. 11](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=11) nennt 85.000 €. Beim ZEW-Single mit 80.000 € Brutto bringt eine einzige lineare Progressionszone 1.761 € Entlastung. Eine verschobene erste Zone mit anschließender zweiter Zone ergibt 178 €, beim ZEW sind es 170 €. Auch beim kinderlosen Paar mit 120.000 € sinkt die Abweichung von 2.808 auf 20 €. Bei 40.000 € als Single wächst sie dagegen von 53 auf 694 €. Wir übernehmen die zweiteilige Form als Annahme und behalten im Programmlauf die 85.000 € bei.
* **Bedarf und Zahlbetrag.** Alle [sieben BMAS-Bedarfe und sechs ausgewiesenen Zahlbeträge](ergebnisse/bmas.csv) gehen auf den Cent auf. Die [acht Wohngeldbeispiele des Bauministeriums](ergebnisse/bmwsb.csv) treffen den veröffentlichten Eurobetrag. Die Mietwerte und bereinigten Einkommen sind dort vorgegeben. Die Tests bestätigen die Rechenregeln für diese Fälle. Alter, Miete und Leistungsbezug der synthetischen Haushalte bleiben unsicher.
* **Abweichung.** Von 175 Kombinationen in den ZEW-Abbildungen 33–37 sind 168 beziffert. Jede zählt einmal. Sieben unbeschriftete BSW-Werte bleiben leer. Die [mittlere absolute Abweichung](ergebnisse/fehler.csv) beträgt im ersten Studienlauf mit einer Zone bei der Linken und nur Bürgergeld **725 €**, mit zweiter Zone **547 €**, mit zusätzlicher Leistungswahl **356 €** pro Jahr. Das sind Schritte innerhalb des ZEW-Abgleichs, kein Vergleich mit der alten Variante A. Wir haben diese Beispiele bei der Wahl der Tarifform gesehen. Eine unabhängige Validierung steht aus.
* **Grenze.** Unter 60.000 € Brutto verbleiben durchschnittlich 545 € absoluter Abstand, darüber einschließlich der Schwelle 267 €. Bei den Grünen weicht das Paar mit zwei Kindern und 60.000 € um 3.245 € ab. Der veränderte Erwerbsfreibetrag löst bei uns noch Bürgergeld aus. Die ZEW-Gutschrift und die Übergänge zwischen Leistungen sind nicht vollständig rekonstruiert.

| Partei | ZEW-Fälle | Mittlerer absoluter Abstand in € | ifo veröffentlicht in € | Eigene ifo-Variante mit festem Bezug in € |
|---|---:|---:|---:|---:|
| AfD | 25 | 245 | +3.328 | +1.562 |
| BSW | 18 | 249 | +4.033 | +3.379 |
| FDP | 25 | 477 | +2.627 | +1.325 |
| Grüne | 25 | 484 | +22 | +207 |
| Linke | 25 | 889 | −718 | +1.007 |
| SPD | 25 | 74 | +194 | +309 |
| Union | 25 | 46 | +1.657 | +802 |

Die letzten beiden Spalten sind **verschiedene Grundgesamtheiten**. Das ifo weist für den Status quo 44.630 € Netto pro Jahr aus, die 172 auswertbaren Profile haben 41.180 €, die 96 Transferprofile 23.173 €. Die [Gegenüberstellung nach sechs Haushaltstypen und insgesamt](ergebnisse/ifo.csv) zeigt die Unterschiede einschließlich leerer Gruppen. Die Vorzeichen bei der Linken widersprechen sich schon beim breiteren Ausschnitt. Einkommen am oberen Rand, Erwerbsverteilung, Renten, weitere Leistungen und Beitragsregeln sind zu lückenhaft für eine Hochrechnung. Wir passen weder Gewichte noch Zuschläge an die veröffentlichten Gesamtsalden an.

## Was ändert sich für dieselben synthetischen Haushalte?

Die Tabelle zeigt gewichtete mittlere Veränderungen in Euro je Jahr vor Gegenfinanzierung. Die [Programme](Methode.md) enthalten zusätzlich die bisher modellierten Verbrauchspreise und Vermögensteuern. 2018er Einkommen bleiben zunächst nominal. Spalten nur innerhalb desselben Blocks vergleichen.

| Partei | 172 Profile · A 2026 bisher | 172 · Programm 2025 mit festem Bezug | 96 · nur Bürgergeld bei Vollbezug | 96 · mit Wohngeld und KiZ als Alternative | 96 · zusätzlich Lohnindex |
|---|---:|---:|---:|---:|---:|
| AfD | +1.776 | +1.489 | +262 | +220 | +375 |
| BSW | +278 | +3.026 | +1.568 | +1.719 | +2.141 |
| FDP | +1.474 | +1.325 | +619 | −42 | +233 |
| Grüne | +200 | +207 | +85 | +113 | +138 |
| Linke | +1.402 | +1.701 | +4.509 | +3.863 | +3.756 |
| SPD | +178 | +342 | +131 | +129 | +179 |
| Union | +306 | +802 | −33 | +201 | +325 |

1. **172 von 267 Profilen, 86,90 % des Gewichts.** Die ersten zwei Spalten zeigen den Versionswechsel samt Referenzjahr und Beitragsbasis. Isoliert erhöht die BSW-Beitragsannahme den Mittelwert von 1.754 auf 3.026 €. Bei der Linken senkt die zweite Progressionszone den Mittelwert von 2.164 auf 1.701 €. Beide Gegenproben halten alles Übrige im Jahr 2025 konstant.
2. **96 Profile, 40,40 % des Gewichts.** Im untersten Einkommensfünftel sind 95,80 % des Gewichts abgedeckt, im obersten 0 %. Mit alternativen Leistungen und vollem Bezug sinkt im untersten Fünftel der mittlere Saldo bei der FDP um 502 €, bei der Union um 181 € gegenüber der Referenz. Bei der FDP stehen +194 € für Alleinlebende und −1.689 € für Alleinerziehende gegenüber. Nur 49,59 % des Gewichts der Alleinerziehenden sind enthalten. Die Zusammenlegung der Leistungen bei der FDP ist eine umstrittene Auslegung des ifo.
3. **Empfindlichkeit.** Schon die isolierte Fortschreibung der Löhne dreht das FDP-Vorzeichen. Der Jahresindex 2025 war vor der Wahl unbekannt. Die Spalte ist eine nachträgliche Gegenprobe. 100 % modellierte Gewinne etwa beim BSW sagen nur etwas über diese eng ausgewählten Fälle und Regeln aus.

**Fachlich offen bleiben** vor allem die tatsächlichen Ansprüche und die Inanspruchnahme im selben Haushalt, die Unterschiede bei Einelternfamilien, der Übergang zwischen Bürgergeld, Wohngeld und KiZ sowie die Einkommen und Vermögen an der Spitze. Für den nächsten unabhängigen Test brauchen wir vollständige Erwerbs-, Familien-, Wohn- und Vermögensmerkmale und getrennte Leistungsbeträge, etwa aus zugangsbeschränkten SOEP- und PASS-Daten mit passenden Verwaltungsmerkmalen. Erst danach lassen sich repräsentative Gewinneranteile beurteilen. #81 bleibt offen.
