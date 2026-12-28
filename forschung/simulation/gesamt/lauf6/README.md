# Wer gewinnt nach der Gegenfinanzierung?

**Interne Modellrechnung · Steuerlauf 6 · 2026 bis 2029**

[Methode und Quellen](Methode.md) · [Jahreskonten](ergebnisse/jahre.csv) · [Alle Gruppen](ergebnisse/gruppen.csv) · [Gegenproben](ergebnisse/proben.csv) · [Offene Annahmen](ergebnisse/annahmen.csv) · [Vorgängerrechnung](../README.md)

> Teil eines KI-Experiments. Programmstellen, Code und Texte sind mit KI entstanden. Auch die [zweite Lesung der Programme](../../../programmauftrag/r0/zweit/README.md) stammt von KI-Agenten. Eine unabhängige Fachprüfung steht aus. Text überarbeitet am 28. Dezember 2026. Die sieben bisherigen Ergebnistabellen sind unverändert, eine achte mit Gegenproben ist hinzugekommen.

> **Es gibt eine neuere Rechnung.** [Lauf 7](../lauf7/README.md) trennt festgelegte Vorhaben von Zielen und Annahmen und korrigiert die Basis der Körperschaftsteuer sowie die Zahl der Renten.

**Wer die Restlücke trägt, entscheidet bei AfD, Union und FDP über die Mehrheit.** 2026 gewinnen bei einer Umlage auf das gesamte positive Netto zwischen 16 und 28 % der Kernfamilien in diesen drei Programmen. Bei einem Zuschlag zur bisherigen Einkommensteuer sind es zwischen 68 und 82 %. Bei BSW, Grünen, Linken und SPD gewinnt in der Hauptrechnung unter allen drei vollständigen Umlagen jeweils eine Mehrheit. Bei Grünen und SPD kann sich das ändern, je nachdem, wie wir Rentenansprüche und Programmziele behandeln.

**Der Mittelwert nach voller Umlage taugt nicht als Rangfolge.** Er ist das Gegenstück zu den Konten von Betrieben, Versicherungsträgern, weiteren Empfängern und Ausland. Bei der Linken gewinnen in der Hauptrechnung rund 83,5 % der Familien, im Mittel stehen −230 € im Jahr. Mit einer höheren Basis der Körperschaftsteuer werden daraus rund +113 €, die Gewinnerquote bleibt fast gleich. Beim BSW verschwindet das Plus von 218 €, sobald knapp ein Viertel der zusätzlichen Rentenbeiträge der Selbständigen gebunden wird.

**Bei BSW und Linken sind die Mehrheiten belastbarer als die Beträge.** Sie bleiben in allen gerechneten [Kombinationen offener Annahmen](ergebnisse/annahmen.csv) bestehen. Bei der Union wechselt die Mehrheit mit Freibetrag, wenn die Sozialbeiträge nicht auf 40 % sinken. Bei der SPD kippt sie unter zwei der drei Umlagen, wenn der bisherige Einkommensteuertarif bleibt. Bei Grünen und SPD kippt sie dort auch, wenn die zusätzlichen Rentenbeiträge vollständig als Rücklage gebunden werden.

## Wie viel bleibt 2026 übrig?

Wir vergleichen die erfassten Teile der Programme mit unverändertem Recht auf derselben kalibrierten synthetischen Bevölkerung. Die 49,1 Mio. Kernfamilien umfassen auch Alleinstehende. Alle Eurobeträge haben die Kaufkraft von 2025. Sie messen Budgetänderungen einschließlich modellierter Preisvorteile, vermiedener Eigenzahlungen und Abgaben aus dem Vermögen. Neue Rentenansprüche und viele öffentliche Leistungen bleiben unbewertet.

**Vor Umlage** sind die im Projekt erfassten Finanzierungsvorschläge der Parteien schon eingerechnet. Die Lücke enthält den verbleibenden Bedarf des erweiterten öffentlichen Bereichs einschließlich Sozialkassen. Das Modell verteilt ihn versuchsweise nach drei einheitlichen Regeln. Die zusätzlichen Umlagen sind eigene Szenarien.

* **Netto** belastet das gesamte positive Ausgangsnetto einschließlich Renten und Transfers proportional.
* **Schutz** lässt 17.334 € je Bedarfsgewicht und Jahr frei und belastet nur den darüberliegenden Teil.
* **Steuer** erhebt einen Zuschlag auf die bisherige Einkommensteuer einschließlich Abgeltungsteuer. Wer keine solche Steuer zahlt, leistet in diesem Szenario keinen Beitrag zur Restlücke.

Die Spalten vor und nach Umlage zeigen die Änderung in Euro je Kernfamilie. Die Paare **+ / −** zeigen die Anteile mit Gewinn und Verlust in Prozent. Kleine unveränderte Anteile und Rundung können die Summe beeinflussen. Alle drei Umlagen schließen pro Programm dieselbe Lücke. Deshalb ist das Mittel über alle Familien jeweils gleich.

