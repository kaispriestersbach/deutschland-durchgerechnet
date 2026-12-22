# Acht Kunstwelten für den Mindestlohn

[Prüfplan F1](../README.md) · [Daten erzeugen](blinddaten.py) · [Vorhersage und Vergleich](blindverfahren.py) · [Ablauf](blindprobe.py) · [Tests](../../../../test_blindprobe2015.py)

**Was hätte man aus denselben Abrechnungen schließen dürfen?** In einer Kunstwelt erhöht der Mindestlohn den Monatsverdienst um durchschnittlich 40 €. In einer zweiten hätten die Betroffenen ohne Reform durch andere Einflüsse 80 € zusätzlich verdient. Die Reformwirkung beträgt dort −40 €. In allen 2.000 Paaren stimmen die sichtbaren Daten bis aufs letzte Byte überein. Das Verfahren muss in beiden Fällen dieselbe Antwort geben. Selbst eine perfekte Vorhersage des beobachteten Lohns würde die beiden Erklärungen offenlassen.

Technischer Probelauf mit erfundenen Daten, keine Schätzung für Deutschland. Generator und Auswertung sind unterschiedliche Programme im selben Projekt. Wir kennen die Konstruktion. Es gibt keine unabhängige Verblindung oder Registrierung.

## Ergebnisse des vollständigen Laufs

Jede Zeile fasst 2.000 Wiederholungen zusammen. Beträge sind Monatsmittel in Euro je ursprünglich betroffener Person. Der **Kontrast** ist die mittlere Verdienständerung der Betroffenen abzüglich der Änderung der nahen Vergleichsgruppe. Das 97,5-%-Intervall um diesen Kontrast ist ein Rechenversuch. Die Spalte „Treffer“ zeigt, wie oft es die eingebaute Wirkung enthält. „Ohne null“ zählt Intervalle, die vollständig oberhalb oder unterhalb von null liegen.

| Konstruktion | Wirkung | Kontrast | Treffer | Ohne null | Hülle enthält Wirkung | Hülle eindeutig |
|---|---:|---:|---:|---:|---:|---:|
| Nur Anhebung | +40,00 | +39,98 | 96,40 % | 93,30 % | 100 % | 0 % |
| Vier der 48 Betroffenen scheiden aus | −30,79 | −30,81 | 100 % | 0 % | 100 % | 0 % |
| Krise ohne Reformwirkung | 0,00 | −35,02 | 14,50 % | 85,50 % | 100 % | 0 % |
| Branchenboom | +40,00 | +79,98 | 75,95 % | 99,50 % | 100 % | 0 % |
| Sechs Lücken und falsche Beträge | +40,00 | gesperrt | – | – | – | – |
| Anhebung bereits im Dezember 2014 | +40,00 | +39,98 | 96,40 % | 93,30 % | 100 % | 0 % |
| Lohnanstieg im Vergleichsband | +40,00 | +9,98 | 27,20 % | 11,35 % | 100 % | 0 % |
| Gleiche Beobachtungen wie in Zeile 1 | −40,00 | +39,98 | 0 % | 93,30 % | 98,10 % | 0 % |

**Die Krise täuscht eine negative Wirkung vor.** In 1.710 von 2.000 Versuchen schließt das Intervall null aus. Der Monte-Carlo-Standardfehler des Anteils beträgt rund 0,79 Prozentpunkte. Im Krisenszenario fällt das Einkommen der Betroffenen aus anderen Gründen um 35 € stärker. Der Kontrast misst diesen Unterschied. Ihn der Reform zuzuschreiben wäre falsch. Bei den Austritten ist der Befund umgekehrt. Die Wirkung ist negativ, die Intervalle sind aber so breit, dass sie immer null einschließen.

**Der Preis der Vorsicht.** Die Hülle erweitert die Intervallgrenzen nach [C − d + s](Unsicherheit.md). Dafür setzen wir rein illustrativ eine abweichende Entwicklung d zwischen −80 und +80 € und eine Übertragung s zwischen 0 und +30 € an. Untere Grenze also −80 €, obere +110 € relativ zum jeweiligen Intervallende. Diese Spanne umfasst in allen 14.000 berechenbaren Fällen null. Für die anderen 2.000 fehlt die Messung. Die Hülle kann unter diesen Bedingungen kein Vorzeichen liefern. Das ist eine Einschränkung. Unabhängig davon ist die empirische Freigabe immer gesperrt. Die getrennte Funktionsprobe mit störungsfreien Änderungen von +120 €, 0 € und −120 € ergibt wie erwartet positiv, offen und negativ.

