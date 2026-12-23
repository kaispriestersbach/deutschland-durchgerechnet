# Wenn sich Arbeitszeit und Beschäftigungsform gemeinsam ändern

**Deutschland durchgerechnet · Entwicklungsrechnung I.1 · 22. Dezember 2026**

Die [Folgerechnung J.1](Teilzeit.md) untersucht die normalen Wechsel in beide Richtungen und die Arbeitszeit danach getrennt nach Betrieb.

In der Welle 2016 sinken die Stunden bei durchgehenden Minijobs im selben Betrieb im Modell um **5,58 Logpunkte**. Unter allen weiterhin Beschäftigten, die 2014 einen Minijob hatten, sind es **1,83 Logpunkte**. Wer in eine reguläre Stelle wechselt, arbeitet häufig länger. Das verändert den Gruppenmittelwert.

Die Neuberechnung trifft das Monatsbrutto insgesamt besser als [H.1](Stundenneu.md). Bei der Arbeitszeit 2015 liegt H näher an den SOEP-Schätzungen. [G.1](Normal.md) hat weiterhin den geringsten mittleren Fehler beim Monatsbrutto. Ich würde I für die Untersuchung der Wechsel verwenden und beide Vergleichsrechnungen beibehalten.

## Was die Studien über Wechsel sagen

