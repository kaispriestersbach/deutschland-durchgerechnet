# Geringe Familieneinkommen und Leistungsbezug im Vergleich zum ifo

> **Fortsetzung** · Der [dritte Lauf](../spitze/README.md) übernimmt diese 52 Vorgaben und zeigt die Folgen der gemeinsamen Verteilung von Einkommen und Vermögen.

**Interne Rechnung vom 23. Dezember 2026** · [Methode und Quellen](Methode.md) · [119 Vergleiche vor und nach der Änderung](ergebnisse/aenderung.csv) · [Erster eigener Lauf](../README.md) · [Arbeitsplan](../../../../konzept/Entwicklungsplan-0.4.md)

**Die relative Armutslücke der Kinder liegt jetzt näher am amtlichen Wert. Der Abstand zum ifo wird bei sechs der sieben Gesamtwerte größer.** Wir ändern den Ausgangsbestand und das Bezugsmodell. Dieselben Programmregeln wie im ersten eigenen Lauf wirken auf 8.239 synthetische Profile mit 52 Vorgaben. Innerhalb jedes Laufs sind Fälle und Gewichte für alle Parteien gleich.

## Ergebnisse vor und nach der Änderung

Änderung des verfügbaren Jahresnettos 2025 in Euro je Kernfamilie einschließlich Alleinstehender, bei unveränderter Arbeit und vor zusätzlicher Finanzierung. Der Abstand ist eigener Wert minus [ifo, Tabellen 3–9](https://www.ifo.de/DocDL/sd-2025-digital-02-bloemer-etal-bundestagswahl-2025-wahlprogramme-ZEIT.pdf). Die Programme werden an der eigenen jeweiligen Ausgangslage gemessen. Rundung erfolgt je Spalte.

| Programm | Bisher | Neu | ifo | Abstand bisher | Abstand neu | Davon durch unsere andere Auslegung | Rest zum ifo |
|---|---:|---:|---:|---:|---:|---:|---:|
| AfD | +2.480 | +2.397 | +3.328 | −848 | −931 | −332 | −598 |
| BSW | +3.475 | +3.469 | +4.033 | −558 | −564 | −482 | −82 |
| CDU/CSU | +1.444 | +1.426 | +1.657 | −213 | −231 | −58 | −173 |
| FDP | +2.624 | +2.626 | +2.627 | −3 | −1 | 0 | −2 |
| Grüne | −28 | −42 | +22 | −50 | −64 | 0 | −64 |
| Die Linke | +281 | +421 | −718 | +999 | +1.139 | +845 | +294 |
| SPD | +154 | +145 | +194 | −40 | −49 | 0 | −49 |

Der mittlere absolute Abstand über die sieben Gesamtwerte steigt von 387,2 auf 425,4 €. Der eigene Nachbau setzt die veröffentlichten ifo-Annahmen auf unseren Fällen um. Die letzten zwei Spalten zerlegen den **neuen Abstand**, die folgende Tabelle die **Änderung gegenüber unserem ersten Lauf**. Die beiden Fragen sind verschieden.

| Programm | Bevölkerung und Gewichte € | Bezugsregeln € | Änderung der Wirkung € | Davon im Bürgergeldkonto € |
|---|---:|---:|---:|---:|
| AfD | −92,1 | +9,6 | −82,5 | 0,0 |
| BSW | −20,6 | +14,2 | −6,4 | −7,3 |
| CDU/CSU | −36,5 | +19,0 | −17,5 | −33,7 |
| FDP | +19,4 | −18,2 | +1,3 | 0,0 |
| Grüne | −13,4 | 0,0 | −13,3 | +4,9 |
| Die Linke | +209,2 | −69,1 | +140,2 | +178,7 |
| SPD | −11,9 | +3,4 | −8,6 | −3,0 |

Wir rechnen zweimal zusätzlich mit nur einer der beiden Änderungen und mitteln die beiden möglichen Reihenfolgen. Die Gewichte enthalten auch die Anpassung an die neuen Empfängerzahlen. Die letzte Spalte erklärt einen Teil derselben Veränderung aus Sicht der Zahlungen. Sie kann größer sein als die gesamte Änderung, wenn andere Posten gegenläufig wirken.

- **Die Linke** hat im Modell einen höheren Mindestbedarf und keine Kindergeldanrechnung auf Bürgergeld. Gerade arme Familien gewinnen dann stark. Der Nachbau liegt bei −424 €. Verschieben wir zuerst die Schwelle für 53 % von 70.000 auf 85.000 €, kommen 424 € hinzu. Durch Wegfall der Kindergeldanrechnung kommen weitere 421 € hinzu. Die übrigen 294 € zum ifo enthalten unter anderem die andere Bevölkerungsstruktur. Sie sind nicht eindeutig erklärbar. Bei den Grünen unterscheidet sich die Auslegung in dieser Rechnung gar nicht. Das Vorzeichen bleibt dennoch entgegengesetzt zum ifo.
- **AfD und BSW** liegen aus unterschiedlichen Gründen niedriger. Bei der AfD bleiben 598 € auch mit den bekannten Studienregeln offen. Beim BSW entfallen 482 € der 564 € auf die andere Umsetzung der Kinderförderung. Bei CDU/CSU macht die anders behandelte Vermögenskarenz insgesamt 58 € aus.
- **Die FDP** liegt im Mittel besonders nah an der Studie. Der positive Bevölkerungseffekt und der negative Effekt der Bezugsregeln heben sich dort fast auf. Bei Alleinerziehenden mit mindestens drei Kindern liegen wir weiter bei +228 € gegenüber −594 € beim ifo. Die Integration von Wohngeld und Kinderzuschlag verändert, welche Familien im Modell noch einen Anspruch haben.

## Für welche Gruppen wird der Abstand kleiner?

| Vergleich | Kleinerer Abstand | Mittlerer absoluter Abstand bisher | Neu |
|---|---:|---:|---:|
| Gesamtwerte | 1 von 7 | 387 € | 425 € |
| Sechs Familientypen einschließlich Kinderloser | 25 von 42 | 1.028 € | 1.594 € |
| Zehn Einkommensgruppen | 28 von 70 | 456 € | 490 € |
| Darunter unterstes Zehntel | 4 von 7 | 270 € | 350 € |
| Darunter ein Elternteil mit einem oder zwei Kindern | 3 von 7 | 649 € | 888 € |
| Darunter ein Elternteil mit mindestens drei Kindern | 2 von 7 | 1.981 € | 4.169 € |
| Darunter Paare mit einem oder zwei Kindern | 5 von 7 | 739 € | 677 € |
| Darunter Paare mit mindestens drei Kindern | 3 von 7 | 1.907 € | 3.075 € |

Für 54 der 119 Vergleiche sinkt der absolute Abstand. Die Gruppen überlappen sich, die Mittel gewichten jede Tabellenzelle gleich. Große Ausschläge einzelner Programme fallen dadurch deutlich ins Gewicht. Bei Alleinerziehenden mit mindestens drei Kindern liegt unsere Linke-Rechnung bei +25.689 € gegenüber +9.765 € beim ifo. Mit der ifo-Auslegung auf unseren Fällen sind es +9.897 €.

Im untersten Zehntel sinkt der Abstand für CDU/CSU von −446 auf −364 € und für die FDP von +166 auf +61 €. Bei der Linken steigt er von +877 auf +1.614 €. Die Zuordnung zu den Zehnteln erfolgt immer im jeweiligen Ausgangszustand.

**CDU/CSU und mindestens drei Kinder bei einem Elternteil** sind ein empfindlicher Fall. Das Ausgangsnetto der Gruppe sinkt von 49.071 auf 37.761 € gegenüber 53.625 € beim ifo. Aus zuvor +2.046 € werden −987 €, die Studie weist +1.699 € aus. Der Bürgergeldbeitrag fällt gegenüber dem Erstlauf um 4.520 €, Wohngeld und Kinderzuschlag fangen zusammen 2.451 € ab. Bei automatischer Überleitung bisheriger Bezieher in den neuen Leistungsweg bleiben −282 €. Beim Weglassen je eines der 491 ursprünglichen Profile mit seinen Varianten liegt der Hauptlauf zwischen −1.059 und −761 €. Die größten fünf Profile tragen zusammen 21,3 % des Gruppengewichts. Die Höhe des Verlusts hängt stark von der Konstruktion dieser Gruppe und den Wechselregeln ab.

## Familien unter der amtlichen Armutsgrenze

Vor der Reform liegen 1,193 Mio. Familien mit 2,243 Mio. Minderjährigen unter 17.334 € je Äquivalenzperson. Hier zeigen wir die mittlere jährliche Änderung je Familie in dieser festen Gruppe. **Für genau diese Auswahl fehlt ein eigener ifo-Vergleichswert.** Sie unterscheidet sich vom untersten Zehntel und von einer Auswahl aller Familien eines Typs.

| Programm | Alle € | Einelternfamilien € | Paare € | Mit Plus | Mit Minus |
|---|---:|---:|---:|---:|---:|
| AfD | +242 | +90 | +335 | 57,4 % | 0,4 % |
| BSW | +515 | +98 | +770 | 34,5 % | 1,3 % |
| CDU/CSU | −392 | −1.318 | +174 | 58,5 % | 11,0 % |
| FDP | +357 | +14 | +567 | 36,7 % | 4,7 % |
| Grüne | −99 | +52 | −192 | 12,0 % | 26,5 % |
| Die Linke | +15.869 | +14.611 | +16.638 | 98,3 % | 1,7 % |
| SPD | +74 | +19 | +108 | 27,4 % | 1,0 % |

Der Rest hat im Modell keine Änderung. Bei CDU/CSU haben mehr Familien ein Plus als ein Minus, die einzelnen Verluste sind jedoch groß. Die Höhe des Ergebnisses der Linken hängt insbesondere vom unterstellten neuen Mindestbedarf und der Kindergeldanrechnung ab. Alle Ergebnisse sind statische Szenarien des modellierten Ausschnitts.

## Was an der Ausgangslage besser passt und was offen bleibt

Die [Kontrollen](ergebnisse/kontrolle.csv) unterscheiden Zielwerte und freigehaltene Größen. Bei Kindern lagen bisher 0,35 % unter 40 % des Medians. Jetzt sind die 4,6 % aus EU-SILC vorgegeben. Die Armutslücke der Kinder bleibt frei und steigt von 7,6 auf 18,3 % gegenüber [19,2 % bei Destatis](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Lebensbedingungen-Armutsgefaehrdung/Tabellen/armutsluecke-zvgl.html). Der Anteil unter 70 % steigt von 19,0 auf 26,6 % gegenüber 24,6 %. Der Gini-Index entfernt sich mit 31,49 statt 30,45 Punkten vom Vergleichswert 30,1. Etwa 7.800 Einheiten verbleiben mit nicht positivem Netto. Die Grundsicherung im Alter erreicht nur 408 statt 672 € je Person und Monat.

Die Zahl der Einelternfamilien im SGB II steigt von 347.431 auf die vorgegebenen 509.101. Die Statistik liefert Empfängerzahlen. Die zusätzliche Zahl der Berechtigten ohne Bezug und damit die Quoten schätzen wir. Der geschätzte gemeinsame Bezug von Wohngeld und Kinderzuschlag sinkt von 476.000 auf 314.000 Familien. Er hängt von der angenommenen Kopplung der Anträge ab.

| Leistung im Ausgangsrecht | Quote bisher | Quote neu | Berechtigte Einheiten neu, Mio. | Bezug neu, Mio. |
|---|---:|---:|---:|---:|
| Bürgergeld | 96,3 % | 76,9 % | 3,674 | 2,825 |
| Grundsicherung im Alter | 80,5 % | 56,1 % | 1,064 | 0,597 |
| Wohngeld | 62,9 % | 44,1 % | 3,020 | 1,332 |
| Kinderzuschlag | 72,2 % | 34,5 % | 1,634 | 0,564 |

Für die Grundsicherung stehen die 597.000 Einheiten für 764.065 Personen. Unterschiede bei Alter, Zeitraum und Abgrenzung der Familien begrenzen den Vergleich mit amtlichen Zahlen. Mehr passende Ausgangswerte bedeuten keine empirische Bestätigung der Reformwirkungen.

## Selbst nachrechnen

```sh
python3 -B -m forschung.simulation.steuer.bezug.pruefen --lokal
python3 -B -m unittest forschung.test_steuer_bezug
```

Danach liegt die interaktive Ansicht in `output/forschung/simulation/steuer/bezug/index.html`. Die Tabellen und die lokalen Einzeldaten lassen sich ohne Netzwerkzugriff öffnen. `--schreiben` erneuert die zwölf versionierten Tabellen. Der Erstlauf bleibt separat reproduzierbar.

[Neue Gruppenwerte](ergebnisse/vergleich.csv) · [Abweichung nach Familientyp](ergebnisse/zerlegung.csv) · [Anspruch und Bezug](ergebnisse/bezug.csv) · [Familien unter der Grenze](ergebnisse/familien.csv) · [Kalibrierung](ergebnisse/kalibrierung.csv) · [1.309 Gegenproben](ergebnisse/varianten.csv) · [Einfluss einzelner Familien](ergebnisse/einfluss.csv) · [Sozialindikatoren](ergebnisse/sozial.csv) · [Staat](ergebnisse/staat.csv) · [Folgerechnung](ergebnisse/folge.csv)

Die beiden Auslegungsschritte bei der Linken lassen sich vom Projektverzeichnis aus separat nachvollziehen. Der Beitrag jeder Regel hängt von der Reihenfolge ab.

```python
from forschung.simulation.steuer.bezug.familien import antragsmodell, population
from forschung.simulation.steuer.regeln import PROGRAMM, Paket
from forschung.simulation.steuer.vergleich import lauf, raenge, referenzzeilen, summen

q = antragsmodell()
z = list(raenge(list(referenzzeilen(population(q), q))))
for teile in ((), ("tarif",), ("tarif", "hilfe")):
    regel = Paket("linke", PROGRAMM, programmteile=teile)
    x = summen(z, list(lauf(z, regel, bezugsmodell=q)))
    print(teile, x["Gesamt"]["saldo"], x["Eineltern3"]["saldo"])
```
