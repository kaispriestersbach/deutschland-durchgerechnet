# Wie viel der Entlastung erreicht die Vermögendsten?

**#81 · Arbeitsstand 23. Dezember 2026 · Keine Hochrechnung für Deutschland**

Wer nach Einkommen sortiert, erhält eine andere Antwort als bei einer Sortierung nach Vermögen. Im mittleren Modell gehören von 100 Haushalten im obersten Vermögenszehntel nur 38 auch zum obersten Einkommenszehntel. Wie groß diese Überschneidung wirklich ist, lässt sich aus den veröffentlichten Gruppenmitteln allein nicht bestimmen.

Wir haben drei getrennte Rechnungen aufgebaut. Die Bundesbank liefert Anhaltspunkte für die gemeinsame Verteilung von Bruttoeinkommen und Vermögen. Die Steuerstatistik erlaubt einen Tarifvergleich für Steuerfälle. Die Einkommens- und Verbrauchsstichprobe zeigt, wie sich Preisänderungen bei unterschiedlichen Warenkörben auswirken könnten. **Die drei Ergebnisse dürfen weder addiert noch mit den [zwölf Fällen aus R2](../README.md) hochgerechnet werden.** Haushalt, steuerliche Einheit und Person sind unterschiedliche Bezugsgrößen.

## Wer gewinnt im Modell der direkten Steuern?

Jede Zeile enthält einen anderen **unvollständigen Ausschnitt** des jeweiligen Programms. Die ersten drei Spalten zeigen die mittlere jährliche Veränderung in Euro nach Bruttoeinkommen. Die letzten beiden zeigen den Anteil des vermögendsten Zehntels an allen positiven bzw. allen negativen Beträgen. Ein Strich bedeutet, dass es in dieser Rechnung keinen entsprechenden Betrag zu verteilen gibt.

| Programm | Untere 20 % | Mitte 40–60 % | Obere 10 % | Anteil der Vermögendsten an Gewinnen | Anteil an Lasten |
|---|---:|---:|---:|---:|---:|
| AfD | +288 € | +1.014 € | +5.705 € | 27,9 % | – |
| BSW | ≈ 0 € | −36 € | −740 € | – | 75,8 % |
| FDP | +110 € | +670 € | +6.656 € | 23,5 % | – |
| Grüne | +30 € | +88 € | +120 € | 12,7 % | – |
| Linke | +387 € | +1.230 € | −17.471 € | 3,4 % | 68,5 % |
| SPD | 0 € | −36 € | −490 € | – | 70,5 % |
| Union | 0 € | +8 € | +3.917 € | 37,1 % | – |

[Alle sechs Gruppen nach beiden Merkmalen](ergebnisse/gruppen.csv) · [Spitzenanteile und Gegenproben](ergebnisse/direkt.csv) · [Regeln und offene Tariffragen](../regeln.csv)

Diese Modellhaushalte haben jeweils eine erwerbstätige Person, keine Kinder, keine Renten und einen angenommenen Kapitalertrag. Es gelten die [R2-Regeln](../Methode.md) für Einkommen, Kapital, Solidaritätszuschlag und laufende Vermögensteuer. Die Beträge verwenden die Verteilung von 2021 mit den Modelltarifen für 2026. **Sie beschreiben weder die tatsächliche Bevölkerung 2026 noch das verfügbare Einkommen nach allen Reformen.** Transfers, Preisänderungen, Erbfälle, Ausweichreaktionen und eine spätere Finanzierung fehlen hier.

- Bei der **Union** wirkt hier vor allem der Wegfall des Solidaritätszuschlags. Die oberen zehn Prozent nach Einkommen erhalten 79,1 % der Entlastung, die oberen zehn Prozent nach Vermögen 37,1 %. Bei durchgehend verheirateten Alleinverdienern steigt der zweite Wert auf 48,9 %.
- Bei **BSW und SPD** fehlt ein durchgerechneter allgemeiner Entlastungstarif. Die progressive Besteuerung des Kapitaleinkommens wirkt in beiden Ausschnitten, beim BSW zusätzlich die Vermögensteuer. Dass in diesen Zeilen keine Gewinne vorkommen, sagt wenig über die Gesamtprogramme aus.
- Bei der **Linken** gewinnen im vermögendsten Zehntel noch 31,1 % der Modellhaushalte, obwohl die Gruppe im Mittel 13.184 € verliert. Der Mittelwert allein verdeckt diesen Unterschied.

