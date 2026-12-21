# Welche Vergleichsgruppe hält einer Gegenprobe stand?

[Ausgangsfrage](../README.md) · [Erste Marktprobe](Vertiefung.md) · [Rechnung](vergleichsgruppen.py) · [Tests](../../../../test_vergleichsgruppen2015.py)

**Für den historischen Rücktest ist derzeit kein zusätzlicher Markt belegt.** In den Kunstfällen finden wir den Markt mit den ähnlichsten Branchenstörungen in 9.797 von 10.000 Versuchen. Das hilft bei der Präzision. Gerät aber allein dieser Vergleichsmarkt nach der Auswahl in eine Krise, meldet dieselbe Auswertung 9.410-mal fälschlich eine positive Reformwirkung. Auch das vorherige Placebo kann einen neuen Schock übersehen.

## Was schon feststeht

Für [L1](../../../../../forschung/p04/lohn.md) vergleichen wir die Änderung des gesamten laufenden Monatsbruttos seit dem Ausgangsmonat B bis Januar 2016. Zum Ausgang zählen alle Personen mit mindestens einem erfassten Job unter 8,50 € pro Stunde. Ein belegter Austritt ohne weiteren Verdienst zählt mit null. Fehlende Angaben bleiben offen. Für die Vergleichspersonen muss der niedrigste erfasste Satz feststehen. Die Bänder bleiben vorab festgelegt und werden sämtlich berichtet.

| Vergleich in B | Verwendung und Einwand |
|---|---|
| 8,50 bis unter 9,35 € | Hauptvergleich innerhalb von Arbeitsmarktregion, Branche und Beschäftigungsform. Die Gewichte entsprechen der Verteilung der ursprünglich Betroffenen. |
| 8,50 bis unter 8,925 € | Gegenprobe im unteren Teil des Hauptbands. Die Überschneidung verbietet eine Behandlung als unabhängige Bestätigung. |
| 9,35 bis unter 10,20 € | Getrennte Gegenprobe. Auch hier sind Lohnanpassungen infolge der Reform möglich. |

