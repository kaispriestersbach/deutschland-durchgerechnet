# Lebensmittelsteuer von sieben auf fünf Prozent

**Entwurf für die Prüfung · 23.12.2026 · Szenario.** Um wie viele Euro sinken die monatlichen Ausgaben eines Privathaushalts für denselben Warenkorb, wenn der Satz auf die erfassten Lebensmittel sinkt? Wer trägt den Steuerausfall? Die erste Antwort gilt bei festen Mengen und vor Finanzierung. Die zweite braucht eine gesonderte Annahme.

## Was aus der Forderung folgt

[SPD-Programm, PDF-Seite 24](https://www.spd.de/fileadmin/Dokumente/Beschluesse/Programm/2025_SPD_Regierungsprogramm.pdf#page=24) · [R0 und R2, spd-29.4, Textteil spd-024-013](../programmauftrag/r2/ergebnisse/quellen.csv) · [Fassungsnachweis](../programmauftrag/r0/p1/fassungen.csv)

Der Programmsatz liefert den Wechsel von 7 auf 5 Prozent. Die daneben formulierte Erwartung der Preisweitergabe ist empirisch zu prüfen. Für den Wahlvergleich bis 22.02.2025 fehlen noch die rechtzeitige Verfügbarkeit der konkreten Passage und der geprüfte historische Rechtsstand. Die Modellrechnung verwendet einen einzelnen Monat ohne unterstelltes Einführungsdatum.

Der Ausgangskorb enthält nur Käufe, die vor der Reform unter den ermäßigten Satz fallen und von der Reform erfasst wären. [§ 12 UStG](https://www.gesetze-im-internet.de/ustg_1980/__12.html) und [Anlage 2](https://www.gesetze-im-internet.de/ustg_1980/anlage_2.html) sind Einstiege für den Rechtsabgleich. Für jeden Warencode Ausgangssatz, Zugehörigkeit, Ausnahme, Fundstelle und Gültigkeit getrennt festhalten. Tabak, Gastronomie und unklare Mischpositionen nicht pauschal in den Teilkorb aufnehmen. Ungeklärte Beträge separat in einer engen und weiten Variante führen. Fehlt eine belastbare Abgrenzung, bleibt die reale Rechnung gesperrt.

Der [erste Abgleich von 191 Berichtszeilen](evs2023/README.md) trennt den möglichen Ausgangssatz vom Reformumfang. Die [Rechenproben](evs2023/szenarien.csv) verwenden zwei alternative, jeweils fiktiv vollständig begünstigte Ausgabenposten. Der reale Inlandsbetrag fehlt weiterhin.

## Was sich heute rechnen lässt

Der alte Bruttopreis mal 105/107 ergibt den Zielpreis bei unverändertem Nettoerlös. Die Weitergabe gibt an, welcher Anteil der Differenz beim Haushalt ankommt. Für den neuen Steuerbetrag den tatsächlichen Endpreis mit 5/105 multiplizieren. Die [Rechnung](studie.py) übernimmt die Cent-Rundung aus R2 je Monatskorb. Der Rest des Warenkorbs bleibt gleich. Die Kassenwirkung umfasst nur diese Endverkäufe.

| Weitergabe für 107 € | Haushalt spart | Zusätzlicher Nettoerlös | Staat verliert |
|---|---:|---:|---:|
| 0 % | 0,00 € | 1,90 € | 1,90 € |
| 50 % | 1,00 € | 0,95 € | 1,95 € |
| 100 % | 2,00 € | 0,00 € | 2,00 € |

Die drei Werte sind Szenarien ohne Wahrscheinlichkeiten. Bei unveränderten Endpreisen steigt der Nettoerlös des Handels. Über Gewinn, Löhne oder Einkaufspreise lässt sich daraus keine Aussage ableiten.

**Gegenfinanzierung.** Im [künstlichen Beispiel](kunstfaelle.csv) stehen A, B und C für zwei, einen und einen Haushalt. Bei voller Weitergabe sparen sie jeweils 2, 4 und 8 € pro Haushalt. Das ergibt 16 € Steuerausfall. Eine selbst gewählte Umlage von 4 € je Haushalt macht aus dem Plus bei A ein Minus von 2 €. Die letzten beiden CSV-Spalten enthalten Summen je Fallgruppe. Bei unteilbaren Cent verwendet die Rechnung die größten Reste. Die Umlage ist ein Belastungstest ohne Zuschreibung an die Partei. Der offene Ausfall steht immer daneben.

## Was die Untersuchung noch entscheiden muss

Die [erste Sichtung samt Suchprotokoll](evs2023/Preisstudien.md) vergleicht sieben Studiengruppen zu vier Eingriffen. Die Ergebnisse variieren nach Händler und Zeithorizont. Kein Schätzwert geht in die Rechnung ein.

[Fuest, Neumeier und Stöhlker, ifo Working Paper 341, S. 2](https://www.ifo.de/DocDL/wp-2020-341-fuest-neumeier-stoehlker-temporary-vat-rate-cuts.pdf#page=4) verglichen bei einer befristeten Steuersenkung Supermarktpreise in Deutschland und Österreich. Die dort ermittelte durchschnittliche Weitergabe lässt sich wegen Laufzeit, Sortiment und Marktumfeld nicht ungeprüft auf diese Regel übertragen. Zwei getrennte Sichtungen sollen die veröffentlichte Fassung, alternative Kontrollen, Antizipation, Rücknahme, Produktgruppen, Gegenbefunde und statistische Unsicherheit abgleichen. Ohne geeigneten Vergleich bleibt die beobachtete Preisreaktion offen.

Für jeden [Haushaltstyp und jedes ursprüngliche Einkommensdezil](Bevoelkerung.md) gewichtete Ersparnis in Euro und Anteil am vorherigen Konsumbudget getrennt ausweisen. Fehlende oder nicht positive Nenner ausweisen. Bei gleicher Stichprobe die Differenz je Haushalt bilden und das Stichprobendesign berücksichtigen. Ausfälle, alternative Warenabgrenzung, Preisweitergabe und Finanzierungsweg einzeln variieren. Ändert sich die Richtung, beide Ergebnisse nebeneinander zeigen. Weder ein Szenariobereich noch die drei Fallgewichte begründen ein Konfidenzintervall.
