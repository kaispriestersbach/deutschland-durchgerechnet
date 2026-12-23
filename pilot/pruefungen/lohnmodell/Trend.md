# Wie stark wären die Löhne ohne die Erhöhung auf 12 € gestiegen?

**Deutschland durchgerechnet · Entwicklungsrechnung N.1 · 23. Dezember 2026**

Die [Folgerechnung O.1](Starrheit.md) prüft anhand von Studien, wie häufig Nominallöhne im selben Betrieb sinken, gleich bleiben oder steigen.

Im neuen Szenario bringt die Oktoberreform ein Jahr später **52,41 € zusätzliches Monatsbrutto** je Person aus der Ausgangsgruppe. In [M.1](Mobilitaet.md) waren es 25,75 €. Der Unterschied entsteht vor allem dadurch, dass im neuen Modell weniger Beschäftigte von selbst über 12 € kommen. **Wie viel die Reform tatsächlich brachte, bleibt offen.** Das neue Szenario überschätzt den im Herbst 2022 gemessenen Wachstumsabstand in allen drei Monaten. Schon eine halbierte Streuung der individuellen Lohnänderungen senkt den Modellwert auf 34,34 €.

Für die weitere Arbeit würde ich die neue zeitliche Entwicklung als Szenario führen und M.1 als Referenz behalten. Die öffentlichen Daten helfen beim durchschnittlichen Trend. Wie oft individuelle Stundenlöhne nahe dem Mindestlohn unverändert bleiben oder sinken, ist für die Eurobeträge ebenso wichtig.

## Beide Reformen nach zwölf Monaten

Wir vergleichen das monatliche Brutto im Hauptjob mit und ohne die jeweilige Reform. Die Zuordnung folgt dem Job im Oktober 2013 bzw. Juli 2022. Alle 720 synthetischen Personen unter der neuen Schwelle bleiben im Nenner. Wer im Zielmonat keinen Job hat, geht mit null Euro ein. Die spätere Rechnung umfasst wie [bisher](README.md) auch die Anhebung der Minijobgrenze von 450 auf 520 €.

| Ausgangsjob | Personen | Januar 2016, M.1 und N.1 | Oktober 2023, M.1 | Oktober 2023, N.1 |
|---|---:|---:|---:|---:|
| Minijob | 272 | +14,05 € | +14,24 € | +17,48 € |
| Teilzeit | 113 | +21,67 € | +17,17 € | +37,75 € |
| Vollzeit | 335 | +51,05 € | +38,00 € | +85,71 € |
| **Alle** | **720** | **+32,46 €** | **+25,75 €** | **+52,41 €** |
| Monatsstunden je Person | | −2,75 | −0,47 | −0,66 |

Die frühe Reform wurde mit den bisherigen Regeln erneut simuliert. Ihr Ergebnis bleibt in beiden Profilen identisch. Der neue Betrag für Oktober 2023 entspricht **50,49 € in Preisen von Oktober 2022**. Die beiden Lohnprofile liefern nominal 52,62 € und 52,19 €. Diese Nähe sagt wenig über die Unsicherheit der Lohnregel aus.

### Warum steigt der errechnete Effekt?

Im Oktober 2023 liegen beide Verdienstniveaus niedriger als zuvor. **Ohne Reform** fällt der Modellwert von 1.175,80 € auf 1.074,03 €, **mit Reform** von 1.201,55 € auf 1.126,43 €. Weil der erste Rückgang größer ist, steigt die Differenz um 26,65 €. Alle Differenzen beruhen auf ungerundeten Beträgen.

| Ohne Oktoberreform | M.1 | N.1 |
|---|---:|---:|
| Juli 2023 mindestens 12 € unter den dann Beschäftigten der Ausgangsgruppe | 57,22 % | 31,52 % |
| Oktober 2023 unter 12 € unter allen 720 | 32,93 % | 51,33 % |
| Oktober 2023 ohne Job unter allen 720 | 22,19 % | 22,47 % |
| Rechnerischer Fehlbetrag bis 12 € je Ausgangsperson bei den Stunden ohne Reform | 32,84 € | 63,13 € |

