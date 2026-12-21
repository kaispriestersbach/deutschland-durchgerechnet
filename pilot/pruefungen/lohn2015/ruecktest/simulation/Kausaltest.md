# Wie viel lässt sich aus früheren Lohntrends lernen?

[Blindprobe](Blindprobe.md) · [Rücktestplan F1](../README.md) · [Rechnung](kausaltest.py) · [Tests](../../../../test_kausaltest2015.py)

**Ergebnis der Kunstprobe.** Drei frühere Vergleiche allein reichen hier kaum aus. Eine eingebaute Wirkung von +40 € im Monatsbrutto erkennen wir mit der aus diesen Vergleichen bestimmten Trendgrenze in 11 von 10.000 Durchläufen. Mit einem künstlichen Parallelmarkt, der fast alle Störungen mit dem untersuchten Markt teilt, sind es 9.963. Betrifft eine Krise ausschließlich den Parallelmarkt, meldet dieselbe Regel in 9.579 von 10.000 Fällen fälschlich eine Wirkung. Die zusätzliche Präzision steht und fällt mit der Eignung des Vergleichs.

Die Zahlen gelten für die folgenden gesetzten Bedingungen. Ob es in Deutschland eine geeignete zusätzliche Vergleichsgruppe gibt, ist offen. Die Rechnung verwendet weder reale Marktdaten noch zurückgehaltene Zielwerte. Es gibt keine empirische Freigabe und keine unabhängige Registrierung.

## Welche Informationen vor dem Ziel vorliegen

Die [erste Blindprobe](Blindprobe.md) betrachtet den Unterschied der Verdienständerungen zwischen einer betroffenen und einer knapp darüber entlohnten Vergleichsgruppe. Wir übernehmen die Zielgröße, die acht Branchenblöcke und den Abstand von 27 Monaten zwischen Oktober 2013 und Januar 2016. Diesmal erzeugen wir die Unterschiede auf Branchenebene direkt. Die Ergebnisse sind ein eigener Versuch. Sie lassen sich nicht mit den Personenverläufen der Blindprobe zusammenzählen.

