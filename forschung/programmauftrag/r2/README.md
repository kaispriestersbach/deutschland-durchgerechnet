# Wer gewinnt, wer verliert?

**#81 · Stand 22. Dezember 2026 · Technische Fallprüfung für 2026 bis 2029**

**Ergänzung vom 23. Dezember** · [Wie weit tragen die veröffentlichten Daten?](kalibrierung/README.md) Die neuen Gegenproben mit Haushaltsbefragung, Steuerstatistik und Konsumausgaben stehen getrennt von den zwölf Einzelfällen unten.

Bei der Linken gewinnen in der untersten Einkommensgruppe drei der vier Testhaushalte. Der vierte lebt von einer niedrigen Rente und besitzt ein wertvolles Haus. Seine jährliche Belastung übersteigt den Gewinn der anderen drei zusammen. Wer nur das Gruppenergebnis betrachtet, übersieht beides.

Die Rechnung verknüpft [zwölf synthetische Haushalte](ergebnisse/rang.csv) mit zwei Betrieben und den öffentlichen Konten aus [R1](../r1/README.md). Sie vergleicht **ausgewählte Maßnahmen** unter expliziten Annahmen. Die Haushalte sind absichtlich untypisch zusammengesetzt. Die Ergebnisse erlauben weder eine Hochrechnung auf Deutschland noch eine Rangliste der vollständigen Programme. Ein unveränderter Fall bedeutet nur, dass die hier berechneten Posten zusammen keinen Unterschied ergeben.

[Rechenweg und Quellen](Methode.md) · [68 Programmstellen mit Umsetzungsstand](ergebnisse/quellen.csv) · [Einzelfälle](ergebnisse/haushalte.csv) · [Gruppen](ergebnisse/gruppen.csv) · [Gegenproben](ergebnisse/varianten.csv) · [Staat](ergebnisse/staat.csv) · [Übertragungen](ergebnisse/erbe.csv)

## Was die Jahresrechnung zeigt

Jede Zelle zählt **Gewinne / unveränderte Fälle / Verluste** im ersten Modelljahr 2026. Ein Gewinn erhöht den Betrag, der nach dem Kauf desselben Warenkorbs übrig bleibt. Die Gruppen enthalten jeweils vier Fälle. Die Rangfolge kommt aus der Referenz vor jeder Reform. Links zählt das bedarfsgewichtete Netto, rechts das Nettovermögen. Vollständige Preisweitergabe, keine zusätzliche Gegenfinanzierung, keine besonderen Zugangs- oder Sanktionsannahmen. Erbfälle stehen separat.

| Ausschnitt | Einkommen unten | Mitte | Oben | Vermögen unten | Mitte | Oben |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 3 / 1 / 0 | 4 / 0 / 0 | 4 / 0 / 0 | 3 / 1 / 0 | 4 / 0 / 0 | 4 / 0 / 0 |
| BSW | 4 / 0 / 0 | 4 / 0 / 0 | 2 / 0 / 2 | 4 / 0 / 0 | 4 / 0 / 0 | 2 / 0 / 2 |
| FDP | 3 / 1 / 0 | 4 / 0 / 0 | 4 / 0 / 0 | 3 / 1 / 0 | 4 / 0 / 0 | 4 / 0 / 0 |
| Grüne | 1 / 3 / 0 | 3 / 0 / 1 | 4 / 0 / 0 | 3 / 1 / 0 | 2 / 1 / 1 | 3 / 1 / 0 |
| Linke | 3 / 0 / 1 | 4 / 0 / 0 | 1 / 0 / 3 | 3 / 0 / 1 | 4 / 0 / 0 | 1 / 0 / 3 |
| SPD | 4 / 0 / 0 | 4 / 0 / 0 | 2 / 0 / 2 | 4 / 0 / 0 | 4 / 0 / 0 | 2 / 0 / 2 |
| Union | 3 / 1 / 0 | 4 / 0 / 0 | 4 / 0 / 0 | 3 / 1 / 0 | 4 / 0 / 0 | 4 / 0 / 0 |

