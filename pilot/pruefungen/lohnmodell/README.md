# Mindestlohn 2015 und 2022 im selben Modell

**Q.4 ist seit dem 23. Dezember 2026 eingefroren.** [Wissenschaftlicher Abschlussbericht](Abschlussbericht.md) · [Prüfsummen und Archivierung](abschluss/README.md)

Die Entwicklung dieser Fassung ist abgeschlossen. Die folgenden Einzelberichte dokumentieren auch frühere, inzwischen ersetzte Regeln. Es gibt keine Freigabe als kausale Wirkungsprognose.

**[Einmalige Stundenanpassung und zeitliche Umsetzung](Stufen.md)** · Q.4 trennt den Kürzungsbedarf vom Zeitverlauf und prüft beide Reformen in 512 Varianten.

**[Wiederholte Stundenkürzungen im selben Betrieb](Wiederholung.md)** · Was die Studien zählen und warum die simulierte Häufigkeit von der Messregel abhängt.

**[Wissenschaftliche Zwischenbilanz und Sensitivitätsanalyse](Zwischenbilanz.md)** · Welche Annahmen das Monatsbrutto nach zwölf Monaten bestimmen und wann die Richtung kippt.

**Deutschland durchgerechnet · Entwicklungsrechnung C.1 vom 22.12.2026**

Die [Mehrjahresrechnung Q.3](Persistenz.md) berücksichtigt die Lohnvorgeschichte und vergleicht den reformfreien Erwerbsverlauf mit Studien über drei und fünf Jahre.

Die [Basisrechnung Q.2](Basis.md) kalibriert den Verlauf ohne Reform und prüft die Lohnentwicklung über zwei Jahre sowie die Übertragbarkeit auf 2022.

Der [Modellkern Q.1](Kern.md) schreibt beide Erwerbsverläufe getrennt fort. Die synthetische Strukturprüfung trennt 2022 auch Mindestlohn und Minijobgrenze.

Die [kausale Bestandsaufnahme zu P.1](Kausalitaet.md) zeigt, welche Ergebnisse die Regeln vorgeben. Im [Regelregister](Regelregister.md) stehen Annahmen und Gegenproben.

Die [Auswertung P.1](Hoehe.md) schätzt die Höhe einzelner Lohnsteigerungen und Kürzungen nach Ausgangslohn und rechnet beide Reformen neu.

Die [Auswertung O.1](Starrheit.md) untersucht sinkende, unveränderte und steigende Nominallöhne im selben Betrieb und prüft beide Reformen.

Die [Auswertung N.1](Trend.md) kalibriert die reguläre Lohnentwicklung 2022 und 2023 anhand öffentlicher Verdienst- und Tarifdaten und vergleicht beide Reformen.

Die [Auswertung M.1](Mobilitaet.md) kalibriert Lohnaufstiege und -abstiege nach Ausgangslohn und vergleicht ein und zwei Jahre.

Die [Auswertung L.1](Wachstum.md) kalibriert die Verteilung individueller Lohnänderungen bei Verbleib und Wechsel und prüft beide Reformen bei unterschiedlicher Streuung.

Die [Auswertung K.1](Lohnwechsel.md) differenziert reguläre Übergänge nach Ausgangslohn und modelliert die Lohnentwicklung beim Betriebswechsel.

Die [Auswertung J.1](Teilzeit.md) trennt reguläre Vollzeit- und Teilzeitwechsel nach Betriebsverbleib und prüft die Arbeitszeit nach dem Wechsel.

Die [Auswertung I.1](Interaktion.md) untersucht Arbeitszeit und Beschäftigungswechsel gemeinsam und zerlegt die Ergebnisse beider Reformen nach Erwerbsverlauf.

Die [Auswertung H.1](Stundenneu.md) schätzt die Arbeitszeitreaktionen auf den Erwerbsverläufen aus G.1 neu und prüft, wie gut beide Reformen abgebildet werden.

Die [Auswertung G.1](Normal.md) trennt Beschäftigungsform und Lohnklasse und nutzt vor der Einführung beobachtete Übergänge zwischen Minijobs, Teilzeit, Vollzeit und weiteren Zuständen.

