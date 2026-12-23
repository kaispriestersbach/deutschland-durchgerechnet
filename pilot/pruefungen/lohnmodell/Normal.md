# Wie oft wechseln Beschäftigte auch ohne Reform?

**Deutschland durchgerechnet · Entwicklungsrechnung G.1**

Die [Folgerechnung H.1](Stundenneu.md) nutzt diese Verläufe zur Neuschätzung der Arbeitszeitreaktionen für beide Reformen.

2013 hatten 492 Befragte der betrachteten SOEP-Stichprobe einen Minijob im Haupterwerb und einen Stundenlohn unter 12 €. Im Folgejahr arbeiteten 80 in Teilzeit und 16 in Vollzeit. Das bisherige Modell schickte viel zu viele von ihnen in Vollzeit. Die neue Regel trennt die Beschäftigungsform von der Lohnklasse.

**Am stärksten ändert sich das Ergebnis für die anfänglichen Minijobber.** Ihr simulierter monatlicher Mehrverdienst gegenüber dem Verlauf ohne Reform sinkt gegenüber [F.1 mit gestaffelten Wechseln](Wechsel.md) um 7,93 € für die Einführung und um 7,67 € für die Erhöhung. Über alle 720 Ausgangspersonen sinkt er um 1,19 € beziehungsweise 0,18 €. Die historischen Verdienstvergleiche trifft G.1 insgesamt etwas schlechter.

## Die neue Grundlage aus der Zeit vor dem Mindestlohn