| Partei | Lücke, Mrd. € | Vor Umlage € | Danach € | Netto + / − | Schutz + / − | Steuer + / − |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 145,1 | +2.820 | −135 | 16,4 / 83,6 | 49,2 / 50,8 | 67,8 / 32,2 |
| BSW | 184,4 | +3.973 | +218 | 67,6 / 32,4 | 80,2 / 19,8 | 84,8 / 15,2 |
| CDU/CSU | 96,8 | +1.564 | −407 | 23,7 / 76,3 | 47,3 / 52,7 | 69,8 / 30,2 |
| FDP | 175,6 | +2.975 | −601 | 28,1 / 71,9 | 56,4 / 43,6 | 81,7 / 18,3 |
| Grüne | 22,9 | −273 | −739 | 62,6 / 37,4 | 65,0 / 35,0 | 69,0 / 31,0 |
| Die Linke | 28,1 | +342 | −230 | 83,5 / 16,5 | 83,5 / 16,5 | 83,5 / 16,5 |
| SPD | 21,9 | −158 | −603 | 55,6 / 44,4 | 68,5 / 31,5 | 81,3 / 18,7 |

Ein Beispiel liefert die FDP. Die Lücke von 175,6 Mrd. € entspricht 3.576 € je Kernfamilie. Die mittlere Entlastung von 2.975 € vor Umlage reicht dafür nicht aus. Je nach Schlüssel gewinnen trotzdem 28,1 %, 56,4 % oder 81,7 % der Familien. Im obersten Einkommenszehntel fallen in allen sieben Programmen rund 26 % der Nettoumlage an, mit Freibetrag knapp 42 % und beim Steuerzuschlag 53 %.

### Was sagt der Mittelwert nach Umlage aus?

Jeder Euro wird im Modell genau einmal gegengebucht. Ist die Lücke vollständig geschlossen, ergeben alle Konten zusammen null. Das Konto der Familien ist deshalb immer das Gegenstück der übrigen vier. Die Tabelle zeigt die Änderungen 2026 in Mrd. €. Abweichungen von null sind Rundung.

| Partei | Familien | Betriebe | Versicherungsträger | Weitere Empfänger | Ausland |
|---|---:|---:|---:|---:|---:|
| AfD | −6,6 | +6,4 | 0,0 | +0,3 | −0,1 |
| BSW | +10,7 | −1,3 | −15,2 | +5,8 | 0,0 |
| CDU/CSU | −20,0 | +17,1 | 0,0 | +2,9 | 0,0 |
| FDP | −29,5 | +28,8 | 0,0 | +0,8 | 0,0 |
| Grüne | −36,3 | +20,3 | 0,0 | +9,5 | +6,5 |
| Die Linke | −11,3 | −52,5 | −15,2 | +72,4 | +6,5 |
| SPD | −29,6 | +17,0 | 0,0 | +6,1 | +6,5 |

Daraus folgen drei Einschränkungen.

* **Ein Minus bedeutet nicht, dass ein Programm Familien insgesamt schadet.** Bei Union und FDP steht dem Minus vor allem ein Plus der Betriebe gegenüber. Wem es über Gewinne, Löhne oder Preise zugutekommt, ist offen.
* **Viele öffentliche Leistungen zählen nur als Kosten.** Zu den weiteren Empfängern gehören Schulen, Wohnungsbau und Klimaschutz. Die Familien finanzieren diese Ausgaben mit. Gebucht sind nur ersparte Zahlungen für Essen, Fahrkarten und Netzentgelte. Der übrige Nutzen fehlt im Budget. Bei der Linken geht es nach Abzug dieser Ersparnis um 72,4 Mrd. € oder 1.475 € je Kernfamilie.
* **Die Zurechnung verschiebt den Mittelwert stark.** Buchen wir die Betriebssalden vollständig auf die Familien, sinkt das Mittel bei der Linken von −230 auf −1.298 €. Bei den Grünen steigt es von −739 auf −326 €, bei der FDP von −601 auf −15 €. Zählen auch die weiteren Empfänger und die Versicherungsträger mit, bleibt nur das Gegenkonto des Auslands übrig. Das sind −132 € je Familie bei Grünen, Linken und SPD, rund +2 € bei der AfD und null bei den übrigen. Beides sind Rechengrenzen und keine Schätzung der tatsächlichen Verteilung.

Aussagekräftiger ist, **welche** Familien gewinnen. Darauf bauen die folgenden Abschnitte auf.

### Wer gewinnt bei jedem der drei Wege?

Wir folgen jeweils denselben Familien. Die ersten vier Spalten teilen sie in Prozent auf. „Beide Vorzeichen“ bedeutet ein Plus bei mindestens einem Weg und ein Minus bei einem anderen. „Mit Null“ erfasst die übrigen Grenzfälle. Der Median ist die mittlere Familie in der nach Budgetänderung sortierten Verteilung.

| Partei | Stets Gewinn | Stets Verlust | Beide Vorzeichen | Mit Null | Median Netto € | Median Schutz € | Median Steuer € |
|---|---:|---:|---:|---:|---:|---:|---:|
| AfD | 14,9 | 30,8 | 54,2 | 0,0 | −853 | −41 | +305 |
| BSW | 62,1 | 10,4 | 27,4 | 0,0 | +958 | +1.550 | +2.207 |
| CDU/CSU | 7,8 | 11,9 | 80,3 | 0,0 | −360 | −37 | +107 |
| FDP | 9,9 | 2,8 | 87,3 | 0,0 | −537 | +167 | +337 |
| Grüne | 61,9 | 30,6 | 7,5 | 0,0 | +115 | +224 | +311 |
| Die Linke | 83,3 | 16,3 | 0,5 | 0,0 | +2.120 | +2.186 | +2.170 |
| SPD | 49,6 | 13,9 | 36,5 | 0,0 | +52 | +62 | +149 |

