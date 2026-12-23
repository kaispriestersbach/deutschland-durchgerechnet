# Gemeinsame Ausgangshaushalte für #92

[**Robustheitsbilanz und eingefrorener Stand**](bilanz/README.md) · Paarlöhne, Transfers, ifo, ZEW und Finanzierung im Vergleich.

[**Verteilungsprüfung und Paarlöhne 2025**](paare/README.md) · Mikrozensus, EVS-Lohnanteile und Steuer- und Transfervergleich bei unverändertem Haushaltsbrutto.

[**Fortschreibung auf 2025 und neue Steuer- und Transferrechnung**](jahr2025/README.md) · Vergleich auf denselben Profilen und mit aktualisierten Gewichten. Die folgenden Beispiele bleiben auf dem Ausgangsstand 2018.

[**Steuer- und Transferrechnung mit verfeinerten Haushalten**](steuer/README.md) · Vergleich mit den unveränderten 267 Ausgangsprofilen und Abdeckung nach Einkommen.

**23. Dezember 2026 · Synthetische Profile für die Entwicklung · Keine Hochrechnung**

[267 Profile](ergebnisse/haushalte.csv) · [Gewichtete Einkommensdezile und Haushaltstypen](ergebnisse/gruppen.csv) · [Annahmen und Rechenweg](Methode.md) · [Gegenproben](ergebnisse/varianten.csv)

Wir können jetzt für denselben Modellhaushalt fragen, wie viel er verdient, wie viele Kinder dort leben, was er besitzt, was er ausgibt und ob ihm im Szenario eine Sozialleistung zugeordnet wurde. Ausgangspunkt sind 35 veröffentlichte Gruppen der Einkommens- und Verbrauchsstichprobe (EVS) 2018. Die 267 Profile entstehen durch Aufteilung dieser Gruppen. Sie sind keine zusätzlichen Beobachtungen.

[Welche Haushalte gewinnen oder verlieren bei den sieben Programmausschnitten?](../programmauftrag/r2/haushalte/README.md) Die gemeinsame Rechnung verbindet #81 und #92 und zeigt, wann sich das Vorzeichen ändert.

## Ein Beispiel aus der Monatsrechnung

Eine alleinerziehende Person mit einem Kind hat im Beispiel 1.754 € netto. Von 1.692 € Konsum entfallen 648 € auf Wohnen und Energie sowie 282 € auf Nahrungsmittel und alkoholfreie Getränke. Die Differenz von 62 € ist keine gesicherte Sparrate. Kredite, Tilgung und weitere Zahlungen außerhalb des Konsums können sie verändern.

| Merkmal | Wert im Beispiel | Woher kommt er? |
|---|---:|---|
| Brutto / Netto | 1.998 € / 1.754 € | Gruppenmittel aller Alleinerziehenden mit 1.500 bis unter 2.000 € netto |
| Öffentliche Transfers | 809 € | Bereits im Brutto enthalten, einschließlich familienbezogener Leistungen und weiterer Zahlungen |
| ALG II und Sozialgeld | 263 € | Statistisch unsicheres Mittel über die ganze Gruppe einschließlich Nichtbeziehern |
| Zugeordnete Leistung | 571 € oder 0 € | Annahme über Auszahlung und Zuordnung, im öffentlichen Transfer enthalten |
| Nettovermögen | beispielsweise 6.737 € | Modellwert nach Abzug der Schulden. Andere Profile derselben Gruppe haben negative oder deutlich höhere Bestände |
| Steuerlich begünstigte Einkäufe | offen | Aus dem Gruppenwert von 282 € lässt sich der Teilkorb nicht ableiten |

