# Wirkungswege mit Gegenproben

[Leseschlüssel und Grenzen](README.md) · [Register](register.json)

Durchgezogen sind mögliche Mechanismen und Rechenschritte, gestrichelt sind Störpfade. Die Gesamteffekte stehen nur in den Tabellen. Jede Zeile benennt die Ausgangs- und Zielzeit sowie die Einheit und das Modul des Zielknotens.

## L1 · Höhere Lohnuntergrenze

```mermaid
flowchart TD
  Branche["Branche und Region · B"]
  Form["Beschäftigungsform · B"]
  Lohnregel["Betroffenheit · T"]
  Stundenlohn["Abgerechneter Satz · Z"]
  L2["L2 Bezahlte Zeit · Z"]
  L3["L3 Arbeitsdruck · Z"]
  L4["L4 Erwerbsstatus · Z"]
  Preis["Preisweitergabe · Z"]
  Gruppe["Lohnabstand oberhalb der Grenze · Z"]
  L1["L1 Gesamtbrutto · A"]
  S2["S2 Budget nach Fixkosten · H"]
  Sorgen["Geldsorgen · F"]
  S1["S1 Lebenszufriedenheit · W"]
  S3["S3 Psychische Belastung · W"]
  Nachfrage["Nachfrage der Folgeperiode · N"]
  Branche -.-> Lohnregel
  Branche -.-> L2
  Branche -.-> L3
  Form -.-> Lohnregel
  Form -.-> L4
  Lohnregel --> Stundenlohn
  Lohnregel --> L2
  Lohnregel --> L3
  Lohnregel --> L4
  Lohnregel --> Preis
  Lohnregel --> Gruppe
  Stundenlohn --> L1
  L2 --> L1
  L4 --> L1
  L1 --> S2
  S2 --> Sorgen
  Sorgen --> S1
  S2 --> S1
  L3 --> S3
  Preis --> Nachfrage
```

**B** Vor dem ersten Signal · **T** Zum geplanten Start · **Z** Zielmonat T+12 · **A** Abrechnung des Zielmonats · **H** Budget des Zielmonats · **F** Erste Befragung danach · **W** Spätere Erhebungswelle · **N** Absatz im Folgemonat nach der Preismessung