Bei der SPD gewinnt über die drei Wege jeweils eine Mehrheit, aber nur 49,6 % gewinnen **bei jedem einzelnen Weg**. Bei der Union hängt das Vorzeichen für 80,3 % von der Finanzierung ab. Bei der Linken gilt das für 0,5 %. [Schnittmengen für alle Gruppen und Jahre](ergebnisse/stabil.csv)

### Wer verliert eine anfängliche Entlastung?

Anteil **aller** Kernfamilien in Prozent, die vor der Umlage gewinnen und nach ihr verlieren. Der Mix deckt zunächst die Hälfte über die Nettoumlage.

| Partei | Netto | Schutz | Steuer | Mix |
|---|---:|---:|---:|---:|
| AfD | 83,4 | 50,5 | 31,9 | 38,4 |
| BSW | 27,4 | 14,8 | 10,1 | 8,1 |
| CDU/CSU | 74,1 | 50,5 | 28,0 | 37,3 |
| FDP | 71,0 | 42,8 | 17,4 | 37,9 |
| Grüne | 16,7 | 14,4 | 10,3 | 6,0 |
| Die Linke | 1,5 | 1,5 | 1,5 | 0,8 |
| SPD | 35,5 | 22,6 | 9,9 | 25,7 |

## Wie verteilen sich die Belastungen?

Die Reihenfolge innerhalb jeder Zelle lautet **Netto / Schutz / Steuer**. Die Beträge zeigen das Mittel je Kernfamilie nach Umlage 2026. D1 enthält die einkommensärmsten 10 % der Personen, D5 die Personen zwischen dem 40. und 50. Perzentil, D10 die einkommensstärksten 10 %. Die Zuordnung nach bedarfsgewichtetem Ausgangsnetto bleibt fest.

| Partei | D1 € | D5 € | D10 € |
|---|---:|---:|---:|
| AfD | −554 / +313 / +310 | −358 / +332 / +969 | +716 / −4.695 / −8.570 |
| BSW | +142 / +1.244 / +1.241 | +1.304 / +2.181 / +2.991 | −7.784 / −14.665 / −19.584 |
| CDU/CSU | −538 / +40 / +39 | −557 / −97 / +329 | +376 / −3.235 / −5.817 |
| FDP | −731 / +318 / +316 | −1.047 / −212 / +559 | +461 / −6.090 / −10.775 |
| Grüne | +327 / +463 / +463 | −23 / +86 / +186 | −6.965 / −7.819 / −8.430 |
| Die Linke | +4.489 / +4.657 / +4.657 | +2.795 / +2.929 / +3.052 | −31.423 / −32.470 / −33.221 |
| SPD | −29 / +101 / +101 | +24 / +128 / +224 | −5.752 / −6.569 / −7.153 |

* In D1 bleiben BSW, Grüne und Linke im Mittel unter allen drei Regeln im Plus. Bei AfD, Union, FDP und SPD wechselt das Vorzeichen mit der Finanzierung.
* In D10 bleiben BSW, Grüne, Linke und SPD unter allen drei Regeln im Minus. Bei AfD, Union und FDP bleibt der Mittelwert nur mit der allgemeinen Nettoumlage positiv. Selbst dann gewinnen bei der AfD in D10 lediglich 27,7 %.
* Unter den 70 Kombinationen von Partei und Einkommenszehntel liegen 23 Gruppenmittel bei allen drei Umlagen im Plus und 12 stets im Minus. Bei 35 hängt die Richtung von der Finanzierung ab.

### Wenn der Freibetrag gilt

Der Freibetrag dient als gemeinsames Beispiel für die folgenden drei Tabellen. Zunächst der **Anteil mit Gewinn in Prozent**. Die Gruppen überlappen sich. Auch 0,0 und 100,0 % können gerundete Werte sein.

| Partei | D1 | D10 | Mit Kindern | Transfers | Rentenbezug | Selbständigkeit |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 100,0 | 21,3 | 92,6 | 89,8 | 50,2 | 51,6 |
| BSW | 98,6 | 2,8 | 72,7 | 93,4 | 86,7 | 18,0 |
| CDU/CSU | 92,2 | 0,5 | 64,6 | 76,2 | 44,5 | 38,9 |
| FDP | 98,3 | 13,4 | 52,6 | 88,8 | 44,0 | 48,5 |
| Grüne | 89,9 | 0,0 | 60,8 | 96,3 | 85,1 | 13,0 |
| Die Linke | 95,9 | 8,8 | 75,2 | 98,3 | 96,6 | 24,5 |
| SPD | 98,5 | 3,0 | 75,3 | 94,4 | 58,7 | 18,2 |

**Durchschnitt in Euro nach Familientyp**. Die Kinderzahlen beziehen sich auf Minderjährige. „Allein“ und „Paar“ stehen jeweils für Kernfamilien ohne minderjährige Kinder.

