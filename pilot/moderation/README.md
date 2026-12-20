# D1 gemeinsam auszählen

[Issue #13](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/13) · [Leitfaden](../d1/leitfaden.md) · [Auswertung](../d1/README.md) · [Erzeugung und Übernahme](bogen.py) · [Gegenproben](../test_moderation.py)

Diese Offline-Seite ist **nur für die Moderation**. Sie dient der gemeinsamen Auszählung nach einer abgeschlossenen Runde. Den Teilnehmenden ausschließlich die in D1 vorgesehenen Materialien zeigen. Dieses Hilfsmittel verändert weder den Vergleich noch die Zusatzkarte, die Fragen oder die Bewertung. Bisher liegen keine echten Testantworten vor.

## Vor der Runde

Die Leitung klärt Freiwilligkeit, Zuständigkeiten und einen geschützten Arbeitsort einschließlich Browser-Downloadordner. Kein synchronisierter öffentlicher Ordner. Der Browser kann Dateinamen oder Formularzustände behalten. Das Formular verwendet keine Anfragen ans Netz, Cookies oder lokale Speicherschnittstellen. Beim Neuladen können Einträge verloren gehen. Keine Antworten einzelner Personen, Namen, Gesprächsnotizen oder Geräteangaben eintragen.

Die folgenden Befehle laufen im Projektstamm ab Python 3.9. `ORT` steht für ein eingerichtetes externes Verzeichnis. Ein vorhandenes Ziel wird nicht überschrieben. Die Seite ist eine einzelne HTML-Datei und funktioniert ohne Server. Die [Quellvorlage](vorlage.html) benötigt zuerst den passenden Plan.

```sh
: "${ORT:?Externes Arbeitsverzeichnis erforderlich}"
python3 -B pilot/moderation/bogen.py --bogen "$ORT/runde-1.html"
```

## Eintragen und nachprüfen

1. Erst nach fünf abgeschlossenen Teilnahmen die **Summen je Frage** von der gemeinsamen Strichliste übertragen. Vorher Monat und Material abgleichen. Abbrüche gesondert nach Leitfaden behandeln. Ausgelassene Fragen zählen zu den fünf Antworten.
2. Pro Aufgabe vier Anzahlen und die Entscheidung zur Nacharbeit eintragen. Das Formular zählt nur richtige Antworten ohne fachliche Hilfe für das Ziel. Bei Fehlern die beobachteten Muster je Frage einmal markieren. Bei weniger als vier richtigen Antworten ist Nacharbeit zwingend. Auch bei vier oder fünf kann die Leitung Nacharbeit verlangen.
3. Eine zweite Person gleicht die Angaben mit der Strichliste ab. Jede nachträgliche Änderung hebt die Bestätigung auf. Erst nach vollständiger Prüfung als JSON in die vereinbarte Ablage herunterladen. Ein Dateiname allein belegt keine Runde. Eine Kopie der geprüften Summen nach dem vorgesehenen Verfahren sichern.
4. Übernahme mit dem unveränderten [D1-Prüfer](../d1/pruefen.py) prüfen. Die Seite erteilt keine Freigabe. Der folgende Aufruf setzt den vorgeschlagenen Downloadnamen im Arbeitsverzeichnis voraus.

```sh
python3 -B pilot/moderation/bogen.py --uebernehmen "$ORT/D1-Runde-1.json" --ziel "$ORT/serie-1.json"
python3 -B pilot/d1/pruefen.py --daten "$ORT/serie-1.json" --json
```

## Nächste Gruppe vorbereiten

Der Bogen für die nächste Gruppe erhält nur Plan, Materialstand, Nummer, Monat der letzten Runde, Prüfsumme der bisherigen Serie und die Kennungen erforderlicher Änderungen. Frühere Antwortzahlen werden nicht übernommen. Die Prüfsumme bindet die logischen Daten nach sortierter JSON-Darstellung. Sie ersetzt keine Bestätigung der Beteiligten.

```sh
python3 -B pilot/moderation/bogen.py --bisher "$ORT/serie-1.json" --bogen "$ORT/runde-2.html"
python3 -B pilot/moderation/bogen.py --bisher "$ORT/serie-1.json" --uebernehmen "$ORT/D1-Runde-2.json" --ziel "$ORT/serie-2.json"
python3 -B pilot/d1/pruefen.py --daten "$ORT/serie-2.json" --json
```

Nach beschlossener Nacharbeit muss vor der Wiederholung die betroffene Datei neu versioniert und fachlich geprüft werden. Der Generator stoppt bei unverändertem Material. Die Moderation bestätigt die tatsächliche Umsetzung. Bei veränderten Fragen oder Bewertungsregeln beginnt eine neue Serie. Eine dritte Runde folgt demselben Verfahren mit dem zuletzt geprüften Stand. Ergebnisse und Originale bleiben außerhalb von GitHub. Rückschlüsse auch bei aggregierten Zahlen gesondert prüfen.

## Technische Probe

```sh
python3 -B -m unittest pilot.test_moderation
(cd pilot/c3 && npm ci --ignore-scripts)
node pilot/moderation/browser.cjs
```

Die [Browserprüfung](browser.cjs) verwendet die festgeschriebenen C3-Abhängigkeiten und lokal installiertes Chrome. Sie erzeugt im temporären Verzeichnis zwei rein technische Runden mit frei gewählten Summen, prüft die Datenübernahme, Tastaturbedienung und ausgewählte axe-Regeln und entfernt die Testdateien. Ein automatisierter Durchlauf belegt weder Verständlichkeit noch vollständige Barrierefreiheit.