Die [Auswertung F.1](Wechsel.md) untersucht Wechsel von Minijobs in Teilzeit, Vollzeit und Nichtbeschäftigung und prüft die bisherigen Übergänge ohne Reform.

Die [Auswertung E.1](Arbeitszeit.md) trennt die Arbeitszeitreaktion nach Minijob, Teilzeit und Vollzeit und vergleicht sie mit einer gemeinsamen Regel für reguläre Stellen.

Die [Folgerechnung D.1 zur Geschwindigkeit der Lohnanpassung](Tempo.md) vergleicht C mit zeitabhängigen Regeln und berücksichtigt den Erhebungszeitraum der SOEP-Befragungen.

**Regel C verbessert den Oktober 2022 und den längeren Vergleich zur Einführung 2015. Sie verfehlt das erste Jahr nach der Einführung.** Das Modell erwartet zunächst einen starken Zuwachs beim Monatsbrutto, der später abnimmt. Die Punktschätzungen der 2015er Studie verlaufen in umgekehrter Richtung. Sie sind allerdings unpräzise.

Bei gleichem Gewicht beider Reformen und Einbezug aller fünf Zeitfenster liegt der mittlere absolute Fehler von C bei **2,66 Logpunkten**, bei der bisherigen Regel B bei **2,58**. Ich würde C für die Untersuchung der Minijobgrenze weiterverwenden. Als allgemeine Prognoseregel ist sie noch zu wenig abgesichert.

## 1 · Wie gut trifft das Modell das Monatsbrutto?

| Zeitraum | Studie | B bisher | C gemeinsam | C gelernt aus der jeweils anderen Reform |
|---|---:|---:|---:|---:|
| Einführung 2015, Vergleich 2014–2015 | +1,09 | +2,03 | +6,11 | +9,40 |
| **Einführung 2015, Vergleich 2014–2016** | **+6,58** | **+2,03** | **+4,09** | **+6,29** |
| **Erhöhung auf 12 €, Oktober 2022** | **+4,54** | **+2,03** | **+2,89** | **+2,13** |
| November 2022 | +4,13 | +2,03 | +2,88 | +2,13 |
| Dezember 2022 | +4,68 | +2,03 | +2,88 | +2,12 |

Alle Angaben in Logpunkten, also 100 mal die Änderung des natürlichen Logarithmus im jeweiligen Gruppenvergleich. Die Umrechnung in Prozent lautet 100 × (exp(Wert / 100) − 1). Die Modellwerte sind jeweils Mittel der beiden getrennt gerechneten Übergangsmodelle von Bonin und Burauel. Die fett gedruckten Zeilen sind die beiden vor dem Lauf gewählten Hauptvergleiche. Nur deren Lohn- und Stundenwerte gingen in die gemeinsame Anpassung ein.

**2015.** [Burauel et al., Tabellen 6 und 7](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) vergleichen die Gruppe unter 8,50 € mit der anschließenden Gruppe bis 10 €. Die SOEP-Befragungen bilden wir näherungsweise im Juni ab. Die Studie berücksichtigt frühere Unterschiede im Wachstum und zusätzliche Kontrollvariablen. Die Standardfehler der Monatswerte betragen 2,63 und 3,40 Logpunkte. Der erste Wert ist statistisch nicht klar von null zu trennen. Aus dem Unterschied der beiden Punktschätzungen allein folgt kein gesicherter Zeittrend.

