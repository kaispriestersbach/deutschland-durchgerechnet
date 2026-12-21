# Wenn Branchen und Regionen gemeinsam auf eine Krise reagieren

[Auswahlverfahren](Vergleichsgruppen.md) · [Kausaltest](Kausaltest.md) · [Programm](schocktest.py) · [Tests](../../../../test_schocktest2015.py)

**Eine gemeinsame Störung kann selbst bei ruhigen Vorperioden unentdeckt bleiben.** In der stärksten Belastungsprobe lässt das Auswahlverfahren 3.195 von 5.000 künstlichen Vergleichen zu. Ein nur nach Branchen berechnetes Intervall schließt bei einem wahren Gruppenunterschied von null in 1.335 dieser Fälle die Null aus. Die Berücksichtigung der Regionen reduziert die Zahl auf 222. Ein vorsichtigeres Verfahren vermeidet in diesem Versuch sämtliche dieser Fehlalarme. Es erkennt dafür eine simulierte positive Reformwirkung von 40 € in nur 72 von 5.000 Läufen.

Die erste Prüfung betrifft den Gruppenvergleich. Die zweite bezieht auch mögliche Trendunterschiede und Lohnübertragungen ein. Keine der Zahlen schätzt die Wirkung des deutschen Mindestlohns. Historische Daten, belastbare Parameter und unabhängige Begutachtung fehlen.

## Was stört den Vergleich?

Wir übernehmen die Frage aus [F1](../README.md). Wie verändert sich das monatliche Brutto über alle Jobs? Im ersten Markt vergleichen wir die Änderungen einer betroffenen Gruppe und einer Vergleichsgruppe. Davon ziehen wir den entsprechenden Unterschied in einem zweiten Markt ab. Der erwartete Kontrast ist im Versuch die Reformwirkung abzüglich der Übertragung auf die Vergleichsgruppe zuzüglich der verbleibenden Trendabweichung. Alle Schocks unten wirken auf diesen **Unterschied der Unterschiede**. Ein identischer Lohnrückgang für alle würde bereits beim Subtrahieren wegfallen.

