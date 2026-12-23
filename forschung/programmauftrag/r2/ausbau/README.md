# Welche Haushalte gewinnen und welche verlieren?

**#81 · Externer Abgleich** · [Kalibrierung und neue Verteilungsrechnung](../abgleich/README.md) · [Studien, Referenzjahre und offene Annahmen](../abgleich/Methode.md)

**#81 · Stand 23. Dezember 2026 · Synthetische Rechenprobe mit #92**

Zwei Alleinlebende haben jeweils 7.684 € netto im Monat. Der erste hat 11.525 € Nettoschulden. Er gewinnt im Modell der Linken jährlich **2.060 €**. Der zweite besitzt knapp 1,5 Mio. € netto. Er verliert **4.993 €**, davon entfallen allein 5.066 € auf die Vermögensteuer. Auch der angenommene Kapitalertrag unterscheidet sich. Im vermögendsten Fünftel ist der Durchschnitt trotzdem positiv. Wer nur den Mittelwert betrachtet, übersieht die belasteten Haushalte.

[Regeln mit Programmstellen](ergebnisse/regeln.csv) · [Umfang je Partei](ergebnisse/abdeckung.csv) · [Annahmen und Rechenweg](Methode.md) · [Gruppenergebnisse](ergebnisse/gruppen.csv) · [Einzelprofile](ergebnisse/profile.csv) · [Beträge je Posten](ergebnisse/zerlegung.csv) · [Gegenproben](ergebnisse/varianten.csv)

## Was ist erfasst?

Alle **475 Positionen** der drei Kernfelder aus dem [konsolidierten Register](../../r0/konsens/register.csv) haben eine Zuordnung. Hinzu kommen 402 Positionen aus Familie und weiteren Bereichen. Die Suche außerhalb der drei Felder kann weitere Querverbindungen übersehen. Es gibt unterschiedliche Formen der Umsetzung.

| Kernfeldübergreifend | AfD | BSW | FDP | Grüne | Linke | SPD | Union | Gesamt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bisherige oder erweiterte Haushaltsregeln | 6 | 3 | 4 | 4 | 20 | 3 | 5 | 45 |
| Modellvarianten | 3 | 6 | 5 | 9 | 2 | 6 | 8 | 39 |
| Nur gesonderte Fälle | 6 | 6 | 10 | 2 | 17 | 5 | 3 | 49 |
| Ausgestaltung oder Daten offen | 15 | 11 | 35 | 21 | 44 | 10 | 25 | 161 |
| Andere Module | 1 | 1 | 2 | 5 | 2 | 2 | 1 | 14 |
| Ziele, Prüfung, Position oder bereits verknüpft | 30 | 17 | 24 | 35 | 18 | 22 | 21 | 167 |
| **Kern gesamt** | **61** | **44** | **80** | **76** | **103** | **48** | **63** | **475** |

Die Zahlen zählen Textpositionen. Mehrere können zusammen einen Tarif bilden. Auch Beibehaltung kann eine relevante Regel sein. Eine offene Position ist keine Nullwirkung. Es fehlen insbesondere persönliche Steuermerkmale, Erwerbsverläufe, regionaler Wohnbedarf, Anträge, genaue Warenkörbe, Eigentümerketten und hohe Vermögen. [78 zusätzliche Ereignisproben](ergebnisse/ereignisse.csv) und die [bisherigen Erbschafts- und Schenkungsfälle](../ergebnisse/erbe.csv) bleiben getrennt. Aus einer Geburt, einem Eigentumswechsel oder einem möglichen Leistungsentzug folgt kein jährlicher Betrag für alle ähnlichen Haushalte.

## Wie viel bleibt nach dem Kauf desselben Warenkorbs?

**Beispiel A mit frei gesetzten Parametern, vor allgemeiner Gegenfinanzierung.** Mittlere Änderung in Euro je Jahr und auswertbarem Haushalt, gerundet. Die ersten drei Spalten folgen dem ursprünglichen Haushaltsnetto ohne Größenanpassung. Die vierte folgt dem Nettovermögen. Plus und Minus sind Gewichtsanteile über alle auswertbaren Haushalte. Der Rest bleibt rechnerisch unverändert.

