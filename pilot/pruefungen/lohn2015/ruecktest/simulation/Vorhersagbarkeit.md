# Wie groß muss eine Wirkung sein, damit wir sie erkennen können?

[Intervallvergleich](Unsicherheit.md) · [Prüfplan](../README.md) · [P04](../../../../../forschung/p04/README.md) · [Rechnung](vorhersagbarkeit.py) · [Gegenproben](../../../../test_vorhersagbarkeit2015.py)

**Ergebnis für ein künstliches Beispiel.** Bei acht unabhängigen Branchenblöcken erkennt unser Standardtest eine eingebaute Wirkung von 25 € Monatsverdienst nur in rund 23 % der Versuche in der richtigen Richtung. Für 80 % Teststärke braucht es in diesem Beispiel rund 52 €. Eine kleinere Wirkung kann existieren, auch wenn dieser Test sie übersieht. Die fachlich relevante Mindeständerung ist offen. Die Beträge gelten ausschließlich unter den gesetzten Verteilungsannahmen.

Zwei Fragen brauchen unterschiedliche Antworten.

1. **Nachweisbarkeit.** Wie groß muss eine konstante Änderung sein, damit der Test sie bei kontrollierter Fehlalarmquote mit hoher Wahrscheinlichkeit erkennt?
2. **Prognose.** Wie genau ließe sich der nächste beobachtbare Gruppenvergleich schätzen, selbst wenn wir seinen Erwartungswert bereits kennen würden?

### Interaktiv vergleichen

