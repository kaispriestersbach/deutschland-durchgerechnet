# Wie die Einkommensspitze den Vergleich mit dem ifo verändert

**Interne Rechnung vom 23. Dezember 2026** · [Methode und Quellen](Methode.md) · [119 Vergleiche](ergebnisse/aenderung.csv) · [Gemeinsame Verteilung](ergebnisse/kreuztabelle.csv) · [Vorheriger Lauf mit Leistungsbezug](../bezug/README.md)

**Der mittlere absolute Abstand der sieben Gesamtwerte sinkt von 425 auf 377 € im Jahr. Im obersten Einkommenszehntel steigt er von 602 auf 1.538 €.** Den Ausschlag für das bessere Gesamtmittel gibt Die Linke. Ohne sie wächst der mittlere Abstand der übrigen sechs Programme von 306 auf 318 €. Die Übereinstimmung mit dem ifo ist ein Vergleich zwischen Modellen. Wie gut wir die Verteilung treffen, prüfen wir auch an Daten außerhalb des Programmvergleichs.

## Sieben Programme auf denselben 20.100 synthetischen Profilen

Veränderung des verfügbaren Jahresnettos 2025 in Euro je Kernfamilie einschließlich Alleinstehender, bei unveränderter Beschäftigung und vor zusätzlicher Finanzierung. Positiv bedeutet Entlastung. Abstand = eigene Wirkung abzüglich [ifo, Tabellen 3–9](https://www.ifo.de/DocDL/sd-2025-digital-02-bloemer-etal-bundestagswahl-2025-wahlprogramme-ZEIT.pdf). Die letzten zwei Spalten zeigen den Abstand im obersten Zehntel der Personen nach bedarfsgewichtetem Netto vor der Reform. Alle Spalten sind einzeln gerundet.

| Programm | Bisher | Neu | ifo | Abstand bisher | Abstand neu | Abstand oben bisher | Abstand oben neu |
|---|---:|---:|---:|---:|---:|---:|---:|
| AfD | +2.397 | +2.430 | +3.328 | −931 | −898 | −2.930 | −2.313 |
| BSW | +3.469 | +3.437 | +4.033 | −564 | −596 | −154 | −967 |
| CDU/CSU | +1.426 | +1.526 | +1.657 | −231 | −131 | −36 | +318 |
| FDP | +2.626 | +2.689 | +2.627 | −1 | +62 | +243 | +608 |
| Grüne | −42 | −65 | +22 | −64 | −87 | −550 | −828 |
| Die Linke | +421 | +10 | −718 | +1.139 | +728 | +298 | −4.621 |
| SPD | +145 | +59 | +194 | −49 | −135 | +4 | −1.112 |

Das Ausgangsnetto aller Einheiten rückt von 43.022 auf 44.149 € an die 44.630 € beim ifo heran. Das oberste Zehntel entfernt sich von 125.014 € beim ifo. Es steigt bei uns von 126.826 auf 138.146 €. Nur die AfD kommt dort in ihrer Reformwirkung näher an das ifo heran. Die Zusammensetzung der Zehntel kann sich zwischen den Läufen ändern.

* Bei den sieben Gesamtwerten liegen AfD, CDU/CSU und Die Linke näher am ifo.
* Bei den 70 Zehntelwerten schrumpft der absolute Abstand 38-mal. Sein Mittel steigt von 490 auf 577 €. Einzelne große Abweichungen wiegen schwer.
* Bei den 42 Familientypen schrumpft er 18-mal. Das Mittel fällt von 1.594 auf 1.552 €. Insgesamt kommen 59 von 119 Vergleichen näher heran.

## Was wir über die gemeinsame Verteilung wissen

Wir ersetzen die Einkommensspitze aus 2018 durch 13 obere Klassen aus der [Steuerstatistik 2022](https://www.destatis.de/DE/Themen/Staat/Steuern/Lohnsteuer-Einkommensteuer/Publikationen/Downloads-Lohn-und-Einkommenssteuern/statistischer-bericht-lohn-einkommensteuer-2140710227005.html). Die erfassten 783.865 Fälle vertreten nach Fortschreibung 358,7 Mrd. € zu versteuerndes Einkommen. Wir verknüpfen die Klassen mit den [Vermögensdaten der Bundesbank von 2023](https://publikationen.bundesbank.de/caas/v1/media/954594/referenceDoc/7c139d8007866d806837cd594f1c630e#page=78) und mit den in Veranlagungen erfassten Kapitalerträgen. Die [52 Vorgaben zu Familie, Einkommen und Bezug](ergebnisse/kalibrierung.csv) gelten weiter. Keine Programmwirkung geht in die Gewichte ein.

| Kennzahl in der obersten Gruppe | Bisher | Neu | Bundesbank | Verwendung |
|---|---:|---:|---:|---|
| Mittleres Nettovermögen im obersten Bruttozehntel | 731.018 € | 1.058.535 € | 1.058.600 € | Kalibrierung |
| Mittleres Finanzvermögen dort | 156.622 € | 274.329 € | 274.600 € | Kalibrierung |
| Median des Nettovermögens dort | 300.600 € | 531.150 € | 649.700 € | Kontrolle |
| Median des Finanzvermögens dort | 82.000 € | 161.065 € | 147.700 € | Kontrolle |
| Mittleres Jahresbrutto im obersten Vermögenszehntel | 132.509 € | 147.596 € | 161.200 € | Kontrolle |
| Median des Jahresbruttos dort | 84.383 € | 94.336 € | 116.000 € | Kontrolle |

Alle vier freien Vergleiche oben rücken näher an die Bundesbank. Über alle sechs Gruppen gelingt das bei 12 von 24 [Kontrollwerten](ergebnisse/phf.csv). Bisher konnten wir für Nettovermögen nur das Mittel der alten Vermögensgruppe ansetzen. Die neue Gewichtung erhält die Größen aller sechs Vermögensgruppen. Die Mittel nach Brutto sind wegen gerundeter Quellenwerte leicht normiert.

Zwei weitere Kontrollen warnen vor einer zu starken Konzentration. Das oberste Prozent nach bedarfsgewichtetem Netto erhält bisher 7,32 % und neu 8,50 % des Einkommens. [EU-SILC 2025](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ilc_di01?geo=DE&time=2025&lang=de) weist 5,1 % aus. Bei einer Rangfolge nach verfügbarem Familiennetto ohne Bedarfsskala liegen 4,03 % der Einheiten gleichzeitig im obersten Einkommens- und Vermögenszehntel. In einer [experimentellen Verknüpfung von Eurostat für 2020](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/icw_res_01?geo=DE&lang=en) sind es 3,1 % der Haushalte. Jahre, Abgrenzungen und die Abdeckung extremer Werte unterscheiden sich.

### Das oberste Prozent nach Familienbrutto

Die rund 491.000 Einheiten beginnen im neuen Lauf bei 293.522 € Jahresbrutto. Ihr mittleres Finanzvermögen steigt von 176.614 auf 517.008 €, ihr mittlerer jährlicher Kapitalertrag von 18.550 auf 45.963 €. Ihr Anteil an allen modellierten Kapitalerträgen steigt von 12,7 auf 26,4 %. 69,8 % dieser Einheiten liegen auch im obersten Vermögenszehntel, gegenüber 64,1 % im alternativen Lauf. Diese Verknüpfung innerhalb der [Spitzengruppen](ergebnisse/spitze.csv) ist modelliert. Die ifo-Studie veröffentlicht für diese Gruppe keinen Vergleichswert.

| Programm | Wirkung je Einheit im obersten Brutto-Prozent bisher | Neu | Änderung des Beitrags zum Gesamtmittel |
|---|---:|---:|---:|
| AfD | +20.860 | +24.168 | +33,1 |
| BSW | +5.416 | −47 | −54,6 |
| CDU/CSU | +17.108 | +19.332 | +22,2 |
| FDP | +23.631 | +25.932 | +23,0 |
| Grüne | −11.208 | −13.044 | −18,4 |
| Die Linke | −108.068 | −143.081 | −350,1 |
| SPD | −15.156 | −23.262 | −81,1 |

Der [Beitrag](ergebnisse/wirkung.csv) einer Gruppe entspricht ihrem Anteil an den Einheiten mal der Wirkung je Einheit. Beim Programm der Linken erklärt die veränderte Wirkung im obersten Prozent rechnerisch rund 350 € der gesamten Verschiebung um 412 €. Die Zusammensetzung beider obersten Prozente unterscheidet sich.

## Welche Annahmen verschieben das Ergebnis?

Wir stellen die Bestandteile nacheinander um. Die vier Beiträge einschließlich der jeweiligen Gewichtung addieren sich vor Rundung zur Änderung des Gesamtmittels. Die Reihenfolge beeinflusst die Aufteilung. Die beiden letzten Spalten zerlegen separat den neuen Abstand zum ifo in die Wirkung unserer Programmauslegung und den verbleibenden Abstand des Nachbaus.

| Programm | Einkommensklassen € | Erträge oben € | Vermögen und Gewichte € | Erträge nach Vermögen € | Änderung € | Andere Auslegung € | Rest zum ifo € |
|---|---:|---:|---:|---:|---:|---:|---:|
| AfD | +45,3 | +9,4 | −3,1 | −19,0 | +32,5 | −347,7 | −550,3 |
| BSW | −12,3 | −35,5 | +10,7 | +4,6 | −32,5 | −489,2 | −107,3 |
| CDU/CSU | +43,8 | +2,5 | +49,5 | +4,1 | +99,8 | −6,6 | −124,4 |
| FDP | +59,9 | +3,1 | −6,1 | +6,7 | +63,6 | +0,2 | +62,1 |
| Grüne | −31,1 | +2,5 | +6,1 | −0,9 | −23,4 | 0,0 | −87,0 |
| Die Linke | −358,3 | −75,8 | +38,0 | −15,6 | −411,6 | +838,6 | −111,1 |
| SPD | −53,9 | −40,8 | +6,4 | +2,0 | −86,2 | 0,0 | −134,8 |

* **Die Linke** reagiert besonders stark auf hohe Einkommen. Der Beitrag der persönlichen Sozialabgaben zur Veränderung beträgt −264 €, der der tariflichen Einkommensteuer −199 €. Die entfallende Abgeltungsteuer wirkt mit +58 € dagegen. Die Auslegung der 53-%-Grenze und der Kindergeldanrechnung erklärt, weshalb der eigene Wert bei +10 € liegt, der [Nachbau der ifo-Annahmen](ergebnisse/vergleich.csv) bei −829 € und das ifo bei −718 €.
* **SPD und BSW** beziehen Kapitalerträge im Modell in den progressiven Tarif ein. Die höheren Erträge verringern die Entlastung. Beim BSW bleibt der Unterschied in der Behandlung der Kinder ein wesentlicher Teil des Abstands.
* **AfD, CDU/CSU und FDP** gewinnen im Mittel jeweils rund 35 € zusätzliche Entlastung aus dem Solidaritätszuschlag. Bei der Union ändern sich auch die Wirkungen beim Bürgergeld um +73 € und beim Wohngeld um −22 €. Die Kalibrierung verschiebt Gewichte auch außerhalb der Spitze. Bei der AfD bleiben unterschiedliche Familienregeln und ein großer ungeklärter Rest.
* **Grüne** zeigen im Einkommensteuerkonto eine um 59 € geringere Entlastung. Ein Teil davon wird durch rund 35 € zusätzliche Entlastung beim Solidaritätszuschlag ausgeglichen.

## Wenn wir stattdessen die oberen Einkommen aus EU-SILC vorgeben

In einer [zweiten Rechnung](ergebnisse/befragung.csv) gewichten wir dieselben Profile zusätzlich nach drei Grenzen und zwei Einkommensanteilen aus EU-SILC. Dafür lösen wir die festen Gewichte der Steuerfälle. Die [ausgewiesenen oberen Klassen](ergebnisse/silc.csv) enthalten dann nur noch rund 590.000 Fälle und 181,1 Mrd. € zu versteuerndes Einkommen. Wir bevorzugen für die Analyse hoher Steuerbeträge den Hauptlauf, weil er die amtlichen Klassen erhält. Der mittlere absolute Abstand im Befragungslauf beträgt 499 € insgesamt und 1.758 € im obersten Zehntel.

| Programm | Steuerstatistik € | Gegenrechnung EU-SILC € | Abstand EU-SILC zum ifo € | Spanne aus sieben Einzeländerungen im Hauptlauf € |
|---|---:|---:|---:|---:|
| AfD | +2.430 | +2.332 | −996 | +2.402 bis +2.446 |
| BSW | +3.437 | +3.485 | −548 | +3.387 bis +3.486 |
| CDU/CSU | +1.526 | +1.439 | −218 | +1.501 bis +1.535 |
| FDP | +2.689 | +2.598 | −29 | +2.657 bis +2.728 |
| Grüne | −65 | +15 | −7 | −72 bis −49 |
| Die Linke | +10 | +972 | +1.690 | −108 bis +206 |
| SPD | +59 | +197 | +3 | +4 bis +115 |

Die [sieben Varianten](ergebnisse/varianten.csv) verändern einzeln die anfängliche Rangbindung, die Kapitalbasis, die Fortschreibung, die Klassenmittel oder die Auflösung. Der Befragungslauf ist eine eigene Neugewichtung. Bei der Linken wechselt das Vorzeichen bereits unter den Einzeländerungen. Bei den Grünen wechselt es in der Gegenrechnung mit EU-SILC. Keines dieser Intervalle ist ein Konfidenzintervall.

Die [Vermögensteuer](ergebnisse/abgabe.csv) bleibt separat. Im Anschlussmodell mit einem Eigentümer je Haushalt ergibt sich beim BSW ein Aufkommen von 1,32 Mrd. €, bei der Linken von 31,42 Mrd. €. Verteilen wir das Eigentum hälftig auf zwei Personen, sinkt es auf 0,30 bzw. 14,51 Mrd. €. Diese Bestandsabgaben gehören ausschließlich zur [Folgerechnung 2026–2029](ergebnisse/folge.csv).

## Reproduzieren

```sh
python3 -B -m forschung.simulation.steuer.spitze.pruefen --lokal
python3 -B -m unittest forschung.test_steuer_spitze
```

Die lokale Ansicht liegt unter `output/forschung/simulation/steuer/spitze/index.html`. Sie enthält alle Vergleiche, die gemeinsame Verteilung und die Gegenrechnungen. Daneben liegen 20.100 synthetische Profile sowie 272.776 Zeilen mit den nach Antragszustand und Rang geteilten Wirkungen. Die Rechenläufe benötigen keine Netzwerkverbindung. `--schreiben` erneuert nur die 18 aggregierten Tabellen dieses Laufs.

[Steuereingaben](steuer2022.csv) · [PHF-Eingaben](phf2023.csv) · [Steuerklassen im Modell](ergebnisse/steuerklassen.csv) · [Kontrollen](ergebnisse/kontrolle.csv) · [Staat](ergebnisse/staat.csv) · [Sozialindikatoren](ergebnisse/sozial.csv) · [Familien mit niedrigem Einkommen](ergebnisse/familien.csv) · [Zerlegung nach Familientyp](ergebnisse/zerlegung.csv)
