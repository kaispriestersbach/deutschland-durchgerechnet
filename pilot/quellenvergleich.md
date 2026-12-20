# Was ändert sich, wenn wir weitere Dokumente heranziehen?

Die [Programmsichtung A2](a2/README.md) nutzt für jede Partei die Langfassung des Wahlprogramms. Eine Leermeldung gilt nur für die dort untersuchte Frage und Fassung. Andere Veröffentlichungen derselben Partei können mehr enthalten. Das lässt sich an einem Zusatzdokument prüfen, ohne die sieben Hauptprogramme ungleich zu behandeln.

## Eine Kontrolle der Dokumentauswahl

Die FDP [stellte das beschlossene Programm am 18. Dezember 2024 vor](https://www.fdp.de/ambitioniertes-und-zukunftsgewandtes-wahlprogramm) und kündigte weitere Beratungen an. Der Bundesvorstand [ergänzte den Text am 13. Januar 2025](https://www.fdp.de/beschluss/beschluss-des-bundesvorstandes-ergaenzende-beschluesse-zum-bundestagswahlprogramm-2025). Der [Wahlaufruf des Parteitags vom 9. Februar](https://www.fdp.de/beschluss/beschluss-des-ausserordentlichen-bundesparteitages-der-fdp-wahlaufruf-der-freien) ist wiederum ein anderes Dokument. Für die Gegenprobe vergleichen wir nur das Hauptprogramm mit der ausdrücklich als Ergänzung bezeichneten Fassung. Alle Seiten zählen ab der ersten PDF-Seite.

| Frage | Langfassung | Ergänzung | Konsequenz für die Messung |
|---|---|---|---|
| Welcher Lohn wird ausgezahlt? | [S. 18](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=18) behandelt die Kommission und die Vereinfachung der Dokumentation. | [S. 15](https://www.fdp.de/sites/default/files/2025-01/2025-01-13_ergaenzende-beschluesse-zum-bundestagswahlprogramm-2025.pdf#page=15) konkretisiert den Zeitpunkt der Dokumentation und die Zuständigkeit für die Aufzeichnung. | Eine Aufzeichnungsregel liefert keinen Stundensatz. Die tatsächlich bezahlte Zeit braucht einen eigenen Nachweis. |
| Welche Schicht ist abgedeckt? | [S. 7](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=7) und [S. 31](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=31) behandeln Verlässlichkeit und betriebliche Betreuung. | [S. 51](https://www.fdp.de/sites/default/files/2025-01/2025-01-13_ergaenzende-beschluesse-zum-bundestagswahlprogramm-2025.pdf#page=51) nennt Eltern im Schichtdienst ausdrücklich als Zielgruppe für flexiblere Zeiten. | Die Zielgruppe wird präziser. Ohne Schichtplan, Weg, Zuteilung und tatsächliche Öffnung bleibt der Minutengewinn offen. |
| Wie verändert ein Zusatzverdienst das Wohngeld? | [S. 20](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=20) und [S. 44](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=44) betreffen Hinzuverdienst und Abstimmung der Leistungen. | [S. 27](https://www.fdp.de/sites/default/files/2025-01/2025-01-13_ergaenzende-beschluesse-zum-bundestagswahlprogramm-2025.pdf#page=27) und [S. 82](https://www.fdp.de/sites/default/files/2025-01/2025-01-13_ergaenzende-beschluesse-zum-bundestagswahlprogramm-2025.pdf#page=82) beschreiben das Zusammenwirken mit anderen Leistungen. | Für eine Differenzrechnung fehlen in den geprüften Passagen ein vollständiger Tarif und die Anrechnungsschritte. |

Diese Gegenprobe beschreibt die Auswahl der Dokumente. Sie ergänzt weder die 21 Felder um eine achte Quelle für den Vergleich noch die Stimmen der unabhängigen Prüfpersonen. Soll die Auswahl erweitert werden, sind **vor** einer Neuauswertung für alle sieben Programme dieselben Dokumentarten, die Suche, der Informationsschluss und der Umgang mit Widersprüchen festzulegen. Eine geänderte Auswahl braucht eine eigene Version.

## Fundstellen erneut prüfen

Die Langfassung liegt im [Register](a2/register.json). Die ergänzende [PDF-Datei mit 102 Seiten](https://www.fdp.de/sites/default/files/2025-01/2025-01-13_ergaenzende-beschluesse-zum-bundestagswahlprogramm-2025.pdf) wurde am 20.12.2026 separat abgerufen. Ihr SHA-256-Wert lautet `dabc560b32611172329040a34e8781cedf0647cbadba03752e779797ce67f51a`. Beschlussdatum, Erstellungsdatum der PDF-Datei (21.01.2025 laut Metadaten) und Abrufdatum haben verschiedene Bedeutungen. Die heutige Prüfsumme belegt für sich genommen keine identische Datei am 22.02.2025.

Die PDF-Dateien außerhalb der Git-Historie aufbewahren. Beispiel für die Ortskontrolle mit Poppler nach Abgleich der Prüfsumme im Ablageordner der Ergänzung.

```sh
shasum -a 256 fdp-erg.pdf
pdftotext -layout -f 51 -l 51 fdp-erg.pdf - | grep -i Schichtdienst
```
