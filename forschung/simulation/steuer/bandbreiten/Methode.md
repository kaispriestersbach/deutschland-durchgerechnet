# Wie die Bandbreiten entstehen

**Deutschland durchgerechnet · Fünfter Steuerlauf · Modelljahr 2025 · 23. Dezember 2026**

## Vergleich auf derselben Bevölkerung

Der vierte Lauf liefert 20.097 synthetische Profile. Sie repräsentieren 49,108 Millionen Kernfamilien einschließlich Alleinstehender mit 83,513 Millionen Personen. Wir prüfen die [52 Kalibrierungsziele](ergebnisse/kalibrierung.csv), die Verknüpfung zu den Haushalten und die 13 oberen Steuerklassen erneut. Verteilung, Vermögenszuordnung, Ausgangseinkommen und Gewichte bleiben gleich. Wir berechnen den Ausgangsstand aller sieben Parteien neu und prüfen ihn gegen die gespeicherten Werte aus Lauf 4.

Für die Zehntel zählen Personen nach dem bedarfsgewichteten verfügbaren Einkommen ihrer Kernfamilie vor der Reform. An den Grenzen teilen wir die Gewichte. Jede Rechnung vergleicht dieselben Menschen. Die ausgewiesenen Eurobeträge sind Jahresmittel **je Kernfamilie** in der Gruppe. Das oberste Zehntel umfasst rund 4,209 Millionen dieser Einheiten. Das Ausgangsnetto beträgt dort 131.827 € gegenüber 125.014 € beim ifo, insgesamt 43.640 € gegenüber 44.630 €.

Wir rechnen jeden Fall mit allen Regeln des jeweiligen Steuer- und Transferpakets neu. Dazu gehören die Veranlagung, die Beitragslast, die Anrechnung anderer Leistungen, ihr Vorrang und die geschätzte Inanspruchnahme. Die Parameter für Anträge bleiben fest. Ändert sich der Anspruch, kann sich die Bezugswahrscheinlichkeit ändern. Bei der Hauptrechnung prüfen wir die Verteilung mit der Aufteilung der Gewichte nach Bezug zusätzlich gegen die mittleren Zahlungsströme.

