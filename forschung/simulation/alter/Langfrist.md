# Wie viel Entlastung bleibt nach Pensionen und neuen Rentenansprüchen?

**#82 · [Welche Haushalte gewinnen über ihre verbleibende Lebenszeit?](Lebensbilanz.md)** Die Folgerechnung verbindet Rentenzahlungen und Pflegevorteile mit der Finanzierung und prüft, wann die Bilanz kippt.

**#82 · [Wer bezahlt Rente und Pflege?](Finanzierung.md)** Neun Finanzierungswege zeigen, wie sich die Last bis 2070 auf Haushaltseinkommen, private Arbeitskosten und Staatsschulden verteilt.

**#82 · Arbeitsstand 23. Dezember 2026** · [Ausgangsrechnung](README.md) · [Jahreskonten](ergebnisse/oeffentlich.csv) · [Barwerte](ergebnisse/barwerte.csv) · [Gegenproben](ergebnisse/langfristproben.csv)

**Kein Programmausschnitt spart unter allen geprüften Annahmen langfristig öffentliche Mittel.** Im Hauptlauf bleibt nur bei CDU/CSU ein positiver Saldo. Er hängt von der angenommenen gesetzlichen Versicherung zusätzlicher Selbstständiger, der Auslegung des Rentenniveaus und der Bewertung späterer Zahlungen ab. Bei SPD und Grünen wechselt 2045 das Vorzeichen, sobald der Staat zusätzlich zum Arbeitgeberbeitrag auch den Eigenanteil seiner Beamten vollständig ausgleicht. 2070 sind beide Varianten selbst ohne diesen Ausgleich teurer als die Referenz.

Wir vergleichen die allgemeine Rentenversicherung, soziale Pflegeversicherung und die betroffenen öffentlichen Arbeitgeber einschließlich ihrer Versorgungsausgaben. Die Ergebnisse beziehen sich auf dieselben sieben Ausschnitte wie im [ersten Vergleich](README.md). Sie enthalten weder die vollständigen öffentlichen Haushalte noch sämtliche Kosten und Nutzen der Programme. Eine geringere öffentliche Belastung kann eine höhere private bedeuten.

## Was ändert sich pro Jahr?

Milliarden Euro in Kaufkraft von 2025 gegenüber dem jeweiligen Referenzjahr. **Plus bedeutet Entlastung, Minus Mehrbedarf.** Die erste Zahl zeigt nur die beiden Kassen nach der Neuberechnung der Ansprüche. Die drei folgenden Zahlen berücksichtigen auch Arbeitgeberkosten, Besoldungsausgleich und verbleibende Pensionen. Einzelwerte gerundet.

| Szenario | Kassen 2045 | Insgesamt 2035 | Insgesamt 2045 | Insgesamt 2070 |
|---|---:|---:|---:|---:|
| AfD | -15,3 | -13,1 | -15,3 | -13,9 |
| BSW | -71,3 | -95,4 | -90,8 | -104,4 |
| CDU/CSU | +5,7 | +6,2 | +5,7 | +2,2 |
| FDP | -21,6 | -18,5 | -21,6 | -28,1 |
| Grüne | +13,7 | -4,3 | -8,8 | -26,0 |
| Linke | -115,9 | -124,8 | -136,4 | -193,5 |
| SPD | +22,1 | +8,2 | -0,4 | -28,2 |

**Beispiel SPD 2045.** Von 22,13 Milliarden Kassenentlastung gehen 11,45 Milliarden Arbeitgeberbeitrag ab. Die Anrechnung bereits ausgezahlter neuer Renten auf spätere Pensionen spart im selben Jahr 0,37 Milliarden. Somit verbleiben 11,05 Milliarden, wenn die Beamten ihren Arbeitnehmeranteil selbst tragen. Ein voller Ausgleich kostet weitere 11,45 Milliarden. Im Ergebnis stehen rund 0,40 Milliarden Mehrbedarf. Der geringe Abstand zu null ist angesichts der Annahmen nicht belastbar. In der Rentenrechnung einschließlich Dienstherren verbleiben 6,63 Milliarden Entlastung, denen 7,03 Milliarden zusätzlicher Pflegebedarf in den öffentlichen Kassen gegenüberstehen.

**Welche Rolle spielt die Umstellung allein?** Ohne Einbeziehung der Beamten liegt die SPD 2045 bei 0,38 Milliarden Mehrbedarf, die Grünen bei 8,78 Milliarden. Beim vollen Ausgleich entspricht der zusätzliche Arbeitgeberaufwand zusammen mit dem Ausgleich weitgehend den Beitragseinnahmen aus der Umstellung. Die laufenden Altpensionen werden weitergezahlt. Auch der Wechsel ausschließlich neuer Beamter führt im Hauptlauf 2045 zu fast denselben Salden. Der Unterschied betrifft vor allem die Verteilung der Zahlungen zwischen Kassen, Dienstherren und Beschäftigten.

## Was wird aus den heute eingezahlten Beiträgen?

Wir summieren die jährlichen Differenzen von 2026 bis 2070 mit einem realen Rechnungszins von 2 % zum Ende 2025. Dann bewerten wir die nach 2070 noch fälligen Renten aus den bis dahin zusätzlich oder weniger erworbenen Punkten und den bereits erfolgten Wechseln des Rentenalters. Spätere anrechenbare Pensionen mindern die Restlast. Dadurch kann eine vorübergehende Kassenentlastung nicht allein wegen des gewählten Endjahrs als dauerhafte Ersparnis erscheinen.

