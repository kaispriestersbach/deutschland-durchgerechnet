# Wie gut bildet das Modell Erwerbsverläufe ohne Mindestlohnreform ab?

**Q.2 · Empirische Kalibrierung mit veröffentlichten Tabellen · interne Prüfung**

**Für ein Jahr bildet Q.2 die angelernten Übergänge gut ab. Über zwei Jahre steigen zu viele Personen aus dem niedrigen Lohnbereich auf.** Schon die Wiederholung der jährlichen Lohnregel erklärt einen großen Teil der Abweichung. Für einen belastbaren Vergleich der Reformen ist die Grundlage damit noch zu unsicher.

[Modellkern Q.1](Kern.md) · [Daten und Prüfplan](basis.json) · [Monatsregel](basis.py) · [Auswertung](basislauf.py) · [Tests](../../test_basislauf.py)

## Der wichtigste Befund

Von den anfangs unter 8,50 € Bezahlten liegen nach zwei Jahren im Modell 42,14 % weiterhin unter dieser Schwelle, wenn nur die am Ende Beschäftigten zählen. In der entsprechenden SOEP-Tabelle sind es 55,01 %. Die Differenz von knapp 13 Prozentpunkten bleibt trotz guter Anpassung nach einem Jahr bestehen.

| Mittlerer absoluter Fehler über alle Zellen | Q.1 | Q.2 | Interne Prüfschwelle |
|---|---:|---:|---:|
| Beschäftigungsform nach einem Jahr, 12 Zellen, angepasst | 7,52 | **0,45** | 2 Prozentpunkte |
| Lohnklasse nach einem Jahr, 6 Zellen, angepasst | 17,71 | **0,54** | 2 Prozentpunkte |
| Lohnklasse nach zwei Jahren, 6 Zellen, zurückgehalten | 15,40 | **10,08** | 5 Prozentpunkte |

Die Schwellen sind vor dem Simulationslauf gesetzte Arbeitshilfen. Sie haben keine statistische Signifikanzinterpretation. Jede Zelle zählt gleich, unabhängig von der Größe der Zeile. Die Fehler beziehen sich auf die über acht Zufallsfolgen zusammengefassten Anteile. Über einzelne Starts reicht der Zweijahresfehler von 8,68 bis 11,09 Prozentpunkten. Keine Ziehung besteht diese Prüfung. Beim einjährigen Lohnfehler reichen die Einzelwerte von 0,25 bis 2,04 Punkten.

## Welche Daten in die Monatsregel eingehen

