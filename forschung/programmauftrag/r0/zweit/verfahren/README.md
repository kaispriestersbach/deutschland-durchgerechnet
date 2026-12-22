# Zweite Erfassung ohne Ergebnisse der Erstlesung

**B ist die blinde Zweitcodierung dreier separater KI-Agenten ohne Chatverlauf.** Die Arbeitsleitung kennt die Erstlesung. Sie hat die Textteile und ein gemeinsames Vokabular bereitgestellt, vor der Zusammenführung aber keine Einzelfallentscheidungen vorgegeben. Die Aufteilung wurde nach Textmenge gewählt.

| Gruppe | Langfassungen | Textteile |
|---|---|---:|
| 1 | Grüne, FDP | 4.302 |
| 2 | Linke, Union | 4.620 |
| 3 | AfD, BSW, SPD | 4.960 |

Jeder Textteil hat eine Zweitentscheidung. Es gibt keine drei voneinander unabhängigen Voten je Passage. Die Agenten arbeiten in neuen Kontexten im selben System, mit eigener Arbeitsanweisung für den Zugriff auf einen eigens befüllten Ordner. Es gibt keine technische Zugriffssperre für das restliche Dateisystem. Geteilt sind nur die Originale, die neutralen Bögen, die 35 [Feldnamen](felder) und eine [Hilfe](hilfe.py) zur Seitenanzeige und Formprüfung. Die Agenten erhalten weder Ergebnisse von A oder C noch die Zahlenkontrolle. Die [Aufgabe](auftrag.md) dokumentiert die inhaltlichen Regeln. Die [Umsetzung in eine Tabelle](blind.py) prüft Anzahl, Gültigkeit und Zuordnung für jede Seite und ändert kein Urteil.

Bei einer Dateikontrolle sah Gruppe 2 auch Schlusszeilen fremder leerer Bögen. Diese enthielten Text des jeweiligen Programms und keine Codierungen. Die Gruppe meldete, diese Zeilen nicht verwendet zu haben. Die Trennung der Ergebnisse stützt sich auf die Arbeitsanweisungen und die Abgabestände.

**C ist ein zusätzlicher lokaler Modelllauf.** Er lief bereits vor der Freigabe für die getrennten Agenten an. Vor der Zusammenführung wurde festgelegt, dass B den eigentlichen Vergleich liefert. C bleibt separat und dient der Suche nach gemeinsam übersehenen Aussagen. Er erhält kein Stimmrecht bei der Schlichtung. Die Arbeitsleitung (Codex) kennt die Vorgeschichte und den Stand der ersten Erfassung. Das zweite Sprachmodell erhält nur die [Aufgabenbeschreibung](anweisung.txt) mit Feldnamen und genau einen unveränderten Textteil pro Anfrage. Es wird nicht auf den Entscheidungen der Erstlesung trainiert oder mit ihren Ergebnissen konfrontiert. Es erhält keine Parteikennung, Suchtreffer, Feldvorschläge, Nachbarsätze, Chatgeschichte, Dateizugriffe oder Werkzeuge. Der gemeinsame Präfix enthält nur die Aufgabenbeschreibung und den Anfang der Eingabe. Die Ergebnisse anderer Textteile werden nie als Beispiele zurückgespielt.

Die Trennung gilt für die Eingabe des Modells. Die Textaufteilung ist geteilt und kann beiden Lesungen denselben Fehler vorgeben. Die Verfahrenswahl und der spätere Abgleich erfolgen im selben Projekt. Weder der Durchlauf noch die spätere Bearbeitung sind unabhängige menschliche Fachurteile. Für eine solche Abnahme die Originale und den leeren Bogen getrennt bereitstellen und diese Auswertung bis zur Abgabe zurückhalten.

## Festgelegter Ablauf

