# Von den Suchtreffern zur Prüfung der Volltexte

[Suchlauf](README.md) · [Werkzeug](volltext.py) · [Erfundene Testfälle](../test_p05_volltext.py)

**Die beiden unabhängigen Sichtungen stehen aus.** Die Ausgabe zählt Voten, Berichte und Studienfamilien getrennt. Sie enthält keine Freigabe und kann weder die Identität noch die Unabhängigkeit der Beteiligten feststellen. Nach [P01](../p01/README.md) müssen A, B und D verschiedene Personen sein. Angaben zu Interessen, belegte Zuordnung der Kürzel und Originalvoten verbleiben in der geschützten Ablage. Das öffentliche Repository enthält nur den Ablauf und synthetische Tests.

## Vom Titel zur genauen Fassung

Die folgenden Befehle setzen das Projektverzeichnis als Arbeitsverzeichnis und eine bereits eingerichtete geschützte Ablage in der Umgebungsvariable `SICHTUNG` voraus. Für jeden Lauf einen eigenen leeren Ordner verwenden. Die Ausgaben dürfen frühere Voten nicht überschreiben.

```sh
set -C
: "${SICHTUNG:?Pfad zur geschützten Ablage fehlt}"
python3 forschung/p05/pruefen.py --bogen > "$SICHTUNG/titel-leer.csv"
python3 forschung/p05/volltext.py "$SICHTUNG/A.csv" "$SICHTUNG/B.csv"
```

A und B erhalten jeweils nur den leeren Bogen und das Protokoll. Beide sichern ihre Datei vor Offenlegung der anderen Stimme mit Zeitpunkt und Prüfsumme. Die erste Zusammenfassung nennt unter `an_D` die Kennungen für die dritte Fachperson. D verwendet dasselbe Formular, beschränkt auf diese Fälle, und dokumentiert die Entscheidung inklusive abweichender Begründungen in der Prüfakte. Die Spalte `rolle` erhält den Wert D. Ein gemeinsames `unklar` geht ebenfalls an D. Die Leitung prüft auch gleichlautende Voten auf widersprüchliche Begründungen. Bei Dissens trotz gleichem Kürzel beide Erstvoten archivieren und in einer neuen Fassung zur Klärung markieren. Keine Erststimme überschreiben.

```sh
python3 forschung/p05/volltext.py "$SICHTUNG/A.csv" "$SICHTUNG/B.csv" \
  --titel-d "$SICHTUNG/D.csv" --bogen > "$SICHTUNG/berichte-entwurf.csv"
```

Ohne dritte Stimme die Option und ihre Datei weglassen. Nur geklärte `weiter`-Treffer stehen im Entwurf. Die darin enthaltenen Links können auch Nachweisseiten sein. Für jeden Bericht die konkrete Fassung, dauerhafte URL und eindeutige Berichtskennung festlegen. Frühere und endgültige Fassung getrennt erfassen. Verweist mehr als ein Treffer auf dieselbe Fassung, die Kennungen in einer Zeile mit `|` verbinden. Ein Treffer kann auf mehrere Berichte verweisen. Die ausgefüllte Liste als `berichte.csv` einfrieren.

## Volltexte getrennt beurteilen

```sh
python3 forschung/p05/volltext.py "$SICHTUNG/A.csv" "$SICHTUNG/B.csv" \
  --titel-d "$SICHTUNG/D.csv" --berichte "$SICHTUNG/berichte.csv" --bogen \
  > "$SICHTUNG/volltext-leer.csv"
python3 forschung/p05/volltext.py "$SICHTUNG/A.csv" "$SICHTUNG/B.csv" \
  --titel-d "$SICHTUNG/D.csv" --berichte "$SICHTUNG/berichte.csv" \
  --volltexte "$SICHTUNG/VA.csv" "$SICHTUNG/VB.csv"
```

| Votum | Zusätzlich zu Grund, Fundstelle, Rolle und ISO-Zeit mit Zeitzone |
|---|---|
| `einschluss` | `studienfamilie` aus dem festgelegten Identifikationsschema. Unterschiedliche Kennungen lösen eine Prüfung aus. |
| `ausschluss` | Eine Hauptursache in `ursache`. Zulässig sind zeit, sprache, publikationstyp, population, eingriff, vergleich, ziel, design oder doppelbericht. Beim Doppelbericht die Studienfamilie und im Beleg die maßgebliche Fassung angeben. |
| `fehlt` | Hindernis und Abrufversuch dokumentieren, in `naechster_zugang` den Beschaffungsweg angeben. Der Bericht bleibt offen. |
| `unklar` | Offene Frage und notwendige Klärung für D benennen. |

Für die zweite Schlichtung `--volltext-d "$SICHTUNG/VD.csv"` ergänzen. Die Ausgabe behält die ursprünglichen Konfliktkennungen, liefert separate Summen für beide Stufen sowie Prüfsummen der Dateien. Ohne Entscheidung bleiben Streitfälle offen. Die Anzahl unterschiedlicher Familien in der Ausgabe beweist keine statistische Unabhängigkeit. Datensätze, Zeiträume und Eingriffe zusätzlich anhand der Studienkarten prüfen. Bei derselben Familie die Schätzung für jede Zielgröße nur einmal verwenden. Vor einer abschließenden Auswahl die offenen Fälle, fehlenden Texte und Suchergänzungen klären.
