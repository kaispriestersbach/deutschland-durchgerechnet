# Wer steckt im Durchschnitt der bezahlten Stunden?

[Entwicklungsfall F1](f1/README.md) · [Berechnung](lohnstruktur.py) · [Tests](test_lohnstruktur.py) · [Kann, WISTA 5/2018, S. 49, Tabelle 3](https://www.destatis.de/DE/Methoden/WISTA-Wirtschaft-und-Statistik/2018/05/einfluss-mindestlohns-052018.pdf?__blob=publicationFile#page=6)

Im April 2014 zählten die Statistikämter Jobs mit weniger als 8,50 Euro Stundenlohn. Im April 2015 betrachtet die Vergleichsspalte nur Jobs von 8,45 bis 8,54 Euro. Wer danach deutlich mehr verdiente, fällt aus dieser Spalte heraus. Ebenso wenig sieht man darin, wer den Job gewechselt oder verloren hat. Die Erhebung wechselte von einer Auskunftspflicht zu freiwilliger Teilnahme. Für eine Prüfung nach dem Informationsstand 2014 bleibt die spätere Veröffentlichung ausgeschlossen.

## Was lässt sich trotzdem überprüfen?

| Beschäftigungsform | Jobs 2014 in Tausend | Stunden je Woche 2014 | Jobs 2015 in Tausend | Stunden je Woche 2015 |
|---|---:|---:|---:|---:|
| Vollzeit ohne Minijobs | 884 | 40,1 | 322 | 36,3 |
| Teilzeit ohne Minijobs | 880 | 23,8 | 500 | 24,2 |
| Minijobs | 2.209 | 9,0 | 1.085 | 8,2 |

Die Vollzeitgruppe hat in der zweiten Spalte der Jobzahlen weniger Gewicht. Für eine Rechenprobe gewichten wir die Stunden je Beschäftigungsform mit ihrem Anteil an der Summe der drei Jobzahlen. Diese Summe liegt 2014 um eintausend Jobs unter der gerundeten Gesamtzahl. Beide rekonstruierten Mittel stimmen auf eine Dezimalstelle mit den veröffentlichten 19,2 und 17,1 Stunden überein.

Die rechnerische Differenz von rund **−2,06 Wochenstunden je Job** lässt sich in zwei Teile zerlegen.

- **−1,10 Stunden** entfallen auf Unterschiede in der durchschnittlichen Arbeitszeit innerhalb der drei Beschäftigungsformen. Wir verwenden dafür den Mittelwert der beiden Anteilsverteilungen.
- **−0,96 Stunden** entfallen auf die veränderten Anteile der drei Formen. Wir gewichten jede Anteilsänderung mit dem Mittelwert der beiden jeweiligen Stundenzahlen.

Diese Aufteilung mittelt beide möglichen Reihenfolgen der Ersetzungen. Sie geht ungerundet exakt auf. Sie liefert keine Schätzung einer Stundenkürzung derselben Beschäftigten. Auch innerhalb jeder Beschäftigungsform können sich die beobachteten Personen unterscheiden. Für einen Monatsverdienst pro Ausgangsperson fehlen außerdem weitere Jobs, individuelle Löhne und der Verbleib der Personen.

## Wie wichtig ist die Druckrundung?

Als Rechenprobe lassen wir jede Jobzahl um 500 Jobs und jede Stundenangabe um 0,05 Stunden abweichen. Alle 4.096 Ecken dieses Bereichs werden berechnet. Bei sonst festen Werten ist jeder Beitrag eine lineare Funktion oder ein Quotient linearer Funktionen mit positivem Nenner. Die Extremwerte werden daher an den Rändern erreicht. Wir engen die Ecken nicht durch die gerundeten Gesamtwerte ein.

Für den Anteilseffekt ergibt sich eine äußere Grenze von −0,981 bis −0,942 Stunden, für den Stundenbeitrag von −1,198 bis −0,995. Diese Grenzen betreffen ausschließlich die angesetzte Druckrundung. Stichprobenauswahl, Messfehler und die geänderte Auswahl der Jobs sind davon unberührt.

```sh
python3 pilot/lohnstruktur.py
python3 -m unittest discover -s pilot -p test_lohnstruktur.py
```

Der optionale Aufruf mit `--pdf PFAD` liest die 16 veröffentlichten Angaben einschließlich der beiden Gesamtzeilen aus der oben verlinkten Datei und prüft sie nach Dateiabgleich mit Poppler. Die Prüfung umfasst die Spalten »insgesamt« der ersten beiden Erhebungen. Die Quelldatei bleibt außerhalb des Repositorys.
