# Arbeitsplan 0.3.1 · Eine Reform von der Fundstelle bis zur Haushaltskasse

**Stand 23.12.2026** · [Meilenstein 11](https://github.com/kaispriestersbach/deutschland-durchgerechnet/milestone/11) · [Projektübersicht #72](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72)

Das [Konzept 0.3](Konzept-0.3.md) bleibt die fachliche Grundlage. Der [bisherige Plan](Entwicklungsplan-0.3.md) beschreibt den Gesamtumfang. Für die Reihenfolge der Arbeiten gilt ab jetzt dieser Nachtrag. Die erste Studie untersucht, wie viel eine Senkung der Umsatzsteuer auf bestimmte Lebensmittel von sieben auf fünf Prozent bei festen Mengen spart. Eine Finanzierung kann das Vorzeichen für einen Haushalt ändern. Deshalb gehört sie in jede Gegenrechnung.

## Die nächsten zwölf Arbeitswochen

Die Zeitfenster laufen ab Beginn der Arbeiten und überschneiden sich. Sie setzen verfügbare Kapazität voraus. Eine fehlende Zusage der Datenstelle oder der Prüfenden bleibt auch in Woche zwölf offen.

| Woche | Verantwortung | Nachweis am Ende des Schritts |
|---|---|---|
| 1–2 | Entwicklung | Einmal lesbare Jobdaten, falsche R2-Referenzen und Rundung an der Nullgrenze abfangen. Code und Testfälle aus einem frischen Archiv wiederholen. |
| 1–3 | Forschungsleitung | [P11](../forschung/p11/Auftrag-0.3.1.md) für #41 zusammenstellen. Unabhängigkeit, Aufwand, Material und Prüfauftrag je Rolle vor einer Übergabe klären. |
| 2–5 | Datenverantwortliche und Statistik | [Ausgangsbevölkerung #92](../forschung/machbarkeit/Bevoelkerung.md) aus #18 vorziehen. Rechte und Variablen mit #17, Vergleichswerte mit #20 klären. Abdeckung und Lücken je Gruppe protokollieren. |
| 3–6 | Programmprüfung, Steuerrecht und Entwicklung | [Fallstudie #91](../forschung/machbarkeit/Studie.md) in zwei getrennten Lesungen abgrenzen. Preise, Steuern, Erlöse und Finanzierung mit Handwerten und künstlichen Fällen prüfen. |
| 5–9 | Statistik und Finanzwissenschaft | Nur bei ausreichendem Datenzugang Gewichte und Kreuztabellen prüfen. Vor Einsicht in zurückgehaltene Daten Fehlergrenzen festlegen. Sonst die fehlenden Variablen und die Folgen für jede Aussage ausweisen. |
| 8–11 | Unbeteiligte Fachleute | Rechnung unabhängig wiederholen, Preisstudien prüfen und abweichende Ergebnisse dokumentieren. Geöffnete Prüfwerte bei Überarbeitung als Entwicklungsdaten markieren. |
| 12 | Forschungsleitung | Je Aussage Befund, Geltungsbereich und offene Einwände festhalten. In #42 über die Pilotfragen und in #88 gesondert über den weiteren Ausbau entscheiden. |

## Zehn Fragen für die Abnahme

Für jeden Punkt Fundstelle, Fassung, verantwortliche Rolle und Urteil erfassen. Ein bestandener Softwaretest beantwortet nur die betreffende technische Frage. Die offenen Prüfpunkte stehen in [#91](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/91) und [#92](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/92).

1. Ist die Forderung am Original belegt und zum Informationsschluss nachweisbar?
2. Für welche Ware galt welcher Satz? Wie verändern unklare Positionen die Rechnung?
3. Sind Zielhaushalte, Zeitraum, Zugangsrechte, fehlende Käufe und Gewichte belegt?
4. Stimmen Einkommen, Haushaltstyp und Verbrauch auch gemeinsam mit unabhängigen Prüfwerten überein?
5. Ergeben Haushaltsersparnis und zusätzlicher Nettoerlös zusammen den Steuerausfall auf den Cent?
6. Welche Teile der Preisweitergabe stützt ein geeigneter Vergleich und wo bleiben nur Szenarien?
7. Wie verteilen sich Betrag und Budgetanteil nach ursprünglichem Einkommen und Haushaltstyp?
8. Wer trägt die Finanzierung und bei wem wechselt das Vorzeichen?
9. Welche Aussagen überstehen alternative Abgrenzungen, Ausfälle, Rundung und Unsicherheit des Stichprobendesigns?
10. Welche Ergebnisse hat eine unabhängige Person reproduziert und welchen Umfang hat die Leitung freigegeben?

## Entscheidung über den Ausbau

- **Weiter.** Wenn ein abgegrenztes Ergebnis unabhängig geprüft und freigegeben ist, die nächste konkrete Frage aus dem Programmvergleich auswählen. Den dafür benötigten Mechanismus aus R3 bis R8 einzeln begründen und vorab eine Gegenprobe festlegen.
- **Überarbeiten.** Bei abweichenden Konten, strittiger Zuordnung oder einem verfehlten Prüfwert die betroffene Aussage sperren. Fehlerursache und neue Prüfgrundlage vor dem nächsten Lauf dokumentieren.
- **Zurückstellen.** Fehlen Haushaltsdaten oder ein geeigneter Vergleich, die verbleibende Szenariorechnung und ihre Grenze zeigen. Keine bundesweiten Beträge, Parteiranglisten oder Aussagen über tatsächliche Preisreaktionen daraus ableiten.

Der breite Ausbau von R3 bis R8 wartet auf diese Entscheidung. Notwendige Beiträge zur Fallstudie, Datenfristen und bereits terminierte Prognoseprüfungen laufen weiter. Für den Mindestlohn bleibt der [Stand M.1](../forschung/machbarkeit/README.md) als Entwicklungsfall erhalten. Neue Varianten setzen eine offene Fachfrage und neue Prüfwerte voraus.
