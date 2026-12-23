# D2 · Kann eine zweite Person die Rechnung wiederholen?

[Auftrag #14](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/14) · [Prüfliste](bestand.json) · [Reproduktion](pruefen.py) · [Gegenproben](../test_d2.py)

**D2.2 ist eine interne technische Vorfassung.** Der [Quellstand mit C3.2](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/10fa69ad86354eedc069ea5fcc1d4b1e7b173637) enthält die Korrektur für nur einmal lesbare Jobdaten vom 23.12.2026. Die Angaben zum Lohn und die vier bisherigen Sollausgaben bleiben unverändert. Dafür benötigt man die aktuelle D2-Arbeitskopie oder das daraus gebaute Prüfpaket. Die [zwei moderierten D1-Runden](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/13) mit Menschen und der Nachtest ihrer Korrekturen fehlen. D-P ist gesperrt. Weder ein bestandener Test noch eine Prüfsumme erteilt die Freigabe.

## In einer leeren Umgebung wiederholen

Eine frische Arbeitskopie mit den D2-Werkzeugen und LF-Zeilenenden verwenden. Start im Projektstamm. Python 3.9 oder neuer mit Standardbibliothek genügt für die folgenden Schritte. Der Prüfer liest keine Git-Metadaten. Eine entpackte Arbeitskopie funktioniert ohne Netzwerk und ohne Git. Die Beispiele verwenden eine POSIX-Shell und ein neues temporäres Verzeichnis.

```sh
set -eu
ziel=$(mktemp -d)
python3 -B pilot/d2/pruefen.py
python3 -B -m unittest discover -s pilot -p test_d2.py
python3 -B pilot/d2/pruefen.py --json > "$ziel/bericht.json"
python3 -B pilot/d2/pruefen.py --paket "$ziel/d2.zip"
python3 -B pilot/d2/pruefen.py --vergleich "$ziel/d2.zip"
python3 -m zipfile -e "$ziel/d2.zip" "$ziel/kopie"
(
  cd "$ziel/kopie"
  python3 -B pilot/d2/pruefen.py --vergleich "$ziel/d2.zip"
  python3 -B pilot/b4/pruefen.py --csv > "$ziel/neu.csv"
  python3 -B pilot/b4/pruefen.py --json > "$ziel/neu.json"
  cmp ergebnisse/b4.csv "$ziel/neu.csv"
  cmp ergebnisse/b4.json "$ziel/neu.json"
  cmp ergebnisse/pruefbericht.json "$ziel/bericht.json"
)
```

Der Paketbefehl schreibt ausschließlich in eine neue Datei. Der Vergleich erzeugt die Bytes aus den lokalen, geprüften Quellen erneut. Ein abweichendes Archiv wird weder ausgepackt noch ausgeführt. Vor dem Öffnen einer erhaltenen Kopie die Herkunft über den getrennt dokumentierten Quellstand und den ZIP-Wert aus der eigenen Wiederholung prüfen. Prüfsummen allein beglaubigen keine Autorenschaft.

## Soll und Ist

| Kontrolle | Erwartung |
|---|---|
| Ausgewählte A1–C4-Tests einschließlich Übergaben | 114 erfolgreiche Tests in einem neuen Verzeichnis. Die D2-Gegenproben laufen separat. |
| [B4](../b4/README.md) | 24 konstruierte Haushalte, 58 zugeordnete B2-Einzelproben, fünf gesperrte RV-Fälle H08–H12. H21 enthält einen belegten Nullwert, H22 einen fehlenden Betrag samt Grund und Prüfschritt. |
| [C1](../c1/README.md) und [C4](../c4/README.md) | Vollständige JSON-Protokolle der Konten und Varianten. Die technische Probe umfasst auch Fehlversuche wie die doppelte Buchung. |
| [C3](../c3/README.md) | 20 vorab berechnete Einstellungen. Daten, Quellcode, Abhängigkeiten und lokale Einzeldatei sind jeweils gebunden. Der Browserlauf ist eine zusätzliche Prüfung. |

`ergebnisse/pruefbericht.json` nennt den Quellstand, die SHA-256-Werte der Eingaben, D2-Werkzeuge und vier Exporte sowie die verbleibenden Sperren. Die vier Ausgaben sind B4 in JSON und CSV sowie C1 und C4 in JSON. Die Prüfliste enthält die erwarteten Bytewerte als Prüfsummen. Eine fehlende oder veränderte Datei, ein gescheiterter Test oder ein anderer Export verhindert das Erzeugen eines neuen Pakets. Der Bericht enthält weder Laufzeiten noch Rechnernamen. Feste Reihenfolge, Zeitstempel, Dateimodus und unkomprimierte ZIP-Einträge erlauben einen bytegenauen Vergleich.

## Ergänzende Prüfungen

Diese Schritte benötigen zusätzlich installierte Werkzeuge und beim ersten Bezug der Pakete Netz. Die übergreifenden Ergebnisse und Auffälligkeiten werden im vollständigen Projekt unter `pilot/reproduktionsbericht.md` geführt. Separat aufbewahrte Browserartefakte sind kein Bestandteil des ZIP.

- **C3.2** behebt die Sprungziele zu Markdown-Zeilen durch die Quelltextansicht. Die Fußzeile übernimmt jetzt die geprüfte Datenfassung, der Browsertest kontrolliert die Übereinstimmung. [Browseraufbau und Kontrollen](../c3/README.md) mit Node 26, npm 11 und lokalem Chrome nachstellen. Im Ordner `pilot/c3` zuerst `npm ci --ignore-scripts --no-audit --no-fund`, danach `npm test` ausführen. Anschließend vom Projektstamm D2 erneut prüfen. Tastaturfokus, 320 Pixel Breite, alle Einstellungen, Rücksetzen, CSV gegen JSON und Druck einschließlich Quellen kontrollieren. Die erreichbaren externen Ziele separat online prüfen. Die lokale Browserprobe ersetzt keinen Test mit assistiven Technologien oder Testpersonen.
- **A4** verwendet [Python 3.12.16 mit uv.lock](../a4/README.md). Im Ordner `pilot/a4` zuerst `uv sync --locked` und dann `uv run --offline --locked python -m unittest discover -s tests` ausführen. Im Projektstamm folgt `uv run --offline --locked --project pilot/a4 python pilot/abgleich.py`.
- **B2** nutzt offline das archivierte Ergebnis. Für die Neuberechnung mit GETTSIM 1.4.0 eine neue Umgebung gemäß [P02](../../forschung/p02/README.md#probe-wiederholen) und den [B2-Livevergleich](../b2/README.md#wiederholen) verwenden. Die dort aufgeführten Abweichungen bleiben auch bei erfolgreicher Wiederholung bestehen.

## Daten und Änderungen

Nur die einzeln aufgelisteten Dateien, die vier D2-Werkzeuge einschließlich Manifest und die fünf erzeugten Dateien gelangen ins Paket. Der Testlauf arbeitet mit einer frischen Kopie der geprüften Dateien ohne Benutzerprofile, fremde Python-Module oder vorherige Ergebnisse. Die Paketbildung übernimmt keine Forschungsrohdaten, D1-Antworten, Testpersonenlisten, lokalen Protokolle, PDF-Dateien, Bildschirmfotos, Umgebungen oder Git-Historie. Öffentliche Literaturangaben enthalten die Namen der Autorinnen und Autoren. Die Positivliste ersetzt keine inhaltliche Datenschutzprüfung.

Bei einer Änderung zuerst die Ursache und den betroffenen Auftrag dokumentieren. Unabhängige Sollwerte und genaue Bezugsgrößen prüfen, die betroffenen Einzeltests wiederholen und erst danach den Gesamtbestand mit neuer Fassung prüfen. Quellen- und Ausgabewerte getrennt kontrollieren, jede Abweichung erklären und die neue Prüfliste samt Versionsbindung überprüfen lassen. Es gibt keinen Befehl zum automatischen Überschreiben des Sollstands.

Vor einer späteren Übergabe braucht es die anonymisierten D1-Befunde, eine Liste der daraus folgenden Korrekturen und deren Nachtests, erneute Browser-, Datenschutz- und Exportprüfungen, den endgültigen Quellstand und eine ausdrückliche Entscheidung zur Übergabe. Dafür eine gesonderte Fassung erstellen. Dieses Paket bleibt Vorarbeit.
