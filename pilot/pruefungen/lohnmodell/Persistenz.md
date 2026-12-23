# Wie lange bleiben niedrige Löhne niedrig?

**Q.3 · Reformfreie Erwerbsverläufe über 60 Monate · interne Entwicklungsrechnung**

Die Lohnvorgeschichte verbessert die Abbildung der ersten beiden Jahre. **Bei längeren Zeitabständen unterschätzt das Modell weiterhin, wie häufig Menschen am Ende wieder oder immer noch niedrig bezahlt werden.** Die öffentlichen Jahresdaten lassen außerdem sehr verschiedene Monatsverläufe zu. Für eine belastbare Eurorechnung über eine Reform fehlt damit weiterhin eine überzeugende Basis.

[Ausgangspunkt Q.2](Basis.md) · [Parameter und Quellen](persistenz.json) · [Lohnregel](persistenz.py) · [Auswertung](persistenzlauf.py) · [Tests](../../test_persistenz.py)

## Der Verlauf bei unveränderter Schwelle

Von 1.584 synthetischen Personen verdienen anfangs 720 unter 8,50 € je Stunde. Acht Ziehungsfolgen liefern 5.760 Verläufe dieser Gruppe. Jede Variante erhält dieselben Personen und äußeren Ereignisse. Es gibt keinen Mindestlohnschritt. Die Minijobgrenze bleibt bei 450 €. Die fünf Jahre beschreiben einen Zeitraum bei konstanten Regeln. Sie bilden keine Folge konkreter Kalenderjahre nach 2014 ab.

| Abstand zum Start | Unter 8,50 € mit Q.2 | Unter 8,50 € mit Q.3 | In Q.3 mit Hauptjob | Monatsbrutto Q.3 |
|---|---:|---:|---:|---:|
| 1 Jahr | 62,81 % | 63,92 % | 83,52 % | 778,26 € |
| 2 Jahre | 42,14 % | 52,44 % | 73,66 % | 740,89 € |
| 3 Jahre | 30,39 % | 49,87 % | 67,74 % | 710,90 € |
| 4 Jahre | 22,11 % | 46,73 % | 63,75 % | 696,44 € |
| 5 Jahre | 17,65 % | 45,16 % | 60,97 % | 675,74 € |

Die ersten beiden Prozentwerte beziehen sich nur auf die am jeweiligen Stichtag Beschäftigten. Die übrigen Spalten beziehen sich auf die gesamte untere Startgruppe, mit null Euro ohne Hauptjob. Im fünften Jahr sind 3.512 der 5.760 Verläufe in Beschäftigung. Das mittlere Monatsbrutto in Q.2 beträgt dann 782,17 €. **Der Unterschied von 106,43 € entsteht allein durch die Wahl des Modells.** Der Betrag ist auch wegen der fortgeschriebenen Abgänge und der fehlenden allgemeinen Lohnentwicklung unsicher.

## Was die Studien zur Modellierung beitragen

