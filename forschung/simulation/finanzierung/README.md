# Wer trägt die Kosten, wer hat mehr im Budget?

**#80 · Interne Szenariorechnung vom 23. Dezember 2026** · [Rechenweg und Grenzen](Methode.md) · [Jahreskonten](ergebnisse/jahre.csv) · [26 Gruppen](ergebnisse/gruppen.csv) · [Kipppunkte](ergebnisse/wechsel.csv)

Wir rechnen die ausgewählten Regeln aller sieben Programme für dieselben 5.243 synthetischen Familienprofile. Sie stehen mit ihren Gewichten für 49,108 Millionen Kernfamilien einschließlich Alleinlebender und 83,513 Millionen Menschen. Arbeit, Bevölkerung und Zuordnung zu den Ausgangsgruppen bleiben für diesen Vergleich konstant. Die Modellrechnung ist ein interner Test. Aus den unterschiedlichen Programmausschnitten lässt sich keine Rangliste der vollständigen Programme ableiten.

**Beispiel Grüne.** Bei halber Umlage gewinnen im Modell 73 % der Einheiten. Die mittlere Veränderung beträgt trotzdem −77 € im Jahr. Den Gewinnen von zusammen 12,3 Mrd. € stehen Verluste von 16,1 Mrd. € gegenüber. Im obersten Einkommenszehntel liegt das Mittel bei −2.865 €. Der Median aller Veränderungen liegt bei +147 €. Eine Aussage über „den durchschnittlichen Haushalt“ würde die Verteilung verdecken.

## Wer gewinnt 2026?

Nach den enthaltenen Einnahmen und Ausgaben legen wir die Hälfte der verbleibenden öffentlichen Lücke proportional zum positiven Ausgangsnetto um. Den Rest finanzieren wir mit Kredit. Dieser **Mischfall ist eine gemeinsame Vergleichsannahme**. Die Eurobeträge sind jährliche Budgetänderungen je Einheit einschließlich Preisersparnis und Vermögensteuer. Die Anteile zählen gewichtete Einheiten. D1 und D10 sind das unterste und oberste Zehntel der Personen nach bedarfsgewichtetem Ausgangsnetto.

| Ausschnitt | Mittel € | Median € | Gewinn | Verlust | D1 € | D10 € | Mit Transferbezug € | Mit Altersrente € |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AfD | +1.273 | +205 | 63,2 % | 36,8 % | −222 | +4.471 | −476 | −143 |
| BSW | +2.000 | +2.189 | 90,2 % | 9,8 % | +420 | +550 | −275 | +1.034 |
| CDU/CSU | +579 | +298 | 60,9 % | 39,1 % | −593 | +3.542 | −955 | −278 |
| FDP | +1.174 | +633 | 61,8 % | 38,2 % | −148 | +6.109 | −667 | −549 |
| Grüne | −77 | +147 | 73,3 % | 26,7 % | +260 | −2.865 | +357 | +154 |
| Die Linke | +824 | +2.408 | 89,6 % | 10,4 % | +3.864 | −25.946 | +7.527 | +2.681 |
| SPD | −81 | +183 | 63,8 % | 36,2 % | −28 | −2.831 | −55 | −30 |

* **Familien.** Bei Paaren mit ein oder zwei Kindern gewinnen im Linke-Ausschnitt 75,1 %. Ihr Median liegt bei +4.622 €, ihr Mittel bei −1.832 €. Wenige hohe Belastungen bestimmen den Durchschnitt. Die Aufteilung von Einkommen auf Eltern und die modellierte Vermögensspitze sind unsicher.
* **Transferbezug.** Beim BSW gewinnt D1 im Mittel, während Einheiten mit Bürgergeld, Grundsicherung, Wohngeld oder Kinderzuschlag im Ausgangsfall im Mittel verlieren. Diese Gruppen überschneiden sich nur teilweise. Wir rechnen den Bezug an den jeweiligen Anspruchsgrenzen aus. Die Wirkung der zusätzlichen Umlage auf spätere Ansprüche bleibt offen.
* **Vermögen.** Im obersten zugeordneten PHF-Band ergeben sich im Mittel +3.315 € bei der AfD, +1.446 € beim BSW, +1.891 € bei der Union, +2.900 € bei der FDP, −1.279 € bei den Grünen, −15.214 € bei der Linken und −1.369 € bei der SPD. Das Band bezeichnet den oberen Bereich der Vermögensverteilung. Es enthält andere Fälle als D10. Erbschaften und die spätere Überwälzung von Firmensteuern auf Eigentümer fehlen.
* **Armut.** Beim BSW sinkt der Personenanteil unter der festen Ausgangsgrenze um 0,95 Prozentpunkte, bei mitwandernder Grenze steigt er um 1,48 Punkte. Das erste Maß fragt nach der bisherigen Kaufkraftschwelle des Geldeinkommens, das zweite nach dem Abstand zur neuen Mitte. Preis- und Vermögenseffekte zählen in beiden Armutsmaßen nicht mit. Die [Ausgangskalibrierung](../steuer/README.md) unterschätzt die Tiefe der Kinderarmut.

