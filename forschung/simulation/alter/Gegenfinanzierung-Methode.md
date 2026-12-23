# Wie lässt sich die Abhängigkeit von der Finanzierung erkennen?

[Ergebnisse](Gegenfinanzierung.md) · [Berechnung](gegenfinanzierung.py) · [Stabilitätsprüfung](finanzstabilitaet.py) · [Tests](../../test_gegenfinanzierung.py)

## Vergleichsaufbau

Wir behalten dieselben sieben [Programmausschnitte und synthetischen Haushalte](Lebenskonten-Methode.md), dieselben [Laufzeiten und Übergangsregeln](Laufzeiten-Methode.md) sowie dieselben 186 Geburtsjahrgänge und sechs Vermögensgruppen. Ein ausgewiesener Lebenssaldo ist die erwartete Änderung der verbleibenden Geldflüsse je Person gegenüber der Referenz, in Euro von 2025, real mit 2 % abgezinst auf 2025 oder das spätere Geburtsjahr. Er umfasst Leistungen und Finanzierung bis Alter 110. Für jeden Lauf wird die Differenz zur Referenz finanziert. Die Finanzierung der unveränderten Referenz selbst wird vorausgesetzt.

Die Programmausschnitte enthalten bereits konkrete Einnahmen und Ausgaben. Zwei verbleibende Finanzierungslücken werden getrennt geschlossen. Damit wir jede für sich und beide gemeinsam untersuchen können, kombinieren wir vier Wege für Steuern und Transfers mit vier Wegen für Rente und Pflege. Bei jeder der vier Laufzeiten entstehen so 16 Ergebnisse je Gruppe. Die 64 Varianten je Programm sind gemeinsam gewählte Modellannahmen. Sie sind weder 64 Prognosen noch mit Eintrittswahrscheinlichkeiten versehen.

## Erste Entscheidung · Steuern und Transfers aus #81

Die jährliche Lücke ergibt sich aus der Haushaltswirkung mit staatlichem Gegenposten abzüglich der Arbeitgeberbeiträge aus #81. Bereinigt sind die bereits in #82 enthaltenen Beiträge. In die Lücke gehen auch die Steuern und Transferansprüche aus der Rentenänderung und dem neu aufgebauten Vermögen, Erbschaftsteuerzahlungen und die Vermögensabgabe ein. Der zusätzliche private Bruttoertrag ist keine Staatsausgabe. Die Umlage wird für jedes Kalenderjahr auf alle dann im Modell lebenden Erwachsenen ab 20 Jahren verteilt. Die folgenden Regeln gelten für Überschüsse spiegelbildlich.

| Kürzel | Verteilung |
|---|---|
| netto | Die gesamte Lücke wird proportional zum Ausgangsnetto des jeweiligen Alters und Vermögensrangs umgelegt. Das ist der bisherige Hauptlauf. |
| kopf | Alle Erwachsenen zahlen oder erhalten denselben Eurobetrag. Der Betrag hängt von der jährlichen Lücke und der Zahl der Erwachsenen ab. |
| frei | Das Ausgangsnetto oberhalb von 15.000 Euro je Erwachsenem bestimmt die Anteile. Der Freibetrag wächst wie das Referenznetto mit dem Reallohnindex. Er gilt auf Gruppenebene. |
| halb | Bis einschließlich 2070 werden 50 % der Lücke einschließlich 1 % Realzins auf den bisherigen Schuldenstand sofort proportional zum Netto umgelegt. Der Rest erhöht die Differenzschuld oder das Guthaben. Ab 2071 werden die laufende Lücke und der Schuldendienst über das Netto gedeckt. |

Die 15.000 Euro sind eine frei gewählte Sensitivitätsannahme. Der Abzug verringert die relative Belastung niedriger Einkommen bei einem Defizit und verringert ihren Anteil an einer Rückzahlung bei einem Überschuss. Da die Rechnung Gruppenmittel verwendet, bildet sie keine individuelle Freigrenze oder Härtefallprüfung ab. Auch der gleiche Betrag pro Kopf ist eine bewusst vereinfachte Gegenprobe.

