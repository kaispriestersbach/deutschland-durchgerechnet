# D-P · Leerer Bogen für die Implementierungsprüfung

Dieser Bogen gehört in eine geschützte Kopie außerhalb der Versionsgeschichte. Alle Felder sind offen. Nur bestellte unabhängige Fachpersonen geben ein Votum ab. [Prüftage und Schweregrade](README.md) gelten für die Implementierung. Das Designvotum P11 bleibt in seiner eigenen Akte.

## Vor der Einsicht

| Pflichtangabe | Eintrag |
|---|---|
| Auftrag, Umfang, Ausschlüsse, Auftraggeber, Zeitraum, Vergütung, Förderung und Bedingungen | |
| Kürzel U, Fachgebiet und Vertretung, frühere Mitarbeit, Beteiligungen und Abhängigkeiten | |
| Bindungen je mit Zeitraum, Auswirkung und Beleg, auch ausdrückliche Fehlanzeige | |
| Bewertung durch L und U, Rücktritt, Ersatz, erneute Prüfung | |
| D2-Übergabebeleg, Quellrevision, Archiv- und Bestandsprüfsumme, eigener getrennt ermittelter Abgleich | |
| Datum, Kürzel und Original der Unabhängigkeitserklärung | |

## Untersuchung und Abweichung

Pro Aufgabe und Befund kopieren. Vor Kenntnis der Ausgabe die eigene Herleitung datieren. Alle Zeiten als tatsächlichen Aufwand getrennt von den acht geplanten Tagen erfassen.

| Eintrag | Angabe der Prüfstelle |
|---|---|
| Kennung, Teil, Aussage, Ausgangsgruppe, Zeit, Einheit, Annahmen | |
| Eingaben, vorab erwartetes Ergebnis und Herleitung, Quellenfundstelle und Fassung | |
| Gerät, Umgebung, Befehl, Istwert, Differenz und Protokollkennung | |
| Schwere und Begründung, Wirkung auf weitere Aussagen, Ansicht und Export | |
| Verantwortung, Abhilfe, Frist, betroffene Folgeprüfungen, originärer Befund einer Vorfassung | |
| Gegenstimmen im Wortlaut mit Datum und Bezug, verbleibender Dissens | |
| Nachprüfung der Zielfassung, Korrekturbeleg, unbeteiligte Person, Methode, Ergebnis, offene Punkte | |

## Schriftliches Votum je Teil

Je eine Kopie für D2, L1, K1, B2, C1, B3, C2 und C3. Heterogene Aussagen innerhalb eines Teils getrennt behandeln.

| Entscheidung der Fachperson | Eintrag |
|---|---|
| Prüffassung samt beiden Prüfsummen, Zeitraum, tatsächliche Prüfstunden, Kürzel U | |
| Geprüfte Aussage, Befund- und Nachprüfkennungen, verbleibende Unsicherheit | |
| Urteil und Begründung · empfohlen, eingeschränkt, gesperrt oder ungeprüft | |
| Freigabefähiger Wortlaut, Zielgruppe, zulässige Anzeige und Export | |
| Ausdrücklich ausgeschlossene Aussagen und ungeprüfte Teile | |
| Abweichende Voten, offene Auflagen, Fristen und Anlass zur erneuten Prüfung | |
| Datum, Kürzel, Verweis auf unterschriebenes Original, Übergabe an L | |

## Maschinenlesbare Kopie

`python3 -B pilot/dp/pruefen.py --vorlage` gibt das leere JSON-Gerüst aus. Die folgenden Felder ergänzen die Auswertung. Für Belege und Personen nur geschützte lokale Kennungen verwenden. Das Werkzeug erhebt weder Identitäten noch Unterschriften. Ein formal stimmiges Dokument belegt die Unabhängigkeit nicht.

1. `uebergabe` übernimmt unverändert den separat von L bestätigten Anker. Dieser enthält `revision` als vollständigen Quellstand, `paket_sha256` für die ZIP-Bytes, `bestand_sha256` für die enthaltene D2-Bestandsdatei, `d2_freigabe`, `datum`, `leitung`, `mitwirkende` als vollständige Liste aller an der Umsetzung beteiligten Kürzel und `beleg`. Die Ankerdatei enthält nur dieses Objekt. Die aktuelle technische Vorfassung ist ausgeschlossen.
2. `pruefende` enthält je bestellter Person ein Objekt mit `kennung`, `fachgebiet`, `datum`, `erklaerung` und `interessenpruefung` als Belegverweise. Für eine Prüfung müssen `unabhaengig` wahr und `konflikte` gleich `geklärt` sein. Offene Bindungen und Rücktritte im geschützten Bogen festhalten, bis die Rollen geklärt sind.
3. `protokoll` chronologisch ergänzen. Jeder Eintrag enthält `id`, `datum` im Format JJJJ-MM-TT, `version` als Quellrevision, Schrägstrich und ZIP-SHA-256 ohne Leerzeichen, `teil`, `von`, `beleg` und `art`. Mehrere Aussagen je Teil einzeln mit Belegen angeben. Ein früheres Votum bleibt im Verlauf erhalten.

| Art | Zusätzliche Felder |
|---|---|
| `probe` | `herleitung`, `soll`, `ist`, `fundstelle`, `ergebnis` als bestätigt, ungeprüft oder abweichend. Bei Abweichung zuerst den Befund anlegen, dann dessen ID als `bezug` ergänzen. |
| `befund` | `aussage`, `folgen`, `fundstelle`, `soll`, `ist`, `schritte`, `abhilfe`, `verantwortlich`, `nachpruefung`, `schwere` als kritisch, erheblich oder hinweis, `frist` als Datum und `folgeteile` als Liste. |
| `gegenstimme` | `bezug` auf die Kennung von Befund oder Votum desselben Teils, `wortlaut`. |
| `nachpruefung` | `bezug` auf den Befund, `korrektur`, `methode`, `soll`, `ist`, `ergebnis` als bestätigt, offen oder gescheitert. Eine neue Nachprüfung ersetzt keine frühere Zeile. |
| `votum` | `urteil` wie im schriftlichen Bogen, `begruendung`, `reichweite`, `ausgeschlossen`, `unsicherheit`, `wiederpruefung`. Für eine Empfehlung oder Einschränkung braucht die Person eine eigene bestätigte Probe. |

Soll und Ist mit Einheiten als Text erfassen. Vor jeder Ergänzung die alte Akte unveränderlich sichern. Der spätere Aufruf kontrolliert die Freigabe zur Prüfung in D2, die Bindung an das extern bestätigte Paket und die Übereinstimmung aller früheren Einträge. Nur beim allerersten Aufruf ohne Vorfassung entfällt `--vorher`.

```sh
python3 -B pilot/dp/pruefen.py --akte "$PRUEFORT/akte.json" --anker "$PRUEFORT/anker.json" --paket "$PRUEFORT/d2.zip" --vorher "$PRUEFORT/vorher.json"
```

Der Bericht hält ausstehende Auflagen, alle Urteilskürzel und die betroffenen Bereiche fest. Ein fehlender automatischer Sperrvermerk ist keine Empfehlung. U prüft die Belege, besonders widersprüchliche Stimmen und den tatsächlichen Geltungsbereich. L dokumentiert die Entscheidung separat.
