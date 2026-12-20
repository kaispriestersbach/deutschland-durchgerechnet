# Entscheidungen und Korrekturen

[Zum Forschungsauftrag](README.md) · [Register](register.json) · [Übungsfälle](streitfaelle.md)

Stand 20.12.2026 liegt keine fachliche Entscheidung vor. Die folgenden Felder sind eine Vorlage für reale Vorgänge. Ein leeres Register bedeutet, dass noch keine Erklärungen oder Prüfungen dokumentiert wurden. Die Übungsfälle werden getrennt geführt.

## Wer trägt was ein?

1. **Leitung** führt die Rollen mit stabilen Personenkürzeln und einem getrennt verwahrten Zuordnungsschlüssel. Zu jeder Besetzung gehören Aufgabe, Zeitraum, Vertretung und Erklärung. Eine Vertretung muss den Vorgang selbst prüfen, bevor sie zeichnet.
2. **Betroffene Person** hinterlegt pro Erklärung die Kennung, das Personenkürzel, Rolle, Datum, Auftrag, Förderung, Mandate, Beteiligungen, Beratung, Zeitraum, betroffene Aussagen und Belegverweis. Für jeden Punkt ausdrücklich »keine«, »vorhanden« oder »ungeklärt« vermerken. L und U protokollieren Prüfung, Rücktritt, Ersatz und wiederholte Arbeitsschritte.
3. **Analyse und Zweitsichtung** legen ihre datierten Voten getrennt ab. Nach dem Abgleich erhält jeder Streitpunkt eine eigene Entscheidung mit beiden Originalvoten und dem Spruch von D. Minderheitsvoten bleiben im Wortlaut mit dem Vorgang verbunden.
4. **Technik und Datenverantwortung** dokumentieren pro Lauf Quellenversionen, geänderte Parameter, Zugangsstatus, erlaubte Ausgabe und abhängige Ergebnisse. Die Verweiskette lautet Quelle → Regel oder Schätzer → Lauf → Anzeige und Export.
5. **U und L** halten Fachvotum und Entscheidung einzeln fest. Frühere Einträge bleiben über ihre Kennung und den Git-Stand auffindbar. Eine neue Fassung verweist auf ihren Vorgänger. Bei jeder erneuten Verwendung zuerst die Gültigkeit für den konkreten Kontext prüfen.

## Entscheidungsbogen je Aussage

| Pflichtfeld | Eintrag |
|---|---|
| Identität | Kennung, Datum, Vorgänger, Arbeitsstand als Commit, Lauf, Regel, Zielgröße und genaue Aussage |
| Beleg | Fundstelle und Fassung, Informationsschluss, Eingriff und Vergleich, Grundgesamtheit, Zeitraum, Einheit, Unsicherheit |
| Prüfweg | A, B, beide Voten, ggf. D und Spruch, T und Z mit Tests und Ausgabeweg, Interessenprüfung und Vertretungen |
| Einwände | Gegenbefund, Schwere, offene Fragen, Minderheitsvotum, verantwortliche Rolle, Frist |
| Entscheidung | U mit Bericht und Datum, L mit Datum und Begründung, erlaubter Kontext, ausgeschlossene Verwendungen, Wiederprüfung |
| Ausgabe | Status laut Auftrag, Wortlaut für die Anzeige, zugehörige Exporte und gegebenenfalls Sperrgrund |

Fehlt die unabhängige Prüfung oder bleibt ein kritischer Einwand offen, lautet der Verwendungsstatus »gesperrt«. Weder ein Mehrheitsvotum noch ein grüner Softwaretest kann dieses Feld aufheben.

## Fehlerweg und veröffentlichbare Historie

- Meldung datieren, Fundstelle und reproduzierbares Beispiel sichern. Fehler in Quellenzuordnung, Vorzeichen, Population, Datenschutz, Rechtsstand oder Freigabe mit potenzieller Auswirkung sofort als kritisch behandeln. Im Zweifel die betroffene Ausgabe bis zur Klärung aussetzen.
- T verfolgt die Verweiskette in beide Richtungen. Alle betroffenen Ansichten, Exporte und Zwischenergebnisse benennen. Ist die Reichweite unklar, den gesamten betroffenen Lauf sperren. Alte Verweise erhalten einen Warnhinweis. Bei möglicher Offenlegung geschützter Daten Zugang unterbrechen und Z zur Prüfung nach den jeweiligen Nutzungsbedingungen hinzuziehen.
- A und B überprüfen den Sachverhalt. Bei Dissens D einschalten. Änderungen nach Ergebniseinsicht erhalten Datum, Anlass, erwartete Konsequenz und einen neuen unbenutzten Prüfdatensatz. Ohne diesen die erneute Analyse als explorativ kennzeichnen. Eine nachträgliche Erläuterung zur Programmauslegung bekommt eine eigene Quelle und ein eigenes Datum.
- T ergänzt einen Test, reproduziert den alten Fehler und dokumentiert das korrigierte Ergebnis. U prüft die Änderung unabhängig. L entscheidet erneut über die zulässige Ausgabe. Abgewiesene Hinweise mit Begründung aufbewahren.
- Mit der ersten öffentlichen Fassung eine bereinigte Historie bereitstellen. Jede Zeile enthält ID, Meldedatum, Anlass, Schwere, betroffene Versionen und Ausgaben, alte und neue Aussage, erwartete und tatsächliche Konsequenz, Test, Prüfvotum, Dissens, Entscheidungsdatum und Verweis auf die gültige Fassung. Keine geschützten Inhalte oder Kontaktdaten übernehmen. Bis dahin bleibt die echte Fehlerhistorie außerhalb des öffentlichen Repos.

**Übung zur Reichweite.** Wird im [Fall A](streitfaelle.md#fall-a--wann-gilt-der-lohnsatz) der Modellbeginn fälschlich als wörtliche Festlegung ausgegeben, sind die Quellenkarte, die Zuordnung der Jahresrechnung und deren Export betroffen. Die isolierte Multiplikation von Lohn und Stunden bleibt rechnerisch richtig. Die Zuschreibung muss bis zur erneuten Prüfung verschwinden.