| Ausschnitt | Unterstes Einkommensfünftel | Mittleres | Oberstes | Vermögendstes Fünftel | Plus | Minus |
|---|---:|---:|---:|---:|---:|---:|
| AfD | +36 | +540 | +6.495 | +2.524 | 64,3 % | 0 % |
| BSW | +196 | +313 | +120 | +159 | 96,9 % | 3,1 % |
| FDP | +21 | +638 | +5.249 | +3.342 | 64,3 % | 0 % |
| Grüne | +16 | +111 | +432 | +368 | 64,7 % | 0,4 % |
| Linke | +438 | +1.487 | +1.289 | +926 | 97,9 % | 2,1 % |
| SPD | +21 | +107 | +505 | +281 | 99,3 % | 0,7 % |
| Union | +10 | +180 | +865 | +449 | 66,0 % | 0 % |

Die Rechnung nutzt **172 von 267 synthetischen Profilen** mit 86,90 % des Gewichts der [EVS-Struktur von 2018](../../../bevoelkerung/README.md). Je Tabellenspalte sind 95,80 %, 91,13 %, 71,25 % und 73,72 % der Gruppe auswertbar. Im hohen Einkommensbereich fehlt besonders viel Gewicht. Die Daten tragen weder eine Hochrechnung auf heutige Haushalte noch eine Rangliste der Programme. Eine modellierte Entlastung vor Finanzierung sagt wenig über den endgültigen Vorteil aus.

## Warum unterscheiden sich die Ergebnisse von der früheren Rechnung?

Jede Spalte verwendet dieselben 172 Fälle. Die [frühere Rechnung](../haushalte/README.md) war auch bei offener Kinderzahl möglich. Hier fallen dadurch 28 weitere Profile heraus. „Umbau“ führt die gemeinsame Familienbesteuerung auf beiden Seiten des Vergleichs ein. „Eng“ ergänzt konkrete Reformen samt nötigen Auslegungen. A und B setzen weitere freie Parameter. Gleiche Werte bedeuten, dass der betreffende Baustein unverändert bleibt oder hier nicht greift.

| Jahresmittel in € | Bisher | Umbau | Eng | A | B | Maßgebliche Annahme |
|---|---:|---:|---:|---:|---:|---|
| AfD | 774 | 764 | 1.776 | 1.776 | 1.776 | Kinder als volle Tarifteile, Kindergeld bleibt |
| BSW | 90 | 91 | 91 | 278 | 703 | Tarif, Beitragsgrenze und Freibetrag |
| FDP | 444 | 433 | 1.463 | 1.474 | 1.482 | Verlauf bis 96.600 € und Sparerpauschbetrag |
| Grüne | 48 | 47 | 47 | 200 | 487 | Bestandsehe, Grundfreibetrag, erstattbare Gutschrift |
| Linke | 609 | 709 | 1.402 | 1.402 | 1.402 | Kindergeld, Alleinerziehende, steuerpflichtiges Klimageld |
| SPD | 8 | 9 | 9 | 178 | 364 | Freie Tarifkurve mit Auslauf, Gutschrift bis zur Steuerhöhe |
| Union | 4 | 4 | 4 | 306 | 761 | Tarifstreckung und proportionale Kindergelderhöhung |

