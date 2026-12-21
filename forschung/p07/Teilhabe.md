# Was ein fehlender Euro über die Lebensqualität aussagt

[Messplan P07](README.md) · [Messregeln](teilhabe.py) · [Gegenproben](../test_teilhabe.py) · [Kunstversuch zu verschobenen Ausgaben](../../pilot/pruefungen/lohn2015/ruecktest/simulation/Aufschub.md)

Ein Haushalt kann ein Treffen versäumen, obwohl er es sich leisten könnte. Ein anderer kann über eine kostenlose Veranstaltung Kontakte pflegen, obwohl Geld für eine Einladung fehlt. Die neue Messung trennt finanzielle Möglichkeiten, tatsächliche Teilnahme und Selbstauskunft. Sie setzt zugelassene und geprüfte Eingaben voraus. Die Tests verwenden ausschließlich Kunstfälle. Es gibt keine automatische Verbindung zwischen einem Modellbudget und einer Befragungsantwort.

## S7 · Erhebliche materielle und soziale Entbehrung

Für die heutige Definition verwenden wir die [Eurostat-Regeln einschließlich der Zuordnung bei Kindern](https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/99141.pdf#page=1) und den [deutschen Glossareintrag von Destatis](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Glossar/materielle-und-soziale-entbehrung.html). Für die Grenze von genau 16 Jahren folgen wir der ausdrücklichen englischen Definition ab 16. Diese heutige Messprobe ist weder eine historische Eingabe für die Prognose Ende 2014 noch eine Rückrechnung der damaligen amtlichen Quote.

Pro Haushalt einmal sieben Angaben zu unerwarteten Kosten, Urlaub, Zahlungsverpflichtungen, Mahlzeiten, Wärme, Fahrzeugzugang und Möbelersatz erfassen. Ab dem Alter von 16 Jahren sechs persönliche Angaben zu Internet, Kleidung, Schuhen, eigenem Geldbetrag, Freizeit und Treffen ergänzen. Für jeden Punkt sind die Formulierung, die Frist und die Ausfallcodes der jeweiligen Erhebung vor der Zuordnung zu prüfen. `zu_teuer` steht für finanzielle Unmöglichkeit, `verfuegbar` für gedeckten Zugang, `anderer_grund` für eine belegte andere Ursache und `null` für ungeklärt. Bei widersprüchlichen Gründen bleibt die Antwort offen.

Für Personen ab 16 genügen sieben von 13 Einschränkungen. Kinder unter 16 erhalten pro persönlichem Merkmal das Ergebnis der Auskunftspersonen ab 16 im eigenen Haushalt. Mindestens die Hälfte der gültigen Antworten muss die Einschränkung bestätigen. Hier zählen Personen, keine Hochrechnungsgewichte. Ohne gültige Antwort bleibt das Merkmal offen. Für Kinder müssen zusätzlich mindestens drei der sieben Haushaltsmerkmale zutreffen. Es geht um den Kontext des Kindes. Die bisherige einfache Zählung in `messung.py` allein kann diese Bedingung nicht prüfen.

Die Funktion `s7` erwartet eine Liste von Haushalten mit `merkmale` und `mitglieder`. Jedes Mitglied hat eine eindeutige pseudonyme Kennung `id`, `alter`, ein positives Personengewicht `gewicht` und `merkmale` (unter 16 immer `null`). Die Schlüssel stehen in HAUSHALT und PERSON. Die gewichtete Quote bezieht alle Personen der jeweils betrachteten Gruppe ein. Personen mit ungeklärtem Status zählen nur zur Obergrenze. Ohne Nenner bleibt die Quote offen. Zusätzlich zu der Mehrheitsregel mit gültigen Antworten berechnet `ausfallgrenze` die Extreme bei gegensätzlicher Ergänzung aller fehlenden Antworten. Beide Intervalle kennzeichnen fehlende Information. Stichprobenfehler müssen gesondert berechnet werden.

**Gegenprobe.** Zwei Personen ab 16 mit Gewichten 1 und 7 und ein Kind mit Gewicht 2 teilen drei Einschränkungen. Die erste Person hat vier weitere, die zweite keine. Die hälftige Zustimmung genügt für die Zuordnung aller vier Punkte zum Kind. Damit erfüllen die erste Person und das Kind das Kriterium. Das ergibt gewichtet 3 von 10. Bei nur zwei gemeinsamen Einschränkungen könnte selbst ein Kind mit allen sechs zugerechneten persönlichen Merkmalen das Kriterium nicht erreichen.

## R3 und R4 · Liquide Mittel und tatsächliche Fristen

- `r3` addiert sofort zugängliches Kontoguthaben und Bargeld und zieht sofort fällige Rückstände ab. Alle drei Beträge in Cent ohne doppelt gezählte gemeinsame Konten. Ein negativer Saldo bleibt erhalten. Kreditrahmen, zukünftige Zahlungen und noch nicht fällige Raten gehören nicht dazu.
- `r4` prüft je Haushalt Wohn- und Energiefälligkeiten der letzten zwölf Monate bis einschließlich Stichtag, ab dem Tag nach dem Vorjahresdatum. Jede eindeutige Verpflichtung enthält `id`, `art` (wohnen oder energie), wirksame `frist` nach einer vereinbarten Stundung, den Tag der vollständigen Zahlung `bezahlt` oder `null` für noch offen und `geldmangel` als wahr, falsch oder unbekannt. Stand jeweils nach Ablauf des Stichtags. Eine verspätete Zahlung zählt nur bei finanziellem Grund. Bei ungeklärtem Zahlungsverlauf den Bestand als unvollständig markieren und den unbestätigten Posten nicht als erwiesenen Ausfall eingeben. Ein belegter Rückstand genügt für ein Ja. Für ein Nein muss die Erfassung vollständig sein. Diese Projektregel unterscheidet sich von der breiteren Zahlungsfrage für S7.

## G3 · Freiwillige Teilnahme

`g3` verlangt für die 28 Tage vor dem Befragungstag je zwei Angaben zu freiwilliger gemeinschaftlicher Aktivität vor Ort und digital. Ein Tag mit beiden Formen zählt in der Vereinigung einmal. Ein nicht beobachteter Tag bleibt im Kalender mit zwei offenen Angaben. Beispiel für den 30. Januar ist `{"2016-01-30": [true, null]}`. Der gemeinsame Tag steht fest, die digitale Teilnahme ist offen. Die drei Bereiche liefern Grenzen für die Tageszahl. Erst dann können Antwortverteilungen nach vorher festgelegten Gruppen entstehen. Erwünschte Teilnahme, Einsamkeit, finanzielle Sorgen und Lebenszufriedenheit benötigen eigene Angaben.

## Arbeitsmappe für alle 58 Messgrößen

[Generator](arbeitsmappe.py) · [Tests](../test_arbeitsmappe.py) · [Fallzahlverfahren](planung.md)

```sh
python3 -B forschung/p07/arbeitsmappe.py --ausgabe output/forschung/teilhabe/p07
python3 -B -m unittest discover -s forschung -p 'test_teilhabe.py'
python3 -B -m unittest discover -s forschung -p 'test_arbeitsmappe.py'
```

Die TSV-Übersicht enthält die vorhandenen Definitionen und für die 43 Ergänzungen einen Vorschlag für die Beobachtungseinheit. In `karten.json` stehen die Felder aus P03, soweit zugeordnet, die Regeln zum Ausfall und die Prüffragen zu Gruppen, Sprachen und Erhebungswegen. Leere Listen von Datenwegen bedeuten weiterhin fehlende eigene Zuordnungen.

Für jede betrachtete Teilgruppe eine getrennte Kopie der `eingaben.json` mit Quellen und Planungswerten bearbeiten. Alle 58 Kennungen erhalten, Unbekanntes als `null` belassen. Keine Einzeldaten oder Klarnamen eintragen. Besonders die Zielgenauigkeit, Vergleichbarkeit, Rohcodes und Herkunft der Vorperioden müssen vor der Festlegung belegt werden. Bei E2 und P4 die Klassengrenzen einschließlich 0 und 100 in Prozent angeben, links einschließlich und rechts ausschließlich, letzte Klasse einschließlich 100. Ohne Anteilsannahme nutzt die Planung die maximale Varianz. Die Namen der Eingaben und Sonderregeln für L1, K1 und S1 folgen der [Planungsrechnung](planung.py).

```sh
python3 -B forschung/p07/arbeitsmappe.py --eingaben output/forschung/teilhabe/p07/eingaben.json --ausgabe output/forschung/teilhabe/p07-pruefung
```

Der Prüfbericht trennt offene Parameter von fehlenden Nachweisen. Die Eingaben sind durch Kennung und Prüfsumme an die Karte gebunden. Auch ein berechenbarer Stichprobenvorschlag mit vollständig ausgefüllten Textfeldern lässt die Freigabe offen. Die unabhängige Prüfung und ein geeigneter Datenzugang bleiben nötig. Die neuen Unterlagen ergänzen das unveränderte P11-Paket der Fassung 1 und sind separat in den Prüfauftrag aufzunehmen.
