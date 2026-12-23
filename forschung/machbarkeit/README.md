# Was spart ein Haushalt an der Supermarktkasse?

**Arbeitsstand 0.3.1 vom 23.12.2026** · [Meilenstein](https://github.com/kaispriestersbach/deutschland-durchgerechnet/milestone/11) · [Fallstudie #91](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/91) · [Ausgangsbevölkerung #92](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/92)

Bei einem Einkauf für 107 € entfallen unter der Modellannahme 7 € auf die Steuer. Bleibt der Nettoerlös bei 100 €, kostet derselbe Einkauf nach der Senkung 105 €. Behält der Laden den bisherigen Endpreis bei, spart der Haushalt nichts. Die **zwei Euro** hängen also davon ab, welche Produkte zur Reform gehören und wie sich ihre Preise ändern.

Die [Feinanschreibung 2023](evs2023/README.md) liefert [monatliche Ausgaben nach Einkommen und Haushaltstyp](evs2023/Profile.md). Der [erste Rechtsabgleich](evs2023/waren.csv) und [sieben Studiengruppen zur Preisweitergabe](evs2023/Preisstudien.md) zeigen, welche Annahmen offenbleiben. Die Steuerbeträge sind Rechenproben. Für die Verteilung in Deutschland fehlen die passenden Haushaltsdaten, die fachliche Gegenrechnung und ein Beleg dafür, wie die Händler reagieren. Die Arbeitsfassung lässt alle drei Fragen offen.

## Was zuerst fertig werden soll

| Arbeit | Zuständig | Abnahme und Grenze |
|---|---|---|
| Programm und Recht | Zwei unabhängige Lesende, bei Dissens dritte Person | [Studienplan](Studie.md) am Original, an Ausnahmen und am historischen Stichtag prüfen. Offene Posten als Varianten behandeln. |
| Daten | Datenverantwortliche und Statistik | [Ausgangsbevölkerung](Bevoelkerung.md) mit gültigen Gewichten und gemeinsamen Prüfwerten. Fehlt der Teilkorb, bleibt der Betrag unbekannt. |
| Rechnung | Entwicklung und Finanzwissenschaft | Für dieselben Mengen Haushalt, Betrieb und öffentliche Kasse je Variante auf den Cent abgleichen. Abweichungen sperren die betroffene Rechnung. |
| Preisreaktion | Zwei getrennte Studiensichtungen | Vergleichsgruppe, Zeitfenster und Übertragbarkeit begründen. Bis dahin nur bedingte Varianten. |
| Externe Prüfung | Unbeteiligte Fachleute, anschließend Leitung | [Prüfauftrag P11](../p11/Auftrag-0.3.1.md) und eigene Gegenrechnung. P12 hält jede Entscheidung mit Geltungsbereich gesondert fest. |

Der [Entwicklungsplan](../../konzept/Entwicklungsplan-0.3.1.md) beschreibt den Ablauf. Das Konzept 0.3 bleibt die Grundlage. Die Implementierung von R3 bis R8 wartet auf die Auswertung dieses Falls. Ausnahmen sind konkrete Beiträge zur Fallstudie, Datenfristen und bereits terminierte Prognoseprüfungen.

## So lesen wir Ergebnisse

| Status | Voraussetzung |
|---|---|
| Regel geprüft | Gegenrechnung und Geltungsbereich durch die Fachprüfung bestätigt |
| Empirisch gestützt | Passende unabhängige Untersuchung mit abgegrenzter Zielgruppe und Unsicherheit |
| Szenario | Ergebnis unter benannten Annahmen, etwa volle Preisweitergabe |
| Explorativ | Verfahren noch in Entwicklung, etwa die Verteilung auf künstliche Fälle |
| Gesperrt | Fehlender Beleg, keine Hochrechnung oder keine belastbare Vergleichsbasis |

Jede neue Modellerweiterung erhält vor der Umsetzung eine Frage, einen Datenbeleg, die zusätzlichen Annahmen, eine unabhängige Gegenprobe und einen Grund zum Verwerfen. Verbessert sie den vorab bestimmten Prüfwert nicht und beantwortet sie keine weitere belegbare Frage, bleibt die einfachere Rechnung maßgebend.

## Wiederholung

Im Projektstamm mit Python ab 3.9 und für den Demo-Test mit Node.js ausführen.

```sh
python3 -B forschung/machbarkeit/pruefen.py
python3 -B -m unittest discover -s forschung
node forschung/test_demo.cjs
python3 -B forschung/p11/pruefen.py
```

Der [technische Nachtrag zu P04](../p04/technik.json) dokumentiert die Korrektur des Lohnimports bei unverändertem Protokoll. R2 weist fremde Referenzen vor der ersten Buchung zurück. In der Demo kennzeichnet ein Stern Fälle, bei denen die Rundung die Richtung ändern kann. Die Gegenproben im [früheren Review](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/34f6181adea4f912784fc502b2b056b4c02b8b0b/forschung/ai-peer-review/0.3) beschreiben den damaligen Stand.

Im vollständigen Repository wiederholt `python3 -B forschung/ai-peer-review/0.3/gegenproben.py` die Tests mit der aktuellen Software. Beim Lohn ergeben Liste und Iterator für zwei Jobs zusammen 1.700 €. Bei fehlendem Nachweis bleibt der Wert unbekannt. Die unpassende R2-Referenz wird abgewiesen. Mit passender Referenz bleiben im Testfall H1 wie zuvor 1.547 € Vorteil im Jahr. Auch die elf Vorzeichenwechsel in 84 künstlichen Vergleichen bei geänderter Finanzierung bleiben erhalten. Sie betreffen die R2-Pakete und erlauben keinen Rückschluss auf die Häufigkeit in der Bevölkerung.

## Mindestlohn als eingefrorener Entwicklungsfall

Die [Dateiliste M.1](M1.sha256) bindet den separat aufbewahrten Stand vom 22.12.2026 mit seinen synthetischen Laufdaten. Für die vollständige Lohnprobe die separate M.1-Kopie in einer eigenen Arbeitskopie dieser Revision bereitstellen und dort ausführen.

```sh
python3 -B forschung/machbarkeit/pruefen.py --mit-m1
```

Der Befehl nennt sämtliche fehlenden oder veränderten Dateien und bricht vor den M.1-Tests ab. Die Kurzprüfung genügt dafür nicht. Die Jahreswerte von 25,75 € und 12,88 € passen im Gegenversuch zu denselben frühen Modellwerten. Die Dauer der Wirkung bleibt offen. Den Hauptjob, alle abhängigen Jobs je Ausgangsperson und Jobs im selben Betrieb getrennt bewerten. Neue Varianten brauchen eine konkrete offene Frage und bisher ungenutzte Prüfwerte. Die Anfragen zu Abrechnungen, die Sicherung der Zielauszüge und #47 laufen weiter.