| Partei | Allein | Alleinerz. 1–2 | Alleinerz. 3+ | Paar | Paar 1–2 | Paar 3+ |
|---|---:|---:|---:|---:|---:|---:|
| AfD | −628 | +2.215 | +1.280 | −1.853 | +4.437 | +6.841 |
| BSW | +528 | +1.062 | +624 | −115 | −1.154 | +3.253 |
| CDU/CSU | −201 | +180 | −573 | −929 | −466 | +712 |
| FDP | −182 | −239 | +354 | −1.277 | −1.148 | −196 |
| Grüne | −374 | +431 | +1.222 | −1.006 | −2.251 | −143 |
| Die Linke | +442 | +7.382 | +27.248 | −1.243 | −5.687 | +13.330 |
| SPD | −398 | −48 | +299 | −735 | −1.522 | +80 |

**Durchschnitt in Euro nach Ausgangslage**. Eine Person mit dem jeweiligen Merkmal genügt für die Zuordnung der Familie. Zu den Transfers zählen Bürgergeld, Grundsicherung im Alter, Wohngeld und Kinderzuschlag.

| Partei | Rentenbezug | Transfers | Selbständigkeit | Kapitalerträge | Privat versichert |
|---|---:|---:|---:|---:|---:|
| AfD | −427 | +523 | −1.355 | −151 | −742 |
| BSW | +918 | +946 | −13.410 | −873 | −7.919 |
| CDU/CSU | −513 | −180 | −1.658 | −697 | −1.462 |
| FDP | −930 | +309 | −3.343 | −1.135 | −2.450 |
| Grüne | +189 | +578 | −9.025 | −1.514 | −4.810 |
| Die Linke | +2.149 | +8.341 | −27.113 | −3.444 | −16.340 |
| SPD | −24 | +95 | −8.453 | −1.218 | −3.791 |

Die Gruppenmittel enthalten dieselbe Abgrenzung wie das Gesamtmittel. Bei kleinen Gruppen wie den Alleinerziehenden mit mindestens drei Kindern kommt die Unsicherheit der synthetischen Profile hinzu.

Bei der Linken gewinnen 69,3 % der Paare mit ein oder zwei Kindern. Der Median liegt bei +3.816 €, das Mittel bei −5.687 €. Die Gruppe enthält auch sehr hohe Einkommen und Vermögen. Für Familien mit selbständigem Einkommen beträgt der Median dort −4.457 €, das Mittel −27.113 €. Zusätzliche Rentenbeiträge belasten heute das verfügbare Geld. Was davon als Altersversorgung zurückfließt oder andere Vorsorge ersetzt, geht in diesen Vergleich nicht ein.

### Wie verändert sich das Armutsrisiko?

Veränderung in Prozentpunkten 2026. Wir halten 60 % des ursprünglichen bedarfsgewichteten Medians im Modell fest, rund 17.305 € jährlich. Dieser Wert liegt knapp unter dem externen Freibetrag von 17.334 €. Maßgeblich ist hier das Geldeinkommen ohne Preisvorteile und Vermögensteuer. Ein negatives Vorzeichen bedeutet, dass weniger Menschen bzw. Kinder unter dieser Schwelle liegen.

| Partei | Alle Netto | Alle Schutz | Alle Steuer | Kinder Netto | Kinder Schutz | Kinder Steuer |
|---|---:|---:|---:|---:|---:|---:|
| AfD | +2,52 | −0,93 | −0,84 | +3,19 | −1,86 | −1,83 |
| BSW | +1,30 | −2,73 | −2,66 | +3,07 | −1,27 | −1,22 |
| CDU/CSU | +1,75 | −0,27 | −0,18 | +2,19 | −0,15 | −0,04 |
| FDP | +3,22 | −0,77 | −0,66 | +5,45 | −0,19 | −0,11 |
| Grüne | −0,14 | −0,46 | −0,45 | −0,46 | −0,76 | −0,76 |
| Die Linke | −6,87 | −7,11 | −7,09 | −12,31 | −12,41 | −12,41 |
| SPD | +0,40 | −0,15 | −0,15 | +0,12 | −0,36 | −0,35 |

Bei der FDP steigt der Anteil der Kinder unter der festen Grenze mit der allgemeinen Nettoumlage um 5,45 Prozentpunkte und sinkt beim Freibetrag um 0,19 Punkte. Eine Umlage auch auf kleine Einkommen kann eine anfängliche Entlastung übersteigen. Die Jahreskonten enthalten zusätzlich die Quotenänderung bei einer mitwandernden Schwelle und die Änderung des Gini-Koeffizienten.

## Welche Annahmen tragen die Ergebnisse?

### Wie groß müssten die Umlagen sein?

Die ersten drei Spalten zeigen die erforderlichen Sätze in Prozent der jeweiligen Grundlage 2026. Ein Steuerzuschlag von 38,65 % beim BSW bedeutet zum Beispiel 386,50 € auf bisher 1.000 € Steuerschuld. Die hohen Sätze zeigen, wie anspruchsvoll der jeweilige Weg wäre. Die Modelle unterstellen unverändertes Verhalten.

„Früher“ verwendet die Spalte `neu` der [eingefrorenen Vergleichsrechnung](../ergebnisse/gruppen.csv) unter der Nettoumlage. „Jetzt“ misst denselben mittleren Budgetsaldo nach der neuen Integration. Die letzten Spalten zeigen eine alternative Bindung der zusätzlichen Rentenbeiträge der Selbständigen. Ein Strich bedeutet, dass es keine solchen Mehrbeiträge gibt.