Zwei Zusatzvergleiche helfen bei der Fehlersuche. In der Welt mit Übertragung beträgt der Kontrast mit der ferneren Gruppe +39,89 €. Nur hier wissen wir durch die Konstruktion, dass diese Gruppe unbeeinflusst ist. Im Dezember 2014 schließt der frühe Kontrast bei vorgezogener Anhebung in 100 % der Läufe null aus, bei reiner Anhebung ab 2015 in 2,15 %. Die frühe Beobachtung wird erst nach der Prognose ausgewertet. Für sich genommen belegt sie keine Ursache.

## Wie gut sagen die Modelle den Verdienst voraus?

Die einfache Referenz R0 hält die Ausgangsverdienste fest (810 €). R1 hebt den Stundenlohn auf mindestens 8,50 € an (850 €). Das [Übergangsmodell M](README.md) verwendet die vorhandenen Regeln OHNE und REAKTION mit gepaarten Zufallszahlen. Aus 128 Ziehungen ergeben sich 830,35 € mit Reform und eine modellierte Wirkung von −8,36 €. Die Monte-Carlo-Standardfehler dieser beiden Vorhersagen betragen 5,71 und 1,12 €. Alle Kunstwelten haben dieselben Ausgangsdaten und erhalten dieselbe vorab gespeicherte Prognose.

Die Tabelle zeigt **mittlere absolute Fehler** in Euro. Links steht der Fehler für den beobachteten Gruppenverdienst. Rechts vergleichen wir die modellierte Wirkung mit der dem Generator bekannten Differenz beider möglicher Verläufe. Diese rechte Prüfung wäre mit beobachteten Daten allein unmöglich.

| Welt | Verdienst M | Verdienst R1 | Wirkung M | Wirkung R1 − R0 |
|---|---:|---:|---:|---:|
| Nur Anhebung, Vorziehen oder Übertragung | 19,63 | 7,11 | 48,36 | 0,00 |
| Austritte | 51,26 | 70,91 | 22,43 | 70,79 |
| Krise | 155,47 | 175,13 | 8,36 | 40,00 |
| Boom | 59,53 | 39,87 | 48,36 | 0,00 |
| Lücken | – | – | 48,36 | 0,00 |
| Gleiche Beobachtungen, umgekehrte Wirkung | 19,63 | 7,11 | 31,64 | 80,00 |

R1 trifft die mechanische Wirkung bei bloßer Anhebung konstruktionsbedingt genau. M liegt bei den Austritten näher. Wie häufig diese Fälle außerhalb des Versuchs auftreten, ist unbekannt. Es gibt weder eine Rangliste über alle Kunstwelten noch eine akzeptierte Fehlertoleranz.

## Versuchsaufbau