## Wer finanziert die Ausschnitte?

Alle Beträge in Mrd. € gegenüber dem Referenzpfad. Unter „Bedarf“ steht die 2026 nach Verrechnung der berücksichtigten Maßnahmen verbleibende öffentliche Lücke. Die Umlage wird bereits vom Haushaltssaldo abgezogen. Bei den Betrieben bedeutet ein Plus eine Entlastung. Die letzte Spalte enthält die kumulierte Zusatzschuld nach vier Jahren bei 1 % Realzins. Ein Minus dort ist ein Guthaben.

| Ausschnitt | Bedarf 2026 | Umlage | Kredit 2026 | Haushalte danach | Betriebe | Zusatzschuld Ende 2029 |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 138,0 | 69,0 | 69,0 | +62,5 | +6,5 | 278,0 |
| BSW | 219,0 | 109,5 | 109,5 | +98,2 | +11,3 | 442,9 |
| CDU/CSU | 93,0 | 46,5 | 46,5 | +28,4 | +18,1 | 190,5 |
| FDP | 174,8 | 87,4 | 87,4 | +57,7 | +29,7 | 348,3 |
| Grüne | 32,8 | 16,4 | 16,4 | −3,8 | +20,2 | 67,7 |
| Die Linke | 0,6 | 0,3 | 0,3 | +40,5 | −40,1 | −5,1 |
| SPD | 29,5 | 14,7 | 14,7 | −4,0 | +18,7 | 61,0 |

**Die ausgewiesenen Lücken gelten allein für die modellierten Ausschnitte.** Kredit verschiebt die Last. Wer später Zins und Tilgung trägt, ist offen. Der Finanzierungsspielraum nach Schuldenregeln wurde nicht ermittelt. Es wäre irreführend, aus diesen Werten auf die tatsächliche Neuverschuldung einer Regierung zu schließen.

Die [19 Buchungsposten pro Programm und Jahr](ergebnisse/konten.csv) zeigen die jeweiligen Gegenkonten. Die folgende Auswahl verbindet Programmstellen mit großen Beträgen im Modell 2026. Ein Posten kann mehrere Regeln und Wechselwirkungen enthalten. Die [Steuerzuordnung](../steuer/zuordnung.csv), die [weiteren Teilregeln](../regeln.csv) und [Q02 zur Finanzierung](../../programmauftrag/r0/p1/fragen/Q02.md) führen zum Register.