1. **A** entspricht Commit `ea356b87fb05d7f28d16a6e353c87e647a6fb879`. Die [Prüfsummen](erststand.sha256) binden den Vergleich an diesen Stand.
2. **Eingang** sind die leeren Einzelbögen und zugehörigen Originale aus dem lokalen Archiv. Die [Eingangsprüfsummen](eingang.sha256) umfassen auch das unveränderte Laufsystem und die Instruktion. Von 644 PDF-Seiten tragen 628 Textteile. Auf den übrigen Seiten fanden sich bei der Sichtkontrolle Trenngrafiken, Leerseiten oder ein Logo. Die Textteile sind durch Programm, PDF-Seitennummer und laufende Nummer auf der Seite bestimmt.
3. **Probeläufe** mit einem lokalen Apple-Modell und anschließend Qwen prüften ausschließlich die Ausgabeform und die Zuordnung zum eingegebenen Text. Antworten auf Gruppen von Sätzen ließen sich nicht sicher zuordnen. In Einzelanfragen übernahm das Modell teils die vorherige Aussage aus dem Kontext. Deshalb bekommt es nur den jeweiligen Textteil und ausgeschriebene Themen. Diese Auswahl erfolgte anhand der Originalstellen. Es gab keinen Abgleich mit den Einzelergebnissen A. Die 72 für Qwen verwendeten Teststellen sind im [Laufskript](codieren.py) markiert. Sie gehen wie alle anderen frisch berechnet in C ein. Die Probe ist keine unabhängige Teststichprobe.
4. **C** verwendet [Qwen3-4B-Instruct-2507, 4 Bit](https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit/tree/50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b), Revision `50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b`, lokale Gewichte SHA-256 `2a73c6c248601ab904e035548abd8e6abb65ea27dcb5f342fb0a8910eb44173f`. Python 3.12.16 mit mlx-lm 0.32.2, mlx 0.33.0, mlx-metal 0.33.0 und transformers 5.27.1. Greedy-Decodierung, 64 Ausgabetokens, feste Reihenfolge nach Tokenlänge, Gruppen zu 96 mit bis zu 48 gleichzeitig laufenden Antworten. Kein Nachtrainieren. Die Rohabgabe bleibt lokal. Die Eingaben und das Laufskript wurden vorab festgehalten. Der Lauf ging während der Schlichtung von A und B weiter. Nach Festhalten des A/B-Abgleichs wurde C in zwei Abschnitten für die zusätzliche Kontrolle herangezogen. Die Ergebnisse von C wurden nicht an den laufenden Prozess zurückgespielt. Hardware, numerische Präzision und Paketstände können Neuberechnungen beeinflussen.
5. **Export von C** enthält für jede Passage K (keine eigene Forderung) oder eine oder mehrere Zeilen mit M (Maßnahme), Z (Ziel), A (Ablehnung), E (Erhalt) oder P (Prüfung). Ein unbekannter Typ oder ein Formatfehler ergibt `?`. Ein unbekanntes Thema bleibt offen. Der [Export](export.py) verwendet eine feste 1:1-Tabelle der 35 Themen. Er übernimmt weder die Feldwahl der Erstlesung noch korrigiert er abweichende Wörter nachträglich. Lange Textübernahmen und potenzielle Tabellenformeln bleiben lokal. Antworten am Längenlimit können unvollständig sein. Schreibfehler und inhaltliche Fehler sind in der eingefrorenen Modellabgabe möglich.
6. Die **Zahlenkontrolle** in [zahlen.csv](../zahlen.csv) ist eine separate Auswahl der Arbeitsleitung am Original. Sie enthält auch Fristen, Größenordnungen, Wiederholungen und Beispiele. Die Auswahl wurde vor dem Zusammenführen erstellt. Bereits bekannte Fälle können darin vorkommen. Sie fließt weder in die Modellantwort noch in die Messung der Übereinstimmung ein.

## Vor dem Vergleich festgelegte Zählweise

- Gemeinsame Einheit ist ein Textteil des neutralen Bogens. Alle Textteile bleiben im Nenner. Für das Erkennen einer Position zählen Maßnahmen, Ziele, Erhalt, Ablehnungen und Prüfungen. Weitere Nennungen derselben politischen Position zählen am Fundort als Textbeleg, aber nicht als zusätzliche politische Eingriffe. Beispiele, Begründungen und bloßer Kontext gelten für diese Frage als negativ.
- Für jeden Textteil vier Fälle ausgeben. Beide finden eine Position, nur A, nur B oder keine Seite. Nicht lesbare Antworten zusätzlich separat führen. Weder Seite ist als Wahrheit gesetzt. Einseitige Treffer sind zunächst Hinweise. Eine Aufspaltung von Text über mehrere Anker braucht eigene Kontrolle.
- Übereinstimmung beim Erkennen einschließlich beidseitiger Negativentscheidungen und Anteil gemeinsamer positiver Treffer an der Vereinigung getrennt angeben. Bei beiderseits positiver Entscheidung jeweils die Zahl, die Verteilung der Arten und die Kombination aus Feld und Art mit Mehrfachheiten vergleichen. Gleiches Feld und gleiche Art beweisen keine inhaltliche Gleichheit.
- Die Matrix je Programm und Feld zählt verschiedene Textteile. Sie muss auch Fälle ohne beiderseitigen Beleg enthalten. Bei mehreren Feldern können dieselben Textteile in mehreren Zeilen vorkommen.
- Entscheidungen nach Einsicht in beide Seiten separat ablegen. Ein maschineller Hinweis ist kein Schlichtungsurteil. Zahl und Umfang offener Prüfungen ausweisen, keine Lesung rückwirkend an die andere anpassen.

