# Was ändert die Fortschreibung der Haushalte auf 2025?

**Arbeitsfassung für #92 und #81, 23. Dezember 2026.** Die Datenbasis verändert die geschätzten Jahresbeträge erheblich. Der größte Rückgang im Vergleich derselben Haushalte entfällt auf den Ausschnitt der Linken. Bei den Grünen wechselt die Richtung der Veränderung, sobald fünf zusätzlich auswertbare Profile hinzukommen. Das spricht dafür, Ergebnisse immer zusammen mit ihrer Auswahl zu zeigen.

[303 Haushaltsprofile](ergebnisse/haushalte.csv) · [Vergleich aller Rechenwege](ergebnisse/vergleich.csv) · [Einzelschritte](ergebnisse/zerlegung.csv) · [Annahmen und Datenquellen](Methode.md)

## Gleiche Regeln, andere Haushaltsdaten

Die Zahlen zeigen den gewichteten Vorteil eines Modellhaushalts in **Euro pro Jahr** gegenüber der jeweiligen Referenz, vor zusätzlicher Finanzierung. Für beide Datenstände gelten dieselben [R2-Regeln für 2025](../../programmauftrag/r2/abgleich/Methode.md). Auch die erste Spalte vergleicht also Programmausschnitte mit der Referenz 2025. Sie beschreibt keine Reform im Jahr 2018. Im Weg »Vorrang« vergleichen wir bei voller Antragstellung Bürgergeld mit der modellierten Alternative aus Wohngeld und Kinderzuschlag.

| Ausschnitt | Basis 2018 | Beträge 2025 inkl. Unterkunft | Zusätzlich neue Gewichte | Zusätzlich neue Auswahl |
|---|---:|---:|---:|---:|
| Profile | 178 | 178 | 178 | 183 |
| Anteil am Modellgewicht | 68,97 % | 68,97 % | 69,07 % | 75,71 % |
| AfD | 1.709 | 2.234 | 2.197 | 2.089 |
| BSW | 3.119 | 3.646 | 3.605 | 3.597 |
| CDU/CSU | 853 | 1.183 | 1.163 | 1.108 |
| FDP | 1.250 | 2.045 | 2.001 | 1.919 |
| Grüne | 215 | 215 | 213 | 227 |
| Linke | 3.240 | 1.660 | 1.697 | 1.768 |
| SPD | 351 | 397 | 390 | 401 |

**Die erste und zweite Spalte isolieren den Wechsel der Geldbeträge bei gleicher Auswahl und Gewichtung.** Beispiel Linke, jeweils auf den ursprünglichen 178 Profilen. Mit neuen Einkommen und Ausgaben sinkt der Vorteil von 3.240 auf 1.913 €, mit neuen Beständen auf 1.682 € und mit aktualisierten Unterkunftskosten auf 1.660 €. In dieser Differenz von rund −1.580 € entfallen −665 € auf die veränderte Beitragswirkung und −562 € auf den kleineren zusätzlichen Betrag aus den drei bedarfsabhängigen Leistungen. Die Annahme eines einzigen Erwerbseinkommens auch bei Paaren ist gerade bei Beitragsgrenzen folgenreich.

**Die letzten beiden Spalten trennen Gewichtung und Auswahl.** Alle 178 bisherigen Profile bleiben auswertbar. Bei drei weiteren Teilprofilen Alleinlebender und zwei von Paaren bleiben die Ansprüche auch beim höchsten zulässigen früheren ALG-II-Anteil null. Die fünf Fälle machen 6,65 Prozentpunkte des neuen Gesamtgewichts aus. Bei den Grünen sinkt der Mittelwert vor ihrer Aufnahme leicht von 214,97 auf 212,56 €, danach steigt er auf 227,04 €.

## Steuern und Transfers auf den 183 Profilen