| Partei | Netto % | Schutz % | Steuer % | Früher € | Jetzt € | Lücke bei Rücklage, Mrd. € | Danach mit Rücklage € |
|---|---:|---:|---:|---:|---:|---:|---:|
| AfD | 6,76 | 13,37 | 30,42 | −135 | −135 | – | – |
| BSW | 8,59 | 17,00 | 38,65 | −305 | +218 | 228,0 | −669 |
| CDU/CSU | 4,51 | 8,92 | 20,29 | −426 | −407 | – | – |
| FDP | 8,18 | 16,18 | 36,81 | −620 | −601 | – | – |
| Grüne | 1,07 | 2,11 | 4,80 | −740 | −739 | 54,1 | −1.375 |
| Die Linke | 1,31 | 2,59 | 5,89 | −736 | −230 | 78,6 | −1.259 |
| SPD | 1,02 | 2,02 | 4,59 | −603 | −603 | 53,1 | −1.239 |

Der Sprung beim BSW von −305 € auf +218 € und bei der Linken von −736 € auf −230 € umfasst mehrere Änderungen. Neben dem Steuer- und Beitragsmodell ändern sich Bevölkerung, Vermögensverteilung, Arbeitgeberzahlungen und die Zuordnung der Versicherungsträger. Die [Bausteine](ergebnisse/bausteine.csv) und [Methode](Methode.md) legen die einzelnen Konten offen. Der ifo-Vergleich aus [Steuerlauf 6](../../steuer/versicherung/README.md) endet vor den ergänzten Programmposten und der Gegenfinanzierung.

### Versicherungskosten und Rücklagen

Beim BSW und bei der Linken wechseln im Modell 4,72 Mio. Erwachsene aus einer privaten Versicherung in die gesetzliche Kranken- und Pflegeversicherung. Wir berücksichtigen 27,0 Mrd. € laufenden Leistungs- und Verwaltungsaufwand und trennen wegfallende Privatprämien und Beiträge an Versorgungswerke vom öffentlichen Saldo. Beim BSW entfallen nach voller Umlage 10,7 Mrd. € Budgetgewinn auf Familien. Die Gegenbuchungen sind −15,2 Mrd. € bei den bisherigen Trägern, −1,3 Mrd. € bei Betrieben und +5,8 Mrd. € bei weiteren Empfängern. Der Umbau der Versicherung ist für das Vorzeichen entscheidend.

Bei 30 % niedrigeren bzw. höheren Wechselkosten liegt das Mittel beim BSW zwischen +53 und +383 €, bei der Linken zwischen −395 und −65 €. Die [Gegenproben](ergebnisse/proben.csv) ändern jeweils eine Annahme. Ihre Spannen sind keine statistischen Vertrauensintervalle.

In der Hauptrechnung zählt der zusätzliche Zufluss an die gesetzliche Rente zum konsolidierten öffentlichen Budget. Wir binden ihn alternativ **vollständig als Rücklage**. Die letzten drei Spalten zeigen den verbleibenden Gewinneranteil in Prozent. Wo keine zusätzlichen Beiträge entstehen, gilt die Hauptrechnung.

| Partei | Zusatzbeiträge Mrd. € | Lücke Mrd. € | Danach € | Netto + | Schutz + | Steuer + |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 0,0 | 145,1 | −135 | 16,4 | 49,2 | 67,8 |
| BSW | 43,6 | 228,0 | −669 | 54,3 | 75,0 | 82,1 |
| CDU/CSU | 0,0 | 96,8 | −407 | 23,7 | 47,3 | 69,8 |
| FDP | 0,0 | 175,6 | −601 | 28,1 | 56,4 | 81,7 |
| Grüne | 31,2 | 54,1 | −1.375 | 24,9 | 44,2 | 54,9 |
| Die Linke | 50,5 | 78,6 | −1.259 | 79,7 | 80,3 | 80,4 |
| SPD | 31,2 | 53,1 | −1.239 | 10,6 | 38,9 | 59,4 |

Beim BSW ist der mittlere Gewinn schon bei einer Rücklage von rund 10,7 der 43,6 Mrd. € aufgezehrt, also bei 24,6 %. Bei Grünen und SPD fällt mit voller Rücklage die Gewinnermehrheit unter der Netto- und der Schutzumlage weg. Die Höhe der späteren Ansprüche wird damit nicht geschätzt.

### Wie viel ändern die Gewichte?

Für die Hauptrechnung sind die Gewichte des sechsten Steuerlaufs maßgeblich. Eine zweite Rechnung trifft unter der neuen Beitragsrechnung wieder alle [52 Zielwerte](ergebnisse/gewichte.csv). Im ersten Jahr verschiebt sich der Gesamtmittelwert um höchstens 0,61 €, die Gewinnerquote um höchstens 0,046 Prozentpunkte. Bei den Zehnteln beträgt der größte Unterschied im Mittel 77 € und bei den sechs Familientypen 114 €. Kein Zehntelmittel wechselt das Vorzeichen. Bei den Alleinerziehenden mit mindestens drei Kindern unter der SPD und Nettoumlage werden aus +7 € rund −1 €. Kleine Gruppen und sehr hohe Beträge bleiben besonders von den synthetischen Verknüpfungen abhängig.

### Welche Aussagen halten weiteren Gegenproben stand?

Wir ändern sieben offene Annahmen einzeln und in allen passenden Kombinationen. Die 40 Fälle stehen in einer [eigenen Tabelle](ergebnisse/annahmen.csv) und gehören zum Prüflauf. Die [Methode](Methode.md) beschreibt jede Änderung und nennt die Quellen.

