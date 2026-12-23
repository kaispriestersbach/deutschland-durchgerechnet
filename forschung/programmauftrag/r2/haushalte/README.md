# Welche Haushalte gewinnen oder verlieren?

[Zur Folgerechnung mit Familienbesteuerung, zusätzlichen Transfers und Tarifvarianten](../ausbau/README.md)

**#81 mit #92 · 23. Dezember 2026 · Technische Rechenprobe, keine Hochrechnung**

Zwei Alleinlebende haben im Modell jeweils 7.684 € netto im Monat. Der erste Haushalt hat 11.525 € mehr Schulden als Vermögen. Der zweite besitzt netto fast 1,5 Mio. €. Bei der Linken gewinnt der erste im Jahr 1.865 €, der zweite verliert 5.163 €. Das gemeinsame Einkommen allein erklärt den Unterschied nicht. [Die beiden Profile](ergebnisse/profile.csv) unterscheiden sich im Bestand und damit auch beim unterstellten Kapitalertrag. Allein die laufende Vermögensteuer kostet den zweiten Haushalt im Modell 5.066 €.

[Annahmen und Grenzen](Methode.md) · [Unterschiede je Profil](ergebnisse/wahl.csv) · [Gruppen](ergebnisse/gruppen.csv) · [Transferrechnung](ergebnisse/transfer.csv) · [Gegenproben](ergebnisse/varianten.csv) · [Konten](ergebnisse/konten.csv)

## Was bleibt nach dem Kauf desselben Warenkorbs?

Die Tabelle zeigt **mittlere jährliche Änderungen in Euro pro auswertbarem Haushalt**. Die ersten drei Spalten sortieren nach dem monatlichen Haushaltsnetto vor der Reform, die vierte nach Nettovermögen. Plus und Minus beziehen sich auf das gesamte auswertbare Gewicht der Basis. Den Rest bilden unveränderte Fälle. Das Einkommen ist nicht nach Haushaltsgröße bereinigt.

| Programmausschnitt | Unterstes Einkommensfünftel | Mittleres | Oberstes | Vermögendstes Fünftel | Plus | Minus |
|---|---:|---:|---:|---:|---:|---:|
| AfD | +36 € | +404 € | +1.958 € | +1.708 € | 64,3 % | 0 % |
| BSW | +65 € | +114 € | +60 € | −9 € | 95,0 % | 5,0 % |
| FDP | +20 € | +176 € | +1.468 € | +921 € | 64,3 % | 0 % |
| Grüne | +6 € | +34 € | +91 € | +74 € | 64,3 % | 0 % |
| Linke | +102 € | +707 € | −163 € | +284 € | 90,3 % | 9,7 % |
| SPD | +19 € | +29 € | −66 € | −107 € | 93,2 % | 6,8 % |
| Union | 0 € | +2 € | +17 € | +25 € | 16,4 % | 0 % |

**Reichweite.** In der Basis bleiben Transfers konstant. Rechenbar sind 200 der [267 synthetischen Profile](../../../bevoelkerung/README.md) mit 87,17 % des Modellgewichts. Die vier Tabellenspalten decken 95,80 %, 91,75 %, 71,25 % und 73,81 % ihrer jeweiligen Gruppe ab. Die Profile stammen aus nur 35 Gruppen der EVS 2018. Die Rechnung setzt R2-Tarife für 2026 auf unveränderte damalige Beträge an. Sie umfasst ausgewählte direkte Steuern, die laufende Vermögensteuer und eine angenommene Lebensmittelpreissenkung. Eine allgemeine Gegenfinanzierung fehlt in der Basis.

Die [Regeln](../regeln.csv) sind je Partei unterschiedlich vollständig. Eine Null bedeutet nur, dass die gerechneten Änderungen sich aufheben oder nicht greifen. Eine Rangliste der Programme oder die Zahl wirklich begünstigter Menschen lässt sich daraus nicht ableiten.

## Welche Annahmen verändern das Bild?