Der letzte Wert ist die reine Lohnlücke. Die Reformrechnung berücksichtigt zusätzlich unter anderem Arbeitszeit, Beschäftigungswechsel und den Zeitpunkt der Anpassung. Schon ohne Reform können sich die Beschäftigungsanteile im zweiten Jahresblock leicht unterscheiden, weil der erreichte Lohn die Übergangswahrscheinlichkeit beeinflusst.

### Was passiert mit den Stundenlöhnen?

Die Tabelle zeigt durchschnittliche individuelle nominale Änderungen von Juli 2022 bis Juli 2023 ohne Oktoberreform bei durchgehender sozialversicherungspflichtiger Beschäftigung. Bei Verbleib in der unteren Gruppe beträgt der Anstieg bis September 2022 rund 1,24 %, bis Dezember 2,54 % und bis Oktober 2023 6,16 %. Die Personen müssen jeweils bis zum Messmonat im Betrieb bleiben.

| Ausgangslohn | Ziel bei Verbleib | Im Betrieb M.1 | Im Betrieb N.1 | Betriebswechsel M.1 | Betriebswechsel N.1 |
|---|---:|---:|---:|---:|---:|
| 10,45 bis unter 12 € | +5,61 % | +17,04 % | +5,43 % | +27,87 % | +12,39 % |
| 12 bis unter 13 € | +4,81 % | +7,99 % | +4,50 % | +16,69 % | +11,19 % |

Der modellierte Stundenlohn unterhalb von 12 € liegt im September 2022 bei 11,13 € gegenüber 11,15 € in M.1 und dem [Ausgangsanker von 11,17 €](README.md). Dieser Wert floss bereits in die Konstruktion der Juli-Gruppe ein.

## Vergleich mit den Studien

Wir messen den Unterschied im Wachstum des Monatsbruttos zwischen der unteren und der benachbarten Lohngruppe bei fortbestehender Beschäftigung. Alle Werte sind Logpunkte. Die SOEP-Wellen vergleichen mit 2014. Für 2022 ziehen wir in der Studie vom jeweiligen Dreimonatsunterschied im selben Betrieb den entsprechenden Unterschied für Juni bis September ab. Im Modell vergleichen wir die zusätzlichen Reaktionen auf die Reform in den beiden Lohngruppen. Das setzt voraus, dass die Bereinigung den Trend ohne Reform hinreichend erfasst. Die Fenster überlappen sich. Die Eurobeträge oben beziehen sich auf einen anderen Zeitraum und Personenkreis.

| Zeitraum | Studie | M.1 | N.1 | N.1 mit halber Streuung |
|---|---:|---:|---:|---:|
| Welle 2015 | +1,09 | +2,32 | +2,32 | +2,32 |
| Welle 2016 | +6,58 | +6,54 | +6,54 | +6,54 |
| Oktober 2022 | +4,54 | +4,06 | +5,18 | +4,86 |
| November 2022 | +4,13 | +4,15 | +5,27 | +4,85 |
| Dezember 2022 | +4,68 | +4,20 | +5,39 | +4,86 |

Bei [Burauel et al., Tabellen 6 und 7](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) liegt der Stundenlohnkontrast 2016 bei +6,47 Logpunkten. Im Modell gleichen sich ein zu hoher Lohnanstieg (+9,79) und eine Arbeitszeitreaktion von −3,26 weitgehend aus. Der mittlere absolute Fehler des Monatsbruttos über beide Wellen und Profile beträgt 0,635 Logpunkte.

Gegenüber [Bossler, Chittka und Schank, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39) steigt der mittlere absolute Fehler 2022 von **0,323 auf 0,828 Logpunkte**. Im Oktober trifft die Arbeitszeit mit −1,09 den Vergleichswert von −1,11 fast genau. Der Stundenlohn liegt mit +6,27 über +5,65. Im Dezember sind es +6,49 gegenüber +5,49 beim Lohn und −1,10 gegenüber −0,81 bei der Zeit. Bei gleichem Gewicht beider Reformen steigt der Bruttofehler von 0,479 auf 0,731 Logpunkte.