Mit [nachweis.py](nachweis.py) die Kurven ab Projektstamm erzeugen. Danach die Datei `Nachweis.html` lokal im Browser öffnen und zwischen vier Störungen, zwei Testniveaus und Monatsänderungen von 1 bis 100 € wechseln. Die Ansicht zeigt die numerisch integrierte Teststärke. Bei einer gemeinsamen Störung ist die Schwelle gesperrt.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.nachweis output/forschung/fortsetzung/Nachweis.html
```

## Was der Standardtest erkennt

Wir prüfen das t-Intervall über acht gleich gewichtete Blöcke aus dem [vorigen Versuch](Unsicherheit.md). Das zweiseitige Testniveau beträgt 2,5 %. Bei einer wahren Zunahme zählt nur ein vollständig positives Intervall als richtiger Fund, bei einer Abnahme nur ein vollständig negatives. Wir verwenden die ungünstigere der beiden Richtungen. Bei der Nullwirkung zählt jeder Ausschluss der Null als Fehlalarm. Die Testbeträge ±25 € stammen aus dem Entwicklungsversuch.

| Störung | Richtiger Fund bei −25 € | Bei +25 € | Mindestbetrag für 80 % Teststärke, simuliert | Simultanes Monte-Carlo-Band | Rechnerischer Sollwert |
|---|---:|---:|---:|---:|---:|
| Regional | 59,44 % | 59,09 % | 31,36 € | 31,23–31,49 € | 31,34 € |
| Zusätzlich Betriebe | 55,29 % | 54,98 % | 32,80 € | 32,66–32,94 € | 32,77 € |
| Zusätzlich Branchen | 23,37 % | 23,29 % | 51,88 € | 51,67–52,11 € | 51,85 € |
| Schock für alle Regionen | 56,12 % | 55,81 % | gesperrt | gesperrt | gesperrt |

Die Tabellenbeträge sind auf Cent gerundet. Bei einem gemeinsamen Schock verfehlt bereits der Test unter Null seine Vorgabe. Die Fehlalarmquote beträgt simuliert 15,10 % und rechnerisch 15,08 %. Der Datensatz enthält auch hier die rein mechanische Schwelle, damit das Problem überprüfbar bleibt. Eine leere `planungsgrenze_cent` sperrt ihre Verwendung. Bei unklarer Zuordnung, selektiven Ausfällen, einem Trendbruch oder Übertragung auf die Vergleichsgruppe fehlt die Grundlage für diese Normalrechnung. Diese Fälle stehen mit Sperrgrund unter `ausgeschlossen`.

## Wie vorsichtig sollte die Planung sein?

Die [Projektregeln](../README.md#08--wie-viel-unsicherheit-ist-tragbar) verlangen bei beiden Vorzeichen mindestens 80 % Teststärke, kontrollierte Fehler unter Null und eine geplante Intervallhalbbreite höchstens in Höhe der relevanten Änderung. Wir erproben hier **zusätzliche konservative Bedingungen**. Sie sind Vorschläge für die Methodenprüfung und ändern den Haupttest in P04 nicht.

- Die simultane obere Monte-Carlo-Grenze der Fehlalarmquote soll höchstens 2,5 % betragen.
- Die untere simultane Grenze der Teststärke soll in beiden Richtungen mindestens 80 % erreichen.
- Mit mindestens 97,5 % Wahrscheinlichkeit soll die Intervallhalbbreite höchstens dem betrachteten Betrag entsprechen. Dazu verwenden wir die obere Monte-Carlo-Grenze des 97,5-%-Quantils der Halbbreiten. Dieser Zusatz ist strenger als eine Anforderung an die mittlere Breite.
- Falls eine strukturelle Sperre besteht oder eine mathematische Gegenprobe außerhalb des Simulationsbandes liegt, bleibt die Planungsgrenze leer.

**Warum der Standardtest keine Planungsgrenze erhält.** In den drei unabhängigen Szenarien liegt die theoretische Fehlalarmquote genau bei den zulässigen 2,5 %. Die Simulation liefert 2,53 % mit einem simultanen Band von 2,18 bis 2,88 %. Sie kann mit der gewählten Sicherheitsregel die Einhaltung der Obergrenze nicht belegen. Das ist mit dem theoretischen Sollwert vereinbar. Der Test ist dadurch im idealisierten Modell nicht widerlegt. Mehr Ziehungen verringern den Simulationsfehler, schaffen aber keinen Abstand zur Grenze.

Zum Vergleich führen wir in allen Fällen einen strengeren zweiseitigen Test mit 2 % Niveau und 98-%-Intervall mit. Er dient als Belastungstest. In den drei unabhängigen Szenarien liegt sein simuliertes Fehlalarmband bei 1,67 bis 2,37 %. Die folgenden Beträge gelten nur für diesen strengeren Versuch.

| Störung | Obere Grenze für den Mindestbetrag bei 80 % | Obere Grenze für das 97,5-%-Quantil der Halbbreite | Bedingte Planungsgrenze |
|---|---:|---:|---:|
| Regional | 32,91 € | 38,03 € | 38,03 € |
| Zusätzlich Betriebe | 34,42 € | 39,77 € | 39,78 € |
| Zusätzlich Branchen | 54,46 € | 62,92 € | 62,92 € |
| Schock für alle Regionen | gesperrt | gesperrt | gesperrt |

Die Planungsgrenze ist der erste ganze Cent **oberhalb** der größeren ungerundeten Grenze. In allen drei berechenbaren Fällen begrenzt die Intervallbreite die Planung. Eine Entscheidung darüber, welche Wirkung gesellschaftlich relevant ist, muss unabhängig davon getroffen werden. Eine Verlagerung der Relevanzgrenze nach Einsicht in die Ergebnisse würde den Test entwerten.

## Wie viel Prognosefehler bleibt?

Die Zielgröße ist der beobachtete Unterschied der mittleren Verdienständerungen zweier Gruppen in einer **neuen, unabhängigen Wiederholung desselben Versuchs**. Die wahre Wirkung bleibt gleich. Alle Störungen werden neu gezogen. Die Voraussage betrifft damit einen Gruppenvergleich, keine einzelne Person und keinen späteren Kalenderzeitpunkt mit veränderter Konjunktur.

| Störung | Günstigster möglicher RMSE bei bekanntem Mittelwert | RMSE bei Fortschreibung des letzten Kontrasts | Halbbreite des zentralen 97,5-%-Prognoseintervalls bei bekanntem Mittelwert und bekannter Streuung |
|---|---:|---:|---:|
| Regional | 8,27 € | 11,70 € | 18,54 € |
| Zusätzlich Betriebe | 8,65 € | 12,24 € | 19,39 € |
| Zusätzlich Branchen | 13,69 € | 19,36 € | 30,68 € |
| Schock für alle Regionen | 14,58 € | 20,61 € | 32,67 € |

Der RMSE ist die Wurzel des mittleren quadrierten Prognosefehlers. Schreibe den nächsten Kontrast als μ + E mit unbekannter künftiger Störung E, Erwartungswert null und Varianz σ². Jede vor dem neuen Schock gebildete Prognose P hat unter Unabhängigkeit den mittleren quadratischen Fehler σ² + E[(P − μ)²]. Die ideale Prognose P = μ erreicht damit den kleinstmöglichen RMSE von σ. Die Fortschreibung eines einzelnen unabhängigen Vorwerts hat den RMSE √2 · σ. Die Intervallhalbbreite für den Idealfall ist das 98,75-%-Quantil der Standardnormalverteilung mal σ. Zum Unterschied zwischen Vorhersage und Mittelwertschätzung siehe [NIST zu Prognosegrenzen](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/predlimi.htm).

Im Branchenfall liegt die ideale Prognose in der Simulation zu 93,29 % innerhalb von ±25 € des neuen Kontrasts. Bei bloßer Fortschreibung sind es 80,41 %. Dieser Treffer misst eine andere Aufgabe als der Nachweis einer 25-€-Wirkung. Auch bei gemeinsamer Störung können wir den Prognosefehler **im Generator** berechnen, weil wir die zusätzliche Varianz kennen. Sie lässt sich aus einem einzelnen Querschnitt der acht Blöcke nicht isolieren. Bei anderen Informationen, zeitlicher Abhängigkeit, Messfehlern oder einer Änderung der Wirkung gilt diese Untergrenze nicht unverändert.

## Rechenweg und Gegenproben

**Künstliches Design.** Wie in [Unsicherheit.md](Unsicherheit.md) bilden 24 Regionen acht Blöcke zu je drei Regionen mit Gewichten 24, 30, 36. Je nach Versuch wirken regionale Störungen mit 40 € Standardabweichung, zusätzlich der Mittelwert von sechs betrieblichen Störungen mit je 30 € und zusätzlich ein gemeinsamer Brancheneffekt von 30 € je Block. Im Versuch „Schock für alle Regionen“ kommt allein zur regionalen Streuung eine gemeinsame Abweichung von 12 € hinzu. Alles sind unabhängige zentrierte Normalziehungen auf der jeweils bezeichneten Ebene.

Der Standardfehler σ₀ des Gesamtmittels ohne gemeinsamen Schock ergibt sich aus der Varianz eines Blockmittels geteilt durch acht und anschließender Quadratwurzel. Mit dem gemeinsamen Schock gilt σ² = σ₀² + 12² in Euro zum Quadrat. In diesem Fall streut der Mittelwert zusätzlich, die beobachtete Streuung zwischen Blöcken bleibt gleich.

**Direkte Simulation von Mittelwert und Intervallbreite.** In jedem Lauf ziehen wir unabhängig einen Standardnormalwert Z und eine Chi-Quadrat-Größe V mit sieben Freiheitsgraden. Ein zweiter unabhängiger Standardnormalwert liefert die Störung der künftigen Wiederholung. Der Mittelwertfehler ist E = σ · Z, die Halbbreite H = c · σ₀ · √(V/7). Der kritische t-Wert c beträgt 2,841244 oder 2,997952. Unter dem angenommenen Design ist das dieselbe Verteilung wie beim Ziehen aller acht normalverteilten Blockwerte. Es sind neue Zufallsziehungen mit demselben Modell. Die [Definition der nichtzentralen t-Verteilung](https://www.stat.ethz.ch/R-manual/R-devel/library/stats/html/TDist.html) und die [R-Dokumentation zur richtungsbezogenen Teststärke](https://www.stat.ethz.ch/R-manual/R-devel/library/stats/html/power.t.test.html) erläutern diese Rechnung.

Eine positive Änderung d wird richtig erkannt, wenn d > H − E. Eine negative Änderung −d wird richtig erkannt, wenn d > H + E. Das größere der beiden 80-%-Quantile der Schwellen ist daher die minimale nachweisbare Effektgröße unter der angenommenen stetigen Verteilung. Für die mathematische Gegenprobe integrieren wir Φ((d − c · σ₀ · x / √7) / σ) gegen die Chi-Dichte mit sieben Freiheitsgraden. Bei d = 0 ergibt der doppelte Wert die Fehlalarmquote. Die Lösung für 80 % bestimmen wir durch Intervallhalbierung. Das Integral wird numerisch von 0 bis 14 mit 400 Teilintervallen nach Simpson berechnet. Die [Tests](../../../../test_vorhersagbarkeit2015.py) prüfen 800 Teilintervalle, beide nominalen Fehlerraten sowie das unabhängige t-Integral für den gemeinsamen Schock.

**Fehler der Simulation.** 300.000 unabhängige Läufe mit jeweils denselben Zufallszahlen über die verglichenen Designs. Deshalb stimmen die simulierten Fehlalarmquoten bei den drei reinen Skalenänderungen überein. Das sind keine unabhängigen Bestätigungen. Mit der [Dvoretzky-Kiefer-Wolfowitz-Ungleichung in der Fassung von Massart](https://doi.org/10.1214/aop/1176990746) und der Vereinigungsabschätzung schützen wir 40 Verteilungsfunktionen gemeinsam mit mindestens 95 % Wahrscheinlichkeit. Je Design und Test zählen die Verteilungen der beiden Erkennungsschwellen, der Halbbreite und des Fehlalarmindikators. Hinzu kommen je Design die beiden absoluten Prognosefehler. Der Radius ε = √(ln(2 · 40 / 0,05) / (2 · 300.000)) beträgt 0,351 Prozentpunkte. Für die Quantile verwenden wir die empirischen Quantile bei p − ε und p + ε. Die simultane Schranke deckt die Suche über alle Effektgrößen derselben Kurven ab. Wiederholte Auswahl neuer Startwerte oder nachträglich ergänzter Designs ist davon nicht erfasst. Der zusätzlich ausgewiesene punktweise Monte-Carlo-Standardfehler ist √(p̂ · (1 − p̂) / n). Keine dieser Grenzen erfasst Unsicherheit über die Modellannahmen.

## Reproduzieren und einordnen

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek starten. Die dokumentierte Rechnung nutzt Python 3.9.6 und Startwert 2015. Ohne `--ausgabe` erscheint das Ergebnis auf der Standardausgabe. `--kurz` verwendet 10.000 Läufe zur Funktionsprüfung. Wegen des breiteren Simulationsbandes bleiben die bedingten Planungsgrenzen dort leer.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.vorhersagbarkeit --ausgabe output/forschung/fortsetzung/vorhersagbarkeit.json
python3 -B -m unittest pilot.test_vorhersagbarkeit2015
```

Der Bericht enthält unter `faelle → Name → verfahren` beide Tests und unter `prognose` die getrennte Vorhersageprüfung. Werte mit Suffix `_cent` sind Centbeträge, Wahrscheinlichkeiten Anteile zwischen null und eins. `mde_cent` ist die diagnostische 80-%-Schwelle, `mde_band_cent` das simultane Simulationsband und `mde_soll_cent` der numerische Vergleichswert. Nur `planungsgrenze_cent` prüft auch die Breite und die Sperrgründe. Die festen 25 € sind ein Entwicklungsbeispiel. Die fachliche Relevanzgrenze, Prognosetoleranz und der Mindestvorteil gegenüber den Referenzen sind unabhängig festzulegen. Vor historischen Aussagen brauchen wir unbenutzte Vorperioden, reale Gruppengrößen und Abhängigkeiten, eine geprüfte Zuordnung sowie eine unabhängige Registrierung. Die empirische Freigabe bleibt gesperrt.