* `kst` · größere Basis der Körperschaftsteuer
* `beitrag` · keine Senkung der Sozialbeiträge auf 40 %
* `rente` · Zuschlag für alle 26,2 Mio. statt nur für 19,1 Mio. Altersrenten
* `stellen` · neue Stellen ohne zusätzliches Einkommen, mit `stellen_voll` auch ohne Rückflüsse an den Staat
* `tarif` · anderer Einkommensteuertarif der Linken
* `ziel_kapital` · Grüne ohne Tarifbesteuerung von Kapital
* `ziel_tarif` · SPD mit bisherigem Einkommensteuertarif

**Einzelne Änderungen, danach ausgewählte Kombinationen**

<!-- annahmen -->
| Änderung | Partei | Jahr | Lücke Mrd. € | Danach € | Netto + | Schutz + | Steuer + |
|---|---|---|---:|---:|---:|---:|---:|
| `kst` | CDU/CSU | 2026 | 97,8 | −428 | 22,7 | 46,8 | 69,3 |
| `kst` | FDP | 2026 | 184,2 | −776 | 22,8 | 51,7 | 78,3 |
| `kst` | Die Linke | 2026 | 11,3 | **+113** | 84,3 | 84,3 | 84,2 |
| `beitrag` | CDU/CSU | 2026 | 67,6 | −92 | 32,5 | **59,2** | 78,4 |
| `beitrag` | FDP | 2026 | 146,1 | −287 | 33,7 | 61,5 | 87,0 |
| `rente` | BSW | 2026 | 192,6 | +218 | 74,7 | 81,0 | 84,2 |
| `rente` | Die Linke | 2026 | 34,0 | −230 | 83,3 | 83,2 | 83,3 |
| `stellen` | CDU/CSU | 2026 | 96,8 | −410 | 23,6 | 47,2 | 69,8 |
| `stellen` | Die Linke | 2026 | 28,1 | −277 | 83,4 | 83,3 | 83,4 |
| `stellen_voll` | Die Linke | 2026 | 29,6 | −309 | 83,3 | 83,2 | 83,4 |
| `tarif` | Die Linke | 2026 | 10,7 | −230 | 83,3 | 83,3 | 83,3 |
| `ziel_kapital` | Grüne | 2026 | 32,0 | −739 | 50,2 | 56,8 | 64,7 |
| `ziel_tarif` | SPD | 2026 | 11,8 | −603 | **25,2** | **43,0** | 56,5 |
| `kst+beitrag` | CDU/CSU | 2026 | 68,7 | −114 | 31,7 | **58,3** | 76,4 |
| `kst+beitrag+stellen_voll` | CDU/CSU | 2026 | 68,8 | −118 | 31,4 | **58,0** | 75,7 |
| `kst+beitrag` | FDP | 2026 | 154,7 | −461 | 28,1 | 55,8 | 82,5 |
| `kst+rente` | Die Linke | 2026 | 17,1 | **+113** | 84,1 | 84,0 | 84,0 |
| `kst+stellen_voll` | Die Linke | 2026 | 12,8 | **+34** | 84,1 | 84,0 | 84,1 |
| `kst+tarif` | Die Linke | 2026 | −6,2 | −13 | 83,9 | 83,9 | 83,9 |
| `kst+tarif+rente+stellen_voll` | Die Linke | 2026 | 1,2 | **+34** | 83,8 | 83,8 | 83,8 |
| `beitrag` | CDU/CSU | 2029 | 72,9 | −193 | 28,9 | **51,2** | 65,6 |
| `kst+beitrag` | CDU/CSU | 2029 | 75,4 | −244 | 27,1 | 45,1 | 54,1 |
| `kst+beitrag+stellen` | CDU/CSU | 2029 | 75,4 | −256 | 26,4 | 43,9 | **46,6** |
| `kst+beitrag` | FDP | 2029 | 146,0 | −287 | 33,7 | 61,5 | 87,0 |
| `kst` | Die Linke | 2029 | 9,9 | **+273** | 85,0 | 84,9 | 84,9 |
| `kst+stellen_voll` | Die Linke | 2029 | 16,1 | −42 | 83,9 | 83,8 | 83,9 |
| `kst+tarif+rente+stellen_voll` | Die Linke | 2029 | 4,6 | −42 | 83,6 | 83,5 | 83,6 |
| `ziel_kapital` | Grüne | 2029 | 35,9 | −858 | **41,5** | 52,8 | 61,6 |
| `ziel_tarif` | SPD | 2029 | 19,8 | −762 | 9,1 | **33,3** | **45,4** |
<!-- annahmen -->

Fett steht, wo sich gegenüber der Hauptrechnung desselben Jahres das Vorzeichen des Mittels oder die Mehrheit dreht. Eine negative Lücke ist ein Überschuss. Er bleibt beim Staat, das Mittel der Familien ist dann nicht mit den übrigen Fällen vergleichbar.

