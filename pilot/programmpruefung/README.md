# Zwei Sichtungen und ein getrenntes Urteil bei Dissens

[Arbeit und Betreuung #2](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/2) · [Drei Themen #10](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/10) · [Abgabe](sichtung.py) · [Vergleich und Schlichtung](pruefen.py) · [Gegenproben](../test_programmpruefung.py)

**Arbeitsstand vom 20.12.2026.** A und B können zunächst je 14 Bewertungen für Arbeit und Betreuung getrennt abgeben. Später kommen je sieben für Wohnen dazu. Wer schon den vollständigen [C2-Bogen](../c2/README.md) verwendet hat, kann stattdessen beide vollständigen Abgaben einlesen. Die Verfahren schließen einander aus. Die Prüfungen zählen die vorliegenden Felder. Sie bestätigen weder eine unabhängige Tätigkeit noch die inhaltliche Richtigkeit. Bisher liegen keine menschlichen Voten vor.

## Aufgaben der Leitung vor Beginn

Die [Rollen und Interessen](../../forschung/p01/README.md) und die geschützte Ablage müssen geklärt sein. Die Leitung entscheidet, welche früheren Prüfungen anrechenbar sind. Dazu je Person Unabhängigkeit, Auftrag, Frage, Felder, Quellenfassung und unveränderte Erstabgabe belegen. Bloß verschiedene Kürzel reichen nicht. Bei einer Vertretung deren Aufgabe und Prüfung getrennt dokumentieren. Eine abweichende Besetzung wird in der zweistufigen Variante nicht automatisch zusammengeführt.

A und B erhalten nur die eigenen leeren Bögen und die Originalprogramme. Die Auftragsfragen und Bewertungsregeln stehen in der [neutralen Anleitung](anleitung.md). Die Entwürfe im öffentlichen Register und die Antworten der anderen Person nicht mitliefern. Vorwissen einzeln dokumentieren. Die [Probe mit vertauschten Namen](../designpruefung/README.md) ist eine eigene Aufgabe und kann für keine Originalbewertung angerechnet werden.

## Lokaler Ablauf

Python ab 3.9 im Projektstamm. Die Befehle setzen den Pfad zur genehmigten Ablage in `ORT` voraus. `PDF` bezeichnet den Ordner der sieben archivierten Originale. Es werden keine PDFs heruntergeladen. Die erste Prüfung vergleicht Dateilängen und SHA-256 mit [A2](../a2/register.json). Sie belegt keine Erstverfügbarkeit am 22.02.2025. Prüfergebnis vor der Übergabe getrennt festhalten. Pro Fassung das passende Original aushändigen und am Arbeitsort erneut prüfen.

```sh
: "${ORT:?Externe Ablage erforderlich}" "${PDF:?PDF-Verzeichnis erforderlich}"
python3 -B pilot/programmpruefung/pruefen.py --originale "$PDF"
python3 -B pilot/programmpruefung/pruefen.py --vorlagen "$ORT/leer"
python3 -B -m unittest pilot.test_programmpruefung
```

Der Export erzeugt in einem neuen Ordner je ein Verzeichnis A und B mit je einer Datei für die ersten 14 Felder und einer für Wohnen. Die Trennung von Zugriffsrechten und der Übermittlungsweg müssen außerhalb des Programms sichergestellt werden. A und B sichern datierte Originalabgaben getrennt **vor** jedem Abgleich. Nur Kopien bearbeiten. Originale, Antworten, Zeitstempel, Prüfsummen, Berichte und Schlichtungsunterlagen verbleiben im geschützten Bereich. Kein Hochladen in GitHub.

### Erstabgaben auswerten

Die folgenden Beispiele verwenden als Dateinamen die jeweilige Rolle und das Thema. Abgaben getrennt sichern und erst nach vollständiger Abgabe beider Personen zusammenführen. Der Bericht mit 14 Feldern lässt die sieben Felder zum Wohnen ausdrücklich aus.

```sh
python3 -B pilot/programmpruefung/pruefen.py --a2 "$ORT/A-a2.json" "$ORT/B-a2.json"
```

Bei einer Abweichung die gleiche Prüfung mit `--auftrag-d "$ORT/D-a2-leer.json"` wiederholen. Gibt es keine Abweichungen, wird kein Auftrag erzeugt. Wenn A und B schon den gesamten C2-Bogen ausgefüllt haben, stattdessen `--gesamt "$ORT/A.json" "$ORT/B.json"` verwenden. Dieser Weg braucht keine weiteren Bewertungen zum Wohnen.

### Eine dritte Person einschalten

Die zuständige dritte Person D erhält nur die Streitfälle, je beide unveränderten Lesarten und die Originalprogramme. Jeder Unterschied im Wortlaut, in den Seiten, im Suchweg oder in der Kodierung bleibt zunächst ungeklärt. Auch ein gleicher Betrag kann bei verschiedenem Beginn oder unterschiedlichen Ausnahmen einen Dissens enthalten.

1. D trägt in einer eigenen Kopie Kürzel und Abgabezeit mit Zeitzone ein. Der Zeitpunkt darf nicht vor einer der beiden Abgaben liegen.
2. Pro betroffenem Feld den gesamten Block `spruch` bearbeiten. `urteil` ist `A`, `B` oder `ungeklärt`. Die Wahl bezieht sich auf eine vollständige Lesart. Eine Mischung oder neue Auslegung erfordert eine neue dokumentierte Fassung. Bis dahin bleibt das Feld ungeklärt.
3. Begründung, genaue Fundstelle oder dokumentierte Suche, Gegenstimme und Folgen für die Aussage jeweils als Text erfassen. Verbleibende Gegenstimmen zusammen mit den Originalvoten aufbewahren. Einen noch nicht geprüften Block vollständig leer lassen. Ein teilweise ausgefüllter Spruch wird zurückgewiesen.
4. Eine neue Datei für die datierte Entscheidung sichern. D darf keine Erstbewertung ändern. Schon eine Änderung der Originalbytes macht die Zuordnung zum vorigen Auftrag ungültig. Eine Prüfsumme bindet die Eingaben, bestätigt aber weder Identität noch tatsächlichen Abgabezeitpunkt.

```sh
python3 -B pilot/programmpruefung/pruefen.py --a2 "$ORT/A-a2.json" "$ORT/B-a2.json" --spruch "$ORT/D-a2.json"
```

### Wohnen ergänzen

```sh
python3 -B pilot/programmpruefung/pruefen.py --a2 "$ORT/A-a2.json" "$ORT/B-a2.json" \
  --wohnen "$ORT/A-wohnen.json" "$ORT/B-wohnen.json" --spruch-a2 "$ORT/D-a2.json"
```

Wenn es keinen früheren Spruch gibt, `--spruch-a2` weglassen. Die Wohnabgabe derselben Person muss mindestens so spät wie ihre Erstabgabe datiert sein. Vollständig dokumentierte Entscheidungen für A oder B bleiben als »Spruch vorgelegt« erhalten. Noch ungeklärte und neue Fälle gehen mit `--auftrag-d` an D. Bei der abschließenden Prüfung denselben Eingabesatz mit `--spruch` anstelle von `--auftrag-d` einsetzen. Der neue Auftrag bindet die vier Originalabgaben und gegebenenfalls den früheren Spruch.

**Interpretation.** Die Ausgabe nennt je Feld den Verfahrensstand und die abweichenden Merkmale. »Formal gleich« sagt nur, dass die Einträge übereinstimmen. »Spruch vorgelegt« bestätigt die Struktur des Schlichtungsdokuments. Gegenstimmen und Folgen bleiben bei der [Einzelentscheidung](../../forschung/p01/protokoll.md) zu prüfen. Aus `ungeklärt: []` folgt keine Freigabe. Die Ausgabe enthält keine zitierten Passagen, personengebundenen Kürzel oder ausgewählte Parteibeträge. Der [gesperrte C2-Stand](../c2/README.md) und frühere Prüfpakete bleiben unverändert.