## Wie stark einzelne Annahmen das Ergebnis verändern

Die beiden Lohnspalten beziehen sich auf durchgehend regulär Beschäftigte im selben Betrieb mit einem Ausgangslohn unter 12 € von Juli 2022 bis Juli 2023. Das Reformplus gilt wieder für alle 720 Ausgangspersonen. Der Fehler ist die mittlere absolute Abweichung beim Monatsbrutto in Logpunkten. Die Varianten sind einzelne Gegenproben zu N.1. Die Spanne ist kein Konfidenzintervall.

| Rechenvariante | Lohnanstieg im Betrieb | Lohn sinkt | Reformplus Oktober 2023 | Fehler Herbst 2022 |
|---|---:|---:|---:|---:|
| M.1 mit Lohnvorgeschichte | +17,04 % | 17,78 % | +25,75 € | 0,323 |
| N.1 | +5,43 % | 48,06 % | +52,41 € | 0,828 |
| Arbeitszeitfaktoren aus M.1 | +5,43 % | 48,06 % | +50,09 € | 0,603 |
| Halbe Streuung vor Untergrenze | +5,47 % | 23,12 % | +34,34 € | 0,404 |
| Keine Lohnsenkung bei Verbleib | +5,42 % | 0,00 % | +40,28 € | 0,764 |
| Gleichmäßige Termine im ersten Jahr | +5,43 % | 48,06 % | +52,24 € | 0,723 |
| Kein Wachstumsvorsprung unter 12 € | +4,64 % | 52,10 % | +55,95 € | 0,895 |
| Wachstumsvorsprung jedes Quartal | +7,84 % | 35,27 % | +42,03 € | 0,499 |
| Nur Fachkräftetarif | +2,28 % | 63,03 % | +66,84 € | 1,073 |
| Älterer Vortrend von rund 13 und 6 % | +12,73 % | 20,46 % | +26,66 € | 0,188 |
| Alte Minijobregel | +5,43 % | 48,06 % | +51,75 € | 0,784 |
| Alter Tarifsockel aktiv | +6,01 % | 43,68 % | +47,59 € | 0,223 |

**Die Verteilung zählt.** Bei der übernommenen Streuung sinkt der nominelle Stundenlohn für 48,06 % der betrachteten Personen. 28,39 % verdienen genau 10,45 €. Bei halber Streuung vor Anwendung der Untergrenze sinkt der Anteil am Mindestlohn auf 8,97 %. Die Lohnlücke unterhalb von 12 € schrumpft, obwohl der durchschnittliche Zuwachs fast gleich bleibt. Hohe Zuwächse oberhalb von 12 € können die Lücke anderer Personen rechnerisch nicht ausgleichen.

**Grenzfall ohne Senkung.** In dieser Gegenprobe bleibt der Lohn bei Verbleib mindestens auf dem Ausgangsniveau. Wir verschieben die übrige Verteilung so, dass das Jahresziel weiter gilt. Das ergibt weniger Aufstiege über 12 € als in N.1, zugleich aber kleinere Fehlbeträge für viele, die darunter bleiben. Die rechnerische Lücke sinkt von 63,13 € auf 48,87 €. Ein Stundenlohn kann wegen variabler Verdienste oder geänderter Stunden auch bei gleichem Grundlohn sinken. Beide Gegenproben sind Annahmen.

**Der genaue Anpassungsmonat macht hier wenig aus.** Bei gleichmäßiger Verteilung der Termine im ersten Jahr verändert sich der Betrag um rund 16 Cent. Behält man die alten Arbeitszeitfaktoren bei, ändert er sich um 2,32 €. Die Lohnentwicklung und ihre Streuung erklären wesentlich größere Unterschiede.

**Die beste Übereinstimmung im Herbst entsteht mit einem älteren Vortrend.** Auch der übertragene Tarifsockel verbessert den kurzfristigen Vergleich. Die Herbstwerte können diese beiden sehr unterschiedlichen Erklärungen kaum trennen. Die jeweilige Jahreswirkung weicht um rund 21 € voneinander ab. Eine Auswahl allein nach dem kleinsten Fehler würde die Sicherheit der Modellrechnung überschätzen.

