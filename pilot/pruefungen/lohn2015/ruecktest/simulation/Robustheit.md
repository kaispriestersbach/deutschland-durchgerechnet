# Wie robust ist der Vergleich von Lohnverläufen?

[Simulation](README.md) · [Berechnung](robustheit.py) · [Handrechnungen und Tests](../../../../test_robustheit2015.py) · [L1-Protokoll](../../../../../forschung/p04/lohn.md)

**Zehn künstliche Bedingungen, fünf Auswertungen und drei bekannte Wirkungen.** Der Versuch fragt, welche Fehler wir mit den vorhandenen Informationen überhaupt korrigieren können. Es gibt keine deutschen Beobachtungsdaten und keine historische Wirkungszahl. Der Versuch wurde während der Entwicklung erweitert. Er ist explorativ.

## Ein Beispiel für eine falsche Schlussfolgerung

Angenommen, die Reform bringt allen ursprünglich Betroffenen 25 Euro im Monat. Gleichzeitig verlieren sie durch eine Krise 35 Euro mehr als die Vergleichsgruppe. Der Gruppenvergleich ergibt dann im Erwartungswert −10 Euro. Selbst mit perfekten Löhnen und vollständigen Verläufen lässt sich aus diesem Abstand allein die Richtung der Wirkung nicht ablesen. Genau das passiert in der Zeile »Ungleicher Einbruch«.

## Ergebnisse des Standardlaufs

Die Tabelle zeigt **mittlere absolute Fehler in Euro je Monat** bei einer eingebauten Reformwirkung von +25 Euro. Kleine Beträge bedeuten im jeweiligen Versuch geringere Fehler. Alle Zeilen verwenden dieselben Zufallsfolgen. Die Spalten unterscheiden sich durch die Zuordnung zur Lohngruppe, den Umgang mit Ausfällen und die Zusammenfassung über Regionen.

| Bedingung | Monat | Drei Monate | Monat gewichtet | Drei Monate gewichtet | Regionaler Median |
|---|---:|---:|---:|---:|---:|
| Ohne zusätzliche Störung | 2,20 | 2,20 | 2,20 | 2,20 | 2,63 |
| Zufälliger Lohnfehler | 9,88 | 4,25 | 9,88 | 4,25 | 9,80 |
| Dauerhafter Lohnfehler | 9,88 | 9,88 | 9,88 | 9,88 | 9,80 |
| Ausfälle nach beobachtbarem Risiko | 13,88 | 13,88 | 2,49 | 2,49 | 13,66 |
| Ausfälle nach verdeckter Entwicklung | 10,65 | 10,65 | 10,66 | 10,66 | 10,72 |
| Gleicher Einbruch | 2,20 | 2,20 | 2,20 | 2,20 | 2,63 |
| Ungleicher Einbruch in allen Regionen | 35,00 | 35,00 | 35,00 | 35,00 | 35,04 |
| Ungleicher Einbruch in drei Regionen | 35,00 | 35,00 | 35,00 | 35,00 | 3,47 |
| Vergleichsgruppe gewinnt ebenfalls | 15,00 | 15,00 | 15,00 | 15,00 | 15,04 |
| Mehrere Störungen zugleich | 31,75 | 34,38 | 39,84 | 45,88 | 31,94 |

Je Verfahren und Zeile zählen nur berechenbare Läufe. In der Zeile mit beobachtbarem Risiko sperrten beide gewichteten Verfahren jeweils fünf von 2.000 Läufen. Bei mehreren Störungen sperrte die gewichtete Dreimonatsvariante einen Lauf. In den übrigen Fällen waren alle Läufe berechenbar. Auch eine berechenbare Zahl kann inhaltlich wertlos sein.

### Was sich daraus für die weitere Forschung ergibt

