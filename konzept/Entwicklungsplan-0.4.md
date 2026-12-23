# Vollständige interne Simulation der sieben Programme

**Aktive Phase ab 23. Dezember 2026** · [Projektentscheidung](Projektentscheidung.md) · [Ergebnisse und Rechenweg](../forschung/simulation/README.md) · [Projektübersicht #72](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72)

Die Projektleitung setzt ein Ziel an die erste Stelle. Wir wollen sehen, welche wirtschaftlichen und sozialen Folgen die politischen Entscheidungen einzeln und gemeinsam hätten. Dazu rechnen wir die sieben Programme in einem oder mehreren plausiblen, begründeten und kalibrierten Modellen durch. Für jeden Lauf zeigen wir auch die Verteilung und die Finanzierung.

Diese Reihenfolge ersetzt die Prioritäten des [Zwölfwochenplans 0.3.1](Entwicklungsplan-0.3.1.md) und der [Fallstudie](../forschung/machbarkeit/README.md). Beide historischen Texte sind im Prüfpaket P11 festgeschrieben. Ihr damaliger Aufschub von R3 bis R8 ist für den internen Modellbau aufgehoben. Die Lebensmittelsteuer bleibt ein Testfall. Weder ein Paper noch externe Prüfung, Betreuung oder besondere Datenzugänge sind Voraussetzungen für diese Phase. Externe Anfragen und Aufträge bleiben ausgesetzt.

## Was vollständig bedeutet

1. **Alle Entscheidungen prüfen.** Für alle sieben Programme und [35 Felder](../forschung/programmauftrag/anforderungen.csv) jede eigenständige Maßnahme aus dem [Register](../forschung/programmauftrag/r0/konsens/register.csv) einer Regel, einem begründeten gleichen Referenzfall oder einer überprüfbaren Bedingung zuordnen. Wiederholungen und Ziele separat führen. Jeder offene wesentliche Wirkungskanal hält den Gesamtvergleich offen. Zahlen ohne spezifizierten Eingriff erzeugen keine fiktive Buchung.
2. **Folgen gemeinsam berechnen.** Dieselben Ausgangsfälle über 2026 bis 2029 fortschreiben. Einkommen, Preise, Ausgaben, Arbeit, Betriebe, öffentliche Haushalte, Vermögen und Verschuldung koppeln. Für Zugang, verfügbare Zeit, Sicherheit und Rechte geeignete eigene Messgrößen verwenden. Kein erzwungener Geldwert für einen Rechtsverlust. Bei Systemwechseln die Bedingungen für einen Vergleich offenlegen.
3. **Parameter begründen.** Für jede Größe Quelle, Einheit, Zeitraum, Übertragbarkeit und plausible Alternativen festhalten. Die Anpassung an bekannte Daten und die Gegenrechnung an anderen Informationen getrennt ausweisen. Die Abweichungen zwischen eigenem Modell und Vergleichswerten erklären oder sichtbar lassen.
4. **Prüfen und Ergebnisse zeigen.** Nullfall, einzelne Maßnahme, ganzes Paket und Paket ohne einzelne Maßnahme rechnen. Bei uneindeutiger Lesart Alternativen durchlaufen. Finanzierungswege einschließlich benannter Ausgabenkürzungen mit Empfängern und späterer Traglast unterscheiden. Zahlungsströme und Bestände müssen zusammenpassen. Für jede Gruppe Richtung, Größenordnung, Zeithorizont und Richtungswechsel zeigen. Interne Reproduktion aus einer frischen Arbeitskopie ermöglichen.

## Reihenfolge der nächsten Modellarbeiten

Die folgenden Schritte sind der interne Umsetzungsvorschlag. Die Projektleitung beurteilt den erreichten Umfang anhand der Ergebnisse. Die Rollen bezeichnen Aufgaben im Projekt, ohne externe Zuständigkeiten vorauszusetzen.

| Reihenfolge | Aufgabe und Verantwortung | Prüfbares Ergebnis |
|---|---|---|
| 1 · R0–R2 | Modellentwicklung führt die eigenen Tarif-, Beitrags- und Transferregeln mit der gemeinsamen Bevölkerung zusammen. Programmfassung, Datenjahr und Gegenfinanzierung prüfen. | Die Beträge der [ersten Simulation](../forschung/simulation/README.md) lassen sich je Entscheidung erklären. Unterschiede zu ifo und eigenen R2-Fällen sind nach Auslegung, Randverteilung und Leistungswahl zerlegt. Auch hohe Vermögen, Erwerbsverteilung, Ausgaben und Budgetgrenzen sind abgebildet. |
| 2 · R3, R7, R8 | Bevölkerungs- und Institutionenmodell ergänzt Alter, Pflege, Zuzug, Aufenthalt, Ausreise und Vertragswährung. Rechtsänderung, Vollzug und tatsächliche Bewegung trennen. | Bestände und Übergänge stimmen je Jahr. Heute Betroffene, spätere Wohnbevölkerung und öffentliche Konten bleiben unterscheidbar. Nicht vergleichbare Geldgrößen sind gekennzeichnet. |
| 3 · R4–R6 | Haushalts- und Wirtschaftsmodell verbindet Arbeitsangebot mit Stellen und Arbeitszeiten, Betreuung, Gesundheit, Mieten, Energie, Investitionen, Kapazitäten und Preisen. | Für dieselben Fälle sind Erwerb, Wohnkosten, verfügbare Zeit und Leistungen mit und ohne Paket ausgewiesen. Lohn-, Preis- und Beschäftigungsreaktionen bestehen Gegenproben. Staatliche Ausgaben haben konkrete Empfänger. |
| 4 · R7–R9 | Modellvergleich ergänzt Handel, grenzüberschreitende Wirkungen, Sicherheit, Teilhabe und weitere offene Felder. Entwicklung liefert Reproduktion und Sensitivitäten. | Vollständigkeitsprüfung je Programm und Feld, gemeinsame Ergebnisse und verbleibende nicht vergleichbare Fälle. Änderungen der Annahmen zeigen, welche Aussagen stabil sind. |

**Stand zu Punkt 1 am 23. Dezember 2026.** Die [eigene Steuer- und Transferrechnung](../forschung/simulation/steuer/README.md) enthält sieben Programme auf einem gemeinsamen Bestand mit 31 Kalibrierungsvorgaben. Sie trennt die Auslegung der Regeln von Unterschieden in der Bevölkerung und weist den verbleibenden Abstand zum ifo aus. Die Folgerechnung übernimmt die eigenen Änderungen für Familien, Arbeitgeber und öffentliche Haushalte. Für die weitere Prüfung sind vor allem die Armutslücke von Kindern, die Kombination von hohen Einkommen und Vermögen sowie die tatsächliche Wahl zwischen Leistungen offen. Die [Gegenproben](../forschung/simulation/steuer/ergebnisse/annahmen.csv) zeigen, welche Ergebnisse davon abhängen.

**Stand 0.4.** Die erste durchgehende Rechnung deckt ausgewählte Entscheidungen ab. Ihre 245 Einträge zur Abdeckung beschreiben den Arbeitsstand. Offene Felder und ungeklärte Teile eines Studienpakets zählen nicht als erledigt. Die Zahl der Modellläufe misst den Umfang der Gegenproben. Sie ist kein Maß für die Vollständigkeit der Programme.

**Nach der Phase** entscheidet die Leitung anhand der Ergebnisse über Vertiefung, externe Prüfung und eine mögliche Veröffentlichung. Die gesonderten Freigaben des Methodenpiloten bleiben offen.
