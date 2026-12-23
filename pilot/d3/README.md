# D3 · Was trägt der Pilot bisher?

[Auftrag #16](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/16) · [Grundlage 800641f](https://github.com/kaispriestersbach/deutschland-durchgerechnet/commit/800641f2474024fda9fbd84f6af094bb3bc19899) · [Vollständige Entscheidungsmatrix](entscheidung.json) · [Belegstand](belegstand.json)

**D3.1 mit aktualisiertem technischem Belegstand vom 23.12.2026 · Vorschlag an die Forschungsleitung für Woche 16–17.** Nacharbeit. Zwei künstliche Fallrechnungen sind technisch nachvollziehbar. Eine öffentliche Wirkungsbewertung und der Einstieg in M5 bleiben gesperrt. Kein Beschluss liegt vor.

## Welche Prüfungen gehören zusammen?

| Arbeit | Gegenstand | Ergebnis und Grenze |
|---|---|---|
| [D1](../d1/plan.json) | D1-01 mit C3.2 und Zusatzkarte | [Keine Runde](../d1/erhebung.json). Verständlichkeit unbekannt, auch bei der Unterscheidung von Szenario und Wahrscheinlichkeit oder Verfahren und Lohnbetrag. |
| [D2](../reproduktionsbericht.md) | D2.2, [Quellstand 10fa69a](https://github.com/kaispriestersbach/deutschland-durchgerechnet/commit/10fa69ad86354eedc069ea5fcc1d4b1e7b173637) | Intern wiederholt. 114 Tests im isolierten Bestand, 24 konstruierte Haushalte, vier identische Exporte. Browserprüfung und dokumentierte Korrekturen an Fokus, Druck, Zeilenlinks und Versionsangabe gelten für C3.2. |
| [D-P](../dp/auftrag-0.3.1.json) | DP.2 verweist auf denselben D2-Bestand | Weder Übergabe noch unabhängige Replikation oder Votum. Schwere und Vollständigkeit etwaiger Befunde offen. Auch die separate [P11-Entwurfsprüfung](../../forschung/p11/README.md) steht aus. |

Der Prüfer gleicht den Hash der D1-Oberfläche mit D2 ab, baut das interne ZIP neu und vergleicht Quellstand und Manifest mit D-P. Die vollständigen SHA-256-Werte stehen in der JSON-Ausgabe unter `pruefstand`. Der Wiederaufbau wiederholt die isolierten Pakettests. Die Browser-, Datenschutz- und Rechtsprüfungen müssen am neuen Stand eigens wiederholt werden.

**Abweichung vom Plan.** [P12](../../forschung/p12/entscheidung.json) enthält fünf Vorschläge und keine beschlossene Aussagefreigabe. Die Arbeit an A bis D liegt als technische Vorarbeit vor. D2 und D-P wurden bereits vor Abschluss von D1 vorbereitet. Diese Reihenfolge reicht für eine Übergabe nicht aus. D3 behält die fünf fachlichen Grenzen bei. Zwei zusätzliche Zeilen betreffen übergreifende Voraussetzungen.

## Entscheidung je Bereich

„Weiter“ gilt ausschließlich für die interne Pflege des genannten Rechenbeispiels. Die [Matrix](entscheidung.json) nennt je Zeile die Belege, Sperre, zuständige Rolle und Nachprüfung.

| Bereich | Vorschlag P12 → D3 | Befund und erforderliche Nacharbeit |
|---|---|---|
| [Quellen](../c2/README.md) | — → Nacharbeit | 6 von 21 Feldern teilweise bestimmt, 15 offen. Alle 42 Urteile einholen, Dissens klären. Keine Parteirechnung. |
| [Monatsbrutto](../b1/README.md) | Weiter → Weiter | Bei 100 Stunden ergeben 13,50 auf 15 Euro je Stunde 150 Euro mehr. Bei 90 statt 100 Stunden bleibt der Ausgangsbetrag gleich. Unabhängige Centprüfung einschließlich Ausfall fehlt. |
| [Betreuung](../a1/README.md) | Weiter → Weiter | Bei gleichem Bedarf sinkt die Lücke je nach Lage des Angebots von 600 auf 300 oder 0 Minuten. Ersatz, Weg und Kapazität unabhängig minutengenau prüfen. Kein Beleg für Mehrarbeit. |
| [Netto](../b2/README.md) | Nacharbeit → Nacharbeit | Vier Abweichungen bei Beitragsrundung und historischem Tarif. H08 bis H12 gesperrt lassen. Nach Korrektur alle 89 Prüfwerte und [Gegenkonten](../c1/README.md) erneut prüfen. |
| [Hochrechnung](../b4/README.md) | Stopp → Stopp | Die 24 Haushalte haben keine Bevölkerungsgewichte. 86 fehlende Werte bleiben offen. Erst nach Datenzugang, unabhängiger Gewichtung und [Validierung](../../forschung/p10/README.md) neu bewerten. |
| [Soziale Wirkung](../b3/README.md) | Nacharbeit → Nacharbeit | Zwei Karten ohne übertragbaren Effekt. Getrennte Sichtung einschließlich Nullbefunden und externe Prüfung fehlen. Eltern- und Kinderbefunde trennen. |
| [Veröffentlichung](../dp/README.md) | — → Stopp | Beide D1-Runden, endgültiger D2-Bestand und unabhängiges Votum fehlen. Jeder kritische Fehler sperrt die Freigabe bis zur bestätigten Nachprüfung. |

## Aufwand und Zuständigkeit

| Abschnitt laut [Plan](../../konzept/Entwicklungsplan.md) | Soll in Personentagen | Ist | Rest einschließlich Nacharbeit |
|---|---:|---|---|
| Intern A bis D3 | 100, davon 52 bis Woche 6 und 6 für D3 | offen | offen |
| Unabhängige Implementierungsprüfung D-P | 8 | offen | offen |

Die ursprüngliche Pilotspanne von 84.400–126.000 Euro einschließlich Sachmitteln und Reserve vor etwaiger Umsatzsteuer ist eine Planannahme. Phase 0 mit 65 internen und fünf externen Tagen ist separat kalkuliert. Zeitnachweise, tatsächlich vereinbarte Tagessätze, Kosten und belastbare Restschätzungen fehlen. Aus Codeumfang und Tests lassen sich keine geleisteten Tage ableiten.

Das [P01-Register](../../forschung/p01/register.json) weist sieben unbesetzte Rollen, keine Interessenerklärungen und ungeklärte Finanzierung aus. Die Leitung muss Auftrag, Mittel, Bedingungen, Besetzungen und mögliche Befangenheiten einschließlich Vertretung klären. Für die Nachkalkulation je Paket dokumentierte Leistungen und noch erforderliche Arbeiten neu erheben. Insbesondere Doppelprüfungen, Rechtskorrekturen, Moderation und Wiederholungstests, D2-Neuaufbau sowie unabhängige Prüfung und Nachprüfung einplanen.

## Getrennter Beschluss über M5

[Der Feldplan A3](../a3/felder.json) enthält sechs Entwürfe, fünf Zitatprüfungen und einen gesperrten Zugang. Eine Bewilligung ist nicht belegt. Vorschlag für die Planung ist der öffentliche Ersatzweg. **M5 bleibt unbeschlossen.**

- Ohne geschützte Mikrodaten nur synthetische Wohngeldfälle für Anspruch und Bezug sowie getrennte amtliche Vergleichswerte vorbereiten. Keine Verknüpfung oder Hochrechnung.
- Mit gesondert bewilligtem Zugang erst Verarbeitung und Ausgabe sichern (E1), dann Gewichte und zurückgehaltene Gruppen prüfen (E2) und den Bezug getrennt modellieren (E3). E4 entscheidet je Gruppe.
- Vor Wiedervorlage P12 klären. D1 mit zwei Gruppen zu je fünf Personen durchführen. In Runde zwei je Frage mindestens vier richtige Antworten ohne Hilfe verlangen, sonst überarbeiten und mit neuer Gruppe erneut prüfen. Danach D2 neu einfrieren und D-P unabhängig durchführen.
- Die Leitung hält in einer **neuen Fassung** je Teilmodell Stand, Beschluss, Begründung, abweichende Voten, Bedingungen und Termin fest. Für M5 zusätzlich Datenweg, Zuständigkeit, intern und extern neu geschätzte Tage, Budget, Finanzierung und Datum separat beschließen. Auch eine erfolgreiche Prüfung bewirkt keine automatische Freigabe.

## Offline prüfen und nachkalkulieren

Im Projektstamm ab Python 3.9 mit der Standardbibliothek ausführen. Für lokale Schätzungen nur aggregierte Werte außerhalb des Repositories verwenden.

```sh
python3 -B pilot/d3/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_d3.py'
python3 -B pilot/d3/pruefen.py --vorlage > ../pilot-aufwand.json
# Nach Erfassung der Summen
python3 -B pilot/d3/pruefen.py --daten ../pilot-aufwand.json
```

Je Paket die vereinbarten Minuten je Tag, Ist und Rest in ganzen Minuten sowie Personal- und Sachmittel in Cent eintragen. Nacharbeit ist im Rest enthalten. Fehlende Angaben bleiben `null`. Jede Summe bleibt offen, wenn ein nötiger Wert fehlt. Wie bei [P12](../../forschung/p12/aufwand.py) werden Tage erst nach der Addition auf drei Nachkommastellen gerundet. Die Prognose ist Ist plus Rest, ohne automatisch aufgeschlagene Reserve. Externe Eingaben sind ungeprüfte Kalkulationsdaten. Sie ändern keinen Beschluss. Geänderte Belege erfordern eine neu geprüfte Fassung der Vorlage.