## Was wissen wir über das oberste Prozent?

Die [Bundesbank-Befragung PHF 2021, S. 29](https://publikationen.bundesbank.de/caas/v1/media/908138/data/e2e165ebfd607a852c0d780284d610a8#page=5) weist für die oberen zehn Prozent rund 56 % des Nettovermögens aus. Kein befragter Haushalt erreichte 100 Mio. €. Wir variieren deshalb die Aufteilung innerhalb der Spitze. Die drei Szenarien treffen dieselben zwölf angepassten Mittelwerte für Einkommen nach Vermögensgruppe und Vermögen nach Einkommensgruppe.

| Angenommene Konzentration | Vermögensanteil obere 10 % | Obere 1 % | Obere 0,1 % | Anteil der oberen 0,1 % an allen Lasten im BSW-Ausschnitt |
|---|---:|---:|---:|---:|
| Flach | 55,73 % | 11,61 % | 1,67 % | 0,89 % |
| Mittel | 55,73 % | 16,34 % | 4,99 % | 18,69 % |
| Konzentriert | 55,73 % | 24,77 % | 16,25 % | 76,58 % |

[Verteilung vor Reform](ergebnisse/spitze.csv) · [Belastungen nach Reform](ergebnisse/direkt.csv). Diese drei Konstruktionen sind weder Konfidenzintervalle noch obere und untere Grenzen. Bei der flachen Verteilung erreicht niemand die modellierte BSW-Schwelle von 25 Mio. €. Die Last entsteht dort ausschließlich aus der Kapitalbesteuerung.

**Zwei externe Prüfungen zeigen die Lücke.**

1. Das [DIW, Tabelle 2](https://www.diw.de/de/diw_01.c.793802.de/publikationen/wochenWochen-berichte/2020_29_1/millionaerinnen_unter_dem_mikroskop__datenluecke_bei_sehr_ho___geschlossen______konzentration_hoeher_als_bisher_ausgewiesen.html) weist für **Personen** im regulären SOEP 58,9 / 21,6 / 7,3 % für die oberen 10 / 1 / 0,1 % aus. Mit der Zusatzstichprobe SOEP-P sind es 64,1 / 29,0 / 12,8 %, mit zusätzlicher Reichenliste 67,3 / 35,3 / 20,4 %. Die Einbeziehung sehr hoher Vermögen verändert die Verteilung erheblich. Personenanteile taugen nicht direkt als Gewichte für Haushalte.
2. **Nachträgliche Prüfung außerhalb des Informationsstands vom 22.02.2025.** Die [Bundesbank vom April 2025](https://publikationen.bundesbank.de/publikationen-de/berichte-studien/monatsberichte/monatsbericht-april-2025-954594?article=vermoegen-und-finanzen-privater-haushalte-in-deutschland-ergebnisse-der-vermoegensbefragung-2023--954598) nennt für das dritte Quartal 2021 in der verteilungsbasierten Vermögensbilanz 60,4 % für das oberste Haushaltszehntel. In zwei [gesonderten Rechenproben](ergebnisse/nachprobe_spitze.csv) erhöhen wir nur die Spitze, bis dieser Wert erreicht ist. Einmal erhält das gesamte oberste Tausendstel den Zuschlag, einmal nur das oberste Hunderttausendstel. Die Anteile der oberen 10, 1 und 0,1 % sind jetzt sogar **in beiden Proben identisch**. Trotzdem tragen die oberen 0,1 % im BSW-Ausschnitt [71,4 bzw. 90,2 % der Last](ergebnisse/nachprobe.csv). In der zweiten Probe überschreiten einzelne Bestände die Milliardenschwelle. Die Zuschläge sind bewusst extreme Annahmen. Die Differenz zur Vermögensbilanz kann auch andere Ursachen haben.

## Welche Ergebnisse halten Gegenproben stand?

**Einkommensteuer.** Für 40.505.166 Steuerfälle mit positivem zu versteuerndem Einkommen von 2018 vergleichen wir den damaligen Tarif mit den [veröffentlichten Steuerbeträgen](https://www.destatis.de/DE/Themen/Staat/Steuern/Lohnsteuer-Einkommensteuer/Publikationen/Downloads-Lohn-und-Einkommenssteuern/lohn-einkommensteuer-2140710187004.pdf?__blob=publicationFile#page=23). Beim Grundtarif liegen wir 4,83 % darüber, beim Splittingtarif 2,59 % darunter. Zusammen wären es nur rund +0,45 %. Die [getrennten Fehler](ergebnisse/ruecktest.csv) bleiben auch bei Verteilung der Fälle auf die Klassenränder bestehen.

Im [reinen Tarifvergleich](ergebnisse/tarif.csv) mit preisangepassten Klassenmitteln erhalten die obersten 10 % nach zu versteuerndem Einkommen bei der AfD 22,9 %, bei der FDP 42,6 % und bei der Linken 17,6 % der positiven Beträge. Bei der Linken fallen zugleich alle negativen Beträge in diese Gruppe. Bei der FDP sinkt der Anteil auf 22,4 %, wenn nur der Freibetrag verschoben und die Progressionszone unverändert gelassen wird. Diese Auslegungsfrage verändert das Ergebnis stärker als der Wechsel von Klassenmitteln zu Klassenrändern (42,6 auf 44,2 %). Nur diese drei R2-Ausschnitte ändern unmittelbar die hier verwendete Tariffunktion.

**Preise.** Im [EVS-Warenkorb](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Publikationen/Downloads-Konsumausgaben/evs-aufwendung-privater-haushalte-2152605189004.pdf?__blob=publicationFile#page=31) sparen Haushalte unter 900 € Monatsnetto im SPD-Beispiel bei vollständiger Abdeckung und Weitergabe 2,71 € pro Monat, ab 5.000 € sind es 8,95 €. Gemessen am Konsum ist die Entlastung unten größer (0,30 gegenüber 0,19 %). Ohne Weitergabe fällt sie ganz weg. [Preisproben für alle sieben Programme](ergebnisse/preise.csv)

## Was vor einer Hochrechnung noch fehlt

1. **Gemeinsame Haushalte.** SOEP und PHF mit dokumentierten Gewichten, Veranlagung, Familienstruktur, Einkunftsarten und Schulden auswerten. Gegen die bisher zurückgehaltenen Mediane prüfen. Besonders groß ist die Lücke im 80.–90. Brutto-Perzentil mit 239.448 € modelliertem statt 306.500 € veröffentlichtem Medianvermögen. Eine unbekannte Beziehung zwischen zwei Merkmalen darf nicht durch unabhängige Ziehung als gesichert gelten.
2. **Sehr große Vermögen und Übertragungen.** Eigentum, Betriebsanteile, Übertragungsfrequenz, frühere Schenkungen und Steuerbefreiungen gemeinsam belegen. [Destatis für 2023](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/07/PD24_273_736.html) meldet 121,5 Mrd. € steuerlich berücksichtigtes Vermögen und 11,8 Mrd. € festgesetzte Steuer. Allein bei Betriebsvermögen über 26 Mio. € entfielen 17,1 Mrd. € auf solche Übertragungen. Die [Testfälle](../ergebnisse/erbe.csv) liefern dafür keine Häufigkeiten.
3. **Transferbezug.** Die [BA, Tabelle IV.D.4](https://statistik.arbeitsagentur.de/Statistikdaten/Detail/202312/ama/heft-arbeitsmarkt/arbeitsmarkt-d-0-202312-pdf.pdf?__blob=publicationFile&v=2#page=106) zählt im Jahresdurchschnitt 2023 rund 2,91 Mio. Bedarfsgemeinschaften, darunter 1,60 Mio. Single- und 557.357 Alleinerziehenden-Bedarfsgemeinschaften. Für fehlende Anträge und Anspruchsdauern brauchen wir zusätzlich eine Prüfung mit PASS. Ein fehlender Antrag ist in der Leistungsstatistik nicht als solcher erkennbar.
4. **Freigabe.** Erst nach unabhängiger Tarifprüfung, gemeinsamer Gewichtung, Prüfung der Spitzenabdeckung und Unsicherheit sowie Gegenfinanzierung kommen Aussagen über Bevölkerungsanteile infrage. Die Zahlen oben dienen zur Auswahl der nächsten Prüfungen.

[Methoden, Fundstellen und Reproduktion](Methode.md)
