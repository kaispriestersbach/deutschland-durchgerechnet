# Was passiert mit den Minijobs nach einer Mindestlohnreform?

**Deutschland durchgerechnet · Entwicklungsrechnung F.1 vom 22.12.2026**

Die [Folgerechnung G.1](Normal.md) kalibriert die normalen Wechsel anhand der SOEP-Befragungen 2013 und 2014 und prüft die Entwicklung nach zwei Jahren.

2015 wechselten zusätzliche Minijobber in reguläre Beschäftigung, überwiegend in Teilzeit. Fast ebenso viele waren am Folgestichtag ohne Beschäftigung. Beide Entwicklungen wirken auf den mittleren Bruttoverdienst in entgegengesetzte Richtungen. In der Simulation bleiben zwölf Monate nach der Einführung rund **0,50 bis 0,72 € zusätzlich pro Ausgangsperson** gegenüber dem bisherigen Modell.

**Die neue Regel bildet die vorgegebenen Übergangsquoten annähernd ab, trifft den frühen Verdienstanstieg aber schlechter.** Deshalb bleibt die [Zweigruppenrechnung aus E](Arbeitszeit.md) der Vergleichsmaßstab. Für Oktober 2022 fehlen belastbare Raten für zusätzliche Wechsel. Die Hauptrechnung setzt sie auf null und zeigt separat, was eine Übertragung der 2015er Raten bewirken würde.

## Was die Studien belegen

### Einführung 2015