- **AfD und FDP** erhalten in A rund 60 bzw. 58 % ihrer gesamten positiven Beträge im oberen Einkommensfünftel. Paare mit Kindern gewinnen im AfD-Modell im Schnitt 7.686 €, Paare ohne Kinder 894 €. Entfiele hypothetisch beim Familiensplitting das Kindergeld, sänke das Gesamtmittel auf 798 € und 6,2 % verlören. Bei der FDP sinkt das Mittel bei zwei Progressionszonen statt eines durchgehend linearen Grenzsatzes auf 445 €. Keiner dieser Gegenwerte ist ein gesicherter Programmbetrag.
- **BSW und SPD** belasten in A 18,1 bzw. 4,0 % des vermögendsten Fünftels. Die progressive Besteuerung der Kapitalerträge kann die Entlastung aus Tarif und Konsum überwiegen. Kein Profil erreicht die 25-Mio.-Schwelle des BSW. Die SPD-Zielquote für Einkommensteuerpflichtige ist mit einem Haushaltsanteil einschließlich Preiswirkungen nicht überprüfbar.
- **Grüne und Linke** reagieren stark auf die Veranlagung. Beim Paar mit zwei Kindern, 7.511 € Monatsnetto und 22.920 € Nettoschulden wechselt der Saldo der Grünen bei einer angenommenen Neuehe von +390 auf −2.065 €. Bei der Linken steigt er bei zwei gleichen Verdiensten von +2.503 auf +6.121 €. Die Modellkennung lautet `PaarMitKind-5000-2-0-x`. Im Gesamtmittel der Grünen ändert die extreme Annahme ausschließlich neuer Ehen +200 auf −343 €.
- **Union** entlastet in A Alleinerziehende im Mittel um 742 € und Paare mit Kindern um 1.090 €. In der engen Fassung sind die Schritte bei Freibeträgen und Kindergeld noch offen. Bei der Linken sinkt das Gesamtmittel ohne Klimageld um 457 €. Die [Rückgabeprobe](ergebnisse/klima.csv) untersucht zusätzlich unbezifferte Klimazahlungen bei FDP, Grünen und Union. Die CO₂-Kosten der Haushalte fehlen.

## Was ändert sich bei der Grundzahlung?

Nur 96 Profile mit 40,40 % Gewicht haben die dafür benötigten Angaben. Die erste Spalte begrenzt A auf genau diese Fälle. Die zweite lässt nur Haushalte mit zugewiesenem Bezug beantragen. In der dritten stellen alle 96 einen Antrag. Die berechnete Höhe kann jeweils null sein.

| Jahresmittel in € | A auf Transfergruppe | Transfer A | Vollbezug A |
|---|---:|---:|---:|
| AfD | 408 | 408 | 408 |
| BSW | 269 | 269 | 269 |
| FDP | 520 | 602 | 1.027 |
| Grüne | 125 | 168 | 390 |
| Linke | 1.106 | 1.353 | 2.240 |
| SPD | 80 | 80 | 80 |
| Union | 145 | 213 | 379 |

Bei FDP und Union steigt das verfügbare Einkommen durch einen geringeren Entzug. Im Vollbezug verlieren bei der Union zugleich 5,6 % des auswertbaren Gewichts durch die modellierte Vermögensprüfung. Die Erwerbsgutschrift der Grünen verliert hier ihren Mehrwert, wenn sie voll auf die Grundzahlung angerechnet wird. Bei der Linken steigen in einem Einelternfall (`Alleinerziehend-1500-1-0-1`) Kindergeld und Grundzahlung um 1.092 und 3.108 € im Jahr. Zusammen entspricht das zwölfmal 350 €, weil bisher angerechnetes Kindergeld frei wird. Zugang, Aufenthaltsstatus und Pflichtverletzungen sind unbekannt. Die entsprechenden Einzelfälle gehen nicht in die Tabelle ein.

**Finanzierung verändert die Verteilung.** Eine einheitliche Modellumlage auf Lohn und Kapital zur Deckung der jeweiligen Teillücke von A führt zu Verlustanteilen von 84,0 % (AfD), 19,5 % (BSW), 69,9 % (FDP), 54,8 % (Grüne), 33,6 % (Linke), 62,3 % (SPD) und 81,5 % (Union). Die Umlage ist ein Belastungstest. Die tatsächliche Finanzierung jedes Programms, indirekte Wirkungen und Verhaltensänderungen bleiben offen.

## Reproduzieren

```sh
python3 forschung/programmauftrag/r2/ausbau/pruefen.py --lokal
```

Der Befehl vergleicht alle Ergebnistabellen und erzeugt eine eigenständige Ansicht unter `output/forschung/steuerregeln-81/index.html`. Mit `--schreiben` werden Tabellen nach einer bewussten Modelländerung erneuert. Die Forschungsprüfung ruft denselben Vergleich ohne Ausgabe der Ansicht auf.
