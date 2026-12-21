# Wann täuscht ein enges Intervall über die Unsicherheit hinweg?

[Versuchsaufbau](README.md) · [Berechnung](unsicherheit.py) · [Unabhängige Sollrechnungen](../../../../test_unsicherheit2015.py) · [Getrennte Prüfung der Punktschätzer](Robustheit.md)

**Explorative Prüfung mit bekannter künstlicher Wirkung.** Wir untersuchen die Differenz der mittleren Verdienständerungen zwischen einer betroffenen und einer Vergleichsgruppe. Der Versuch knüpft an den [bisherigen Präzisionstest](README.md#3--wie-zuverlässig-sind-die-intervalle) an. Die Verdienständerungen sind erfunden. Eine Wirkung des Mindestlohns in Deutschland lässt sich daraus nicht ableiten.

## Ergebnisse des Standardlaufs

**Die richtige Gruppierung senkt die Fehlalarmquote bei Branchenschocks. Eine zusätzliche Störung für alle Regionen macht alle drei Verfahren unzuverlässig.** Die Tabelle zeigt Fehlalarme bei einer eingebauten Nullwirkung. In Klammern steht der jeweilige Monte-Carlo-Standardfehler in Prozentpunkten. Die Zeilen beschreiben unterschiedliche künstliche Datenwelten.

| Bedingung | Regionaler Bootstrap | Regionales t-Intervall | t-Intervall über acht Blöcke |
|---|---:|---:|---:|
| Regional | 3,80 % (0,43) | 2,25 % (0,33) | 2,50 % (0,35) |
| Betrieb | 3,25 % (0,40) | 2,05 % (0,32) | 2,55 % (0,35) |
| Branche | 11,25 % (0,71) | 8,20 % (0,61) | 2,10 % (0,32) |
| Gemeinsam | 21,95 % (0,93) | 19,05 % (0,88) | 14,90 % (0,80) |
| Messfehler | 3,80 % (0,43) | 2,25 % (0,33) | 2,50 % (0,35) |
| Ausfall | 30,10 % (1,03) | 23,30 % (0,95) | 17,35 % (0,85) |
| Trend und Übertragung | 97,85 % (0,32) | 96,30 % (0,42) | 88,60 % (0,71) |
| Kombiniert | 48,65 % (1,12) | 43,35 % (1,11) | 23,40 % (0,95) |

Im **Branchenversuch** verbessert sich die Abdeckung beim Übergang vom regionalen Bootstrap zum Blockverfahren um 9,15 Prozentpunkte mit einem gepaarten Monte-Carlo-Standardfehler von 0,65 Prozentpunkten. Die Präzision reicht jedoch kaum aus, um kleinere Änderungen zu erkennen.

| Branchenversuch | Abdeckung bei Nullwirkung | Mittlere Halbbreite | Null ausgeschlossen bei −25 € | Null ausgeschlossen bei +25 € |
|---|---:|---:|---:|---:|
| Regionaler Bootstrap | 88,75 % | 22,58 € | 57,60 % | 56,50 % |
| Regionales t-Intervall | 91,80 % | 24,73 € | 52,20 % | 50,50 % |
| Acht Blöcke | 97,90 % | 37,42 € | 24,10 % | 23,05 % |

Die beiden regionalen Verfahren verletzen hier bereits die geforderte Fehlalarmkontrolle. Ihre höheren Ablehnungsraten bei einer Wirkung von ±25 € begründen daher keinen Verfahrensvorteil. Bei **Messfehlern** ist das Problem umgekehrt. Das Blockverfahren erreicht bei Nullwirkung zufällig genau die angestrebte Fehlalarmquote. Bei +25 € erfasst das Intervall die eingebaute Wirkung nur in 71,10 % der Läufe. Der geschätzte Effekt fällt im Mittel 10,06 € zu klein aus. Eine überzeugende Nullprobe genügt also nicht.

## Was wir prüfen

Ein Intervall mit nominal 97,5 % Abdeckung soll bei wiederholter Datenerzeugung die eingebaute Wirkung in 97,5 % der Fälle enthalten. Unter der Nullwirkung bezeichnen wir jedes Intervall, das null ausschließt, als Fehlalarm. Die angestrebte Rate beträgt 2,5 %. Bei −25 und +25 € zählen wir, wie oft das Intervall null ausschließt, und gesondert, wie oft es dabei vollständig auf der falschen Seite liegt. Die Testbeträge sind keine fachlichen Relevanzgrenzen.

Bei 2.000 Läufen je Fall verwenden wir je Lauf dieselben Beobachtungen für alle drei Verfahren. Wir geben die Monte-Carlo-Standardfehler der Anteile als √(p·(1−p)/2.000) an. Der Standardfehler des Abdeckungsunterschieds zum Bootstrap ist die Stichprobenstandardabweichung der **gepaarten** Differenzen der Abdeckungsindikatoren geteilt durch √2.000. Die 72 Kombinationen aus acht Bedingungen, drei Wirkungen und drei Verfahren sind voneinander abhängig. Extremwerte von null oder eins können bei begrenzter Laufzahl auftreten. Ein rechnerischer Standardfehler von null belegt dann keine Sicherheit.

## Welche Verfahren miteinander verglichen werden

Alle drei Methoden messen denselben gewichteten Durchschnitt der 24 regionalen Kontraste. Die Gewichte sind acht Wiederholungen der Folge 24, 30, 36. Je drei aufeinanderfolgende Regionen bilden im Versuch eine Branche mit Gesamtgewicht 90. Diese künstliche Verschachtelung ermöglicht einen direkten Vergleich der Gruppierung. In echten Daten können Branchen und Betriebe viele Regionen übergreifen.

1. **Regionaler Bootstrap.** Das bisherige [Verfahren](vergleich.py) zieht 24 Regionen 9.999-mal mit Zurücklegen und berechnet jedes Mal Zähler und Nenner neu. Grenzen sind die empirischen Quantile bei 1,25 % und 98,75 %.
2. **Regionales t-Intervall.** Für regionale Kontraste y, Gewichte w und den gewichteten Durchschnitt C berechnen wir den linearisierten Standardfehler √(24/23 · Σ w²(y−C)²) / Σ w. Die Halbbreite beträgt das 2,397875-Fache dieses Fehlers. Der Faktor ist das t-Quantil bei 98,75 % und 23 Freiheitsgraden. Das Verfahren ist bei ungleichen Gewichten eine Näherung.
3. **t-Intervall über acht Branchenblöcke.** Wir bilden in jeder Branche den gewichteten Kontrast und über die acht gleich schweren Blöcke das einfache Mittel. Die Halbbreite beträgt 2,841244 · Stichprobenstandardabweichung der Blockwerte / √8, mit sieben Freiheitsgraden. Unter unabhängigen, identisch normalverteilten Blockwerten mit richtigem Erwartungswert greift die gewöhnliche t-Verteilung. Das Verfahren stützt sich auf die Gruppeninferenz nach [Ibragimov und Müller](https://www.princeton.edu/~umueller/tstat.pdf). Zur Wahl der Gruppierung und den Grenzen bei wenigen Gruppen siehe [Cameron und Miller](https://www.econ.ucdavis.edu/faculty/cameron/research/Cameron_Miller_JHR_2014_July_09.pdf).

## Wie die Störungen entstehen

Die standardisierten Versuche setzen bei regionalen Kontrasten an. Wir erzeugen keine weiteren Einzelbiografien. Alle Schocks sind unabhängige zentrierte Normalziehungen, soweit sie nicht ausdrücklich innerhalb von Gruppen geteilt werden. Die angegebenen Beträge sind Standardabweichungen. Der Startwert ist 2015. Die bisherigen Zufallsfolgen für regionale und gemeinsame Abweichungen sowie für die Wiederziehung bleiben erhalten.

| Versuch | Konstruktion in Euro je Monat |
|---|---|
| Regional | Eingebaute Wirkung plus 40 € Streuung je Region. |
| Betrieb | Zusätzlich der Durchschnitt von sechs unabhängigen Betriebsschocks mit je 30 € Streuung je Region. |
| Branche | Wie Betrieb, zusätzlich je ein gemeinsamer Schock von 30 € je Dreierblock. |
| Gemeinsam | Wie regional, zusätzlich einmal 12 € Streuung für den ganzen Lauf. Diese Abweichung trifft den **Unterschied** der beiden Gruppen. Ein gleicher Lohnverlust beider Gruppen würde sich herauskürzen. |
| Messfehler | Wie regional, aber je 20 % des Gewichts beider gleich großer Gruppen werden symmetrisch vertauscht. Bei repräsentativem Tausch schrumpft jeder Kontrast um den Faktor 0,8 − 0,2 = 0,6. |
| Ausfall | Wie regional. Je zur Hälfte liegen Betroffene mit ihrer unbeobachteten Entwicklung 40 € über bzw. unter ihrem regionalen Mittel. Fällt die Hälfte der schlechteren Gruppe weg, steigt der beobachtete Mittelwert um 40/3 €. Die Ausgangsgewichte bleiben fest. |
| Trend und Übertragung | Wie regional. Betroffene verlieren zusätzlich 15 € unabhängig von der Reform. Die Vergleichsgruppe gewinnt durch die Reform 20 €. Der beobachtete Unterschied sinkt um 35 €. |
| Kombiniert | Wie Branche, dazu gemeinsame Abweichung, Trend, Übertragung und Ausfall wie oben. Zum Schluss mischen wir in beide beobachteten Gruppen je 20 % des anderen Gruppenmittels ein. |

Die letzten vier Konstruktionen sind analytische Belastungstests. Die Verzerrung ist innerhalb eines Laufs für jede Region gleich vorgegeben. Zufällige Fehlklassifikationen einzelner Personen, versteckte Risikomerkmale und ungleiche Fallzahlen prüft separat der [Methodenvergleich](Robustheit.md). Weil alle drei Intervalle positive Skalierungen und Verschiebungen der Kontraste unverändert übernehmen, genügen je Lauf drei Ausgangsrechnungen. Tests vergleichen das abgekürzte Vorgehen mit der direkten Neuberechnung.

## Mathematische Gegenprobe für den gemeinsamen Schock

Im Fall „Gemeinsam“ lässt sich die Abdeckung des Blockverfahrens unabhängig von der Simulation berechnen. Die regionale Komponente jedes Blockmittels hat die Varianz v = 40² · (24² + 30² + 36²) / 90² = 547,56 €². Der Mittelwert über acht Blöcke hat die Varianz v/8. Durch den gemeinsamen Schock kommen 12² €² hinzu. Die Streuung **zwischen** den Blockmitteln bleibt unverändert, weil beim Abziehen des Gesamtmittels der gemeinsame Schock wegfällt.

Unter den hier erzeugten unabhängigen Normalziehungen ist die Teststatistik folglich eine t-verteilte Größe mit sieben Freiheitsgraden, multipliziert mit √(1 + 8 · 12² / v) ≈ 1,762. Der Bereich von −2,841244 bis +2,841244 erfasst dann **84,92 %** der Verteilung. Das passt zur simulierten Abdeckung von 85,10 %. Der Großteil des Fehlers entsteht durch die fehlende Information über die gemeinsame Störung. Zusätzliche Wiederziehungen derselben Regionen lösen dieses Problem nicht. Die Varianz von 12² €² ist nur im Versuch bekannt und darf nicht als historische Korrektur eingesetzt werden.

## Wann die Auswertung stoppt

Die Tabellen enthalten auch bewusst fehlerhafte Auswertungen, damit wir ihre Folgen messen können. Die Funktion `wirkungsbereich` gibt für diese Strukturfehler keine Richtung aus. `sperrgruende` nennt die bekannten Verletzungen. Im Branchenversuch sperren wir die beiden Verfahren, die Regionen unabhängig behandeln. Bei gemeinsamer Störung, falscher Zuordnung, selektivem Ausfall oder im Versuch mit unbereinigtem Trend und Übertragung bleiben alle drei gesperrt. Die Sperre nutzt den bekannten Versuchsaufbau. Sie erkennt unbekannte Störungen in historischen Daten nicht von selbst. Auch ohne bekannte Sperrgründe ist die Eignung für den historischen Test offen. Für sämtliche Versuche bleiben `freigabe=false` und auf Berichtsebene `empirisch=null` bestehen.

**Sensitivität gegenüber Trendunterschieden d und Übertragung s.** Für den beobachteten Kontrast C gilt unter den Annahmen des [Rücktestplans](../README.md) die Korrektur C − d + s. Wenn alle Kombinationen der angenommenen Bereiche zulässig sind, reicht die Hülle von C_min − d_max + s_min bis C_max − d_min + s_max. Die Funktion `grenzen` veranschaulicht das an einem angenommenen Intervall für C von 10 bis 20 €.

- Bei d zwischen −5 und 5 € sowie s zwischen 0 und 5 € liegt die Hülle zwischen 5 und 30 €. Das Vorzeichen bleibt positiv.
- Bei d zwischen −20 und 20 € sowie s zwischen 0 und 15 € reicht sie von −10 bis 55 €. Die Richtung bleibt offen.
- Fehlt ein benötigter Bereich, bleibt das Ergebnis leer. Die Hülle korrigiert kein fehlerhaftes Ausgangsintervall. Die Beispielgrenzen sind frei gesetzt. Eine empirische Begründung aus unabhängigen Vorperioden und die formale Analyse der Trendabweichungen stehen aus.

## Reproduktion

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek starten. Die dokumentierte Rechnung nutzt Python 3.9.6. Ohne `--ausgabe` erscheint das JSON auf der Standardausgabe. `--kurz` reduziert auf 20 Läufe mit je 99 Ziehungen für einen technischen Test. `--seed` ändert die Zufallsfolge.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.unsicherheit --ausgabe output/forschung/pruefstand/statistik.json
python3 -B -m unittest pilot.test_unsicherheit2015
```

Die Datei enthält unter `versuche → Bedingung → Wirkung in Cent → Verfahren` Anteile zwischen null und eins sowie Geldbeträge in Cent. `mehrabdeckung` misst den Unterschied zum regionalen Bootstrap. `falsche_richtung` ist der Anteil aller Läufe mit Ausschluss der Null in falscher Richtung und bleibt bei Nullwirkung leer. `bias_cent` misst den mittleren vorzeichenbehafteten Fehler. Für einen historischen Test sind die tatsächlichen Abhängigkeiten, Fallzahlen, Fehlermuster und die Eignung der Vergleichsgruppe vorab zu prüfen. Die Wahl der Methode und die zulässigen Fehler müssen vor Einsicht in die zurückgehaltenen Ergebnisse feststehen.
