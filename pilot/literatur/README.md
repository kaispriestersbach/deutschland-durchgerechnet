# Welche Arbeiten hat die erste Suche übersehen?

[Suchplan vor dem Serienabruf](suchplan.md) · [P05](../../forschung/p05/README.md) · [B3](../b3/README.md) · [Auswertung](abgleich.py) · [Tests](../test_literatur.py)

**20.12.2026 · 580 zusätzliche Fundstellen zur Sichtung.** Die ursprünglichen 468 bleiben unverändert. Damit sind je Person 1.048 Einträge in zwei getrennten Listen zu prüfen. Einige beschreiben dieselbe Studie. Wie viele unabhängige Untersuchungen übrig bleiben, ist offen. Es liegen keine Erst- oder Zweitvoten vor.

## Auswahlfluss

Ausgangspunkte waren alle 14 vorläufigen Karten. Für zwölf verlinkte DOI wurden [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) und [OpenAlex](https://openalex.org/) abgefragt. Für Q38 und N06 fehlt in den Karten ein DOI-Link. Bei diesen beiden Berichten muss die Suche über die Literaturverzeichnisse und die Seiten der Herausgeber weitergehen. Ein fehlender Registertreffer sagt nichts über die Existenz einer Arbeit aus.

| Stufe | Ergebnis |
|---|---|
| Crossref | Zehn Registerantworten mit insgesamt 434 Referenzeinträgen. 300 enthalten DOI. Die übrigen 134 über die Originalverzeichnisse prüfen. Sie können schon in OpenAlex vorkommen. Für N02 und N03 meldete der Dienst HTTP 404. |
| OpenAlex rückwärts | 441 Zeilen aus den Referenzlisten (`cited_by`). Acht weitere IDs standen nur im Feld `referenced_works` der Ausgangsarbeiten. Alle acht nachgeschlagen. |
| OpenAlex vorwärts | 293 Zeilen zu zitierenden Arbeiten (`cites`). Die Summen der hinterlegten Zähler ergeben 335. Weder die Differenz noch der Zähler lässt sich als Zahl zusätzlicher Studien verwenden. |
| Zusammenführung | 300 + 441 + 8 + 293 = 1.042 Verweise. Bei 20 Schlüsseln fehlten Titel. Durch den [Nachschlag](titel.json) erhielten alle einen Titel und fünf OpenAlex-IDs einen DOI. Eine davon führte zum selben DOI wie Crossref, etwa bei [Z-0067](https://doi.org/10.1016/j.econlet.2026.112852). |
| Überschneidungen | 603 verschiedene Schlüssel, davon 70 nur mit OpenAlex-ID. 97 Schlüssel kommen bei mehreren Ausgangskarten vor. 23 DOI schon in der ersten Trefferliste, 580 übrige Schlüssel im Zusatzbogen. Die Ausgabe weist 24 Gruppen mit gleichem normalisiertem Titel in beiden Listen zur Versionsprüfung aus. |

Alle 24 Listen enthalten jeweils die von der konkreten Listenabfrage gemeldete Zeilenzahl. Die Zähler im Werkdatensatz weichen zum Teil davon ab, etwa [13 bei Q35](https://api.openalex.org/works/W4398230175) gegenüber [zehn gelieferten Zeilen](https://api.openalex.org/works?filter=cites:W4398230175&per_page=100&select=id,doi,title,publication_year) am Abrufdatum. Die Ursache ist offen. Auch null gelieferte Referenzen wie bei N03 bedeuten keine geprüfte Vollständigkeit. Die deutsch- und englischsprachige Repositoriumssuche und eine eigenständige internationale Suche bleiben getrennte Aufgaben. Erst nach fachlicher Auswahl die Zitationssuche für weitere eingeschlossene Arbeiten wiederholen.

## Was bei der Sichtung leicht verloren geht

Diese Beispiele wurden nach der Abfrage gezielt betrachtet. Die Erstprüfenden erhalten vor ihren Entscheidungen nur die leeren Bögen und das Auswahlprotokoll. Einblick in diese Hinweise vorher dokumentieren. Alle Parameter bleiben leer.

- **Fassungen.** Bei Q35 führt W03-006 zum [Arbeitspapier](https://docs.iza.org/dp17575.pdf), Z-0360 zur [Zeitschriftenfassung](https://doi.org/10.1515/ger-2025-0062). Der [Verlagsanhang](https://www.degruyterbrill.com/document/doi/10.1515/ger-2025-0062/downloadAsset/suppl/j_ger-2025-0062_suppl_001.pdf) lieferte beim Kontrollabruf HTTP 202 mit leerem Inhalt. C1 bleibt offen, B1 der Vorfassung separat behandeln. Für Q26 bleibt der Abgleich der [Endfassung](https://doi.org/10.1111/labr.12117) mit der [IAB-Fassung](https://doku.iab.de/discussionpapers/2016/dp1516.pdf) offen. Bibliothekszugang klären. Bei den [B3-Ergänzungen](../b3/ergaenzungen.json) trifft HL auf EL-130 und BA auf Z-0361. Wiederfunde liefern keine weitere Replikation.
- **Betreuung.** [Z-0034, Abschnitte 3–4, Tabelle 1 und Anhang](https://link.springer.com/article/10.1007/s10902-024-00819-7) erschien online am 30.12.2024. Die Untersuchung vergleicht im IAB-HOPP die Lebenszufriedenheit von 4.006 Befragten im Mai und Juni 2020. Die Gruppen unterscheiden sich darin, ob im jeweiligen Bundesland bereits alle Kinder zumindest teilweise in Schule oder Betreuung zurückkehren konnten. Im Modell mit Dreifachdifferenzen auf der Skala 0–10 ist der Durchschnittseffekt für Eltern statistisch nicht gesichert. Für Mütter liegt die Schätzung bei rund +0,38 Punkten (10-Prozent-Niveau), für Väter ist sie negativ und unpräzise. Beim Ausschluss systemrelevanter Berufe verändert sich auch das Ergebnis für Väter. Getrennte Signifikanztests allein belegen keinen Gruppenunterschied. Pandemie, Schulöffnungen und gleichzeitige Lockerungen begrenzen die Übertragung. Die Studie misst keine zusätzlich nutzbaren Kita-Minuten nach sechs Monaten.
- **Lohn.** [Z-0130, Verlagszusammenfassung](https://www.sciencedirect.com/science/article/pii/S0277953625003946) untersucht 87 Länder im Gallup World Poll 2009–2020. Zufriedenheit mit dem Lebensstandard, Tageserleben und selbstberichtete Gesundheit auseinanderhalten. Die Zeitschriftenfassung von 2025 erschien nach dem Informationsschluss vom 22.02.2025. Volltext, frühere Fassungen, Vergleichbarkeit des Vollzugs und mögliche Überschneidungen noch prüfen. Kein deutscher Effekt je Euro Mindestlohn.
- **Übersicht und Primärbefund.** [Z-0563, S. 9–15](https://www.econstor.eu/bitstream/10419/167194/1/ifo-dice-report-v13-y2015-i1-p09-15.pdf) vergleicht Forschung aus Kanada, den USA und Deutschland. Zuschuss, Zugangsbedingung und tatsächliches Angebot auseinanderhalten. Vor der Synthese die dort besprochenen Primärstudien mit den einzelnen Treffern vergleichen.

## Unabhängige Prüfung vorbereiten

Python ab 3.9 im Projektstamm. Für die Dateien einen neuen, geschützten Ordner außerhalb des Projekts verwenden. Die angegebenen Zieldateien müssen neu sein. CSV-Spalten beim Import als Text behandeln. Im Beispiel ist `SICHTUNG` der Pfad des Ordners.

```sh
set -C
: "${SICHTUNG:?Geschützten Ordner angeben}"
python3 -B pilot/literatur/abgleich.py > "$SICHTUNG/herkunft.json"
python3 -B pilot/literatur/abgleich.py --bogen > "$SICHTUNG/leer.csv"
python3 -B -m unittest pilot.test_literatur
```

Der Herkunftsnachweis bleibt bei der Koordination. Er nennt je Schlüssel die Kennung und jede Fundstelle als Karte, Quelle, Position ab eins, OpenAlex-ID, Titel und Jahr soweit vorhanden. `referenzen` bezeichnet eine nur im Ausgangsdatensatz sichtbare ID. Bei diesen acht Zeilen die DOI-Zuordnung zusätzlich in `titel.json` prüfen. DOI werden kleingeschrieben und Resolver-Präfixe entfernt. Gleicher Titel ist nur ein Hinweis. Eine neue DOI-Fassung derselben Arbeit bleibt in der Sichtung. Erst im Volltext Datensatz, Erhebungswellen, Teilstichproben und Zielgrößen auf Überschneidung prüfen. Ohne geklärte Abhängigkeit keine gemeinsame Effektschätzung.

A und B erhalten getrennte Kopien von `leer.csv`. Die [P05-Regeln für Erstvoten, Volltexte und D](../../forschung/p05/volltext.md) gelten auch hier. Nur die Befehle ändern sich. Unterlagen mit `Z-` und `ZB` separat halten. Bei offenen Fällen keine abschließende Auswahl treffen.

```sh
python3 -B pilot/literatur/abgleich.py --titel "$SICHTUNG/A.csv" "$SICHTUNG/B.csv"
```

Bei Konflikten `--titel-d "$SICHTUNG/D.csv"` ergänzen. Mit `--bogen` zunächst die Berichtsliste erzeugen, die genaue Fassung je Bericht ergänzen. Mit `--berichte "$SICHTUNG/berichte.csv" --bogen` die leere Volltextvorlage erzeugen. Danach statt `--bogen` die Option `--volltexte "$SICHTUNG/VA.csv" "$SICHTUNG/VB.csv"` und bei Bedarf `--volltext-d "$SICHTUNG/VD.csv"` verwenden. Unterschiedliche Begründungen bei gleichem Votum manuell prüfen. Zum Schluss beide Suchläufe über die Studienfamilien gemeinsam abgleichen. Das Programm prüft keine Unabhängigkeit.

## Datenstand

Die Offline-Auswertung verwendet die 14 [gekürzten Registerantworten](metadaten/Q25.json) und [Titelnachträge](titel.json). Abfrageadresse, HTTP-Status und SHA-256 beziehen sich auf die ursprüngliche Antwort vor der Kürzung. Keine Abstracts oder Volltexte archiviert. Die Prüfsummen allein erlauben keine Rekonstruktion des Rohmaterials. Die Ergänzung um 20 Einzelnachschläge erfolgte nach Kenntnis der Lücken, ohne weitere Zitationsstufe. [Planrevision](https://github.com/kaispriestersbach/deutschland-durchgerechnet/commit/979c12c0a6f4143efec75cd5237c1f15a5b7c22b).

Für einen neuen Abruf mit Netz und curl in einem eigenen Arbeitsordner vom Projektstamm aus `python3 -B pilot/literatur/abruf.py /neuer/pfad/metadaten` und danach `python3 -B pilot/literatur/nachschlagen.py /neuer/pfad/metadaten /neuer/pfad/titel.json` ausführen. Neue Daten getrennt versionieren. Die laufenden Nummern hängen von der jeweiligen sortierten Schlüsselmenge ab. Voten niemals anhand der Nummer allein zwischen Fassungen übertragen.