1. Drei voneinander unabhängige frühere Fenster liefern je acht Branchenwerte für den untersuchten Markt und für einen hypothetischen zweiten Markt. Alle Fenster haben dieselbe Länge wie der Zielvergleich. Wir setzen die mittleren Trendunterschiede ohne Reform in Euro auf (+5, −8, +6) und im zweiten Markt auf (+4, −7, +5). Die Länge und die Unabhängigkeit der Fenster sind idealisierte Annahmen. Für F1 sind entsprechend lange, vergleichbare Vorläufe nicht belegt.
2. Ein weiteres Fenster dient als zurückgehaltenes Placebo. Wir rechnen zwei Varianten mit derselben Zufallsziehung. Bei ruhigem Verlauf liegen die Trends bei +3 und +2 €. Beim Bruch fällt nur im untersuchten Markt der Unterschied um 35 €. Weder das Placebo noch der Zielvergleich ändern die Kalibrierung. Wir werten ausnahmslos alle Läufe aus. [Roth (2022)](https://doi.org/10.1257/aeri.20210236) beschreibt die geringe Trennschärfe von Vortrendtests und Verzerrungen durch eine Auswahl nach ihrem Ergebnis.
3. Neun Zielwelten erhalten dieselbe Kalibrierung je Lauf. Die Auswertungsfunktion erhält nur zwei Vektoren mit acht beobachteten Werten und die zuvor bestimmten Grenzen. Erst danach wird die bekannte Wirkung zur Bewertung verwendet. Die beiden Zwillinge müssen exakt gleiche Beobachtungen und Ergebnisse liefern.
4. Je Fenster zieht der Generator acht unabhängige, normalverteilte Branchenstörungen mit Standardabweichung 24 €. Der Parallelmarkt erhält dieselben Störungen und zusätzlich unabhängige normalverteilte Abweichungen mit Standardabweichung 8 €. Das ist ein absichtlich günstiger Vergleich. Durch Subtraktion bleibt nur noch diese zusätzliche Streuung. Sämtliche Branchen tragen gleich viel zum Mittelwert bei.

Für jede Branche lautet der beobachtete Unterschied der Änderungen im untersuchten Markt C = θ + d − s + e. Darin ist θ die Wirkung auf die Betroffenen, d die unterschiedliche Entwicklung ohne Reform, s die Reformwirkung in der Vergleichsgruppe und e die zufällige Branchenstörung. Der zweite Markt liefert P = p + e + u. Bei einer gemeinsamen Krise können d und p identisch sein. Andere zeitgleiche Schocks können die beiden Märkte auch unterschiedlich treffen. Eine direkte Reformwirkung im Parallelmarkt würde dessen Eignung ebenfalls gefährden.

## Sieben Regeln vor dem Lauf festlegen

Die **naive Regel** setzt d und s auf null. Die **weite Regel** erlaubt d von −80 bis +80 € und s von 0 bis +30 € wie in der Blindprobe. Für beide gilt das bisherige zweiseitige t-Intervall mit sieben Freiheitsgraden und 97,5 % nomineller Abdeckung des beobachtbaren Kontrasts. Die [Hülle](Unsicherheit.md) erweitert das Intervall durch Abzug der möglichen Trendunterschiede und Addition der möglichen Übertragung.

Die **relativen Regeln** mit Faktor 1 und 2 prüfen die Annahme, dass der Betrag des unbeobachteten Trendunterschieds im Ziel höchstens das Einfache oder Doppelte des größten absoluten wahren Vorunterschieds erreicht. Das folgt der Idee relativer Grenzen bei [Rambachan und Roth (2023), Abschnitt 2.4.1](https://www.jonathandroth.com/assets/files/HonestParallelTrends_Main.pdf). Wir vergleichen gleich lange, getrennte Fenster und verwenden eine eigene konservative Intervallrechnung. Die spezialisierten Inferenzverfahren aus HonestDiD sind hier nicht implementiert.

Für die **beiden Parallelmarktregeln** berechnen wir dieselben relativen Grenzen für C − P. Wie bei der [Dreifachdifferenz nach Olden und Møen (2022)](https://doi.org/10.1093/ectj/utac010) ist die Abweichung d − p entscheidend. Auch eine kleine Streuung im zweiten Vergleich kann eine unpassende systematische Entwicklung verdecken. Eine **siebte Regel** verwendet Faktor 1 und setzt zusätzlich s = 0. Bei allen anderen relativen Regeln bleibt s zwischen 0 und +30 €. In den Placebos gibt es für alle Regeln definitionsgemäß keine Übertragung.

### Wie die Unsicherheit der Vorwerte eingeht

Für jedes der drei Vorfenster und das jeweils untersuchte vierte Fenster nehmen wir Mittelwert und Standardfehler über acht Branchen. Beim zusätzlichen Vergleich bilden wir die Differenz innerhalb jeder Branche zuerst. Für die vier t-Intervalle verteilen wir die gesamte Irrtumswahrscheinlichkeit von 2,5 % nach [Bonferroni](https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm) gleichmäßig. Damit ist der [kritische t-Wert](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/TDist.html) für jedes Intervall 3,85523 statt 2,84124.

- U ist das Maximum aus dem Betrag des Vorfenstermittels plus 3,85523 Standardfehlern über alle drei Vorfenster.
- Die zulässigen Trends reichen von −M × U bis +M × U für den jeweils festgelegten Faktor M. Das Zielintervall [L,H] erweitert sich auf [L − M × U, H + M × U + maximale Übertragung].
- Wenn alle vier Einzelintervalle die zugehörigen Mittelwerte enthalten und beide Annahmen über Trend und Übertragung stimmen, enthält diese Hülle die wahre Wirkung. Die gemeinsame Abdeckung beträgt im gesetzten Normalmodell dann mindestens 97,5 % für die jeweilige vorab festgelegte Regel und das einzelne Fenster. Das ist keine Garantie für eine nachträgliche Auswahl aus allen sieben Regeln und elf Vergleichen.
- Eine Richtung gilt im Versuch nur als eindeutig, wenn die ganze Hülle strikt auf einer Seite der Null liegt. Ansonsten bleibt sie offen. Bei Nullwirkung ist jede Richtungsentscheidung ein Fehler.

Im Mittel beträgt U vor der Subtraktion 49,49 €, danach 15,81 €. Das ist erheblich mehr als das jeweils eingebaute Maximum von 8 bzw. 1 €. Der Unterschied zeigt den Preis der unsicheren Vorwerte bei nur acht Blöcken.

## Wann die Regeln eine Richtung liefern

Alle Angaben sind Anteile in Prozent an 10.000 Läufen je Zeile. **R** steht für eine richtige Richtung, **F** für eine falsche. Die übrigen Läufe lassen die Richtung offen. Ein Strich bezeichnet null Entscheidungen im Versuch. Kleine und große Fehler beim Betrag zählen in dieser Tabelle gleich, sofern die Richtung übereinstimmt.

| Zielwelt in € | Naiv | Weit | Relativ 1 | Relativ 2 | Parallel 1 | Parallel 2 | Parallel 1 ohne Übertragung angenommen |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nullwirkung, keine Störung im Mittel | 2,45 F | – | – | – | – | – | – |
| +40 | 93,77 R | – | 0,11 R | – | 99,63 R | 39,32 R | 99,63 R |
| −40 | 94,35 R | – | – | – | – | – | 99,62 R |
| +40 und Trends +8 / +7 | 98,87 R | – | 1,03 R | – | 99,80 R | 44,95 R | 99,80 R |
| +40 und Übertragung +30 | 10,11 R und 0,04 F | – | – | – | 0,02 R | – | 0,02 R |
| Nullwirkung, Krise −35 in beiden Märkten | 87,05 F | – | – | – | – | – | – |
| Nullwirkung, Krise −35 nur im untersuchten Markt | 87,05 F | – | – | – | – | – | 95,47 F |
| Nullwirkung, Krise −35 nur im zweiten Markt | 2,45 F | – | – | – | 95,79 F | 14,80 F | 95,79 F |
| Zwilling mit −40 und unbeobachtetem Trend +80 | 93,77 F | – | 0,11 F | – | 99,63 F | 39,32 F | 99,63 F |

**Die einseitige Übertragungsannahme hat Folgen.** Ein Anstieg der Löhne in der Vergleichsgruppe kann eine scheinbar negative Wirkung erklären. Deshalb erkennt die erste Parallelmarktregel +40 € fast immer, −40 € aber in keinem Lauf. Wer die Übertragung ausschließt, findet negative Effekte leichter. In der Welt mit tatsächlicher Übertragung von 30 € fällt die Abdeckung der wahren Wirkung bei dieser schärferen Regel auf 22,14 %.

**Ein unauffälliges Placebo schützt nicht vor einem neuen Schock.** Beim ruhigen Placebo trifft die naive Regel in 3,04 % der Fälle eine falsche Entscheidung, die erste Parallelmarktregel in keinem Lauf. Beim Placebo mit lokalem Bruch steigen die Anteile auf 86,11 bzw. 95,60 %. Die zweite Parallelmarktregel erreicht hier 14,64 %. Die identischen Vorwerte des positiven Falls und seines negativen Zwillings enthalten keine Information, um die unterschiedliche spätere Entwicklung zu erkennen.

**Folge für den Rücktest.** Vor einer realen Anwendung ist für beide Märkte getrennt zu belegen, wer von der Reform betroffen war, welche Verflechtungen bestehen und welche zeitgleichen Änderungen die Gruppen unterschiedlich treffen konnten. Ein weiteres Lohnband ist dafür allein keine hinreichende Kontrolle. Ohne diese Belege bleibt es beim beobachteten Gruppenvergleich. Die geplante personenbezogene F1-Scheinreform von B−11 bis B−6 und eine unabhängige Prüfung der Grenzen stehen aus.

## Reproduktion

Vom Projektstamm mit Python ab 3.9 und der Standardbibliothek starten. Der Referenzlauf nutzt Python 3.9.6. Für einen Kurzlauf mit 20 Wiederholungen in einem anderen Ordner `--kurz` ergänzen.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.kausaltest --ausgabe output/forschung/vertiefung/kausal
python3 -B -m unittest pilot.test_kausaltest2015
```

Der Lauf schreibt vor jeder Simulation `plan.json` mit Regeln, Kunstwelten, Startwert 27015 und Prüfsummen. Eine abweichende Fassung erfordert ein neues Verzeichnis. Dies sichert die technische Reproduzierbarkeit. Die Konstruktion und der frühere Blindversuch sind dem Modellteam bekannt. In `ergebnis.json` stehen Kalibrierung, Placebos und Zielwelten getrennt. Geldwerte sind Cent, Anteile liegen zwischen 0 und 1. Je Regel enthält der Bericht die Zahlen positiver und negativer Entscheidungen, richtige und falsche Richtungen, offene Fälle, Abdeckung, mittlere Intervallbreite und den Fehleranteil unter den eindeutigen Antworten. Bei null Antworten bleibt der letzte Wert leer.

Jeder Anteil enthält den geschätzten Monte-Carlo-Standardfehler √(p × (1 − p) / 10.000). Er beträgt höchstens 0,5 Prozentpunkte. Ein beobachteter Anteil von null ist keine Garantie. Pro Lauf teilen sich die Zielwelten dieselbe Zufallsziehung, ebenso die beiden Placebos untereinander. Die Zahlen zwischen den Zeilen sind abhängig. Für Kalibrierung, Placebo und Ziel gibt es getrennte Zufallsfolgen. Die Wiederholungen messen ausschließlich Streuung im gesetzten Modell.
