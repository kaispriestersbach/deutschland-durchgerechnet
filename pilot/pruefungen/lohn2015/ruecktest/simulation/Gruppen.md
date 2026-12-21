# Wer gewinnt, wer verliert bei derselben Reform?

[Modell und Grundversuch](README.md) · [Vergleich der Schätzverfahren](Robustheit.md) · [Berechnung](gruppen.py) · [Tests](../../../../test_gruppen2015.py) · [L1-Protokoll](../../../../../forschung/p04/lohn.md)

**Entwicklungsversuch mit erfundenen Erwerbsprofilen.** Die Rechnung zeigt, wie ein unverändertes durchschnittliches Monatsbrutto mit Gewinnen und Verlusten in einzelnen Gruppen vereinbar ist. Für Deutschland fehlen dafür weiterhin die historischen Verläufe und belastbare Verhaltensparameter. Die Zahlen sind nominale Bruttobeträge je ursprünglich betroffener Person im Januar 2016.

## Der schnellste Einstieg

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation --gruppen
python3 -B -m unittest pilot.test_gruppen2015
```

In `output/forschung/lohnlabor/Simulation.html` oben zum Gruppenvergleich springen. Zunächst die Jobzahl auf »Alle Profile« lassen. Unter »Wann heben sich Gewinne und Verluste auf?« den Knopf **Gesamtmittel auf null setzen** wählen. Dann die Anteile unter der Familienfrage tauschen. Für alle bisherigen Zusatzversuche zusammen mit dem Gruppenvergleich `--voll` verwenden. Beide Befehle überschreiben die bisherigen Ausgaben im gewählten Ordner. Ein anderer Ordner lässt sich über `--ausgabe` angeben.

Die Zahlen stehen in `Bericht.json` unter `gruppenversuch`. Die CSV enthält weiterhin die Erwerbsverläufe des ursprünglichen Panels. Den Gruppenversuch allein gibt `python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.gruppen` als JSON auf der Konsole aus.

## 1 · Wie ein Durchschnitt täuschen kann

Wir kombinieren zwei künstliche Situationen. In der ersten hebt der Betrieb nur den Stundenlohn an. In der zweiten wirkt sich eine bindende Untergrenze zusätzlich auf Arbeitszeit und Austrittsrisiko aus. Für jede Gruppe setzen wir denselben Mischungsanteil an. Seine Größe ist unbekannt. Wir lösen rechnerisch nach dem Wert auf, bei dem der Gesamteffekt im Standardlauf null beträgt.

| Ausgangsprofil | Nur Lohnanhebung | Beide Reaktionen | Mischung bei insgesamt null |
|---|---:|---:|---:|
| Minijob | +11,52 € | −12,22 € | +1,79 € |
| Teilzeit | +18,46 € | −25,98 € | +0,25 € |
| Vollzeit | +25,28 € | −41,42 € | −2,05 € |
| Alle drei gleich gewichtet | +18,42 € | −26,54 € | 0,00 € |

Bei rund **40,97 %** mit beiden Reaktionen ergibt sich in dieser Konstruktion ein Gesamteffekt von null. Für die Vollzeitprofile liegt der rechnerische Umschlag schon bei 37,90 %, für die Minijobprofile erst bei 48,52 %. Die Anzeige rundet auf Cent. Die Lösung verwendet die ungerundeten Werte. Die Anteile sind aus den Ergebnissen des Versuchs berechnet. Sie sind weder empirische Schwellen noch eine Schätzung der Häufigkeit in Deutschland.

Für eine Gruppe mit Ergebnis A bei reiner Anhebung und B bei beiden Reaktionen gilt für einen Anteil q zwischen 0 und 1 die Mischung (1−q) × A + q × B. Der eindeutige Nullpunkt liegt bei A / (A−B), sofern er im Intervall liegt. Bei gleichen Werten ist er unbestimmt. Das Mischen ganzer Verläufe ist eine Annahme über Anteile an zwei Szenarien. Eine proportionale Kürzung der Stunden jeder einzelnen Person kann andere Ergebnisse liefern.

## 2 · Was feststeht, bevor wir den Verlauf simulieren

Der Gruppenversuch verwendet ein eigenes, ausbalanciertes Panel. So lassen sich die Beschäftigungsmerkmale unabhängig voneinander variieren. Das ursprüngliche Panel mit 1.584 Personen bleibt erhalten.

- 24 künstliche Regionen × zwei Branchen × vier Stundenlöhne × drei Hauptjobformen × zwei Jobzahlen ergeben **1.152 Profile**. Pro Kombination von Hauptjobform und Jobzahl zählen 192 Profile. Eine Person mit zwei Jobs geht genau einmal ein. Die Gesamtwerte gewichten alle Profile gleich. Diese Anteile bilden keine Bevölkerungsstruktur ab.
- Die Ausgangssätze betragen 7,60, 8,00, 8,22 und 8,44 Euro. Der Hauptjob hat 36, 96 oder 160 bezahlte Monatsstunden. Ein zweiter Job umfasst anfangs zwölf Stunden zu 9,60 Euro. Der niedrigere Hauptjoblohn begründet die Betroffenheit. Für 8,22 Euro in Branche B gilt in beiden Welten ab Januar 2015 der erfundene Sockel von 8,60 Euro.
- Das **Minijob-Profil** mit 36 Stunden ist vereinfacht. Im Oktober 2013 liegt der regelmäßige Monatsverdienst auch zusammen mit dem zweiten Job unter der damaligen [450-Euro-Grenze](https://www.bundestag.de/webarchiv/textarchiv/2012/41186399_kw43_de_minijob-209778). Die Rechnung prüft keine vollständige sozialversicherungsrechtliche Einstufung. Eine Anpassung an die Verdienstgrenze und Abgaben sind nicht modelliert.
- Der Vorlauf besteht aus zwölf konstanten Monaten bis zum Kandidaten Oktober 2013. Er fixiert die Gruppen. Er eignet sich nicht für einen Test realer Vortrends. Von November 2013 bis Januar 2016 simulieren wir mit dem bisherigen [Übergangsmodell](modell.py) jeden Monat. Jobwechsel, Ein- und Austritte und die Aufnahme eines Nebenjobs ändern die Ausgangsgruppe nie. Ein Austritt beendet im Modell alle Jobs gemeinsam. Ein späterer Wiedereinstieg bleibt möglich.
- Innerhalb jeder Kombination aus Region, Branche und Ausgangssatz verwenden alle sechs Profile dieselben monatlichen Zufallslose. Auch das Los für einen anfangs fehlenden Nebenjob ist reserviert. Damit sind die Profile voneinander abhängig. Die 32 Wiederholungen mit Zufallsstarts von 2015 bis 2046 dienen der Genauigkeit der Simulation.

## 3 · Welche Annahmen das Ergebnis verändern

Die Referenz ist der bewegliche Pfad ohne zusätzliche Lohnuntergrenze. Ab Januar 2015 halten alle erfassten Jobs in den vier Reformpfaden die Grenze von 8,50 Euro ein. Die Zeitreaktion kürzt die angebotenen Stunden je bindendem Job um 10 % und rundet auf volle Stunden. Die Kürzung wirkt jeden Monat auf das aktuelle Angebot. Das zusätzliche monatliche Risiko von 0,7 Prozentpunkten greift bei einer Lücke im bisherigen Hauptjob. Bei neuen Stellen greift der Lohnboden direkt. Erst im folgenden Monatsübergang kann dort ein zusätzliches Austrittsrisiko wirken.

| Annahme | Bruttoänderung | Bezahlte Stunden | Beschäftigung in Prozentpunkten | Anteil mit weniger Brutto |
|---|---:|---:|---:|---:|
| Nur Anhebung | +18,42 € | 0,00 | 0,00 | 0,00 % |
| Zusätzlich Stundenkürzung | −16,30 € | −4,08 | 0,00 | 38,11 % |
| Zusätzlich höheres Austrittsrisiko | +5,83 € | −1,63 | −1,56 | 2,35 % |
| Beide Reaktionen | −26,54 € | −5,44 | −1,56 | 37,67 % |

Die Wechselwirkung beider Reaktionen beträgt im Mittel +2,36 Euro. Sie ist der Wert bei beiden Reaktionen abzüglich der beiden Werte mit jeweils einer Reaktion zuzüglich des Werts bei reiner Anhebung. So wird die Anhebung nur einmal gezählt. Bei Austritten kann eine Stundenkürzung für denselben Job entfallen.

Der Unterschied der Reformwirkungen zwischen Vollzeit und Minijob beträgt bei reiner Lohnanhebung +13,76 Euro mit 0,42 Euro Monte-Carlo-Standardfehler. Bei beiden Reaktionen sind es −29,20 Euro mit 2,03 Euro Standardfehler. Zwei gegenüber einem Ausgangsjob ergeben bei beiden Reaktionen −0,32 Euro mit 0,07 Euro Standardfehler. Das Ergebnis zur Jobzahl hängt unter anderem am hohen Nebenjoblohn und dem gemeinsam modellierten Austritt. Für eine Übertragung auf reale Mehrfachbeschäftigte fehlen unabhängige Übergänge für Haupt- und Nebenjobs.

**Berechnung.** Wir vergleichen die Reformdifferenzen der Gruppen direkt auf denselben Losen, entsprechend dem Grundgedanken von [Altman und Bland](https://pmc.ncbi.nlm.nih.gov/articles/PMC1125071/). Für den Simulationsfehler verwenden wir die Stichprobenstreuung dieser gepaarten Differenzen geteilt durch die Quadratwurzel der Laufzahl. Die Ergebnisse enthalten keine empirischen Konfidenzintervalle. Die Prozentanteile mit höherem, gleichem oder niedrigerem Brutto hängen auch von der Paarung der beiden Welten ab. In echten Beobachtungsdaten sehen wir nur einen der beiden individuellen Verläufe.

## 4 · Familien und Zeitkonflikte

Wie weit könnten sich die Wirkungen bei Alleinerziehenden und Eltern in einem Haushalt mit zwei Elternteilen unterscheiden, wenn sich Dienstplanänderungen unterschiedlich oft mit Betreuungsaufgaben überschneiden? Hierfür verwenden wir zwei identische Kopien derselben Profilverteilung und variieren ausschließlich die Gewichtung der beiden Szenarien aus Abschnitt 1. Der zweite Elternteil ist keine zusätzliche Erwerbsperson im Modell. Es geht um den individuellen Bruttoverdienst.

| Angenommene Häufigkeit eines Konflikts | Alleinerziehend | Zwei Eltern im Haushalt | Differenz der Wirkungen |
|---|---:|---:|---:|
| Je 50 % | −4,06 € | −4,06 € | 0,00 € |
| 75 % gegenüber 25 % | −15,30 € | +7,18 € | −22,48 € |
| 25 % gegenüber 75 % | +7,18 € | −15,30 € | +22,48 € |

Die Annahme, dass ein Konflikt mit beiden Reaktionen verbunden ist, ist bewusst stark und unbelegt. Die Differenz von 22,48 Euro folgt aus der vorgegebenen Mischung. Die Modellrechnung kennt weder echte Dienstpläne noch Öffnungszeiten oder Hilfen Dritter. Vor einer empirischen Anwendung brauchen wir datierte, vergleichbare Betreuungsfenster, tatsächliche Verfügbarkeit, Arbeitszeitwünsche, Veränderungen im Haushalt und Ausfälle nach Jobverlust. Einkommen des Haushalts, Lebenszufriedenheit und Zeitstress bleiben eigene Fragen nach [P07](../../../../../forschung/p07/README.md).

Die [ergänzende Haushaltsrechnung](Haushalte.md) verwendet dieselben Profile mit einem eigenen Szenario für Zweitverdienst, Transfers und Betreuungsaufteilung. Die Konfliktanteile aus diesem Abschnitt gehen dort nicht als zusätzliche Reaktion ein.

## 5 · Gegenproben mit bekannten Ursachen

Zwei getrennte Rechenproben verwenden den [Schätzer aus dem Methodenvergleich](robustheit.py). Die erste setzt zwei gleich große Gruppen mit +25 und −25 Euro an. Ihr Gesamteffekt ist null, ihre Effekte unterscheiden sich um 50 Euro.

Die zweite konstruiert dieselbe Beobachtung zweimal. In drei von 24 Regionen verlieren Betroffene gegenüber der Vergleichsgruppe 280 Euro. In einer Welt ist die Reform selbst die Ursache. In der anderen gibt es nur eine lokale Krise. Das Personenmittel ergibt in beiden Fällen −35 Euro und der regionale Median null Euro. Für die erste Welt trifft das Personenmittel die bekannte Wirkung, für die zweite Welt der Median. **Wer den Median wegen seiner Robustheit bevorzugt, könnte einen lokal konzentrierten echten Schaden übersehen.** Ohne zusätzliche Evidenz zur Ursache entscheidet keine der beiden Zahlen über die Wirkung.

Alle Ergebnisse sind explorativ. Vor Einsicht in historische Zielwerte sind die Gruppen, die erlaubten Vergleiche, der Umgang mit fehlenden Angaben, die erforderliche Präzision und der Umgang mit Mehrfachtests zu begründen. Das Projekt hat dazu noch keine empirische Freigabe. Die Punkte 30 und 31 in #72 bleiben offen.
