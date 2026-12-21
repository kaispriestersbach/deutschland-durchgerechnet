# Wo endet der Wohngeldanspruch im Januar 2016?

[Ausgangsfrage](Pruefstand.md) · [Berechnung](wohngeldgrenzen.py) · [Grenztests](../../../../test_wohngeldgrenzen2015.py) · [GETTSIM](Referenzen.md)

**Die sieben Unterschiede zur Orientierungstabelle sind reproduzierbar.** Bei allen 18 veröffentlichten Einkommenswerten ergibt die Formel gerundet genau 10 € monatlich. In sieben Fällen ergibt sich auch beim nächsthöheren ganzen Euro noch 10 €. Das Projekt behält für diesen Anwendungsfall die Formel bei. Wie die Redaktion die Tabellenwerte ermittelt hat, ist nicht dokumentiert.

## Drei getrennte Prüfungen

1. Wir bestimmen für jede Haushaltsgröße und Mietenstufe die Einkommensgrenze direkt durch Auflösen der quadratischen Ungleichung. Parameter und Miethöchstbeträge wurden separat übertragen. Diese Rechnung liest weder die Modellkonstanten noch die Ergebnisse der bisherigen Intervallsuche.
2. Für jede Grenze prüfen wir jeden Cent von 3 € darunter bis 3 € darüber. In allen **10.818** Fällen ergibt das Projekt denselben Zahlbetrag wie die Ganzzahlrechnung. Die eingesetzte Miete liegt jeweils 100 € über der Höchstmiete, damit auch die Deckelung geprüft wird.
3. Bei denselben Einkommen und bereits gedeckelter Miete stimmt [GETTSIM 1.4.0](https://pypi.org/project/gettsim/1.4.0/) für den **gerundeten Basisbetrag** in allen 10.818 Fällen überein. Das prüft weder die Antragsvoraussetzungen noch die Anwendung des Mindestbetrags in der Verwaltung. Ein Wert von 9 € ist in dieser Spalte korrekt und führt in der Projektabrechnung zu null.

## Die sieben unterschiedlichen Grenzen

Monatliche Werte in Euro. Die letzte Spalte gibt den letzten Cent mit positivem Zahlbetrag an. In allen 18 Fällen fällt der Zahlbetrag beim unmittelbar folgenden Cent von 10 € auf null.

| Stufe | Personen | Höchstmiete | Broschüre in ganzen Euro | Rechnung in ganzen Euro | Rechnung centgenau |
|---|---:|---:|---:|---:|---:|
| I | 1 | 312 | 855 | 856 | 856,26 |
| I | 2 | 378 | 1.166 | 1.167 | 1.167,82 |
| II | 2 | 425 | 1.216 | 1.217 | 1.217,20 |
| III | 3 | 563 | 1.534 | 1.535 | 1.535,15 |
| V | 1 | 482 | 986 | 987 | 987,18 |
| V | 2 | 584 | 1.350 | 1.351 | 1.351,10 |
| VI | 3 | 753 | 1.672 | 1.673 | 1.673,43 |

Die [BMUB-Broschüre vom Januar 2016, S. 16–19](https://www.stwno.de/images/wohngeld_2016_2017_bf.compressed.pdf#page=16) dient der Orientierung. Ein Versuch mit einer Schwelle von 10 € vor der Rundung trifft diese sieben Tabellenwerte, verfehlt dafür sieben andere. Eine pauschale Umstellung wäre sachlich unbegründet.

## Rechenweg

Die Höchstmieten stehen in [§ 12 WoGG](https://www.buzer.de/gesetz/8380/al52298-0.htm). Wir verwenden die Fassung ab Januar 2016 von [§ 19](https://www.buzer.de/gesetz/8380/al52304-0.htm) samt [Koeffizienten](https://www.buzer.de/gesetz/8380/al52319-0.htm) und [Rundungsregeln](https://www.buzer.de/gesetz/8380/al0-52320.htm). Der [historische § 21 Nr. 1](https://harald-thome.de/files/pdf/media/Synopse-WoGG-2016.pdf#page=28) schließt Beträge unter 10 € aus. Die [Verwaltungsvorschrift, Nr. 19.21](https://www.verwaltungsvorschriften-im-internet.de/bsvwvbund_28062017_SWII4.htm) erläutert die Rundung anhand eines weiteren Beispiels und dient als spätere Rechenkontrolle.

M sei die Höchstmiete in Euro, y das bereinigte Monatseinkommen in Cent. a, b und c sind die Koeffizienten in Millionsteln. Das ungerundete Ergebnis muss vor der Rundung auf ganze Euro mindestens 9,50 € betragen. Am Übergang ist die Ungleichung für die im Gesetz angegebenen Eingaben äquivalent zu

    115 c y² + 115 (a + b M) 100 y ≤ (115 M − 950) 10¹⁰.

Der positive Lösungsrand wird mit ganzzahliger Quadratwurzel abgerundet. Bei ganzzahligen Höchstmieten und Einkommen in Cent sind die ersten drei Zwischenschritte mit zehn Nachkommastellen exakt darstellbar. Die vierte Zwischenrundung wird in der Gegenrechnung explizit ausgeführt. Die Prüfung beider Nachbarwerte sichert die Schwelle gegen mögliche Rundungsüberträge ab.

Die Aussage gilt für die Basisformel bei ein bis drei Personen, höchstens sechs Mietenstufen und gegebenem bereinigtem Einkommen. Individuelle Freibeträge, konkurrierende Leistungen, Übergangsregelungen und tatsächlicher Bezug bleiben offen. Für die unabhängige fachliche Prüfung sind insbesondere die Centpaare in der Tabelle mit amtlichen Referenzfällen abzugleichen.

## Reproduktion

Ab Projektstamm. Der externe Lauf erfordert die [GETTSIM-Umgebung](Referenzen.md). Ohne das Argument `--gettsim` bleibt der externe Befund leer.

```sh
python3 -B -m unittest pilot.test_wohngeldgrenzen2015
mkdir -p output/forschung/fortsetzung
output/forschung/pruefstand/gettsim/venv/bin/python -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.wohngeldgrenzen --gettsim > output/forschung/fortsetzung/wohngeldgrenzen.json
```