[Philipp vom Berge und Matthias Umkehrer, IAB Discussion Paper 8/2023, Tabelle 7 B](https://doku.iab.de/discussionpapers/2023/dp0823.pdf#page=42) untersuchen Hauptminijobs im Juni 2014. Wenn 8,50 € mal bisheriger Monatsstunden mehr als 450 € ergeben, müsste man bei voller Lohnanhebung für einen fortbestehenden Minijob die Stunden kürzen. Die Tabelle zeigt, um wie viele Prozentpunkte die Wechsel in reguläre Beschäftigung bis Juni 2015 vom Vorperiodenmittel abweichen.

| Stundenlohn vor Einführung | Grenze würde überschritten | Grenze würde eingehalten |
|---|---:|---:|
| 3,50 bis unter 5,50 € | +3,28 | +3,05 |
| 5,50 bis unter 6,50 € | +4,65 | +3,01 |
| 6,50 bis unter 7,50 € | +4,26 | +1,71 |
| 7,50 bis unter 8,50 € | +3,43 | +0,47 |

Die erste Spalte beruht auf 50.411, die zweite auf 89.486 Beobachtungen. Die einfachen Differenzen können Trends enthalten. Deshalb steuern sie nur die **relative Verteilung** zusätzlicher Umwandlungen. Die Werte für Nebenjobs bleiben außen vor. Unter 3,50 € verwenden wir den Mittelwert der acht Gewichte. Die Standardfehler stehen in der [Parameterdatei](interaktion.json).

[Die gleiche Studie, Tabelle 4](https://doku.iab.de/discussionpapers/2023/dp0823.pdf#page=22) findet für Vollzeitkräfte ohne Nebenjob, die beim selben Arbeitgeber bleiben, **1,28 Prozentpunkte** mehr Wechsel in Teilzeit (Standardfehler 0,23, 530.756 Beobachtungen). Für Hauptminijobs ergibt sich ein Übergangseffekt von 1,74 Punkten (0,44) in reguläre Beschäftigung. Diese Schätzungen vergleichen Löhne von 3,50 bis unter 8,50 mit 12,50 bis unter 20,50 €. Unser engeres Vergleichsband endet bei 10 €. Wir übertragen den Vollzeiteffekt auf das untere Band und testen den Minijobwert separat.

Die Hauptrechnung hält die bisherigen Juni-Ziele aus [Bossler, Liang und Schank, Tabellen 8 und 9](https://ying-liang.com/pdf/Paper_MW_minijobs.pdf#page=13) fest. Diese Autoren schätzen regionale Zusammenhänge für ausschließliche Minijobs. Wie in [F.1](Wechsel.md) setzen wir die Steigungen im unteren Band mit 3,7 Punkten für Umwandlungen und 3,2 für Abgänge an. Standardisiert auf 43,2 % Betroffene entspricht das 1,60 und 1,38 Punkten je 100 Ausgangsminijobs. Diese Übertragung ist eine Annahme. Der IAB-Wert von 1,74 ersetzt in der Gegenprobe die 3,7. Die Studienwerte werden nicht addiert.

## So arbeiten die neuen Regeln

1. **Hintergrund.** Die Arbeitsmarktverläufe aus G bleiben gleich. Für jede Person wird nun zusätzlich erfasst, ob zwischen Ausgangs- und Zielmonat durchgehend derselbe Betrieb und dieselbe Beschäftigungsform vorliegen. Eine Rückkehr zählt gesondert. Ein Wechsel der Form hat Vorrang, falls sich gleichzeitig der Betrieb ändert. Eine unveränderte Form im selben Betrieb kann Vertragsänderungen enthalten.
2. **Minijobs.** Im unteren Band erhalten passende Verläufe die Gewichte aus Tabelle 7 B. Auf den acht Lernstarts skalieren wir sie auf das Juni-Ziel. Abgänge behalten eine gemeinsame bedingte Wahrscheinlichkeit. Verbleib, Umwandlung und Abgang schließen sich gegenseitig aus. Beim Verbleib wirkt jeweils die stärkere Kürzung aus Verdienstgrenze und allgemeiner Stundenreaktion. Umgewandelte Jobs erhalten einmalig das Stunden- und Lohnangebot aus F. Ein zusätzlicher Abgang bedeutet null Hauptverdienst.
3. **Vollzeit.** Der Nenner umfasst anfängliche Vollzeitkräfte im unteren Studienband ohne Nebenjob mit demselben Arbeitgeber und ohne Nebenjob am zweiten Juni-Stichtag. Aus diesen Fällen ermitteln wir die Zielzahl. Nur bis dahin durchgehend passende Vollzeitverläufe können zu den zusätzlichen Teilzeitfällen zählen. Die Zahl der Wechsel steigt von Januar bis Juni auf das Ziel. Bei späterem natürlichem Wechsel oder zweitem Job endet der Eingriff wie bei Minijobs. Diese zeitliche Verteilung ist angenommen.
4. **Neue Teilzeitstelle.** Wir verwenden den Median der Monatsstunden bei normalen internen Teilzeitwechseln auf den Lernpfaden zwischen 53 und 129 Stunden. Das ergibt je Lohnprofil 78,5 bzw. 80 Stunden aus 66 bzw. 65 synthetischen Fällen. Die Stelle muss kürzer als die vorherige Vollzeit und oberhalb der Verdienstgrenze sein. Bei Umstellung gilt sofort mindestens 8,50 €. Eine weitere pauschale Stundenkürzung entfällt. Der so veränderte Job kann auch den Stundenlohnkontrast verschieben. Die Studie misst die Zahl der Übergänge, die Zielstunden sind eine Modellannahme.
5. **Stundenfaktoren.** Für April 2015 passen wir die bekannten Verhältnisse von Stundenrückgang zu Lohnanstieg aus [Ohlert, Tabelle 6 A und C](https://www.baua.de/DE/Angebote/Publikationen/Aufsaetze/artikel3943.pdf?__blob=publicationFile&v=2#page=20) an durchgehend gleiche Formen und Betriebe an. Die Verläufe werden mit ihrer verbleibenden Wahrscheinlichkeit gewichtet. Die Studie verwendet Betriebsdaten und verfolgt keine identischen Personen. Die Eingrenzung ist eine Näherung. Eine Gegenprobe gruppiert nach aktueller Form im Hintergrund. Für 2022 bleiben die Studienziele im selben Betrieb einschließlich interner Wechsel erhalten.

**Prüfung der Wechsel.** Über die 16 Auswertungsstarts ergeben sich im Juni 2015 im unteren Band 5,06 zusätzliche Umwandlungen je 100 anfängliche Minijobs mit drohender Grenzüberschreitung und 2,00 bei ausreichendem Spielraum. Über alle unteren Minijobs sind es 3,89 Umwandlungen und 3,33 Abgänge. Diese Simulationsergebnisse sind keine beobachteten Übergangsraten. Die Vollzeitwechsel in Teilzeit steigen im passenden Nenner um 1,28 Punkte. Bereits ohne Reform liegen sie bei 4,63 % gegenüber rund 2 % in der IAB-Behandlungsgruppe. Die Abweichung im Ausgangsniveau bleibt offen.

## Wie sich die Arbeitszeit zusammensetzt

Zusätzlicher Wachstumsunterschied gegenüber der benachbarten Lohngruppe in Logpunkten (100 mal Änderung des natürlichen Logarithmus). „Durchgehend“ begrenzt beide Lohnbänder auf dieselbe Form beim selben Betrieb über alle Monate. „Alle“ schließt weiterbeschäftigte Wechsler der jeweiligen Ausgangsgruppe ein. 2022 gilt auch dort die Bedingung desselben Betriebs an beiden Stichtagen.

| Ausgangsform | 2015 durchgehend | 2015 alle | 2016 durchgehend | 2016 alle | Okt. 2022 durchgehend | Okt. 2022 alle |
|---|---:|---:|---:|---:|---:|---:|
| Minijob | −2,04 | −0,54 | −5,58 | −1,83 | −2,10 | −1,98 |
| Teilzeit | −0,51 | −0,66 | −1,28 | −1,77 | −0,47 | −0,54 |
| Vollzeit | −0,77 | −1,01 | −2,20 | −2,46 | −0,62 | −0,62 |

**Die Differenz der Spalten ist kein isolierter Wechseleffekt.** Die Nenner ändern sich. Hält man den Nenner aller weiterbeschäftigten anfänglichen Minijobber fest, ergeben sich in der zweiten Welle −1,79 Punkte aus durchgängigen Minijobs, −1,67 aus den übrigen Hintergrundverläufen und +1,64 aus zusätzlichen Umwandlungen. Bei anfänglich Vollzeitbeschäftigten tragen zusätzliche Teilzeitwechsel −0,40 zum Gesamtwert von −2,46 bei. Abgänge fallen aus diesem Vergleich heraus. Rundungsdifferenzen sind möglich.

**Die Verdienstgrenze erklärt im Modell viel für 2015.** Der allgemeine Minijobfaktor fällt von 0,985 in H auf 0,028 in I. Setzen wir ihn auf null und behalten die 450-Euro-Grenze bei, ergeben sich bei durchgehenden Minijobs 2016 noch −5,51 statt −5,58 Punkte. Die Wirkung der Grenze steckt also bereits in der mechanischen Kürzung. In der gesamten Ausgangsgruppe steigt das simulierte Monatsplus dabei nur um 3 Cent. Der reguläre Faktor steigt von 0,287 auf 0,319. Teilzeit und Vollzeit teilen sich diesen Faktor. Die beiden Aprilziele von 0,083 und 0,556 können so nicht gleichzeitig getroffen werden.

Gegenüber den vertraglichen Stunden aus [Bonin et al., Tabelle 4.10](https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=109) und [Tabelle 8.14](https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=153) beträgt der mittlere absolute Fehler 4,51 Logpunkte in G, 3,50 in H und 4,31 in I. Die vier Vergleiche betreffen die ursprünglichen Gruppen einschließlich Wechslern. Die SOEP-Schätzung für Minijobs 2016 von −13,47 mit Standardfehler 8,17 ist besonders unsicher. Für die neu gebildete Gruppe durchgängig gleich Beschäftigter fehlt ein direkt vergleichbarer Zielwert.

## Wie gut stimmen die Monatsverdienste?

Vergleich der unteren mit der benachbarten Lohngruppe unter weiter Beschäftigten in Logpunkten. Die SOEP-Wellen beziehen sich auf 2014. Die Zeitgewichte und die drei überlappenden Dreimonatsfenster folgen [D.1](Tempo.md). Die Studienwerte stammen aus [Burauel et al., Tabelle 7](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) und [Bossler, Chittka und Schank, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39).

| Vergleich | Studie | G.1 | H.1 | I.1 |
|---|---:|---:|---:|---:|
| Welle 2015 | +1,09 | +2,07 | +1,69 | +1,90 |
| Welle 2016 | +6,58 | +4,77 | +3,97 | +4,47 |
| Oktober 2022 | +4,54 | +4,52 | +4,48 | +4,48 |
| November 2022 | +4,13 | +4,52 | +4,48 | +4,48 |
| Dezember 2022 | +4,68 | +4,50 | +4,46 | +4,46 |

Der absolute Fehler wird je Lohnprofil und Fenster vor der Mittelung gebildet. Bei gleichem Gewicht beider Reformen sinkt er von 0,908 in H auf **0,834 in I**. G erreicht 0,795. Für I entfallen auf die Einführung 1,458 und auf die Erhöhung 0,211. Die Rangfolge ist angesichts der wenigen Fenster und der unsicheren Schätzungen keine statistisch gesicherte Modellwahl.

## Monatsbrutto nach zwölf Monaten

Je Person der festen unteren Ausgangsgruppe gegenüber der Welt ohne den jeweils untersuchten Reformschritt. Die Einteilung bezieht sich auf den Hauptjob im Oktober 2013 bzw. Juli 2022. Alle 720 Personen bleiben im Nenner. Die Werte mitteln die beiden Lohnprofile.

| Ausgangsform | Personen | Januar 2016 H | Januar 2016 I | Oktober 2023 H | Oktober 2023 I |
|---|---:|---:|---:|---:|---:|
| Minijob | 272 | +10,66 € | +14,55 € | +16,59 € | +16,59 € |
| Teilzeit | 113 | +15,91 € | +16,50 € | +25,87 € | +25,87 € |
| Vollzeit | 335 | +37,38 € | +33,06 € | +56,68 € | +56,68 € |
| **Alle** | **720** | **+23,91 €** | **+23,47 €** | **+36,70 €** | **+36,70 €** |

Der durchschnittliche Stundenunterschied beträgt −2,01 Stunden pro Monat im Januar 2016 und −0,53 im Oktober 2023. Für die beiden Lohnprofile Bonin und Burauel liegen die Bruttoeffekte bei 23,55 und 23,39 € bzw. 36,72 und 36,68 €. Die Eurobeträge sind Szenarien ohne unabhängige Prüfung an verknüpften Abrechnungen.

### Zerlegung des Ergebnisses für Januar 2016

| Verlauf im Zielmonat | Erwartete Personen | Beitrag je Ausgangsperson | Beitrag in Monatsstunden |
|---|---:|---:|---:|
| Durchgehend gleiche Form und Betrieb | 195,21 | +10,40 € | −0,803 |
| Andere Hintergrundverläufe in Beschäftigung | 310,15 | +13,28 € | −1,042 |
| Bereits ohne Reform außerhalb | 208,19 | 0,00 € | 0,000 |
| Zusätzlicher Wechsel aus Minijob in reguläre Arbeit | 2,83 | +2,12 € | +0,167 |
| Zusätzlicher Abgang aus Minijob | 2,42 | −1,19 € | −0,181 |
| Zusätzlicher Wechsel aus Vollzeit in Teilzeit | 1,20 | −1,14 € | −0,147 |

Jede Zeile enthält die Differenz zur jeweiligen Stelle ohne Reform, geteilt durch alle 720 Personen. Die Zahlen sind Erwartungswerte, keine gezählten realen Personen. Ein zusätzlicher Wechsel ersetzt auch den Lohn- und Stundeneffekt, der bei Verbleib eingetreten wäre. Deshalb unterscheidet sich der Zeilenbeitrag vom Effekt des Abschaltens einer Regel.

## Wie stark hängen die beiden Regeln voneinander ab?

Wir kreuzen die beiden festgehaltenen Sätze von Stundenfaktoren mit den beiden Wechselregeln. In allen vier Zellen bleiben die Hintergrundpfade identisch. Angegeben ist der monatliche Bruttoeffekt im Januar 2016.

| Stundenfaktoren | Wechsel H | Wechsel I |
|---|---:|---:|
| H | +23,912 € | +22,668 € |
| I | +24,715 € | +23,470 € |

Bei alten Stundenfaktoren senkt die neue Wechselregel den Mittelwert um 1,244 €, bei neuen um 1,245 €. Die Differenz dieser Effekte liegt unter einem Cent. Die **direkte Wechselwirkung im mittleren Eurobetrag** ist somit sehr klein. Für die Interpretation der Gruppenstunden spielt die Auswahl der Wechsler dagegen eine große Rolle. Ein Teil der kleinen Kreuzdifferenz folgt bereits aus der Konstruktion mit sich ausschließenden Reaktionen.

| Gegenprobe für 2015 | Januar 2016 alle | Januar 2016 anfängliche Minijobs |
|---|---:|---:|
| I Hauptrechnung | +23,47 € | +14,55 € |
| Ohne zusätzliche Vollzeitwechsel | +24,71 € | +14,60 € |
| Neue Teilzeit mit bis zu 120 Monatsstunden | +24,12 € | +14,58 € |
| Gleiche Umwandlungswahrscheinlichkeit für geeignete Minijobs | +23,49 € | +14,61 € |
| IAB-Ziel von 1,74 Punkten für Hauptminijobs | +22,41 € | +11,91 € |
| Stunden nach aktueller Form im Hintergrund geschätzt | +23,43 € | +14,46 € |

Der Einfluss des Umfangs der neuen Teilzeitstellen ist deutlich größer als der Einfluss einer anderen Verteilung der Minijobumwandlungen bei gleicher Zielzahl. In den Gegenproben werden die Faktoren für die jeweils geänderte Auswahl neu geschätzt. Die Spannweite ist kein Konfidenzintervall.

## Warum bleibt Oktober 2022 so stabil?

[Bekhtiar et al., Abschnitt 5.2](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Beschaeftigungsbewegung-Lohnstruktur.pdf?__blob=publicationFile&v=4#page=81) finden den Anstieg innerbetrieblicher Umwandlungen für das dritte Quartal, im vierten Quartal ist er nicht zu erkennen. [Bossler, Chittka und Schank, Abbildung 5](https://docs.iza.org/dp17575.pdf#page=24) berichten bei Minijobs rund 2 % weniger Stunden und keinen vergleichbar ausgeprägten Gruppenunterschied beim Betriebsverbleib. Eine gleiche Betriebszugehörigkeit lässt interne Statuswechsel zu.

Die Hauptrechnung hält die zusätzlichen Übergänge für Oktober einschließlich Vollzeit zu Teilzeit bei null. Das ist bei fehlenden passenden Schätzungen eine Annahme. Die normalen Wechsel bleiben aktiv. Die gleichzeitige Anhebung der Minijobgrenze auf 520 € lässt in der Simulation bei durchgängigem Minijob die mechanische Kürzung auf null fallen. Mit geschätzter Stundenreaktion ergeben sich −2,10 Logpunkte. Der Minijobfaktor beträgt 0,302, der reguläre Faktor 0,120.

| Oktoberregel | Stunden anfängliche Minijobs im Oktober | Brutto alle im Oktober | Monatsplus Oktober 2023 |
|---|---:|---:|---:|
| H und I, gleicher Betrieb | −1,98 | +4,48 | +36,70 € |
| Schätzung nur bei durchgehend gleicher Form und Betrieb | −1,90 | +4,49 | +36,55 € |
| Nur Grenzwirkung im Minijob | −0,04 | +5,21 | +38,28 € |
| Alte Grenze von 450 € bei festen Faktoren und Wechseln | −4,49 | +3,53 | +34,58 € |

Die ersten beiden Zahlenspalten sind Logpunkte. Die Gegenrechnung mit 450 € isoliert die mechanische Begrenzung im Modell. Eine unveränderte Grenze hätte auch die Wechselentscheidungen beeinflussen können. Die Fortschreibung der kurzfristigen Reaktion bis Oktober 2023 ist empirisch offen.

## Reproduktion und Prüfstand

[Quellen und Annahmen](interaktion.json) · [Erwerbsverläufe](interaktionspfade.py) · [Modell und Zerlegung](interaktion.py) · [Tests](../../test_interaktion.py)

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek. Erforderlich sind die Pfade aus G.1 und die Lern- und Ergebnisdateien aus H.1. Die erste Zeile ergänzt Informationen zu Arbeitgeber, Zwischenmonaten und Grenzbindung. Sie prüft die aggregierten Zellen gegen die früheren Verläufe. Bei unveränderten Pfaden reicht anschließend die zweite Zeile zur Auswertung.

```sh
python3 -B -m pilot.pruefungen.lohnmodell.interaktionspfade
python3 -B -m pilot.pruefungen.lohnmodell.interaktion
python3 -B -m unittest pilot.test_interaktion
```

Die Dateien liegen in `output/forschung/interaktion/`. Die Neuberechnung reproduziert G und H für beide Profile und beide Reformen bei allen bisherigen Stunden-, Lohn- und Bruttokontrasten sowie den festen Gruppen mit Abweichungen unter 0,00000001. Acht Lernstarts und 16 getrennte Auswertungsstarts nutzen dieselben 1.584 synthetischen Personen. Die publizierten Bruttowerte bleiben außerhalb der neuen Schätzung. Die Studien waren bereits bekannt. Eine unabhängige Validierung und wissenschaftliche Freigabe stehen aus.
