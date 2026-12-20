# K1 · Deckt ein passendes Angebot den vorab gemeldeten Bedarf?

**Protokoll K1, Fassung 1 vom 20.12.2026** · [Gemeinsame Regeln](README.md) · [Datenprüfung](../p03/README.md) · [Umsetzung](../p08/README.md)

## Ziel und Kalender

Wie viele Minuten des ursprünglich angemeldeten Wochenbedarfs bleiben sechs Monate nach dem vorgesehenen Start der Angebotsregel ungedeckt? Der Effekt bezieht sich auf die Einführung des Angebots für die Ausgangsgruppe. Eine negative Differenz bedeutet eine kleinere Lücke.

**Ausgangsgruppe.** Alle nach der vorab dokumentierten Vergaberegel berechtigten Kinder in den untersuchten Gebieten mit einer vor der Ankündigung gemeldeten positiven Lücke. Die Familie dokumentiert die für den Tagesablauf erforderlichen Zeiten einschließlich notwendiger Wege. Mehrere Kinder derselben Familie zählen je einmal. Mehrere Anmeldungen desselben Kindes zusammenführen. Neue Anmeldungen nach Bekanntwerden des Ausbaus separat führen.

- **B** ist die letzte vollständige Woche vor der ersten öffentlichen Ankündigung der jeweiligen Einführungsgruppe. Für die Vergleichsgebiete gelten dieselben Kalenderwochen und dieselben Kriterien. Bei Vorwegnahme in einem Vergleichsgebiet entfällt dessen Eignung.
- **T** ist der vorab zugewiesene Starttag des Angebots in der Region. Die Zielwoche beginnt am ersten Montag am oder nach T plus sechs Kalendermonaten. Existiert der Tag im Zielmonat nicht, zählt dessen letzter Tag. Die Messung läuft von Montag bis einschließlich Sonntag. Feiertage, Ferien und Schließungen bleiben enthalten. Die vier Wochen ab diesem Montag als zusätzliche Sensitivitätsanalyse ausweisen.
- Ausschließen dürfen wir nur vorab belegte Fälle außerhalb der Region oder Vergaberegel und Kinder ohne ursprüngliche Lücke. Unbekannter Bedarf, unvollständige Zuteilung oder unklare Berechtigung vorab separat zählen. Späterer Umzug, Einrichtungswechsel, Ablehnung, Schuleintritt und Ausfall entfernen kein Kind aus der Ausgangsgruppe. Geänderte Betreuungsformen und nicht weiter beobachtbare Fälle getrennt erfassen.

## Angebot, Verfügbarkeit und Nutzung

| Stufe | Was erhoben wird | Rolle in der Untersuchung |
|---|---|---|
| Eingriff | Einführung einer Regel, die den berechtigten Kindern verlässliche, passende Fenster anbieten soll | Zuordnung nach Einführungsgebiet und geplantem Termin, unabhängig von späterer Teilnahme |
| Gegenwelt | Fortbestand des bisherigen Angebots mit den ohnehin vorgesehenen Änderungen | Zur gleichen Zeit vergleichbare, noch nicht einbezogene Gebiete |
| Angebot an das Kind | Datiertes Angebot, Beginn, Bedingungen und Ablehnung oder Annahme | Vollzug und Reichweite gesondert beschreiben |
| Nutzbare Betreuung | Tatsächlich geöffnete, für das Kind verfügbare und erreichbare formelle Fenster einschließlich Ersatz | Grundlage der Zielgröße K1 |
| Nutzung | Tatsächliche Anwesenheit des Kindes, gegebenenfalls verkürzt | Separates Ergebnis. Ein Vergleich der Nutzenden mit den Ablehnenden wäre durch Selbstselektion gefährdet. |

Ein abgelehnter und anschließend anderweitig vergebener Platz deckt keine Minuten dieses Kindes. Ein reservierter, verfügbarer Platz bleibt bei freiwillig kürzerer Anwesenheit verfügbar. Scheitert ein Angebot am fehlenden Personal, zählt nur die tatsächlich bereitstehende Zeit. Kinder ohne persönliches Angebot verbleiben in der zugewiesenen Gruppe. Eine spätere Frage nach dem Effekt der Nutzung erfordert ein eigenes Protokoll und eine eigenständige Identifikationsstrategie.

## Minute für Minute messen

Wir verwenden den in B dokumentierten Bedarf mit unverändertem Wochenmuster für beide Verläufe. Das schützt die Messung vor einer nachträglichen Anpassung des gemeldeten Bedarfs an das verfügbare Angebot. Zusätzlich die Lücke nach aktuellem Bedarf getrennt ausweisen. Die Hauptfrage bezieht sich ausdrücklich auf das ursprüngliche Muster.

1. Bedarf, zugesagte Öffnung, tatsächliche Öffnung, Ausfälle, erreichbaren Ersatz und Anwesenheit pro Kind und Wochentag getrennt erfassen. Wege entweder in den Bedarf einrechnen oder bei der Erreichbarkeit berücksichtigen. Keine Minute doppelt abziehen.
2. Intervalle in lokalen Tagesminuten mit eingeschlossenem Anfang und ausgeschlossenem Ende führen. Über Mitternacht aufteilen. Bei Zeitumstellung die Uhrzeitkonvention für die betreffende Einrichtung vorab prüfen. Überlappungen vereinigen. Bei unvereinbaren Standorten zuerst die realisierbare Abfolge klären.
3. K1 zählt die Minuten des Bedarfs außerhalb der Vereinigung aller verfügbaren formellen Fenster. Ein bestätigter Schließtag ohne Ersatz ist ein leeres Angebot. Ein fehlender Tagesbericht ist unbekannt. Informelle Hilfe durch Angehörige beeinflusst K2 und wird nicht auf K1 angerechnet.