Alle 119 statischen Referenzwerte und die zugehörigen Ausgangseinkommen wurden mit der Studie abgeglichen. Sie stammen aus den [Tabellen 3 bis 9 von Blömer et al. beim ifo](https://www.ifo.de/DocDL/sd-2025-digital-02-bloemer-etal-bundestagswahl-2025-wahlprogramme-ZEIT.pdf). Wir nutzen veröffentlichte Annahmen zum Vergleich und lesen die Ergebnistabellen erst nach der Simulation ein. Kein Gewicht und kein Parameter wird auf die Abstände zum ifo optimiert. Der Abstand ist die Differenz der Änderungen gegenüber dem jeweiligen Ausgangsrecht. Die [Bilanz](ergebnisse/bilanz.csv) mittelt die Beträge der Abstände gleichgewichtet über die angegebenen Vergleichszellen. Die 119 Zellen umfassen 7 Parteien mit je einem Gesamtwert, 10 Zehnteln und 6 Familientypen. Diese Gruppen überschneiden sich.

## Auswahl der Varianten

Explizite Festlegungen der endgültigen Programme haben Vorrang. Offene Details werden durch veröffentlichte Rechenbeispiele, verwandte Vorschläge oder als solche ausgewiesene Modellannahmen konkretisiert. Für jede Partei wird eine Hauptregel festgelegt. Sie muss weder mittig in der Spanne liegen noch dem ifo am nächsten kommen. Der bisherige Nachbau der Studienregeln bleibt zur Erklärung von Differenzen separat erhalten, einschließlich der früheren Beitragsrechnung.

Die [Bandbreiten](ergebnisse/bandbreiten.csv) enthalten 29 Pakete einschließlich der sieben Hauptrechnungen. Vier zusätzliche Gegenproben stehen in den [Szenarien](ergebnisse/szenarien.csv) unter `probe`. Über alle Gruppen ergeben sich 561 Rechnungen auf Gruppenebene. Wir nehmen für jede Partei und Gruppe Minimum und Maximum der **ganzen Gruppenmittel** über `haupt` und `band`. Ein Wechsel des Pakets je Einzelfall würde die Spanne künstlich vergrößern. Die Endpunkte können in verschiedenen Gruppen zu verschiedenen Paketen gehören. `von` und `bis` nennen je ein solches Paket. Bei Gleichstand zählt das erste. Für die Spanne der Abstände ziehen wir an beiden Enden denselben ifo-Wert ab.

`ifo_im_band` prüft nur die Lage zwischen den beiden Extremen. `kleinster_betrag` und `naechste` beschreiben den kleinsten tatsächlich erreichten absoluten Abstand und die zugehörige Variante. `naeher` ist der alte absolute Abstand abzüglich des neuen. In den Szenarien beziehen sich `delta` und die zwölf Teilbeträge auf die bisherige Hauptrechnung. Die Spalten `mit_proben_min` und `mit_proben_max` beziehen die Gegenproben ergänzend ein.

Die Auswahl gibt die Sensitivität gegenüber bestimmten Regeln wieder. Sie enthält weder alle denkbaren Umsetzungen noch die Unsicherheit über die Bevölkerung, Inanspruchnahme oder Verhaltensänderungen. Ihre Breite ist kein Maß für die Qualität eines Parteiprogramms. Für die übrigen vier Parteien untersuchen wir jeweils nur einen Mechanismus.

## Die Linke · neun Kombinationen und zwei Gegenproben

Der [Tarif im Endprogramm](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=11) enthält einen Grundfreibetrag von 16.800 €, 53 % ab 85.000 €, 60 % ab 250.000 € und 75 % ab einer Million. Das [Kindergeld](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=16) von 350 € monatlich mindert den Bürgergeldanspruch im Modell nicht. Diese Regeln bleiben in allen Varianten gleich. 70.000 € als frühere Schwelle und eine Anrechnung des Kindergelds dienen im bisherigen Nachbau nur dem Studienvergleich.

### Verlauf der Grenzsteuersätze

Wir integrieren die stückweise linear ansteigenden Grenzsteuersätze. Der Eingangssatz beträgt im Modell 14 %. Die Zwischenstufe bis zum ersten Spitzensteuersatz ist offen.

| Kurve | Annahme | Begründung |
|---|---|---|
| zonen · Hauptlauf | 23,97 % bei 22.147 € | Fortschreibung der bereits verwendeten Zweizonenform bei verschobenem Grundfreibetrag |
| paar | 19,47 % bei 22.147 € | Anpassung allein an die Einkommensteuer eines veröffentlichten Paarbeispiels bei hälftiger Krankenversicherung |
| linear | Durchgehende Gerade bis 53 % | Einfachster Verlauf ohne zusätzliche Zwischenstufe |

Wir verwenden die [Familienbeispiele der Partei, S. 3–4](https://www.die-linke.de/fileadmin/user_upload/Entlastungspaket_2025.pdf#page=3). Für das Paar mit zusammen 7.591 € Monatsbrutto übernehmen wir die gleiche Lohnaufteilung aus Fußnote 1. Wir modellieren eine Ehe und Kinder von sechs und zehn Jahren. Wir setzen keine weiteren Betreuungskosten an. Bei 6,65 % Versichertenanteil suchen wir in Schritten von 0,01 Prozentpunkten zwischen 14 und 23,97 % den Zwischenwert mit der kleinsten Abweichung zur Einkommensteuerentlastung von 3.438 €. Bei Gleichstand gilt der niedrigste Wert.

Das [Ergebnis](ergebnisse/beispiele.csv) trifft die 3.438 € bei 19,47 %. Die getrennte Prüfung für eine alleinerziehende Person mit 3.689 € Monatsbrutto und zwei vierjährigen Kindern ergibt dann einschließlich Gutschrift 2.404 € gegenüber 1.478 € im Beispiel. Die Sozialbeiträge sinken um 1.731 € bzw. 841 € gegenüber 1.728 € und 840 € Krankenversicherungsentlastung im Beispiel. Bei diesen Löhnen ändern sich die anderen Beitragsteile im Modell nicht wesentlich. Die vereinfachten Familienmerkmale und Abzüge lassen den Tarif nicht eindeutig erkennen. Deshalb bleibt die bisherige Kurve der Hauptfall. Ein Single mit 7.000 € Monatsbrutto dient der Orientierung ohne vorgegebenen Zielwert.

### Aufteilung der Krankenversicherung

Die [Endfassung zur Versicherung](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=18) sieht 13,3 % ohne Beitragsgrenze und einen erweiterten Einkommensbegriff vor. Im bisherigen Modell ergaben zwei Versichertenanteile von je 6,35 % bei Selbständigen nur 12,7 %. Lauf 5 setzt bei Personen mit Gewinn die **vollen 13,3 %** auf die eigene Beitragsbasis einschließlich der dort bereits erfassten Kapitalerträge an. Die Pflegebeiträge bleiben unverändert. Wir rechnen den Vorsorgeabzug neu. Diese Korrektur ist der einzige Wechsel im Hauptpaket der Linken.

Für jede Kurve untersuchen wir [drei Aufteilungen](ergebnisse/kv.csv). Versicherte zahlen den ersten Anteil auf Löhne und Renten sowie auf Kapital außerhalb der Basis Selbständiger. Der zweite Anteil entfällt auf Arbeitgeber bzw. bei Renten auf den Rententräger. Zahlungen zwischen Sozialkassen werden im Gesamtkonto konsolidiert.

- **6,35 / 6,95 %** bleiben wie in der bisherigen Modellierung gemäß der vom [ifo berichteten Auskunft](https://www.ifo.de/DocDL/sd-2025-digital-02-bloemer-etal-bundestagswahl-2025-wahlprogramme-ZEIT.pdf#page=9) der Hauptfall.
- **6,65 / 6,65 %** teilen den Satz je Beschäftigungsverhältnis hälftig und kommen den beiden Beitragsbeispielen nahe.
- **6,57 / 6,73 %** gleichen die Summen auf beiden Seiten näherungsweise aus. In Anlehnung an die [Diskussion der globalen Parität](https://www.dielinkebt.de/fileadmin/user_upload/PDF_Dokumente/2021/210628_Einfu__hrung_einer_Solidarischen_Gesundheits-_und_Pflegeversicheru...__ohne_k.pdf#page=28) setzen wir für Löhne und Renten B = 2.343,65 Mrd. € und für das zusätzlich erfasste Kapital C = 59,49 Mrd. € ein. Aus s × (B + C) = (13,3 % − s) × B folgt s = 13,3 % × B / (2B + C). Wir runden auf einen Basispunkt. Der verbleibende Unterschied beträgt 0,16 Mrd. €. Die eigene Basis Selbständiger von 456,91 Mrd. € steht separat. Das ist eine Aufteilungsrechnung ohne Prognose des Finanzbedarfs der Kassen.

Zwei Gegenproben ändern nur das Hauptpaket. Einmal lassen wir Kapital aus Kranken- und Pflegeversicherung heraus, um dessen Einfluss einzugrenzen. Einmal erheben wir entsprechend einer weitgehenden Auslegung der [Erwerbstätigenversicherung](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=15) auf alle Gewinne 18,6 % zusätzlichen Rentenbeitrag bis 193.200 € jährlich mit Vorsorgeabzug. Der Belastungstest setzt keine schon gezahlten Beiträge und keinen Zuschuss voraus. Bestehende Versorgungswerke und spätere Ansprüche sind unbekannt. Die erste Probe weicht vom umfassenden Einkommensbegriff ab, die zweite kann vorhandene Absicherung doppelt erfassen.

## AfD · sechs Kombinationen und zwei Gegenproben

Das [Programm](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=149) nennt Familiensplitting und eine Erhöhung des Kinderfreibetrags. Die Höhe und das Zusammenwirken sind offen. Wir teilen das zu versteuernde Einkommen für das Splitting unter Einschluss der Minderjährigen nach Köpfen auf. Die drei Familienvarianten umfassen Splitting allein als Untergrenze, 9.600 € bisherigen Freibetrag sowie **12.000 € je Kind mit Günstigerprüfung** im Hauptfall. Bei einem Elternteil gelten der halbe Freibetrag und die entsprechende Kindergeldzurechnung. Die Prüfung lässt den höheren Vorteil aus Kindergeld und steuerlicher Entlastung wirken.

Die 12.000 € stammen aus [BT-Drs. 20/13356, Punkt 8](https://dserver.bundestag.de/btd/20/133/2013356.pdf#page=6). Die Drucksache sieht in einem anderen Konzept keine Verrechnung mit dem Kindergeld vor. Den Betrag und die Günstigerprüfung zu kombinieren ist eine Modellannahme. Die vollständige Kumulation mit Kindergeld und Kopfsplitting rechnen wir bei beiden Tarifen nur als Gegenprobe.

Der Hauptlauf verschiebt den Tarif mit einem Grundfreibetrag von 15.000 € und belässt die Grenzsteuersätze. Das [Programm zu Steuersenkungen und Abschreibungen](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=57) nennt keinen einheitlichen Abschlag. Die zweite Tarifvariante senkt wie in der Studie die positiven Grenzsteuersätze um jeweils einen Prozentpunkt. Einschränkungen bei Abschreibungen sind nicht beziffert. Wohngeld neben Grundsicherung im Alter aus einem separaten Antrag bleibt dem bisherigen Studiennachbau vorbehalten.

## BSW · fünf Varianten

Das [Programm](https://bsw-vg.de/wp-content/themes/bsw/assets/downloads/BSW%20Wahlprogramm%202025.pdf#page=32) strebt eine gleichwertige Entlastung pro Kind an, lässt den Betrag offen. Wir setzen ein einheitliches Kindergeld ohne weiteren Kinderfreibetrag an. Die Untergrenze von 255 € pro Monat schreibt den bisherigen Betrag fort. Der Hauptwert von **360 €** ergibt sich aus 9.600 € × 45 % / 12 ohne Solidaritätszuschlag auf diesen Vergleichsbetrag. Der Solidaritätszuschlag im übrigen Modell bleibt bestehen. 379 € entsprechen der höheren Annahme des ifo. Bei beiden erhöhten Beträgen rechnen wir mit proportional angehobenem Mindestunterhalt wie im Hauptlauf und alternativ mit unverändertem Mindestunterhalt. Bei 255 € fallen beide Regeln zusammen.

## Weitere neun Pakete für vier Parteien

| Partei | Hauptrechnung wie in Lauf 4 | Alternative |
|---|---|---|
| [CDU/CSU](https://www.cdu.de/app/uploads/2025/01/km_btw_2025_wahlprogramm_langfassung_ansicht.pdf#page=31) | Vermögenskarenz beim Bürgergeld entfällt | Bisherige Karenz im Übergang beibehalten |
| [FDP](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=20) | Integration von Wohngeld und Kinderzuschlag für Erwerbsfähige | Getrennte Leistungen mit Vorrangprüfung |
| [Grüne](https://cms.gruene.de/uploads/assets/Gruenes-Bundestagswahlprogramm-2025.pdf#page=94) | Keine zusätzlichen Beiträge auf Kapital | Versichertenanteil für Kranken- und Pflegeversicherung oberhalb von 1.000 oder 6.672 € Kapitalertrag im Jahr bis zur Beitragsgrenze |
| [SPD](https://www.spd.de/fileadmin/Dokumente/Beschluesse/Programm/2025_SPD_Regierungsprogramm.pdf#page=14) | Übergang mit 650 € monatlicher Minijobgrenze | Umwandlung in regulär versicherte Beschäftigung außer bei Rente und Ausbildung |

Die Alternativen konkretisieren Übergänge oder offene Beträge. Die Schwellen bei Kapital sind eigene Vergleichswerte. In allen Varianten gelten die übrigen Parteiregeln fort.

## Reproduktion

[Rechenweg der Referenz](../Methode.md) · [Leistungsbezug](../bezug/Methode.md) · [Bevölkerung](../ueberleitung/Methode.md) · [Einzelregeln aus Lauf 4](../lesarten/Methode.md) · [Berechnung des Tarifs und der Beitragsaufteilung](linke.py) · [Szenarien](modell.py) · [Prüfung und Ausgaben](pruefen.py) · [Kontrolltests](../../../test_steuer_bandbreiten.py)