* **Es hält.** Bei BSW und Linken gewinnt in jeder gerechneten Kombination und unter allen drei Umlagen eine Mehrheit. Bei der Linken liegt die Quote immer zwischen 82 und 85 %. Mit der Nettoumlage verliert bei Union und FDP immer eine Mehrheit.
* **Es hält nicht.** Das Mittel der Linken reicht 2026 von −309 bis +113 € und 2029 von −454 bis +273 €. Sein Vorzeichen ist offen. Bei der Union gewinnt mit Freibetrag 2026 eine Mehrheit, sobald die Beiträge nicht sinken. Das gilt auch zusammen mit der höheren Körperschaftsteuerbasis. 2029 geht diese Mehrheit in den Kombinationen wieder verloren, in zwei Fällen auch die beim Steuerzuschlag.
* **Bei Grünen und SPD hängen Mehrheiten an Zielen.** Bleibt bei der SPD der bisherige Tarif, verliert 2026 unter zwei der drei Umlagen eine Mehrheit, 2029 unter allen drei. Mit der Nettoumlage verliert 2029 schon in der Hauptrechnung eine Mehrheit. Bei den Grünen bleibt ohne die Tarifbesteuerung von Kapital 2026 eine knappe Mehrheit, 2029 geht sie mit der Nettoumlage verloren.
* **Mehrere Änderungen können die Lücke der Linken schließen.** Höhere Körperschaftsteuerbasis und anderer Tarif ergeben zusammen 2026 einen Überschuss von 6,2 Mrd. €. Kommen alle Renten und die neuen Stellen ohne Rückflüsse hinzu, bleibt eine Lücke von 1,2 Mrd. €.

Für die AfD greift keine dieser Änderungen. Das belegt keine größere Sicherheit ihrer Ergebnisse.

### Was in der Rechnung fehlt oder gesetzt ist

* **Ziele gelten zum Teil als umgesetzt.** Im [Register](../../../programmauftrag/r0/konsens/register.csv) steht die Marke von 40 % bei den Sozialbeiträgen als Ziel. Die Union will die Beiträge nach unserer Lesart in Richtung dieser Marke bewegen, die FDP einen weiteren Anstieg darüber verhindern. Die Rechnung senkt die Beiträge bei beiden auf 40 %. Auch der Tarif der SPD und die Kapitalbesteuerung der Grünen beruhen auf Zielen. Seit dem 28. Dezember 2026 gilt dafür eine [einheitliche Regel](../Zielregel.md). [Lauf 7](../lauf7/README.md) setzt sie um, dieser Lauf bleibt unverändert.
* **Große Einnahmen fehlen.** Die einmalige Vermögensabgabe der Linken mit Zahlung über 20 Jahre steht im Register (`linke-11.1`, `linke-11.2`), geht aber in keine Rechnung ein. Auch ihre Änderungen bei Erbschaft- und Gewerbesteuer sind nicht angesetzt. Die Partei schätzt sie auf 17 und 18 Mrd. €. Diese Angaben haben wir nicht geprüft. Die Lücke der Linken ist insoweit zu hoch.
* **Offene Posten.** Von 86 geprüften [Ausgabenposten](../../ausgaben/ergebnisse/register.csv) sind 32 offen, von 50 [Deckungsposten](../../deckung/ergebnisse/register.csv) 20. Unterschiede zwischen den Lücken der Parteien hängen auch davon ab, was wir beziffern konnten.
* **Neue Stellen zählen als neues Einkommen.** Bei der Linken setzen wir 2029 für zusätzliche Pflege- und Lehrkräfte 15,5 Mrd. € Aufwand an. Davon gehen 9,3 Mrd. € als Nettolohn an Familien. Kommen diese Kräfte aus gleich bezahlten Stellen, die danach unbesetzt bleiben, fällt das Mittel 2029 von −138 auf −327 €. Dabei bleiben die angesetzten Rückflüsse an Abgaben bestehen. Ohne sie sind es −454 €. Die Gewinnerquote liegt in beiden Fällen bei rund 83 %. Die Werte stehen als `stellen` und `stellen_voll` in den [offenen Annahmen](ergebnisse/annahmen.csv).
* **Nur Altersrenten steigen.** Erwerbsminderungs- und Hinterbliebenenrenten sind bei BSW und Linken in der Hauptrechnung nicht erhöht. Das BSW fordert den Zuschlag für alle Renten. Die Probe `rente` ergänzt sie. Die Lücke steigt dadurch 2026 beim BSW um 8,2 und bei der Linken um 5,9 Mrd. €.

## Was ändert sich bei Krediten oder einer Pauschale?

Der **Mix** deckt die halbe Lücke aus dem Netto, den Rest auf Kredit. Die **Pauschale** ist eine Belastungsprobe mit demselben Soll je erwachsener Person und einer Begrenzung auf das verfügbare Geld. 2026 verbleiben dadurch je nach Programm bis zu 119,4 Mio. € auf Kredit. Beim **Kredit** entfällt die aktuelle Umlage vollständig. Die Spalten + / − zeigen Gewinner und Verlierer in Prozent. Die Durchschnittsbeträge beziehen sich wieder auf 2026.

| Partei | Mix € | Mix + / − | Pauschale € je Erw. | Danach € | Pauschale + / − | Kredit + / − |
|---|---:|---:|---:|---:|---:|---:|
| AfD | +1.342 | 61,3 / 38,7 | 2.088 | −134 | 20,6 / 79,4 | 99,7 / 0,3 |
| BSW | +2.096 | 86,8 / 13,2 | 2.653 | +221 | 55,8 / 44,2 | 95,0 / 5,0 |
| CDU/CSU | +579 | 60,6 / 39,4 | 1.393 | −406 | 28,4 / 71,6 | 97,9 / 2,1 |
| FDP | +1.187 | 61,3 / 38,7 | 2.527 | −599 | 30,0 / 70,0 | 99,2 / 0,8 |
| Grüne | −506 | 73,3 / 26,7 | 329 | −739 | 43,2 / 56,8 | 79,4 / 20,6 |
| Die Linke | +56 | 84,2 / 15,8 | 404 | −230 | 83,2 / 16,8 | 85,0 / 15,0 |
| SPD | −381 | 65,4 / 34,6 | 315 | −603 | 55,0 / 45,0 | 91,1 / 8,9 |

