# Wie weit liegen wir bei Steuern und Transfers vom ifo entfernt?

> **Aktueller Stand** · Der [sechste Lauf](versicherung/README.md) vergleicht Beiträge für Selbständige und auf Kapitalerträge bei allen sieben Parteien. 71 Varianten und 27 Gegenproben zeigen getrennt, wie sich die geänderte Beitragsrechnung und die zusätzlich einbezogenen Reformen auswirken.

> Der [fünfte Lauf](bandbreiten/README.md) rechnet alle sieben Programme mit Bandbreiten und neuen Hauptannahmen für Die Linke, AfD und BSW. Im Vergleich zum vierten Lauf sinkt der mittlere absolute Abstand zum ifo von 402 auf 333 € insgesamt und von 979 auf 847 € im obersten Zehntel.
>
> Der [Vergleich einzelner Auslegungen](lesarten/README.md) prüft für Die Linke, AfD und BSW auf dem Stand des vierten Laufs, wie sich die Abstände zum ifo insgesamt und im obersten Zehntel verändern. Der [vierte Lauf](ueberleitung/README.md) gleicht Steuerfälle mit der Einkommensverteilung in EU-SILC ab und zeigt die Änderungen im obersten Zehntel sowie insgesamt. Der [dritte Lauf](spitze/README.md) verbindet die Einkommensspitze mit der Vermögensverteilung und vergleicht Steuerstatistik und EU-SILC. Der [zweite Lauf](bezug/README.md) bildet geringe Familieneinkommen und den Leistungsbezug genauer ab und stellt alle 119 Vergleiche gegenüber. Die folgenden Werte bleiben als Ausgangsrechnung erhalten.

**Erste eigene Rechnung vom 23. Dezember 2026** · [Rechenweg und Quellen](Methode.md) · [119 Gruppenvergleiche](ergebnisse/vergleich.csv) · [Staat und Arbeitgeber](ergebnisse/staat.csv) · [Zuordnung zum Programmregister](zuordnung.csv) · [Gesamtprojekt](../../../konzept/Entwicklungsplan-0.4.md)

Die größten Unterschiede im Jahresnetto finden wir bei der Linken, der AfD und dem BSW. **Bei der Linken und den Grünen kehrt sich die Richtung um.** Bei der FDP liegt das Mittel sehr nah am ifo-Wert, obwohl wir für manche Familien sogar die entgegengesetzte Richtung erhalten.

## Direkter Vergleich 2025

Änderung des verfügbaren Einkommens in Euro je Kernfamilie und Jahr, einschließlich Alleinstehender. Alle 5.243 synthetischen Profile mit identischen Gewichten, 49,108 Mio. Recheneinheiten und 83,513 Mio. Menschen. Volle Jahreswirkung bei unveränderter Arbeit, vor zusätzlicher Gegenfinanzierung. Keine Rangfolge vollständiger Wahlprogramme.