| Ausschnitt | Einkommen- und Kapitalsteuer inkl. Soli und Gutschrift | Sozialbeiträge | Bürgergeld bzw. Programmleistung, Wohngeld und KiZ | Übrige Posten | Gesamt |
|---|---:|---:|---:|---:|---:|
| AfD | 2.123 | 0 | −34 | 0 | 2.089 |
| BSW | 2.466 | 1.053 | −80 | 159 | 3.597 |
| CDU/CSU | 641 | 378 | −43 | 132 | 1.108 |
| FDP | 1.748 | 378 | −206 | 0 | 1.919 |
| Grüne | 217 | 0 | 10 | 0 | 227 |
| Linke | 243 | −254 | 906 | 873 | 1.768 |
| SPD | 366 | 0 | −10 | 45 | 401 |

Positive Werte erhöhen das Haushaltsbudget. Die übrigen Posten umfassen Kindergeld, Klimageld, Preise und Vermögensteuer. Einzelne Rundungen können die Summe verschieben. Die Referenz ergibt bei den 183 Profilen durchschnittlich 909 € bedarfsabhängige Leistungen im Jahr. Das ist ein modellierter Anspruch bei voller Antragstellung. [Zahlungen und Salden je Profil in Jahrescent](ergebnisse/transfer.csv).

Der Vergleich enthält zusätzlich »Vollbezug« mit Bürgergeld allein und »Programm fest« mit unveränderten bedarfsabhängigen Transfers. Letzterer umfasst 208 Profile mit 86,53 % des Gewichts und enthält auch Beiträge und weitere Programmkomponenten. Die Differenz seiner Mittelwerte zum Vorrang ist durch die andere Auswahl verzerrt. Für die Transferwirkung auf identischen Haushalten dient die Spalte »Bedarfsleistungen«.

## Was hält einer Gegenprobe stand?

- **Fehlende Beträge.** Für weitere 13 Fälle ist nur ein Bereich vertretbar. Auf denselben 196 Profilen mit den ursprünglichen Gewichten sind die [äußeren Grenzen](ergebnisse/grenzen.csv) im Weg Vorrang bei der Linken von 2.982–3.749 auf 1.710–2.187 € gesunken und bei der FDP von 985–1.225 auf 1.664–1.895 € gestiegen. Auch für AfD, BSW, Union und SPD liegen die neuen Grenzen über den alten. Bei den Grünen überlappen sie sich. Diese Grenzen betreffen ausschließlich den unbekannten früheren ALG-II-Betrag. Mit neuen Gewichten decken die 196 Profile 86,19 % ab. Die übrigen 13,81 % bleiben offen.
- **Lohnannahme.** Setzen wir statt des Nominallohnindex die Entwicklung der Bruttolohnsumme je Haushalt an, ändert sich der Vorteil bei den gleichen 183 Profilen für die FDP von 1.919 auf 2.121 € und für die Linke von 1.768 auf 1.435 €. Die Lohnsumme enthält auch Änderungen der Beschäftigung. [Alle sieben Gegenproben](ergebnisse/lohnprobe.csv).
- **Plausibilität.** Das modellierte monatliche Haushaltsnetto wächst über alle 303 Profile von 3.665 auf 4.583 € (+25,1 %). Das verfügbare Nettoeinkommen des Haushaltssektors je Haushalt wächst um 30,4 %. Die Begriffe weichen voneinander ab. Der Abstand von 5,3 Prozentpunkten bleibt sichtbar. Wir haben die Profile nicht auf diesen Wert nachjustiert. [Weitere Kontrollen](ergebnisse/kontrolle.csv).

Die Rechnung bildet ausgewählte Maßnahmen ab. Struktur innerhalb der Haushaltstypen, tatsächliche Inanspruchnahme, individuelle Erwerbsverläufe und gemeinsame Verteilung von Einkommen, Vermögen und Miete sind 2025 nicht beobachtet. Aus den Mittelwerten lassen sich weder gesamtstaatliche Kosten noch eine Rangfolge vollständiger Wahlprogramme ableiten.