**Gegenprobe.** Bei 8–15 Uhr Bedarf und 7–14 Uhr Öffnung an fünf Tagen fehlen 300 Minuten. Schließt die Kita am Mittwoch, erhöht sich die Lücke auf 660 Minuten. Bei Ersatz von 9–13 Uhr am Mittwoch bleiben 420 Minuten. Fehlt für Mittwoch jede Auskunft, sind nur 240 bis 660 Minuten belegt. Der [ausführbare Test](messung.py) unterscheidet diese Fälle.

## Vergleich und Gegenbefunde

Geplant ist ein Vergleich für gestaffelte Einführungen. Die Ausbaureihenfolge muss vorab datiert und begründet sein. Für jede Startgruppe die Veränderung zwischen B und Zielwoche mit Gebieten vergleichen, die bis zum Ende dieser Zielwoche weder eingeführt noch angekündigt haben. Bereits einbezogene Gebiete nie als Kontrollen verwenden. Vergleichskinder für jede Startgruppe neu zum selben Ausgangsdatum bestimmen.

Innerhalb desselben Bundeslandes nach Altersgruppe bei B (unter drei, ab drei bis Schuleintritt, Schulkind), städtischer oder ländlicher Lage und Ausgangslücke (bis einschließlich fünf Stunden oder mehr) vergleichen. Die Grenze von fünf Stunden entspricht im Musterfall einer täglichen Randstunde. Sie ist eine Schichtgrenze, keine Relevanzschwelle. Die amtliche Gebietsabgrenzung vor dem Lauf fixieren. Startgruppen nach der ursprünglichen Zahl betroffener Kinder gewichten. Bei fehlender Vergleichbarkeit keine Extrapolation.

- Die zwölf Wochen bis B auf Unterschiede in der Entwicklung prüfen. Dafür denselben ursprünglichen Wochenbedarf rückblickend mit den damals verfügbaren Fenstern schneiden. Zusätzlich die Änderungen von B−11 bis B−6 als Scheinvergleich ausweisen. Eine Änderung vor Beginn kann frühere Ankündigungen oder bedarfsabhängige Auswahl anzeigen.
- Vorab geplante Personalaufstockung, Altersstruktur, saisonale Ferien und parallele Gebührensenkungen als Gegenhypothesen dokumentieren. Werden stark belastete Orte gezielt zuerst ausgewählt, muss die gemeinsame Entwicklung ohne Ausbau gesondert plausibel sein.
- Bei Personalabzug aus Nachbarorten sowohl direkte Gewinner als auch mögliche Verlierer ausweisen. Verbundene Gebiete als gemeinsame Einheiten untersuchen. Ohne unbeeinflusste Vergleichsgebiete mit hinreichend ähnlicher Entwicklung bleibt die Auswertung beschreibend.

## Unsicherheit und Freigabe

Bei einem unbekannten Angebot reicht die mögliche Tageslücke von null bis zum gesamten ursprünglichen Tagesbedarf. Grenzen über Tage und Kinder mitteln. Für die untere Grenze einer Differenz die obere Grenze des Vergleichs abziehen und umgekehrt. Für eine Veränderung auch Unsicherheit im Ausgangswert berücksichtigen. Diese Grenzen beschreiben fehlende Beobachtungen. Die Stichprobenunsicherheit separat darstellen.

Als unabhängige Gruppen zunächst die Einführungsgebiete ansetzen. Bei gemeinsamer Vergabe oder Personalaustausch die zusammenhängenden Gebiete vorab bündeln. Beim erneuten Ziehen immer alle Wochen, Geschwister und wiederverwendeten Vergleichskinder eines Verbunds gemeinsam halten. Unbekannte Abhängigkeiten über Verbünde hinweg und zu wenige Einführungsgruppen sperren die bestätigende Inferenz.

**Vor einer Freigabe fehlen** der belegte Vergabe- und Einführungsplan, gemeinsame Tagesbeobachtungen, geeignete Vergleichsgebiete und die Präzisionsplanung. Für die kleinste relevante Wochenänderung müssen Familien vorab angeben, welche Verringerung einen realen Betreuungswechsel oder eine Schicht ermöglicht. Minuten am Stück und verstreute Minuten können unterschiedlichen Nutzen haben. Längste verbleibende Lücke, K2, K3, K4, Erwerbszeit und Wohlbefinden deshalb explorativ getrennt führen.

**Methodischer Bezug.** Die gruppen- und zeitspezifischen Vergleiche orientieren sich an [Callaway und Sant’Anna](https://arxiv.org/abs/1803.09015). Die [Befunde von Schmitz zu elterlichem Wohlbefinden](https://www.diw.de/de/diw_01.c.785966.de/publikationen/externe_referierte_aufsaetze/2020_0002/the_impact_of_publicly_funded_childcare_on__parental_well___being__evidence_from__cut___off_rules.html) betreffen einen anderen Zielparameter und liefern keine Minutenwirkung.
