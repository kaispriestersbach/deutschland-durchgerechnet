# D1 · Verstehen Menschen den Vergleich von Lohn und Kita?

[Auftrag #13](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/13) · [Leitfaden](leitfaden.md) · [Zusatzkarte](karte.md) · [Prüfplan](plan.json) · [Leere Erhebung](erhebung.json) · [Auswertung](pruefen.py)

**Stand 20.12.2026 · Keine Testrunde durchgeführt.** Es gibt keine Antworten, beobachteten Missverständnisse oder daraus abgeleiteten Änderungen. Die Materialfassung D1-01 ist für einen Test mit [C3.2](../c3/vergleich.html) vorbereitet. Der Leitfaden legt die Fragen und Bewertung vorab fest. Ziel je Frage in Runde zwei sind **mindestens vier richtige Antworten ohne Hilfe von fünf Personen**. Eine fehlende Runde bleibt offen. Eine Simulation oder ein bestandener Softwaretest zählt nicht als Teilnahme.

## Ablauf für die Moderation

| Schritt | Aufgabe | Ergebnis |
|---|---|---|
| Vorbereitung | Zwei voneinander getrennte Gruppen mit je fünf Erwachsenen vorsehen, in jeder Gruppe Menschen mit Betreuungsverantwortung. Auftrag und freiwillige Teilnahme klären. Materialstand und Bedienhilfen vorab prüfen. | Leerer Bogen, identischer Ausgangspunkt je Aufgabe |
| Runde 1 | Die sieben Aufgaben nach [Leitfaden](leitfaden.md) moderieren, ohne Lösungen vorzugeben. Ergebnisse nur pro Frage zählen. | Summen, beobachtete Fehlerarten und beschlossene Nacharbeit |
| Überarbeitung | Betroffene Stellen ändern, Änderungen im Versionsverlauf mit Frage, Anlass und Prüfsumme dokumentieren. Frühere Fassung erhalten. | Neue Materialkennung bei jeder Änderung |
| Runde 2 | Mit fünf neuen Personen alle sieben Aufgaben wiederholen. Keine Antwort aus Runde 1 übernehmen. | Richtige Antworten ohne Hilfe pro Frage ausweisen |
| Erneute Prüfung | Sobald eine Frage unter vier liegt oder die Leitung weiteren Änderungsbedarf sieht, die Freigabe zurückstellen. Nach der Korrektur nochmals alle Fragen mit fünf neuen Personen prüfen. | Vorherige Ergebnisse bleiben neben dem erneuten Test sichtbar |

Die erste Runde dient der Fehlersuche. Auch bei fünf richtigen Antworten auf jede Frage ist die zweite Runde erforderlich. Sechs perfekte Fragen gleichen eine einzelne Frage mit drei von fünf richtigen Antworten nicht aus. Das Ziel ist eine interne Verständlichkeitsprüfung. Die kleine Auswahl liefert keine repräsentative Erfolgsquote. Auch wenn alle Aufgaben gelingen, entscheiden die zuständigen Menschen gesondert über das weitere Vorgehen.

## Was wird getestet?

1. Bruttobetrag und Zuwachs im Januar 2027 auseinanderhalten.
2. Fünf Stunden mögliche Entlastung in der Modellwoche der Verwandten zuordnen. Kein doppelter Zeitgewinn für die Mutter.
3. Zehn zusätzliche Arbeitsstunden als gewählte Annahme erkennen.
4. Eine berechnete Nulldifferenz von einer unbekannten Änderung des Arbeitsdrucks unterscheiden.
5. Die frühere Untersuchung zur Lebenszufriedenheit der Eltern von der Entwicklung des Kindes trennen.
6. Die Veränderung von −75 bis +300 Euro aus den wählbaren Stunden lesen. Aus der Anzahl der Varianten folgt keine Wahrscheinlichkeit.
7. Einen Zielwert und ein Verfahren zur Lohnfindung unterscheiden. Die neutrale [Zusatzkarte](karte.md) beruht auf dem [Prüfpaar aus C2](../c2/README.md). C3 zeigt keine Parteiprogramme. Frage 7 prüft daher den Umgang mit einem zusätzlichen Text. Sie belegt keine Verständlichkeit eines Parteivergleichs auf dem Bildschirm.

## Auswertung ohne Einzelprofile

Im Projektstamm mit Python ab 3.9 ausführen. Die Standardprüfung benötigt weder Netz noch personenbezogene Daten.

```sh
python3 pilot/d1/pruefen.py --json
python3 -m unittest discover -s pilot -p 'test_d1.py'
```

Der [Prüfplan](plan.json) enthält die zugelassenen Materialien mit SHA-256 der Originaldateien sowie je Frage mögliche Fehlercodes und einen Korrekturvorschlag. Die Vorschläge sind noch keine Befunde. Der Prüfer gleicht die Dateien mit der aktuellen Materialfassung ab und kontrolliert die Rechenbeispiele gegen die C3-Daten. Die folgenden Befehle schreiben **leere Vorlagen** außerhalb des Projekts. Ausgefüllte, gemeinsam geprüfte Fassungen unter dem jeweils neuen Namen aufbewahren. Alte Dateien nicht überschreiben.

```sh
python3 pilot/d1/pruefen.py --vorlage > "$HOME/d1-1-vorlage.json"
python3 pilot/d1/pruefen.py --daten "$HOME/d1-1.json" --json
python3 pilot/d1/pruefen.py --daten "$HOME/d1-1.json" --vorlage > "$HOME/d1-2-vorlage.json"
python3 pilot/d1/pruefen.py --daten "$HOME/d1-2.json" --json
```

Die Vorlagenfunktion hängt eine neue Runde an die bisherige geprüfte Reihe an. Für eine Wiederholung denselben Ablauf mit der letzten vollständigen Reihe verwenden.

- **Rundenkopf** · Monat als `JJJJ-MM`, Zahl der Teilnehmenden, Bestätigung einer neuen Gruppe, vertretener Betreuungsverantwortung und kontrollierter Summen. Die Kennung unter `material` muss der tatsächlich gezeigten Fassung entsprechen. Der Prüfer kann diese Angaben nicht unabhängig bestätigen.
- **Antworten** · Pro Frage die vier ganzen Anzahlen `richtig`, `hilfe`, `falsch` und `ausgelassen` eintragen. Ihre Summe muss fünf sein. Nur die erste Kategorie zählt zum Ziel. Zu falschen Antworten unter `muster` jeden beobachteten Code genau einmal eintragen. Wenn kein vorgesehener Code passt, `sonstiges` verwenden. Keine Freitexte, Zitate, Personendaten, Untergruppen oder Antwortfolgen speichern.
- **Korrektur** · Pro Frage bedeutet `nacharbeit: true`, dass die im Plan bezeichnete Änderung erforderlich ist. Unter vier richtigen Antworten ist diese Angabe zwingend. Für eine andere Abhilfe den geänderten Korrekturauftrag separat datieren und die frühere Fassung erhalten. Nur mit prüfbarer Begründung und tatsächlich veränderter Oberfläche oder Zusatzkarte erneut testen.
- **Versionierung** · Vor einer neuen Runde eine geänderte Fassung unter neuer Kennung in `staende` ergänzen, frühere Kennungen erhalten und `aktuell` setzen. Die konkrete Änderung mit Bezug zum Fehler im Versionsverlauf dokumentieren. Wenn die Vorgängerrunde Korrekturen erforderte, deren Fragenkennungen unter `umgesetzt` angeben. Der Prüfer verlangt für `verfahren` eine neue Zusatzkarte und für andere Aufgaben eine geänderte HTML-Datei. Geänderte Bytes allein belegen keine erfolgreiche Korrektur.
- **Weitergabe** · Die Ausgabe je Runde enthält nur Materialkennung, Monat, Summen, Fehlerarten, umgesetzte Aufträge und Handlungsbedarf. Vor einer Übernahme ins Repository Aggregation und mögliche Rückschlüsse gesondert prüfen. Bis dahin bleibt die eingecheckte Erhebung leer. Geänderte Fragen oder Bewertungsregeln erfordern eine neue Leitfadenfassung und getrennte Testserie.

Die [Negativtests](../test_d1.py) verwenden nur kurzzeitig im Arbeitsspeicher gebildete Zahlen. Sie prüfen für jede Frage einzeln die Sperre bei drei von fünf, eine Wiederholung nach geändertem Material sowie fehlende, widersprüchliche und unzulässige Eingaben. Sie verändern die Erhebung nicht.