| Ausschnitt | Bereits im Saldo enthalten | Welche Deckung bleibt offen? |
|---|---|---|
| AfD | Einkommensteuerposten −95,9 Mrd. € unter anderem durch Tarif und Familie. Der Wegfall des CO₂-Preises gibt 9,7 Mrd. € an Haushalte und 6,5 Mrd. € an Betriebe weiter (`afd-35.5`). | Schuldenbremse beibehalten. Kürzungen etwa für Klimaschutz und EU-Beiträge (`afd-45.2`, `afd-z055012.1`) ohne belastbaren jährlichen Betrag und betroffene Empfänger. |
| BSW | Rentenzuschlag −22,0 Mrd. € (`bsw-30.4`), Vermögensteuer +1,0 Mrd. € (`N10`), geringere Beiträge der Versicherten und Arbeitgeber. | Investitionsausnahme (`bsw-18.1`) schafft keine laufenden Einnahmen. |
| CDU/CSU | Geänderte Bürgergeldzahlungen entlasten das öffentliche Konto um 6,0 Mrd. €. Die Arbeitgeberbeiträge sinken um 16,4 Mrd. €. Ein Viertel der CO₂-Erlöse geht im Szenario an Haushalte (`N36`). | Die Erlöse sind bereits gebunden. Ausgabenprüfung (`union-z077032.1`) und Schuldenbremse liefern keinen bezifferten freien Betrag. |
| FDP | Wohngeld und Kinderzuschlag zusammen +6,5 Mrd. € im öffentlichen Konto, Bürgergeld −7,0 Mrd. €. Unternehmensentlastung 13,3 Mrd. € (`fdp-12.1`). | Subventionsabbau (`fdp-36.2`) braucht Titel, Größenordnung, Zeitpunkt und Verlierer. Kredit ist ein Stresstest bei beibehaltener Schuldenbremse. |
| Grüne | Geänderte Arbeitnehmerbeiträge +5,2 Mrd. €, Klimarückgabe −12,1 Mrd. €, Investitionsprämie −21,7 Mrd. € (`gruene-5.1`). | Der Abbau klimaschädlicher Subventionen ist auch für andere Zwecke vorgesehen (`K-gruene-040-017.1`, `gruene-z040017.1`). Keine doppelte Gutschrift. |
| Die Linke | Vermögensteuer +30,4 Mrd. €, Unternehmenssteuer +26,1 Mrd. €, Arbeitgeberbeiträge +12,9 Mrd. €. Zusätzliche Ausgaben etwa für Grundsicherung und Renten. | Die Aufhebung der Schuldenbremse und ein kommunaler Altschuldenfonds (`linke-16.1`, `linke-16.2`) erzeugen für sich keine zusätzlichen Einnahmen. |
| SPD | Der Einkommensteuerposten steigt um 6,8 Mrd. €, die separate Kapitalsteuer sinkt um 11,4 Mrd. €. Die Investitionsprämie kostet 21,7 Mrd. € (`spd-6.1`). | Die anfänglichen 100 Mrd. € des Deutschlandfonds (`spd-5.1`) sind ein Kapitalrahmen mit privaten Anteilen, Darlehen und Beteiligungen. Keine jährliche Deckung. |

## Wann kippt die Aussage?

Mittel pro Einheit und Jahr 2026. Die letzte Spalte zeigt, ab welchem proportional zum Ausgangsnetto umgelegten Anteil der Lücke das Mittel von positiv zu negativ wechselt. Der Kopfvergleich verteilt die Last je erwachsener Person und ist ein eigener Weg.

| Ausschnitt | Kredit € | Halb nach Netto € | Voll nach Netto € | Je Erwachsenem € | Grenze |
|---|---:|---:|---:|---:|---:|
| AfD | +2.678 | +1.273 | −132 | −129 | 95,3 % |
| BSW | +4.230 | +2.000 | −229 | −226 | 94,9 % |
| CDU/CSU | +1.526 | +579 | −368 | −366 | 80,6 % |
| FDP | +2.954 | +1.174 | −606 | −602 | 83,0 % |
| Grüne | +257 | −77 | −412 | −411 | 38,5 % |
| Die Linke | +830 | +824 | +817 | +817 | kein Wechsel |
| SPD | +219 | −81 | −382 | −382 | 36,4 % |

Bei **44 von 70** Kombinationen aus Programm und Einkommenszehntel und **25 von 42** Kombinationen aus Programm und Familientyp wechselt die Richtung zwischen den vier Wegen. Ein Beispiel ist das unterste Zehntel bei der AfD. Dort genügen schon 25,6 % Nettoumlage für den Wechsel, während es über alle Gruppen 95,3 % sind.

Zwei weitere Annahmen verändern das Urteil im Mischfall besonders deutlich.

* Wenn 40 statt 80 % der angenommenen Investitionen förderfähig sind, steigt das Haushaltsmittel bei den Grünen von −77 auf +33 €, bei der SPD von −81 auf +29 €. Spätere Investitionserträge fehlen im statischen Vergleich.
* Wenn die gleiche Vermögenssumme innerhalb der Spitze stärker konzentriert ist, steigt das Vermögensteueraufkommen der Linken. Das Haushaltsmittel fällt von +824 auf −31 €. Zugleich wird aus 0,6 Mrd. € öffentlichem Bedarf ein Überschuss von 41,6 Mrd. €. Überschüsse werden hier angespart. Eine Auszahlung würde das Ergebnis verändern.

[Einzelbeiträge vor Finanzierung](ergebnisse/bausteine.csv) · [Alle Gegenproben mit neuer Umlage](ergebnisse/annahmen.csv) · [Übergang vom alten Modell](ergebnisse/bruecke.csv) · [Reproduktion](Methode.md)