**Die gleichen Anzahlen können verschiedene Haushalte meinen.** Bei der Linken ist der einzige Verlust unten nach Einkommen die Rentnerin oder der Rentner mit Haus (H9). Unten nach Vermögen ist es die Person mit hohem Gehalt und wenigen Rücklagen (H8). Der erste Fall verliert vor allem durch Vermögensteuer, der zweite durch Einkommensteuer.

| Jährliche Veränderung in Euro, gerundet | H7 Grundzahlung | H9 niedrige Rente, Haus | H8 hohes Gehalt | H11 hohe Kapitalerträge | Anteil der oberen Einkommensgruppe an allen positiven Beträgen |
|---|---:|---:|---:|---:|---:|
| AfD | 0 | +727 | +4.284 | +6.993 | 77,86 % |
| BSW | +164 | +2.102 | +602 | −55.066 | 21,19 % |
| FDP | 0 | +325 | +5.909 | +5.650 | 87,21 % |
| Grüne | 0 | 0 | +119 | +97 | 62,00 % |
| Linke | +2.564 | −11.342 | −5.172 | −227.847 | 11,25 % |
| SPD | +47 | +60 | +73 | −55.929 | 26,02 % |
| Union | 0 | +74 | +3.170 | +4.630 | 58,91 % |

Der letzte Wert berücksichtigt auch H4 und H10. Er misst, wo die positiven Beträge ankommen. Verluste stehen im [Gruppenblatt](ergebnisse/gruppen.csv) mit eigenem Nenner. Bei kleinen Gesamtsummen können schon geringe Beträge einen hohen Anteil ausmachen. Die Anteile beziehen sich allein auf die zwölf Fälle.

## Welche Annahmen das Ergebnis verändern

- **AfD.** H11 profitiert vom Sparerpauschbetrag, dem modellierten Tarif und dem Soli-Wegfall. H7 ist im Hauptlauf unverändert. Nur in einer gesonderten Probe unterstellen wir eine ausländische Staatsangehörigkeit und neun anrechenbare Jahre. Dann entfallen 14.400 € Grundzahlung. Bei zehn Jahren greift die angenommene Begrenzung erst 2027. Ersatzleistungen, rechtliche Umsetzbarkeit und eine mögliche Abreise bleiben offen.
- **BSW.** H9 profitiert von der als steuerfrei behandelten Rente ohne weitere Einkünfte. H11 verliert unter der progressiven Besteuerung von Kapital. Bei H4 mit 120 Mio. € Nettovermögen kostet der Stufentarif 1,15 Mio. € jährlich. Bei Anwendung des jeweiligen Satzes auf den Gesamtwert sind es 2,4 Mio. €. Bei einer um 20 % kleineren Basis und Stufentarif sind es 710.000 €.
- **FDP.** H8 gewinnt 5.909 € bei gestreckter Progressionszone, aber nur 3.590 € bei bloßer Verschiebung um 1.000 € und sonst identischen Maßnahmen. Das setzt den vollen Freibetrag bereits ab 2026 voraus. Die zeitliche Kopplung an die Bürgergeldreform ist offen.
- **Grüne.** H2 verliert 495 € durch die angenommene Einzelveranlagung einer Neuehe einschließlich Pauschbetragseffekt. Bei H1 steigen die Vorschüsse um 1.500 €, zugleich sinkt der Bezug um 1.500 €. Von der gesamten Reform bleiben 47 € mehr. Ohne Antrag auf Grundsicherung sind es 1.547 € mehr als in der passenden Referenz ohne Antrag. Das absolute Einkommen ist dann trotzdem niedriger.
- **Linke.** Bei H9 fallen 12.621 € Vermögensteuer an. Nach anderen Änderungen beträgt der Verlust 11.342 €. Trotz Anfangsguthaben fehlen bei unverändertem Konsum 6.559 €. Ob verkauft, gestundet oder weniger konsumiert würde, bleibt offen. Bei H4 fällt die gesamte modellierte Last noch viel höher aus. Ohne H4 sinkt der mittlere Verlust oben nach Einkommen von 1.238.197 € auf 77.173 €.
- **SPD.** Durch die Lebensmittelpreise profitieren zehn Fälle. Ohne Weitergabe bleiben diese zehn unverändert. H4 und H11 verlieren durch den Kapitaltarif. Der vollständige Einkommensteuertarif für das Entlastungsziel von rund 95 % und ein Vermögensteuertarif fehlen. Die Fallzahl prüft dieses Ziel daher nicht.
- **Union.** H5 mit Weiterarbeit im Rentenalter gewinnt 6.593 € und damit mehr als H8. Die Annahme eines vollständigen Leistungsentzugs bei festgestellter grundsätzlicher Arbeitsverweigerung träfe H7 mit 14.400 €. Der ausdrücklich als Ausnahme angelegte H12 behält in dieser Probe seinen Bezug.