## Was hier schon kalibriert war

Die [Übertragung auf 2022](../lohn2022/Transfer.md) enthielt den Mindestlohn von 10,45 € im Juli, den Sprung auf 12 € im Oktober und ein eigenes Ausgangslohnniveau. Die späteren Fassungen ergänzten unter anderem die Geschwindigkeit der reformbedingten Lohnanpassung und die Reaktion der Arbeitszeit. [L.1](Wachstum.md) brachte individuelle Lohnänderungen ins Modell. [M.1](Mobilitaet.md) kalibrierte die Auf- und Abstiege nach Ausgangslohn und Vorjahreslohn. Für die spätere Reform verwendete M.1 die relativen Gewichte der älteren SOEP-Tabellen von 2012 bis 2014.

Offen war die Entwicklung, die Beschäftigte **ab Juli 2022 ohne die Oktobererhöhung** genommen hätten. Die Juli-Erhöhung ist in beiden Verläufen bereits enthalten. Wir beginnen mit denselben synthetischen Jobs und rechnen in beiden Welten vom gleichen Juli-Lohn aus. Die [gesetzlichen Stufen laut Destatis](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Mindestloehne/Tabellen/mindestlohnbereich.html) werden jeweils einmal berücksichtigt.

## Wie die neue Lohnentwicklung entsteht

### Welcher Teil lässt sich beobachten?

