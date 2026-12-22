# Mindestlohn 2015 · Engpässe im Haushalt und konkurrierende Ereignisse

[Haushaltskonten](Resilienz.md) · [Chronik mit Primärquellen](Ereignisse.md) · [Berechnung der Grenzen](stoergrenzen.py) · [Gegenproben](../../../../test_stoergrenzen2015.py) · [Offline-Auswertung](folgen.py)

**Zwei getrennte Versuche für F1.** Nur die Datierung der historischen Ereignisse stützt sich auf reale Belege. Alle Beträge, Reaktionen und Häufigkeiten in den beiden Versuchen beziehen sich auf künstliche Verläufe. Das Register fließt weder als Prognoseinformation noch als geschätzte Störung in die Rechnungen ein.

## 1 · Wie viel bleibt von einem Engpass sichtbar?

Eine Mutter oder ein Vater mit einem vierjährigen Kind und 550 € Warmmiete kommt in der Beispielrechnung nach zwei Monaten Wartezeit mit 500 € Startguthaben und 300 € zinsfreiem Kredit nicht ganz aus. Es fehlen 49,34 €. Wartet der Vermieter, kann die Nachzahlung im März den Rückstand ausgleichen. Werden stattdessen andere Ausgaben gestrichen, fehlt der Konsum dauerhaft. Das ist eine Annahme mit Folgen für die Bewertung.

In 4.608 gepaarten Profilen mit gestaffelt laufenden Bewilligungen und den beiden angenommenen Betriebsreaktionen bleibt der Anteil mit mindestens einem Engpass bei beiden Zahlungsreihenfolgen gleich (34,59 %). Bei Vorrang der Warmmiete sinkt der Anteil mit Mietrückständen von 34,59 % auf 8,01 %. Der mittlere Konsumverzicht über 13 Monate steigt zugleich von 49,82 € auf 178,62 € pro Profil.

Die [Monatsrechnung](Resilienz.md) verfolgt Rücklagen, Kredit, Miete und Erstattungen getrennt. Die [Ergänzung zu Nachkäufen](Aufschub.md) prüft drei Annahmen darüber, wie viel sich einen Monat später nachholen lässt. Für die spätere Messung brauchen wir Anfangsbestände, Antrags- und Zahlungstermine sowie getrennte Angaben zu Zahlungsrückständen und entgangenem Konsum. Die tatsächliche Reihenfolge und der Anteil nachholbarer Ausgaben sind offen. Aus dem Kontostand lässt sich keine Lebenszufriedenheit berechnen.

## 2 · Wie stark kann ein anderes Ereignis den Vergleich verschieben?

Die [erste Chronik](Ereignisse.md) enthält sieben datierte Ereignisse. Die [Nachsuche für 2013 und 2014](Exposition.md) ergänzt sieben frühere Ereignisse. Neun Belege stammen aus der Zeit bis zum 31. Dezember 2014, fünf aus der Zeit danach. Die Auswahl ist rückblickend und unvollständig. Alle Wirkungsgrenzen bleiben offen. Ein Datum oder eine gesetzliche Kostengrenze genügt nicht, um eine Lohnänderung zu beziffern.

### Vom Anteil der Betroffenen zur Störung des Vergleichs

In Markt 1 seien die Anteile der einem Ereignis ausgesetzten Personen in Ziel- und Vergleichsgruppe a und b, im zweiten Markt c und d. Für eine historische Nutzung wären die Anteile aus den ursprünglichen Gewichten und Merkmalen vor dem Ausgangsmonat zu bestimmen. Das Ereignis wirkt hier einmalig auf die Änderung des Monatsbruttos aller Jobs zwischen Ausgangs- und Zielmonat. Bei allen übrigen Personen sei der zusätzliche Effekt null. Auch ein Austritt muss bei der Begrenzung des Bruttos berücksichtigt werden.

- Bei **gleicher Änderung** u für alle Exponierten bleibt nach den beiden Subtraktionen (a − b − c + d) × u. Wenn |u| höchstens L beträgt, ist die Zusatzstörung höchstens |a − b − c + d| × L.
- Bei **gruppenspezifischen Änderungen** im selben Bereich von −L bis +L können sich die vier Beiträge verstärken. Dann beträgt die Grenze (a + b + c + d) × L. Die Vorzeichen +, −, −, + erreichen diese Grenze. Beide Formeln gelten für fest vorgegebene Anteile. Unsichere Anteile erfordern ein Maximum über die zulässigen gemeinsamen Kombinationen.

Ein Rechenbeispiel verwendet 60 %, 20 %, 30 % und 10 % bei L = 50 €. Bei gleicher Änderung bleiben bis zu 10 €, bei verschiedenen Vorzeichen bis zu 60 €. Zu einem **separaten** Resttrend von ±20 € ergeben sich ±30 € oder ±80 €. Die Rechnung rundet nach außen auf volle Cent. Sie unterstellt additive Kanäle. Für mehrere Ereignisse müssen Überschneidungen, Interaktionen und bereits im Resttrend enthaltene Einflüsse vor einer Summierung geklärt sein. Ohne belegte Grenzen liefert das Programm keinen historischen Radius.

