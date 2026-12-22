# Was der Haushalt im nächsten Monat nachholen kann

[Ausgangsrechnung](Resilienz.md) · [Berechnung](aufschub.py) · [Gegenproben](../../../../test_aufschub2015.py) · [Messung von Entbehrung und Teilhabe](../../../../../forschung/p07/Teilhabe.md) · [Ereignisse und Betroffenheit](Exposition.md)

Ein Kind kann eine ausgefallene Mahlzeit am Folgetag kaum nachholen. Einen Kleiderkauf kann die Familie vielleicht auf den nächsten Monat verschieben. Die bisherige Rechnung wertet jede ungedeckte Ausgabe außerhalb der Warmmiete als endgültigen Verzicht. Wir prüfen, wie viel bei einem späteren Kauf übrig bleibt und wie sich das auf künftige Rücklagen auswirkt.

## Einzelbeispiel mit gemeinsamem Antragsbeginn

Im [Zahlungsjournal](Leistungsverlauf.md) fehlen nach 500 € Startguthaben, 300 € zinsfreiem Kredit und vorrangig gezahlter Warmmiete im Februar 49,34 €. Wenn sich die Hälfte verschieben lässt, entfallen 24,67 € sofort. Im März kann die Familie nach Eingang der Nachzahlung alle Schulden tilgen und für 24,67 € nachkaufen. Am Monatsende bleiben 1.304,67 € Guthaben. Ohne Nachkauf wären es 1.329,34 €.

Die Verrechnung erfolgt pro Monat in Cent. Nach dem laufenden Bedarf werden alte Erstattungen, Mietrückstände und Kredit getilgt. Erst danach stehen Mittel für den verschobenen Kauf aus dem Vormonat zur Verfügung. Die neue Rücklage sinkt um den Nachkauf. Was nach einem Monat weiter fehlt, entfällt endgültig. Beim Aufschieben runden wir auf volle Cent ab. Das letzte Verschiebungsfenster reicht über Januar 2016 hinaus. Dieser Teil bleibt ausdrücklich offen. Die Bilanz je Verlauf lautet

> Summe aller ursprünglichen Monatslücken außerhalb der Warmmiete = Nachkäufe + endgültig entfallene Ausgaben + offener Betrag am Ende.

## 4.608 gepaarte Verläufe bei gestaffelten Bewilligungen

Wie in der [Resilienzrechnung](Resilienz.md) nehmen wir im folgenden Ausschnitt die Lohnuntergrenze, eine Stundenkürzung und ein höheres Austrittsrisiko an. Je Profil stehen 500 € zu Beginn und ein zinsfreier Rahmen von 300 € zur Verfügung. Die Variante mit 100 % dient als bewusst extreme Gegenprobe. Die Anteile sind frei gewählt. Alle Beträge sind Mittelwerte der 13-Monats-Summen in Euro über die **gesamte** künstliche Gruppe.

| Zuerst bezahlt | Aufschiebbar | Lücke im jeweiligen Monat, summiert | Nachgekauft | Endgültig entfallen | Am Ende offen |
|---|---:|---:|---:|---:|---:|
| Übriger Bedarf | 0 % | 49,82 | 0,00 | 49,82 | 0,00 |
| Übriger Bedarf | 50 % | 54,96 | 26,82 | 27,48 | 0,66 |
| Übriger Bedarf | 100 % | 57,22 | 55,44 | 0,00 | 1,77 |
| Warmmiete | 0 % | 178,62 | 0,00 | 178,62 | 0,00 |
| Warmmiete | 50 % | 188,71 | 85,27 | 102,16 | 1,28 |
| Warmmiete | 100 % | 195,71 | 176,67 | 15,62 | 3,42 |

Durch getrennte Rundung der Mittel kann ein Cent Differenz entstehen. Die Ausgangslücken steigen mit dem Aufschub, weil jeder Nachkauf die später nutzbare Reserve verringert. Bei Vorrang der Miete und 50 % Aufschub entfallen insgesamt 102,16 €. Gegenüber demselben Profil ohne Reform unter derselben Zahlungsregel sind es im Mittel 10,16 € mehr. Weder der Gesamtbetrag noch die Differenz sind deutschlandweite Schätzungen. Ein am Stichtag laufender Engpass kann länger dauern, als das Beobachtungsfenster zeigt.

## Was aus der Gesamtlücke für einzelne Ausgaben folgt

Für eine zweite Rechenprobe verteilen wir den monatlichen übrigen Bedarf auf 300 € für Ernährung, 70 € für Mobilität, 40 € für soziale Aktivitäten und einen Rest. Diese Werte dienen nur der Demonstration. Es sind weder amtliche Ausgabenanteile noch Empfehlungen. Bei Bedarf B, fehlenden Mitteln F und Teilbudget A liegt der Kürzungsbetrag für diesen Posten zwischen max(0, F − (B − A)) und min(F, A). Beide Enden sind für den einzelnen Posten erreichbar. Mehrere Obergrenzen lassen sich nicht gleichzeitig ausschöpfen.

Bei 50 % Aufschub und vorrangig gezahlter Miete ergibt sich je Profil über 13 Monate im Mittel eine anfänglich ungedeckte Summe von 40,04 bis 107,09 € bei der Ernährung, 6,24 bis 29,37 € bei der Mobilität und 3,42 bis 17,19 € für soziale Aktivitäten. Die Grenzen gelten vor nachträglichen Käufen. Ein fehlender Euro identifiziert weder eine ausgefallene Mahlzeit noch einen Tag ohne Kontakte. Dafür brauchen wir die getrennten Angaben aus [P07](../../../../../forschung/p07/Teilhabe.md). S7, G3 und Lebenszufriedenheit bleiben leer.

## Wiederholen

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.aufschub --ausgabe output/forschung/teilhabe/aufschub
python3 -B -m unittest pilot.test_aufschub2015 pilot.test_resilienz2015
```

In `ergebnis.json` enthält `vergleich.miete_zuerst.50.beides` die mittleren Ergebnisse ohne und mit Reform sowie gepaarte Differenzen. Bei `kredit` hat der übrige Bedarf Vorrang. `anhebung` hält die beiden zusätzlichen Betriebsreaktionen aus der Rechnung heraus. `monate` erfasst Monate mit ungedecktem Bedarf oder offenen Rückständen, `laengste_folge` deren längste zusammenhängende Dauer und `am_ende_belastet` den Anteil mit laufender Belastung im Januar 2016. Eine Verzögerung von mehr als einem Monat, Zinsen, Fälligkeiten innerhalb des Monats oder psychische Folgen werden hier nicht geschätzt.
