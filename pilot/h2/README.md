# H2 · Trifft eine vorab datierte Lohnprognose?

[Auftrag #47](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/47) · [P10](../../forschung/p10/README.md) · [F5](../f5/README.md) · [Prüfstand](pruefen.py) · [Archiv](archiv.py) · [Auswertung](auswertung.py) · [Tests](../test_h2.py)

**Echtstand H2.1 vom 20.12.2026.** Alle neun Zielzellen sind offen. Die ursprüngliche Fassung vom November 2028 liegt noch nicht vor. Es gibt keine abgegebene Vorhersage, keine externe Zeitbestätigung, keine Messwerte für 2029 und keine belastbare Bewertung. Auch die vier empirischen Prüfgrenzen stehen aus. Die Software enthält deshalb ausschließlich eine Leervorlage und eine getrennte technische Rechenprobe. Sie richtet keine Termine ein und versendet nichts.

## Gegenstand und Vergleich

Der Plan verwendet den deutschen Nominallohnindex für Vollzeit, Teilzeit und geringfügige Beschäftigung in Q1, Q2 und Q3 2029. Die [GENESIS-Übersicht](https://genesis.destatis.de/datenbank/online/statistic/62361/details) führt [Tabelle 62361-0013](https://genesis.destatis.de/datenbank/online/statistic/62361/table/62361-0013) für diese Gliederung nach Quartal und Beschäftigungsumfang. Ziel sind Indexstände, keine prozentualen Veränderungen. Die Prüfung betrifft die Vorhersagemethode. Sie erlaubt keine Aussage zur Ursache einer Lohnänderung, zum Einkommen der ursprünglichen Personen oder zur Wirkung eines Parteiprogramms.

P10 legt die Indexbasis 2025 = 100 fest. Vor Einsatz muss Z die tatsächlich vorliegende Basis, Quellfassung, Definitionen und vollständige Verfügbarkeit prüfen. Laut [Destatis zur Methodenänderung](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Realloehne-Nominalloehne/Methoden/veraenderung-nominallohnindex.html) änderte sich Anfang 2022 die Erhebung. Die Verknüpfung der Reihen kann einmalige Einflüsse unvollständig abbilden. Das [Methodenpapier](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Realloehne-Nominalloehne/Methoden/Erlaeuterungen/methodenpapier-nominal-reallohnindex.html) trennt monatliche Schnellindizes und Quartalsindizes. Die frühere Verknüpfung muss für den verwendeten Stand fachlich bewertet werden. Ungeklärte Brüche, andere Basis oder fehlende Quartale sperren die Abgabe nach diesem Plan. Keine automatische Umbasierung oder Ergänzung.

## Zwei lokale Arbeitswege

Im Projektstamm mit Python ab 3.9 und Zeitzonendaten für Berlin. Jeder Schreibbefehl zur Anlage benötigt einen neuen Zielordner außerhalb des Projekts. Die übergeordneten Verzeichnisse müssen vorhanden sein.

```sh
python3 -B pilot/h2/pruefen.py
python3 -B pilot/h2/pruefen.py --json
python3 -B pilot/h2/pruefen.py --vorlage /tmp/h2-leer
python3 -B pilot/h2/pruefen.py --vergleich /tmp/h2-leer
```

**Echtstand und leere Arbeitsunterlagen.** Die JSON-Ausgabe enthält die unveränderte F5-Vorlage, die vier P10-Regeln, offene Aufgaben und die Codeprüfsummen. Das leere Archiv enthält die vorgesehenen Felder für die ursprüngliche Statistik, 189 Eingabewerte, zwei Modelle, je neun Zielwerte pro Beobachtungsstand sowie ein Ursachen- und Korrekturprotokoll. Die Prüfsummen einer leeren Datei beziehen sich nur auf die Vorlage. Die Originalvorlage unverändert aufbewahren. Für eine spätere fachliche Bearbeitung eine geschützte Kopie verwenden. Ausgefüllte Kopien, Datenimporte, tatsächliche Abgaben und Freigaben werden von dieser Version nicht akzeptiert.

```sh
python3 -B pilot/h2/pruefen.py --probe /tmp/h2-kunst --bis abgabe
python3 -B pilot/h2/pruefen.py --weiter /tmp/h2-kunst
python3 -B pilot/h2/pruefen.py --weiter /tmp/h2-kunst
python3 -B pilot/h2/pruefen.py --weiter /tmp/h2-kunst
python3 -B pilot/h2/pruefen.py --vergleich /tmp/h2-kunst
python3 -B -m unittest discover -s pilot -p 'test_h2.py'
```

**Künstliche Probe.** `--probe` ohne `--bis` legt sofort alle 19 Dateien an. Die fünf Stufen heißen `eingang`, `abgabe`, `erstwerte`, `erstpruefung` und `revision`. Jeder Aufruf von `--weiter` kontrolliert zuerst alle bisherigen Dateien und ergänzt genau eine Stufe ohne Überschreibung. Sämtliche Daten und Uhrzeiten in dieser Probe sind frei konstruiert. Die Datumsangaben dienen allein dem Test der P10-Zeitfenster. Eine Prüfperson kann den Ablauf heute vollständig nachstellen.

Jede Stufe hat eine eigene Bestandsdatei mit SHA-256 der zugehörigen Dateibytes und der vorangehenden Bestandsdatei. Die Ausgabe `letzte_sha256` nach jedem Schritt getrennt aufbewahren. Beim späteren Vergleich `--erwartet` mit der separat festgehaltenen Kennung ergänzen. Das erkennt auch den Rückfall auf eine frühere vollständige Stufe. Ohne diese Angabe wird nur die längste vorhandene Stufe gegen eine Neuberechnung geprüft. Änderungen, fehlende oder zusätzliche Dateien und symbolische Verweise auf Dateien stoppen die Prüfung. Prüfsummen belegen keine Identität, Erstverfügbarkeit oder unabhängige Hinterlegungszeit.

## Späteres Verfahren für die reale Prüfung

Die Termine folgen [P10](../../forschung/p10/matrix.json) und [F5](../f5/h2.py) in Europe/Berlin. Die Rollen stammen aus [P01](../../forschung/p01/README.md) und sind noch zu besetzen. Für einen Echtlauf braucht es eine neue geprüfte Softwarefassung mit autorisierter Übernahme. Keine Umbenennung künstlicher Archive.

| Zeitpunkt | Zuständigkeit und getrennt zu sichernde Nachweise |
|---|---|
| Vor Abgabe | L und U legen die relevanten Fehlergrenzen, ausreichende Prüfperioden, Ausnahmen und Mindestvorteile je Gruppe vor Einsicht in Zielwerte fest. Z bestätigt die Rechte. T sichert Codeversion, Umgebung, exakte Modellregeln und Quelldefinition. |
| 30.11.2028, Tagesende | Z archiviert je Gruppe Q1–Q3 aus 2008–2028 in der bis dahin verfügbaren Fassung. Unveränderten Originalexport mit Metadaten, Abruf und Bereitstellungszeit, Tabelle, Filtern und Prüfsumme getrennt von der normalisierten Reihe ablegen. Die 189 Werte und den Methodenwechsel gegenprüfen. |
| 01.–15.12.2028 | T berechnet Referenz und Trendmodell aus demselben Stand. Je Modell neun Punkte mit unteren und oberen Grenzen getrennt speichern. L hinterlegt alle Fassungen einschließlich Prüfregeln spätestens am 15.12. zum Tagesende extern datierbar. U kontrolliert den unabhängigen Zeitbeleg und die Übereinstimmung der Prüfsummen. Ohne rechtzeitigen Nachweis nur rückblickende Analyse. |
| Nach jedem der drei Zielquartale 2029 | Z sichert je Zielzelle den zuerst veröffentlichten Quartalsstand mit Originaldatei, Tabellenkennung, Zeitpunkt und Ausgabeversion. Bei versetzter Veröffentlichung die früheste belegte Fassung pro Gruppe getrennt sichern. Eine spätere Datenbankabfrage beweist den Erststand nicht. |
| 31.03.2030 | U vergleicht beide unveränderten Modelle ausschließlich mit den Erstwerten. Vorzeichen, verstreute Fehler und offene Felder dokumentieren. Eine fehlende Zelle lässt die Wertung ihrer gesamten Gruppe offen. Keine Mischung der Fassungen oder Ersetzung durch Q4. |
| 30.09.2030 | Z archiviert den dann verfügbaren Stand separat. U wiederholt die Auswertung mit denselben Prognosen. Erstbericht, Revisionsbericht und Differenzen behalten jeweils eine eigene Kennung. |

Die technische Vollprobe verwendet die strengen Zeit- und Fassungstests von F5. Die Funktion `je_gruppe` zeigt ergänzend, wie eine unvollständige Beobachtungsgruppe gekennzeichnet wird. Eine fehlende ganze Stufe oder eine beschädigte Archivdatei lässt keinen bestätigten Archivvergleich zu.

## Fehlerrechnung je Beschäftigungsgruppe

Für jedes Quartal hält die einfache Referenz den 2028er Wert fest. Die Trendvariante addiert nochmals den Anstieg desselben Quartals von 2027 auf 2028. Für jedes Modell separat ergeben 2010 bis 2028 genau 19 historische Ein-Schritt-Fehler je Gruppe und Quartal. Der 18. kleinste absolute Fehler ist der Radius des nominellen 90-%-Intervalls. Die untere Grenze fällt höchstens bis null. Alle historischen Werte entstammen derselben Eingangsfassung. Revisionen und zeitliche Abhängigkeit begrenzen die Aussagekraft dieser Konstruktion.

| P10-Kriterium | Rechnung über die drei Quartale | Einheit |
|---|---|---|
| MAE | Mittel der absoluten Differenzen zwischen Prognose und Beobachtung. Zusätzlich MAE der Referenz minus MAE des Trends. | Indexpunkte |
| BIAS | Mittel der Prognose minus Beobachtung. Für den Grenztest den Betrag verwenden, das Vorzeichen im Bericht erhalten. | Indexpunkte |
| DECKUNG | Anteil der Beobachtungen innerhalb der Grenzen einschließlich der Randwerte. Absoluten Abstand zur Sollabdeckung 0,9 prüfen. | Anteil |
| BREITE | Mittlere Breite und mittleren Winkler-Score zeigen. Der Score addiert zur Breite das 20-Fache des Abstands außerhalb. Referenzscore minus Trendscore misst den Vorteil. | Indexpunkte |

Keine Mittelung über Gruppen. Bei drei Quartalen sind nur 0, 1/3, 2/3 oder 1 als Trefferanteil möglich. Eine belastbare Kalibrierung erfordert weitere unbenutzte Prüfperioden und die Prüfung zeitlicher Abhängigkeit. Die **echten Grenzen und Mindestvorteile sind unbestimmt**. Sie können in der aktuellen Version kein positives Urteil erzeugen.

### Handkontrolle ausschließlich für die Kunstprobe

Die drei künstlichen Reihen steigen in jeder Quartalsfolge um jährlich einen Punkt. Das ergibt bei der Fortschreibung einen Radius von eins und beim Trend einen Radius von null. In der künstlichen Teilzeitreihe hat das Trendmodell die Fehler 0, −3 und +3. Der MAE beträgt 2, der Bias 0, die Abdeckung 1/3 und der Winkler-Score im Mittel 40. Ein ausgeglichener Bias verdeckt hier zwei große Fehler.

Die Testgrenzen sind im ersten Archivschritt festgelegt. Sie betragen 1 für den MAE, 0,5 für den Betrag des Bias, 0,15 für den absoluten Deckungsabstand und 5 für den Score. MAE und Score verlangen außerdem 0,5 Punkte Vorteil. Für Bias und Deckung wird kein Mindestvorteil verlangt. Diese willkürlichen Prüfwerte erzeugen absichtlich erfüllte und verfehlte Rechenkriterien. Sie bleiben vom realen Prüfplan getrennt.

## Revision, Schock und Nacharbeit

Eine Revision ist messbar. Bei unveränderter Prognose ist die Änderung des Fehlers genau das Negative der Änderung der Beobachtung. In der Kunstprobe sinkt der zweite Quartalswert jeder Gruppe um einen Punkt, der Prognosefehler steigt um einen. Die Software prüft diese Identität je Modell und Zelle. Auch Intervallgrenzen dürfen sich nicht ändern.

Zeitgleiche Ereignisse sind gesondert zu untersuchen. Beispielsweise könnte ein Tarifabschluss den Lohnindex verändern. Im Ursachenprotokoll Zeitpunkt, Beleg, Kenntnis bei Abgabe, erwartete Richtung und betroffene Gruppen sichern. Erst Datenstand, Filter, Einheiten, Saison und Code prüfen. Anschließend die Entwicklung beider Modelle sowie betroffene und möglichst unbeeinflusste Gruppen vergleichen. Eine statistische Revision, ein äußerer Schock, Messprobleme und unzureichende Modellstruktur können nebeneinander auftreten. Die verbleibende Abweichung ist kein kausaler Nachweis. Ungeklärte Ursachen bleiben offen.

Bei jedem gescheiterten Kriterium bleibt die alte Aussage gesperrt. Die Probe vermerkt konkrete Nacharbeit und den Verweis auf **NEU-1**. T reproduziert den alten Fehler und dokumentiert betroffene Ausgaben, Änderung und neue Version. U prüft die Korrektur unabhängig, L entscheidet neu. Q1–Q3 2031 sind ein **Vorschlag** für eine neue Testperiode nach der Revision. Vor Kenntnis dieser Werte sind die Eignung, Nichtnutzung für Entwicklung oder Kalibrierung, neue Prognose, Referenz, Grenzen und Bewertungstermine unabhängig zu bestätigen und zu hinterlegen. Sonst einen späteren unbenutzten Zeitraum wählen. Die korrigierte Rechnung für 2029 bleibt eine nachträgliche Analyse.