[Bertrand, Duflo und Mullainathan](https://www.nber.org/papers/w8841) untersuchen die Verzerrung der Unsicherheitsrechnung bei seriell korrelierten Daten. [Cameron, Gelbach und Miller](https://cameron.econ.ucdavis.edu/research/CGM_twoway_ALL_13may2008.pdf) behandeln die Gruppierung nach mehreren gekreuzten Merkmalen. [Ibragimov und Müller](https://doi.org/10.1198/jbes.2009.08046) erläutern die Voraussetzungen einer t-Prüfung mit wenigen unabhängigen Gruppen. Die Verfahren im folgenden Kunstversuch nutzen eine spezielle additive Struktur. Ihre Fehlerquoten müssen bei tatsächlichen Daten mit einer anderen Struktur erneut untersucht werden.

### Aufbau und Zeitfolge

- Für jede der vier Umgebungen ziehen wir 5.000 unabhängige Verläufe. Ein Verlauf enthält drei frühere Fenster zur Auswahl, ein weiteres für die Gegenprobe und einen Zielvergleich. Jedes Fenster steht für eine Änderung über 27 Monate. Die Abhängigkeit bezieht sich auf aufeinanderfolgende Fenster. Monatsdaten oder ein belegter Vorlauf über 135 Monate liegen hier nicht vor.
- In jedem Fenster kreuzen wir acht Branchen mit acht Regionen. Alle 64 Kombinationen haben gleiches Gewicht. Der Zufallsanteil jeder Zelle ist die Summe einer Branchenstörung B, einer Regionalstörung R und einer gemeinsamen Störung G. Eine Branche zieht sich durch alle Regionen und umgekehrt. Daher genügen die acht Branchenmittel und acht Regionalmittel für die Rechnung. Eine zusätzliche Wechselwirkung zwischen Branche und Region wäre damit nicht erfasst.
- Wir simulieren direkt die Abstände zu vier möglichen zweiten Märkten. Die Standardabweichung der Branchenstörung beträgt 8 € mal Marktfaktor. Für die zulässigen Märkte A, B und C gelten die Faktoren 1, 1,4 und 1,8. D hat Faktor 0,5 und ist wegen fehlender Absicherung gegen eine eigene Reformwirkung gesperrt. Die [fünf Eignungsnachweise](Vergleichsgruppen.md) sind im Versuch gesetzt. Kein Kandidat ist für Deutschland belegt.
- Jede Komponente beginnt stationär normalverteilt mit Mittel null. Im nächsten Fenster ergibt sie sich aus ρ mal dem vorigen Wert plus √(1 − ρ²) mal einer frischen Ziehung mit derselben Streuung. Die Innovationen je Komponente entstehen als Summe einer gemeinsamen und einer markteigenen Standardnormalziehung geteilt durch √2, skaliert auf die betreffende Streuung. So korrelieren die standardisierten Störungen verschiedener Märkte mit 0,5. Verschiedene Komponenten und ihre Innovationen über die Zeit sind unabhängig. Für die Vergleiche zwischen Umgebungen, Methoden und Welten nutzen wir dieselben Zufallszahlen.
- In den drei Auswahlfenstern betragen die wahren Abstände +1, −1 und +1 €. Die [Branchenwahl](vergleichsgruppen.py) minimiert die mittlere quadrierte Abweichung über 24 Branchenmittel. Beim vierten Fenster mit wahrem Abstand +1 € muss das frühere Branchenintervall vollständig in ±20 € liegen. Dieses Veto bleibt für alle Verfahren identisch, einschließlich seiner möglichen Schwächen. Niemand rückt nach. Plan und gesamte Auswahl samt viertem Fenster werden vor der ersten Zielziehung gespeichert. Erst dann setzt das Ziel die Störung des gewählten Marktes fort. Eine unabhängige Verblindung fehlt.

| Umgebung | ρ | Streuung R vor Marktfaktor | Streuung G | A gewählt | Veto | Zugelassen |
|---|---:|---:|---:|---:|---:|---:|
| Nur Branchen | 0 | 0 € | 0 € | 4.842 | 17 | 4.983 |
| Branchen und Regionen | 0 | 16 € | 0 € | 4.622 | 492 | 4.508 |
| Zusätzlich zeitliche Abhängigkeit | 0,8 | 16 € | 0 € | 4.233 | 367 | 4.633 |
| Zusätzlich gemeinsame Störung | 0,8 | 16 € | 12 € | 3.088 | 1.805 | 3.195 |

## Fünf Rechnungen für die Unsicherheit

Für den beobachteten Zielkontrast D berechnen wir Intervalle mit nominell 97,5 % Abdeckung. Vᵦ ist die Stichprobenvarianz der acht Branchenmittel geteilt durch acht. Vᵣ ist das Gegenstück für die Regionen. Der t-Faktor mit sieben Freiheitsgraden beträgt 2,84124.

1. **Branche** verwendet D ± t √Vᵦ. Eine gemeinsame Regionalentwicklung verschiebt alle Branchenmittel und wird in ihrer Streuung übersehen.
2. **Kreuz** verwendet D ± t √(Vᵦ + Vᵣ). Im additiven Modell ohne gemeinsame Störung und bei unabhängigen Fenstern schätzen diese beiden Terme die beiden Varianzbeiträge des Mittels. Der t-Faktor ist eine für diesen Vergleich gewählte Näherung. Bei Zellrauschen oder überlappenden Gruppen wäre eine gesonderte Behandlung der Schnittmenge nötig.
3. **Zeit** setzt die im Generator verwendete Persistenz ρ als bekannt voraus. Wir berechnen die vorherige Kreuzrechnung für D − ρP, wobei P die beobachteten Werte des vierten Fensters bezeichnet. Damit entfällt im Kunstmodell der aus der Auswahl fortwirkende Zufallsanteil. Für den unbekannten wahren Mittelwert des Placebos setzen wir unabhängig vom Veto ±5 € an und erweitern beide Grenzen um ρ mal 5 €. Der Vetoerfolg belegt diese Annahme nicht.
4. **Hülle** prüft genau zwei Annahmen a = 0 und a = 0,8. Für D − aP verwenden wir die halbe Breite t √(Vᵦ + Vᵣ + (1 − a²) × 12²) + a × 5 in Euro. Die beiden Varianzterme stammen aus den jeweiligen Differenzen. Wir nehmen die kleinste Untergrenze und die größte Obergrenze. Das deckt das Raster ab. Für andere Persistenzen oder größere gemeinsame Störungen ist keine Absicherung nachgewiesen.
5. **Referenz** kennt den tatsächlichen Placebomittelwert von 1 €, die Persistenz und alle Varianzkomponenten. Sie verwendet D − ρ(P − 1 €) und das 98,75-Prozent-Quantil der Standardnormalverteilung mal √((1 − ρ²) × ((σᵦ² + σᵣ²)/8 + σɢ²)). Die Innovation ist unabhängig von Auswahl und Veto. Diese Kontrollrechnung ist in der Praxis so nicht verfügbar.

### Prüft das Intervall einen wahren Nullkontrast korrekt?

Anteil falscher Ausschlüsse der Null **unter den zugelassenen Läufen**. Hier fehlen sowohl Reformwirkung als auch systematische Trendabweichung und Übertragung. Die nominelle Fehlerquote beträgt 2,5 %. Noch keine Erweiterung für unbekannte Reformbedingungen.

| Umgebung | Branche | Kreuz | Zeit | Hülle | Referenz |
|---|---:|---:|---:|---:|---:|
| Nur Branchen | 2,75 % | 2,75 % | 2,75 % | 0 % | 2,27 % |
| Branchen und Regionen | 24,27 % | 1,69 % | 1,69 % | 0 % | 2,71 % |
| Zusätzlich zeitliche Abhängigkeit | 18,80 % | 0,58 % | 0,06 % | 0 % | 2,57 % |
| Zusätzlich gemeinsame Störung | 41,78 % | 6,95 % | 6,79 % | 0 % | 2,13 % |

Auswahl und Veto verändern die Verteilung der zugelassenen Fälle. Bei Persistenz wirkt ein ungewöhnlich ruhiges viertes Fenster in das Ziel hinein. Die niedrigere Fehlerquote in Zeile 3 belegt keine allgemeine Verbesserung durch zeitliche Abhängigkeit.

## Wie oft ist die Wirkungsrichtung richtig?

Bei einem Kontrastintervall [L,H] lassen wir eine Übertragung von 0 bis 30 € und eine Trendabweichung von ±G zu. Erst wenn [L − G, H + G + 30 €] vollständig auf einer Seite der Null liegt, wird eine Richtung angegeben. Für die folgende Tabelle gilt G = 20 € in der Umgebung mit gemeinsamer Störung. **Je Spalte 5.000 Läufe einschließlich 1.805 Vetos.** Die ersten beiden Ergebnisspalten zählen richtige Richtungen, die übrigen Fehlalarme bei Nullwirkung.

| Verfahren | +40 € | −40 € | Kein Trend | +20 € Trend | +35 € Trend | +70 € in vier Branchen | +70 € in vier Regionen |
|---|---:|---:|---:|---:|---:|---:|---:|
| Branche | 2.721 | 123 | 7 | 579 | 2.255 | 33 | 2.255 |
| Kreuz | 1.529 | 10 | 0 | 92 | 994 | 14 | 34 |
| Zeit | 2.008 | 9 | 0 | 87 | 1.339 | 1 | 1 |
| Hülle | 72 | 0 | 0 | 0 | 15 | 0 | 0 |
| Referenz | 1.750 | 1 | 0 | 32 | 1.032 | 1.032 | 1.032 |

Die letzten drei Spalten haben denselben mittleren Trend von +35 € und verletzen die enge Trendgrenze. Ein Einbruch im zweiten Markt kann den Kontrast so erhöhen. Bei einem Bruch in einzelnen Branchen oder Regionen erhöht sich zugleich deren beobachtete Streuung. Ist die Störung überall gleich, bleibt diese Warnung aus. Die Referenz kennt allein die Zufallsstreuung. Sie kann eine falsche Annahme über den systematischen Trend nicht beheben.

Bei +40 € verbleiben mit der Hülle 3.123 offene Intervalle und 1.805 Vetos. Bei zusätzlicher Übertragung von 30 € verbleibt mit ihr keine richtige Entscheidung. Die zulässige positive Übertragung erschwert auch die Erkennung negativer Wirkungen. Beim [beobachtungsgleichen Zwilling](Vertiefung.md) mit −40 € und +80 € Trend ist jede in der Spalte +40 € gezählte Entscheidung falsch. Bei G = 80 € trifft keines der Verfahren in den neun Welten und vier Umgebungen eine Richtungsentscheidung.

Die Monte-Carlo-Standardfehler einzelner Anteile sind höchstens 0,71 Prozentpunkte bei 5.000 Läufen und 0,89 Prozentpunkte bei 3.195 zugelassenen Läufen. Eine beobachtete Null schließt Fehler nicht aus. Vergleiche nutzen gepaarte Ziehungen. Es gibt keine simultane Absicherung über diese Tabellen.

**Konsequenz für F1.** Für eine Wirkungsangabe brauchen wir vorab belegte Schockgrenzen und Abhängigkeiten über Branchen, Regionen und Zeit. Ein unabhängiges Ereignisregister muss Reformen und Krisen im zweiten Markt ebenso erfassen wie im ersten. Bei ungeklärtem landesweitem Bruch bleibt die Richtung offen. Die hier gewählten Streuungen, Abhängigkeiten und Trendgrenzen sind künstlich. Sie taugen weder zur Kalibrierung noch zur nachträglichen Wahl des günstigsten Verfahrens.

## Reproduktion

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen. Für 20 Läufe pro Umgebung die Option `--kurz` und ein eigenes Ausgabeverzeichnis verwenden.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.schocktest --ausgabe output/forschung/dynamik/schocks
python3 -B -m unittest pilot.test_schocktest2015
```

`plan.json` enthält die Festlegungen und Prüfsummen. `auswahl.json` enthält je Lauf die Wahl, das Ergebnis des Vetos und die beiden Achsen des vierten Fensters in Cent. `ergebnis.json` enthält in `kontrast_null` die erste Prüfung und in `wirkung` die zweite. Die vier Zähler `gesperrt`, `offen_trotz_wahl`, `richtig` und `falsch` summieren sich auf alle Läufe. Bedingte Anteile, Intervallbreiten in Cent und Abdeckung stehen in `unter_zugelassenen`. Abweichende Dateien verhindern das Überschreiben.