[Dustmann u. a., Abschnitt III](https://academic.oup.com/qje/article/137/1/267/6355463) berichten Muster oberhalb der Grenze bis 12,50 €, die zu Ausstrahlung passen. Daraus folgt kein Eurobetrag für alle Jobs einschließlich Austritten. Die Übertragung auf die Vergleichspersonen muss gesondert begrenzt werden. Ein Wechsel des Hauptbands nach Sichtung der Ergebnisse ist ausgeschlossen.

## Was als zusätzlicher Markt infrage kommt

Ein zweiter Markt müsste für **zwei** Gruppen einen vergleichbaren Abstand der Verdienständerungen liefern. Nennen wir den ersten Unterschied C und den zweiten P. Dann gilt für C − P im Versuch

> Reformwirkung − Übertragung im Hauptband + Trendunterschied des ersten Markts − Trendunterschied des zweiten Markts + Zufallsfehler.

Die Formel setzt voraus, dass die Reform den zweiten Unterschied unbeeinflusst lässt. Außerdem müssten sich die beiden Trendunterschiede ohne Reform hinreichend ähnlich entwickeln. Das entspricht dem Argument zur gemeinsamen Verzerrung bei [Olden und Møen (2022)](https://doi.org/10.1093/ectj/utac010). Ein bloß ähnliches Lohnniveau genügt dazu nicht.

| Kandidat für die Aktenprüfung | Erforderlicher Nachweis oder Ausschluss |
|---|---|
| Zwei vorab definierte Tarifgruppen derselben Branche mit bereits vor B vereinbarten Lohnpfaden oberhalb der neuen Grenze | Historische Entgelttabellen, Eingruppierung, Laufzeiten, Öffnungsklauseln und tatsächliche Bindung prüfen. Nachziehen der Lohnabstände, veränderte Stunden oder Abwanderung können auch fest vereinbarte Stundensätze als Schutz entwerten. Bei unklarer Übertragung ausscheiden. |
| Zwei vergleichbare Lohngruppen in derselben Branche eines Nachbarlands | Lohnrang und Gruppenbildung vor B fixieren. Abrechnungsmonate, Jobabdeckung, Wechselkurse, nationale Reformen und Konjunktur abgleichen. Verflochtene Pendler- und Absatzmärkte können deutsche Wirkungen übertragen. Ungeklärte Unterschiede sperren den Vergleich. |
| Deutsche Regionen mit geringer anfänglicher Betroffenheit | Eine geringe Betroffenheit ergibt keine unbehandelte Region. Nur als getrennte Prüfung einer regionalen Dosisfrage verwenden. |
| Auszubildende, ungeklärte Ansprüche, Übergangstarife oder dauerhaft Beschäftigte, die erst im Ziel feststehen | Ausschluss wegen eigener Lohnpfade, fehlender Zuordnung oder Auswahl anhand eines späteren Zustands. |

**Prüfprotokoll vor jeder Öffnung.** Für jeden Kandidaten eine feste Kennung, beide Gruppenregeln, Monatsfenster, Quellen mit Datenstand, Gewichte und zuständige Prüfer hinterlegen. Die fünf Felder in `Nachweise` sind zunächst offen. In der geschützten Prüfung braucht jedes Ja dokumentierte Belege und ein unabhängiges Votum.

1. **Messung** erfordert gleiche Verdienstbegriffe, Zeiten, Behandlung von Nebenjobs, Austritten und Lücken. Die früheste glaubwürdige Vorwegnahme bestimmt B.
2. **Abdeckung aller Zellen** erfordert vorab eine eindeutige Zuordnung zu jeder belegten Ausgangsschicht. Keine betroffene Schicht wegen fehlender Partner streichen. Gewichte, Fallzahlen und Unsicherheit pro Schicht offenlegen.
3. **Eigene Reformwirkung** muss im zweiten Unterschied ausgeschlossen sein. Dies gilt für direkte und mittelbare Effekte. Für den ersten Vergleich braucht es zusätzlich eine eigene Übertragungsgrenze.
4. **Gemeinsame Einflüsse** erfordert einen überprüfbaren Mechanismus, etwa gemeinsame Auftragszyklen in den Branchen. Wechselnde Zusammensetzung und Rückkehr zur üblichen Lohnhöhe separat untersuchen.
5. **Begrenzte Schocks** verlangt unabhängig begründete Grenzen für abweichende Trends und ein vorab festgelegtes Register möglicher Sonderereignisse. Ein später dokumentierter, ungedeckter Bruch sperrt die Interpretation. Die Datenstelle prüft ihn unabhängig von der Richtung des Ergebnisses.

Fehlt ein Beleg, entfällt der Kandidat. Ohne Kandidaten bleibt nur die Beschreibung der beobachtbaren Unterschiede. Die reale Prüfung erfordert zusätzlich die zwölf Vorwerte, die F1-Scheinreform von B−11 bis B−6 mit damaliger Zuordnung, die Dreimonatszuordnung und das Ausfall- und Unsicherheitsverfahren aus L1. Die nachstehende Rechnung setzt fertige Branchenkontraste voraus. Sie ersetzt diese Schritte nicht.

## Vorab festgelegter Ablauf der Kunstprobe

1. **Eignung.** Drei erfundene Märkte A, B und C erhalten alle Nachweise versuchsweise. D teilt die Branchenkomponente perfekt, fällt aber wegen möglicher eigener Reformwirkung aus. Die Kennungen stehen für abstrakte Konstruktionen ohne Zuordnung zu Ländern oder Tarifgruppen.
2. **Wahl.** Drei frühere Fenster über je 27 Monate liefern jeweils acht gepaarte Branchenkontraste. Wir quadrieren die 24 Abstände C − P, mitteln sie und ziehen die Wurzel. Den Markt mit dem kleinsten Wert wählen wir aus. Als Gegenprobe zuerst je Fenster über die Branchen mitteln und dann dieselbe Rechnung über drei Werte ausführen. Gegensätzliche Branchenfehler können sich dabei aufheben. Bei Gleichstand entscheidet die registrierte Kennung in alphabetischer Reihenfolge.
3. **Veto.** Ein viertes, unabhängiges Vorfenster bleibt bei der Wahl verdeckt. Das zweiseitige 97,5-Prozent-t-Intervall für den mittleren Abstand muss vollständig innerhalb von −20 bis +20 € liegen. Ein ungenaues Ergebnis fällt durch. Nach einem Veto rückt kein Kandidat nach. Das ruhige Placebo mit +1 € wahrem Abstand steuert die weitere Auswertung. Einen früheren Bruch von −35 € rechnen wir getrennt mit demselben Rauschen als Gegenprobe.
4. **Ziel.** Auswahl und Veto aller Läufe werden vor der ersten Zielziehung gespeichert. Für den gewählten Kandidaten bilden wir das gleiche t-Intervall [L,H] im Ziel. Bei angenommenem Resttrend von −G bis +G und Übertragung von 0 bis 30 € ergibt sich [L − G, H + G + 30 €]. Wir rechnen immer mit G = 20 und 80 €. Erst ein Intervall vollständig ober- oder unterhalb von null gibt eine Richtung. Ohne begründete Grenze bleibt die Wirkung offen.

Die Toleranz des Placebos und beide Trendgrenzen sind frei gesetzte Versuchsbedingungen. Auch ein bestandenes Placebo begründet keine der Zielgrenzen. Die Idee der Äquivalenzprüfung folgt [Bilinski und Hatfield](https://doi.org/10.1002/sim.70296). [Roth (2022)](https://doi.org/10.1257/aeri.20210236) beschreibt die Gefahren der Auswahl anhand von Vortrends. Hier sind Auswahl, Veto und Ziel künstlich unabhängig gestört. Die t-Rechnung mit sieben Freiheitsgraden gilt je Vergleich unter den angenommenen acht unabhängigen, gleich verteilten normalen Branchenfehlern. Sie bietet keine gemeinsame Absicherung über Regeln und Welten. In Echtdaten können sich Zeiträume, Personen und Schocks überschneiden. Dann muss die Auswahl in der Unsicherheitsrechnung wiederholt und ihre Abdeckung neu geprüft werden.

## Wie viel die Wahl verändert

Wir übernehmen die [Vorwerte und Zielwelten](Kausaltest.md) und die [Störungen der Marktprobe](Vertiefung.md). Je Branche und Fenster erhält der erste Markt 24 X Euro, jeder Kandidat 24 (ρ X + √(1 − ρ²) Y) + 8 Z Euro. X ist gemeinsam, Y und Z sind je Kandidat unabhängig, alle drei standardnormal. Für A, B, C und D setzen wir ρ auf 0,99, 0,90, 0,80 und 1. Diese Werte betreffen die Branchenkomponente vor dem zusätzlichen Rauschen. Die Auswahl kennt die Werte nicht. Beide Regeln verwenden dieselben Ziehungen.

| Je 10.000 Läufe | Einzelne Branchen | Nur Fenstermittel |
|---|---:|---:|
| A / B / C gewählt | 9.797 / 196 / 7 | 6.575 / 2.305 / 1.120 |
| Ruhiges Placebo bestanden | 9.911 | 8.815 |
| Bruchplacebo bestanden | 0 | 0 |
| +40 € richtig erkannt, G = 20 € | 9.880 | 8.415 |
| −40 € richtig erkannt, G = 20 € | 0 | 0 |
| +40 € mit 30 € Übertragung richtig erkannt, G = 20 € | 0 | 1 |
| Falsche Richtung beim Zwilling, G = 20 € | 9.880 | 8.415 |
| Fehlalarm bei Krise nur im zweiten Markt, G = 20 € | 9.410 | 7.553 |
| Fehlalarm bei Nullwirkung ohne Krise, G = 20 € | 0 | 0 |
| Richtungsentscheidungen bei G = 80 € in allen untersuchten Welten | 0 | 0 |

Die Nenner enthalten die gesperrten Läufe. Bei +40 € mit Branchenwahl bleiben 89 wegen des Vetos und weitere 31 wegen der Intervallbreite offen. Der Monte-Carlo-Standardfehler je Anteil an allen Läufen ist höchstens 0,5 Prozentpunkte. Ein beobachteter Nullwert garantiert keine Fehlerfreiheit.

**Der Zwilling zeigt die Grenze der Auswahl.** Eine Wirkung von −40 € mit einem unerkannten zusätzlichen Trend von +80 € erzeugt dieselben Beobachtungen wie +40 € ohne diesen Trend. Auch die Krise von −35 € allein im Vergleichsmarkt verletzt die enge Grenze. In beiden Fällen sind die behaupteten Nachweise zu optimistisch. Die weite Grenze schließt diese Brüche ein, verliert hier aber jede Richtungsentscheidung. Bei negativen Wirkungen erschwert zudem die mögliche Übertragung von bis zu 30 € eine eindeutige Aussage.

## Reproduktion

Mit Python ab 3.9 und der Standardbibliothek im Projektstamm ausführen. Für eine Kurzprobe mit 20 Läufen `--kurz` und einen eigenen Ordner verwenden.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.vergleichsgruppen --ausgabe output/forschung/fortgang/vergleich
python3 -B -m unittest pilot.test_vergleichsgruppen2015
```

`plan.json` enthält Startwert 215317, Regeln, künstliche Nachweise und Prüfsummen. `auswahl.json` dokumentiert je Lauf Markt und beide Placeboprüfungen. `ergebnis.json` enthält die Zahlen über alle Läufe und zusätzlich die bedingten Bilanzen unter den zugelassenen Fällen. Abweichende Dateien verhindern ein Überschreiben. Der Ablauf ist reproduzierbar, eine unabhängige Registrierung und eine empirische Freigabe stehen aus.