[Bachmann et al. (RWI und IAW, 2018), Tabelle 21](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/vergleich-datenquellen.pdf?__blob=publicationFile&v=2#page=56) veröffentlichen 3.756 ungewichtete Übergänge zwischen den SOEP-Befragungen 2013 und 2014 für Beschäftigte unter 12 € je Stunde. Diese Grenze beschreibt die damalige Stichprobe. Sie hat keinen Bezug zur 12-Euro-Reform 2022. Für den Wiedereintritt ziehen wir die fünf übrigen Ausgangszustände aus [Tabelle 15](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/vergleich-datenquellen.pdf?__blob=publicationFile&v=2#page=49) heran und gewichten sie nach Fallzahlen. Die letzte Zeile ist eine Näherung für Menschen, die den modellierten Arbeitsmarkt zuvor verlassen haben.

| Ausgangsform | Fälle | Minijob | Teilzeit | Vollzeit | Außerhalb |
|---|---:|---:|---:|---:|---:|
| Minijob | 492 | 55,28 % | 16,26 % | 3,25 % | 25,20 % |
| Teilzeit | 1.306 | 7,66 % | 66,77 % | 10,26 % | 15,31 % |
| Vollzeit | 1.958 | 0,51 % | 5,26 % | 83,35 % | 10,88 % |
| Außerhalb | 7.910 | 3,31 % | 6,50 % | 7,36 % | 82,83 % |

„Außerhalb“ umfasst Selbständigkeit, Ausbildung, Arbeitslosigkeit mit und ohne Leistungsbezug sowie Nichtpartizipation oder fehlende Erfassung. Unter den 124 Abgängen aus Minijobs sind 6 Selbständige, 12 Personen in Ausbildung, 22 Arbeitslose und 84 weitere Fälle. Wir rechnen in diesem Zustand mit null Verdienst aus den drei modellierten Hauptjobformen. Andere Einkünfte können weiter bestehen. Aus diesen Anteilen lässt sich keine Arbeitslosenquote ableiten.

**Grenzen der Übertragung.** Die Tabelle liefert Anteile der Befragten. Sie hat keine Bevölkerungsgewichte. Einzelne Zellen enthalten nur zehn oder 16 Personen. Der Bericht weist selbst auf die geringe Präzision hin. Laut [Anhang B.4](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/vergleich-datenquellen.pdf?__blob=publicationFile&v=2#page=74) beginnt Vollzeit hier bei 31 Wochenstunden. Für die Vergleichbarkeit mit F bleiben die synthetischen Ausgangsformen mit der bisherigen 30-Stunden-Schwelle erhalten. Die SOEP-Kategorie schließt Beamte ein. Für Oktober 2022 verwenden wir dasselbe Übergangsmuster als Szenario. Eine unmittelbar vor der Erhöhung erhobene gleich abgegrenzte Tabelle für alle vier Zustände steht uns nicht zur Verfügung.

## Was die neue Regel verändert

Die [bisherige Regel](../lohn2015/ruecktest/simulation/bevoelkerung.py) zog die Lohnklasse einschließlich der Möglichkeit eines Abgangs und leitete daraus oft unmittelbar eine Vollzeitstelle mit 160 Monatsstunden ab. Die [neue Regel](normalpfade.py) arbeitet in folgender Reihenfolge.

1. Wir teilen jede Fallzahl durch die Zeilensumme und bestimmen eine nichtnegative Monatsmatrix, deren zwölfte Potenz die vier Jahreszeilen reproduziert. Das setzt über die Monate konstante Übergangswahrscheinlichkeiten voraus. Die Beobachtungen zeigen nur den Start- und Endstatus. Zwischenzeitliche Wechsel und Verweildauern sind Modellannahmen.
2. Jeden Monat wird zunächst die Form einschließlich möglichem Aus- oder Wiedereintritt gezogen. Bei einem Zieljob bestimmen die bisherigen Bonin- oder Burauel-Tabellen die Lohnklasse. Dazu entfernen wir deren Spalte für Nichtbeschäftigung und normieren die übrigen Wahrscheinlichkeiten neu. Damit entfällt eine zweite Abgangsziehung. Die früheren unbedingten Lohnübergänge ändern sich dadurch ebenfalls.
3. Neue Angebote verwenden Stunden aus derselben Form und möglichst derselben Lohnklasse. Bei höheren Löhnen ziehen wir die Stunden aus der jeweiligen Form über die vorhandenen Klassen. Vor Monatsschwankungen begrenzen wir neue Minijobs auf 450 € oder heben die Stunden regulärer Angebote über diese Grenze. Die höhere Grenze von 520 € gilt im Reformeingriff 2022 wie in E.1. Die unveränderten Vertragsstunden bestehender Jobs können bei Schwankungen abweichen.
4. Die Reformrechnung verwendet dieselben Lohnanpassungsgeschwindigkeiten und Stundenfaktoren wie bisher. Die zusätzlichen Umwandlungen und Abgänge von F werden 2015 über Januar bis Juni aufgebaut. Die Juni-Ziele bleiben fest. Die Wahrscheinlichkeit je noch geeignetem Minijob wird auf acht Lernstarts an die veränderte Zahl geeigneter Verläufe angepasst. Für 2022 bleibt es bei der Nullannahme für **zusätzliche** Übergänge. Normale Wechsel laufen in beiden Welten weiter.

Wegen der gemeinsamen Tabelle und identischer Zufallszahlen verlaufen die Beschäftigungsformen im Hintergrund unter beiden Lohnprofilen gleich. Dass sich die Euroergebnisse stark annähern, folgt teilweise aus dieser Konstruktion. Das ist kein Beleg für engere statistische Unsicherheitsgrenzen.

## Wie gut stimmen die Übergänge?

Anteil der anfänglichen Minijobber nach zwölf Monaten ohne Reform. Für F integrieren wir die bisherige Angebotsregel über alle 828 Angebotslose und die anfänglichen Lohnklassen. Für G zeigen wir neben dem Ziel auch die realisierten Anteile über 16 Auswertungsstarts im gesamten synthetischen Panel beider Lohnbänder. Hier zählt die Zeit seit der Auswahl, weiter unten die Zeit seit dem Eingriff.

| Grundlage | Minijob | Teilzeit | Vollzeit | Außerhalb |
|---|---:|---:|---:|---:|
| F · Bonin | 54,85 % | 5,52 % | 36,29 % | 3,34 % |
| F · Burauel | 48,65 % | 4,65 % | 33,72 % | 12,98 % |
| SOEP-Ziel | 55,28 % | 16,26 % | 3,25 % | 25,20 % |
| G · simuliert | 54,58 % | 16,31 % | 3,23 % | 25,88 % |

Über die zwölf Zellen der drei Beschäftigungsformen fällt die mittlere absolute Abweichung vom SOEP-Ziel von 11,75 bzw. 10,55 auf 0,30 Prozentpunkte. Diese Übereinstimmung prüft die technische Kalibrierung an denselben Angaben. Die größte Verschiebung betrifft den Verbleib außerhalb der drei Formen und die Aufteilung regulärer Jobs.

## Was die Reformen nach zwölf Monaten bewirken

Monatlicher Bruttomehrverdienst je Ausgangsperson gegenüber der entsprechenden Welt ohne den Reformschritt. Mittel beider Lohnprofile. Die Gruppierung beruht auf dem Hauptjob im Oktober 2013 bzw. Juli 2022. Der Zielmonat liegt 27 bzw. 15 Monate nach der Auswahl. Die Tabelle vergleicht zwei Modellrechnungen, keine beobachteten Einzelverdienste.

| Ausgangsform | Personen | Januar 2016 · F | Januar 2016 · G | Oktober 2023 · F | Oktober 2023 · G |
|---|---:|---:|---:|---:|---:|
| Minijob | 272 | +22,79 € | **+14,86 €** | +24,45 € | **+16,78 €** |
| Teilzeit | 113 | +20,28 € | +17,20 € | +28,09 € | +25,99 € |
| Vollzeit | 335 | +32,17 € | +37,08 € | +50,33 € | +56,89 € |
| Alle | 720 | +26,76 € | **+25,57 €** | +37,07 € | **+36,89 €** |

Unter den anfänglichen Minijobbern gibt es weniger Wechsel in lange Arbeitszeiten. Bei anfänglich Vollzeitbeschäftigten bleiben mehr lange Arbeitszeiten erhalten. Die Verschiebungen gleichen sich im Mittel weitgehend aus. Ein geringerer positiver Reformeffekt bedeutet hier weiterhin einen Mehrverdienst gegenüber der simulierten Welt ohne Reform.

Im Januar 2016 ergeben sich bei G im Mittel 24,83 € ohne zusätzliche Statuswechsel. Umwandlungen steuern 2,02 € bei, Abgänge mindern den Effekt um 1,28 €. Mit dem Lohnprofil Bonin beträgt der Gesamtwert 25,69 €, mit Burauel 25,45 €. Für Oktober 2023 sind es 36,90 € bzw. 36,87 €. Die mittlere Arbeitszeitänderung beträgt −1,76 bzw. −0,51 Stunden pro Monat.

## Wie gut stimmen die monatlichen Verdienstvergleiche?

Die folgende Größe misst den zusätzlichen Anstieg des Monatsbruttos in der unteren gegenüber der benachbarten Lohngruppe in Logpunkten. Die Auswertung erfasst weiter Beschäftigte, 2022 im selben Betrieb. Die Befragungsgewichte und Zeitfenster folgen [Rechnung D](Tempo.md). Die Studienwerte stammen aus [Burauel et al., Tabelle 7](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) und [Bossler et al., Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39).

| Vergleich | Studie | F gestaffelt | G gestaffelt |
|---|---:|---:|---:|
| Welle 2015 | +1,09 | +2,21 | +2,07 |
| Welle 2016 | +6,58 | +5,04 | +4,77 |
| Oktober 2022 | +4,54 | +4,56 | +4,52 |
| November 2022 | +4,13 | +4,55 | +4,52 |
| Dezember 2022 | +4,68 | +4,54 | +4,50 |

Der mittlere absolute Fehler steigt bei gleicher Gewichtung beider Reformen von **0,763 auf 0,795 Logpunkte**. Wir bilden den Betrag je Lohnprofil und Fenster vor der Mittelung. Für 2015 steigt er von 1,333 auf 1,393, für 2022 von 0,193 auf 0,198. In der späteren Welle 2016 ergeben sich +6,66 Logpunkte beim Stundenlohn und −1,89 bei den Stunden. Der Stundenlohn liegt nahe dem Studienwert von +6,47. Die Stundenreaktion verdient eine erneute Prüfung mit vergleichbaren Gruppen und Zeitfenstern.

## Gegenproben und Modellwahl

[Sauer, Collischon und Riphahn, Tabelle 3](https://www.laser.fau.de/papers/paper/591.pdf#page=29) finden in 534.728 Beobachtungen aus den Integrierten Erwerbsbiografien (IEB) nach einem Jahr 14 % und nach zwei Jahren 23 % der anfänglichen Minijobber in regulärer Beschäftigung. Ausgangszeitpunkte sind jeweils der 1. November 1999 bis 2022 bzw. bis 2021. Die Abgrenzung erfolgt über den Verdienst und die Auswahl unterscheidet sich vom SOEP. Zudem enthält dieser Zeitraum Reformjahre. Wir nutzen die Angaben als Gegenprobe.

Die Hauptrechnung liefert rechnerisch 19,51 % nach einem und 29,69 % nach zwei Jahren. In einer zweiten Rechnung ersetzen wir nur die 19,51 % durch 14 %. Das Verhältnis von fünf Teilzeitstellen je Vollzeitstelle und der Anteil außerhalb bleiben gleich. Die frei werdenden Fälle verbleiben im Minijob. Daraus folgen rechnerisch **23,06 % nach zwei Jahren**, simuliert 23,20 %. Der Zweijahreswert war bekannt, ging aber nicht in die Anpassung ein. Das ist ein Plausibilitätsvergleich über verschiedene Grundgesamtheiten.

| Grundlage der normalen Übergänge | 2015 alle | 2015 anfängliche Minijobs | 2022 alle | 2022 anfängliche Minijobs | Mittlerer Fehler in Logpunkten |
|---|---:|---:|---:|---:|---:|
| F gestaffelt | 26,76 € | 22,79 € | 37,07 € | 24,45 € | 0,763 |
| G · SOEP unter 12 € | 25,57 € | 14,86 € | 36,89 € | 16,78 € | 0,795 |
| G · Minijobwechsel nach IEB | 25,25 € | 14,09 € | 36,34 € | 15,40 € | 0,774 |
| G · SOEP alle Löhne | 29,33 € | 15,54 € | 40,13 € | 17,30 € | 0,781 |

Die Tabelle zeigt jeweils den monatlichen Reformeffekt nach zwölf Monaten. Die SOEP-Gesamttabelle liefert vor allem für Vollzeit weniger Abgänge aus den modellierten Beschäftigungsformen. Für die Zielgruppe im unteren Lohnbereich ist die enger gefasste Tabelle die naheliegendere Hauptrechnung. Die Unterschiede zwischen den Varianten sind keine Konfidenzintervalle.

**Übertragung der Reformwechsel von F.** Die Juni-Ziele für 2015 bleiben bei 1,60 zusätzlichen Prozentpunkten regulärer Beschäftigung und 1,38 Punkten außerhalb, standardisiert auf den Anteil unter 8,50 € aus [Bossler, Liang und Schank, Tabellen 8 und 9](https://ying-liang.com/pdf/Paper_MW_minijobs.pdf#page=13). Auf den Auswertungsstarts ergeben sich in beiden Lohnprofilen rund 1,66 und 1,44 Punkte. Bleiben stattdessen auch die bisherigen Eintrittswahrscheinlichkeiten je geeignetem Minijob fest, ergeben sich 25,38 € statt 25,57 € im Januar 2016. Bei sofortigem statt gestaffeltem Wechsel steigt der frühe Verdienstkontrast von 2,07 auf 2,81 Logpunkte. Der Jahreswert bleibt gleich.

**Empfehlung.** G mit der Niedriglohntabelle für Fragen zur Beschäftigungsform verwenden und F gestaffelt beim Verdienstvergleich weiter ausweisen. Besonders unsicher sind Dauer und Wiedereintritt nach einem Abgang. Die Alterung des Panels wird bislang durch konstante Monatsquoten beschrieben. Die Verdienste nach zwölf Monaten lassen sich mit den Tabellen nicht unabhängig prüfen. Eine Hochrechnung auf die gesamte deutsche Beschäftigung wäre nicht gerechtfertigt.

## Reproduktion

[Tabellen und Parameter](normal.json) · [Monatliche Übergänge](normalpfade.py) · [Reformrechnung](normal.py) · [IEB-Gegenprobe](langfrist.py) · [Tests](../../test_normal.py)

Im Projektstamm mit Python ab 3.9. Voraussetzung ist die Referenzausgabe der [Rechnung F.1](Wechsel.md) unter `output/forschung/wechsel/Ergebnisse.json`. Die öffentlichen Tabellen sind in den Parametern enthalten. Die Programme benötigen keine externen Personendaten. Sie verwenden je Profil acht Lernstarts, 16 Auswertungsstarts und 1.584 synthetische Personen, davon 720 unterhalb der betreffenden Grenze. Für die Reformen und Lohnprofile werden die gleichen Zufallszahlen verwendet.

```sh
nice -n 15 python3 -B -m pilot.pruefungen.lohnmodell.normalpfade
nice -n 15 python3 -B -m pilot.pruefungen.lohnmodell.normal
nice -n 15 python3 -B -m pilot.pruefungen.lohnmodell.langfrist
python3 -B -m unittest pilot.test_normal
```

Unter `output/forschung/wechselbasis/` enthält `Pfade.json.gz` die aggregierten synthetischen Verläufe und Ausschnitte der Minijobpfade. `Ergebnisse.json` enthält beide SOEP-Varianten und die Referenz. `Langfrist.json` enthält die IEB-Gegenprobe. In den Matrizen ist die Reihenfolge Vollzeit, Teilzeit, Minijob und außerhalb. Der interne Schlüssel `ohne` steht für außerhalb der drei Formen. Die vorherigen Modellstände bleiben erhalten. Alle Vergleiche sind rückblickende Entwicklungsrechnungen.
