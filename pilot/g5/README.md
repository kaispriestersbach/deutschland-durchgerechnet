# G5 · Was ändert sich, wenn ein Transfer neue Nachfrage auslöst?

[Auftrag #30](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/30) · [Modell](modell.py) · [Prüfung und Ausgaben](pruefen.py) · [Gegenproben](../test_g5.py)

**Technischer Stand G5.1 vom 20.12.2026.** In der erfundenen Testwirtschaft geben die Haushalte bei festen Preisen 721,15 € mehr aus, wenn sie 1.000 € zusätzlich erhalten. Bei knapper Kapazität sind es 642 €. Ein Teil davon entfällt auf höhere Preise. Die Differenz entsteht aus den gesetzten Rechenregeln. Über das BIP, reale Parteiprogramme oder nationale Multiplikatoren lässt sich daraus nichts ableiten.

**Kopplungsentscheidung.** Alle empirischen Schnittstellen bleiben gesperrt. [G1](../g1/README.md) liefert allein den technischen Außenpfad. Die Prüfung umfasst 2 Pfade × 5 Varianten × 2 Arme × 21 Jahre. Eine unabhängige fachliche Entscheidung steht aus.

## Gegenüberstellung unter derselben Außenwelt

Basis und Reform starten 2025 ohne Staatsschuld. Nur die Reform zahlt 2026–2045 jedes Jahr 1.000 € an die Haushalte. Nominale Jahresbeträge stehen im JSON in Cent. Das Modell unterstellt die unveränderte Fortsetzung nach 2029. Es benutzt weder Bevölkerungsgewichte noch damaliges Wahlwissen. Alle Parameter sind Testannahmen. Das Vergleichsjahr für Preis- und Mengenindizes ist 2025.

| Reform minus Basis, W2 konstant ab 2026 | Konsum | davon Importe | Bruttolohn | Arbeitsstunden | realer Stundenlohn |
|---|---:|---:|---:|---:|---:|
| Ohne Reaktion, statisch | 0 € | 0 € | 0 € | 0 | unverändert |
| Fester Inlandspreis, 60 % | +721,15 € | +144,23 € | +288,46 € | +14,423 | unverändert |
| Kapazitätsgrenze, 60 % | +642,00 € | +128,40 € | +100,00 € | +5 | −0,59 € |
| Fester Inlandspreis, 40 % | +450,45 € | +90,09 € | +180,18 € | +9,009 | unverändert |
| Fester Inlandspreis, 80 % | +1.030,93 € | +206,19 € | +412,37 € | +20,6185 | unverändert |

Die ersten drei Zeilen prüfen verschiedene Modellstrukturen. Die letzten beiden verändern allein die marginale Konsumneigung. Ein Betrag über 1.000 € ist bei wiederholter Verwendung der neu verdienten Löhne rechnerisch möglich. Die Beträge sind jährliche Zahlungen. Erstimpuls und spätere Konsumreaktion dürfen nicht addiert werden.

**Schock statt Parameterwechsel.** Beim G1-Pfad `bruch` sind bis 2029 sämtliche Ergebnisse beider Pfade identisch. Ab 2030 fallen Exportnachfrage, Investitionsvolumen und Produktivitätsindex auf 90, 95 und 98. Import- und Energiepreise steigen auf 110 und 120, der Zins um 100 Basispunkte. Die vorgegebene Handelshürde ist bereits Teil des Pfads. Sie erzeugt keinen weiteren Abschlag. Bei festen Inlandspreisen und 60 % Konsumneigung beträgt die Reformdifferenz jetzt +724,13 € Konsum und +295,56 € Bruttolohn pro Jahr. Im Modell braucht dieselbe zusätzliche Menge bei niedrigerer Produktivität mehr Arbeit. Der Effekt ist weder ein Vorteil des Bruchs noch eine geschätzte Handelsreaktion.

## Wie die Rechnung funktioniert

Die Aufteilung in direkte Wirkung und bedingte Reaktionen orientiert sich an der Abgrenzung des [ZEW, Q03](https://www.zew.de/publikationen/reformvorschlaege-der-parteien-zur-bundestagswahl-2025-finanzielle-auswirkungen) und den ausdrücklich unsicheren Zweitrundeneffekten beim [DIW, Q04, S. 1–3](https://www.diw.de/documents/publikationen/73/diw_01.c.936232.de/diw_aktuell_106.pdf#page=1). Keine Verhaltenszahl wird aus diesen Untersuchungen übertragen.

1. **Sockel.** Haushalte kaufen jährlich für 8.000 € im Inland und 2.000 € im Ausland. Zusätzlich kaufen ausländische Kunden zum konstanten Exportpreis Güter für 26.000 € mal Exportindex / 100. Der Betrieb bezieht Energie für 1.000 € mal Energiepreisindex / 100 und importiert Ersatzgüter für 1.500 € mal Investitionsindex / 100 mal Importpreisindex / 100. Die Ersatzinvestition hält im Test den Betrieb aufrecht. Es gibt keinen zusätzlichen Kapazitätsaufbau.
2. **Lohn und Abgaben.** Bei Produktivitätsindex 100 entstehen je 40 € inländischer Produktion zu Preisen von 2025 eine Arbeitsstunde und 20 € Bruttolohn. Die reale Absatzmenge wird durch den Produktivitätsfaktor geteilt. Die Lohnsumme wird auf Cent gerundet, die Stunden folgen aus der Lohnsumme geteilt durch 20 €. Es gibt keine Kopfzahl. Lohnsteuer und Sozialbeitrag betragen 20 % und 10 % des Bruttolohns. Eine Grundzahlung an die Haushalte in Höhe der vorab errechneten Basissteuer hält den Basishaushalt des Staates ausgeglichen. Dieser Betrag bleibt in beiden Armen gleich.
3. **Konsum.** Im statischen Lauf sparen die Haushalte den gesamten Transfer. Bei Reaktion wird der Zusatzkonsum als Anteil der Differenz des verfügbaren Einkommens neu berechnet. 20 % des zusätzlichen nominalen Konsumbudgets gehen an das Ausland. Nur die übrigen 80 % können die inländische Arbeitsnachfrage erhöhen.
4. **Engpass.** Der Betrieb liefert in dieser Variante höchstens 200 € zusätzliche Konsumgüter zu Basispreisen. Der gesamte inländische Konsumbetrag geteilt durch die verfügbare Inlandsmenge zum Basispreis ergibt den Preisfaktor. Die Preiserhöhung betrifft auch den bisherigen Inlandswarenkorb. Überschüssige Erlöse verbleiben beim Betrieb. Der Verbraucherpreisindex gewichtet den Inlandspreis mit 80 % und den Importpreis mit 20 %. 10.000 Basispunkte entsprechen dem Ausgangsniveau. Der nominale Stundenlohn geteilt durch diesen Faktor ergibt den Reallohn in Preisen von 2025.
5. **Finanzierung.** Der Staat nimmt den Transfer zuzüglich Zins abzüglich zusätzlicher Steuer im Ausland auf. Auf die Anfangsschuld fallen 2 % plus G1-Zinsänderung an. Es gibt keine Tilgung. Sozialbeiträge verbleiben bei der Sozialkasse. Die Buchungen erfolgen erst nach Konvergenz und genau einmal pro Zweck. Zusätzliche Eingänge, auch scheinbar ausgleichende, sind gesperrt.

### Handrechnung für 2026 bei Festpreis

Ohne Rundung gilt im konstanten Pfad für den zusätzlichen Konsum C in Euro

```text
C = 0,60 × (1.000 + 0,70 × 0,50 × 0,80 × C)
C = 600 / (1 − 0,168) ≈ 721,15
```

Der erste Schritt enthält 600 € Konsum und darin 120 € Importe. Am Fixpunkt liegen die zusätzlichen Importe bei 144,23 €. Der Lohn steigt um 288,46 €, die Lohnsteuer um 57,69 € und die Beiträge um 28,85 €. Das verfügbare Einkommen steigt um 1.201,92 €, die Ersparnis um 480,77 €. Die Kreditaufnahme beträgt 942,31 €. Die Zinsen darauf sind 2027 im konstanten Pfad 18,85 €.

**Konten des Reformarms 2026 in Euro.** Die doppelseitigen Zahlungen folgen dem [Buchungsprinzip bei Eurostat](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Building_the_System_of_National_Accounts_-_basic_concepts). Die Trennung von Zahlungsströmen und Forderungen orientiert sich an den [Sektorkonten](https://ec.europa.eu/eurostat/en/web/sector-accounts/methodology). Das vereinfachte Kassenbuch deckt nur die benannten Vorgänge ab.

| Sektor | Zahlungssaldo einschließlich Kredit | Veränderung des Nettogeldvermögens |
|---|---:|---:|
| Haushalte | +5.780,77 | +5.780,77 |
| Betriebe | +14.788,46 | +14.788,46 |
| Staat | 0,00 | −942,31 |
| Sozialkasse | +1.728,85 | +1.728,85 |
| Ausland | −22.298,08 | −21.355,77 |
| Summe | 0,00 | 0,00 |

Das Geldvermögen beginnt als Änderungsrechnung bei null. Die Auslandsschuld des Staates steht einer Forderung des Auslands gegenüber. Beide gehen genau einmal in die Vermögensänderung ein. `oeffentlich_netto_cent` summiert Staat und Sozialkasse am Jahresende. Der Kredit ist kein Einkommen. Die Auslandsposition kann negativ werden. Unbegrenzte Finanzierung ist eine starke Annahme. Bis Ende 2045 entstehen ohne Nachfrageantwort 24.297,37 € Staatsschuld im konstanten Pfad und 26.770,88 € beim Bruch. Die Rechnung prüft keine Tragfähigkeit.

## Grenzen der Übergaben

Jede Zeile bezeichnet eine eigene Testpopulation. Einheiten, Lieferjahr und Arm müssen vor einer späteren Übergabe zusammenpassen. Die sechs Felder stehen je Modul unter `module`. Ein leeres Feld hat keinen vereinbarten Lieferanten. Kein Feld gestattet bereits die Übernahme eines empirischen Parameters.

| Quelle | Nachfrage und Preise | Investition und Außenhandel | Beschäftigung und Reallohn |
|---|---|---|---|
| G1 | Import- und Energiepreisindex je Jahr | Investitions- und Exportnachfrageindex, Zinsänderung | Produktivitätsindex als Vorgabe. Menschen im Erwerbsalter sind keine Beschäftigten. |
| G2 | Bedingtes Jahreseinkommen in Cent von 2025. Preisumrechnung und gemeinsame Fälle fehlen. | Kein Eingang | Rentenzugang und Jahreslohn erlauben keine Übertragung auf die Arbeitsstunden hier. |
| G3 | Keine Nachfragefunktion aus Befragungswerten | Kein Eingang | Tagesminuten der Zeitprobe sind keine zusätzlichen Erwerbsstunden. |
| G4 | Energieausgaben in Preisen von 2025 je Kunsthaushalt | Investitionszeitpunkt ohne geprüften Importanteil | Erreichbarkeit belegt keine Beschäftigung. |
| G5 | Einzige Buchungsstelle für Konsum und Warenkorb dieses Falls | Importierte Ersatzgüter, Energie und Handelszahlungen | Stunden und realer Stundenlohn nur in der Testwirtschaft |
| G6 | Vergleich der ersten Konsumimporte im identischen Transferszenario | Vergleich der Finanzierung ohne Steuerrückfluss. Eigenständige Aufteilung der Partner und Investoren. | Kein Beschäftigungsparameter |
| G7 | Anmeldungen im monatlichen Vergabemodell | Plätze mit Vorlauf ohne nachgewiesenen Geldwert | Diensttausch belegt keine neue Beschäftigung und keinen Lohnsatz. |

Für G6 ist die isolierte Referenz der Erstimpuls von 120 € Importen und die Kreditfolge des statischen Arms. G7 prüft die Vergabe gegen eine Warteschlange. Die gemeinsame Prüfung darf Differenzen sichtbar machen. Die dort gemessenen Platz-, Zeit- und Handelsgrößen dürfen hier keinen weiteren Nachfrageimpuls auslösen.

## Abbruch und unabhängige Abnahme

```sh
python3 -B pilot/g5/pruefen.py --json
python3 -B -m unittest discover -s pilot -p test_g5.py
```

Die technische Grenze folgt [P09](../../forschung/p09/README.md). Der Lauf beginnt bei null Zusatzkonsum. Binnen höchstens 20 Schritten müssen die letzte Änderung und das separat nachgerechnete Residuum jeweils höchstens einen Cent betragen. Ein Zweierzyklus sperrt auch bei einem Cent Abstand. Im vorhandenen Raster beträgt das Residuum null. Auf halbe Cent wird kaufmännisch gerundet. Abweichende Pfade, eine doppelte Nachfragebuchung, ungültige Einheiten oder ein Bilanzrest verwerfen das Paar. Der statische Weg kann separat gestartet werden. Er ersetzt kein fehlendes Ergebnis.

**Unabhängiges Votum offen.** Vor einer Übernahme müssen unabhängige Fachleute je Modul die zulässigen Größen, Quellstände, gemeinsame Population und Preisbasis benennen. Sie sollen die Konten und die geschlossene Lösung ohne Modellausgabe nachrechnen, Armtausch und Überlappungen prüfen und für Nachfrage, Preise, Beschäftigung und Löhne vorab Fehlergrenzen gegenüber einer einfachen Fortschreibung festlegen. Dazu sind unabhängige Zeiträume einschließlich Konjunkturbrüchen nötig. Für 2035 und 2045 fehlen insbesondere Finanzierungslimits, Preis- und Lohnanpassung, Kapazitätsaufbau und belastbare Reaktionsparameter. Die Prüfer müssen ihre Entscheidung mit Datum, Interessenbindungen und Reichweite dokumentieren. Bis dahin bleibt jede wirtschaftliche Kopplung gesperrt.