[Bossler, Liang und Schank (2026), Tabellen 8 und 9](https://ying-liang.com/pdf/Paper_MW_minijobs.pdf#page=13) vergleichen den Status von Minijobbern am 30. Juni 2014 und 30. Juni 2015. Die Studie verwendet administrative Erwerbsbiografien, schließt Mehrfachbeschäftigte aus und nutzt regionale Unterschiede in der Betroffenheit. Die geschätzten **zusätzlichen** Wechsel ergeben sich aus dem jeweiligen Koeffizienten mal 0,432, dem durchschnittlichen regionalen Anteil unter 8,50 €.

| Ziel | Koeffizient | Standardfehler | Zusätzliche Fälle je 1.000 Ausgangsminijobs |
|---|---:|---:|---:|
| Regulär beschäftigt | 0,037 | 0,003 | 15,98 |
| davon im selben Betrieb | 0,034 | 0,003 | 14,69 |
| davon in anderem Betrieb | 0,003 | 0,002 | 1,30 |
| Ohne Beschäftigung | 0,032 | 0,009 | 13,82 |
| Minijob verlassen, separate Schätzung | 0,068 | 0,009 | 29,38 |

Die beiden Zielkoeffizienten summieren sich auf 0,069. Wir verwenden ihre Summe und zählen die gerundete Gesamtschätzung kein zweites Mal. Der kleine externe Anteil ist statistisch unsicher. Ohne Beschäftigung kann unter anderem Arbeitslosigkeit, Ausbildung oder Ruhestand bedeuten. Das ist keine Zahl dauerhafter Arbeitsplatzverluste.

Der [IAB-Kurzbericht von vom Berge und Weber, Abbildung 2](https://doku.iab.de/kurzber/2017/kb1117.pdf#page=7) zeigt für Januar 2015 gegenüber Januar 2014 einen Anstieg der innerbetrieblichen Umwandlungen in Teilzeit von 40.220 auf 91.416 und in Vollzeit von 12.869 auf 18.079. Von den 56.406 zusätzlichen Umwandlungen entfielen **90,76 % auf Teilzeit**. Dieser deskriptive Anteil liefert die Aufteilung im Modell, auch für den kleinen externen Anteil. Mit allen Umwandlungen vom Januar 2015 läge er bei 83,49 %. Die IAB-Zahlen und die Juni-Koeffizienten dürfen wegen ihrer verschiedenen Zeiträume und Grundgesamtheiten nicht addiert werden.

### Erhöhung auf 12 € im Oktober 2022

[Bekhtiar et al. (2025), Abschnitt 5.2 und Abbildungen 5.9–5.10](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Beschaeftigungsbewegung-Lohnstruktur.pdf?__blob=publicationFile&v=3#page=75) finden einen Anstieg interner Wechsel in reguläre Beschäftigung im dritten Quartal, vor allem bei mittelgroßen Betrieben. Für das vierte Quartal ist kein statistisch gesicherter Anstieg erkennbar. Im Oktober stieg auch die Minijobgrenze von 450 auf 520 €. Bei einem Stundenlohn von 10,45 € und 43 Stunden ergeben sich 449,35 €, nach der Erhöhung bei unveränderter Zeit 516 €. Der bisherige Status bleibt in diesem Beispiel möglich.

Die Ausgangsquoten im zweiten Quartal von 0,24 % in reguläre Beschäftigung und 0,14 % in die Gegenrichtung beziehen sich auf alle Beschäftigten des jeweiligen Betriebs. Sie sind als individuelle Wechselwahrscheinlichkeiten ungeeignet. [Bossler, Chittka und Schank, Abschnitt 6](https://www.degruyterbrill.com/document/doi/10.1515/ger-2025-0062/html) finden kurzfristig keinen deutlichen Unterschied im Betriebsverbleib zwischen Minijobs und regulären Stellen. Der weitere Verdienst nach einem Betriebswechsel bleibt dabei offen.

Für Oktober setzen wir weder zusätzliche Umwandlungen noch zusätzliche Abgänge in Nichtbeschäftigung voraus. **Diese Nullannahme ist ein Szenario.** Normale Wechsel in alle Richtungen laufen weiter. Der Juli-Schritt gehört wie in E zum Ausgangsniveau.

## Wie sich das Monatsbrutto verändert

Unterschied im Wachstum der unteren gegenüber der benachbarten Lohngruppe, in Logpunkten (100 × Logarithmusänderung). Mittel aus den beiden Übergangsmodellen. Die Wellen 2015 und 2016 beziehen sich jeweils auf 2014.

| Vergleich | Studie | E mit zwei Gruppen | F mit Wechseln |
|---|---:|---:|---:|
| Welle 2015 | +1,09 | +1,66 | **+3,07** |
| Welle 2016 | +6,58 | +4,46 | **+5,04** |
| Oktober 2022 | +4,54 | +4,56 | **+4,56** |
| November 2022 | +4,13 | +4,55 | **+4,55** |
| Dezember 2022 | +4,68 | +4,54 | **+4,54** |

Die Zielwerte stammen aus [Burauel et al., Tabelle 7](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) und [Bossler et al., Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39). Die Zuordnung zu den Befragungsmonaten und die rollierenden Dreimonatsfenster folgen der [Rechnung D](Tempo.md). Die Studienwerte waren vor dem Lauf bekannt. Bei gleichem Gewicht beider Reformen steigt der mittlere absolute Fehler von **0,77 auf 0,98 Logpunkte**. Für 2015 steigt er von 1,34 auf 1,76, für 2022 bleibt er bei 0,19. Die Beträge der Fehler werden je Übergangsmodell und Fenster vor der Mittelung gebildet.

**Warum 2015 höher ausfällt.** Umgewandelte Stellen haben im Modell häufig längere Arbeitszeiten. In der frühen Welle steigt der Stundenlohnkontrast in F auf +3,24 und der Stundenkontrast liegt bei −0,17. In der späteren Welle ergeben sich +7,59 und −2,56. Personen ohne Beschäftigung fehlen im Vergleich der weiter Beschäftigten. In der Rechnung mit fester Ausgangsgruppe weiter unten tragen sie dagegen einen Verdienst von null bei.

**Wie wichtig der Zeitpunkt ist.** Der starke Januaranstieg im IAB-Bericht motiviert einen einmaligen Impuls ab Januar. Verteilen wir ihn gleichmäßig über Januar bis Juni, erreicht die erste Welle +2,21 statt +3,07. Die spätere Welle und das Jahresziel bleiben gleich. Der mittlere absolute Fehler über beide Reformen fällt auf 0,763 Logpunkte und liegt damit praktisch gleichauf mit E (0,768). Die beiden Juni-Stichtage identifizieren den genauen Zeitverlauf nicht. Ein Teil der Wechsel könnte bereits in den aus Studien abgeleiteten durchschnittlichen Stundenreaktionen enthalten sein.

**Übertragung auf Oktober 2022.** Die Gegenprobe setzt für Oktober 2022 bereits im ersten Reformmonat die Hälfte oder die volle Höhe der für Juni 2015 kalibrierten Zusatzquoten im unteren Lohnband an. Dann läge der Verdienstkontrast bei +5,18 bzw. +5,81 statt +4,56 Logpunkten. Von den Studienfenstern wird dafür nur der Vergleich von Juli bis Oktober ausgewertet. Innerbetriebliche Wechsel bleiben enthalten, externe Wechsel und Abgänge fallen aus dem paarweisen Betriebsvergleich heraus. Die große Abweichung spricht gegen eine mechanische Übertragung.

## Was bei den 720 Ausgangspersonen ankommt

Monatlicher Mehrverdienst in Euro pro Person gegenüber der Welt ohne den untersuchten Reformschritt. Die mittleren beiden Spalten zerlegen die Änderung gegenüber E. Die Übergänge nach Bonin und Burauel sind zwei getrennte Modellvarianten. Alle Werte sind simuliert, die Summen können durch Rundung um einen Cent abweichen.

| Zielmonat | Übergänge | E | Umwandlung | Abgang | F |
|---|---|---:|---:|---:|---:|
| Januar 2016 | Bonin | +30,78 € | +2,68 € | −1,96 € | **+31,49 €** |
| Januar 2016 | Burauel | +21,53 € | +2,19 € | −1,68 € | **+22,03 €** |
| Oktober 2023 | Bonin | +40,96 € | 0,00 € | 0,00 € | **+40,96 €** |
| Oktober 2023 | Burauel | +33,17 € | 0,00 € | 0,00 € | **+33,17 €** |

Unter den 272 Personen, die ganz zu Beginn einen Minijob hatten, erhöht sich der simulierte Mehrverdienst im Januar 2016 von 24,91 auf 26,55 € bzw. von 17,84 auf 19,03 €. Der Mittelwert über alle 720 Personen verdeckt sowohl größere individuelle Gewinne als auch Einkommensverluste.

| Veränderung der Personenzahl im Januar 2016 gegenüber E | Minijob | Teilzeit | Vollzeit | Ohne Job |
|---|---:|---:|---:|---:|
| Bonin | −7,89 | +3,84 | +0,39 | +3,66 |
| Burauel | −6,61 | +3,22 | +0,33 | +3,07 |

Das sind Erwartungswerte über alle 720 Ausgangspersonen. Die ursprüngliche Zuordnung erfolgt im Oktober 2013 bzw. Juli 2022. Die Auswahl der einzelnen Minijobs für den Reformimpuls erfolgt im Juni 2014 bzw. Juli 2022. Eine Person mit ursprünglich regulärer Beschäftigung kann bis Juni 2014 bereits in einen Minijob gewechselt sein. Die Beträge für [Januar 2016](../../f1/README.md) und [Oktober 2023](../../f6/README.md) sind mangels verknüpfter Verdienstverläufe über alle Arbeitgeber empirisch ungeprüft.

## Wie zuverlässig sind die normalen Wechsel?

Die auffälligste Schwäche liegt in der Ausgangssimulation. Bei einem Aufstieg in höhere Lohnklassen vergibt [die bisherige Angebotsregel](../lohn2015/ruecktest/simulation/bevoelkerung.py) oft eine Vollzeitstelle mit 160 Stunden. Dadurch wechseln bereits ohne Reform viele Minijobber in Vollzeit.

[Sauer, Collischon und Riphahn (2026), Tabelle 3](https://www.laser.fau.de/papers/paper/591.pdf#page=29) beobachten im langjährigen Mittel 14 % der Minijobber nach zwölf Monaten und 23 % nach 24 Monaten in regulärer Arbeit. Die Studie verwendet Novemberstichtage und eine Verdienstgrenze. Unsere feste Gruppe umfasst dagegen gezielt Niedriglohnbeschäftigte, hat andere Ausgangsmonate und verwendet die simulierte Beschäftigungsform. Die folgende Rechnung dient daher allein der Empfindlichkeitsprüfung.

| Zeitraum ab Auswahl | Übergänge | Regulär im Referenzpfad | Vergleichsannahme | F beim geänderten Hintergrund |
|---|---|---:|---:|---:|
| 27 Monate bis Januar 2016 | Bonin | 58,16 % | 24,69 % | +31,59 € |
| 27 Monate bis Januar 2016 | Burauel | 45,20 % | 24,69 % | +22,24 € |
| 15 Monate bis Oktober 2023 | Bonin | 41,13 % | 16,64 % | +40,01 € |
| 15 Monate bis Oktober 2023 | Burauel | 35,20 % | 16,64 % | +32,58 € |

Für den Vergleich setzen wir eine abflachende Kurve durch die beiden Studienwerte. Mit b = 23/14 − 1 ergibt sich für m Monate der Anteil 0,14 × (1 − b^(m/12)) / (1 − b). Die 27 Monate liegen außerhalb der beiden beobachteten Zeitpunkte. Wir gewichten nur am Zielmonat die regulären Stellen der anfänglichen Minijobber in beiden Welten herunter und ersetzen sie anteilig durch den Mix der verbliebenen Minijobs. Abgänge und die absoluten zusätzlichen Reformwechsel bleiben gleich. Das ändert die Eurodifferenz hier um weniger als einen Euro, die Verteilung der Beschäftigungsformen jedoch erheblich. Die absoluten Bestände eignen sich deshalb nicht zur Hochrechnung.

## Wie die Übergänge modelliert sind

1. **Auswahl.** Ein einzelner Minijob im unteren Lohnband am Ausgangsstichtag muss im Vormonat und im Reformmonat beim Ausgangsbetrieb noch als einzelner Minijob unter der neuen Lohngrenze bestehen. Der Zusatz endet mit einer Unterbrechung, einem Arbeitgeber- oder Statuswechsel oder einem weiteren Job im Hintergrundpfad. Danach gilt wieder der bisherige Pfad. Das ist eine vereinfachte Annahme über die Dauer von Abgängen und Umwandlungen. Der IAB-Anteil von 82 % nach sechs Monaten betrifft den Bestand umgewandelter Stellen, während hier der Unterschied zu einer hypothetischen Welt ohne Eingriff gemessen wird.
2. **Kalibrierung.** Wir ordnen den gesamten regionalen Zusatz dem unteren Band zu. Daher nehmen wir dort für Juni 2015 3,7 und 3,2 Prozentpunkte als Ziel. Auf alle Minijobs mit dem Studienanteil 43,2 % umgerechnet ergeben sich 1,60 und 1,38 Punkte. Zur Umsetzung teilen wir jedes Ziel durch den Anteil der im Lernlauf bis Juni noch geeigneten Pfade. Das ergibt zwei konkurrierende Wahrscheinlichkeiten für einen einmaligen Impuls. Auf den Auswertungspfaden wird im Januar keine spätere Information zur Auswahl verwendet. Die acht Lernstarts und 16 Auswertungsstarts bleiben getrennt. Regionale Betroffenheit ist kein individuell gemessenes Risiko.
3. **Prüfung der Umsetzung.** Im Juni ergibt die Rechnung standardisiert 1,62 bzw. 1,65 zusätzliche Prozentpunkte reguläre Beschäftigung und 1,40 bzw. 1,43 Punkte ohne Beschäftigung. Die Nähe zu den Vorgaben prüft die technische Übertragung. In einer vorsichtigeren Variante reduzieren wir beide Zielraten im unteren Band auf 43,2 % ihres Werts. Dann liegt die erste Welle bei +2,26 und die zweite bei +4,71 Logpunkten.
4. **Neue Stelle.** [Bonin et al., Abschnitt 3.4.5, Fußnote 43](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2#page=75) unterscheiden Tagesentgelte unter 17 €, von 17 bis 28 € und darüber. Die ersten beiden Anteile betragen intern 13,7 und 33,4 %, extern 6,3 und 27,3 %. Für Teilzeit setzen wir bei 8,50 € beispielhaft 480, 680 und 950 € Monatsbrutto an, für Vollzeit 160 Stunden in der oberen Klasse. Der Lohn einer neu umgewandelten Stelle liegt mindestens am neuen Mindestlohn. Der neue Verdienst ersetzt den bisherigen Modellwert vollständig. Bei niedrigeren bzw. höheren Teilzeitverdiensten ergibt sich im Januar 2016 gemittelt über die Übergangsmodelle +26,33 bzw. +27,34 € statt +26,76 €. Die Studie beschreibt alle beobachteten Übergänge, die Beträge sind eigene Annahmen.
5. **Abgänge und Zugänge.** Bei Nichtbeschäftigung fällt das gesamte sonst erwartete Brutto des einzelnen Jobs weg. Normale Wiedereintritte und Wechsel zwischen Teilzeit, Vollzeit und Minijob bleiben erhalten. Für zusätzliche umgekehrte Wechsel und Neueinstellungen fehlt eine passende individuelle Rate. [Bonin et al., Abschnitt 3.4.4](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2#page=73) finden Hinweise auf geringere Zugänge. [Bekhtiar et al., Kapitel 5.1](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Beschaeftigungsbewegung-Lohnstruktur.pdf?__blob=publicationFile&v=3#page=64) warnen für 2022 vor unterschiedlichen Vortrends. Betriebliche Einstellungszahlen erfassen auch Arbeitgeberwechsel. Die feste Ausgangsgruppe erlaubt keine Aussage zum gesamtwirtschaftlichen Beschäftigungssaldo.

## Reproduktion

[Parameter und Quellen](wechsel.json) · [Ergänzende Minijobpfade](wechselpfade.py) · [Berechnung](wechsel.py) · [Tests](../../test_wechsel.py)

Im Projektstamm mit Python ab 3.9. Die erste Zeile erzeugt nur die fehlenden Verläufe der einzelnen Minijobs. Für neue Szenarien bei gleichen Pfaden genügt die zweite Zeile.

```sh
python3 -B -m pilot.pruefungen.lohnmodell.wechselpfade
python3 -B -m pilot.pruefungen.lohnmodell.wechsel
python3 -B -m unittest pilot.test_wechsel
```

Die Ausgangsdateien liegen unter `output/forschung/arbeitszeit/` und lassen sich bei Bedarf mit den [Programmen aus E.1](Arbeitszeit.md) erzeugen. Unter `output/forschung/wechsel/` enthält `Minijobs.json.gz` die zusätzlichen synthetischen Pfade und `Ergebnisse.json` die Übergangsmatrizen, Jahresbeträge, Studienvergleiche und Varianten. Die Rechenstände A bis E bleiben reproduzierbar. Keine wissenschaftliche Freigabe.