Methodisch orientieren wir uns an der Frage von [Rambachan und Roth (2023)](https://economics.mit.edu/research/publications/more-credible-approach-parallel-trends), welche Schlussfolgerungen bei gelockerten Trendannahmen bestehen bleiben. Hier variieren wir eine absolute Grenze in Euro innerhalb des eigenen [Schocktests](Schocktest.md). Die statistischen Gültigkeitsgarantien der Facharbeit lassen sich auf diesen Aufbau nicht übertragen.

### Gegenprobe mit denselben 5.000 Verläufen

Wir wiederholen die Umgebung mit Branchen-, Regional- und gemeinsamer Störung und zeitlicher Abhängigkeit 0,8. Von 5.000 Verläufen bestehen 3.195 die Vorprüfung. Die 1.805 Vetos bleiben im Nenner. Die mögliche Übertragung auf die Vergleichsgruppe liegt weiterhin zwischen 0 und 30 €. Zu einem Kontrastintervall [l, h] gehört bei gesamter Trendgrenze G das Wirkungsintervall [l − G, h + G + 30 €]. Berührt es null, bleibt die Richtung offen. Die Zeitkorrektur kennt die zeitliche Abhängigkeit. Die Hülle berücksichtigt zusätzlich Unsicherheit darüber und über die gemeinsame Streuung.

| Gesamte Trendgrenze | Zeitkorrektur erkennt +40 € | Zeitkorrektur meldet Fehlalarm | Hülle erkennt +40 € | Hülle meldet Fehlalarm |
|---:|---:|---:|---:|---:|
| ±20 € | 2.008 | 1.339 | 72 | 15 |
| ±25 € | 1.339 | 715 | 15 | 5 |
| ±30 € | 715 | 285 | 5 | 0 |
| ±35 € | 285 | 87 | 0 | 0 |
| ±40 € | 87 | 20 | 0 | 0 |
| ±55 € | 1 | 0 | 0 | 0 |
| ±80 € | 0 | 0 | 0 | 0 |

Die Treffer stammen aus einer künstlichen Welt mit +40 € Wirkung und ohne Trendabweichung. Die Fehlalarme stammen aus einer zweiten Welt ohne Wirkung mit einer Trendabweichung von +35 € über den gesamten Markt. Die ersten drei Zeilen verletzen in der zweiten Welt die Annahme. Dass selbst bei ±35 € noch 87 Fehlalarme auftreten, zeigt die verbleibende statistische Unsicherheit. Null beobachtete Fehler bei sehr weitem Intervall können mit vollständigem Verlust der Erkennungsfähigkeit einhergehen. Aus der Tabelle lässt sich keine passende historische Grenze auswählen.

Die Ergebnisdatei enthält zusätzlich vier Gegenproben mit Nullwirkung ohne Bruch, negativer Wirkung, regionalem Bruch und einem beobachtungsgleichen Verlauf bei umgekehrter Wirkung. Für alle sechs Welten und beide Verfahren müssen die beiden äußeren Zeilen mit dem bisherigen Test übereinstimmen. Die Vorwahl wird vor der Auswertung gespeichert. Der Versuch ist eine nachträgliche Entwicklung mit bekannten synthetischen Ergebnissen. Eine unabhängige Registrierung und Prüfung stehen aus.

## Reproduktion

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek starten. Für geänderte Versuche einen frischen Ausgabeordner wählen.

```sh
M=pilot.pruefungen.lohn2015.ruecktest.simulation
V=output/forschung/folgen
python3 -B -m "$M.resilienz" --ausgabe "$V/resilienz"
python3 -B -m "$M.aufschub" --ausgabe "$V/aufschub"
python3 -B -m "$M.ereignisse" --ausgabe "$V/ereignisse"
python3 -B -m "$M.stoergrenzen" --ausgabe "$V/grenzen"
python3 -B -m "$M.folgen" "$V"
python3 -B -m unittest pilot.test_resilienz2015 pilot.test_ereignisse2015 pilot.test_stoergrenzen2015 pilot.test_folgen2015
```

Die Datei `Folgen.html` lässt sich allein im Browser öffnen. Die Quellenlinks benötigen Internetzugang. Unter `resilienz` stehen die Monatskonten und Paarvergleiche, unter `ereignisse` die Prüfung des Registers, unter `grenzen` Plan, Auswahl und Ergebnisse. Die Offline-Ansicht vergleicht Prüfsummen von Plan und Auswahl, Registerstand, Nenner und Paarbilanzen. Sie ersetzt keine externe Validierung.

Offen sind Belege für tatsächliche Fälligkeiten und Nachkäufe sowie die unabhängige Zweitsichtung beider Märkte nach vorab definierten Quellen und Regeln. Eine historische Richtungsentscheidung bleibt gesperrt.
