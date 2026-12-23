# Was sparen Familien durch öffentlich finanzierte Leistungen?

**Interner Vergleich für #80 und #84 · 23. Dezember 2026**

Ein bisher übersehener Effekt ändert das Ergebnis für die Linke im Mischfall 2026 und 2027. Für 2026 steigt die durchschnittliche Budgetänderung von −24 auf +152 € je Kernfamilie. Die Tarifsenkung beim Deutschlandticket trägt rund 106 € bei, der Wegfall bisheriger Essensbeiträge rund 69 €. Beide Beträge würden einzeln ausreichen, um den bisherigen Fehlbetrag auszugleichen. Die Finanzierung hat größeren Einfluss. Bei alleiniger Kreditaufnahme beträgt das neue Mittel +1.057 €, bei voller Umlage nach Einkommen −754 €.

[Quellen, Formeln und Grenzen](Methode.md) · [Leistungskonten](ergebnisse/konten.csv) · [Jahresergebnisse](ergebnisse/jahre.csv) · [Gruppen und Gegenproben](ergebnisse/gruppen.csv) · [Finanzierungsvergleich](ergebnisse/wechsel.csv)

## Vergleich 2026

Alle Beträge sind Jahreswerte in Preisen von 2025. Im Mischfall wird die halbe Restlücke nach positivem Ausgangsnettoeinkommen verteilt, der Rest mit Kredit finanziert. Die ersten drei Zahlenspalten zeigen Mittelwerte in Euro über **alle** synthetischen Kernfamilien einschließlich Alleinstehender. „Bisher“ und „neu“ enthalten auch die übrigen erfassten Programmteile und die Restfinanzierung. Die letzte Spalte zeigt die zusätzliche Entlastung in Mrd. € über alle Modellfamilien. Die Werte sind separat gerundet.

| Programmausschnitt | Bisher | Ersparnis | Neu | Ersparnis in Mrd. € |
|---|---:|---:|---:|---:|
| AfD | +1.338 | 0 | +1.338 | 0 |
| BSW | +1.925 | +69 | +1.994 | 3,41 |
| CDU/CSU | +551 | 0 | +551 | 0 |
| FDP | +1.166 | 0 | +1.166 | 0 |
| Grüne | −350 | +98 | −252 | 4,81 |
| Die Linke | −24 | +176 | +152 | 8,63 |
| SPD | −216 | +69 | −147 | 3,41 |

**Was die Null bedeutet.** Bei AfD, CDU/CSU und FDP ist in den bisher erfassten neuen Ausgaben kein weiterer bezifferbarer Wegfall laufender Eigenzahlungen enthalten. Geldleistungen und Löhne sind bereits berücksichtigt. Investitionen, zusätzliche Förderung und gebundene Vorsorge können einen Wert haben, der in diesem Maß fehlt. Kein vollständiger Programmvergleich und keine Rangliste.

## Wer tatsächlich weniger zahlen könnte

* **Mittagessen.** Von 6,746 Mrd. € zusätzlichem Aufwand bei BSW, Linken und SPD entsprechen im Modell 1,660 Mrd. € bisherigen Kita- und 1,750 Mrd. € Schulbeiträgen. Neue Nutzer können von der Leistung profitieren, ohne vorher eine entsprechende Rechnung bezahlt zu haben. Wer bereits über das Bildungspaket befreit ist, spart bei der Gebühr nichts mehr. Über alle Einelternfamilien mit ein oder zwei Kindern ergibt sich ein Jahresmittel von 281 €, bei Paaren mit ein oder zwei Kindern von 388 €. Unterschiede in der Altersstruktur und im modellierten Transferbezug wirken mit.
* **Deutschlandticket.** Bei zwölf selbst bezahlten Standardmonaten beträgt die Ersparnis 108 € bei den Grünen und 588 € bei der Linken. Ohne Abo entfällt dieser Effekt. Über alle Familien liegen die Mittel bei 20 bzw. 106 €. Tarifmix und Ticketmonate stammen aus verschiedenen Jahren. Eine exakte Zuordnung zu Einkommen und Wohnort ist offen.
* **Strom.** Bei angenommener Weitergabe von 60 % kommen von 12,329 Mrd. € Zuschuss bei den Grünen 3,854 Mrd. € als niedrigere private Rechnung an. Bei der SPD beginnt der modellierte Deckel erst 2027. Dann steigt die jährliche Entlastung inklusive Essen auf 5,525 Mrd. € oder rund 113 € je Kernfamilie. Die Weitergabe ist für die konkreten Vorschläge nicht gemessen.

Die Differenz zwischen Mehrausgabe und Ersparnis kann unter anderem neue Nutzungen, andere Leistungsempfänger und zusätzliche Kosten umfassen. Sie misst keinen Effizienzverlust.

## Was hält den Gegenproben stand?

2026 wechseln 16 von 728 Gruppenmitteln gegenüber dem [Ausgabenstand](../ausgaben/README.md) innerhalb derselben Finanzierung von Minus zu Plus. Elf bleiben in allen drei Varianten positiv. Die 728 Vergleiche umfassen sieben Ausschnitte, vier Finanzierungen und 26 teils überlappende Gruppen. Sie geben keinen Bevölkerungsanteil an.

* **Stabil innerhalb des Mischfalls.** Bei der Linken bleibt das Gesamtmittel 2026 auch bei enger Abgrenzung mit +140 € positiv. Bereits rund 14 % der im Hauptfall angesetzten Ersparnis würden den früheren Fehlbetrag aufheben. Im Jahr 2027 steigt der Wert von −20 auf +156 €. 2028 und 2029 war er bereits zuvor positiv.
* **Empfindlich bei Familien.** Bei den Grünen wechselt der Saldo von Paaren mit mindestens drei Kindern im Mischfall von −114 auf +55 €. Ohne Weitergabe beim Strom bleiben −87 €. Bei gleicher Ticketverteilung liegt die Schwelle bei etwa 37 % Weitergabe.
* **Zu knapp für eine belastbare Aussage.** Bei der SPD kommt das zweite Einkommensdezil im Mischfall auf +0,69 €. Die engere Abgrenzung ergibt −3,07 €, die alternative Zuordnung −3,96 €.

In jedem der vier Modelljahre wechselt bei allen sieben Ausschnitten das Gesamtmittel zwischen den Finanzierungswegen das Vorzeichen. Die bisherige Aussage zur Finanzierung bleibt bestehen. Weitere Verfeinerungen der Verteilung lohnen sich erst mit Daten, die bisherige Zahlung und Leistungsbezug für dieselben Haushalte zeigen, oder mit einer konkret geänderten Finanzierungsregel.

## Reproduktion

Vom Projektstamm mit Python 3 und Standardbibliothek ausführen.

```sh
python3 -B -m forschung.simulation.nutzen.pruefen
python3 -B -m unittest forschung.test_programmnutzen
```

Der erste Befehl erzeugt alle vier Tabellen im Speicher und prüft sie byteweise. Mit `--schreiben` werden sie erneuert. Der Nullfall repliziert 2.912 bisherige Gruppenmittel und die Staatsrechnung in 112 Jahresläufen. Die technischen Prüfungen bestätigen Rechenwege und Gegenbuchungen. Die Verteilung innerhalb der Gruppen bleibt empirisch offen.