## Lokalen Kontrolllauf C nachbilden

Vom Projektstamm aus nach Erzeugung des [neutralen Bogens](../../README.md) mit einem neuen, leeren Zielpfad arbeiten. Die mitgelieferten Prüfroutinen benötigen keine ML-Pakete. Nur zum Wiederholen der Inferenz die oben genannte Laufzeitumgebung und die genannte Modellversion im Unterordner `qwen` des neuen Zielordners bereitstellen.

```sh
basis=output/forschung/programmauftrag-2025/r0
ziel="$basis/wiederholung"
verfahren=forschung/programmauftrag/r0/zweit/verfahren
python3 "$verfahren/export.py" "$ziel" --vorbereiten "$basis/lesebogen.csv" output/forschung/btw2025/programme
(cd "$ziel" && python3 codieren.py)
python3 "$verfahren/export.py" "$ziel"
```

Der letzte Aufruf schreibt `kontrolle.csv` und `signale.csv` in den lokalen Zielordner und zeigt die Prüfsummen. Nur die Codes in `signale.csv` sind für Git bestimmt. Der vollständige Export mit möglichen Fehlinterpretationen des Modells bleibt lokal. Eine abgebrochene Erfassung kann aus der lokalen JSONL-Datei fortgesetzt werden. Für eine neue unabhängige Erfassung immer mit einem neuen Ordner beginnen. Keine Originaltexte, leeren Bögen mit Volltext, Rohantworten oder Modellgewichte veröffentlichen.

## Protokoll des abgeschlossenen Kontrolllaufs

Nach 13.824 fertigen Einzelanfragen brach der letzte GPU-Block des lokalen Zusatzmodells wegen Speichermangels ab. Die letzten 58 längsten Textteile wurden aus demselben lokalen Eingangsstand nachgeholt. Für diese Fortsetzung wurde im Skript ausschließlich `completion_batch_size=48,prefill_batch_size=12` durch `completion_batch_size=6,prefill_batch_size=2` ersetzt. Die vorhandenen Einzelantworten wurden übersprungen. Die SHA-256-Prüfsumme der fortgesetzten Skriptfassung ist `c99b18c8136ddcaa67a75e7e77e6bb3db67fc8aa40e3049f1cc5dff41f6eefa4`. Der Export prüft, dass jede Textteilkennung genau eine Rohantwort hat.

| Stand | SHA-256 |
|---|---|
| Rohantworten, lokal | `7e9f42b9a0d887fb05892a16dd16429093b588e9db45c0932b513710f337440b` |
| Normierte Antworten, lokal | `35dbd4186000c91e18e49e8c925430e19c0b72c3350e5aa28b2e7a2781fd6b59` |
| Öffentliche Signale | `448d0a983b801ac98ebd92d60c6b0cc4d571a8c58b4ca082572c553611f0c5c6` |

**Auswahl der Nachkontrolle.** Aus den ersten 13.536 Antworten wählten wir alle Textteile aus, die weder A noch B als eigenständige Position werten, die in A keinen Verweis auf einen anderen Registereintrag haben und für die C mindestens eine Zeile mit lesbarer Positionsart liefert. Die Gruppen erhielten diese Originalstellen ohne die Modellantworten und konnten die Nachbarsätze nachlesen. Gruppe 1 las 831 Stellen von AfD, BSW und SPD, Gruppe 2 las 468 von FDP und Grünen, Gruppe 3 las 724 von Union und Linken. Jede Gruppe bestätigte die bearbeiteten Abschnitte blockweise und vermerkte mögliche Auslassungen einzeln. Für die übrigen 346 Antworten prüfte die Arbeitsleitung die 80 Stellen nach demselben Auswahlkriterium. Damit sind alle 2.103 maschinellen Hinweise dieser Auswahl erfasst. K bedeutet hier, dass bei der Sichtung kein zusätzlicher eigenständiger Vorschlag verblieb. Einzelgründe sind für die Verdachtsfälle dokumentiert. Das Feld „Leitung“ bezeichnet die KI, die den Abgleich koordiniert hat.

C übersieht Bezüge und deutet auch Bestandsaussagen als Absicht. Bei 217 Textteilen erreichte die Ausgabe die Längengrenze, 56 enthielten Formatfehler und 284 nicht zuordenbare Themen. Die Merkmale können gemeinsam auftreten. Bei allen 13.882 Textteilen sind die Signale erhalten, mögliche Fehlinterpretationen des Zusatzmodells bleiben von der Messung und den Schlichtungsvorschlägen getrennt.