| Weg und Zeit | Annahme | Alternative und Gegenprobe | Nachweis und Grenze |
|---|---|---|---|
| **L01** · Branche und Region → Betroffenheit (B → T) · Ausgangsperson, Anspruch nach Regel und Lohn in B · Regelprüfung | Störung · offen · Im Niedriglohnsegment sind Branchen regional verschieden stark vertreten. | Eine andere Beschäftigungsstruktur erklärt die Differenz. Vorab Betroffenheit innerhalb der Beschäftigungsformen nach Branche und Region vergleichen. | Hypothese · [P04L](../p04/lohn.md) [Q08](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Verdienste-Branche-Berufe/Methoden/Erlaeuterungen/erlaeuterung-Verdiensterhebung.html) · Branchen- und Regionalschlüssel fehlen. |
| **L02** · Branche und Region → Bezahlte Zeit (B → Z) · Job, Minuten je Monat · Arbeitszeit | Störung · offen · Auftragseinbrüche kürzen Schichten auch ohne Reform. | Die Änderung beginnt erst mit der Lohnregel. Vortrend und Scheintermin nach Region und Wirtschaftszweig prüfen. | Hypothese · [P04L](../p04/lohn.md) [Q40](https://academic.oup.com/restud/article-abstract/90/5/2555/7039335?login=false) · Keine vergleichbaren Vorverläufe belegt. |
| **L03** · Branche und Region → Arbeitsdruck (B → Z) · Beschäftigte, Originalitem · Arbeitsqualität | Störung · offen · Auftragsspitzen erhöhen den Zeitdruck. | Neue Messfragen erklären den Anstieg. Unveränderte Items bei ähnlichem Auftragsbestand vergleichen. | Hypothese · [Q37](https://www.iza.org/publications/dp/18398/minimum-wages-and-work-pressure) [P03](../p03/README.md) · Zeitreihe und Arbeitsmenge fehlen. |
| **L04** · Beschäftigungsform → Betroffenheit (B → T) · Ausgangsperson, Anspruch nach Regel und Lohn in B · Regelprüfung | Störung · offen · Je nach Jobtyp liegen unterschiedlich viele Sätze unter der Grenze. | Mehrfachjobs verändern die Zuordnung. Niedrigsten anspruchsrelevanten Satz und Mehrfachjobs vorab abgleichen. | Hypothese · [P04L](../p04/lohn.md) [Q35](https://iab.de/publikationen/publikation/?id=16081308) · Anspruch und alle Jobs ungeprüft. |
| **L05** · Beschäftigungsform → Erwerbsstatus (B → Z) · Ausgangsperson, Status im Monat · Erwerbsverlauf | Störung · offen · Befristungen und Jobtyp prägen Abgangsrisiken. | Regionale Nachfrageschwäche dominiert. Enddaten aus B und Wechselquoten im Vorlauf vergleichen. | Hypothese · [P04L](../p04/lohn.md) [Q35](https://iab.de/publikationen/publikation/?id=16081308) · Keine Verläufe über Jobwechsel. |
| **L06** · Betroffenheit → Abgerechneter Satz (T → Z) · Job, Cent je Stunde · Lohnabrechnung | Mechanismus · höher · Eine bindende Untergrenze hebt den abgerechneten Satz. | Tariferhöhung oder bereits vorgesehene Lohnstufe. Vertragsstufen, Abrechnungen, Stunden und Nachzahlungen je Job abgleichen. | Studienhinweis · [Q35](https://iab.de/publikationen/publikation/?id=16081308) [P08](../p08/README.md) · Einhaltung und Gegenwelt offen. |
| **L07** · Betroffenheit → Bezahlte Zeit (T → Z) · Job, Minuten je Monat · Arbeitszeit | Mechanismus · offen · Betriebe kürzen Schichten oder besetzen zusätzliche Stunden. | Die Minijobgrenze verschiebt den Umfang. Stundenverläufe nach Beschäftigungsform und alternativen Lohnbändern vergleichen. | Studienhinweis · [Q35](https://iab.de/publikationen/publikation/?id=16081308) [Q36](https://www.sciencedirect.com/science/article/pii/S0047272725002397) · Keine übertragbare Stundenreaktion. |
| **L08** · Betroffenheit → Arbeitsdruck (T → Z) · Beschäftigte, Originalitem · Arbeitsqualität | Mechanismus · höher · In derselben Zeit werden mehr Aufgaben verlangt. | Eine andere Belegschaft beantwortet den Fragebogen. Arbeitsmenge und Druck mit gleichem Item prüfen, Ausfälle und Wechsel ausweisen. | Studienhinweis · [Q37](https://www.iza.org/publications/dp/18398/minimum-wages-and-work-pressure) [P03](../p03/README.md) · Berufe und Eingriff unterscheiden sich. |
| **L09** · Betroffenheit → Erwerbsstatus (T → Z) · Ausgangsperson, Status im Monat · Erwerbsverlauf | Mechanismus · offen · Betriebe bauen Stellen ab oder Beschäftigte wechseln. | Ein verlorener Panelkontakt imitiert den Abgang. Ausgangsgruppe halten, Anschlussjob und unbekannten Status einzeln verfolgen. | Studienhinweis · [Q35](https://iab.de/publikationen/publikation/?id=16081308) [P04L](../p04/lohn.md) · Ausfälle und Erwerbslosigkeit nicht getrennt belegt. |
| **L10** · Betroffenheit → Preisweitergabe (T → Z) · Dritthaushalt, Cent je Warenkorb · Preise | Drittwirkung · höher · Höhere Arbeitskosten treffen Käufer über die Preise. | Energiepreise steigen gleichzeitig. Gleiche Warenkörbe und Energiekosten bei unterschiedlicher Lohnbetroffenheit prüfen. | Studienhinweis · [Preisstudie](https://www.sciencedirect.com/science/article/pii/S0047272724001725) [P08](../p08/README.md) · Kostenweitergabe an Dritte unbelegt. |
| **L11** · Betroffenheit → Lohnabstand oberhalb der Grenze (T → Z) · Vergleichsjob, Cent je Stunde · Vergleichsgruppe | Drittwirkung · offen · Betriebe heben auch Sätze oberhalb der Grenze an. | Ein allgemeiner Tarifabschluss hebt diese Sätze an. Vergleichsbänder und tarifliche Stufen gemäß P04 variieren. | Hypothese · [P04L](../p04/lohn.md) [Q35](https://iab.de/publikationen/publikation/?id=16081308) · Unbeeinflusste Kontrollgruppe fehlt. |
| **L12** · Abgerechneter Satz → Gesamtbrutto (Z → A) · Ausgangsperson, Cent je Monat · Verdienst | Rechnung · höher · Bei gleicher bezahlter Zeit erhöht der Satz das Jobbrutto. | Einmalzahlungen erzeugen den Unterschied. Reguläre Zuschläge, Mehrarbeit und Sonderzahlungen getrennt nachrechnen. | Rechenregel · [Q08](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Verdienste-Branche-Berufe/Methoden/Erlaeuterungen/erlaeuterung-Verdiensterhebung.html) [P04L](../p04/lohn.md) · Abrechnungen für alle Jobs fehlen. |
| **L13** · Bezahlte Zeit → Gesamtbrutto (Z → A) · Ausgangsperson, Cent je Monat · Verdienst | Rechnung · höher · Mehr bezahlte Zeit bei gleichem Satz erhöht den Verdienst. | Tatsächliche Mehrarbeit ist unbezahlt. Bezahlte Minuten gegen Abrechnung und tatsächlich geleistete Zeit prüfen. | Rechenregel · [Q08](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Verdienste-Branche-Berufe/Methoden/Erlaeuterungen/erlaeuterung-Verdiensterhebung.html) [P04L](../p04/lohn.md) · Bezahlte Zeit nicht durchgehend beobachtet. |
| **L14** · Erwerbsstatus → Gesamtbrutto (Z → A) · Ausgangsperson, Cent je Monat · Verdienst | Rechnung · bedingt · Ein belegter ganzer Monat ohne abhängigen Arbeitsverdienst trägt null bei. | Ein weiterer Job oder Korrekturbetrag bleibt unentdeckt. Alle Jobs abgleichen, fehlenden Nachweis niemals als null erfassen. | Rechenregel · [P03](../p03/README.md) [P04L](../p04/lohn.md) · Erwerbsstatus allein genügt nicht. |
| **L15** · Betroffenheit → Gesamtbrutto (T → A) · Ausgangsperson, Cent je Monat · Verdienst | Gesamt · offen · Der Gruppenmittelwert verändert sich auch über Wechsel und Abgänge. | Niedrige Ausgangslöhne holen von selbst auf. Dreimonatswert, Vortrends, Scheinzeitpunkt und alle Lohnbänder aus P04 vergleichen. | Studienhinweis · [P04L](../p04/lohn.md) [Q35](https://iab.de/publikationen/publikation/?id=16081308) · Weder tragfähige Gegenwelt noch Präzision belegt. |
| **L16** · Gesamtbrutto → Budget nach Fixkosten (A → H) · Haushalt, Cent je Monat · Haushaltsbudget | Mechanismus · offen · Ein Teil des Bruttozuwachses erreicht das Haushaltsbudget. | Transferentzug oder höhere Betreuungskosten gleichen ihn aus. Identische Haushalte mit und ohne Regel abrechnen, tatsächlichen Bezug prüfen. | Hypothese · [P03](../p03/README.md) [Q46](https://www.ifo.de/DocDL/ifo_Forschungsbericht_145_Transferentzug.pdf#page=13) · Steuern, Transfers und Kosten nicht gemeinsam belegt. |
| **L17** · Budget nach Fixkosten → Geldsorgen (H → F) · Erwachsene, Befragungsitem · Sozialerhebung | Mechanismus · geringer · Mehr verfügbarer Spielraum mindert Geldsorgen. | Erwartungen und Schulden prägen die Antwort. Gleiches Sorgenitem vor und nach dem Budgetwechsel prüfen. | Hypothese · [P03](../p03/README.md) [Q20](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf#page=174) · Eigenes Sorgenitem und Messzeitpunkt offen. |
| **L18** · Geldsorgen → Lebenszufriedenheit (F → W) · Erwachsene, Punkte von 0 bis 10 · Sozialerhebung | Mechanismus · geringer · Stärkere Geldsorgen mindern die Lebenszufriedenheit. | Gesundheitsprobleme verändern beides. Gesundheitsverlauf vorab prüfen und zeitlich getrennt befragen. | Hypothese · [Q20](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf#page=174) [Q25](https://www.diw.de/de/diw_01.c.584193.de/publikationen/soeppapers/2018_0969/the_impact_of_minimum_wages_on_well-being__evidence_from_a_quasi-experiment_in_germany.html) · Vermittlung nicht identifiziert. |
| **L19** · Budget nach Fixkosten → Lebenszufriedenheit (H → W) · Erwachsene, Punkte von 0 bis 10 · Sozialerhebung | Mechanismus · offen · Zusätzliche Mittel können auch über mehr Teilhabe die Zufriedenheit verändern. | Gleichzeitige Änderungen der Arbeitszeit wirken unabhängig. Eigene Teilhabemessung mit Budgetverlauf abgleichen. | Hypothese · [Q20](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf#page=174) [Q25](https://www.diw.de/de/diw_01.c.584193.de/publikationen/soeppapers/2018_0969/the_impact_of_minimum_wages_on_well-being__evidence_from_a_quasi-experiment_in_germany.html) · Abgrenzung zu Geldsorgen offen. |
| **L20** · Arbeitsdruck → Psychische Belastung (Z → W) · Person, Originalinstrument · Sozialerhebung | Mechanismus · höher · Höherer Druck verstärkt spätere psychische Belastung. | Belastete Beschäftigte wechseln oder scheiden aus. Gleiche Instrumente und Ausgangsbelastung mit getrennten Wechselgruppen prüfen. | Hypothese · [Q24](https://www.rki.de/DE/Aktuelles/Publikationen/Journal-of-Health-Monitoring/GBEDownloadsJ/ConceptsMethods/JHealthMonit_2025_4_Panel_Auswirkungen_Studiendesign.pdf?__blob=publicationFile&v=4#page=6) [Q37](https://www.iza.org/publications/dp/18398/minimum-wages-and-work-pressure) · Arbeitsdruck ist keine Messung psychischer Belastung. |
| **L21** · Preisweitergabe → Nachfrage der Folgeperiode (Z → N) · Branche, Absatzmenge · Absatz | Rückwirkung · geringer · Teurere Waren dämpfen später die Nachfrage. | Der Konjunkturverlauf prägt den Absatz. Mengen nach Branche mit und ohne Preisanstieg in der Folgeperiode prüfen. | Hypothese · [P04L](../p04/lohn.md) [Q45](https://downloads.gws-os.com/2020_11_27_cc_43_2020_politikinstrumente-klimaanpassung.pdf#page=59) · Preiselastizität und Zeitversatz unbekannt. |
| **L22** · Betroffenheit → Lebenszufriedenheit (T → W) · Erwachsene, Punkte von 0 bis 10 · Sozialerhebung | Gesamt · offen · Die Lohnregel kann Leben und Arbeit unterschiedlich beeinflussen. | Konjunktur und Haushaltswechsel prägen die Antworten. Vergleichsgruppen aus P04 mit derselben Befragungsskala nachverfolgen. | Studienhinweis · [Q25](https://www.diw.de/de/diw_01.c.584193.de/publikationen/soeppapers/2018_0969/the_impact_of_minimum_wages_on_well-being__evidence_from_a_quasi-experiment_in_germany.html) [Q26](https://onlinelibrary.wiley.com/doi/full/10.1111/labr.12117) [P04L](../p04/lohn.md) · Zielpopulation und Messzeitpunkt offen. |

## K1 · Passende Betreuungsfenster

```mermaid
flowchart TD
  Bedarf["Gemeldeter Bedarf · B"]
  Personal["Personal vor Ausbau · B"]
  Kitaangebot["Einführung der Regel · T"]
  Schicht["Neue Schicht · D"]
  Nachbar["Platzverlust im Nachbarort · Z"]
  Zuteilung["Zuteilung an das Kind · Z"]
  Ausfall["Ausfallfenster · Z"]
  Fenster["Nutzbares Fenster · A"]
  K1["K1 Zeitlücke · H"]
  Nutzung["Anwesenheit · H"]
  K2["K2 Unbezahlte Hilfe · H2"]
  L2["L2 Bezahlte Zeit · M"]
  S2["S2 Budget nach Fixkosten · G"]
  Plan["Planbarkeit · F"]
  S1["S1 Lebenszufriedenheit · W"]
  K3["K3 Entwicklung des Kindes · E"]
  Vergabe["Spätere Vergaberunde · N"]
  Qualitaet["Gruppenqualität · Z"]
  Bedarf -.-> Kitaangebot
  Bedarf --> K1
  Personal -.-> Kitaangebot
  Personal -.-> Ausfall
  Kitaangebot --> Schicht
  Schicht --> Nachbar
  Schicht --> Zuteilung
  Schicht --> Ausfall
  Zuteilung --> Fenster
  Ausfall --> Fenster
  Fenster --> K1
  Fenster --> Nutzung
  K1 --> K2
  K1 --> L2
  L2 --> S2
  K1 --> Plan
  Plan --> S1
  S2 --> S1
  Nutzung --> K3
  Nachbar --> Vergabe
  Personal -.-> Qualitaet
  Qualitaet --> K3
  Schicht --> Qualitaet
```

**B** Vor der Ankündigung · **T** Zugewiesener Start · **D** Ab Start bis vor der Zielwoche · **Z** Zielwoche T+6 Monate · **A** Verfügbarkeit je Tag der Zielwoche · **H** Bilanz der Zielwoche · **H2** Reaktion auf die jeweilige Tageslücke, in der Zielwoche summiert · **F** Erste Folgewoche · **M** Erster voller Folgemonat · **G** Budget des Folgemonats · **W** Befragung bei T+12 Monaten · **E** Vor Schuleintritt nach der Zielwoche · **N** Nächste Runde nach dem Platzverlust

| Weg und Zeit | Annahme | Alternative und Gegenprobe | Nachweis und Grenze |
|---|---|---|---|
| **K01** · Gemeldeter Bedarf → Einführung der Regel (B → T) · Gebiet, zugewiesener Start · Vergabe | Störung · offen · Gebiete mit größerem Bedarf starten früher. | Die Reihenfolge folgt allein einem Verwaltungskalender. Vergabedokumente, ursprüngliche Lücken und Vortrends je Startgruppe vergleichen. | Hypothese · [P04K](../p04/betreuung.md) [Q17](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/angebote-der-kindertagesbetreuung-weiter-ausbauen.html) · Entscheidungsregel und Reihenfolge ungeprüft. |
| **K02** · Gemeldeter Bedarf → Zeitlücke (B → H) · Kind, ungedeckte Minuten je Woche · Zeitbilanz | Rechnung · höher · Bei gleichen Fenstern können zusätzliche Bedarfsminuten offenbleiben. | Wege wurden zweimal erfasst. Ursprüngliches Wochenmuster gegen Schichtbeginn und Wege abgleichen. | Rechenregel · [P04K](../p04/betreuung.md) [P03](../p03/README.md) · Persönliches Bedarfsmuster fehlt. |
| **K03** · Personal vor Ausbau → Einführung der Regel (B → T) · Gebiet, zugewiesener Start · Vergabe | Störung · offen · Gut ausgestattete Gebiete beginnen eher. | Besonders belastete Orte werden bevorzugt. Schichten vor Ankündigung und dokumentierte Vergaberegel prüfen. | Hypothese · [P04K](../p04/betreuung.md) [Q18](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Kindertagesbetreuung/Publikationen/Downloads-Kindertagesbetreuung/kindertageseinrichtungen-personalschluessel-5225409209004.pdf?__blob=publicationFile#page=5) · Vergleichbarkeit der Gebiete offen. |
| **K04** · Personal vor Ausbau → Ausfallfenster (B → Z) · Einrichtung, ausgefallene Zeitfenster · Betriebsdaten | Störung · geringer · Reservepersonal verhindert Schließungen. | Eine Krankheitswelle trifft Einrichtungen gleichzeitig. Vorab gemessene Reserve, Ausfallgründe und Kalenderwochen vergleichen. | Hypothese · [Q18](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Kindertagesbetreuung/Publikationen/Downloads-Kindertagesbetreuung/kindertageseinrichtungen-personalschluessel-5225409209004.pdf?__blob=publicationFile#page=5) [Q38](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/1730-unerwartete-kita-schliessungen-gehen-mit-verstaerkten-zweifeln-an-der-qualitaet-einher.html?cHash=8a9c12371ef218bdb32d51da8d8ebabc&no_cache=1&print=1) · Fehlende gemeinsame Betriebsdaten. |
| **K05** · Einführung der Regel → Neue Schicht (T → D) · Einrichtung, besetzbare Plätze · Personalplanung | Mechanismus · höher · Zusätzliche Mittel ermöglichen eine besetzte Schicht. | Der Dienstplan lag schon vor der Ankündigung fest. Bewilligung, Stellenantritt und tatsächlichen Einsatz abgleichen. | Hypothese · [P08](../p08/README.md) [Q18](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Kindertagesbetreuung/Publikationen/Downloads-Kindertagesbetreuung/kindertageseinrichtungen-personalschluessel-5225409209004.pdf?__blob=publicationFile#page=5) · Besetzung und Vorlauf nicht belegt. |
| **K06** · Neue Schicht → Platzverlust im Nachbarort (D → Z) · Andere Einrichtung, entfallene Plätze · Kapazitätsbilanz | Drittwirkung · höher · Personalwechsel kosten andere Einrichtungen Plätze. | Die Nachbareinrichtung verliert unabhängig Nachfrage. Wechsel, gleichzeitige Schichten und tatsächlich entfallende Plätze prüfen. | Hypothese · [P04K](../p04/betreuung.md) [P08](../p08/README.md) · Zuordnung der Personalwechsel fehlt. |
| **K07** · Neue Schicht → Zuteilung an das Kind (D → Z) · Kind, reservierte Minuten · Vergabe | Mechanismus · höher · Eine neue Schicht ermöglicht verbindliche Angebote. | Doppelte Anmeldungen blähen Zusagen auf. Konkrete Zuteilung je Kind mit Dienstplan abgleichen. | Hypothese · [P08](../p08/README.md) [P04K](../p04/betreuung.md) · Keine Belegungsliste verfügbar. |
| **K08** · Neue Schicht → Ausfallfenster (D → Z) · Einrichtung, ausgefallene Zeitfenster · Betriebsdaten | Mechanismus · offen · Zusätzliche Schichten können Ausfälle durch knappe Reserven erhöhen. | Saisonale Schließungen fallen in die gleiche Woche. Geplante Ferien, ungeplante Ausfälle und tatsächlich gestellte Vertretung trennen. | Hypothese · [Q38](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/1730-unerwartete-kita-schliessungen-gehen-mit-verstaerkten-zweifeln-an-der-qualitaet-einher.html?cHash=8a9c12371ef218bdb32d51da8d8ebabc&no_cache=1&print=1) [P08](../p08/README.md) · Elternberichte ersetzen kein Betriebsprotokoll. |
| **K09** · Zuteilung an das Kind → Nutzbares Fenster (Z → A) · Kind, Minuten je Wochentag · Verfügbarkeit | Rechnung · bedingt · Ein zugeteilter Platz zählt nur bei erreichbarer Öffnung. | Der Platz wurde nach Ablehnung anderweitig vergeben. Gültige Reservierung, Wege und tatsächliche Öffnung je Tag schneiden. | Rechenregel · [P04K](../p04/betreuung.md) [P08](../p08/README.md) · Gültigkeit der Reservierung unbekannt. |
| **K10** · Ausfallfenster → Nutzbares Fenster (Z → A) · Kind, Minuten je Wochentag · Verfügbarkeit | Rechnung · geringer · Ausgefallene Zeiten reduzieren die verfügbaren Minuten. | Ersatz am selben Tag fängt den Ausfall auf. Öffnung abzüglich Ausfall mit erreichbarem Ersatz vereinigen. | Rechenregel · [P04K](../p04/betreuung.md) [Q38](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/1730-unerwartete-kita-schliessungen-gehen-mit-verstaerkten-zweifeln-an-der-qualitaet-einher.html?cHash=8a9c12371ef218bdb32d51da8d8ebabc&no_cache=1&print=1) · Ersatzzeiten nicht vollständig bekannt. |
| **K11** · Nutzbares Fenster → Zeitlücke (A → H) · Kind, ungedeckte Minuten je Woche · Zeitbilanz | Rechnung · geringer · Mehr Überlappung mit dem Bedarf verkleinert die Lücke. | Öffnung liegt außerhalb der Bedarfszeiten. Tagesfenster bei gleicher Wochensumme verschieben und die Differenz prüfen. | Rechenregel · [P04K](../p04/betreuung.md) [P03](../p03/README.md) · Keine gemeinsamen Tagesverläufe. |
| **K12** · Einführung der Regel → Zeitlücke (T → H) · Kind, ungedeckte Minuten je Woche · Zeitbilanz | Gesamt · offen · Das zusätzliche Angebot kann die mittlere Lücke auch bei Ablehnungen verändern. | Orte mit steigender Versorgung beginnen früher. Vergleich nur mit noch nicht angekündigten Gebieten und Scheinzeitpunkt aus P04. | Hypothese · [P04K](../p04/betreuung.md) [Q17](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/angebote-der-kindertagesbetreuung-weiter-ausbauen.html) · Zeitlich gestaffelter Vergleich fehlt. |
| **K13** · Nutzbares Fenster → Anwesenheit (A → H) · Kind, genutzte Minuten je Woche · Anwesenheit | Mechanismus · offen · Passende Zeiten ermöglichen längere Anwesenheit. | Familien nutzen freiwillig kürzere Zeiten. Zuteilung, tatsächliche Verfügbarkeit und Anwesenheit getrennt vergleichen. | Hypothese · [P04K](../p04/betreuung.md) [Q17](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/angebote-der-kindertagesbetreuung-weiter-ausbauen.html) · Individuelle Nutzung ungeklärt. |
| **K14** · Zeitlücke → Unbezahlte Hilfe (H → H2) · Helfende Person, Minuten je Woche · Zeitverwendung | Drittwirkung · höher · Ungedeckte Zeiten können zusätzliche Hilfe durch Angehörige auslösen. | Hilfe wird nur auf einen anderen Tag verlagert. Gleiche Helfende über volle Wochen verfolgen und parallele Hilfe je Person nur einmal zählen. | Studienhinweis · [Q19](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Zeitverwendung/Tabellen/erwerbsarbeit-unbezahlte-arbeit-geschlecht-zve.html?nn=210184) [Hilfestudie](https://doi.org/10.1111/spol.13067) [P03](../p03/README.md) · Zuordnung von Kind und Helfenden fehlt. |
| **K15** · Zeitlücke → Bezahlte Zeit (H → M) · Job eines Elternteils, Minuten je Monat · Arbeitszeit | Mechanismus · geringer · Größere Lücken begrenzen spätere bezahlte Zeit. | Der Arbeitgeber bietet unabhängig davon keine längere Schicht an. Stellenangebot, Arbeitswünsche und bezahlte Monate nach der Zielwoche prüfen. | Hypothese · [P03](../p03/README.md) [Q27](https://www.diw.de/de/diw_01.c.785966.de/publikationen/externe_referierte_aufsaetze/2020_0002/the_impact_of_publicly_funded_childcare_on__parental_well___being__evidence_from__cut___off_rules.html) · Keine gemeinsame Arbeits- und Betreuungsreihe. |
| **K16** · Bezahlte Zeit → Budget nach Fixkosten (M → G) · Haushalt, Cent je Monat · Haushaltsbudget | Mechanismus · offen · Mehr bezahlte Zeit verändert über den Verdienst den Spielraum. | Wege, Gebühren und geringere Transfers gleichen den Zuwachs aus. Budget über alle Jobs mit Kosten vor und nach Stundenwechsel vergleichen. | Hypothese · [P03](../p03/README.md) [Q46](https://www.ifo.de/DocDL/ifo_Forschungsbericht_145_Transferentzug.pdf#page=13) · Monatsbudget nicht vollständig verknüpft. |
| **K17** · Zeitlücke → Planbarkeit (H → F) · Elternteil, Befragungsitem · Sozialerhebung | Mechanismus · geringer · Eine größere Lücke erschwert verlässliche Planung. | Flexible Arbeitszeiten gleichen die Lücke aus. Planänderungen nach Lücken erfragen und frühere Flexibilität prüfen. | Hypothese · [P04K](../p04/betreuung.md) [Q17](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/angebote-der-kindertagesbetreuung-weiter-ausbauen.html) · Instrument zur Planbarkeit offen. |
| **K18** · Planbarkeit → Lebenszufriedenheit (F → W) · Elternteil, Punkte von 0 bis 10 · Sozialerhebung | Mechanismus · höher · Mehr Planbarkeit kann Eltern entlasten. | Veränderte Partnerschaft oder Arbeitsbedingungen wirken gleichzeitig. Planbarkeit und spätere Zufriedenheit derselben Eltern getrennt messen. | Hypothese · [Q27](https://www.diw.de/de/diw_01.c.785966.de/publikationen/externe_referierte_aufsaetze/2020_0002/the_impact_of_publicly_funded_childcare_on__parental_well___being__evidence_from__cut___off_rules.html) [Q20](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf#page=174) · Vermittlung nicht identifiziert. |
| **K19** · Budget nach Fixkosten → Lebenszufriedenheit (G → W) · Elternteil, Punkte von 0 bis 10 · Sozialerhebung | Mechanismus · offen · Mehr Spielraum kann die Zufriedenheit verändern. | Die gewonnene Zeit ist wichtiger als der Verdienst. Zeitbudget und Geldentwicklung separat prüfen, keine Zerlegung aus Korrelationen. | Hypothese · [Q20](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf#page=174) [Q27](https://www.diw.de/de/diw_01.c.785966.de/publikationen/externe_referierte_aufsaetze/2020_0002/the_impact_of_publicly_funded_childcare_on__parental_well___being__evidence_from__cut___off_rules.html) · Abgrenzung zur Planbarkeit ungeprüft. |
| **K20** · Einführung der Regel → Lebenszufriedenheit (T → W) · Elternteil, Punkte von 0 bis 10 · Sozialerhebung | Gesamt · offen · Das Angebot kann die Lebenszufriedenheit der Eltern verändern. | Neue Gebühren oder Familienhilfen treten gleichzeitig in Kraft. Parallelmaßnahmen und Vortrends je Gebiet prüfen, Ablehnungen im Nenner behalten. | Studienhinweis · [Q27](https://www.diw.de/de/diw_01.c.785966.de/publikationen/externe_referierte_aufsaetze/2020_0002/the_impact_of_publicly_funded_childcare_on__parental_well___being__evidence_from__cut___off_rules.html) [P04K](../p04/betreuung.md) · Zugangsstudie und neue Zeitfenster sind verschieden. |
| **K21** · Anwesenheit → Entwicklung des Kindes (H → E) · Kind, altersbezogene Skala · Kindesentwicklung | Mechanismus · offen · Geänderte Anwesenheitsdauer verändert Lern- und Betreuungszeit. | Andere Qualität oder familiäre Förderung erklärt den Unterschied. Nur zeitlich passende Kohorten vergleichen und Ausgangsentwicklung sowie Qualität erfassen. | Studienhinweis · [Q39](https://www.sciencedirect.com/science/article/pii/S0927537118301106) [P03](../p03/README.md) · Nutzung selbstselektiert, Instrument offen. |
| **K22** · Einführung der Regel → Entwicklung des Kindes (T → E) · Kind, altersbezogene Skala · Kindesentwicklung | Gesamt · offen · Verlässlichere Betreuung kann Entwicklungsverläufe verändern. | Regionale Programme und Alterszusammensetzung unterscheiden sich. Altersgerechte Messung und eigenständigen Vergleich des Angebots prüfen. | Hypothese · [Q39](https://www.sciencedirect.com/science/article/pii/S0927537118301106) [P04K](../p04/betreuung.md) · Andere Intervention und Zielgruppe. |
| **K23** · Platzverlust im Nachbarort → Spätere Vergaberunde (Z → N) · Gebiet, Wartelistenplätze · Vergabe | Rückwirkung · höher · Entfallene Plätze verlängern die Warteliste der folgenden Runde. | Eine Wanderungsbewegung erhöht Anmeldungen. Neue und wiederholte Anmeldungen getrennt mit Platzabgängen abgleichen. | Hypothese · [P04K](../p04/betreuung.md) [P08](../p08/README.md) · Kein gebietsübergreifender Verlauf. |
| **K24** · Personal vor Ausbau → Gruppenqualität (B → Z) · Gruppe, beobachtete Interaktionsqualität · Qualität | Störung · offen · Die vorherige Besetzung prägt die Qualität der Interaktionen. | Unterschiedliche Ausbildung der Beschäftigten erklärt die Unterschiede. Vorab erfasste Qualifikation, Besetzungsgrad und unabhängige Beobachtung abgleichen. | Hypothese · [Q18](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Kindertagesbetreuung/Publikationen/Downloads-Kindertagesbetreuung/kindertageseinrichtungen-personalschluessel-5225409209004.pdf?__blob=publicationFile#page=5) [Q38](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/1730-unerwartete-kita-schliessungen-gehen-mit-verstaerkten-zweifeln-an-der-qualitaet-einher.html?cHash=8a9c12371ef218bdb32d51da8d8ebabc&no_cache=1&print=1) · Elternurteil allein misst keine Interaktion. |
| **K25** · Gruppenqualität → Entwicklung des Kindes (Z → E) · Kind, altersbezogene Skala · Kindesentwicklung | Mechanismus · offen · Die Interaktion kann die Entwicklung unabhängig von der Dauer prägen. | Vorherige Unterschiede zwischen Kindern erklären den Befund. Vorentwicklung, Altersgruppe und unabhängige Qualitätsmessung prüfen. | Hypothese · [Q39](https://www.sciencedirect.com/science/article/pii/S0927537118301106) [P03](../p03/README.md) · Qualität und Entwicklung nicht gemeinsam beobachtet. |
| **K26** · Neue Schicht → Gruppenqualität (D → Z) · Gruppe, beobachtete Interaktionsqualität · Qualität | Mechanismus · offen · Eine neue Schicht kann die Gruppenzusammensetzung und Zuwendung verändern. | Die Umstellung betrifft nur die Lage derselben Stunden. Gleiche Gruppen, Betreuungspersonen und Beobachtungssituationen vor und nach Ausbau prüfen. | Hypothese · [Q18](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Soziales/Kindertagesbetreuung/Publikationen/Downloads-Kindertagesbetreuung/kindertageseinrichtungen-personalschluessel-5225409209004.pdf?__blob=publicationFile#page=5) [P08](../p08/README.md) · Keine Beobachtung der Interaktionen. |
