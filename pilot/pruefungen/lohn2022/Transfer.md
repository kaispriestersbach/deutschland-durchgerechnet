# Trägt das Modell von 2015 auch bei 12 Euro?

**Rücktest vom 22.12.2026 · Deutschland durchgerechnet · F6, ergänzende Auswertung**

**Für den Oktober 2022 unterschätzt das Modell den Zuwachs beim Monatsbrutto um gut die Hälfte.** In fortbestehenden Jobs ergibt die unveränderte Gruppenregel B umgerechnet rund **+2,1 %** gegenüber **+4,6 %** im Studienvergleich. Sie überschätzt den Stundenlohnanstieg und zieht für die kürzere Arbeitszeit noch deutlich mehr ab. Bei Minijobs ist die Abweichung besonders groß.

Die Zahlen beschreiben den zusätzlichen Unterschied zwischen zwei Lohngruppen nach Abzug des vorherigen Wachstumsabstands. Sie messen weder die gesamte Lohnerhöhung seit Juli noch die Veränderung des Einkommens aller Betroffenen. Für Prognosen würde ich die unveränderte Regel B auf Grundlage dieser Prüfung verwerfen. Als Vergleichsrechnung bleibt sie erhalten.

## 1 · Wie groß ist der Fehler?

Die [Arbeitsfassung von Bossler, Chittka und Schank, Tabelle B1, PDF-Seite 39](https://docs.iza.org/dp17575.pdf#page=39) liefert die auf vier Nachkommastellen ausgewiesenen Koeffizienten. Wir vergleichen die Veränderung von Juli bis Oktober 2022 bei Jobs mit 10,45 bis 11,99 € pro Stunde mit jener bei 12,00 bis 12,99 €. Davon ziehen wir den entsprechenden Abstand von Juni bis September ab. Die Studie ordnet die Jobs jeweils im Startmonat neu zu. Für die ersten drei Zeilen müssen sie im selben Betrieb beobachtet werden. Der öffentliche Sektor ist ausgeschlossen.

| Oktober 2022 | Studie | Modell mit Bonin | Modell mit Burauel | Fehler mit Bonin |
|---|---:|---:|---:|---:|
| Stundenlohn | +5,65 | +8,71 | +8,71 | +3,06 |
| Arbeitszeit | −1,11 | −6,67 | −6,68 | −5,56 |
| **Monatsbrutto** | **+4,54** | **+2,03** | **+2,03** | **−2,51** |
| Verbleib im Betrieb, Prozentpunkte | −1,33 | 0,00 | 0,00 | +1,33 |

Die ersten drei Zeilen sind Logpunkte, also 100 mal die Änderung des natürlichen Logarithmus. Die Umrechnung in Prozent lautet 100 × (exp(Wert / 100) − 1). Beispiel für das Monatsbrutto der Studie ist 100 × (0,0489 − 0,0035) = 4,54. Der Fehler ist Modell minus Studie. Alle Berechnungen verwenden die Werte vor der Rundung. Das Modell bildet rund **45 % des geschätzten Monatszuwachses** ab.

Die [Endfassung im German Economic Review, Abb. 2 und 3](https://doi.org/10.1515/ger-2025-0062) nennt gerundet +5,7, −1,1 und +4,5 mit Standardfehlern von 0,2, 0,5 und 0,5 Logpunkten. Für das Monatsbrutto ergibt das näherungsweise 3,52 bis 5,48 bei 95 % unter Normalapproximation. Der Modellwert liegt deutlich darunter. Dieses Intervall umfasst nur die Schätzunsicherheit der Studie. Die Unsicherheit der übernommenen Parameter und Unterschiede in der Messung kommen hinzu. Es gibt keinen gemeinsamen Signifikanztest. Beide Veröffentlichungen betreffen dieselbe Untersuchung.

**Verbleib** misst die Anwesenheit im Ausgangsbetrieb. Die Gruppenregel ändert ihn per Konstruktion nicht. Der veröffentlichte Abstand schwankt in den Folgemonaten und wird von den Autoren als wenig robust eingeordnet. Daraus lässt sich weder die Beschäftigung nach einem Wechsel noch ein fehlender Beschäftigungseffekt ableiten.

## 2 · Wo die Übertragung scheitert

Die [2015er Kalibrierung](../lohn2015/ruecktest/simulation/Bevoelkerung.md) verwendet die Lohnreaktionen von [Burauel et al., Tabelle 8](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) und die vertraglichen Stunden aus [Bonin et al., Tabellen 4.10 und 8.14](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2). Für die Form zählt der Ausgangsjob. Die vier Werte bleiben unverändert.

| Ausgangsform | Stundenlohn | Stunden | Summe für Monatsbrutto |
|---|---:|---:|---:|
| Regulär | +4,57 | −2,54 | +2,03 |
| Minijob | +15,51 | −13,47 | +2,04 |

**Die Zusammensetzung kann den Fehler beim Monatsbrutto nicht erklären.** Für einen Minijobanteil p zwischen 0 und 1 unter den fortbestehenden betroffenen Jobs gilt im Modell 2,03 + 0,01 × p. Selbst mit ausschließlich Minijobs bleibt die Obergrenze 2,04. Auch der schwächste modellierte Stundenrückgang von 2,54 Punkten übersteigt den Betrag des Studienwertes von 1,11.

Die [Endfassung, Abb. 6 und 7](https://www.degruyterbrill.com/document/doi/10.1515/ger-2025-0062/html?recommended=sidebar) berichtet für beide Formen etwa 5 bis 6 % mehr Stundenlohn. Beim Monatslohn sind es etwa 4 bis 5 % für reguläre Jobs und 3 bis 4 % für Minijobs. Die Arbeitszeit in Minijobs fällt um rund 2 %, im Modell um **12,6 %**. Die Differenz ist damit auch innerhalb der Beschäftigungsformen sichtbar.

Drei Unterschiede schränken die Übertragung ein. Die 2015er Schätzungen beruhen auf einem längeren Vergleich von 2014 bis 2016, hier wird die volle Reaktion bereits im Oktober angesetzt. Die Stundenbegriffe und die Auswahl der Beschäftigten unterscheiden sich. Zudem stieg die [Minijobgrenze im Oktober von 450 auf 520 €](https://www.bmas.de/DE/Service/Gesetze-und-Gesetzesvorhaben/mindestlohnerhoehungsgesetz.html). Bei 10,45 € bzw. 12 € pro Stunde entsprach das rechnerisch 43,06 bzw. 43,33 Monatsstunden. Um in diesem einfachen Beispiel unter der Grenze zu bleiben, war keine Stundenkürzung erforderlich. Welchen Anteil jede Erklärung am Fehler hat, bleibt offen.

## 3 · Wie stabil ist der Befund?

Die November- und Dezemberzeilen verwenden die Dreimonatsfenster ab August bzw. September und dieselbe Referenz Juni bis September. Die Modellregel liefert bei gleicher Zusammensetzung eine konstante Reaktion. Wir vergleichen sie mit allen drei Fenstern. Die späteren Zeilen sind keine neuen, unabhängig simulierten Kohorten.

| Endmonat der Studie | Stundenlohn | Zeit | Monatsbrutto | Fehler B beim Monatsbrutto | Verbleib in Prozentpunkten |
|---|---:|---:|---:|---:|---:|
| Oktober | +5,65 | −1,11 | +4,54 | −2,51 | −1,33 |
| November | +5,21 | −1,08 | +4,13 | −2,10 | +0,36 |
| Dezember | +5,49 | −0,81 | +4,68 | −2,65 | −0,87 |

**Mittlerer absoluter Fehler über diese drei überlappenden Fenster**, in Logpunkten, mit den Übergängen nach Bonin. Die Rechenregeln sind getrennte Vergleichsläufe. Keiner wurde zur Anpassung von B verwendet.

| Regel | Stundenlohn | Zeit | Monatsbrutto |
|---|---:|---:|---:|
| B unverändert | 3,26 | 5,67 | 2,42 |
| Keine Reaktion | 5,45 | 1,00 | 4,45 |
| Nur der Lohnteil von B | 3,26 | 1,00 | 4,26 |
| Auf 12 € anheben, Zeit konstant, lineare Abbildung der Lohnbänder | 1,99 | 1,00 | 0,99 |
| Auf 12 € anheben, Zeit konstant, proportionale Abbildung | 3,69 | 1,00 | 4,69 |

Der mechanische Vergleich hebt jeden im Oktober unter 12 € liegenden Job an, auch bei zwischenzeitlichem Abstieg aus der Vergleichsgruppe. Sein Ergebnis hängt stark von der vorherigen Lohnlücke ab. Der Abstand von B zum beobachteten Monatsbrutto bleibt bei beiden Abbildungen derselbe. Eine allgemeine Überlegenheit der mechanischen Rechnung wäre verfrüht.

**Zusätzliche Kontrolle nach Sichtung der Endfassung.** Für September nennt die Studie 11,17 € im betroffenen Band. Im Teil des Kunstpanels, der im September in diesem Band liegt, ergeben sich rund 11,51 € bei linearer und 10,74 € bei proportionaler Übertragung. Die Werte weichen in entgegengesetzte Richtungen ab. Die Ausgangsgruppen sind verschieden. Wir haben die Löhne nicht auf den Septemberwert nachjustiert. In der linearen Variante liegen im Oktober trotz B noch rund 15 % der fortbestehenden betroffenen Modelljobs unter 12 €, bei proportionaler Abbildung rund 43 %. B ist daher auch keine Regel zur Durchsetzung der Lohnuntergrenze.

## 4 · Gegenprobe mit den Destatis-Monatsverdiensten

Die [Verdiensterhebung von Destatis](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Mindestloehne/Tabellen/mindestlohnbereich.html) berichtet wechselnde Gruppen von Jobs am jeweiligen Mindestlohn. Hier setzen wir den neuen gesetzlichen Satz als bekannt voraus. Wir multiplizieren das Julibrutto mit 12 / 10,45 und prüfen ausschließlich, ob der zusätzliche Stundenfaktor aus B hilft. Dies ist ein getrennter Test der Stundenkomponente. Die vollständige Regel B verwendet ihren eigenen Lohnfaktor.

| Monatsbrutto je Job | Juli | Oktober beobachtet | Zeit konstant | Mit Stundenregel B |
|---|---:|---:|---:|---:|
| Vollzeit | 1.669 € | 1.927 € | 1.916,56 € | 1.868,49 € |
| Teilzeit | 968 € | 1.106 € | 1.111,58 € | 1.083,70 € |
| Minijob | 340 € | 370 € | 390,43 € | 341,23 € |
| Mittlerer absoluter Fehler | | | **12,15 €** | **36,53 €** |

Bei allen drei Formen liegt die unveränderte Arbeitszeit näher am beobachteten Monatsbrutto. Für Minijobs ergeben sich mit B 6,55 Wochenstunden, beobachtet wurden 7,1 nach zuvor 7,5. Die schmalen Messbänder, die Zusammensetzung und Rundungen begrenzen den Vergleich. Die Verdiensterhebung liegt auch der Studie zugrunde. Das ist keine unabhängige zweite Datenquelle.

## 5 · Was bleibt für Oktober 2023 offen?

Die zusätzliche Simulation verfolgt alle 720 im Juli 2022 unter 12 € eingeordneten Kunstpersonen über 15 Monate. Auch Betriebswechsler und Personen ohne Verdienst bleiben im Nenner. Nebenjobs gehen in das Brutto ein und bleiben unter B unverändert. Die Differenz gegenüber demselben Pfad ohne Oktobereingriff stammt aus dem Hauptjob.

| Lineare Übertragung | Bonin | Burauel |
|---|---:|---:|
| Veränderung des Monatsbruttos je Ausgangsperson | +30,52 € | +24,51 € |
| Veränderung der Monatsstunden je Ausgangsperson | −5,96 | −5,06 |
| Ohne Job im Zielmonat in beiden Pfaden | 4,19 % | 20,10 % |

Die letzte Zeile beschreibt das jeweilige Hintergrundmodell. B fügt keine Austritte hinzu. Bei proportionaler Übertragung sind es +30,38 € bzw. +24,49 €. **Diese Beträge sind unbestätigte Szenarien.** Für den [eigentlichen F6-Test](../../f6/README.md) fehlt die vor beiden Ankündigungen festgelegte Gruppe mit Betriebswechseln und allen Jobs. Auch die [Untersuchung bis April 2023](https://doi.org/10.1515/ger-2025-0099) vergleicht ein anderes Fenster mit beiden Reformstufen und verknüpft Beschäftigte nur innerhalb desselben Betriebs. Der isolierte Beitrag im Oktober 2023 bleibt offen.

## 6 · Prüfaufbau und Reproduktion

- Die [Prüffestlegung](transferplan.json) bindet die fünf Modell- und Parameterdateien per SHA-256. Die Vergleichswerte aus [F6](../../f6/pruefwerte.json) und [Destatis](tabellen.json) waren im Projekt schon bekannt. Es handelt sich um einen rückblickenden Test ohne Vorregistrierung. Die Software speichert zuerst die Simulation und liest anschließend die Prüfwerte. Die 2015 bereits verworfene Jobregel A wurde nicht neu geschätzt.
- Wir übernehmen die synthetischen 720 Betroffenen und 864 Vergleichspersonen aus dem direkten Startversuch, je 24 Regionen und 16 Zufallsstarts von 2015 bis 2030. Die Juli-Lohnbänder ersetzen die alten absoluten Grenzen. Im Hauptlauf bilden wir 3 bis unter 8,50 € linear auf 10,45 bis unter 12 € und 8,50 bis unter 10 € auf 12 bis unter 13 € ab. Oberhalb davon steigt der Satz ab 13 € mit der Steigung 12 / 8,50. Die Alternative multipliziert mit 12 / 8,50 und setzt mindestens 10,45 € an. Dann liegen noch 445 Vergleichspersonen unter 13 €. Regelmäßige Minijobstunden beim Start werden auf ganze Stunden bis 450 € begrenzt. Eine individuelle Sozialversicherungsprüfung erfolgt nicht.
- Die beiden 2012–2014 geschätzten Übergangsmodelle, Formwechsel, Tarifvereinbarungen und Zufallsfolgen bleiben im ursprünglichen Modellraum. Die letzten 15 Modellmonate bilden August 2022 bis Oktober 2023 ab. Der Julischritt ist im Ausgangsniveau enthalten. Ankündigungseffekte, Inflation und die geänderten Minijobanreize sind nicht separat modelliert.
- Für jede Gruppe vergleichen wir im selben Betrieb die Entwicklung mit und ohne Oktober bei gleichem Zufallspfad. Wir unterstellen, dass der unbehandelte Wachstumsabstand gegenüber dem Vorfenster stabil bliebe. Dadurch entfällt er im Modellkontrast. Das ersetzt keine Schätzung des Vortrends der Studie. Umgruppierungen zwischen Juni und Juli sowie deren Gewichte werden nicht rekonstruiert. Die 16 Starts gehen gleichgewichtet ein. Unterschiede zwischen ihnen messen nur Simulationsschwankungen.
- Nächste fachliche Priorität ist eine Regel, die die vorab erkennbare Lohnlücke und die veränderte Minijobgrenze berücksichtigt. Eine spätere Entwicklung mit 2022er Ergebnissen braucht einen anderen Prüfzeitraum.

[Programm](transfer.py) · [Tests](../../test_transfer2022.py) · [Bisherige Tabellenprüfung](README.md) · [Modell 2015](../lohn2015/ruecktest/simulation/README.md)

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen.

```sh
python3 -B -m pilot.pruefungen.lohn2022.transfer
python3 -B -m unittest pilot.test_transfer2022
```

Die einzelnen Läufe stehen in `output/forschung/transfer2022/Modell.json`, die Abweichungen je Ziel und die Destatis-Rechnung in `Vergleich.json` im selben Ordner.
