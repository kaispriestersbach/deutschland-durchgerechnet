# Welche Transferregeln bestehen die Beispielprüfung?

**#81 · Stand 23. Dezember 2026** · [Entwürfe für die Datenanträge](Antraege.md) · [40 Prüfergebnisse](leistungsbeispiele.csv) · [175 Gegenproben](gegenproben.csv)

Die 40 Vergleichswerte stimmen überein. Mehrere stammen aus derselben Rechnung. Sie prüfen einzelne Berechnungsschritte und Zugangsbedingungen. Für die tatsächlichen Ansprüche, Inanspruchnahme und Wirkungen der sieben Wahlprogramme steht die empirische Prüfung aus.

## Was die Beispiele klären

| Quelle und Rechtsstand | Prüfpunkte | Ergebnis und Grenze |
|---|---:|---|
| [BMAS, Bürgergeld, Juli 2024, S. 29 und 31](https://www.sgb2.info/SharedDocs/Downloads/DE/Themen/B%C3%BCrgergeld/buergergeld-broschuere-juli-2024.pdf?__blob=publicationFile&v=2#page=29) | 10 | Sieben Freibeträge und drei Anrechnungen bei vorgegebenem Netto. Bei 800 € brutto und 635 € netto bleiben 268 € frei, 367 € zählen. Sonderausgaben oberhalb der Pauschale bleiben ausgeklammert. |
| [Familienkasse, Merkblatt Juli 2026, S. 10–16](https://www.arbeitsagentur.de/datei/KiZ2-MerkblattKinderzuschlag_ba015395.pdf#page=10) | 9 | Drei Deckungsbeträge, drei Zugangsentscheidungen und drei Anrechnungen. 300 € Unterhalt mindern den Höchstbetrag von 297 € auf 162 €. Bei den Eltern werden die bereinigten Beträge übernommen. Die Löhne beider Eltern werden hier nicht aus dem Brutto rekonstruiert. |
| [Familienkasse, DA-KiZ vom 20.02.2026, S. 26–27 und 42–45](https://www.arbeitsagentur.de/datei/fw-bkgg_ba023130.pdf#page=38) | 8 | Drei Ergebnisse zur Vermögensanrechnung, zwei Sechsmonatsmittel, zwei Mischungen von Erwerbs- und sonstigem Einkommen sowie ein Familiengesamtbetrag bei getrennten Berechtigten. Aufteilung zwischen Eltern bleibt offen. |
| [BMWSB, Wohngeld 2025, Beispiele 1–8](https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/wohnen/wohngeld-2025/rechenbeispiele-2025.pdf?__blob=publicationFile&v=1#page=2) | 13 | Acht Zahlbeträge mit Mietstufe und Höchstbetrag sowie fünf Einkommensrechnungen. In 1–3 ist das bereinigte Gesamteinkommen vorgegeben. In 4–8 sind Einzellohn, Abzugsmerkmale und übrige Beträge vorgegeben. Die Fälle 9–11 mit sechs Personen, anteiliger Miete bzw. besonderem Rentenfreibetrag bleiben außerhalb dieser Prüfung. |

**Abgrenzung.** Das Merkblatt verwendet 518 € Kindergeld für zwei Kinder. Diese Eingabe gilt nur für die dortigen Beispiele. Der Vergleich mit dem ZEW bleibt auf dem Stand Juli 2024. Aus den Wohngeldbeispielen übernehmen wir nur die Angaben zur Wohngeldrechnung. In Beispiel 3 ergibt 1.401,50 € abzüglich 140,15 € rechnerisch 1.261,35 €. Der gedruckte Zwischenwert 1.231,35 € passt nicht zur Summe. Die veröffentlichte Summe von 1.739,70 € und das Gesamteinkommen nach Freibetrag sind schlüssig. [Eingaben](wohngeld.csv) in Euro pro Monat, nur die Spalte Y in Cent. Das vierte Beispiel prüft die Formel mit bereits ermittelter Eigentumsbelastung.

## Geänderte Regeln und offene Annahmen

- **Bürgergeld und Hinzuverdienst.** Die amtlichen Beispiele stützen die Referenzfreibeträge. Bei den Grünen nennt das [ZEW, Abschnitt zu den Grünen und zur FDP](https://ftp.zew.de/pub/zew-docs/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf#page=8) 30 % bis 2.000 € und 35 % darüber. Für die FDP werden 25 % ab dem ersten Euro und die Abschaffung des Wohngelds angesetzt. Die Beispiele prüfen weder die Übertragung der Einkommensbasis noch die Erwerbsgutschrift oder die Integration des KiZ. Bei 60.000 € Jahresbrutto, Paar mit zwei Kindern, Grüne, senkt der Rückgriff auf die Referenzfreibeträge das Ergebnis um 3.261,96 €. Die Nähe zum ZEW-Ziel rechtfertigt keine Anpassung der Reformparameter.
- **Wohngeld.** Nach [§ 16 WoGG](https://www.gesetze-im-internet.de/wogg/__16.html) zählen erwartete Abgaben im Bewilligungszeitraum. Über `wg_abgaben` lassen sich Einkommensteuer, Kranken- und Pflegeversicherung sowie Rentenversicherung separat berücksichtigen. [Mietstufen I–VII 2025](https://www.gesetze-im-internet.de/wogg/anlage_1.html) ergänzen die Werte für 2024. Ohne Merkmale bleiben die beiden Versicherungsabzüge und die modellierte Steuerschuld als Näherung bestehen. Der pauschale Abzug kann folglich beim Wegfall der Einkommensteuer sinken. Beim BSW-Paar mit zwei Kindern und 40.000 € macht die Annahme der unveränderten Quote 1.404 € jährlich aus. Ob die betreffende Familie tatsächlich Steuern zahlen müsste, bleibt eine separate Frage.
- **Zeitraum und Vermögen.** [§ 6a BKGG](https://www.gesetze-im-internet.de/bkgg_1996/__6a.html) trennt Bemessungs- und Bewilligungszeitraum. Die optionalen drei Reihen `kiz_monate` enthalten pro Monat die für die Mindestgrenze relevanten Bruttoeinnahmen, bereinigte Erwerbs- und sonstige Elterneinkünfte. Nullmonate zählen, fehlende Monate sind unzulässig. Kindeseinkommen als eigenen Durchschnitt übergeben. Bei eindeutigem Einzelkind kann `kindvermoegen` als Teil des gesamten verwertbaren Vermögens mit Bewilligungsmonat 1–6 angegeben werden. Nicht ausgeschöpfte Freibeträge sind übertragbar. Bei 39.000 € Elternvermögen, 16.100 € Kindesvermögen und 400 € Unterhalt sinkt der kindbezogene Betrag im ersten Monat von 117 auf 17 €, danach entfällt der Abzug. Deckt der Überhang den ganzen Betrag, setzen wir konservativ null an und unterstellen keinen automatischen Folgeantrag. Betragsgleichheit ist eine Modellkonvention. Ohne Aufteilung bleibt die bisherige pauschale Ausschlussgrenze erhalten. Mehrere Kinder mit aufteilbarem Vermögen sind offen.
- **Zugang.** [§ 6a Abs. 1 und 1a BKGG](https://www.gesetze-im-internet.de/bkgg_1996/__6a.html) und [DA-KiZ S. 53–54](https://www.arbeitsagentur.de/datei/fw-bkgg_ba023130.pdf#page=65) verlangen eine eigene Bedarfsprüfung. Bei positivem KiZ und höchstens 100 € Restlücke müssen für den erweiterten Zugang mindestens 100 € Erwerbsabsetzbeträge der Eltern vorliegen und zu Beginn darf kein Mitglied Leistungen nach SGB II oder XII beziehen oder beantragt haben. Unbekannte Voraussetzungen bleiben offen. Rechnerisch mögliches Wohngeld kann bei der Prüfung zählen. Die höhere Zahlung aus zwei Alternativen ist keine vollständige Anspruchsprüfung. Spätere ergänzende Zahlungen, etwa bei Arbeitsplatzverlust, sind im statischen Modell weiterhin offen.

## Wie viel erklärt der erweiterte Zugang?

Für jeden [bisherigen Musterfall](../familien/README.md) verwenden wir Referenz und Reform mit derselben Annahmenfolge. Bei diesen vermögenslosen Beispielen dient der ungedeckte Bedarf vor Leistungswahl als Lücke. Die Erwerbsabsetzbeträge prüfen wir einheitlich nach Ausgangsrecht. Die Spalten zum Zugang zeigen die Bewertung bei unbekanntem Antragsstatus. „nein“ umfasst auch einen rechnerischen KiZ von null. Nur in der zusätzlichen Variante unterstellen wir bei möglichem erweitertem Zugang, dass weder Antrag noch Bezug entgegenstehen und die Familie WG plus KiZ ohne ergänzenden Bezug wählt. Die Leistungsvorschriften müssten in den Reformen fortgelten.

| Musterfall | Lücke im Monat | Bisher im Jahr | Bei Wahl im Jahr | ZEW im Jahr |
|---|---:|---:|---:|---:|
| Linke, alleinerziehend, zwei Kinder, 20.000 € | 60,04 € | +4.248,48 € | +3.528 € | +3.609 € |
| FDP, Paar, zwei Kinder, 40.000 € | 3,33 € | −3.678,04 € | −3.718 € | −1.518 € |

Nur diese zwei von 175 Kombinationen reagieren. Beim ersten Fall sinkt der absolute Abstand von 639,48 auf 81 €, beim zweiten steigt er von 2.160,04 auf 2.200 €. Die alternative Wahl verändert die bisherigen Verteilungstabellen nicht. Die sieben fehlenden ZEW-Beträge bleiben leer. `WG_Quote_fix_Effekt` und `BG_Standard_Effekt` sind voneinander getrennte Jahresänderungen gegenüber dem bisherigen Pfad. Die beiden Fehlbeträge sind monatlich. Eine historische Zahlung alleine identifiziert weder Antrag noch Wahlmöglichkeit.

## Nachvollziehbarkeit

Vom Projektstamm `python3 -B forschung/programmauftrag/r2/leistungen/pruefen.py` ausführen. `--schreiben` erneuert beide Ergebnistabellen. `python3 -B -m unittest discover -s forschung -p test_r2_leistungen.py` prüft die Zielwerte, Grenzen, zeitliche Zuordnung und Varianten. Die [Antragsplanung](Antraege.md) behandelt die neuen Lieferungen separat. Zusätzlich zum [bisherigen Feldplan](../familien/Datenplan.md) sind die sechs Monatswerte vor Bewilligungsbeginn, Erwerbsabzüge, SGB-II/XII-Antragsstatus, Steuer- und Beitragspflicht sowie getrennte Vermögensbestände anzufragen, soweit erhoben. Solange diese Angaben fehlen, behalten die Bestandsrechnungen ihre bisherigen Annahmen.

SHA-256 der ausgewerteten Dokumente zur Unterscheidung wechselnder Fassungen unter derselben Adresse.

| Dokument | SHA-256 |
|---|---|
| BMAS | `c61d6b723c5155c8455a1c593b39fbbd2ddd766b0bd5eb02fcade533a108e60f` |
| Familienkasse Merkblatt | `9518a80165f3da39b67f4c5fc9da4adb11ad023c6c9af9fe7ce12c1920b38fc5` |
| DA-KiZ | `8e1146117fc1c82a10d4638529d6b9514bd3e8f0262d4a558ecfb1b43a655d84` |
| BMWSB | `9093c90febd6862b3d6dbf98ef0fe5b55ce8caf0d33c324376e4926abeb7184e` |
