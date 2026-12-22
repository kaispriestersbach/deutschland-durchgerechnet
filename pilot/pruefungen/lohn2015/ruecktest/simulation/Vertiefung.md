# Mindestlohn 2015 · Woher kommen die unterschiedlichen Ergebnisse?

[Ausgangsversuche](Versuche.md) · [Steuern](Steuerabgleich.md) · [Kinderzuschlag](Kizpruefung.md) · [Kausaltest](Kausaltest.md) · [Tests](../../../../test_vertiefung2015.py)

**Die Beispiele sind künstlich.** Die folgenden Gegenrechnungen prüfen die Programmabläufe und Annahmen. Die historischen Hauptregeln bleiben unverändert. Es fehlt eine unabhängige fachliche Beurteilung anhand damaliger Fälle. Auch die Vergleiche zur Reformwirkung haben keine empirische Freigabe.

Die [anschließenden Gegenproben](Gegenproben.md) erklären die 23 verbleibenden Budgetdifferenzen und prüfen, wann sich ein zusätzlicher Vergleichsmarkt auswählen lässt.

## 1 · Wie aus einem Steuerunterschied ein Leistungswechsel wird

Im Beispiel 12741/12742 steigt der Bruttolohn einer alleinerziehenden Person mit einem vierjährigen Kind von 1.760 auf 1.770 € im Monat. Der angenommene Warmmietbetrag im Juli 2016 ist 340 €. Das Beispiel stammt aus dem [Budgetabgleich](Budgetabgleich.md). Das Budget ist das verfügbare Einkommen nach Warmmiete.

| Rechnung | Vorher | Nachher | Änderung |
|---|---:|---:|---:|
| Projektmodell | 1.230,27 € | 1.151,14 € | −79,13 € |
| EUROMOD-Steuer einsetzen, Zahlungen konstant halten | 1.225,99 € | 1.146,45 € | −79,54 € |
| EUROMOD-Steuer einsetzen, Leistungen neu prüfen | 1.225,99 € | 1.231,45 € | +5,46 € |
| EUROMOD mit ursprünglicher Zuschlagsgrenze | 1.140,99 € | 1.146,46 € | +5,47 € |
| EUROMOD mit angeglichenem Mehrbedarf und Wohnanteil | 1.225,50 € | 1.228,24 € | +2,74 € |

Beim höheren Lohn liegt das anrechenbare Einkommen im Projekt mit 971,14 € um 1,12 € über der modellierten Grenze von 970,02 €. Mit dem externen Steuerbetrag und den unveränderten Projektbeiträgen sind es 966,45 €. Die um 4,69 € höhere Steuer entscheidet in der Rechnung über 85 € Kinderzuschlag. Die etwa gleich große Budgetänderung in Zeile 3 und 4 verdeckt verschiedene Niveaus und Leistungswege. Eine Übereinstimmung der Differenzen allein würde den Fehler übersehen.

### Welche Abweichungen bleiben?

Das [Programm](zusammenspiel.py) verknüpft zwei getrennte Versuche. Aus den 4.240 Lohnfällen stammen 3.180 aus Elternhaushalten, die in 12 Reihen jeweils 264 Schritte zu 10 € durchlaufen. Alle 3.180 ursprünglichen Konten werden in den Tests gegen das Hauptmodell geprüft. Die 1.060 Alleinlebenden haben keinen Kinderzuschlag und bleiben in der [Steueranalyse](Steuerabgleich.md) enthalten.

„Neu geprüft“ setzt den centgerundeten Steuerposten der EUROMOD-Hauptrechnung ein, berechnet Einkommen, Kinderzuschlag, Bedarfsdeckung und Leistungsweg erneut und hält die für Wohngeld angesetzten Einkünfte konstant. Die Steuerlast wird hier proportional zum Brutto auf die Eltern aufgeteilt. Die Rechnung bricht ab, sobald die Anrechnung für eine Person negativ würde. In diesem Raster ist keine solche Begrenzung nötig. Wir setzen voraus, dass mindestens ein Antrag oder Bezug von SGB II/XII vorliegt und kein gemeinsamer Verzicht erklärt wurde. Alternative Antragszustände stehen in der [KiZ-Prüfung](Kizpruefung.md).