1. **Lohnfehler.** Bei unabhängigen Fehlern reduziert die Dreimonatszuordnung den absoluten Fehler im Mittel um 5,63 Euro gegenüber dem Einzelmonat. Der Monte-Carlo-Standardfehler dieses gepaarten Vorteils liegt bei 0,07 Euro. Bei einem wiederkehrenden Fehler hilft die Mittelung hier gar nicht. Vor einem echten Lauf sind wiederholte Messungen, echte Lohnänderungen und der Abrechnungsbezug zu unterscheiden. Zur Problematik falscher Gruppenzuordnung siehe [Denteh und Kédagni](https://arxiv.org/abs/2207.11890).
2. **Ausfälle.** Mit bekanntem Risikomerkmal verbessert die Gewichtung die Monatsvariante in den 1.995 vergleichbaren Läufen um 11,38 Euro, mit einem Simulationsfehler von 0,08 Euro. Bei Verlusten, die sich aus diesem Merkmal nicht erklären lassen, bleibt die Verzerrung erhalten. Bei eingebauter Nullwirkung findet die gewichtete Rechnung dann im Mittel sogar +10,66 Euro. Eine höhere Teilnahmequote allein belegt keine unverzerrte Auswahl. Grundlagen zur [Gewichtung mit inversen Beobachtungswahrscheinlichkeiten](https://pubmed.ncbi.nlm.nih.gov/21220355/).
3. **Krisen.** Der Betrag von 35 Euro zusätzlichem Verlust in allen Regionen entspricht im Durchschnitt 280 Euro in drei der 24 gleich großen Regionen. Der regionale Median dämpft einzelne extreme Einbrüche. Bei einer flächendeckenden Verschiebung hilft er kaum. Eine überall identische additive Belastung beider Arme fällt aus der Differenz heraus. Der [separate Intervallversuch](README.md#3--wie-zuverlässig-sind-die-intervalle) setzt hingegen einen gemeinsamen Schock auf die Differenz selbst.
4. **Gegenläufige Verzerrungen.** Im kombinierten Versuch kompensieren sich manche Fehler teilweise. Die Gewichtung und bessere Zuordnung können diese Kompensation aufheben. Im Vorhinein die Quellen der Störung prüfen und sämtliche Ergebnisse berichten. Die Auswahl der günstigsten Spalte nach Einsicht wäre unzulässig.

## Aufbau und Grenzen

**Ziel.** Die mittlere Wirkung auf den Monatsverdienst aller wirklich Betroffenen ist innerhalb jedes Laufs konstant und beträgt −25, 0 oder +25 Euro. Die drei Beträge sind Testwerte. Die fachliche Relevanzgrenze bleibt offen. Der Generator konstruiert gezielt nur die nötigen Ausgangsmessungen und Verdienständerungen. Dieses eigene Experiment mit 1.152 Personen pro Lauf ergänzt das dynamische Panel mit 1.584 Personen. Es ist kein zweiter Durchlauf derselben Biografien.

**Ausgangslage.** Je Region haben 24 Personen in drei Monaten unverändert 8,40 Euro und 24 weitere 8,60 Euro Stundenlohn. In jeder Gruppe haben zwölf ein beobachtbares Risikomerkmal. Die Verdienständerung ohne Eingriff besteht aus einem Regionalbetrag zwischen −20 und +20 Euro, einer individuellen Abweichung zwischen −80 und +80 Euro und einem Beitrag von −50 Euro mit bzw. +50 Euro ohne Risikomerkmal. Die beiden Zufallsbeträge sind jeweils gleichverteilt auf ganzen Cent. Alle Personen werden vor den Ausfällen gezählt. Der Test isoliert eine Schicht je Region. Die detaillierte Schichtung nach Branche und Beschäftigungsform bleibt im dynamischen Versuch.

**Störungen.** Bei Messfehlern weicht nur der gruppenbildende Stundensatz um −24, 0 oder +24 Cent mit Wahrscheinlichkeiten 20 %, 60 % und 20 % ab. Die Fehler sind über die Monate unabhängig oder wiederholen sich unverändert. Bei den Ausfallversuchen fehlen 45 % der Zielwerte mit entsprechender Risikokonstellation unter den Betroffenen und sonst 5 % im Erwartungswert. Die Konstellation ist entweder das sichtbare Merkmal oder eine negative individuelle Abweichung. Die Ziehung hängt nicht von der eingesetzten Reformwirkung ab. Jeder Krisenfall senkt alle Verdienste um 100 Euro und kann eine zusätzliche gruppenspezifische Belastung enthalten. Bei Ausstrahlung erhält die Vergleichsgruppe 15 Euro. Die letzte Tabellenzeile kombiniert zufällige Messfehler, Ausfälle nach bekanntem Risiko, den überall ungleichen Einbruch und Ausstrahlung.

**Auswertung.** Die Methoden sehen nur gemessene Stundenlöhne, das vorab beobachtete Risiko und verfügbare Änderungen. Der wahre Status dient ausschließlich zur Erzeugung der Fälle. In jeder Region wird die mittlere Änderung der Vergleichsgruppe von jener der gemessen Betroffenen abgezogen.

- Der Monatsvergleich verwendet die letzte Messung. Die Dreimonatsvariante verwendet den ungerundeten Durchschnitt. Bei echten Lohnänderungen können die Definitionen unterschiedliche Personen erfassen.
- Die ungewichtete Variante verwendet die vorliegenden Änderungen. Die gewichtete Variante gibt Beobachteten innerhalb von Region, zugeordnetem Arm und Risikoklasse das Gewicht Ausgangszahl geteilt durch beobachtete Zahl. Sie scheitert, wenn eine ursprünglich belegte Klasse keine Beobachtung mehr hat. Eine nötige Region ohne Vergleichsdaten sperrt immer den Gesamtkontrast.
- Die ersten vier Varianten gewichten Regionen mit der zugeordneten Zahl Betroffener vor Ausfällen. Variante fünf verwendet den Median der regionalen Monatsvergleiche. Sie ist eine Gegenprobe. Bei heterogenen Wirkungen beschreibt sie eine andere Zielgröße und kann L1 nicht ersetzen.

**Unsicherheit.** 2.000 Wiederholungen je Bedingung, Startwert 2015, Python 3.9.6. Zwischen den Bedingungen werden dieselben Lose verwendet. Die drei Wirkungen entstehen aus denselben künstlichen Personen und sind ebenfalls gepaart. Die 150 Kombinationen sind keine unabhängigen Bestätigungen. Das Programm berichtet mittleren vorzeichenbehafteten Fehler, mittleren absoluten Fehler, Wurzel des mittleren quadrierten Fehlers, Gegenrichtung bei von null verschiedener Wirkung und gesperrte Läufe. Der Vorteil gegenüber der Monatsvariante ist die Differenz der absoluten Fehler auf gemeinsam auswertbaren Durchläufen. Der Monte-Carlo-Standardfehler von Fehler oder Vorteil entsteht aus der Stichprobenstreuung der jeweiligen Werte geteilt durch die Wurzel der Laufzahl. Er beschreibt ausschließlich die Rechengenauigkeit unter diesen Annahmen.

## Wiederholen und weiterprüfen

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation --voll
python3 -B -m unittest pilot.test_robustheit2015 pilot.test_simulation2015
```

Die Offline-Ansicht zeigt alle Bedingungen und Wirkungen. Im erzeugten Bericht steht unter `robustheit.versuche` je Bedingung die Störung und unter `-2500`, `0` bzw. `2500` die Ergebnisgruppe in Cent. Für den Vergleich allein genügt `python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.robustheit`.

**Vor einer Anwendung** historische Messfehler und Ausfälle unabhängig beschreiben, heterogene Wirkungen zulassen, gemeinsame Betriebe und regionale Abhängigkeiten simulieren, die Intervallabdeckung je Verfahren gesondert prüfen und plausible Abweichungen von parallelen Trends begründen. Für die spätere Sensitivitätsanalyse dient [Rambachan und Roth](https://doi.org/10.1093/restud/rdad018) als methodische Grundlage. Diese formale Analyse wurde hier noch nicht ausgeführt. Die bisherigen Versuche rechtfertigen weder eine Auswahl eines Hauptschätzers noch die Freigabe des historischen Tests.