Die 317 [erfassten Haushalte dieser Einkommensgruppe](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Publikationen/Downloads-Konsumausgaben/evs-einnahmen-ausgaben-privater-haushalte-2152604189004.pdf?__blob=publicationFile&v=4#page=105) umfassen auch Familien mit mehreren Kindern. [Die Konsumwerte](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Publikationen/Downloads-Konsumausgaben/evs-aufwendung-privater-haushalte-2152605189004.pdf?__blob=publicationFile&v=4#page=121) gelten ebenfalls für die gesamte Gruppe. Die Zuordnung zu einem Kind übernimmt die Kinderverteilung der Gruppe. Einkommen und Konsum werden dabei vereinfachend gleich gehalten.

## Welche Ergebnisse von Annahmen abhängen

| Prüfung | Ergebnis | Bedeutung |
|---|---|---|
| [Abgleich des Konsums](ergebnisse/abgleich.csv) | 2.705,05 € im Modell, 2.704 € in der EVS | Der Durchschnitt ist nahe am Ausgangswert. Es ist weitgehend dieselbe Datengrundlage. |
| [Medianvermögen von Paaren ohne Kinder](ergebnisse/vermoegen.csv) | 161.081 € im Modell, 117.800 € in der Vermögensbefragung | Die Anpassung der Mittelwerte reicht für Aussagen zur Verteilung innerhalb der Gruppen nicht aus. |
| [Vermögen der modellierten Leistungsbezieher](ergebnisse/varianten.csv) | 1.146 € bei Vorrang niedriger Vermögen, 43.048 € bei unabhängiger Zuordnung | Gleiche Transfersummen und gleiche Empfängerzahl lassen sehr unterschiedliche Haushalte als Empfänger zu. |
| Anteil der Bezieher im auswertbaren Teil | 11,50 % bei 900 € Obergrenze, 14,72 % bei 500 € | Die Zahl der Bezieher ist aus Durchschnittsbeträgen allein nicht bestimmbar. Die Beträge sind Modellannahmen. |

**Für 52,49 % des Modellgewichts fehlt der gruppenspezifische Betrag für ALG II und Sozialgeld.** Diesen Haushalten wird kein Bezug oder Nichtbezug unterstellt. Das Modell trennt beide Zustände von „unbekannt“. Es prüft weder Anspruch noch Nichtinanspruchnahme. Die Bezeichnung bezieht sich auf das Erhebungsjahr 2018.

## Was die Fallstudie zur Lebensmittelsteuer damit prüfen kann

Unter der Annahme, dass die Hälfte des Nahrungsaggregats begünstigt ist und der Handel den gesamten Unterschied von 7 auf 5 % weitergibt, sinken die monatlichen Ausgaben im untersten Modelldezil um 1,43 € und im obersten um 4,78 €. Gemessen an den Konsumausgaben sind das 0,142 und 0,102 %. Ohne Weitergabe sparen beide nichts. Die [270 Preisvergleiche](ergebnisse/preisprobe.csv) zeigen die getrennten Wirkungen für Haushalte, Handel und öffentliche Kasse.

Die Zuordnung der Produkte bleibt für **alle** Profile offen. Die [Fallstudie #91](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/91) kann die Profile mit expliziten Annahmen verwenden. Für eine reale Rechnung fehlen die Einzelkäufe, die Zuordnung zum Steuersatz, die tatsächlichen Gewichte und eine unabhängige Prüfung der Preisweitergabe.

## Wie weit trägt die gemeinsame Struktur?

- **Einkommen, Haushaltstyp und Verbrauch** sind gemeinsam nachgewiesen auf Ebene von fünf Typen und acht Einkommensklassen. Fünf der 40 Kombinationen haben kein veröffentlichtes Gewicht. Für sie entstehen keine Profile. Die übrigen Zellen umfassen 52.739 von 52.782 erfassten Haushalten. Ihre gerundeten Gewichte summieren sich auf 40,626 Mio. gegenüber 40,683 Mio. in der Gesamtzeile. Die Differenz enthält auch Rundungen.
- **Familien** werden nach Kindern unter 18 Jahren im Haushalt unterschieden. Bei 171.000 Gewichtseinheiten in Familien ist die genaue Kinderzahl offen. Sonstige Haushalte werden keiner Kernfamilie zugeordnet. Alter, Partnerschaftsstatus, Veranlagungsart und die Aufteilung des Einkommens auf Erwachsene sind unbekannt.
- **Vermögen** wird aus dem [Vermögensmodul der EVS](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Vermoegen-Schulden/Publikationen/Downloads-Vermoegen-Schulden/evs-geld-immobilienvermoegen-schulden-2152602189004.pdf?__blob=publicationFile&v=5#page=30) statistisch zugeordnet. Betriebsanteile, Besitzketten, sehr große Vermögen und reine Kapitaleinkünfte bleiben Aufgaben für [#20](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/20) und [#81](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/81). Es gibt keine Freigabe für Spitzenanteile. Die früheren PHF-Szenarien dienen gesonderten Prüfungen. Die Gewichtung der zwölf R2-Fälle bleibt unverändert.
- **Validierung** braucht freigegebene gemeinsame Mikrodaten und vorab festgelegte unabhängige Prüfwerte. Alle verwendeten EVS-Tabellen gelten ab jetzt als eingesehen. Die Prüfschritte in [#92](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/92) bleiben offen.

## Lokal ausprobieren

```sh
python3 -B forschung/bevoelkerung/pruefen.py --lokal
python3 -B -m unittest discover -s forschung -p test_bevoelkerung.py
```

Der erste Befehl überprüft sieben Ergebnistabellen und erzeugt eine eigenständige Ansicht unter `output/forschung/haushalte-92/index.html`. Mit `--schreiben` werden die CSV-Dateien neu erzeugt. Wenn die Machbarkeitsstudie aus [#93](https://github.com/kaispriestersbach/deutschland-durchgerechnet/pull/93) im selben Checkout liegt, vergleicht `--mit-studie` zusätzlich alle Preisgruppen und prüft den Abbruch bei fehlender Warenzuordnung.
