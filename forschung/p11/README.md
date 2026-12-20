# P11 · Externe Prüfung des Forschungsdesigns

Fassung 1 vom 20.12.2026 · [Auftrag #41](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/41) · Projektwoche 10

**Ungeprüft.** Es gibt weder eine bestätigte externe Besetzung noch eine Unabhängigkeitserklärung oder ein Fachvotum. Die fünf technischen Gegenproben lassen sich wiederholen. Wer das Design verantwortet, kann damit keine Aussage freigeben. Die spätere Prüfung der Software in D-P bleibt separat.

## Übergabe und Wiederholung

L stellt U den unveränderten Projektstand mit [Manifest](paket.json) bereit. Beide halten die vollständige Git-Revision und die Kennung `paket_sha256` im [Prüfbogen](votum.md) fest. Die Git-Revision steht außerhalb des Manifests, weil das Manifest selbst zu dieser Revision gehört. Die Rollen bezeichnen fachliche Zuständigkeiten gemäß [P01](../p01/README.md), keine bestätigten Personen. T bereitet das Material vor. Eine KI kann weder U noch andere menschliche Rollen übernehmen.

| Arbeitsschritt für U | Unterlagen und Leitfrage |
|---|---|
| 1 · Auftrag und Daten | [P01](../p01/protokoll.md), [P02](../p02/modelle.json), [P03](../p03/katalog.json). Welche Vergleiche scheitern an Auswahl, Nutzungsrecht, Datenstand oder Beobachtungseinheit? |
| 2 · Ziele und Studien | [P04](../p04/README.md), [P05](../p05/README.md). Je einen Befund zu [Lohn](../p05/lohn.json) und [Betreuung](../p05/betreuung.json) im Original samt Nullbefunden, Unsicherheit und Übertragbarkeit prüfen. Fehlende Volltexte kennzeichnen. |
| 3 · Kausalität und Messung | [P06](../p06/diagramme.md), [P07](../p07/messblaetter.json). Welche Drittwirkung, Selektion oder fehlende Messung kippt die Aussage? |
| 4 · Durchführung und Modelle | [P08](../p08/umsetzung.json), [P09](../p09/vertrag.json). Lassen sich Zuständigkeiten, Zeitplan, Personal, Finanzierung und Gegenbuchungen unabhängig rekonstruieren? |
| 5 · Prüfkriterien und Urteil | [P10](../p10/matrix.json). Testdaten von Entwicklung trennen, Toleranzen vor Kenntnis des Ergebnisses bewerten, Gegenproben selbst rechnen und weitere Einwände protokollieren. |

Die fünf Prüftage sind eine Aufwandsschätzung. Reicht die Zeit nicht aus, nennt U die ungeprüften Bereiche. Forschungsfrage, [Plan](../../konzept/Phase-0.md), Quellennachweise und weitere Protokolle stehen ebenfalls im Manifest. Für Studien sind die Nachweise und Auswertungen enthalten. Externe Volltexte, geschützte Einzelangaben, persönliche Unterlagen und Testprotokolle sind ausgeschlossen.

Im Projektstamm mit Python ab 3.9 und Standardbibliothek ausführen. Für die eigenen Rechnungen zuerst die Eingaben lesen und die erwarteten Ergebnisse im Prüfbogen festhalten.

```sh
python3 forschung/p11/pruefen.py
python3 forschung/p11/pruefen.py --gegenproben
python3 -m unittest discover -s forschung -p 'test_p11.py'
```

Der erste Aufruf vergleicht alle vorgesehenen Dateien und den offenen Prüfstatus. Der zweite zeigt zusätzlich den abzugrenzenden Studienbefund, ohne den Paketstand zu prüfen. Die Tests bauen gezielt Fehler ein. Bei Abweichung die Übergabe anhalten und den ursprünglichen Stand prüfen.

Nur bei der Vorbereitung einer neuen Übergabe erzeugt T mit `python3 forschung/p11/pruefen.py --einfrieren` das Manifest. Vorher Änderungen und Dateiauswahl in [pruefen.py](pruefen.py) prüfen, bei Fortschreibung Fassung und Datum anpassen. Frühere Stände bleiben über Git erhalten. Jede Datei trägt die Paketfassung, ihre zuständige Rolle und als eigene Versionskennung SHA-256 der Originalbytes. Die Paketkennung ist SHA-256 des Manifests ohne das Feld `paket_sha256`, kodiert als UTF-8-JSON mit sortierten Schlüsseln, ohne zusätzliche Leerzeichen oder ASCII-Escapes. Sie dient dem Versionsvergleich. Für den Herkunftsnachweis braucht U die separat von L bestätigte Kennung.

## Was die technischen Gegenproben belegen

| Fall | Eingriff und Sollantwort |
|---|---|
| G1 · Stellenverlust | Drei Ausgangspersonen bleiben nach zwölf Monaten im Nenner. P04 liefert 150.000 Cent, bei belegtem Jobverlust ohne jeden Verdienst 0 und bei Kontaktverlust einen fehlenden Wert. Aus dem Stellenverlust allein folgt kein Nullverdienst. Ein Mittelwert der erreichbaren Personen beantwortet die Ausgangsfrage nicht. |
| G2 · Abwerbung | P09 weist im sechsten Monat statt 0 und 4 besetzbaren Plätzen nun 12 und 0 aus. Bei 20 Zusagen begrenzt P06 den Zuwachs beider Orte auf 8. Vier betroffene Kinder im Nachbarort verlieren zusammen 1.200 passende Minuten pro Woche. Die Bilanz bezieht sich ausschließlich auf die synthetischen Testannahmen. |
| G3 · Eltern und Kinder | Die [Studie Q27](https://doi.org/10.1007/s10680-019-09526-z) betrifft die Lebenszufriedenheit von Eltern. Die Probe zeigt unter S1 den ursprünglichen Schätzer mit Unsicherheit und Geltungsgrenze. Sie blockiert die Übernahme für K1 und K3. Auch S1 bleibt für eine Simulation gesperrt. Die Textausgabe ist ein Muster für die spätere Anzeige. |
| G4 · Nachträgliches Wissen | Die [SOEP-Fassung v40](https://www.diw.de/en/diw_01.c.965286.en/nachrichten/soep-core-daten_1984___2023__v40__ab_jetzt_erhaeltlich.html) vom 27.06.2025 gehört selbst für frühere Wellen ausschließlich in die spätere Gegenprüfung. P01 setzt den historischen Schluss auf den 22.02.2025. Ohne Veröffentlichungsdatum bleibt der Eingang ungeklärt und gesperrt. |
| G5 · Parteiname | Eine fiktive Karte mit 6.000 bezahlten Minuten und 1.350 bzw. 1.500 Cent Stundenlohn durchläuft die Rechnung anonym und mit jedem der sieben Namen aus P01. Beim Rechnen entfällt der Name. Regel, Status »nur Rechentest« und Differenz von 15.000 Cent müssen gleich bleiben. Die Karte schreibt keiner Partei eine Forderung zu. |

Für G5 lässt U zusätzlich denselben Text verdeckt und mit vertauschten Namen durch A und B getrennt kodieren. U vergleicht Auslegung, Behandlung von Mehrdeutigkeit, Belegstufe und Ausgabe vor der Aufdeckung. Abweichungen sperren die Zuschreibung bis zur Klärung durch D und erneuten Prüfung. Dieser menschliche Vergleich steht aus. Die Gegenproben prüfen einzelne Mechanismen. Sie liefern keine empirische Validierung oder allgemeine Aussage über Unparteilichkeit.

## Konsequenzen für P12

Vor Beginn erklärt U mögliche Bindungen. L und U wenden die [Befangenheitsregeln](../p01/README.md) auch auf Vertretungen an. Ungeklärte Bindungen, fehlende Prüfung oder fehlender Zugang bleiben als solche sichtbar. Betroffene Personen treten zurück und unabhängiger Ersatz wiederholt die Schritte.

- **Kritisch** bedeutet, dass die Aussage falsch zugeordnet, unzulässig oder nicht tragfähig sein kann. Sie bleibt bis zur Korrektur und Nachprüfung durch eine andere unbeteiligte Fachperson gesperrt.
- **Erheblich** bedeutet, dass eine klar bezeichnete Einschränkung nötig ist. U muss den verbleibenden Bereich begründen. Außerhalb davon bleibt die Aussage gesperrt.
- **Hinweis** betrifft die Nachvollziehbarkeit ohne erkennbaren Einfluss auf das Urteil. Korrektur und Frist trotzdem festhalten.

U legt Befunde, Fristen, Gegenstimmen und Nachprüfung je Aussage vor. L entscheidet getrennt in P12. Ein neuer Prüfstand verlangt ein neues Paket mit Bezug zur Vorfassung und zu allen betroffenen Befunden. Diese Fassung besitzt keinen automatischen Freigabepfad.

## Paket für eine getrennte Arbeitsumgebung erzeugen

Aus dem Projektstamm in eine neue Datei exportieren. Das [Exportprogramm](export.py) vergleicht den lokalen Stand vor der Ausgabe mit dem Paketverzeichnis. Es enthält nur die aufgeführten Dateien und das Verzeichnis selbst. Sortierung, Zeitstempel und Dateirechte sind für die technische Wiederholbarkeit fest. Der Zeitstempel belegt keinen Prüftermin. Die zusätzliche SHA-256-Ausgabe bezieht sich auf das gesamte ZIP und unterscheidet sich von der Kennung des Inhalts.

```sh
python3 forschung/p11/export.py pruefung-p11.zip
```

Zum Prüfen in ein leeres Verzeichnis entpacken und von dort aus die folgenden Befehle ausführen. Die Prüfstelle gleicht die Kennung mit der getrennt festgehaltenen Übergabe ab. Die automatischen Prüfungen bleiben auch bei erfolgreicher Wiederholung technische Befunde. Der Export verschickt nichts.

```sh
python3 forschung/p11/pruefen.py
python3 -m unittest discover -s forschung
```