1. **Beschäftigungsform und Rückkehr.** [Bachmann et al. 2018, Tabellen 15 und 21](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/vergleich-datenquellen.pdf?__blob=publicationFile&v=2#page=49) liefern ungewichtete SOEP-Übergänge 2013/14. Die ersten drei Zeilen stammen aus 3.756 Fällen unter 12 € je Stunde. Die fünf weiteren Zeilen stammen aus der Gesamtstichprobe. Die Grenze von 12 € bezeichnet hier die damalige Auswahl. [Fallzahlen](normal.json)
2. **Lohnklassen.** [Bonin et al. 2018, Tabelle 8.9](https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=146) liefert die Klassen unter 8,50 €, 8,50 bis unter 10 € und ab 10 € für 2013/14. Die Anteile sind bedingt auf einen Zieljob. So wird der Abgang nur über den Beschäftigungsstatus gezogen. Für Eintritte wird die Verteilung der Zieljobs aus der Arbeitslosigkeitszeile auf alle fünf Ausgangszustände außerhalb der drei Jobformen übertragen. [Eingangswerte](../lohn2015/ruecktest/simulation/bevoelkerung.json)
3. **Stunden nach Minijob.** [Bachmann et al., S. 47 und 54](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/vergleich-datenquellen.pdf?__blob=publicationFile&v=2#page=57) berichten im gesamten Minijob-Sample 16,31 Wochenstunden nach Wechsel in Teilzeit und 37,76 in Vollzeit. Beim direkten Wechsel skaliert Q.2 die gezogenen Stunden der jeweiligen Zielform auf diese Mittelwerte vor Grenzkorrektur. Danach sind weitere Wechsel möglich.
4. **Betriebswechsel.** [Bachmann, Heinze und Klauser, Tabelle A1](https://www.rwi-essen.de/fileadmin/user_upload/RWI/Publikationen/Ruhr_Economic_Papers/REP_25_1182.pdf#page=38) liefern 3.772 freiwillige Wechsel unter 56.483 Beobachtungen aus 2013–19. Daraus folgt eine konstante Monatswahrscheinlichkeit von 1 − (1 − 3.772 / 56.483)^(1/12). Die Übertragung von sozialversicherungspflichtig Beschäftigten auf alle Formen einschließlich Minijobs ist eine Näherung. Die spätere Beobachtungszeit schließt die Reform ein. Dieser Baustein ist keine reine Vorreformschätzung.

Die Anpassung nutzt die veröffentlichten Jahresanteile. Für die acht Beschäftigungszustände und die drei Lohnklassen wird jeweils eine nichtnegative Monatsmatrix bestimmt, deren zwölfte Potenz die entsprechende Jahresmatrix reproduziert. Das Verfahren prüft jede Zelle auf höchstens 0,00000001 Abweichung in Wahrscheinlichkeiten. Monatsverläufe zwischen Befragungen sind damit modelliert. Die Tabellen belegen weder individuelle Suchdauern noch die Reihenfolge der Zwischenwechsel.

## Was Q.2 tatsächlich simuliert

Aus Q.1 kommen die 1.584 synthetischen Hauptjobs, die Zustände für Betrieb, Lohn, Stunden und Dauer sowie ein vorab gezogener Satz von Zufallszahlen je Person und Monat. 720 Personen starten unter 8,50 €, 864 im anschließenden Band. Der Ausgangsquerschnitt beruht auf Daten für 2014. Für beide historischen Zeitfenster wird dieselbe Startverteilung verwendet. Ein Lauf über 24 Monate stellt den Abstand zwischen zwei Beobachtungen 2012 und 2014 nach. Er ist keine Fortschreibung über den Januar 2015 hinweg.

Q.2 ersetzt für die Basisrechnung die illustrativen Angebots- und Annahmeregeln von Q.1 durch beobachtete Übergangshäufigkeiten. Die tatsächliche Form des Vormonats bestimmt die nächste Statuszeile. Wer einen Job hat, behält bei unveränderter Lohnklasse den Stundenlohn. Beim Bandwechsel oder Einstieg wird ein Wert aus dem Zielband gezogen. Für die unteren Bänder dient der synthetische Ausgangspool, für die offene obere Klasse zunächst eine Gleichverteilung zwischen 10,00 und 11,99 €. Das ist eine Setzung. Die Daten identifizieren weder die Einzelbeträge noch Lohnänderungen innerhalb einer Klasse. Auch Messfehler in den berichteten Stundenlöhnen können als Bewegung zwischen Klassen erscheinen.

Lohnklasse und Form werden bedingt auf den vorherigen Zustand getrennt gezogen. Ein Betriebswechsel setzt die Dauer zurück. Bei Form- oder Betriebswechsel stammen die Stunden aus der jeweiligen Zielform. Sonst bleiben sie erhalten, soweit die Verdienstgrenze es zulässt. Q.2 unterscheidet beim Wechsel keine interne Bewerbung, Kündigung oder unfreiwillige Versetzung. Die beobachteten Wechselquoten ersetzen die explizite Entscheidung über ein Angebot. Sie sind als Basis für spätere Reformreaktionen nur eingeschränkt geeignet.

Die Rechnung hält die Politik konstant. Es gibt keinen Mindestlohnimpuls, keine reformbedingten Entlassungen und keine Änderung der Minijobgrenze. Andere Einkommen außerhalb des Hauptjobs bleiben ausgeklammert.

## Ein Jahr im Detail

Anteile in Prozent. In jeder Zelle steht zuerst die veröffentlichte SOEP-Quote, dann Q.2. Die letzte Spalte fasst fünf Zustände für den Vergleich mit Q.1 zusammen.

| Startform | Vollzeit | Teilzeit | Minijob | Außerhalb |
|---|---:|---:|---:|---:|
| Vollzeit | 83,35 / 83,32 | 5,26 / 5,33 | 0,51 / 0,73 | 10,88 / 10,61 |
| Teilzeit | 10,26 / 10,84 | 66,77 / 67,21 | 7,66 / 7,22 | 15,31 / 14,73 |
| Minijob | 3,25 / 3,82 | 16,26 / 17,04 | 55,28 / 53,91 | 25,20 / 25,23 |

Q.1 hatte 23,45 % der anfänglichen Minijobs nach einem Jahr in Vollzeit überführt. Der Rückgang auf 3,82 % ist die auffälligste Korrektur. Das SOEP ordnet Minijobs per Selbstauskunft zu. In Q.2 gilt wie in Q.1 die Grenze von 450 € und für Vollzeit eine Schwelle von 130 Monatsstunden. Im ersten Jahr erfordern 1.352 von 138.482 beschäftigten Personenmonaten eine Stundenkorrektur. In drei Fällen ist die gezogene Teilzeit unter 130 Stunden bei dem niedrigen Lohn auch danach unvereinbar mit über 450 €. Die realisierbare Form geht in den nächsten Monat ein.

### Rückkehr in eine der drei Jobformen

Die erste Spalte entspricht der angepassten Jahresquote der jeweiligen Tabellenzeile. Die zweite Spalte ist aus der Monatsmatrix abgeleitet und enthält auch Personen, die zwischenzeitlich wieder ausgeschieden sind.

| Ausgangslage | Am Ende von Monat 12 beschäftigt | Bis Monat 12 mindestens einmal eingestiegen |
|---|---:|---:|
| Selbständig | 9,27 % | 9,93 % |
| Ausbildung | 27,96 % | 29,81 % |
| Arbeitslosigkeit, erste Tabellenkategorie | 22,33 % | 24,17 % |
| Arbeitslos ohne ALG-Bezug | 26,78 % | 28,85 % |
| Nichtpartizipation oder fehlende Erfassung | 15,34 % | 16,91 % |

Für die zweite Spalte berechnen wir, wie viel Wahrscheinlichkeit nach zwölf Übergängen vollständig in den fünf übrigen Zuständen verblieben ist, und ziehen diesen Anteil von eins ab. Die Rückkehrwahrscheinlichkeit hängt am aktuellen Status. Eine eigenständige Wirkung der bisherigen Suchdauer bleibt offen.

### Stunden, Betrieb und Verdienst

| Größe nach einem Jahr | Studie | Q.1 | Q.2 |
|---|---:|---:|---:|
| Wochenstunden nach Minijob → Teilzeit | 16,31 | 18,10 | 18,33 |
| Wochenstunden nach Minijob → Vollzeit | 37,76 | 38,50 | 37,96 |
| Bruttoänderung Minijob → Teil- oder Vollzeit | +385 € | +816 € | +437 € |
| Betriebswechsel bei durchgehend regulärer Beschäftigung | 6,68 % | 11,92 % | 6,39 % |
| Stundenlohnänderung ohne Betriebswechsel | +5,12 % | +2,94 % | +9,13 % |
| Stundenlohnänderung mit Betriebswechsel | +11,06 % | +14,75 % | +9,84 % |

Die +385 € und die Lohnänderungen wurden zur Prüfung zurückgehalten. Für die Stunden sind die Angaben Ausgangswerte für direkte Übergänge. Die Auswertung vergleicht den Status an beiden Jahresenden. Teilzeit liegt etwa zwei Stunden zu hoch. Im Bericht nennen 73 der 168 ehemaligen Minijobber in regulären Stellen einen Verdienst von höchstens 450 €. Die Bruttoregel in Q.2 schließt diese Kombination aus. Die RWI-Lohnwerte beziehen sich zudem auf eine breitere, höher entlohnte Gruppe. Insbesondere der geringe Abstand beim Lohnwachstum zwischen Bleibenden und Wechselnden bleibt erklärungsbedürftig.

## Gegenprobe über zwei Jahre

[Bonin et al., Tabelle 8.10](https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=147) bleibt in Q.2 vollständig aus der Anpassung heraus. Die Stichproben 2012/14 und 2013/14 teilen das Endjahr. Die Zahlen waren aus früheren Entwicklungsfassungen bekannt. Das ist eine Prüfung an einem anderen Zeitabstand mit teilweise überlappender Datenbasis.

| Startlohn und Abstand | Unter 8,50 € | 8,50 bis unter 10 € | Ab 10 € |
|---|---:|---:|---:|
| Unter 8,50 €, ein Jahr | 63,35 / 62,81 | 19,14 / 19,14 | 17,52 / 18,04 |
| Unter 8,50 €, zwei Jahre | **55,01 / 42,14** | 21,42 / 20,76 | **23,57 / 37,10** |
| 8,50 bis unter 10 €, ein Jahr | 15,46 / 14,83 | 42,54 / 42,09 | 42,00 / 43,08 |
| 8,50 bis unter 10 €, zwei Jahre | 9,67 / 17,16 | **37,66 / 20,95** | 52,67 / 61,89 |

**Ergänzende Diagnose nach dem ersten Lauf.** Zweimal dieselbe Lohnmatrix ohne jede Unterbrechung ergibt für die untere Gruppe noch 43,35 % unter 8,50 €. Schon diese Rechnung liegt deutlich unter den beobachteten 55,01 %. Unterschiede in der Häufigkeit von Arbeitslosigkeit allein erklären die Abweichung kaum. Denkbare Ursachen sind dauerhafte Unterschiede der Erwerbschancen, wechselnde Kohorten, Konjunktur und Messfehler. Welche Erklärung zutrifft, lässt sich hieraus nicht entscheiden.

[Burauel et al., Tabelle 5](https://www.econstor.eu/bitstream/10419/215497/1/Burauel_2020_impact%20German%20Wage.pdf#page=18) erlaubt zusätzlich einen Vergleich für die gesamte Startgruppe unter 8,50 €. In der Studie sind nach zwei Jahren 27,4 % ohne Beschäftigung, 37,9 % unter der Schwelle und 34,6 % darüber oder genau darauf. Q.2 ergibt 26,34 %, 31,04 % und 42,62 %. Unterschiedliche Abgrenzungen des Beschäftigungsstatus und Rundung sind zu beachten. Der zu häufige Lohnaufstieg bleibt sichtbar.

**Die Eurobeträge sind empfindlich.** Bei gleicher Zahl von Bandwechseln ergibt eine offene obere Klasse von 10,00 bis 14,99 € statt bis 11,99 € nach zwei Jahren 827,71 € statt 782,52 € Monatsbrutto in der unteren Startgruppe, einschließlich null Euro ohne Job. Das sind 45,19 € Abstand bei unverändertem Fehler der Lohnklassen. Eine passende Klassentabelle allein reicht für die Eurorechnung nicht aus.

## Lässt sich die Regel auf 2022 übertragen?

[Bossler, Chittka und Schank, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39) liefert drei Vergleiche vor dem Julischritt 2022, von Januar bis April, Februar bis Mai und März bis Juni. Wir mitteln die drei gewichteten Regressionskoeffizienten je Merkmal. Die synthetische Gegenprobe verwendet den Q.1-Startbestand für Juli mit festem Sockel 10,45 €, 450 € Grenze und übertragenen Bändern bei 12 und 13 €. Sie vergleicht einmalig drei Monate ohne Reform. Sie rekonstruiert weder den damaligen Bestand noch die Gewichte oder die Regression. Spätere 2022er Ergebnisse gehen nicht in die Kalibrierung ein.

| Abstand der Gruppe 10,45–11,99 € zu 12,00–12,99 € | Studie | Q.1 | Q.2 |
|---|---:|---:|---:|
| Verbleib im selben Betrieb, Prozentpunkte | −2,14 | −1,55 | −0,88 |
| Änderung des Stundenlohns bei Verbleib, 100 × Logdifferenz | +0,76 | −0,02 | +0,18 |

Beim Betriebsverbleib entfernt sich Q.2 vom Vergleichswert, beim Lohn nähert es sich an. Die Verbleibsdifferenz schwankt über die Starts zwischen −2,29 und +0,53 Punkten. Das Ergebnis reicht für eine verlässliche Übertragung auf 2022 nicht aus.

## Konsequenz und Reproduktion

Vor einer neuen Reformrechnung sollten wir prüfen, wie stark dauerhaft niedrige Löhne, statistische Messfehler und vorübergehende Lohnänderungen die Mehrjahresverläufe bestimmen. Falls die Zweijahreswerte dafür zu Kalibrierungszielen werden, brauchen wir eine weitere getrennte Gegenprobe. Derzeit liegt keine wissenschaftliche Freigabe vor.

```sh
python3 -B -m pilot.pruefungen.lohnmodell.basislauf
python3 -B -m unittest pilot.test_basislauf pilot.test_kern
```

[Lokale Ergebnisse aller acht Starts](../../../output/forschung/lohnkern/Basis.json) · Die Ziehungen variieren nur die Zufallsereignisse der gleichen Personen. Ihre Streuung misst keine Stichprobenunsicherheit.
