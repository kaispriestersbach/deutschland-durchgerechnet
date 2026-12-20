# Wie häufig arbeiten Eltern in Teilzeit?

Die [WISTA-Auswertung von Keller und Körner, Heft 4/2023](https://www.destatis.de/DE/Methoden/WISTA-Wirtschaft-und-Statistik/2023/04/erwerbstaetigkeit-arbeitszeit-042023.pdf?__blob=publicationFile&v=5) zeigt für Deutschland, warum ein Prozentwert ohne Bezugsgruppe leicht in die Irre führt. Tabelle 2 auf Seite 93 bezieht sich auf Mütter bzw. Väter mit minderjährigem Kind im Haushalt. Tabelle 3 auf Seite 95 teilt die jeweils realisiert Erwerbstätigen nach Arbeitsumfang auf. Unterbrechungen in der Berichtswoche wegen Elternzeit oder Mutterschutz sind nach der Definition auf Seite 90 ausgeschlossen.

## Beispiel für das jüngste Kind von drei bis unter sechs Jahren

| Mikrozensus 2022 | Realisiert erwerbstätig | Davon Teilzeit | Rechnerisch in Teilzeit unter allen der jeweiligen Gruppe |
|---|---:|---:|---:|
| Mütter | 72,9 % | 73,0 % | rund 53,2 % |
| Väter | 92,6 % | 8,5 % | rund 7,9 % |

Die letzte Spalte ist eine eigene Ableitung. Bei den Müttern ergibt 0,729 × 0,730 den Anteil 0,53217. Werden die beiden veröffentlichten Prozente jeweils als auf eine Dezimalstelle gerundet behandelt, liegt das Produkt zwischen 53,144 und 53,290 Prozent, nach außen auf Tausendstel begrenzt. Dieses Intervall berücksichtigt nur das Runden beim Druck. Für die Stichprobenunsicherheit bräuchten wir weitere Informationen, unter anderem zur gemeinsamen Schwankung der Schätzer.

**Unter drei Jahren bleibt das Produkt offen.** Eine Tabelle trennt drei Altersjahre, die andere fasst sie zusammen. Für das Zusammenfassen fehlen die Gruppengrößen. Ein einfaches Mittel würde den drei Jahrgängen gleiches Gewicht geben. Die Gesamtzeile aller Altersgruppen ist bereits veröffentlicht und wird separat verarbeitet.

Diese Werte sind ein öffentlicher Vergleich für [E1](e1/README.md) und [E2](e2/README.md). Sie gehen weder in die Gewichte noch in den zurückgehaltenen Test aus P10 ein. Sie messen keine Veränderung durch einen Kitaplatz. Sie erlauben keine Verknüpfung von Mutter und Vater zu einem Paar und keine Zuweisung eines Erwerbsumfangs an den Modellhaushalt. Insbesondere fehlen hier die benötigte regionale Kreuzung und der individuelle Betreuungsplan.

## Nachrechnen

```sh
python3 pilot/elternquoten.py
python3 -m unittest discover -s pilot -p test_elternquoten.py
```

Der [Rechenweg](elternquoten.py) enthält 40 Zahlen für 2022 in Zehntelprozent. Optional die verlinkte Veröffentlichung lokal außerhalb des Repositorys ablegen und mit `python3 pilot/elternquoten.py --pdf PFAD` prüfen. Das Werkzeug vergleicht die Dateiprüfsumme, sucht auf PDF-Seiten 6 und 8 mit Poppler alle drei Zeitstände jeder Tabellenzeile und vergleicht die letzte Zeile mit der hinterlegten Fassung. Eine abweichende Datei oder ein verändertes Tabellenlayout erfordert eine neue Sichtung.
