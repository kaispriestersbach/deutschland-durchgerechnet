# AI Peer Review · Deutschland durchgerechnet 0.3

[**Gutachten lesen**](Gutachten.md) · [**PDF mit 9 Seiten**](Peer-Review-0.3.pdf) · [Testbericht](Testbericht.txt) · [Ergebnisse der Gegenproben](ergebnisse.json)

**Empfehlung vom 22. Dezember 2026 · Grundlegende Überarbeitung (Major Revision).** Die Rechenwege eignen sich als Methodenbeispiele. Für bundesweite Aussagen darüber, wer durch ein Wahlprogramm gewinnt oder verliert, fehlen belastbare Vergleichsdaten und eine unabhängige Prüfung der Regeln.

OpenAI Codex hat die [Arbeitsfassung 0.3](../../../konzept/Konzept-0.3.md) nach Einsicht in die Projektergebnisse geprüft. Die Gegenproben verwenden künstliche Fälle. Die [externe Fachprüfung P11](../../p11/README.md) und die [Entscheidung über den Pilotversuch P12](../../p12/README.md) bleiben offen.

## Welche Annahmen ändern das Ergebnis?

| Prüfgegenstand | Befund | PDF |
|---|---|---|
| [Finanzierung](../../programmauftrag/r2/README.md) | Verteilt man dieselbe Zusatzsteuer nur auf Löhne statt auf Löhne und Kapitalerträge, wechselt in 11 von 84 Vergleichen das Vorzeichen. | S. 3 |
| Mindestlohn im lokalen Entwurf M.1 | Zwei Verläufe ergeben in den ersten drei Monaten dieselben Modellwerte. Ein Jahr nach der Erhöhung ergeben sie 25,75 € bzw. 12,88 € mehr Monatsbrutto im Hauptjob. | S. 4–5 |
| [Statistische Unsicherheit](schock.json) | Bei einer Störung, die alle Regionen trifft, sinkt die simulierte Abdeckung der Intervalle von 96,20 % auf 78,05 %. Angestrebt sind 97,5 %. | S. 5 |
| [Betreuungszeiten](../../p09/README.md) | Fehlt für sechs Kinder jeweils ein Mittwochsnachweis, bleibt die Entlastung im Ausbauort eindeutig. Für beide Orte zusammen ist die Richtung offen. | S. 6 |

Auf Seite 7 zeigt das Gutachten zwei Fehlerquellen. Die Lohnfunktion kann bei einer nur einmal lesbaren Folge von Jobs irrtümlich null Euro melden. Das Haushaltsmodell akzeptiert einen unpassenden Referenzlauf. Für die geprüften Ergebnistabellen ergab sich kein Hinweis auf diese Fehler.

## Gegenproben wiederholen

Geprüft wurde [Commit `eba9d13`](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/eba9d131a3dfe8b2838317f65135d3024a41da47) mit Python 3.9.6. Die Skripte benötigen nur die Standardbibliothek und die Projektmodule. Aus dem Projektstamm starten. Bei späteren Änderungen am Modell können die Ergebnisse abweichen.

```sh
review=forschung/ai-peer-review/0.3
python3 -B "$review/gegenproben.py"
python3 -B "$review/schocktest.py"
```

- [gegenproben.py](gegenproben.py) schreibt die Befunde zu Finanzierung, Löhnen, Betreuung, Software und Demo als JSON auf die Standardausgabe. Die [Vergleichswerte](ergebnisse.json) enthalten zusätzlich die damalige lokale Rechnung für M.1.
- [schocktest.py](schocktest.py) benötigt mehr Zeit. Das Skript wiederholt zwei Serien mit je 2.000 Versuchen und 9.999 Wiederziehungen pro Versuch. [Vergleichswerte und analytische Kontrolle](schock.json)
- [Paket.sha256](Paket.sha256) enthält die Prüfsummen der hier abgelegten Unterlagen. Im Review-Ordner lassen sie sich mit `shasum -a 256 -c Paket.sha256` prüfen.

### Was der Git-Stand allein abdeckt

Im Git-Export bestanden 262 Forschungstests und 693 Pilottests. Die Gegenproben lassen sich dort bis auf M.1 ausführen. Dafür gibt das erste Skript unter `M1.offen` einen Hinweis aus.

Der zweite Prüflauf umfasste zusätzlich lokale Pilotdateien und sieben Ergebnisordner. Damit bestanden 262 Forschungstests und 823 Pilottests. Die M.1-Pfade und ihre Auswertung wurden aus den Vorstufen H.1, K.1 und L.1 erneut erzeugt. Die Prüfsummen stehen im [Testbericht](Testbericht.txt). Die lokalen Modellquellen und Laufdaten gehören nicht zu diesem Review-Ordner.