- **Ausgangspunkt.** 120 Teilzeitkräfte mit je einem Job in 24 Regionen. Je drei Regionen bilden eine Branche. In jeder Region verdienen zwei Personen 7,90 und 8,30 €, die nahen Vergleichspersonen 8,60 und 9,10 €, die fernere 9,60 € je Stunde. Im zwölfmonatigen Vorlauf wiederholt sich die Stundenfolge 99, 101, 100. Feste Ausgangsgruppe im Oktober 2013. Dieser Kandidat für den Ausgangsmonat bleibt fachlich offen.
- **Prüfdaten.** Der gesonderte Generator rechnet direkt in Monatsbeträgen. Im Januar 2016 schwankt der Verdienst gleichverteilt um bis zu 18 € je Region und 12 € je Person in ganzen Cent. Nur die Betroffenen haben zusätzlich eine gemeinsame, normalverteilte Branchenabweichung mit 24 € Standardabweichung. Für Dezember 2014 wird separat um bis zu 12 € je Person gestreut. Diese beiden Stichtage bilden keine vollständige Beschäftigungshistorie.
- **Eingriffe.** Der mechanische Aufschlag beträgt 60 oder 20 €. Im Austrittsfall verlieren vier zufällig ausgewählte Betroffene ihren gesamten Verdienst. In der Krise fehlt der Aufschlag und alle verlieren 100 €, Betroffene weitere 35 €. Im Boom erhalten Betroffene der ersten vier Branchen zusätzlich 80 €. Beim Vorziehen gilt der Aufschlag auch schon im Dezember 2014. Bei Übertragung gewinnt die nahe Vergleichsgruppe 30 €. Beim Zwilling ändert sich ausschließlich der unbeobachtete Verdienst ohne Reform.
- **Beobachtung.** Im Ausfallfall fehlen die sechs Betroffenen mit den niedrigsten individuellen Zufallskomponenten. Bei individuellen Aufschlägen über 6 € werden Betroffenen 50 € zu viel zugeschrieben. Die Lücken sperren das Gruppenmittel und beide Kontraste. Die falschen Beträge werden dadurch weder erkannt noch korrigiert. Bestätigte Nullverdienste gehen mit null in den ursprünglichen Nenner ein.
- **Auswertung.** Die vorhandene [Schichtung](vergleich.py) bildet Änderungsdifferenzen je Region. Alle Regionen enthalten gleich viele Betroffene. Die acht Branchenmittel liefern den Standardfehler des Mittelwerts und das [t-Intervall mit sieben Freiheitsgraden](Unsicherheit.md). Die nominale Abdeckung ist unter den eingebauten Verletzungen keine Garantie. Der Versuch ersetzt keine empirische Prüfung von Vortrends, Auswahl, Kontrollgruppen und Abhängigkeiten.
- **Wiederholungen.** Die acht Welten teilen innerhalb derselben Wiederholung Zufallszahlen. Die 16.000 Fälle sind daher keine 16.000 unabhängigen Stichproben. Die JSON-Datei enthält nach Welt für Mittel und Anteile den Monte-Carlo-Standardfehler aus der Streuung über Wiederholungen geteilt durch √2.000. Er gilt bedingt auf die fixierte Modellabgabe. Bei ausschließlich gleichen Werten ist er null, auch wenn weitere Versuche anders ausfallen könnten.

## Reproduktion und Trennung

Ab Projektstamm mit der Python-Standardbibliothek, dokumentierter Lauf mit Python 3.9.6 und Startwert 2015.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.blindprobe --ausgabe output/forschung/abc/a
python3 -B -m unittest pilot.test_blindprobe2015
```

Der erste Befehl erzeugt rund 30 MB einschließlich der Zwischendaten. Gleichlautende Dateien können erneut geprüft werden. Bei geändertem Inhalt bricht der Lauf ab. Für einen neuen Versuch oder `--kurz` mit vier Läufen einen neuen Ordner verwenden. Mit `--schritt` und dem jeweiligen Namen lassen sich die vier Schritte separat ausführen.

1. `planen` schreibt nur `basis.json` und `abgabe.json` mit Prognose, Annahmen und Prüfsummen der Rechendateien.
2. `ziehen` schreibt in zufälliger Reihenfolge je Wiederholung die beiden beobachtbaren Monatsvektoren in `ziel.jsonl`. `wahrheit.jsonl` enthält den Startwert sowie die getrennten Zuordnungen mit Wirkungen. `siegel.json` verzeichnet Prüfsummen.
3. `messen` benötigt nur Basis, Abgabe, Ziel und Siegel. Die Funktion verarbeitet jeweils genau eine Beobachtung ohne Fallnamen, Zufallsstart oder Gegenwelt. Sie schreibt `messung.jsonl` und `protokoll.json`. Der Test führt diesen Schritt bei ausgelagerter Wahrheitsdatei aus.
4. `oeffnen` prüft die Dateien, verknüpft die Messungen mit den bekannten Wirkungen und kontrolliert die identischen Paare. In `ergebnis.json` stehen die Prognose unter `plan.prognose` und die Diagnosen unter `versuche`. Beträge in Cent, Anteile von 0 bis 1. `huelle.richtung` zählt eindeutige Hüllen, `vorzeichen_freigegeben` ist die separate institutionelle Sperre.

Die Prüfsummen erkennen versehentliche Änderungen. Wer alle Dateien und den Code kontrolliert, kann sie neu erzeugen. Für eine unabhängige Prüfung braucht es getrennte Zuständigkeiten und Zugriffsrechte, eine extern datierte Abgabe und bisher ungenutzte Prüfdaten.
