# Von öffentlichen Ausgaben zum privaten Lebensbudget

[Ergebnisse](Lebensbudget.md) · [Jahresrechnung](ausgabenpfad.py) · [Ersparte Rechnungen](lebensbudget.py) · [Ausgabenvarianten](ausgabenband.py) · [Vergleich](budgetvergleich.py) · [Tests](../../test_lebensbudget.py)

## Drei Schritte auf denselben Konten

1. **Vorher** gilt der [Stand mit den Gegenfinanzierungen aus #80](Restfinanzierung-Methode.md). Er enthält direkte Steuern, Transfers, die Zahlungsströme aus Rente und Pflege, Erbschaften und das Sparvermögen. Er enthält bereits die acht zusätzlichen Gegenfinanzierungen. Wir übernehmen daraus die Haushalte, Laufzeiten, Finanzierungswege und die Referenz.
2. **Mit Ausgaben** ergänzt die [Ausgaben aus #80 und #84](../ausgaben/Methode.md) einschließlich direkter Geldleistungen und Nettolöhne. Nach der neuen Finanzierung verändern sich verfügbare Mittel, private Ersparnisbildung, Kapitalerträge und gegebenenfalls spätere Steuern und Transfers. Wir berechnen den gesamten Pfad neu.
3. **Mit ersparten Rechnungen** addiert die erwarteten bisherigen Eigenzahlungen für Mittagessen, Tickets und Strom, die durch bereits finanzierte Leistungen entfallen. Wie in der [Nutzungsrechnung](../nutzen/Methode.md) behandeln wir das als zusätzlichen Spielraum für anderen Konsum. Wir unterstellen keine zusätzliche Geldanlage aus der Preisentlastung. Das ist eine eigene Annahme. Der Staat zahlt für die Leistung nur einmal. Das private Budget kann sich verbessern, während das Geldeinkommen unverändert bleibt.

Die Salden sind reale Barwerte in Euro von 2025 pro Person gegenüber der Referenz. Die Rechnung gewichtet mit der Überlebenswahrscheinlichkeit bis zum jeweiligen Alter und diskontiert mit real 2 % auf 2025 oder das spätere Geburtsjahr. Sie endet mit Alter 110, für den jüngsten Jahrgang 2110 also 2220. Bei den älteren Jahrgängen betrifft sie nur das verbleibende Leben ab 2026. Die Fortschreibung nach 2070 ist besonders unsicher.

## Welche Ausgaben zählen?

Wir gleichen die [37 Positionen mit ihren Programmbelegen](../ausgaben/ergebnisse/register.csv) für 2026–2029 mit den [Ausgabenbuchungen](../ausgaben/ergebnisse/konten.csv) und [Eigenzahlungen](../nutzen/ergebnisse/konten.csv) ab. Das separate NATO-Szenario aus #80 beruht auf einer späteren Bündnisvorgabe und bleibt außerhalb des Wahlprogrammvergleichs. Die sieben Positionen mit bezifferter privater Ersparnis sind die drei Mittagessensangebote, zwei Ticketpreissenkungen und zwei Stromnetzzuschüsse. Nur die zusätzlichen Zahlungen gehen in die Konten ein. Die Gesamtsalden der alten Bevölkerung mit 5.243 Profilen bleiben außerhalb der Rechnung.

| Programm | Hinzugenommene Ausgaben | Was erreicht das laufende Haushaltsbudget? |
|---|---|---|
| AfD | Geburtsprämie und Vorsorgedepot | Der sofort ausgezahlte Teil der Prämie. Guthaben und spätere Beitragsgutschriften bleiben getrennt. |
| BSW | Forschung, erstes Vereinsjahr, Sprachförderung und Mittagessen | Ersparte Essensbeiträge. Bei Vereinsbeiträgen fehlen bisherige Zahlungen. |
| CDU/CSU | Forschung, Sprache, Digitalpakt, Frühstart-Depot, Sold und Sport | Zusätzlicher Nettosold. Das Depot bleibt gebunden. |
| FDP | Digitalpakt und Sprachförderung | Eine private Ersatzrechnung ist für diese Leistungen nicht belegt. |
| Grüne | Forschung, Entwicklungshilfe, Stromnetze, Solar, Ticket und Elterngeld | Elterngeld und ersparte Ticket- und Stromkosten. |
| Die Linke | Mittagessen, Sport, Entwicklungshilfe, Ticket, Elterngeld, Klimafonds, Wohnen, Bildung, Pflege- und Lehrpersonal | Nettolöhne, Elterngeld und ersparte Essens- und Ticketkosten. |
| SPD | Essen, Digitalpakt, Entwicklungshilfe, Stromnetze, Jugendpass, Elterngeld und Heimkostendeckel | Elterngeld, Essen und ab 2027 Strom. Der Heimkostendeckel bleibt im bisherigen Pflegekonto. |

**Abgleich mit #82.** Der [Pflegepfad](pflege.py) rechnet bei der SPD bereits den Deckel von monatlich 1.000 € auf den pflegebezogenen Eigenanteil je nach Heimkosten und stationärem Bedarf. Die pauschalen 2 Mrd. € aus #80 erscheinen unter `schon_pflege` und entfallen als Zusatzbuchung. Somit kommen 36 der 37 Positionen hinzu. Bei der AfD ist die Depotregel in den [Quellen](regeln.csv) erwähnt, im Rentenzahlungsstrom bestand dafür noch keine Einzahlung. Die zusätzlichen Pflegekräfte der Linken sind ein Lohnaufwand. Die Übernahme vorhandener Eigenanteile bleibt separat. Mögliche Überschneidungen mit der Finanzierung der bisherigen Pflegeeinrichtungen sind empirisch offen.

**Gegenkonten.** Bei neuen Löhnen mindert der in #80 angenommene Steuer- und Beitragsrückfluss von 40 % die Bruttoausgabe. Nettolöhne und zusätzliche Geldleistungen erhöhen einmal den individuellen Geldsaldo und damit den zu deckenden Bedarf. Für sonstige Leistungen, Depots und Auslandszahlungen wird nur die staatliche Seite in der Restfinanzierung erfasst. Der Mehrbedarf erhöht das allgemeine Konto. Die getrennte Renten- und Pflegefinanzierung wird nicht verändert. Zusätzliche individuelle Beitragsansprüche, Transferanrechnung, Verdrängung anderer Arbeit und Arbeitgebernebenkosten aus den neuen Stellen sind offen.

## Zeitliche Grenzen

Der Vergleich beginnt 2026. Jede Zahlung setzt ein noch geltendes Programm voraus. Vier, acht und zwanzig Jahre enden 2029, 2033 und 2045. Bei dauerhafter Geltung gelten weiterhin die folgenden zeitlichen Grenzen.

- Bis 2029 gelten die Jahreswerte aus #80. Die Werte für Forschung und zusätzliches Lehrpersonal steigen bis 2030 linear auf den dort unterstellten Zielbetrag. Sold und Pflegepersonal erreichen die angesetzten Stellenzahlen 2029.
- Die Förderung von Solargeräten und die Sportmilliarde der Union enden nach vier Jahren. Der Digitalpakt endet nach fünf Jahren, die Sportförderung der Linken nach 15 Jahren. Für die Bildungsinvestitionen der Linken werden 100 Mrd. € über acht Jahre verteilt. Im engen Ausgabenfall sind es zehn, im weiten vier Jahre.
- Die AfD-Depoteinzahlungen wachsen mit den neuen Jahrgängen bis zu 18 vollen Jahrgängen. Jeweils ein halbes Jahr entfällt auf Eintritt und Ausscheiden. Das Frühstart-Depot der Union setzt von Beginn an alle vorgesehenen Altersklassen an. Die Rechnung erfasst die Finanzierung der Einzahlungen. Für eine Bewertung der späteren privaten Auszahlung fehlen ein einheitliches Auszahlungsrecht und Renditeannahmen. Ein Programmende beendet hier weitere Einzahlungen auch für bereits begünstigte Kinder. Die neu gestundete Hälfte der AfD-Geburtsprämie im mittleren Ansatz bleibt als offener Anspruch ausgewiesen. Eine spätere Einlösung wird nicht simuliert.
- Die übrigen jährlichen Beträge bleiben real auf dem letzten erreichten Stand. Das unterstellt insbesondere einen fortgesetzten Mittelabfluss bei Klimafonds, Wohnungsbau und Entwicklungszusammenarbeit. Die fixierten Volumina werden jährlich auf die dann vorhandene Bevölkerung verteilt. Die Beträge je Person können sich dadurch ändern. Bereits entstandene Unterschiede bei Vermögen und Schulden wirken über das Programmende hinaus.

## Wem werden die Leistungen zugeordnet?

Die [20.100 synthetischen Profile](../steuer/spitze/Methode.md) liefern Einkommen, Familienzusammensetzung, Kinderalter, Vermögensrang und modellierten Leistungsbezug vor der Reform. Wie in der [Steuerbrücke](Lebenskonten-Methode.md) werden gemeinsame Beträge unter den Erwachsenen einer Einheit aufgeteilt, getrennt nach Personen mit und ohne Rentenbezug in sechs Vermögensgruppen. Kinder erhalten denselben Betrag nicht noch einmal. Für jede Leistungsart verteilen wir das vorgegebene Jahresvolumen proportional zu den Gewichten der jeweils lebenden Erwachsenen. Die gewichtete Summe ist somit vorgegeben. Neu geschätzt wird die Verteilung.

- Die Geburtsprämie folgt der Zahl der Kinder unter einem Jahr, das Elterngeld der Zahl unter zwei Jahren. Neue Löhne richten sich nach dem Ausgangslohn. Der konkrete Beruf ist unbekannt.
- Die bisher bezahlten Essensbeiträge hängen von Kinderalter und Nutzung ab. Wie in #84 setzen wir sie bei modelliertem Bezug von Bürgergeld, Grundsicherung, Wohngeld oder Kinderzuschlag auf null. Die Zuordnung gilt vor der Zusammenfassung zu Gruppen. Die Normalisierung hält die getrennten Jahresbeträge für Kita und Schule aus #84 fest.
- Die Lebenszeitkonten enthalten keine beobachteten Geburtszeitpunkte der Eltern. Daher legen wir ein dreieckiges Altersgewicht über die Ränge ohne Rentenbezug. Es erreicht sein Maximum beim angenommenen Elternalter bei Geburt von 31 Jahren plus dem angesetzten Kinderalter von 0, 0,5, 3 beziehungsweise 11 Jahren. Zwölf Jahre vor und nach dem Maximum sinkt das Gewicht auf null. Das Mindestalter im Erwachsenenmodell ist 20. Die Gegenproben mit 27 und 35 Jahren verschieben nur die Zuordnung der Essensbeiträge. Geburtsprämie und Elterngeld behalten ihr Ausgangsprofil. Eine echte Familienbiografie fehlt.
- Das Deutschlandticket wird als erwarteter Durchschnitt je erwachsener Person verteilt. Grundlage sind 62,4 % Standardtickets. Netzentlastungen folgen dem Stromverbrauch nach Haushaltsgröße. Für den Hauptlauf übernehmen wir 60 % Weitergabe. Die [Quellen und Formeln](../nutzen/Methode.md) enthalten die Preis- und Nutzungsannahmen. Eine persönliche Nutzung wird damit nicht nachgewiesen.

## Welche Stabilität wird geprüft?

Pro Laufzeit kombinieren wir die vier [Finanzierungen des allgemeinen Kontos](Gegenfinanzierung-Methode.md) mit den vier Wegen für Rente und Pflege. Die Kombinationsnamen nennen zuerst den allgemeinen Weg und dann den Sozialweg. `netto_mix` bedeutet Nettoumlage und bisheriger Finanzierungsmix. Schulden und Guthaben werden wie zuvor mit 1 % real verzinst und von 2071 bis 2100 abgebaut.

| Prüfung | Was wird verändert? |
|---|---|
| Finanzierung | Alle 16 Kombinationen bei gleicher Laufzeit, dann alle 64 zusammen. |
| Private Entlastung | Neben dem mittleren Ansatz fünf Varianten. Eng berücksichtigt weder die Netzentlastung noch gelegentliche Schulessen. Weit übernimmt volle Weitergabe beim Strom und die gesamte Ticketförderung. Eine andere Zuordnung verteilt Tickets nach Personenzahl und gewichtet Schulessen zusätzlich nach Einkommen. Zwei weitere Varianten verschieben das Elternalter. |
| Transaktionssteuer | Bei BSW, Linken und SPD werden alle Finanzierungs- und Entlastungsvarianten mit vollständiger Weitergabe der Steuer an private Anleger wiederholt. |
| Höhe der Ausgaben | Zwei zusätzliche Läufe je Partei und Laufzeit mit den [engen und weiten Annahmen aus #80](../ausgaben/Methode.md), bei fester Finanzierung `netto_mix` und ohne Weitergabe der Transaktionssteuer. Ticket- und Stromersparnisse werden am jeweiligen Aufwand neu bemessen. Die Essensersparnis wird bei geringerem Aufwand proportional auf diesen begrenzt. |

Damit entstehen 448 reguläre Finanzierungspfade, 192 Pfade für die Weitergabe und 56 zusätzliche Ausgabenpfade. Die sechs Ansätze für private Entlastung benötigen bei unverändertem Geldkonto keine sechs neuen Schuldensimulationen. Die engen und weiten **öffentlichen Ausgaben** werden nur im Hauptfinanzierungsweg geprüft. Die gemeinsame Stabilität bezieht sich auf die Menge tatsächlich berechneter Fälle. Es handelt sich um Szenarien, keine Wahrscheinlichkeiten.

## Tabellen

- [Jahreswerte](ergebnisse/ausgabenjahre.csv) zeigen den unbefristeten Ausgabenpfad vor dem jeweiligen Programmende in Mrd. € von 2025. `mehr` entspricht `brutto` abzüglich `rueckfluss` und zugleich der Summe aus `direkt` und `extern`. `erspart` ist Teil der finanzierten Leistungen. [Staatskonten](ergebnisse/ausgabenkonten.csv) und [Konten mit Weitergabe](ergebnisse/anlegerkonten.csv) zeigen neun Stichtage pro Variante. `rueckwirkung` ist die Änderung des Bedarfs über die unmittelbaren neuen Ausgaben hinaus.
- [Geldsalden](ergebnisse/ausgabengeld.csv) und [Geldsalden bei Weitergabe](ergebnisse/anlegergeld.csv) enthalten die 16 Werte vor Gutschrift der vermiedenen Eigenzahlungen. Die Tabelle [Lebensbudget](ergebnisse/lebensbudget.csv) schlüsselt direkte Zahlungen und Entlastung in Euro je Person auf. Nur `erspart` oder alternativ genau eine der fünf Gegenproben wird zum jeweiligen Geldsaldo addiert. Die Spalten `geburtspraemie`, `eltern` und `lohn` sind bereits im Geldsaldo enthalten.
- Das [Ausgabenband](ergebnisse/ausgabenband.csv) zeigt die drei Budgetsalden bei fester Finanzierung. Der [Vergleich](ergebnisse/budgetvergleich.csv) enthält die Richtungen vor der Erweiterung, nach der Finanzierung und nach Berücksichtigung der Eigenzahlungen. `minimum` und `maximum` gelten für das mittlere Budget. `nutzung` umfasst zusätzlich Entlastungsvarianten und die Weitergabe der Transaktionssteuer. `zusammen`, `tief` und `hoch` umfassen auch das Ausgabenband. Zeilen mit `dauer=alle` bündeln die Laufzeiten. Die drei Wechselzahlen vergleichen jeweils exakt dieselben Finanzierungswege. Alle Richtungen verwenden eine Toleranz von einem halben Cent. Die ausgewiesene Zusatzschwelle von 1.000 € ist frei gewählt.

## Reproduktion

Vom Repository-Stamm mit den versionierten Eingangstabellen ausführen.

```sh
python3 -B -m forschung.simulation.alter.ausgabenpfad
python3 -B -m forschung.simulation.alter.lebensbudget
python3 -B -m forschung.simulation.alter.ausgabenband
python3 -B -m forschung.simulation.alter.budgetvergleich
python3 -B -m unittest forschung.test_lebensbudget
python3 -B -m forschung.simulation.alter.finanzansicht --mit-ausgaben
```

Die ersten vier Befehle vergleichen die neu erzeugten Tabellen mit der gespeicherten Fassung. Zum Erneuern jeweils `--schreiben` ergänzen. Die Berechnung läuft seriell. Für die Offline-Ansicht genügt der letzte Befehl. Danach `output/forschung/lebensbudget-82/index.html` lokal öffnen.