- [Uhlendorff, IZA DP 2482](https://repec.iza.org/dp2482.pdf) untersucht mit deutschen Paneldaten die Wechsel zwischen niedriger und höherer Bezahlung sowie Nichtbeschäftigung. Die Arbeit findet Hinweise auf eine Wirkung des früheren Zustands auch unter Berücksichtigung dauerhafter Unterschiede zwischen Personen. Aus den hier verfügbaren Übergangstabellen lässt sich deren jeweiliger kausaler Beitrag nicht isolieren.
- [Mosthaf, Schnabel und Stephani, 2011](https://doku.iab.de/zaf/2011/2011_3_zaf_mosthaf_schnabel_stephani.pdf) finden unterschiedliche Aufstiegschancen je nach persönlichen und betrieblichen Merkmalen, unter anderem dem Niedriglohnanteil im Betrieb. Im synthetischen Panel fehlen dafür repräsentative Betriebsdaten. Als Ersatzmerkmal dient die individuelle Lohnklasse beim Eintritt in den Betrieb. Ein eigener Effekt der Firma ist damit nicht geschätzt.
- [DIW Economic Bulletin 49/2017](https://www.diw.de/documents/publikationen/73/diw_01.c.572794.de/diw_econ_bull_2017-49.pdf) erläutert, wie fehlerhafte Monatsverdienste und Stundenangaben den abgeleiteten Stundenlohn beeinflussen können. Die Messprobe unten greift nur in die Auswertung ein. Wie häufig solche Fehler tatsächlich auftreten, bleibt offen.

## Wie die neue Regel funktioniert

In Q.2 bestimmt die aktuelle Lohnklasse allein die Verteilung der nächsten Lohnklasse für Beschäftigte. Q.3 merkt sich außerdem die anfängliche Klasse der Person und die Klasse beim Eintritt in den aktuellen Betrieb. Nach einem Betriebswechsel zählt das neu realisierte Eintrittsband ab dem Folgemonat. Nach einer Unterbrechung wird der Lohn beim Wiedereinstieg wie in Q.2 gezogen. Die Person behält ihr Startband. Die Erwerbszustände, Abgänge, Stundenregeln und Löhne innerhalb der Klassen folgen weiter Q.2. Eine andere Lohnklasse kann über die Verdienstgrenze auch die erreichbare Beschäftigungsform beeinflussen.

**Annahme im Hauptlauf.** Die beiden Merkmale gehen mit jeweils 50 % in die monatlichen Übergangswahrscheinlichkeiten ein. Die erste beobachtete Stelle hat mangels früherer Beobachtungen dasselbe Eintritts- und Startband. Die Klasse am Beobachtungsbeginn ist ein grober Ersatz für dauerhafte Unterschiede. Sie kann auch eine vorübergehende Situation festschreiben. Weder eine beobachtete Vorgeschichte vor dem Start noch eine gemessene Betriebsproduktivität liegen vor.

### Ableitung aus den Jahresdaten

Aus [Bonin et al., Tabellen 8.9 und 8.10](https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=146) verwenden wir die Übergänge 2013/14 und jetzt auch die Verbleibsanteile 2012/14. Wie in Q.2 wird auf einen Zieljob bedingt. Für jede der zwei unteren Startklassen i ist P die Einjahreszeile und D der Verbleib nach zwei Jahren. Bei unverändertem Profil bleibt in jedem Monat mit Wahrscheinlichkeit a^(1/12) die aktuelle Klasse erhalten. Andernfalls wird aus der Verteilung R gezogen, die auch dieselbe Klasse enthalten kann.

```text
a = (1 − D) / (1 − P[i]) − 1
R[j] = (P[j] − a × 1{j = i}) / (1 − a)
```

Damit ergibt sich nach t Jahren aus der anfänglichen Klasse i die Verteilung a^t × Einheitszeile(i) + (1 − a^t) × R. Das gilt bei ununterbrochener Beschäftigung und festem Profil. Die gemischten Gesamtverläufe können abweichen.

| Klasse des Profils | a | R unter 8,50 € | R ab 8,50 bis unter 10 € | R ab 10 € |
|---|---:|---:|---:|---:|
| Unter 8,50 € | 0,2275 | 52,55 % | 24,77 % | 22,68 % |
| Ab 8,50 bis unter 10 € | 0,0850 | 16,89 % | 37,20 % | 45,90 % |

Die obere Klasse ist im Startpanel leer. Beim Eintritt ab 10 € wird für den entsprechenden Anteil die frühere Monatsregel verwendet. Die offene Klasse endet für die simulierten Beträge wie in Q.2 bei 11,99 €. Ein längerfristiger nominaler Wachstumstrend und Verdienständerungen innerhalb einer Klasse fehlen. Die gemeinsame Verwendung von zwei unterschiedlichen Startjahrgängen mit Endjahr 2014 setzt vergleichbare Übergangsbedingungen voraus.

## Was die Überprüfung zeigt

### Ein und zwei Jahre sind jetzt Anpassungskontrollen

| Mittlerer absoluter Fehler über alle Zellen | Q.2 | Q.3 | Interner Richtwert |
|---|---:|---:|---:|
| Beschäftigungsformen nach einem Jahr | 0,45 | 0,44 | 2 Prozentpunkte |
| Lohnklassen nach einem Jahr | 0,54 | 0,38 | 2 Prozentpunkte |
| Lohnklassen nach zwei Jahren | 10,08 | 3,62 | 5 Prozentpunkte |

Für das zweite Jahr sind zwei der sechs Lohnzellen direkte Ziele. Die übrigen Anteile derselben Tabellenzeilen sind rechnerisch abhängig. Der kleinere Fehler belegt daher keine unabhängige Bestätigung. Er verdeckt eine Schwäche beim Abstieg aus der mittleren Klasse. Nach zwei Jahren verdienen dort 17,96 % im Modell unter 8,50 €, in der Studie 9,67 %. Für den Verbleib der unteren Gruppe ergeben sich 52,44 % gegenüber 55,01 %.

### Drei Jahre mit einer beweglichen Niedriglohngrenze

[Grabka und Schröder, DIW Wochenbericht 14/2019, Tabelle 2](https://www.diw.de/documents/publikationen/73/diw_01.c.618167.de/19-14.pdf) untersuchen vereinbarte Stundenlöhne in der Haupttätigkeit von 2010 bis 2013. Die Grenze liegt bei rund zwei Dritteln des jeweiligen Medians. Unser synthetisches Panel enthält nur die unteren Löhne. Seinen Median als gesamtwirtschaftlichen Median zu verwenden wäre irreführend. Wir nähern die Auswahl deshalb über veröffentlichte bundesweite Schwellen aus den IAQ-Berichten für [2010 mit 9,15 €](https://duepublico2.uni-due.de/servlets/MCRFileNodeServlet/duepublico_derivate_00045048/IAQ-Report_2012_01.pdf) und [2013 mit 9,30 €](https://www.uni-due.de/iaq/iaq-report-info.php?nr=2015-03) an. Stundenkonzept, Datenstand und Zusammensetzung sind damit nur näherungsweise vergleichbar.

| Zielgröße | DIW | Q.2 | Q.3 |
|---|---:|---:|---:|
| Am Ende beschäftigt, bezogen auf alle anfänglich Niedrigbezahlten | 76 % | 68,36 % | 68,36 % |
| Am Ende niedrig bezahlt, bezogen auf die dann Beschäftigten | 66 % | 34,86 % | 54,14 % |

Die simulierte Ausgangsgruppe umfasst 1.103 Personen pro Start. Nach drei Jahren liegen 6.032 von 8.824 Verläufen mit Job vor. Über einzelne Starts reicht der Niedriglohnanteil von 52,31 bis 56,24 %. Beide Abweichungen überschreiten die vorab gesetzte Orientierung von fünf Prozentpunkten. Die Studie war kein Kalibrierungsziel.

### Fünf Jahre mit niedrigem Vollzeitverdienst an zwei Startstichtagen

[Mosthaf et al., Tabellen 2 und 3](https://doku.iab.de/zaf/2011/2011_3_zaf_mosthaf_schnabel_stephani.pdf#page=6) wählen Personen, die 1998 und 1999 in Vollzeit niedrig entlohnt waren. Sie beobachten 2003, also vier Jahre nach dem zweiten und fünf Jahre nach dem ersten Stichtag, 16.998 Personen wieder in Vollzeit. Von diesen verdienen 74,8 % weiterhin wenig. Die Studie verwendet regional und zeitlich unterschiedliche Monatsgrenzen für Ost und West.

Im Modell verlangen wir Vollzeit und einen Monatsverdienst unter 1.472,20 € zu Beginn und in Monat 12. Diese feste Hilfsgrenze entspricht 8,50 € × 40 × 4,33. In Monat 60 prüfen wir erneut die Vollzeitfälle. Die Auswahl ergibt in Q.3 über alle Starts 2.379 Doppelbeobachtungen und davon 1.318 in Vollzeit am Ende.

| Zielgröße | Studie | Q.2 | Q.3 |
|---|---:|---:|---:|
| Vollzeit am Ende, bezogen auf die doppelte Startauswahl | 60,31 % | 55,07 % | 55,40 % |
| Niedriger Verdienst am Ende unter diesen Vollzeitfällen | 74,80 % | 37,71 % | 57,44 % |

60,31 % sind die Summe der beiden Vollzeitanteile in Tabelle 2. Für 20,24 % fehlt in der Studie die spätere Statusinformation. Das mindert die Vergleichbarkeit der ersten Zeile zusätzlich. Beim Niedriglohnanteil beträgt der Abstand in Q.3 17,36 Punkte. Mit durchgängig 1.300 € als Schwelle ergeben sich 46,30 %, mit 1.650 € dagegen 70,83 %. Die Grenzwahl verändert bereits die Startauswahl. Diese Probe erlaubt keine exakte Validierung des fünfjährigen Verlaufs.

## Warum der Stichtag allein nicht genügt

Von den zu Beginn unter 8,50 € Bezahlten liegen nach fünf Jahren 45,16 % der dann Beschäftigten wieder oder immer noch darunter. Nur **1,30 % der gesamten unteren Startgruppe** sind in allen 60 Monaten in einem Hauptjob unter der Schwelle. Selbst eine kurze Lücke oder ein vorübergehender Aufstieg unterbricht diese Folge. In Q.2 sind es 3,21 %.

In Q.3 durchlaufen 20,47 % der anfänglich Niedrigbezahlten mit einem durchgängigen ersten Jahr im selben Betrieb mindestens zwei Lohnklassenwechsel in diesen zwölf Monaten. Der [deutsche WDN-Bericht, Tabelle 10](https://www.ecb.europa.eu/home/pdf/research/wdn/WDN_country_Report_DE.pdf#page=14) berichtet für 2010–13 nur 3,1 % der Betriebe mit häufigeren als jährlichen Grundlohnänderungen. Die Erhebung bezieht sich auf Betriebe und Grundlöhne, die Simulation auf Personen und Stundenlohnklassen. Das ist ein Warnsignal mit verschiedenen Bezugsgrößen.

**Zusätzliche Diagnose nach Sichtung des Hauptlaufs.** Ein zweiter Lauf gestattet im selben Betrieb nur einen individuell versetzten Jahrestermin für eine Lohnprüfung. Dann gilt die zwölfte Potenz der Monatsmatrix. Bei Arbeitgeberwechsel bleibt die Monatsregel aktiv. Der Anteil unter 8,50 € nach fünf Jahren beträgt 45,31 % der dann Beschäftigten, die durchgehende Niedriglohnphase dagegen 4,05 % der Ausgangsgruppe. Die ähnliche Stichtagsquote verdeckt deutlich verschiedene Erwerbsgeschichten. Die Jahresvariante bleibt eine Gegenprobe.

Weitere Unsicherheiten betreffen zwei voneinander getrennte Annahmen.

- **Gewichte.** Wird ausschließlich das persönliche Startband berücksichtigt, liegt der Anteil unter 8,50 € nach fünf Jahren bei 49,86 %. Zählt nur die Eintrittsklasse im jeweils aktuellen Betrieb, sind es 38,15 %. Die Hälfte-Hälfte-Regel ist eine Setzung.
- **Messung.** Wenn nur am Dreijahresstichtag die Stunden für alle um 5 % zu niedrig oder zu hoch erfasst werden, ergibt die Division des unveränderten Bruttos durch die gemeldeten Stunden 45,04 % bzw. 62,98 % unter 9,30 €. Diese Stressprobe verändert weder die bezahlten Stunden noch den späteren Verlauf. Sie schätzt keine tatsächliche Fehlerverteilung.

## Schlussfolgerung

Die Stichtagswerte sind besser als in Q.2. Eine belastbare Reformprognose lässt sich daraus noch nicht ableiten. Vor allem fehlen passende Daten für die zeitliche Häufigkeit echter Lohnänderungen im selben Betrieb, die Dauer von Niedriglohnphasen und den Beschäftigungsverbleib nach mehreren Jahren. Der nächste sinnvolle Prüfschritt ist ein gemeinsamer Abgleich dieser drei Größen. Die 2022er Reform und ihre Reaktionen waren nicht Teil der Rechnung.

## Reproduktion

```sh
python3 -B -m pilot.pruefungen.lohnmodell.persistenzlauf
python3 -B -m unittest pilot.test_persistenz pilot.test_basislauf pilot.test_kern
```

[Lokale Ergebnisse je Variante und Start](../../../output/forschung/lohnkern/Persistenz.json) · Die acht Starts prüfen die Streuung der Simulation innerhalb desselben synthetischen Panels. Sie bilden keine acht unabhängigen Stichproben.