**Wer finanziert die Entlastung?** Der direkte zusätzliche Finanzbedarf beträgt 2026 im Testsystem rund 21.735 € bei der AfD, 19.975 € bei der FDP, 187 € bei den Grünen und 16.993 € bei der Union. In einer einheitlichen Gegenprobe wird er proportional zu Lohn und Kapitalerträgen aufgebracht. Dann verlieren drei Haushalte bei der AfD, sechs bei der FDP und sieben bei der Union. Diese Zusatzsteuer ist eine Modellannahme. Die übrigen drei Ausschnitte ergeben rechnerische Mehreinnahmen, die zum Teil an fehlender Liquidität scheitern können. Die Rechnung verteilt Überschüsse nicht weiter. [Staatskonten und Alternativen](ergebnisse/staat.csv) enthalten auch Kürzungen, Kredit und Folgekosten.

## Ein Erbfall kann anders ausfallen

Ein erwachsenes Kind in H2 erbt 600.000 € Geld ohne frühere Übertragung. Die Referenz ergibt 22.000 € Steuer. Die nachfolgenden Zahlen zeigen, wie empfindlich dieser Fall auf die [Auslegung](Methode.md#erbschaften-und-schenkungen) reagiert.

| Ausschnitt | Steuerschuld | Erste Zahlung | Wesentliche Annahme |
|---|---:|---:|---|
| AfD | 0 € | 0 € | Abschaffung für Erbschaften, Schenkungen separat |
| BSW | 22.000 € | 22.000 € | Gleiche Behandlung der Vermögensarten bei fortgeführtem Tarif |
| FDP | 21.076 € | 21.076 € | Ein Jahr Indexierung um 2,1 % |
| Grüne | 22.000 € | 22.000 € | Angenommener Lebensfreibetrag von 400.000 € |
| Linke | 38.400 € | 1.920 € | Linear steigender Grenzsatz und 20 gleiche Jahresraten |
| SPD | 17.600 € | 17.600 € | Frei gewählte Erhöhung des Freibetrags um 10 % |
| Union | 17.600 € | 17.600 € | Dieselbe frei gewählte Erhöhung |

Bei der Linken bleiben nach der ersten Zahlung noch 36.480 € offen. Bei den Grünen kann ein früheres Geschenk des anderen Elternteils das Ergebnis verändern. Die [zwölf Übertragungstests](ergebnisse/erbe.csv) prüfen auch eine nicht verwandte Person, den Wechsel von 200 zu 201 m² und denselben Wert in Geld und Betriebsanteilen.

## Reproduzieren

```sh
python3 forschung/programmauftrag/r2/pruefen.py --lokal
python3 -m unittest discover -s forschung -p test_r2.py
```

Der erste Aufruf vergleicht sieben Tabellen mit den neu berechneten Daten. Er erzeugt außerdem die direkt im Browser nutzbare Datei `output/forschung/programmauftrag-2025/r2/index.html`. Ohne Option werden nur die Tabellen geprüft. Nach einer fachlich begründeten Änderung erneuert `--schreiben` die Solltabellen. Die Python-Standardbibliothek genügt.

**Offen für #81** bleiben die historische Prüfung der Rechts- und Programmstände, unabhängige fachliche Gegenrechnungen, die Kalibrierung an Haushalts-, Verbrauchs-, Vermögens-, Steuer- und Leistungsdaten sowie belastbare Aussagen zur Spitze. Für die obersten 10, 1 oder 0,1 Prozent gibt es deshalb keine Schätzung.