## Zweite Entscheidung · Rente und Pflege aus #82

Bis 2070 wird die konsolidierte Primärlücke einschließlich Zinsen über die [bisherigen Finanzierungswege](Finanzierung-Methode.md) geschlossen. Die Prozentsätze gelten für einen **positiven** Bedarf. Wie bisher verringern Überschüsse in allen vier Varianten zunächst die Differenzschuld und können zu einem Guthaben führen. Das gilt auch in der Lohn- und Nettovariante.

| Kürzel | Nettoumlage | Lohnumlage | Kredit |
|---|---:|---:|---:|
| mix | 25 % | 25 % | 50 % |
| umlage | 100 % | 0 % | 0 % |
| lohn | 0 % | 100 % | 0 % |
| kredit | 0 % | 0 % | 100 % |

Für die Nettoumlage gilt das bisherige Altersprofil aus Arbeit und Rentenbezug mit den relativen Nettoanteilen der Vermögensgruppen innerhalb jeder Phase. Die Lohnumlage wird zwischen Arbeitnehmern und Arbeitgebern geteilt. Bei angenommenen 10 % öffentlichem Arbeitgeberanteil fließen je 1,90 Euro Finanzierungsbedarf 1 Euro von Arbeitnehmern und 0,90 Euro von privaten Arbeitgebern. Interne Zahlungen öffentlicher Arbeitgeber zählen nicht noch einmal als Einnahme. Die Arbeitgeberlast wird im Haushaltssaldo nicht zusätzlich auf Löhne oder Preise überwälzt. Ein besserer Haushaltssaldo bei Lohnfinanzierung kann daher auf eine Mehrbelastung der Betriebe zurückgehen.

**Schuldendienst beider Konten.** Der Realzins beträgt 1 %. Beide Differenzschulden vom Jahresende 2070 werden getrennt von 2071 bis 2100 in 30 gleichen realen Tilgungen plus Zinsen auf die jeweilige Restschuld abgebaut. Guthaben werden entsprechend angerechnet. Die Umlage erfolgt nach dem Nettoschlüssel des jeweiligen Kontos. Ab 2071 werden neue Primärlücken bei Rente und Pflege sofort über Nettoeinkommen gedeckt. Ein früheres Programmende verkürzt die Laufzeit der Kredite nicht. Es ändert die verbleibenden Lücken. So wird dieselbe Tilgungsregel in allen Varianten geprüft.

## Was wird neu berechnet?

Für jede Laufzeit und jeden Weg bei Rente und Pflege berechnen wir zuerst die staatliche Finanzierung und die Belastung von Haushalten und Unternehmen neu. Die bisherigen Leistungen, direkten Beiträge und erworbenen Rechte bleiben erhalten. Für jede der vier Varianten des Steuerkontos läuft anschließend ein eigenes privates Anlagekonto. Unterschiedliche finanzielle Spielräume verändern Sparen und Kapitalerträge und damit auch spätere Abgaben und Transfers. Die jährliche Lücke wird mit diesen Rückwirkungen neu bestimmt. Die Sparquoten, der Realertrag von 2 %, die drei Erbzweige und der Vermögensrang selbst sind in allen Varianten gleich.

Entscheidend ist der Unterschied zwischen einer stabilen **Richtung** und einer stabilen **Höhe**. Auch bei gleichem Vorzeichen kann eine Finanzierung den Lebenssaldo stark verändern. Ein positiver Abstand „Oben minus unten“ bedeutet, dass das obere Zehntel besser abschneidet als das untere Fünftel. Beide können dabei verlieren. Für das Jahrgangsmittel gewichten wir die Gruppen mit 20/20/20/20/10/10 %. Beim Zählen stabiler Vergleiche zählt jede Kombination einmal.

### Daten und Leseschlüssel