### Wer liegt über vier Jahre im Plus?

Gewinneranteil in Prozent nach der **Summe je Familie** für 2026 bis 2029. Die einzelnen Jahresquoten werden nicht gemittelt.

| Partei | Netto | Schutz | Steuer | Mix | Pauschale | Kredit |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 16,2 | 49,1 | 67,7 | 60,6 | 20,6 | 99,7 |
| BSW | 64,2 | 79,5 | 84,4 | 86,5 | 54,8 | 95,0 |
| CDU/CSU | 21,1 | 45,2 | 67,6 | 60,1 | 27,5 | 97,9 |
| FDP | 29,3 | 57,2 | 82,6 | 61,4 | 30,6 | 99,2 |
| Grüne | 59,6 | 62,6 | 67,7 | 72,4 | 39,6 | 79,1 |
| Die Linke | 83,6 | 83,5 | 83,6 | 84,4 | 83,1 | 85,3 |
| SPD | 45,7 | 63,4 | 77,0 | 62,1 | 49,1 | 91,3 |

Die SPD erreicht unter der allgemeinen Nettoumlage 2026 eine Gewinnerquote von 55,6 %. Über die ganzen vier Jahre sinkt sie auf 45,7 %. Beim BSW, bei den Grünen und bei der Linken bleibt die Mehrheit über die vier Jahre bei allen drei Vollfinanzierungen im Plus.

### Was bleibt Ende 2029 offen?

Die erste Spalte zeigt das Einzeljahr 2029, die folgenden drei die nicht abgezinste Summe der vier jährlichen Budgetänderungen je Kernfamilie in Euro. Die beiden letzten Spalten messen die **zusätzliche Schuld in Mrd. €** am Ende des Zeitraums. Wir rechnen mit 1 % Realzins auf den Vorjahresstand. Spätere Tilgung und die Lasten dafür sind offen.

| Partei | 2029 voll € | Vier Jahre voll € | Vier Jahre Mix € | Vier Jahre Kredit € | Schuld Mix | Schuld Kredit |
|---|---:|---:|---:|---:|---:|---:|
| AfD | −166 | −603 | +5.294 | +11.280 | 294,0 | 592,3 |
| BSW | +17 | +440 | +8.062 | +15.797 | 379,9 | 765,4 |
| CDU/CSU | −508 | −1.863 | +2.173 | +6.270 | 201,2 | 405,3 |
| FDP | −495 | −2.246 | +4.771 | +11.895 | 349,9 | 705,1 |
| Grüne | −858 | −3.225 | −2.214 | −1.188 | 50,4 | 101,5 |
| Die Linke | −138 | −810 | +397 | +1.623 | 60,2 | 121,3 |
| SPD | −762 | −2.857 | −1.735 | −597 | 55,9 | 112,5 |

Der Kreditweg beim BSW lässt den Familien im Vierjahreszeitraum im Schnitt 15.797 € mehr und hinterlässt 765,4 Mrd. € zusätzliche Schulden. Die drei vollständigen Umlagen ergeben über vier Jahre jeweils insgesamt +440 € je Familie und schließen die erfasste Lücke jährlich. [Alle Vierjahressummen](ergebnisse/vierjahre.csv)

**Grenzen.** Die Beträge sind Szenarienwerte ohne statistische Fehlergrenzen. Restlücken und Mittelwerte eignen sich nicht für eine Rangfolge der Parteien. Das Ergebnis gilt für die sieben Hauptvarianten des sechsten Steuerlaufs und die erfassten übrigen Programmteile. Es ist eine statische Budgetrechnung mit fester Bevölkerung. Verhaltensänderungen, die spätere Verteilung von Unternehmensgewinnen und -lasten, die Finanzierung von Altansprüchen sowie der volle Nutzen öffentlicher Leistungen fehlen. Auch eine gesellschaftliche Rangfolge lässt sich daraus nicht ableiten.

## Reproduktion

Im Projektstamm mit Python 3.9.6 wie bei der [eingefrorenen Fassung](../Reproduktion.md) aufrufen.

```sh
python3 -B -m forschung.simulation.gesamt.lauf6.pruefen
python3 -B -m unittest forschung.test_gesamt_lauf6
python3 -B -m forschung.simulation.gesamt.lauf6.ansicht
```

Der erste Aufruf rechnet alle Fälle neu und vergleicht acht Tabellen byteweise. Mit `--teil haupt` und `--teil annahmen` lassen sich die sieben bisherigen Tabellen und die Gegenproben zu offenen Annahmen getrennt und gleichzeitig prüfen. Nur mit `--schreiben` werden die Referenztabellen ersetzt. Der dritte Aufruf erzeugt die lokale Ansicht mit den Tabellen und Erläuterungen unter `output/forschung/simulation/gesamt/lauf6/index.html`. Die Ansicht lädt keine externen Daten.
