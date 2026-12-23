# Wie die gemeinsame Rechnung entsteht

[Ergebnisse für sieben Ausschnitte](README.md) · [Steuer- und Transferregeln](../steuer/Methode.md) · [Weitere Kanäle](../Methode.md) · [Ausgangspunkt #80](../../programmauftrag/r1/Methode.md)

Die Rechnung setzt auf dem [Simulationsstand b51a1e2](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/b51a1e24a8e8cf355bc4551a79d3b98da0cbfeab/forschung/simulation) auf. Die Rechnung verändert #81 nicht. Die späteren separaten R2-Stände 2c345f5 und 3473c50 aus #98 sind keine Eingaben dieses Laufs. Die früheren ifo-Gruppenwerte werden ausschließlich für den Vergleich der Modellstände verwendet. Ihre öffentlichen Abgrenzungsreste, etwa die 52,8 Mrd. € bei der Linken im früheren Reaktionslauf, werden weder auf Haushalte verteilt noch als Finanzierungsquelle eingesetzt.

## Bevölkerung und Zahlungen

1. [Bestand](../steuer/bestand.py) und [Kalibrierung](../steuer/ergebnisse/kalibrierung.csv) ergeben synthetische Kernfamilien für 2025. Alle 5.243 Profile gehen mit ihrem vollen Gewicht in alle Rechnungen ein. Dieser Bestand ist eine Weiterentwicklung gegenüber den 267 EVS-Profilen von #92. Die beiden Grundgesamtheiten werden nicht zusammengezählt. Einkommens- und Vermögensverteilung, Konsum, Kinder, Haushaltsform und Bezug sind nur teilweise gemeinsam beobachtet.
2. [Gemeinsame Fälle](faelle.py) teilen die Profile nach tatsächlicher Modellauszahlung im Ausgangszustand und nach Dezilgrenzen. Für Bürgergeld, Grundsicherung, Wohngeld und Kinderzuschlag schneiden wir auf derselben Achse von null bis eins alle Bezugsgrenzen der Referenz, der sieben Hauptläufe und der sieben Studiennachbauten. Eine Familie behält dieselbe angenommene Antragsneigung. Positive und negative Zahlungen werden erst nach Kappung der Umlage und Zählung der Gewinner gemittelt. Die Aufteilung liefert einschließlich Vermögensgrenzen 9.903 Teilfälle. Sie vergrößert die empirische Stichprobe nicht.
3. Der PHF-Vermögensgruppe jedes Profils folgt die bereits angesetzte liquide Reserve. Für die zusätzliche Vermögensteuer verwenden wir dieselbe Gruppe. Nur im obersten Band liegen Stützstellen oberhalb der Freibeträge. Innerhalb dieses Bandes ordnen wir die Profile nach Brutto und bei Gleichstand nach Kennung. Wir verteilen die Stützstellen aus der [PHF-Rekonstruktion](../../programmauftrag/r2/kalibrierung/verteilung.py) aufsteigend, einschließlich der [Aufteilung in Betriebs- und Privatvermögen](../../programmauftrag/r2/kalibrierung/proben.py). Die Masse der Eigentümerfälle im oberen Band beträgt 10 % von 40,683 Mio. Haushalten. Zusätzliche Kernfamilien am unteren Rand dieses Bandes zahlen keine zweite Abgabe. Diese starke Rangbindung kann die Konzentration von Belastungen bei hohen Einkommen überzeichnen. Die sechs Bänder haben nach Kalibrierung der Kernfamilien nicht exakt die namensgebenden PHF-Anteile. Einzelfallbeträge für sehr große Vermögen sind besonders unsicher.
4. Die flache, mittlere und konzentrierte Spitze halten den Mittelwert im obersten Band konstant. Für BSW und Linke prüfen wir in jeder Variante die Aufkommensgleichheit mit der [alten Übertragung](../bestand.py) nach Bruttorang. Dort wurden erwartete Lasten verteilt. Jetzt bleiben einzelne hohe Lasten erkennbar. Der gestufte BSW-Tarif und die Freibeträge der Linken folgen dem [R2-Modell](../../programmauftrag/r2/tarife.py). Die Steuer ist aus dem Vermögensbestand zu zahlen. Liquidität, Ausweichen, Erbschaften und die Abschmelzung des Bestands sind offen.
5. [Rechnung](rechnung.py) koppelt die Steuer- und Transferbeträge einschließlich der Arbeitgeberänderung mit Lohn, Lebensmitteln, CO₂-Preis und Rückgabe, Betrieben, Renten und Vermögen. Die Ergänzungen sind zusätzliche Nettobeträge nach den Annahmen des [Grundmodells](../Methode.md). Eine erneute Einzelfallveranlagung nach jedem Zuschlag fehlt. Insbesondere können sich Transferentzug und Besteuerung zusätzlicher Löhne oder Renten anders entwickeln. Keine zusätzlichen Arbeits-, Konsum-, Investitions- oder Preisreaktionen außer den angesetzten Weitergabequoten. Steuerregeln und Bevölkerung werden in konstanten Modell-Euro von 2025 fortgeschrieben. Lohnuntergrenzen, Unternehmenspfade und Zinsen variieren jährlich. Es handelt sich um Änderungen gegenüber dem gemeinsamen Bezugspfad, ohne vollständige jährliche Rechtsfortschreibung.

## Buchungslogik

Die [Konten](ergebnisse/konten.csv) zeigen jährliche Nettodifferenzen in Mrd. €. Ein Plus steht für einen Zufluss oder eine eingesparte Ausgabe. Für jeden Posten ist die Summe aus Haushalten, Betrieben und öffentlichem Bereich null. Die öffentliche Seite ist weiter aufgeteilt. Die Schlüssel sind **Rechenannahmen vor internem Ausgleich** zur Prüfung der Zuordnung, keine belastbare Schätzung der gesetzlichen Ertragsanteile. Die Aufteilung verändert das konsolidierte Ergebnis nicht. Wie im R1-Versuch trägt ein zentraler Ausgleich die Restsalden. Ohne diesen Ausgleich sind Rückwirkungen etwa auf Beiträge, Rundfunkleistungen und kommunale Angebote offen.

| Posten | Empfänger oder Zahler und Aufteilung der öffentlichen Seite |
|---|---|
| est | Einkommensteuer, Modellschlüssel aus R1 für Bund, Länder, Kommunen von 50, 35 und 15 % |
| abgeltung, soli, gutschrift, kg, gs, kiz | Separate Kapitalsteuer, Solidaritätszuschlag, Gutschrift, Kindergeld, Altersgrundsicherung und Kinderzuschlag im Bundeskonto |
| sv, ag, rente | Beiträge der Versicherten und der Arbeitgeber sowie Altersrentenzuschläge bei den Kassen |
| uv, bg, wg | Unterhaltsvorschuss je 50, 25 und 25 % bei Bund, Ländern und Kommunen. Bürgergeld zu 80 % beim Bund, 20 % kommunal. Wohngeld hälftig bei Bund und Ländern |
| funk | Rundfunk als gesondertes Gegenkonto innerhalb der erweiterten öffentlichen Rechnung |
| lohn | Betrieb zahlt den Bruttolohnzuwachs. Haushalte erhalten 60 %. Der Rest geht je zur Hälfte an Kassen und Steuerkonto mit dem R1-Schlüssel |
| essen | Preisersparnis und Handelsspanne gegen den Umsatzsteuerposten, Modellschlüssel 50, 45 und 5 % für Bund, Länder und Kommunen |
| klima | Entlastung bei Haushalten und Firmen sowie Ausschüttungen gegen das Bundeskonto. Kein zweiter freier Erlöstopf |
| betrieb, vermoegen | Prämie bzw. Unternehmenssteuer hälftig gegen Bund und Länder. Vermögensteuer im Länderkonto |

Die [Programmübersicht](README.md) ordnet bezifferte Zahlungen und offene Gegenfinanzierungen ein. Ausgabenrahmen, unbezifferte Kürzungen und bloße Umbuchungen zwischen öffentlichen Ebenen ergeben keinen zusätzlichen Erlös. Bei der Union werden beispielsweise `union-18.4` bis `union-18.6` unter den in der Steuerrechnung beschriebenen Einschränkungen berücksichtigt. Im untersten Zehntel ergeben Steuern und Transfers zusammen −354,25 € und die anteilige CO₂-Rückgabe +69,34 €. Vor Umlage bleiben −284,91 €, nach 307,71 € Umlage −592,62 €. Dies ist die Wirkung der kombinierten Regeln. Eine isolierte Kausalzuordnung der gesamten Differenz zum Bürgergeld wäre unzulässig.

## Umlage, Kipppunkte und Wirkung

* Wir beginnen mit null zusätzlicher Schuld. Zum direkten öffentlichen Saldo kommt der Zins auf den Vorjahresstand mit negativem Vorzeichen. Nur ein Fehlbetrag wird umgelegt. Je nach Weg tragen Haushalte 0, 50 oder 100 % proportional zum positiven Ausgangsnetto oder 100 % nach Erwachsenenzahl. Die maximal zahlbare Umlage ist das nichtnegative verfügbare Geldeinkommen nach Reform. Ausfälle werden geliehen. Ein Überschuss bleibt Guthaben. Schuldenstand neu gleich Schuldenstand alt abzüglich des Saldos nach Zins und Umlage. Der Zinsgläubiger ist ein eigenes Gegenkonto. Alle Vergleichswege sind Szenarien.
* Für jeden Fall beträgt die tatsächliche Last das Minimum aus seinem Geldlimit und dem proportionalen Sollbetrag. Wir erhöhen den Umlageanteil von 0 bis 100 % und entfernen an jedem erreichten Geldlimit die entsprechende Steigung. Die erste Null der gewichteten Gruppensumme ist die ausgewiesene Grenze. Bei fehlendem Anfangsvorteil oder ausbleibendem Wechsel bleibt sie leer. Die Anteile sind weder Steuersätze noch Eintrittswahrscheinlichkeiten.
* [Gruppen](ergebnisse/gruppen.csv) zeigen Jahres-Euro, den Saldo relativ zum mittleren Ausgangsnetto, den gewichteten Median und die Anteile ab einem halben Cent Veränderung. Positive und negative Summen sind in Mrd. € angegeben. [Jahreskonten](ergebnisse/jahre.csv) enthalten die tatsächliche Umlage in Mrd. € und zusätzlich die Veränderung des Anteils unter 60 % des bedarfsgewichteten Medians in Prozentpunkten. Die feste Grenze verwendet den Ausgangsmedian, die bewegliche den Median nach Reform. Beide rechnen mit Geldeinkommen nach Umlage. Preiseffekte und Vermögensteuer sind nur im Budget enthalten.
* [Gegenproben](ergebnisse/annahmen.csv) zeigen 2026 bei halber Umlage den Hauptlauf, den eigenen Nachbau der ifo-Auslegung, je zwei Alternativen für Spitze, Investitionsbasis und Preisweitergabe, jeden der sieben Kanäle allein und ohne ihn sowie ein Nullpaket. Jedes Mal wird die Finanzierung neu ermittelt. Die Differenzen gegenüber dem Paket können wegen der Umlagegrenzen voneinander abweichen. Die staatlichen und betrieblichen Beträge sind Gesamtsalden und wiederholen sich je Gruppe.

## Abgleich der Modellstände

| Schritt für 2026 | Partei × Zehntel mit Wechsel | Partei × Familientyp mit Wechsel |
|---|---:|---:|
| [Frühere Inventur #101](https://github.com/kaispriestersbach/deutschland-durchgerechnet/pull/101) mit Reaktion | 38/70 | 21/42 |
| Gleiche erste Rechnung ohne Reaktion | 46/70 | 30/42 |
| Neuer Bestand mit eigenem Nachbau der ifo-Auslegung | 45/70 | 23/42 |
| Neuer Bestand mit eigener Programmauslegung | 44/70 | 25/42 |

Die [Brücke](ergebnisse/bruecke.csv) zerlegt die Veränderung jedes Gruppenmittels in dieser Reihenfolge. Der mittlere Schritt enthält gemeinsam die neue Bevölkerungsstruktur, die Verknüpfungen und den Modellnachbau. Ein reiner Bevölkerungseffekt ist daraus nicht identifizierbar. Bei der Union in D1 ergeben sich im Mischfall ausgehend von −84,61 € nacheinander −64,93 €, −100,93 € und −342,15 € **zusätzliche Änderungen**. Das führt zu −592,62 €.

Der [direkte Abgleich](ergebnisse/abgleich.csv) mit dem bereits auf denselben Profilen gerechneten [Zusatzlauf](../steuer/ergebnisse/folge.csv) prüft vor der Umlage alle 112 Jahres- und Finanzierungsfälle. Mittel, Betriebskonto und öffentlicher Primärsaldo bleiben bis auf Rundung gleich. Nach Umlage beträgt die größte mittlere Abweichung weniger als sieben Cent pro Jahr. Die Deckelung findet jetzt vor der Mittelung der Leistungswahl statt.

## Reproduktion

Im Projektstamm mit Python ab 3.9 und Standardbibliothek nacheinander ausführen.

```sh
python3 -B -m forschung.simulation.finanzierung.pruefen
python3 -B -m unittest forschung.test_finanzierung
python3 -B -m forschung.simulation.finanzierung.ansicht
```

Der erste Aufruf vergleicht alle acht Ergebnistabellen bytegenau. Mit `--schreiben` erneuert er die Dateien. Die Ansicht liest ausschließlich diese Aggregattabellen und funktioniert anschließend als lokale Datei `output/forschung/finanzierung-80/index.html`. Die Tests prüfen Buchungen, Grenzwerte und Reproduzierbarkeit. Eine unabhängige fachliche und empirische Prüfung steht aus.