- [Gegenfinanzierung](ergebnisse/gegenfinanzierung.csv) enthält für jede Laufzeit alle 16 Salden. Im Feldnamen steht zuerst die Regel für #81, dann die Regel für #82. `netto_mix` reproduziert die Ausgangsrechnung. `nur_steuer` vergleicht die vier Regeln für #81 bei unverändertem Mix, `nur_sozial` die vier Wege für #82 bei unveränderter Nettofinanzierung von #81. `alle` und `spannweite` prüfen alle 16 Kombinationen **bei fester Laufzeit**.
- [Stabilität](ergebnisse/finanzstabilitaet.csv) stellt die Richtung bei den bisherigen vier Laufzeiten (`haupt`) allen 64 Varianten (`gemeinsam`) gegenüber. `ohne_kopf` lässt die Kopfvariante weg. `wechsel81` und `wechsel82` zählen jeweils die Laufzeiten von null bis vier, in denen eine Änderung des betreffenden Blocks allein das Vorzeichen umkehren kann. Dabei wird jeder der vier möglichen Wege des jeweils anderen Blocks einmal konstant gehalten. Die beiden Zählungen können sich überschneiden. `spanne81` und `spanne82` sind die größten so isolierten Eurospannen. Die letzten Spalten nennen Extremwerte und je eine zugehörige Kombination.
- **Richtung.** `plus` oder `minus` erfordert durchgehend Beträge jenseits eines halben Cents in derselben Richtung. `wechsel` verlangt mindestens einen Betrag auf jeder Seite außerhalb der Schwelle. Alle übrigen Fälle sind `nullnah`. `ab_1000` wiederholt die jeweilige Prüfung mit einer frei gewählten Schwelle von 1.000 Euro. So lassen sich materielle Wechsel von Grenzfällen trennen.
- [Kassenkonten](ergebnisse/gegenkonten.csv) zeigen neun Stichtage je Kombination, in Milliarden Euro von 2025. `luecke81` und `primaer82` sind die laufenden Differenzen vor Schuldendienst. `umlage81`, `privat82` und `firma82` erfassen die zusätzliche Deckung einschließlich fälliger Zinsen und Tilgungen. Direkte Beiträge, die bereits in die Lücke eingegangen sind, stehen nicht nochmals in diesen Spalten. Die Schuldenstände gelten jeweils zum Jahresende. Die zweite Lücke ist bei gleichem #82-Weg unabhängig vom #81-Weg und wird zur Lesbarkeit wiederholt.

## Grenzen

Die Modellrechnung verwendet die unveränderten Steuerprofile des [Laufzeitvergleichs](Laufzeiten.md) mit 48 Stützfällen je Phase und Rang für zusätzliche Reaktionen. Die dortige Gegenprüfung mit 96 Fällen gilt nur für die damalige Finanzierung. Die neue Rechnung isoliert Finanzierungsentscheidungen bei gleicher Rechengenauigkeit. Sie schätzt keine Ausweichreaktionen, keine Rückwirkung hoher Staatsschulden auf Zinsen und Wachstum und keine Verdrängung anderer Staatsausgaben. Die Kombinationen müssen weder politisch wahrscheinlich noch dauerhaft finanzierbar sein. Veränderte Finanzierung kann außerdem die Verteilung innerhalb der synthetischen Gruppen verändern. Individualdaten und eine fachliche Abnahme stehen aus.

## Reproduktion

Vom Repository-Stamm aus, mit den versionierten Eingangstabellen der [Lebenszeitrechnung](Lebenskonten-Methode.md).

```sh
python3 -B -m forschung.simulation.alter.gegenfinanzierung
python3 -B -m forschung.simulation.alter.finanzstabilitaet
python3 -B -m unittest forschung.test_gegenfinanzierung
python3 -B -m forschung.simulation.alter.finanzansicht
```

Die ersten beiden Befehle vergleichen die neu errechneten Tabellen mit dem gespeicherten Stand. Mit `--schreiben` erneuern sie die jeweiligen Dateien. Der erste Lauf ist rechenintensiv und arbeitet seriell. Die [Offline-Ansicht](finanzansicht.py) lässt sich auch allein aus der gespeicherten Tabelle erzeugen. Danach `output/forschung/gegenfinanzierung-82/index.html` lokal öffnen.