| Szenario | Kassen bis 2070 | Mit Dienstherren bis 2070 | Restlast nach 2070 | Saldo nach Restlast |
|---|---:|---:|---:|---:|
| AfD | -431 | -431 | -40 | -391 |
| BSW | -2475 | -2903 | 264 | -3167 |
| CDU/CSU | +126 | +126 | 60 | +65 |
| FDP | -624 | -624 | 25 | -650 |
| Grüne | +54 | -293 | 161 | -454 |
| Linke | -3747 | -4196 | 410 | -4606 |
| SPD | +248 | -99 | 294 | -393 |

Die Beträge sind **Barwerte in Milliarden Euro**, keine Jahresbeträge. Die letzte Spalte zieht die vorletzte von der zweiten Zahlenspalte ab. Eine negative Restlast bedeutet geringere spätere Zahlungen. Der [zweite Stichtag 2045](ergebnisse/barwerte.csv) ist eine eigene Rechnung. Beispielsweise werden bei der SPD aus rund 67 Milliarden Entlastung bis 2045 nach 189 Milliarden Restlast rund 121 Milliarden Mehrbedarf. Die Stichtage dürfen nicht addiert werden.

Das ist eine Teilbilanz. Sie endet bei den bis zum Stichtag verdienten zusätzlichen Rechten. Allgemeine Leistungsversprechen für erst danach eintretende Rentner, neue Beitragsjahrgänge, spätere Pflegeausgaben und deren Finanzierung sind jenseits des Stichtags offen. Eine Zusatzrechnung in der Spalte `mit_bestandsplus` führt auch die bereits laufenden höheren Bestandsleistungen bis zum Tod fort. Sie verschlechtert den Saldo unter anderem bei den Grünen auf −545 und bei der SPD auf −484 Milliarden.

## Welche Annahmen entscheiden?

- **AfD.** Weniger Erwerbstätige und frühere Rentenzugänge senken langfristig auch die Ansprüche. Die rund 40 Milliarden geringere Restlast gleichen den vorherigen Mehrbedarf von 431 Milliarden im Hauptlauf nur teilweise aus. Für das westeuropäische Vergleichsziel bleibt der deutsche Prozentwert offen.
- **BSW.** Die spätere Anrechnung spart im Jahr 2070 rund 16,1 Milliarden Pensionen. Arbeitgeber- und Ausgleichszahlungen sowie die höheren Leistungen und die überwiegende Steuerfinanzierung der Pflege überwiegen. Der niedrigere Pflegebeitrag entlastet dabei auch öffentliche Tarifarbeitgeber. Ein Teil der Mehrbelastung des Bundes entlastet die privaten Beitragszahlenden.
- **CDU/CSU.** Der positive Barwert von 65 Milliarden kippt auf −4 Milliarden ohne zusätzlichen gesetzlichen Einbezug Selbstständiger, auf −340 Milliarden bei 48 % Niveau und auf −25 Milliarden bei 0 % Realzins. Im letzten Fall ändert sich allein die zeitliche Bewertung, die jährlichen Zahlungen bleiben gleich.
- **FDP.** Rund 577 Milliarden der 650 Milliarden Finanzierungslast stehen bei 2 % Realrendite als abgezinster Fondsbestand gegenüber. Ist dieser vollständig zur Deckung der schon eingerechneten Renten verfügbar, verbleiben rund 73 Milliarden Mehrbedarf. Bei −1 bzw. +4 % Realrendite reicht der Vermögenssaldo von −350 bis +306 Milliarden. Entstehen zusätzliche individuelle Auszahlungsansprüche gegen den Fonds, ist die volle Verrechnung zu günstig.
- **Grüne.** Schon bei Übernahme von rund 23 % des Arbeitnehmeranteils endet die Entlastung 2045. Auch bei Eigenzahlung durch Beamte verbleiben über den gesamten Zeitraum einschließlich Restlast 251 Milliarden Mehrbedarf. Ohne Anrechnung auf Pensionen und bei vollem Ausgleich sind es 693 Milliarden.
- **Linke.** Der Wechsel gesetzlich Versicherter in den früheren Ruhestand, das höhere Niveau und der erweiterte Pflegeumfang erzeugen zusätzliche Ausgaben. Die neuen Ansprüche aus der höheren Bemessungsgrenze werden mitbewertet. Die Rechnung unterstellt dabei proportional zusätzliche Punkte und kann die späteren Leistungen bei abgeflachter Gutschrift überschätzen.
- **SPD.** 2045 liegt die Schwelle für den Ausgleich des Eigenanteils bei rund 97 %. Voller Ausgleich führt ab 2045 zu jährlichem Mehrbedarf. Bei Eigenzahlung bleibt über die Gesamtlaufzeit einschließlich Restlast ein Minus von 190 Milliarden. Ohne spätere Anrechnung und mit vollem Ausgleich steigt es auf 632 Milliarden.

[Schwellen](ergebnisse/ausgleichsschwellen.csv) · [Ansprüche nach dem Stichtag](ergebnisse/nachlauf.csv) · [Daten, Gleichungen und Modellgrenzen](Versorgung.md)
