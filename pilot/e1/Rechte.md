# Eingang von Auskünften vorbereiten

[Grundlage E1](README.md) · [Lückenprüfung](rechte.py) · [Tests](../test_rechte.py)

Das Inventar führt 51 Felder aus zwölf Produkten. Bei 41 ist kein Zugang dokumentiert, bei drei ist er ungeklärt, sieben dienen nur als öffentliche Referenzen. Der Stand in E1 bleibt unverändert. Eine unverbindliche Auskunft zu einem Produkt oder zu einer neueren Welle belegt keine Erlaubnis zur Auswertung historischer Einzelverläufe.

Für einen leeren Satz im Projektstamm den folgenden Befehl mit Tagesdatum und einem neuen Ordner ausführen. Für die spätere Bearbeitung ausschließlich die zugelassene externe Ablage verwenden. Keine Verträge, personenbezogenen Angaben oder Rohdaten in die Dateien übernehmen. Nur interne Verweise auf getrennt verwahrte Unterlagen verwenden.

```sh
python3 -B -m pilot.e1.rechte --stichtag 2026-12-22 --ziel /tmp/e1-leer
```

1. In inventar.json Quelle, Welle, Datenfeld, Nutzungsbedingungen und Ersatzweg nachschlagen. Bei anderer Fassung eine eigene Prüfung veranlassen.
2. In eingabe.json die Belegverweise für Produkt und Feld ergänzen. Prüfdatum und nächstes Prüfdatum im Format JJJJ-MM-TT, fehlende Einträge als null. Bei Entscheidung sind `gesperrt`, `oeffentliche_referenz`, `beantragt` oder `zusage_dokumentiert` vorgesehen. Die letzten beiden bleiben bis zur gesonderten Prüfung offen. Auch bei einer Absage den Ersatzweg und das Verbot der Verknüpfung dokumentieren.
3. Mit zusätzlicher Option `--eingabe /externer/pfad/eingabe.json`, neuem Ziel und aktuellem Stichtag prüfen. luecken.json nennt fehlende Angaben und fällige Wiedervorlagen. Die Prüfung kontrolliert Struktur und Termine. Sie entscheidet niemals über Berechtigungen. Die gesonderten Anfragen zum [Rücktest 2015](../pruefungen/lohn2015/ruecktest/Arbeitsbogen.md) je Datensatz und Jahr ergänzen.