- **AfD und FDP.** Vom gesamten positiven Betrag entfallen 41,4 % bzw. 54,1 % auf das obere Einkommensfünftel. Im unteren Fünftel bleiben bei beiden 87,8 % des auswertbaren Gewichts unverändert. Dort greifen die gerechneten Steueränderungen oft nicht. Ein mögliches Familiensplitting der AfD und der Transferentzug der FDP fehlen.
- **BSW und SPD.** Haushalte ohne steuerpflichtige Kapitalerträge profitieren in der Basis vom billigeren Warenkorb. Bei höheren Erträgen kann die progressive Besteuerung überwiegen. Im oberen Einkommensfünftel gewinnen bei der SPD 75,9 %, trotzdem ist der Durchschnitt negativ. Ohne Preisweitergabe wechselt der Gesamtdurchschnitt beim BSW von +90 auf −25 €, bei der SPD von +8 auf −25 €. Für beide fehlt ein vollständiger allgemeiner Entlastungstarif. Die hohen BSW-Vermögensschwellen erreicht kein Profil.
- **Grüne und Linke.** Beim Paar mit zwei Kindern, monatlich 7.511 € netto und 22.920 € Nettoschulden wirkt die Veranlagung besonders stark (Kennung `PaarMitKind-5000-2-0-x`). Bei den Grünen ergeben sich +92 € bei fortgeführter gemeinsamer Veranlagung und −4.487 € bei der angenommenen Neuehe mit nur einem Einkommen. Bei der Linken werden aus −274 € bei einem Verdienst +3.175 € bei zwei gleich hohen Verdiensten. Die EVS-Gruppe liefert weder Ehestatus noch Lohnaufteilung. Auch der alternative Tarifverlauf der Linken dreht hier das Vorzeichen.
- **Union.** In der Basis wirkt nur der Solidaritätszuschlag einschließlich seines Anteils auf gesondert besteuerte Kapitalerträge. Der erste Euro einer möglichen allgemeinen Tarifentlastung ist nicht beziffert. Alter und Weiterarbeit fehlen. Die Prüfung des Geldvermögens ab dem ersten Tag wirkt nur, wenn im Referenzfall eine Zahlung an den betroffenen Haushalt fließt.

## Was ändert sich bei der Grundzahlung?

96 Profile mit **40,40 % des gesamten Gewichts** lassen zusätzlich die bedingte Transferprobe zu. Im obersten Einkommensfünftel ist kein Profil dafür auswertbar. Die folgenden Beträge gelten für **dieselben** 96 Profile in beiden Spalten. Die dritte Spalte beschränkt sich auf diejenigen darunter, denen #92 eine Zahlung zuordnet. Weder der Eintritt eines Anspruchs noch ein gestellter Antrag ist beobachtet.

| Ausschnitt | Transfers fest | Antrag bei zugewiesenem Bezug | Davon Profile mit Bezug |
|---|---:|---:|---:|
| AfD | +345 € | +345 € | +79 € |
| BSW | +73 € | +73 € | +80 € |
| FDP | +174 € | +174 € | +32 € |
| Grüne | +33 € | +33 € | +6 € |
| Linke | +538 € | +677 € | +1.484 € |
| SPD | +15 € | +15 € | +23 € |
| Union | +2 € | +2 € | 0 € |

Bei einer alleinlebenden Person mit 736 € monatlichem Netto und 9.721 € Geldvermögen (`Allein-0-0-1-1`) nimmt #92 eine Zahlung von 575 € an. Die vereinfachte R2-Formel ergibt in der Referenz 1.132 € und bei der Linken 1.282 €. **Nur die Differenz von 150 € pro Monat** geht in den Vergleich ein. Zusammen mit 55,68 € jährlicher Preisersparnis sind es +1.855,68 €. Dass die Referenz so weit von der zugeordneten Zahlung abweicht, zeigt den Bedarf an unabhängigen Leistungsdaten.

Bei Vollbezug im Referenz- und Reformfall verlieren in der Unionsprobe 5,60 % des auswertbaren Gewichts, bei Antrag nur durch die in #92 angenommenen Bezieher niemand. Ordnen wir dieselben Bezüge unabhängig vom Vermögen zu, verlieren 1,18 %. Bei den Grünen kann ein höherer Unterhaltsvorschuss die Grundzahlung vermindern. Der Sonderfall mit Vorschuss hebt den Mittelwert von +33 auf +58 €. Für die übrigen Programme fehlen hier zusätzliche anwendbare Transferregeln. Insbesondere gibt es keine unterstellten Sanktionen oder aus Staatsangehörigkeit abgeleiteten Leistungsausfälle.

## Wer bezahlt?

Eine einheitliche Modellumlage auf Erwerb und Kapital schließt in allen sieben **Teilrechnungen** die jeweilige rechnerische Lücke. Danach verlieren beispielsweise bei der AfD 61,4 % und bei der FDP 77,6 % des auswertbaren Gewichts. Vorher verliert dort kein Profil. Die Umlage ist ein eigener Test, kein Finanzierungsvorschlag dieser Parteien. Unbekannte Einnahmen und Ausgaben der restlichen Programme fehlen ebenso wie Anpassungen von Beschäftigung, Konsum und Preisen über die gesetzten Varianten hinaus.

## Nachrechnen

```sh
python3 -B forschung/programmauftrag/r2/haushalte/pruefen.py --lokal
python3 -B -m unittest discover -s forschung -p test_r2_haushalte.py
```

Die lokale Ansicht unter `output/forschung/verteilung-81/index.html` zeigt alle sieben Programme je Gruppe und Profil. Ohne Option prüft der erste Aufruf die sechs Ergebnistabellen. Mit `--schreiben` werden sie neu erstellt. Der ursprüngliche [R2-Jahreslauf](../README.md) mit Betrieben und den separaten Erbfällen bleibt eigenständig.
