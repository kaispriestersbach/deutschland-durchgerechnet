# R1 · Wer trägt die Kosten einer Reform?

**Gemeinsames Referenzmodell für [#80](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/80) · 22. Dezember 2026**
[Rechenweg und Grenzen](Methode.md) · [Eingaben](eingaben.json) · [Alle 18 P1-Fragen](annahmen.csv) · [40 Läufe](ergebnisse/varianten.csv) · [Prüfungen](../../test_r1.py)

In der Beispielrechnung steigt das verfügbare Einkommen des Haushalts mit kleiner Rente um **1.980 €** im ersten Jahr. Die Summe der vier einzeln berechneten Eingriffe ergibt nur **1.184,40 €**. Der höhere Freibetrag kommt diesem Haushalt erst zugute, wenn die Rente steigt. Diese Wechselwirkung verändert im selben Jahr auch den Finanzbedarf des Staates.

Wir rechnen jeden Monat von Januar 2026 bis Dezember 2029 mit sieben künstlichen Haushalten, zwei Betrieben, Bund, Ländern, Kommunen, Sozialkassen und EU. Ausland und Kapitalmarkt sind Gegenkonten. Alle hier gezeigten Beträge gelten für diese Fälle. Aus ihnen lässt sich keine Wirkung für Deutschland oder eine Partei ableiten.

## Was wird verglichen?

Die Referenz nutzt den Informationsschluss 22.02.2025, das Preisniveau 2025 und den [Jahrespfad aus #79](../r0/p1/Rahmen.md). Die vier Eingriffe stammen aus unterschiedlichen Prüfaufgaben. **Das kombinierte Paket ist ein Modellversuch.** Keine der sieben Parteien wird mit diesem Paket gleichgesetzt.

| Eingriff | Anwendung im Test | Offene Auslegung |
|---|---|---|
| [Lohnuntergrenze](../r0/p1/fragen/Q10.md) | 15 € je Stunde bei unveränderter Beschäftigung | Arbeitszeit, Ausnahmen und Einhaltung |
| [Grundfreibetrag](../r0/p1/fragen/Q08.md) | 15.000 € statt 12.348 € pro Jahr, zunächst nominal fest | Tarif und Indexierung |
| [Rente](../r0/p1/fragen/Q06.md) | 120 € Zuschlag im Monat, danach die höchste erfüllte Untergrenze | Reihenfolge, Versicherungsmonate und Besteuerung |
| [Öffentlicher Auftrag](../r0/p1/fragen/Q02.md) | 2026 ersetzt ein kommunaler Auftrag über 12.000 € einen Auftrag über 2.000 €. Land und EU zahlen 2.000 € und 1.000 € an die Kommune. | Frei gewählte Beträge. Die Landeszahlung verteilt Kosten, die EU-Zahlung senkt den inländischen Bedarf. |

**So entstehen 2026 insgesamt 13.326 € zusätzlicher inländischer Bedarf.** Die Haushalte haben vor der Gegenfinanzierung 6.966 € mehr. Betrieb B1 trägt 2.400 € zusätzliche Löhne und 240 € höhere Arbeitgeberbeiträge. B2 erhält 10.000 € zusätzlichen Umsatz. Der operative Überschuss beider Betriebe steigt zusammen um 7.360 €. Die EU zahlt 1.000 €. Die Bilanz über alle vier Gruppen beträgt 6.966 + 7.360 − 13.326 − 1.000 = 0 €. Der Bauauftrag fällt nur einmal an. 2027 und 2028 bleiben jeweils 4.326 € Bedarf. 2029 sinkt er auf 3.530,40 €, weil H6 nach dem in beiden Läufen angenommenen Jobverlust keinen steuerpflichtigen Lohn mehr hat.

## Derselbe Eingriff, vier Finanzierungswege

Nominale Veränderung gegenüber der Referenz in Euro für 2026. Ein Plus bedeutet mehr verfügbares Einkommen. Die Zusatzsteuer und die Rückforderung werden erst nach der normalen Veranlagung verteilt.

| [Haushalt](ergebnisse/haushalte.csv) | Offen | Zusatzsteuer | Leistungskürzung | Kredit |
|---|---:|---:|---:|---:|
| H1 · Alleinerziehend, Teilzeit | +795,60 | −265,71 | −4.099,67 | +795,60 |
| H2 · Paar mit einem Lohn | +795,60 | −1.921,34 | +795,60 | +795,60 |
| H3 · Kleine Rente | +1.980,00 | +1.980,00 | +76,29 | +1.980,00 |
| H4 · Hoher Lohn und Kapitalerträge | +795,60 | −5.808,09 | +795,60 | +795,60 |
| H5 · Weiterarbeit nach Regelalter | +1.803,60 | +387,82 | +1.803,60 | +1.803,60 |
| H6 · Erster Job | +795,60 | −732,68 | +795,60 | +795,60 |
| H7 · Ohne Erwerbseinkommen | 0,00 | 0,00 | −6.527,02 | 0,00 |
| **Summe** | **+6.966,00** | **−6.360,00** | **−6.360,00** | **+6.966,00** |

- **Offen.** Von 2026 bis 2029 fehlen zusammen 25.508,40 € gegenüber der Referenz. Die vorhandene Anfangskasse ist für die Referenz vorgesehen. Ein weiterer Griff in die Rücklagen wäre eine eigene Finanzierungsentscheidung.
- **Steuer.** Die Abgabe auf Lohn und Ausschüttungen deckt im Rechenbeispiel die jährliche Lücke. Alle sieben Haushalte können ihren vorgegebenen Warenkorb bezahlen. Die Verteilung hängt unmittelbar von der gewählten Bemessungsgrundlage ab.
- **Kürzung.** Die anteilige Rückforderung von Grundzahlungen scheint den Staatshaushalt ebenfalls auszugleichen. H7 verfügt nach Konsum und einschließlich 1.000 € Rücklagen aber nur über 3.760,60 €. Die verlangten 6.527,02 € übersteigen das um **2.766,42 €**. Der zusätzliche Lauf „Kürzung mit Schutz“ lässt die nicht einziehbare Summe beim Haushalt und zeigt sie als staatliche Lücke. Er wälzt sie auf niemand anderen ab.
- **Kredit.** Bei 3 % und vier Tilgungsjahren bleiben im Modell bis Ende 2029 bereits 14.495,41 € Schuldendienst ungedeckt. Auf die 12.269,40 € Restschuld kommen 656,75 € künftige Zinsen. Damit werden von 2030 bis 2033 weitere 12.926,15 € fällig. Die [Raten je Aufnahmejahr](ergebnisse/schuldendienst.csv) setzen die planmäßige Zahlung voraus. Eine Kreditermächtigung ist offen.

## Welche Annahmen ändern das Ergebnis?

Im [Fallvergleich über alle 40 Läufe](ergebnisse/fallvergleich.csv) stehen je Jahr die Nettoänderungen von H1 bis H7 nach Finanzierung, die operativen Änderungen von B1 und B2 sowie die direkten Kassenänderungen der öffentlichen Ebenen vor Ausgleich. Alle Beträge stehen in Cent. H2_Guthaben und H6_ALG zeigen die jeweiligen absoluten Werte. Leere Vergleichsfelder markieren eine fehlende Geldbewertung oder eine abweichende Beobachtungsdauer.

| Gegenprobe | Befund im Modell |
|---|---|
| [Einzelwirkung und Paket](ergebnisse/wechselwirkungen.csv) | H3 zahlt vorher keine Einkommensteuer. Nach der Rentenerhöhung liegt die Jahresrente bei 18.000 €. Der höhere Grundfreibetrag des Testtarifs senkt erst jetzt die Steuer um 795,60 €. |
| Reihenfolge bei der Rente | Bei H3 führen Zuschlag und anschließende Untergrenze zu 1.500 € Monatsrente. Umgekehrt sind es 1.620 €. Von jährlich 1.440 € Differenz verbleiben nach Steuern und Transferentzug 144 €. |
| Lohnuntergrenze allein | H1 verdient 200 € brutto mehr im Monat. 20 € Beitrag, 60 € Steuer und 120 € weniger Grundzahlung lassen den verfügbaren Betrag unverändert. Bei einem angenommenen Entzug von 90 % statt 60 % sinkt er um 60 € im Monat. |
| Anspruch nach Jobverlust | H6 erhält 2029 sechs statt zwölf Monate Arbeitslosengeld. Die Sozialkasse zahlt 5.776,92 € weniger, die Kommune ebenso viel mehr. Der identische Haushaltssaldo setzt sofortige Aufstockung voraus. |
| Beitrag je Geburt | Bei H2 führen 19.999 € Vorbeiträge im Test zu einem Guthaben. Bis Ende 2029 werden 18.432 € genutzt, 1.568 € bleiben offen. Mit 20.000 € Vorbeiträgen erfolgt eine einzige sofortige Erstattung. |
| Investitionsfonds | Ein Darlehen über 4.000 € und der Kauf eines Anteils über 2.000 € benötigen zunächst 6.000 € Liquidität. Im Primärsaldo erscheint kein Zuschuss. Nach zwei Tilgungen bleiben Anteile über 2.000 € zum Anschaffungswert. |
| Vermögen und Abreise | Bei einem extremen Testvermögen scheitern beide Tarifvarianten an der Liquidität von H4. Nach dem hypothetischen Fortzug von H7 entfällt der Vergleich des gesamten Haushaltsnettos mit der unveränderten Ausgangsgruppe. |

[Alle Modellannahmen und Grenzen](Methode.md) erläutern die Zuständigkeiten der Konten. [Die Zuordnung zu Q01–Q18](annahmen.csv) unterscheidet berechnete Beträge, Verfahrensprüfungen und Grenzen der Vergleichbarkeit. Die 108 Auslegungsfälle aus R0 sind damit noch nicht einzeln umgesetzt.

## Ausführen

Aus dem Projektverzeichnis mit Python 3 und Standardbibliothek ausführen.

```sh
python3 forschung/programmauftrag/r1/pruefen.py --lokal
python3 -m unittest discover -s forschung -p test_r1.py
```

Der erste Befehl überprüft die acht Ergebnistabellen und erzeugt die interaktive Ansicht in `output/forschung/programmauftrag-2025/r1/index.html`. Die Datei lässt sich direkt im Browser öffnen. Daneben liegt `zahlungen.csv` mit allen 14.544 Zahlungen aus Referenz und vier Hauptläufen. Ohne Option erfolgt nur die Prüfung. Nach bewusster Änderung der Eingaben aktualisiert `--schreiben` die Tabellen.

[Haushalte](ergebnisse/haushalte.csv) · [Betriebe](ergebnisse/betriebe.csv) · [Öffentliche Konten](ergebnisse/staat.csv) · [Referenzstände](ergebnisse/staende.csv) · [Varianten](ergebnisse/varianten.csv) · [Wechselwirkungen](ergebnisse/wechselwirkungen.csv) · [Schuldendienst](ergebnisse/schuldendienst.csv)
