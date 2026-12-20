# Vorarbeiten zum Pilotversuch

**Stand 20. Dezember 2026.** Was bleibt von einem höheren Stundenlohn übrig, wenn sich die Zahl der bezahlten Stunden ändert? Welche Betreuungszeit passt tatsächlich zur Schicht? Hier liegen die Testfälle und die Quellen, mit denen wir diese Fragen vorbereiten.

Die [Entscheidung über den Pilotversuch](../forschung/p12/README.md) steht aus. Die folgenden Unterlagen enthalten öffentlich prüfbare Quellenverweise und erfundene Beispiele. Eine bestandene Rechenprobe sagt nichts darüber aus, ob sich die Arbeitszeit der Eltern, die Lebenszufriedenheit oder die Entwicklung eines Kindes tatsächlich ändern.

| Arbeitsauftrag | Was sich prüfen lässt | Was noch fehlt |
|---|---|---|
| [A1 · Testdefinitionen](a1/README.md) | [Lohn](a1/lohn.md) im Januar 2027 und [Betreuung](a1/betreuung.md) in der Woche vom 6. bis 12. Juli 2026. Die [Handrechnungen](a1/referenzen.json) stehen vor der Implementierung fest. | Empirische Grenzen und Stichproben, Entscheidung über die tatsächliche Durchführung |
| [A2 · Wahlprogramme](a2/README.md) | Sieben Langfassungen, je drei ausgewählte Fragen zu Arbeit, Familie und Wohnen. Ein [Vergleich mit einem ergänzenden Beschluss](quellenvergleich.md) zeigt eine Grenze dieser Auswahl. | Zwei getrennte menschliche Sichtungen, gegebenenfalls Klärung abweichender Lesarten |
| [A3 · Datenbedarf](a3/README.md) | Öffentliche Dokumentation, Datenfelder und ihre Messgrenzen. Welche Beobachtungen würden wir brauchen? | Genehmigte Datenzugänge und Prüfung der wirklich gelieferten Fassungen |

## Die Unterlagen gemeinsam prüfen

Im Projektstamm mit Python ab 3.9 ausführen. Die folgenden Schritte brauchen weder Netzzugang noch die Original-PDFs noch Forschungsdaten.

```sh
python3 forschung/pruefen.py
python3 -m unittest discover -s forschung
python3 pilot/pruefen.py
python3 -m unittest discover -s pilot
python3 pilot/pruefen.py --json
```

Der [gemeinsame Abgleich](pruefen.py) hält den Informationsschluss am 22.02.2025, die Programmauswahl und die Messzeiträume zusammen. Die JSON-Ausgabe ordnet den beiden Hauptfragen die betroffenen Programmfelder und die benötigten Dateneingänge zu. Für jeden Eingang bleiben die Messgrenze und der mögliche Ersatz sichtbar. Der empirische Wert bleibt leer. Die Prüfsummen beziehen sich auf die Dateien der Zuordnung. Für die Volltexte gibt es einen getrennten [Quellenabgleich](a2/README.md).

Ein Beispiel für den Unterschied zwischen einer Messlücke und einer Null findet sich bei der [Betreuungszeit](a1/betreuung.md). Ist die Einrichtung am Mittwoch sicher geschlossen, fallen an diesem Tag alle sieben benötigten Stunden aus. Fehlt im früher beginnenden Betreuungsangebot die Meldung für Mittwoch, bleiben für die ganze Woche vier bis elf Stunden ungedeckt. Das ist eine Spannweite möglicher Werte. Beide Fälle brauchen unterschiedliche Einträge.

## Nachvollziehbarkeit und Grenzen

- [Forschungsauftrag](../forschung/p01/README.md) und [Prüfpaket](../forschung/p11/README.md) benennen Verantwortlichkeiten, offene Entscheidungen und Gegenproben. Änderungen daran sind getrennt zu versionieren.
- Die Zuordnung einer Textstelle ist ein Vorschlag. Keine der Handrechnungen setzt das gesamte Programm einer Partei um. [Politischer Beschluss, Vollzug und Bezug](../forschung/p08/README.md) sind getrennte Schritte.
- Nur frei weitergebbare Unterlagen ins Repository legen. Geschützte Einzelangaben und persönliche Prüfprotokolle gehören in die jeweils genehmigte Umgebung. Die lokal archivierten Wahlprogramme bleiben außerhalb der Git-Historie.
- Das Verzeichnis ist von der Projektwebsite ausgenommen. Die [historische ZEW-Demo](../demo.html) läuft unabhängig von diesen Vorarbeiten weiter.