| Vergleich mit EUROMOD | Projektvariante | Mittlerer absoluter Budgetabstand | Gegenläufige Schritte | Davon beidseits über 1 € | Nur eine Seite null |
|---|---|---:|---:|---:|---:|
| Ursprüngliche Grenze | Ausgangsmodell | 15,61 € | 39 | 10 | 69 |
| Ursprüngliche Grenze | Nur Steuer ersetzt | 3,06 € | 47 | 11 | 96 |
| Ursprüngliche Grenze | Neu geprüft | 2,48 € | 32 | 3 | 69 |
| Angeglichene Grenze | Ausgangsmodell | 13,73 € | 36 | 19 | 11 |
| Angeglichene Grenze | Nur Steuer ersetzt | 1,12 € | 48 | 20 | 26 |
| Angeglichene Grenze | Neu geprüft | 0,43 € | 23 | 8 | 7 |

Durch die Neuberechnung wechselt in 26 von 3.180 Projektfällen die Leistungskombination. Die letzte Tabellenzeile teilt Annahmen und Steuerbeträge mit der Referenz. Die geringere Abweichung ist daher eine technische Diagnose mit eingebauter Übereinstimmung. Eine neue Schätzgenauigkeit für Deutschland lässt sich daraus nicht ableiten.

Alle 23 gegenläufigen Änderungen in der letzten Zeile betreffen Alleinerziehende. Für jeden Schritt zerlegen wir die Differenz zwischen beiden Budgetänderungen in Wohngeld, Kinderzuschlag, SGB II und Rest. Der Rest beträgt höchstens zwei Cent. Tauschen wir bei festgehaltenen übrigen Posten je eine Änderung aus, genügen in 17 Fällen die Änderungen des Kinderzuschlags und in zwei Fällen die des Wohngeldes, um dieselbe Richtung zu erhalten. In vier Fällen genügt kein einzelner Tausch. Die maschinenlesbare Liste steht unter `abweichungen`. Für die weitere Prüfung eignen sich besonders die Wohngeldwechsel 10591–10593 und die Kombination aus Wohngeld und Kinderzuschlag ab 12716. Dafür brauchen wir unabhängige Berechnungen der damaligen Rundungs- und Stufenregeln.

## 2 · Wie ähnlich muss der Vergleichsmarkt sein?