[Bachmann et al. (2026), Abschnitt 3.1 und Abbildung 1](https://www.degruyterbrill.com/document/doi/10.1515/ger-2025-0099/html) verfolgen Beschäftigte im selben Betrieb. Die Verdienstangaben stammen von den Arbeitgebern. Von April 2022 bis April 2023 steigt der Stundenlohn unterhalb von 12 € im Mittel um rund 19 %, im Band 12 bis 13 € um rund 10 %. Die Autoren schätzen unter Verwendung älterer SOEP-Trends Nettoeffekte von rund 6 bzw. 4 %. Die Ergebnisse sprechen für Auswirkungen auch oberhalb der neuen Schwelle. Die Beobachtung beginnt vor dem Julischritt und schließt beide Erhöhungen ein.

Die Differenzen 19 − 6 und 10 − 4 nutzen wir deshalb nur in einem Vergleichsszenario. Sie nähern die älteren Vortrends der Studie an. Weder diese Differenzen noch die beobachteten 19 und 10 % identifizieren den Verlauf von Juli 2022 bis Juli 2023 ohne Oktobererhöhung.

### Wie wir den allgemeinen Zuwachs schätzen

Die [Verdiensterhebung von Destatis](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Mindestloehne/Tabellen/lohnspreizung-bruttostundenverdienste.html?nn=206632) zeigt Stundenverdienste ohne Sonderzahlungen. Der Median steigt zwischen April 2022 und April 2023 von 18,75 € auf 19,56 € und damit um 4,32 %. Das unterste Dezil steigt von 10,90 € auf 12,25 € und enthält die unmittelbare Reformwirkung. Wir verwenden den Median als Näherung für das allgemeine Wachstum oberhalb des Mindestlohns. Ein Querschnittsmedian enthält auch Änderungen in der Zusammensetzung der Jobs.

Den zeitlichen Verlauf liefern die [tariflichen Bruttostundenverdienste ohne Sonderzahlungen, Destatis](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Tarifverdienste-Tarifbindung/Tabellen/std-ohne-sonderzahlungen-nach-leistungen-gesamtwirtschaft-quartal.html). Wir verwenden Fachkräfte, weil die tariflichen Stundenlöhne Ungelernter rund um Oktober selbst stark steigen. Auch Fachkräfte können indirekt betroffen sein. Die Indizes beziehen sich auf die Gesamtwirtschaft und setzen 2020 gleich 100.

| Gruppe | 2/2022 | 3/2022 | 4/2022 | 1/2023 | 2/2023 | 3/2023 | 4/2023 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fachkräfte | 103,2 | 103,5 | 103,8 | 104,6 | 105,2 | 106,0 | 106,2 |
| Angelernte | 103,9 | 104,3 | 105,6 | 106,4 | 107,3 | 108,2 | 108,5 |
| Ungelernte | 104,8 | 105,2 | 110,2 | 110,8 | 111,8 | 112,6 | 112,9 |

Wir ordnen das Quartalsmittel seinem ersten Monat zu und interpolieren geometrisch. Diese Zuordnung liefert angenäherte Monatswerte. Der Oktoberwert 2023 verwendet daher auch Informationen aus November und Dezember. Die Rechnung ist rückblickend.

1. Wir teilen das beobachtete Medianverhältnis 19,56 / 18,75 durch das Tarifverhältnis 105,2 / 103,2 für den gleichen Abstand von April zu April. Der verbleibende Faktor wird über zwölf Monate gleichmäßig verteilt. Das setzt voraus, dass die Differenz zwischen beiden Reihen über den Zeitraum stabil bleibt.
2. Für Juli bis Juli multiplizieren wir diesen Faktor mit 106,0 / 103,5. Das liefert **4,81 %**. Der Tarifanstieg ist damit im Median berücksichtigt. Eine Addition beider Wachstumsraten würde den Tarifanteil doppelt zählen.
3. [Bossler, Chittka und Schank, Tabelle B1, Spalte 1](https://docs.iza.org/dp17575.pdf#page=39) geben für 10,45 bis 11,99 € gegenüber 12 bis 12,99 € bei Betriebsverbleib vor dem Julischritt drei Wachstumsabstände von 0,85, 0,80 und 0,64 Logpunkten an. Wir übertragen den Durchschnitt von 0,763 Logpunkten einmal über die ersten drei Monate. Die Zeitfenster überlappen sich. Wir setzen voraus, dass der anfängliche Vorsprung erhalten bleibt. Ein erneuter Vorsprung in jedem Quartal ist eine eigene Variante. Das ergibt für die untere Gruppe im Hauptlauf **5,61 %** als Jahresziel.
4. Ab August 2023 berechnen wir für den verbleibenden Dreimonatsblock eine weitere Anpassungschance aus dem Index bis Oktober. Die Zuordnung folgt dem dann erreichten Lohn. Im ersten Jahr ist ein Anpassungstermin vorgesehen. Seine Wahrscheinlichkeit je Monat folgt dem Anteil dieses Monats am Jahreszuwachs. Der Termin kann eine Lohnerhöhung oder eine Lohnsenkung auslösen.

### Was weiterhin auf Annahmen beruht

Die neuen Zielraten ersetzen die alten Lohngewichte im Jahr 2022 auch für Betriebswechsel zwischen regulären Jobs. Die individuelle Streuung stammt weiterhin aus [Bachmann, Heinze und Klauser, Tabelle A1 und Abbildung 2](https://www.rwi-essen.de/fileadmin/user_upload/RWI/Publikationen/Ruhr_Economic_Papers/REP_25_1182.pdf#page=37). Für einen Wechsel bleibt der alte durchschnittliche Aufschlag von 5,938 Prozentpunkten bestehen. Das ist eine übernommene Annahme aus SOEP-Daten für 2013 bis 2019. Die Verdiensterhebung in der jüngeren Studie kann Beschäftigte nach einem Betriebswechsel nicht weiterverfolgen.

Die Verteilung wird für jeden Ausgangslohn so verschoben, dass der erwartete Zuwachs nach Begrenzung auf mindestens 10,45 € und vor Cent-Rundung dem Ziel entspricht. Einzelne Prüfziehungen können davon abweichen. Die gleichen Ranglose gelten für alle Varianten. Im selben Betrieb fortgeführte Minijobs erhalten im Hauptlauf denselben Trend und dieselbe Verteilung wie reguläre Jobs. Die ältere Verteilung erfasst nur reguläre Beschäftigung. Eine Variante behält deshalb die bisherige Minijobregel bei. Für Eintritte, Wechsel zwischen Minijobs und regulären Jobs und externe Minijobwechsel gelten weiterhin die früheren Angebotsregeln. Auch die regulären Beschäftigungsübergänge sind unverändert.

Der fiktive Tarifsockel von 8,60 € aus der frühen Simulation wurde in M.1 für 72 Startfälle auf 12,06 € umgerechnet und konnte bei Fortbestand ab Oktober greifen. Für eine solche konkrete Tarifvereinbarung gibt es in den verwendeten Daten für 2022 keinen Beleg. Die Hauptrechnung entfernt diesen Sockel für die spätere Reform. Eine Gegenprobe schaltet ihn wieder ein. Die frühe Reform behält ihre eigene Tarifregel.

Die [Verbraucherpreise laut Destatis](https://www.destatis.de/DE/Themen/Wirtschaft/Preise/Verbraucherpreisindex/Tabellen/Verbraucherpreise-12Kategorien.html) steigen von Juli 2022 bis Juli 2023 von 110,3 auf 117,1. Das entspricht 6,17 %. Wir rechnen die nominalen Löhne zur Kaufkraftkontrolle um. Einen gesonderten Inflationszuschlag setzen wir nicht an, weil die beobachteten Lohnreihen bereits Reaktionen auf die Preisentwicklung enthalten können.

## Wie die Rechnungen geprüft wurden

Die 1.584 synthetischen Personen, die beiden gleich gewichteten Profile Bonin und Burauel sowie die Zufallsfolgen für Beschäftigung und Lohnränge bleiben erhalten. Die späteren Löhne verwenden ein separates Los für den Anpassungsmonat. Für 2015 verwenden M.1 und N.1 dieselben neu erzeugten Pfade. Der Kontrolllauf prüft die frühere Fassung beider Reformen gegen die gespeicherten Ergebnisse. Die maximale Abweichung der verglichenen Reformkontraste und Änderungen nach zwölf Monaten beträgt in allen vier Fällen null.

Die Lohnentwicklung ohne den Oktober-Schritt wird unabhängig von den späteren Bruttokontrasten festgelegt. Die Geschwindigkeit der Reformanpassung und die Regeln für Beschäftigungswechsel bleiben bestehen. Wie in M.1 schätzen wir die Arbeitszeitfaktoren mit acht Lernstarts erneut. Für 2022 verwenden wir die Oktoberreaktion insgesamt und bei Minijobs. Die zusätzliche Rechnung mit festgehaltenen Faktoren trennt deren Einfluss ab. Die Prüfung umfasst 16 getrennte Zufallsstarts mit denselben Personen. Der ausgewiesene Fehler mittelt die absoluten Abstände zum jeweiligen Studienwert zunächst über Profile und Zeitfenster je Reform.

Die Studie für 2022 liefert sowohl Vorlaufinformationen als auch frühere Kalibrierungsziele für die Verhaltensregeln. Die Gegenüberstellung prüft die Vereinbarkeit der Modellteile. Für das zusätzliche Monatsbrutto aller 720 Personen nach zwölf Monaten fehlt ein direktes empirisches Vergleichsmaß. Eine unabhängige Validierung und wissenschaftliche Freigabe stehen aus.

## Reproduktion

[Quelldaten und Parameter](lohntrend.json) · [Lohnentwicklung](lohntrend.py) · [Pfade](trendpfade.py) · [Auswertung](trend.py) · [Szenarienansicht](trendansicht.py) · [Tests](../../test_lohntrend.py)

Im Projektstamm mit den bisherigen lokalen Ergebnissen aus H.1, K.1, L.1 und M.1. Die Berechnung verwendet einen Prozess mit regelmäßigen Pausen. Ergebnisse und lokale Ansicht stehen in `output/forschung/lohntrend/Ergebnisse.json` und `output/forschung/lohntrend/Trend.html`.

```sh
python3 -B -m pilot.pruefungen.lohnmodell.trendpfade
python3 -B -m pilot.pruefungen.lohnmodell.trend
python3 -B -m pilot.pruefungen.lohnmodell.trendansicht
python3 -B -m unittest pilot.test_lohntrend
```
