# Wie stark steigen und sinken niedrige Stundenlöhne?

**Deutschland durchgerechnet · Entwicklungsrechnung P.1 · 23. Dezember 2026**

[Einordnung der Wirkungen und Grenzen von P.1](Kausalitaet.md) · [Regeln, Quellen und Gegenproben](Regelregister.md)

Zwölf Monate nach der Einführung von 8,50 € ergibt das Modell **21,64 €** zusätzliches Monatsbrutto je anfangs betroffener Person. Für die Erhöhung auf 12 € sind es **31,37 €**. Gegenüber [O.1](Starrheit.md) sinken die Effekte um 5,10 € und 1,23 €. Die Differenzen sind vor Rundung berechnet.

**Für 2015 bleibt P.1 eine Sensitivitätsrechnung.** Das Modell trifft zwar die mittlere Lohnentwicklung vor der Einführung besser, produziert aber sehr hohe einzelne Zuwächse und verfehlt die längerfristigen Vergleichswerte stärker. Für 2022 liegen die kurzfristigen Monatsverdienstwirkungen etwas näher an den Studienwerten. Die öffentlich zugänglichen Studien bestimmen die Höhe der Kürzungen und Erhöhungen für die deutschen Zielgruppen nur indirekt.

[Interaktive lokale Ansicht](../../../output/forschung/lohnhoehe/Hoehe.html) · [Berechnung und Quellen](#wie-die-beträge-aus-den-studien-abgeleitet-sind) · [Reproduktion](#reproduktion)

## Wer wie viel mehr oder weniger verdient

Wir vergleichen die nominalen Bruttostundenlöhne derselben Personen nach einem Jahr **ohne den jeweiligen Reformschritt**. Die Beschäftigten blieben durchgehend sozialversicherungspflichtig im selben Betrieb. Die Mittelwerte für Erhöhungen enthalten nur gestiegene Löhne, die für Kürzungen nur gesunkene. Die Eurobeträge mitteln die individuellen Differenzen. Jede Zeile zeigt die neue Simulation P.1 neben [O.1](Starrheit.md).

| Zeitraum und Ausgangslohn | Erhöhung O.1 | Erhöhung P.1 | Plus je Stunde | Kürzung O.1 | Kürzung P.1 | Minus je Stunde |
|---|---:|---:|---:|---:|---:|---:|
| Okt. 2013 bis Okt. 2014 · unter 8,50 € | +20,03 % | +32,83 % | +2,42 € | −5,31 % | −5,14 % | −0,36 € |
| 8,50 bis unter 10 € | +15,11 % | +11,70 % | +1,08 € | −15,97 % | −10,45 % | −0,96 € |
| Juli 2022 bis Juli 2023 · 10,45 bis unter 12 € | +7,91 % | +8,00 % | +0,90 € | −3,57 % | −2,74 % | −0,31 € |
| 12 bis unter 13 € | +7,22 % | +7,26 % | +0,91 € | −4,91 % | −4,30 % | −0,54 € |

Die Zahl der Erhöhungen und Kürzungen bleibt in allen vier Gruppen gegenüber O.1 gleich. Damit lässt sich der Einfluss der Beträge bei denselben jährlichen Änderungsrichtungen beurteilen. Nachfolgende Lohn- und Beschäftigungsverläufe können sich ändern.

**Warum 32,83 % kritisch sind.** Unter 8,50 € ergibt sich für Personen mit einer Erhöhung ein mittlerer Anstieg von 32,83 %. Die Mitte der Verteilung liegt bei 18,83 % (Mittel der beiden Profilmediane). In den zwei Profilen verdoppelt sich der Lohn bei 281 von 4.337 und 347 von 4.336 simulierten Erhöhungen mindestens. Das entspricht im Mittel 7,24 %. In O.1 gab es hier keine Verdopplungen. Diese Häufung entsteht, weil die Anpassung für alle Beschäftigten allein über die Lohnzuwächse bei regulärem Verbleib ausgeglichen wird und die oberste Zielklasse offen ist. Die Studien belegen diese Häufung nicht. Bei einer feineren Einteilung nach vier Ausgangslöhnen steigen die bedingten Zuwächse unter 8,50 € sogar auf 42,86 %.

**Warum Kürzungen im Nachbarband höher ausfallen.** Im frühen Lauf erzwingen die bereits kalibrierten Abstiege unter 8,50 € eine Mindesthöhe der Kürzung. Verwendet man pauschal den historischen Rückgang von 5,16 %, lassen sich auf den Lernpfaden selbst im Grenzfall nur 5,26 und 5,40 % erreichen. Dann enden auf den Prüfpfaden alle Abstiege aus dem Nachbarband bei 8,49 €. Wenn die Kürzungsziele wie in P.1 zusätzlich die Zielklasse berücksichtigen, sinkt dieser Anteil auf 24,81 %. In O.1 waren es 0,94 %. Auch P.1 erzeugt hier noch eine auffällige Häufung. Für 2022 begrenzt der bereits geltende Stundenlohn von 10,45 € die mögliche Kürzung vor allem in der unteren Gruppe.

### Treffen die neuen Beträge die vorgegebenen Gruppenmittel?

| Gruppe | Einheit und Personenkreis | Ziel | O.1 Prüfpfade | P.1 Prüfpfade |
|---|---|---:|---:|---:|
| Unter 8,50 € | Logpunkte, an beiden Endpunkten beschäftigt | 17,45 | 13,32 | 17,36 |
| 8,50 bis unter 10 € | ebenso | 6,62 | 6,88 | 6,49 |
| 10,45 bis unter 12 € | Prozent, regulär im selben Betrieb | 5,61 | 5,50 | 5,71 |
| 12 bis unter 13 € | ebenso | 4,81 | 4,66 | 4,79 |

Auf den Lernpfaden liegen die Ziele für das Gesamtwachstum und die bedingte Kürzung in der Hauptvariante jeweils weniger als 0,01 Punkte vom erreichten Wert entfernt. Die getrennten Prüfpfade treffen die Gruppenmittel ebenfalls näherungsweise. Der Vergleich mit den Reformstudien prüft eine andere Größe.

### Gegenprobe mit vier frühen Ausgangsgruppen

Die feineren Wachstumsziele variieren auch innerhalb der bisherigen Vergleichsgruppe. Die Größen in den beiden rechten Spalten sind wiederum simuliert.

| Ausgangslohn | Ziel in Logpunkten | Prüfpfade in Logpunkten | Wenn gestiegen | Wenn gesunken |
|---|---:|---:|---:|---:|
| Unter 8,50 € | 20,04 | 19,96 | +42,86 % | −5,14 % |
| 8,50 bis unter 8,84 € | 7,73 | 7,25 | +11,29 % | −7,23 % |
| 8,84 bis unter 9,19 € | 11,62 | 12,10 | +24,03 % | −10,46 % |
| 9,19 bis unter 10 € | 5,69 | 5,43 | +10,95 % | −12,46 % |

## Was sich durch die Reformen ändert

Je Reform zählen alle 720 synthetischen Personen unter dem neuen Mindestlohn zu Beginn, einschließlich Minijobs und späterer Abgänge. Der Hauptjob zählt bei fehlender Beschäftigung mit null. Die Zuordnung folgt dem Ausgangsjob. Die spätere Rechnung umfasst auch die Anhebung der Minijobgrenze. Die folgende Tabelle vergleicht jeweils die Reform mit dem zugehörigen Verlauf ohne Reform.

| Ausgangsjob | Personen | Januar 2016 O.1 | Januar 2016 P.1 | Oktober 2023 O.1 | Oktober 2023 P.1 |
|---|---:|---:|---:|---:|---:|
| Minijob | 272 | +13,16 € | +12,70 € | +13,80 € | +13,59 € |
| Teilzeit | 113 | +16,66 € | +12,82 € | +22,01 € | +20,89 € |
| Vollzeit | 335 | +41,18 € | +31,88 € | +51,43 € | +49,35 € |
| **Alle** | **720** | **+26,75 €** | **+21,64 €** | **+32,60 €** | **+31,37 €** |
| Monatsstunden je Person | | −2,29 | −1,95 | −0,46 | −0,45 |

**2015.** Im Januar 2016 ergeben sich 830,18 € ohne und 851,83 € mit Einführung. Die hohen regulären Zuwächse erhöhen bereits den Verdienst ohne Reform. Der rechnerische Fehlbetrag zur Schwelle bei Stunden ohne Reform sinkt von 75,34 € auf 62,29 €. Die simulierte Reformwirkung fällt vor allem bei den anfangs Vollzeitbeschäftigten niedriger aus.

**2022.** Im Oktober 2023 ergeben sich 1.076,83 € ohne und 1.108,20 € mit Erhöhung. Die kleineren Lohnkürzungen senken den rechnerischen Fehlbetrag zu 12 € von 39,94 € auf 38,49 €. Die erneute Kalibrierung der Stundenfaktoren verändert den Reformeffekt nur um rund drei Cent.

### Wie empfindlich ist das Ergebnis?

| Annahme | Januar 2016 | Oktober 2023 | Fehler 2015/16 | Fehler Herbst 2022 |
|---|---:|---:|---:|---:|
| O.1 | 26,75 € | 32,60 € | 1,176 | 0,364 |
| P.1 | 21,64 € | 31,37 € | 1,442 | 0,328 |
| P.1 mit Stundenfaktoren aus O.1 | 21,64 € | 31,41 € | 1,442 | 0,332 |
| Kürzungsziel nur durch Sockel begrenzt | 21,18 € | wie P.1 | 1,434 | wie P.1 |
| Spanische Kürzungsverteilung | 21,13 € | 30,50 € | 1,477 | 0,314 |
| Alternative Wachstumsziele je Reform | 19,19 € | 23,28 € | 1,617 | 0,200 |

Für 2022 macht die Wahl des regulären Wachstumspfads in diesen Szenarien mehr aus als der Wechsel der Kürzungsquelle. Der alternative Vortrend senkt den Reformeffekt um 8,09 € gegenüber P.1. Die spanische Verteilung senkt ihn um 0,88 €. Die Spanne beschreibt Modellvarianten. Sie liefert kein statistisches Konfidenzintervall.

### Vergleich mit Studien zum Monatsbrutto

Die Studien messen den zusätzlichen Wachstumsabstand zwischen unterer und benachbarter Lohngruppe unter weiter Beschäftigten in Logpunkten. Die SOEP-Wellen beziehen sich auf 2014. Für den Herbst 2022 gelten Dreimonatsfenster bei Betriebsverbleib, bereinigt um den Vorlauf Juni bis September. Die Fehler in der vorigen Tabelle mitteln die absoluten Abweichungen über Lohnprofile und Zeitfenster. Die Beträge nach zwölf Monaten haben einen anderen Nenner und Zeithorizont.

| Zeitfenster | Studienwert | O.1 | P.1 |
|---|---:|---:|---:|
| Welle 2015 | +1,09 | +2,07 | +1,93 |
| Welle 2016 | +6,58 | +5,21 | +4,53 |
| Oktober 2022 | +4,54 | +4,82 | +4,80 |
| November 2022 | +4,13 | +4,81 | +4,78 |
| Dezember 2022 | +4,68 | +4,81 | +4,76 |

Die erste Welle bei [Burauel et al., Tabellen 6 und 7](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) wird besser getroffen. 2016 liegt der Stundenlohnkontrast bei +6,86 gegenüber +6,47 in der Studie. Die simulierte Arbeitszeitreaktion von −2,33 Logpunkten drückt den Monatsverdienstkontrast auf +4,53. Bei [Bossler, Chittka und Schank, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39) verringert sich die Abweichung in allen drei Herbstfenstern. Der über beide Reformen gleich gewichtete Fehler steigt von 0,770 auf 0,885 Logpunkte.

**Lohnmobilität als weitere Prüfung.** Nach einem Jahr erreichen wie in O.1 35,92 % der weiterhin Beschäftigten aus dem unteren Band mindestens 8,50 €. Der mittlere Fehler der [Übergangstabellen](Mobilitaet.md) steigt nach einem Jahr von 0,572 auf 0,575 Prozentpunkte, nach zwei Jahren von 1,68 auf 2,81. Die ersten Jahresangebote halten ihre Zielklasse. Bei einem späteren Minijobwechsel greift im Burauel-Profil eine andere Klassengrenze von 10,50 €. Die Einzelprüfung fand acht abweichende Jahresendklassen an der 10-Euro-Grenze, alle mit zwischenzeitlicher oder abschließender Minijobbeschäftigung. Die vier alten Reformprofile wurden mit maximaler Abweichung null reproduziert.

## Wie die Beträge aus den Studien abgeleitet sind

Die gesuchte Größe ist der mittlere prozentuale Anstieg **unter Personen mit Anstieg** und separat die mittlere Kürzung **unter Personen mit Kürzung**. Das mittlere Wachstum einer Lohngruppe allein lässt beide Größen offen. So ergeben bei 75 % Erhöhungen, 15 % Kürzungen und 10 % Stillstand sowohl +8 % und −4 % als auch +9 % und −9 % insgesamt +5,4 %. Daher brauchen wir eine weitere Annahme.

### Welche Informationen die Quellen liefern

* **Verteilung der Änderungen.** [Bauer, Bonin und Sunde, Abb. 2](https://docs.iza.org/dp959.pdf#page=36) zeigen jährliche Verdienständerungen westdeutscher Vollzeitbeschäftigter im Privatsektor bei gleichem Arbeitgeber und Beruf. Aus den in [O.1](Starrheit.md) digitalisierten Klassen für 1985 bis 1997 ergeben sich über die sichtbaren Klassen bedingte Mittel von −5,16 % und +6,89 %. Wir normieren jedes Jahr auf seine dargestellte Masse, mitteln die Jahre gleich und rechnen die Logklassen in Prozent um. Die Werte sind aus der Grafik abgeleitet. Sie gelten für die gesamte dort betrachtete Lohnverteilung. Arbeitszeitänderungen innerhalb der Vollzeit und variable Bestandteile können die Verdienste mitbewegen. Die Studie liefert keine aktuellen deutschen Stundenlohnmittel je Vorzeichen und Niedriglohnband.
* **Wachstum vor 2015.** Bei [Burauel et al., Tabelle 6, Spalte 1](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) verwenden wir die Konstante 6,62 und die Gruppendifferenz 10,83 im Einjahresmodell mit Jahresindikatoren. Aus Referenzperiode 2013/14 und Gruppenzuordnung rekonstruieren wir 17,45 Logpunkte unter 8,50 € und 6,62 für 8,50 bis unter 10 €. Gemessen wird die Änderung des vertraglichen Stundenlohns über alle Richtungen. Personen mit niedrig gemessenem Ausgangswert können schon durch Messfehler beim nächsten Interview aufholen. Auch vorweggenommene Lohnanpassungen sind möglich.
* **Feinere Gruppen als Gegenprobe.** Der [Bericht für die Mindestlohnkommission, Tabelle 3.8, Spalte 1, S. 62–63](https://www.iaw.edu/files/dokumente/ab_04_2021/Bericht-2022-Mindestlohn-Loehne-Arbeitszeiten.pdf#page=62) liefert für 2013/14 eine Konstante von 5,69 und Abstände von 14,35, 2,04 und 5,93. Daraus folgen bis zu den oberen Bandgrenzen 8,50, 8,84, 9,19 und 10 € die vier Ziele 20,04, 7,73, 11,62 und 5,69 Logpunkte. Beide Studien nutzen SOEP-Daten und sind daher keine unabhängigen Bestätigungen.
* **Wachstum 2022/23.** Wir übernehmen die [Rechnung N.1](Trend.md) mit dem [Stundenlohnmedian](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Mindestloehne/Tabellen/lohnspreizung-bruttostundenverdienste.html?nn=206632), dem [Tarifindex](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Tarifverdienste-Tarifbindung/Tabellen/std-ohne-sonderzahlungen-nach-leistungen-gesamtwirtschaft-quartal.html) und dem einmaligen Vorlaufabstand aus [Bossler, Chittka und Schank, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39). 5,61 % unter 12 € und 4,81 % im Nachbarband sind modellierte Jahresziele für den Verlauf ohne den Oktoberschritt. Die Gegenprobe übernimmt aus [Bachmann et al., Abb. 1](https://www.degruyterbrill.com/document/doi/10.1515/ger-2025-0099/html) näherungsweise 13 und 6 % als Vortrend. Sie ergeben sich aus gerundeten Wachstumsangaben von 19 und 10 % abzüglich geschätzter Reformeffekte von 6 und 4 %. Diese Rekonstruktion aus unterschiedlichen Datenquellen für ein anderes Zeitfenster eignet sich als Sensitivitätsrechnung.
* **Zweite Quelle für Kürzungen.** Im [OECD Employment Outlook 2014, Kasten 2.3, S. 60–61](https://www.oecd.org/content/dam/oecd/en/publications/reports/2014/09/oecd-employment-outlook-2014_g1g441e0/empl_outlook-2014-en.pdf#page=63) zeigt Panel A das untere Ausgangsdrittel der spanischen Vollzeitbeschäftigten im selben Job 2012. Die 40 sichtbaren Balken links der separaten Nullsäule ergeben bei Klassenmitten von −19,75 bis −0,25 % einen gewichteten Rückgang von rund 3,89 %. Das ist eine eigene Näherung aus der Abbildung. Die Randbereiche außerhalb der Grafik fehlen. Das beitragspflichtige Monatsbrutto, die Krisenphase und der spanische Arbeitsmarkt begrenzen die Übertragbarkeit. Nur die Gegenprobe ersetzt die deutsche Kürzungsverteilung durch diese Balken.

### Welche Modellregeln sich ändern

1. **Richtung und Zeitpunkt.** Die Jahresangebote entstehen aus denselben Zufallszahlen wie in O.1. Wir ändern nur die Höhe bei Verbleib, erhalten das Vorzeichen auf Centbasis und lassen Angebote bei Arbeitgeberwechsel, Eintritt und Wechsel zwischen Minijob und regulärer Beschäftigung unverändert. Wie bisher gilt die Verbleibsregel 2022 auch für fortbestehende Minijobs. Diese Übertragung ist ungesichert. Im frühen Lauf behalten Minijobs die bisherige Regel.
2. **Kürzung.** Je Ausgangslohn berechnen wir das Mittel der empirischen Rückgänge, die den Modellsockel von 3 € bzw. 10,45 € einhalten. Bei zu engem Spielraum nehmen wir den verfügbaren Centabstand. Im frühen Lauf berücksichtigen wir zusätzlich, ob der zuvor gezogene Endlohn unter oder über der Grenze von 8,50 € liegt. Ein Abstieg von 9 € muss mindestens 51 Cent betragen, ein Verbleib oberhalb der Grenze erlaubt höchstens 50 Cent Verlust. Über die Kürzungsfälle eines Ausgangsbandes mitteln wir die so berechneten Zielbeträge in Prozent. Ein gemeinsamer Faktor pro Band skaliert die ursprünglichen Kürzungen bis zu diesem Mittel. Die Form der Verteilung innerhalb eines Bandes bleibt eine Annahme.
3. **Erhöhung.** Nach der Kürzung bestimmen wir je Band einen zweiten Faktor für die positiven Beträge. Für 2015 treffen wir das Mittel von 100 × ln(Endlohn / Startlohn) bei Beschäftigung an beiden Endpunkten. Minijobs, Wechsel und zwischenzeitliche Unterbrechungen bleiben mit ihren gegebenen Änderungen im Mittel. Die regulär im Betrieb Verbleibenden tragen dadurch die gesamte erforderliche Korrektur. Das kann bei ihnen sehr hohe Anstiege erzeugen. Für 2022 treffen wir das arithmetische Prozentmittel der durchgehend regulär im selben Betrieb Beschäftigten. Die unterschiedlichen Nenner folgen den verfügbaren Zielgrößen. Für beide Richtungen verwenden wir eine Intervallsuche mit Cent-Rundung. Die frühen Zielklassen unter 8,50 €, 8,50 bis unter 10 € und ab 10 € haben Vorrang. Die Faktoren werden in späteren Jahresblöcken wiederverwendet, ohne die späteren Ergebnisse zum Nachjustieren zu verwenden.
4. **Prüfung.** Pro Lohnprofil Bonin und Burauel verwenden wir acht Lernstarts und 16 getrennte Prüfstarts mit denselben 1.584 synthetischen Personen. Wir gewichten beide Profile gleich. Die Stundenfaktoren werden wie in O.1 auf den Lernpfaden bestimmt. Eine Kontrollrechnung hält sie fest. Die Ergebnisse testen andere Zufallsfolgen. Mehrere Studien gingen bereits in frühere Modellschritte ein. Es liegt keine unabhängige empirische Validierung vor.

## Reproduktion

[Parameter und Quellen](lohnhoehe.json) · [OECD-Balkenhöhen](kuerzungen.json) · [Betragsregeln](lohnhoehe.py) · [Pfade](hoehenpfade.py) · [Auswertung](hoehe.py) · [Szenarien](hoehenansicht.py) · [Tests](../../test_lohnhoehe.py)

Im Projektstamm mit den bisherigen lokalen Ergebnissen bis O.1 ausführen. Die Pfaderzeugung und Auswertung verwenden jeweils einen Prozess mit regelmäßigen Pausen.

```sh
python3 -B -m pilot.pruefungen.lohnmodell.hoehenpfade
python3 -B -m pilot.pruefungen.lohnmodell.hoehe
python3 -B -m pilot.pruefungen.lohnmodell.hoehenansicht
python3 -B -m unittest pilot.test_lohnhoehe
```

Die Ergebnisse stehen unter `output/forschung/lohnhoehe/` in `Ergebnisse.json` und `Hoehe.html`. Für die optionale Neuerstellung der Balkenhöhen aus dem Original mit PyMuPDF dient `python3 -B -m pilot.pruefungen.lohnmodell.lohnhoehe output/forschung/lohnstarrheit/quellen/oecd.pdf`. Das Skript prüft die Dateisumme.