Im [Kausaltest](Kausaltest.md) werden vor dem Ziel drei künstliche 27-Monats-Vergleiche zur Kalibrierung eingesetzt. Zwei weitere Placebos prüfen die Regeln. Ein zusätzlicher Vergleichsmarkt soll gemeinsame Störungen abziehen. Im günstigsten Aufbau übernimmt er die gesamte Branchenstörung und hat nur 8 € zusätzliche Streuung. Ob ein deutscher Vergleichsmarkt diese Voraussetzung erfüllt, ist unbekannt. Eine unauffällige Vorperiode allein liefert dafür keinen Nachweis. [Roth (2022)](https://pubs.aeaweb.org/doi/10.1257/aeri.20210236) beschreibt die geringe Teststärke möglicher Vortrendprüfungen und die Risiken einer nachträglichen Auswahl anhand solcher Tests.

Die [Marktprobe](marktprobe.py) variiert nach Kenntnis des ersten Versuchs die Korrelation ρ der Branchenkomponenten in allen drei Vorfenstern und im Ziel. Wir halten die Regel „Parallel 1“ mit möglichen Übertragungen von 0 bis 30 € fest. Je Branche und Fenster sind X, Y, Z unabhängig standardnormalverteilt. Der erste Markt erhält 24 X Euro, der zweite 24 (ρ X + √(1 − ρ²) Y) + 8 Z Euro. Die Streuung der Differenz beträgt √(2 × 24² × (1 − ρ) + 8²) Euro. Die Korrelation der gesamten Störungen ist ρ × 24 / √640. Selbst bei ρ = 1 beträgt sie nur rund 0,949.

| ρ der Branchenkomponenten | Streuung nach Abzug | +40 € richtig erkannt | −40 € richtig erkannt | Fehlalarm bei Krise nur im Vergleichsmarkt |
|---:|---:|---:|---:|---:|
| 0,00 | 34,87 € | 0,02 % | 0,00 % | 0,00 % |
| 0,50 | 25,30 € | 0,24 % | 0,00 % | 0,07 % |
| 0,80 | 17,16 € | 5,78 % | 0,00 % | 1,78 % |
| 0,90 | 13,39 € | 32,33 % | 0,00 % | 13,84 % |
| 0,95 | 11,03 € | 72,26 % | 0,00 % | 44,08 % |
| 0,99 | 8,69 € | 98,17 % | 0,01 % | 88,65 % |
| 1,00 | 8,00 € | 99,61 % | 0,01 % | 95,71 % |

**Die Erkennung ist stark asymmetrisch.** Die bis zu 30 € angenommene Lohnübertragung erweitert die obere Intervallgrenze. Ein negativer Effekt von −40 € lässt sich so fast nie absichern. Wenn die Krise nur den zweiten Markt trifft, kann eine engere Spanne sogar eine falsche Richtung begünstigen. Beim beobachtungsgleichen Zwilling mit −40 € Wirkung und +80 € zusätzlichem Trend ist jede in Spalte 3 gezählte Entscheidung falsch. Die reine Nullwelt ohne Sonderschock ergibt bei diesen sieben Konstellationen keine Richtungsentscheidung.

Je Zeile und Welt gibt es 10.000 Läufe. Der Startwert 211227 unterscheidet sich vom ersten Kausaltest. Alle Varianten teilen Zufallszahlen innerhalb eines Laufs. Die Anteile beziehen sich auf alle Läufe einschließlich offener Entscheidungen. Der Monte-Carlo-Standardfehler je Anteil beträgt höchstens 0,5 Prozentpunkte. Ein beobachteter Nullanteil schließt Fehler nicht aus. Das Raster ist eine Sensitivitätsanalyse ohne Auswahl eines optimalen Werts.

Für den echten Vergleich muss vor Kenntnis des Zielwerts feststehen, warum der zusätzliche Markt denselben Einflüssen ausgesetzt sein soll, ob die Reform ihn selbst erreicht und welche abweichenden Schocks glaubwürdig sind. Solange diese Belege fehlen, bleiben wir bei der Beschreibung des Gruppenunterschieds.

## Reproduktion

Die [Steueranalyse](Steuerabgleich.md), [Kinderzuschlagsprüfung](Kizpruefung.md) und den [Kausaltest](Kausaltest.md) nach den dortigen Anleitungen ausführen. Für die Verbundrechnung werden die Referenzen aus [Versuch B](Budgetabgleich.md) und der KiZ-Gegenprobe benötigt. Mit Python ab 3.9 im Projektstamm fortfahren.

```sh
M=pilot.pruefungen.lohn2015.ruecktest.simulation
V=output/forschung/vertiefung
python3 -B -m "$M.zusammenspiel" output/forschung/abc/b "$V/kiz" "$V/verbund"
python3 -B -m "$M.marktprobe" --ausgabe "$V/markt"
python3 -B -m unittest pilot.test_steuerabgleich2015 pilot.test_kizpruefung2015 pilot.test_kausaltest2015 pilot.test_vertiefung2015
```

Die CSV-Datei `verbund/konten.csv` enthält die fünf Budgets je Fall in Cent. `original` und `angeglichen` sind externe Rechnungen, `projekt`, `fix` und `neu` die drei Projektvarianten. In den Unterordnern stehen die Bilanzen als `ergebnis.json`. Die Marktprobe speichert zuerst den Versuchsplan und prüft beim Wiederholen die Dateiinhalte. Abweichende Versionen müssen in getrennten Verzeichnissen laufen.