**2022.** [Bossler, Chittka und Schank, Tabelle B1, PDF-Seite 39](https://docs.iza.org/dp17575.pdf#page=39) untersuchen fortbestehende Beschäftigungen im selben Betrieb. Die Gruppe mit 10,45 bis 11,99 € wird mit jener mit 12,00 bis 12,99 € verglichen. Vom jeweiligen Dreimonatswachstumsabstand ziehen wir den Abstand Juni bis September ab. Für Oktober ergeben sich so 100 × (0,0489 − 0,0035) = 4,54. Im Modell bilden wir jetzt auch die Gruppen ab August und September neu und beobachten sie bis November und Dezember. Die drei Fenster überlappen.

**Was der Test leisten kann.** Die Studienwerte waren vor der Entwicklung bekannt. In der letzten Spalte fehlen beim Schätzen die Reaktionswerte der geprüften Reform. Ihre gesetzliche Ausgangslage und der jeweilige Ausgangslohn bleiben bekannt. Das ist eine interne Übertragungsprüfung mit nur zwei Ereignissen. Die Modellkontraste vergleichen identische simulierte Pfade mit und ohne Eingriff und unterstellen stabile unbehandelte Wachstumsabstände. Die Regressionskontrollen werden nicht nachgebaut. 2022 folgt der Monatswert bis auf Rundung direkt aus Stundenlohn und Arbeitszeit. Auch ohne Verwendung des Monatswerts beim Schätzen ist er deshalb keine unabhängige Prüfung.

## 2 · Was sich an der Verhaltensregel ändert

In [Regel B](../lohn2015/ruecktest/simulation/Bevoelkerung.md) wurde ein konstanter Lohn- und Stundenfaktor nach früherer Beschäftigungsform angesetzt. Selbst bei komplett anderer Zusammensetzung konnte das Monatsbrutto im Kurzvergleich nur um 2,03 bis 2,04 Logpunkte wachsen.

**Regel C betrachtet den jeweiligen Hauptjob im Zielmonat.**

1. Wir simulieren zuerst den Verlauf ohne den zusätzlichen Mindestlohnschritt. Bei keinem Job oder einem Stundenlohn bereits ab der neuen Schwelle entfällt die Reaktion. Auch ein späterer Wechsel in einen niedrig entlohnten Job kann die Reaktion auslösen. Das gilt ebenfalls für die Vergleichsgruppe.
2. Für Löhne darunter rechnen wir mit zwei Möglichkeiten. Mit dem Gewicht q steigt der Stundenlohn auf die Schwelle, sonst bleibt er unverändert. Wir mitteln die beiden Ergebnisse. q fasst die im Modell wirksame Anhebung zusammen. Es misst keine beobachtete Quote rechtstreuer Arbeitgeber.
3. Bei einer Anhebung um g = ln(neuer Mindestlohn / bisheriger Stundenlohn) kürzt das Modell die logarithmierte Arbeitszeit um η × g. Für Minijobs kann zusätzlich die Verdienstgrenze binden. Es gilt die größere der beiden erforderlichen Kürzungen. Sie werden nicht addiert.
4. Eine neue Berechnung pro Monat bezieht sich immer auf den jeweiligen Pfad ohne Eingriff. Es gibt keine sich aufschaukelnde Kürzung. Zwischenzeitliche Lohn-, Form- und Betriebswechsel verändern die Lücke. Die Grundvariante lässt die Reaktion sofort wirken. Verzögerungen prüfen wir separat.
5. Die beiden Übergangsmodelle für Beschäftigung bleiben erhalten. Es gibt keine zusätzlich angenommenen Kündigungen, keine direkte Änderung von Nebenjobs und keine Rückwirkung auf die späteren Übergangsraten. Bei den Minijobs ist das Halten des Status eine Modellannahme. Ein Wechsel in reguläre Beschäftigung als Reaktion auf die Reform bleibt unmodelliert.

**Beispiel mit 43 Stunden im Monat.** Bei 10,45 € ergeben sich 449,35 €, bei 12 € und gleicher Arbeitszeit 516 €. Die [Erhöhung der Minijobgrenze auf 520 €](https://www.bmas.de/DE/Service/Gesetze-und-Gesetzesvorhaben/mindestlohnerhoehungsgesetz.html) lässt hier die gesamten 43 Stunden zu. Bei unveränderten 450 € wären es höchstens 37,5 Stunden. Der allgemeine Stundenfaktor wirkt auch bei 520 € weiter.

Für die zusätzliche Kürzung im Minijob verwenden wir max(0, g + ln(min(Monatsbrutto, 450 €) / neue Grenze)). Der vorherige Deckel im Zähler verhindert, dass zufällige Monatsüberschreitungen rückwirkend der Reform zugerechnet werden. Es ist eine Näherung für regelmäßige Verdienste. Eine individuelle Sozialversicherungsprüfung findet nicht statt.

## 3 · Wie wurden die Parameter bestimmt?

| Verwendete Reformwerte | Gewicht q der Anhebung | Anteil η der Lohnlücke für die Stundenkürzung |
|---|---:|---:|
| Beide Reformen | 72,15 % | 32,7 % |
| Nur Einführung 2015 | 64,11 % | 44,2 % |
| Nur Oktober 2022 | 95,54 % | 19,6 % |

Ein η von 32,7 % bedeutet beispielsweise bei zehn Logpunkten zusätzlichem Lohn 3,27 Logpunkte weniger Stunden, sofern die Minijobgrenze keine stärkere Kürzung auslöst. Die Unterschiede zwischen den drei Schätzungen zeigen, wie stark die Parameter vom verwendeten Ereignis abhängen.

Für 2015 verwenden wir +6,47 Logpunkte Stundenlohn aus [Burauel et al., Tabelle 6, Spalte 6](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) und die vertragliche Zeit von −2,54 bzw. −13,47 aus [Bonin et al., Tabellen 4.10 und 8.14](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2). Die Zeitschätzungen beziehen sich auf reguläre Beschäftigung bzw. Minijobs und haben Standardfehler von 1,95 und 8,17. Sie sind anders spezifiziert als die Lohnschätzung. Für Oktober 2022 verwenden wir +5,65 und −1,11 aus dem Tabellenvergleich der Studie.

Wir minimieren zuerst die quadratischen Abweichungen beim Stundenlohn mit q zwischen 0 und 1. Bei festem q suchen wir anschließend η von 0 bis 1 in Schritten von 0,001 mit dem geringsten quadratischen Stundenfehler. Beide Reformen und beide Übergangsmodelle zählen gleich. Innerhalb der 2015er Stundenrechnung gewichten wir die zwei Gruppen nach dem Kehrwert der quadrierten Standardfehler. Der Minijobwert hat dadurch nur rund 5,4 % Gewicht. Diese relative Gewichtung ist eine Annahme. Gemeinsame Schätzunsicherheiten sind unbekannt.

Die [synthetische Ausgangsgruppe](../lohn2015/ruecktest/simulation/Bevoelkerung.md) umfasst 1.584 Personen aus 24 Kunstregionen. Acht Starts von 3001 bis 3008 dienen der Schätzung. 16 weitere Starts von 2015 bis 2030 dienen der Prüfung. Die beiden Jahreszahlenreihen sind Kennungen für die Zufallsfolgen. Die späteren Starts liefern neue simulierte Übergänge, keine neuen historischen Beobachtungen.

## 4 · Warum der Zeitpunkt und das Ausgangsniveau wichtig sind

| Vergleich | Stundenlohn Studie | Stundenlohn C | Stunden C | Monatsbrutto C |
|---|---:|---:|---:|---:|
| Juni 2015 | +3,96 | +11,41 | −5,30 | +6,11 |
| Juni 2016 | +6,47 | +7,63 | −3,54 | +4,09 |
| Oktober 2022 | +5,65 | +4,29 | −1,40 | +2,89 |

**Einführung.** Im ersten Jahr liegt der Lohnanstieg im Modell rund 7,45 Punkte zu hoch. Später schrumpft die Lücke im Modell bereits durch normale Wechsel und Lohnentwicklung. Ein fester Anteil der verbleibenden Lücke erzeugt daher einen fallenden Effekt. Um nur die drei Stundenlohnwerte rechnerisch zu treffen, müsste das Anhebungsgewicht in den drei Zeilen ungefähr 25 %, 61 % und 95 % betragen. Das sind nachträgliche Diagnosen, keine übernommenen Parameter.

Für die Arbeitszeit der Minijobs im ersten Jahr unterscheiden sich schon die verfügbaren Spezifikationen. Die Einjahresanalyse bei [Bonin et al., Tabelle 4.11](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2#page=110) ergibt −11,10. Die Einjahreszeile im längeren Panel aus Tabelle 8.14 und [Burauel et al., Tabelle 11](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0081/html) ergibt −3,05. C liefert rund −8,17. Für 2016 liegen die Minijobs beim Monatsbrutto mit rund +4,00 deutlich unter der separaten Schätzung von +13,14 aus Tabelle 8 der Lohnstudie, deren Standardfehler 9,21 beträgt.

**Zwölf-Euro-Stufe.** Die [Endfassung der 2022er Studie, Text zu Abb. 2](https://doi.org/10.1515/ger-2025-0062) nennt 11,17 € als mittleren Lohn im betroffenen Band im September. Wir nutzen dieses Mittel näherungsweise schon für die Juli-Ausgangsgruppe. Das alte untere Lohngitter von 300 bis unter 850 Cent wird auf 1045 + ⌊155 × ((Lohn − 300) / 550)^2,472⌋ Cent abgebildet. Der Exponent wird ausschließlich auf das Ausgangsmittel eingestellt. Im September reproduzieren beide Simulationsprofile gerundet 11,17 €. Das ist ein Abgleich des Niveaus. Die Verteilung innerhalb des Bands bleibt unbekannt.

| Abbildung des Ausgangslohns | Modelllohn September | Oktoberbrutto B | Oktoberbrutto C |
|---|---:|---:|---:|
| Frühere lineare Zuordnung | 11,51 € | +2,03 | +1,68 |
| Am Septemberwert ausgerichtet | 11,17 € | +2,03 | +2,89 |
| Frühere proportionale Zuordnung | 10,74 € | +2,03 | +4,44 |

Mit der früheren linearen Zuordnung läge C weiter vom Studienwert +4,54 entfernt als B. Die Verbesserung setzt also auch eine passende Ausgangsverteilung voraus. Die proportionale Variante trifft das Monatsbrutto fast genau, verfehlt aber das vorher gemessene Lohnniveau.

**Minijobgrenze.** Bei unveränderten Reaktionen und einer Grenze von 450 € statt 520 € sinkt der modellierte Oktoberkontrast von +2,89 auf +2,14. Für die im Juli geringfügig Beschäftigten ergibt die 520-Euro-Rechnung rund −1,72 Logpunkte Stunden und +3,55 beim Monatsbrutto. Das liegt nahe den rund −2 % und +3 bis +4 % der [Abbildungen 6 und 7](https://www.degruyterbrill.com/document/doi/10.1515/ger-2025-0062/html?recommended=sidebar). Die Differenz von 0,75 Punkten für den gesamten Kontrast ist eine Modellrechnung, keine isoliert beobachtete Wirkung der Grenzanhebung.

## 5 · Gewinnt C auch gegen einfache Alternativen?

Mittlerer absoluter Fehler beim Monatsbrutto in Logpunkten. Zunächst nehmen wir pro Übergangsmodell den Betrag der Abweichung und mitteln anschließend. Die Gesamtwertung hängt davon ab, ob 2022 wegen seiner drei überlappenden Fenster mehr Gewicht erhält.

| Variante | Zwei Hauptvergleiche | Fünf Fenster gleich | Beide Reformen gleich, alle Fenster |
|---|---:|---:|---:|
| Keine Reaktion | 5,56 | 4,20 | 4,14 |
| Nur Anhebung auf Mindestlohn | 2,70 | 4,64 | 5,43 |
| B bisher | 3,53 | 2,55 | 2,58 |
| C gemeinsam | 2,07 | 2,44 | 2,66 |
| C nur aus jeweils anderer Reform | 1,35 | 3,12 | 3,31 |
| C ohne Kürzung zur Einhaltung der Minijobgrenze | 1,55 | 2,55 | 2,79 |
| C mit sechs Monaten Anlauf der allgemeinen Stundenreaktion | 1,48 | 1,88 | 2,19 |

Die Wahl der Prüfzeitpunkte verändert das Urteil. Im Oktober 2022 allein beträgt der Fehler von C 1,65 gegenüber 1,41 bei einer vollen Anhebung mit konstanten Stunden. Bei Übertragung von 2022 auf 2015 trifft C den Wert für 2016 fast, überschätzt aber den frühen Zuwachs um 8,31 Punkte. Umgekehrt ergeben sich aus 2015 für Oktober 2022 nur +2,13 statt +4,54.

**Verzögerte Stundenreaktion.** In dieser vorab vorgesehenen Variante steigt η in sechs gleichen Schritten auf den vollen Wert. Die notwendige Kürzung für Minijobs greift sofort. Der Oktoberwert des Monatsbruttos verbessert sich auf +4,06. Gleichzeitig ergeben sich bei der Zeit nur −0,23 statt −1,11 und beim Lohn +4,29 statt +5,65. Zwei Fehler gleichen sich teilweise aus. Für Juni 2015 ist der Anlauf bereits abgeschlossen. Die große frühe Abweichung bleibt. Wir übernehmen diese Variante deshalb nicht aufgrund des geringeren Monatsfehlers.

**Zusätzliche Diagnose nach dem ersten Lauf.** Steigt stattdessen q über zwölf Monate linear an, sinkt der Juniwert 2015 auf +3,06 und der Oktoberwert 2022 auf +0,24. Ein gemeinsamer verzögerter Lohnanstieg verschlechtert die Abbildung der 12-Euro-Stufe erheblich. Die Modellwahl allein anhand dieser beiden Ereignisse würde das Risiko einer Überanpassung erhöhen.

## 6 · Was bedeuten die Änderungen für das eigentliche Simulationsziel?

Zusätzlicher Bruttomonatsverdienst in Euro pro Kunstperson zwölf Monate nach Inkrafttreten, einschließlich Betriebswechslern und Personen ohne Verdienst. Die jeweils 720 Ausgangspersonen bleiben im Nenner.

| Zielmonat | B mit Bonin | C mit Bonin | B mit Burauel | C mit Burauel |
|---|---:|---:|---:|---:|
| Januar 2016 | +17,92 € | +34,04 € | +12,37 € | +23,80 € |
| Oktober 2023 | +30,15 € | +24,28 € | +24,21 € | +19,67 € |

Für Januar 2016 verwenden wir die bisherige Gruppe vom Oktober 2013. Für Oktober 2023 starten wir wie im [früheren Rücktest](../lohn2022/Transfer.md) im Juli 2022. Die B-Beträge für 2023 sind hier mit der neuen Ausgangsverteilung nochmals gerechnet. Bei der Einführung wirkt B nach dem Gruppenstatus von Juni 2014, C nach der Lücke im Zielmonat. Der Vergleich ändert damit auch, wer die Reaktion erhält. Nebenjobs heben sich in der Differenz beider Pfade auf. Bei einer Logreaktion g und Stundenkürzung h ist der erwartete Bruttozuwachs q × Ausgangsbrutto × (exp(g − h) − 1).

**Diese Eurobeträge bleiben Szenarien.** Für eine Überprüfung von [F1](../../f1/README.md) und [F6](../../f6/README.md) fehlen verknüpfte Monatsverdienste über alle Arbeitgeber, die historischen Vorläufe und eine tragfähige Gegenwelt. Der nächste aussagekräftige Test sollte die frühe Lohnentwicklung nach erstmaliger Einführung und nach einer Anhebung getrennt untersuchen.

## 7 · Reproduktion

[Prüfplan](plan.json) · [Verhaltensregel](regel.py) · [Simulation](pfade.py) · [Schätzung und Auswertung](vergleich.py) · [Fehlervergleich](bilanz.py) · [Tests](../../test_regel_c.py)

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen.

```sh
python3 -B -m pilot.pruefungen.lohnmodell.vergleich
python3 -B -m pilot.pruefungen.lohnmodell.bilanz
python3 -B -m unittest pilot.test_regel_c
```

Die Ausgabe unter `output/forschung/regel-c/` enthält in `Ergebnisse.json` die Parameter, Zellgrößen, Kontraste und alle Jahresziel-Läufe. `Bilanz.json` enthält die Zusammenfassung, die einzelnen Fehler und die zusätzliche Diagnose zum zeitlichen Verlauf. Die Zellgrößen zählen simulierte Beobachtungen über 16 Starts. Die früheren Parameterdateien und Programme bleiben unverändert.