Wir rechnen zweimal selbst. Im **Hauptlauf** verwenden wir unsere Programmauslegung, im **Nachbau** die veröffentlichten Annahmen des ifo, soweit rekonstruierbar. Der eigentliche **ifo-Wert** kommt erst zum Vergleich hinzu. Quelle sind die [Tabellen 1 und 3–9 der ifo-Studie](https://www.ifo.de/DocDL/sd-2025-digital-02-bloemer-etal-bundestagswahl-2025-wahlprogramme-ZEIT.pdf). Der Abstand ist Hauptlauf minus ifo. Die letzten beiden Spalten zeigen die Änderung im jeweiligen öffentlichen Haushalt einschließlich Sozialkassen. Alle Werte werden einzeln gerundet.

| Programm | Hauptlauf € | Nachbau € | ifo € | Abstand € | Staat Mrd. € | ifo Staat Mrd. € |
|---|---:|---:|---:|---:|---:|---:|
| AfD | +2.480 | +2.809 | +3.328 | −848 | −121,8 | −154,6 |
| BSW | +3.475 | +3.989 | +4.033 | −558 | −176,7 | −198,7 |
| CDU/CSU | +1.444 | +1.502 | +1.657 | −213 | −87,3 | −96,7 |
| FDP | +2.624 | +2.624 | +2.627 | −3 | −145,3 | −141,7 |
| Grüne | −28 | −28 | +22 | −50 | −0,3 | −2,5 |
| Die Linke | +281 | −393 | −718 | +999 | −0,9 | +49,8 |
| SPD | +154 | +154 | +194 | −40 | −7,3 | −8,4 |

## Was den Unterschied erklärt

Wir setzen die [sechs Familientypen](ergebnisse/zerlegung.csv) zunächst mit unseren Anteilen ein. Danach ändern wir für eine **separate Gegenprobe** ihre Gewichtung nach dem Ausgangsnetto. Die Programmeffekte bleiben unverändert. „Auslegung“ ist die messbare Differenz zwischen beiden eigenen Läufen. Der Rest enthält unter anderem unbekannte Unterschiede in der Verteilung innerhalb der Typen, im Leistungsbezug und im Rechenverfahren. Die Zerlegung ist rechnerisch exakt vor Rundung. Sie kann diese Ursachen im Rest nicht einzeln identifizieren.

| Beitrag zum Abstand in €/Jahr | Familientypen | Ausgangsnetto | Auslegung | Ungeklärter Rest |
|---|---:|---:|---:|---:|
| AfD | −264 | +53 | −329 | −308 |
| BSW | −222 | +78 | −513 | +100 |
| CDU/CSU | −94 | +29 | −59 | −90 |
| FDP | −128 | +52 | +1 | +74 |
| Grüne | −4 | +4 | 0 | −50 |
| Die Linke | +71 | +47 | +674 | +207 |
| SPD | −10 | +7 | 0 | −37 |

Die [Umstellung in einzelnen Schritten](ergebnisse/auslegung.csv), die [Rechnungen mit und ohne einzelne Blöcke](ergebnisse/regeln.csv) und [91 Gegenproben](ergebnisse/annahmen.csv) zeigen, wie empfindlich die Ergebnisse sind.

* **Die Linke.** Schon mit den veröffentlichten Annahmen kommen wir auf −393 € gegenüber −718 €. Die [Programmfassung, S. 11 und 16](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=11) nennt 85.000 € für den Grenzsteuersatz von 53 %. Der Wechsel von 70.000 auf 85.000 € hebt den Saldo um 421 € auf +28 €. Die entfallende Kindergeldanrechnung im Bürgergeld bringt im Durchschnitt weitere 253 €. Auf Staatsseite werden aus +32,2 Mrd. € im Nachbau −0,9 Mrd. € im Hauptlauf. Mit zusätzlicher Gewichtung auf die Tiefe der Armut sind es +1,0 Mrd. €. Selbst das Vorzeichen dieses Saldos ist unsicher.
* **AfD.** Der Verzicht auf die umstrittene pauschale Senkung aller Grenzsätze um einen Punkt erklärt −227 €. Bei vollem Familiensplitting entfällt im Hauptlauf der zusätzliche Kinderfreibetrag, weitere −51 €. Die Vorrangprüfung zwischen Wohngeld und Altersgrundsicherung trägt nochmals −51 € bei. Der ungeklärte Rest ist hier besonders groß. Allein im obersten Zehntel fehlen zum ifo-Wert 3.010 €.
* **BSW.** Für die Gleichbehandlung der Kinder fehlen eindeutige Beträge. Das ifo hebt das Kindergeld auf 379 € im Monat an. Unser vorsichtiges Szenario setzt einen einheitlichen Vorteil von 255 € ohne ergänzenden Kinderfreibetrag an. Das senkt das Mittel um 513 €. Bei Paaren mit drei oder mehr Kindern sinkt die eigene Rechnung von +9.917 auf +4.895 €. Das ifo weist +8.667 € aus.
* **CDU/CSU.** Im untersten Zehntel ergeben sich +92 € bei ifo und −2 € im Nachbau. Bei sofortiger Vermögensprüfung statt der Karenzzeit sinkt unser Wert weiter auf −354 €. 56 % dieser Gruppe gewinnen, 17 % verlieren. Die Verluste dieser Minderheit wiegen im Mittel schwerer. Ihre Höhe hängt an der Zuordnung liquider Rücklagen.
* **FDP.** Die Beiträge aus dem Familienmix und den übrigen Unterschieden heben sich fast auf. Bei Alleinerziehenden mit drei oder mehr Kindern stehen +445 € im Hauptlauf −594 € beim ifo gegenüber. Bei uns steigen dort die Bürgergeldzahlungen um 4.156 €, während Wohngeld und Kinderzuschlag zusammen um 5.061 € fallen. Steuern und Beiträge drehen das Ergebnis wieder ins Plus. Die tatsächliche Leistungswahl der Vergleichsfälle bleibt unbekannt.
* **Grüne.** Im obersten Zehntel stehen −1.899 € bei uns −1.376 € beim ifo gegenüber. Begrenzen wir das Brutto der eingefügten Spitzenfälle testweise auf 250.000 €, steigt das Gesamtmittel von −28 auf +65 €. Die Reform kleiner Jobs kostet in unserem Paket 95 € je Einheit. Das zeigt, welche Annahmen das Vorzeichen ändern können. Die ifo-Einzelfälle sind unbekannt.
* **SPD.** Im eigenen Paket entlastet der neue Tarif um 230 €, die progressive Kapitalbesteuerung belastet um 117 €, jeweils gegenüber dem Paket ohne den betreffenden Block. Ohne modellierte Kapitaleinkünfte steigt der Gesamtsaldo auf +269 €. Bei einer weitergehenden Umwandlung von Minijobs sinkt er auf +46 €. Diese Gegenproben erklären mögliche Mechanismen, der genaue Grund für den Abstand bleibt offen.

## Was bei den unteren und oberen Einkommen ankommt

Jeweils jährliche Änderung je Kernfamilie in den untersten bzw. obersten 10 % der Personen nach bedarfsgewichtetem Ausgangsnetto. Die letzten beiden Spalten beziehen sich auf alle Recheneinheiten. Der Rest bleibt auf den Cent unverändert.

| Programm | Unten € | ifo unten € | Oben € | ifo oben € | Gewinnen % | Verlieren % |
|---|---:|---:|---:|---:|---:|---:|
| AfD | +114 | +175 | +8.190 | +11.200 | 88,7 | 0,5 |
| BSW | +129 | +380 | +6.670 | +6.960 | 92,3 | 1,5 |
| CDU/CSU | −354 | +92 | +6.185 | +6.344 | 92,3 | 3,2 |
| FDP | +153 | −13 | +10.873 | +10.862 | 92,7 | 1,8 |
| Grüne | −14 | −79 | −1.899 | −1.376 | 56,0 | 18,8 |
| Die Linke | +2.877 | +2.000 | −20.566 | −21.244 | 86,2 | 12,9 |
| SPD | +15 | +37 | −2.004 | −2.032 | 67,5 | 5,9 |

Auch die Ausgangslage unterscheidet sich. Bei uns beträgt das Jahresnetto im Mittel 43.160 € gegenüber 44.630 € beim ifo. Im untersten Zehntel sind es 14.029 gegenüber 11.678 €, im obersten 124.863 gegenüber 125.014 €. Die Personen der beiden Studien sind nicht identisch.

Bei der [Einkommensverteilung](ergebnisse/sozial.csv) müssen wir zwei Fragen auseinanderhalten. Beim BSW sinkt der Anteil unter der ursprünglichen Einkommensgrenze im Modell von 15,99 % auf 14,24 %. Relativ zur neuen Mitte steigt er auf 18,45 %. Bei der Linken sinken beide Anteile auf 9,49 bzw. 11,86 %. Alle vier Werte gelten vor einer zusätzlichen Finanzierung.

## Wie belastbar ist die Rechnung?

Die [31 Vorgaben](ergebnisse/kalibrierung.csv) betreffen ausschließlich den Ausgangszustand. Der Gini-Index liegt bei 30,45 gegenüber 30,1 in EU-SILC, das monatliche Wohngeld bei 305 gegenüber 296 €. Die jährliche Kindergeldsumme liegt mit 53,75 unter 55,32 Mrd. €. **Die Armutslücke der Minderjährigen wird deutlich unterschätzt.** Der Median der betroffenen Kinder liegt nur 7,6 % unter der amtlichen Grenze, in [EU-SILC 2025](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Lebensbedingungen-Armutsgefaehrdung/Tabellen/armutsluecke-zvgl.html) sind es 19,2 %. Das macht genaue Aussagen zur Kinderarmut besonders unsicher.

Die [drei Gewichtungen](ergebnisse/gewichtung.csv) ändern bei keiner Partei das Vorzeichen des mittleren Haushaltseffekts. Andere Annahmen wirken stärker. Legen wir bei Paaren mit zwei Löhnen ohne Altersrente beide Löhne auf eine Person, kippt das Ergebnis der Linken auf −348 €. Eine durchgehende statt zweistufige Progression hebt es auf +1.186 €. Das sind bewusste Belastungsproben. Geprüfte Rechenregeln und passende Randsummen reichen für eine empirische Bestätigung nicht aus.

## Reproduktion

Im Projektstamm mit Python ab 3.9 und Standardbibliothek ausführen. Die Rechnung arbeitet offline.

```sh
python3 -B -m forschung.simulation.steuer.pruefen --lokal
python3 -B -m unittest forschung.test_steuer_simulation
```

Danach `output/forschung/simulation/steuer/index.html` öffnen. Die Auswahl umfasst sieben Programme, 17 Gesamt- und Gruppenwerte sowie vier Finanzierungswege im [Zusatzlauf 2026–2029](ergebnisse/folge.csv). Die lokale Ansicht enthält die aggregierten Daten. Die drei zusätzlichen CSV-Dateien enthalten die synthetischen Profile, die nach Bezug und Rang aufgeteilten Jahresrechnungen sowie die Belastung von 100 € zusätzlichem Monatslohn. `--ziel` ändert den lokalen Ordner. `--schreiben` erneuert die zehn versionierten Ergebnistabellen. Ohne diese Option müssen alle zehn exakt übereinstimmen.

Die [erste gemeinsame Rechnung](../README.md) mit übernommenen Studienwerten und die damaligen Vergleiche auf 172 bzw. 96 ausgewählten Profilen bleiben als frühere Rechenstände erhalten. Die neue Rechnung verwendet alle Profile des neuen Bestands. Die beiden Ergebnisse werden nicht addiert.
