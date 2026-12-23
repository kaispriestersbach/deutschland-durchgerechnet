# Einkommensverteilung und Paarlöhne 2025

**Arbeitsfassung für #92 und #81.** Die Fortschreibung trifft die Verteilung der Haushaltseinkommen nur teilweise. Eine realistischere Zuordnung der Löhne innerhalb von Paaren verändert vor allem die errechneten Wirkungen beim BSW und bei der Linken. Die ursprünglichen 303 Haushaltsprofile und ihre Gewichte bleiben für den Vergleich erhalten.

[Quellen und Rechenweg](Methode.md) · [Datenbasis 2025](../jahr2025/README.md) · [Steuern und Transfers in allen Varianten](ergebnisse/vergleich.csv)

## Was der Mikrozensus zeigt

Monatliches Haushaltsnetto, ohne Äquivalenzgewichtung. Alle Angaben sind Anteile innerhalb der jeweiligen Gruppe. Der letzte Vergleich zieht den fortgeschriebenen unterstellten Mietwert ab, soweit er in der EVS-Ausgangszelle vorliegt.

| Einkommensbereich | Mikrozensus 2025 | Fortschreibung | Probe ohne bekannten Mietwert |
|---|---:|---:|---:|
| Unter 1.500 € | 16,0 % | 12,8 % | 12,8 % |
| Unter 2.000 € | 27,2 % | 18,1 % | 18,1 % |
| Unter 3.000 € | 50,2 % | 43,2 % | 43,7 % |
| 4.000 bis unter 5.000 € | 11,9 % | 0,2 % | 16,7 % |
| Ab 5.000 € | 21,9 % | 38,6 % | 21,9 % |
| Nur Alleinlebende, unter 2.000 € | 53,3 % | 37,7 % | 37,7 % |

Die obere Gruppe reagiert extrem auf den Einkommensbegriff. Viele Profile teilen sich dasselbe Gruppenmittel und überschreiten eine Klassengrenze gemeinsam. Die fast genaue Übereinstimmung ab 5.000 € bei der zweiten Definition reicht daher als Bestätigung der Verteilung nicht aus. Unter 2.000 € fehlen auch in dieser Probe 9,1 Prozentpunkte, bei Alleinlebenden sogar 15,6 Punkte. Die amtlichen Werte blieben von der Anpassung ausgeschlossen. [Alle elf Klassen](ergebnisse/verteilung.csv).

Auch die Auswertbarkeit ist ungleich verteilt. Unter 2.000 € sind 95,2 % des jeweiligen Modellgewichts für die Transferrechnung nutzbar, zwischen 3.000 und 4.000 € nur 52,4 %. [Abdeckung](ergebnisse/abdeckung.csv). Die aufgeteilten Löhne ändern das Brutto und den beschreibenden Nettoausgangswert der Haushalte nicht. Wir prüfen die fortgeschriebene Verteilung, ohne die Profile an die Prüfwerte anzupassen.

## Was die Aufteilung der Löhne bewirkt

Der Vergleich verwendet dieselben 183 Ausgangsprofile mit 75,71 % des Gewichts. Aus diesen entstehen 257 Teilprofile. Werte in Euro je Modellhaushalt und Jahr gegenüber der jeweiligen Referenz 2025, vor zusätzlicher Finanzierung. Der Weg »Vorrang« berücksichtigt die modellierte Wahl zwischen Grundsicherung und Wohngeld mit Kinderzuschlag bei voller Antragstellung. Die Spanne enthält die vier alternativen Paarannahmen und das neue Hauptmodell.

| Ausschnitt | Ein Lohn | Paarmodell | Veränderung | Spanne der Paarvarianten |
|---|---:|---:|---:|---:|
| AfD | 2.089 | 2.029 | −59 | 2.027–2.029 |
| BSW | 3.597 | 4.173 | +575 | 4.156–4.207 |
| CDU/CSU | 1.108 | 1.105 | −3 | 1.104–1.108 |
| FDP | 1.919 | 1.845 | −75 | 1.833–1.845 |
| Grüne | 227 | 257 | +30 | 254–259 |
| Linke | 1.768 | 2.892 | +1.124 | 2.873–2.961 |
| SPD | 401 | 398 | −3 | 398–399 |

Veränderungen sind vor der Rundung auf Euro berechnet. Es handelt sich um Unterschiede in der **Wirkung der Programmausschnitte**, keine Einkommensgewinne durch Aufnahme einer zweiten Arbeit.

**Warum die Beiträge so wichtig sind.** Ein kinderloses Modellpaar mit 100.000 € Jahresbrutto zahlt in der Referenz bei einem einzigen Lohn 17.483 € Arbeitnehmerbeiträge. Bei zwei Löhnen von je 50.000 € sind es 21.550 €, weil die Beitragsgrenzen je Person greifen. Im Ausschnitt der Linken fallen in beiden Fällen 19.350 € an. Allein dadurch wechselt die Beitragswirkung für dieses Beispiel von −1.867 auf +2.200 €.

Über alle 183 Haushaltsprofile setzt sich der Unterschied folgendermaßen zusammen. Positive Zahlen bedeuten mehr Entlastung als im Einverdienerlauf.

| Veränderung in Euro | Steuern inkl. Gutschrift | Beiträge | Bedarfsabhängige Leistungen | Summe |
|---|---:|---:|---:|---:|
| Linke | +288,59 | +795,40 | +39,56 | +1.123,54 |
| BSW | −251,87 | +845,33 | −18,08 | +575,37 |
| FDP | −85,52 | +36,07 | −25,26 | −74,72 |

Die einzeln gerundeten Posten können um einen Cent abweichen. Beim BSW wirkt insbesondere der je Erwerbsperson modellierte Beitragsfreibetrag. Kindergeld, Klimageld, Preise und Vermögensteuer verändern sich durch die Lohnaufteilung im Mittel nicht. Die bedarfsabhängigen Referenzansprüche steigen im Modell von 909 auf 942 € jährlich. [Zahlungen je Teilprofil in Jahrescent](ergebnisse/transfer.csv).

## Grenzen der Auswertung

- Mit festgehaltenen bedarfsabhängigen Transfers sind 208 Ausgangsprofile bzw. 86,53 % des Gewichts auswertbar. Die [Ergebnistabelle](ergebnisse/vergleich.csv) enthält außerdem den Bürgergeldweg »Vollbezug« und alle Einzelposten. Differenzen zwischen Mittelwerten mit verschiedenen Nennern isolieren keine Transferwirkung.
- Für 196 Ausgangsprofile bzw. 86,19 % sind [äußere Grenzen](ergebnisse/grenzen.csv) möglich. Im Paarmodell reichen diese im Weg Vorrang bei der Linken von 2.728 bis 3.183 € und beim BSW von 3.808 bis 4.001 €. Sie betreffen nur fehlende frühere Zahlbeträge. Die 13 zusätzlich einbezogenen Fälle ändern den Nenner. Die Bereiche sind keine Konfidenzintervalle für die Tabelle oben.
- Die Richtung der Änderung gegenüber einem Lohn ist in allen vier Paarproben für alle sieben Ausschnitte gleich. Das sagt wenig über die fehlende Streuung der Haushaltsnettos aus. Vor einer Hochrechnung sollten wir insbesondere die Verteilung innerhalb der EVS-Zellen und die Abgrenzung von Geld- und Sachleistungen verbessern und erneut an zurückgehaltenen Daten prüfen. Weder die Bevölkerung noch die vollständigen Wahlprogramme sind durch diese Rechnung repräsentativ abgebildet.
