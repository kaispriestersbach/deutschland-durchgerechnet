# G3 · Wer gewinnt eine Stunde und wie lässt sich das Erleben prüfen?

[Auftrag #28](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/28) · [Neun Messblätter mit Wortlaut](instrumente.json) · [Tagesplan](tag.json) · [Zeitrechnung](zeit.py) · [Prüfer](pruefen.py) · [Gegenproben](../test_g3.py)

**Technischer Prüfstand G3.1 vom 20.12.2026.** Die Großmutter kann eine Stunde gewinnen, weil die Mutter sie übernimmt oder die Kita länger öffnet. Nur im zweiten Fall sinkt hier die gesamte private Betreuungszeit der beiden Personen. Ob sie sich weniger unter Druck fühlen, braucht eine eigene Befragung. Keine der sozialen Wirkungen ist freigegeben. Die unabhängige fachliche Prüfung steht aus.

## 1 · Modelltag mit zwei Personen und zwei Kindern

Der [P07-Tag](../../forschung/p07/README.md) beginnt am Montag, 6. Juli 2026 um 04:00 Uhr in Berlin und endet am Folgetag um 04:00 Uhr. Im [Tagebuch](tag.json) stehen Uhrzeiten als Minuten seit Mitternacht. 0 bis 240 gehören zum Dienstag. Der Anfang eines Fensters zählt mit, das Ende ist ausgeschlossen. Pro Person und Variante sind die sechs Haupttätigkeiten lückenlos und überschneidungsfrei. Tage mit Zeitumstellung werden in dieser Probe zurückgewiesen.

| Person · Variante | Erwerb Z1 | Wege Z2 | Sorge Z3 | Schlaf Z4 | Freie Zeit Z5 | Übriges Z6 | Hauptminuten | Nebenbei Sorge |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mutter · Basis | 300 | 60 | 180 | 480 | 240 | 180 | 1.440 | 30 |
| Mutter · Wechsel | 300 | 60 | 240 | 480 | 180 | 180 | 1.440 | 30 |
| Mutter · Kita | 300 | 60 | 180 | 480 | 240 | 180 | 1.440 | 30 |
| Großmutter · Basis | 0 | 0 | 60 | 480 | 540 | 360 | 1.440 | 0 |
| Großmutter · Wechsel | 0 | 0 | 0 | 480 | 600 | 360 | 1.440 | 0 |
| Großmutter · Kita | 0 | 0 | 0 | 480 | 600 | 360 | 1.440 | 0 |

**Kind- und Personenminuten.** Kind 1 braucht Betreuung von 14 bis 15 Uhr, Kind 2 von 14:15 bis 15 Uhr. Das ergibt 60 + 45 = 105 Kindminuten. Eine Person deckt die überlappenden Fenster in 60 Minuten ab. Nur für diese Stunde wird die formelle Lücke geprüft.

| Variante | Betreuung im Fenster | Formelle Lücke Kind 1 / 2 | Private Personenminuten | Änderung der freien Zeit zur Basis |
|---|---|---:|---:|---|
| Basis | Großmutter | 60 / 45 | 60 | Referenz |
| Wechsel | Mutter | 60 / 45 | 60 | Mutter −60, Großmutter +60 |
| Kita | angenommener besetzter Platz für beide | 0 / 0 | 0 | Mutter 0, Großmutter +60 |

Bei beiden privaten Varianten ist mit der angenommenen Hilfe die Restlücke für beide Kinder null. Die Hilfe verändert die formelle Lücke nicht. In der Kitavariante bleibt der Personalaufwand der Einrichtung offen. Eine Entlastung des ganzen Systems ist daraus nicht ableitbar.

**Parallelität.** Die Mutter betreut zusätzlich von 17 bis 17:30 Uhr neben einer anderen Haupttätigkeit. Ihre Sorgezeit einschließlich dieser Aufsicht beträgt in der Basis 210 Minuten, beim Wechsel 270 und in der Kitavariante 210 Minuten. Die 30 Minuten bleiben Teil des bereits erfassten Tages. Mehrfach gemeldete Nebenfenster werden vereinigt. Dieselbe Sorge zugleich als Haupt- und Nebentätigkeit sperrt den Tag. Die Verwendung frei werdender Zeit als Z5 ist hier eine explizite Annahme. Der Plan sagt nichts über zusätzliche Erwerbsstunden.

**Teilhabe.** Die getrennte 28-Tage-Probe verzeichnet Vor-Ort-Aktivitäten an Tag 1 und 2 sowie digitale Aktivitäten an Tag 2 und 3. Tag 4 fehlt vor Ort. An den übrigen Tagen gibt es keine weiteren Einträge mit Teilnahme. Daraus folgen drei bis vier verschiedene Teilnahmetage. Tag 2 zählt für die Vereinigung einmal. Eine zusätzlich gewonnene Stunde erzeugt keinen automatischen Teilnahmetag.

## 2 · Messfragen und Grenzen der Vergleichbarkeit

Die [Messblätter](instrumente.json) enthalten den Wortlaut, die konkrete Fundstelle, Welle, Population, Bezugsdauer, Ausfallbehandlung, Auswertung und Grenzen für jede Dimension. Originalfragen, einzelne Fragenstämme und eigene Entwürfe sind gekennzeichnet. Die JSON-Ausgabe ergänzt bei acht Karten die [P07-Vorgaben](../../forschung/p07/messblaetter.json). SCP3 ist ein zusätzlicher Vorschlag. Keines der Instrumente wird hier an Personen eingesetzt.

| Kennung | Was die Antwort beschreibt | Quelle und Grenze |
|---|---|---|
| Z3 | Sorge als Haupttätigkeit und parallele Aufsicht | Eigener Entwurf für einen Tag. [Q19](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Zeitverwendung/Tabellen/erwerbsarbeit-unbezahlte-arbeit-geschlecht-zve.html?nn=210184) liefert eine Wochenstatistik. |
| L3 | Beruflicher Zeitdruck durch Arbeitsaufkommen | [SOEP 2021, F83.7](https://www.diw.de/documents/publikationen/73/diw_01.c.866868.de/diw_ssp1195.pdf#page=26), [technische Zuordnung plb0607](https://www.diw.de/documents/publikationen/73/diw_01.c.882549.de/diw_ssp1276.pdf#page=59). Privater Zeitdruck bleibt offen. |
| S1 | Gegenwärtige allgemeine Lebenszufriedenheit | [Q20, SOEP 2023, F214](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf#page=174), gültige Null. F215 fragt nach der Zukunft. |
| S5 | Häufigkeit von Einsamkeit in vier Wochen | [SCP 2021, Teil 2, F2](https://fgz-risc-data.de/f/e/source/Datenportal/Documentation%20SCP%20W1/Supplement/SCP_W1_PAPI_T2_AP_de.pdf#page=8). Umfang des Bekanntenkreises und Einsamkeit separat prüfen. |
| S3 | Depressive Symptomatik über zwei Wochen | [GEDA-Fragebogen, PHQ-8](https://edoc.rki.de/bitstream/handle/176904/8752/JoHM_03_2021_Fragebogen_GEDA_2019_2020_EHIS.pdf#page=5), acht Antworten mit je 0 bis 3 Punkten. Die Schwelle 10 dient hier der Beschreibung einer Befragung. |
| S4 | Vertrauen in die Bundesregierung | [Q22, OECD 2023, Deutschland, Abb. 1](https://www.oecd.org/en/publications/oecd-survey-on-drivers-of-trust-in-public-institutions-2024-results-country-notes_a8004759-en/germany_9f727e4a-en.html), [technischer Anhang](https://www.oecd.org/content/dam/oecd/en/publications/support-materials/2024/07/oecd-survey-on-drivers-of-trust-in-public-institutions-2024-results_eeb36452/2023%20Trust%20Survey%20-%20Technical%20annex.pdf#page=12). Englische Referenzfrage. Der deutsche Feldwortlaut ist offen. |
| SCP3 | Wahrnehmung eines gefährdeten gesellschaftlichen Zusammenhalts | [SCP 2021, Teil 2, F3](https://fgz-risc-data.de/f/e/source/Datenportal/Documentation%20SCP%20W1/Supplement/SCP_W1_PAPI_T2_AP_de.pdf#page=8), zweite Zeile. Stärkere Zustimmung bedeutet größere wahrgenommene Gefährdung. |
| G3 | Tatsächliche freiwillige Teilhabe an einzelnen Tagen | Eigener Tagebuchentwurf für 28 Tage, noch ohne Befragungswelle. |
| G5 | Zugehörigkeit zum Wohnort | Eigener Frageentwurf, nach Umzügen ändert sich der Bezug. |

[Q21, OECD-Leitlinien 2025, Kernmodul Q1](https://www.oecd.org/en/publications/oecd-guidelines-on-measuring-subjective-well-being-2025-update_9203632a-en/full-report/core-and-extended-survey-modules_37f842ef.html) fragt »Overall, how satisfied are you with life as a whole these days?« auf einer Skala von 0 bis 10. Das ist eine Methodenempfehlung. Gleiche Endpunkte wie in Q20 genügen nicht für gemeinsame Mittelwerte. Für sprachliche Varianten, Modus, Reihenfolge und Antwortanker braucht es Verständnistests und möglichst zufällig zugewiesene Brückenstichproben.

[Q23, erster FGZ-Zusammenhaltsbericht, Datengrundlage](https://fgz-risc.de/fileadmin/media/documents/FGZ_Zusammenhaltsbericht_2023.pdf#page=17) beschreibt die erste Befragung der über Melderegister ausgewählten Ankerpersonen. [Abschnitt 3.1](https://fgz-risc.de/fileadmin/media/documents/FGZ_Zusammenhaltsbericht_2023.pdf#page=21) betrachtet die Zusammensetzung sozialer Netzwerke. Diese Struktur, die individuelle Einschätzung SCP3 und die örtliche Zugehörigkeit G5 beantworten verschiedene Fragen. S5 und SCP3 stammen aus dem Fragebogen. Aus dem Bericht wird keine Häufigkeit dieser Antworten abgeleitet.

Vor einem Vergleich je Ausgangsgruppe die Berechtigten, Erreichten, gültig Antwortenden und Ausfallgründe nach Welle, Sprache und Modus ausweisen. Bei Mehrfachitems zusätzlich Struktur, Ladungen und Schwellen prüfen. Die Mindestfallzahlen, zulässigen Abweichungen und Messgleichheit bleiben offen. Ohne diese Nachweise bleibt der Vergleich gesperrt. [P03](../../forschung/p03/README.md) trennt Instrumente von Datenzugang und tatsächlichem Veröffentlichungsdatum. Spätere Fassungen wie SOEP v40, das gebündelte SCP-Paket, die aktualisierte ZVE-Tabelle, Q21 und Q24 gehören nicht in einen Lauf zum 22.02.2025.

## 3 · Welche Beobachtungen liegen vor?

- **Zeit.** [Q19, ZVE 2022, Revision vom 06.06.2025](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Zeitverwendung/Tabellen/erwerbsarbeit-unbezahlte-arbeit-geschlecht-zve.html?nn=210184) berichtet für Personen ab 18 Jahren im Wochenmittel 29 Stunden 18 Minuten unbezahlte Arbeit in der Kategorie weiblich und 20 Stunden 26 Minuten in der Kategorie männlich. In der Tabelle sind auch Hausarbeit und Wege enthalten. Ein Zuschlag für die Modellmutter lässt sich daraus nicht ableiten.
- **Vertrauen.** [Q22, Abbildung 1](https://www.oecd.org/en/publications/oecd-survey-on-drivers-of-trust-in-public-institutions-2024-results-country-notes_a8004759-en/germany_9f727e4a-en.html) meldet für Deutschland 2023 einen Anteil von 36 % in den Antwortstufen 6–10 zur Bundesregierung. Der Nenner für eine eigene Auswertung wäre einschließlich des Umgangs mit unentschiedenen Antworten zu verifizieren.
- **Depressive Symptomatik.** Die [GEDA-Analyse, Tabelle 1](https://edoc.rki.de/items/f741046f-68be-4b6c-951a-0686e7a6b144) vergleicht telefonisch Befragte **ab 15 Jahren**. Von April 2019 bis Januar 2020 waren es 10.220, von April 2020 bis Januar 2021 waren es 11.900. Die Anteilsdifferenz von 7,6 % − 9,2 % ergibt −1,6 Prozentpunkte. Daraus folgt kein individueller Übergang und keine politische Ursache.
- **Methodenwechsel.** [Q24, RKI 2025](https://edoc.rki.de/server/api/core/bitstreams/c92a154a-e29f-4b94-9d22-19090a174904/content) und das [Indikatorenblatt, Abschnitte 7.2–7.3](https://edoc.rki.de/bitstream/handle/176904/13110/GBE%20-%20Indikatorenbl%C3%A4tter_Methodeneffekte_JHealthMonit_2025_4-1.pdf?isAllowed=y&sequence=1#page=77) illustrieren einen eigenen Vergleich für Erwachsene. GEDA 2023 und das RKI-Panel 2024 liegen mit 14,6 % und 21,2 % um 6,6 Prozentpunkte auseinander. Für den Wechsel von Telefon zu registerbasierter schriftlicher Befragung schätzt das RKI 4,2 Prozentpunkte Unterschied mit einem 95-%-Intervall von 2,6 bis 5,9. Die Subtraktion ergibt rechnerisch 2,4 Prozentpunkte. Die Unsicherheit beider Prävalenzen und der Methodenschätzung lässt den Trend offen. Diese Korrektur lässt sich nicht pauschal auf andere Gruppen oder Studien übertragen.

## 4 · Historischer Befund und Übertragungsentscheidung

**Historische Studie.** [Schmitz, Tabellen 3 und 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7113341/) untersucht den durch Altersstichtage ausgelösten Eintritt in Betreuung. [F3](../f3/README.md) berechnet für die lokalen Teilnahmeeffekte ohne Zusatzkontrollen näherungsweise 95-%-Intervalle aus den jeweils berichteten Standardfehlern. Mütter liegen bei +0,528 Punkten mit 0,093 bis 0,963. Für zusammenlebende Partner beträgt die Schätzung +0,221 Punkte mit −0,206 bis 0,648. Die Schätzung für Väter ist unsicher. Ein Unterschied der Elternteile ist damit nicht belegt.

**Prüfpfad K20 zu S1.** Die Fragen an eine unabhängige Fachperson stehen in der folgenden Tabelle. Diese Vorlage enthält keine abgegebenen Voten.

| Schritt | Sollprüfung und derzeitige Grenze |
|---|---|
| Messfrage | Gegenwärtige Zufriedenheit aus Q20 am Ausgangspunkt vor Ankündigung und zwölf Monate nach Angebotsstart identisch erheben. Erwerbsdruck und depressive Symptomatik separat messen. |
| Eingriff und Gegenwelt | Zusatzangebot 14–15 Uhr für die Ausgangskinder gegenüber fortgeführter alter Vergabe. Erreichbarkeit, tatsächliche Besetzung, Ablehnung und Ausfall belegen. Auch Familien ohne Annahme bleiben im Nenner. |
| Vergleich | Nach [P04](../../forschung/p04/betreuung.md) noch unbeeinflusste Gebiete mit ähnlichen Vorverläufen suchen. Sortierung, Ankündigungen, zeitgleiche Leistungen, Umzüge und Personalabzug im Umland prüfen. Ohne tragfähige Gegenwelt keine kausale Schätzung. |
| Zeitraum und Mechanismus | Formelle Lücke K1 nach sechs Monaten gesondert messen. Private Hilfe, Zeitdruck, Planbarkeit und Budgetänderungen als mögliche Wege untersuchen. Nach [P06](../../forschung/p06/README.md) den Gesamtweg K20 und Teilwege K18 und K19 nicht addieren. |
| Ausfälle | Die künstliche Probe unten demonstriert, wie eine einzige fehlende Angabe je Gruppe das Vorzeichen offenlassen kann. Die Originaldaten und die Ausfallanalyse fehlen. |
| Übertragung | Mutter, Vater und andere Bezugsperson jeweils mit vorhandener, fehlender und unbekannter Ausgangslücke prüfen. Neun von neun Kombinationen bleiben gesperrt. Teilnahme kann trotz zusätzlicher Stunde unverändert bleiben. Für Angehörige fehlt ein entsprechender Schätzer. Die gemeinsame Unterstützung lässt sich nicht beziffern. |
| Urteil | U dokumentiert vor der Einsicht Interessen, Version und eigene Gegenprobe, danach Geltungsbereich, Abweichungen und Dissens. L entscheidet gesondert. [F5](../f5/README.md) enthält bisher nur technische Vergleiche. |

**Ausfallprobe ohne Wirkungsbehauptung.** Zwei künstliche Gruppen haben je vier Berechtigte. Im Angebot antworten drei Personen mit 8, im Vergleich drei mit 7. Unter den Antwortenden ergibt sich ein Punkt Unterschied. Bei je einer fehlenden Antwort zwischen 0 und 10 liegt der erste Gruppenmittelwert zwischen 6 und 8,5 und der zweite zwischen 5,25 und 7,75. Die Differenz reicht von −1,75 bis +3,25. Das sind mögliche Werte unter fehlenden Antworten. Stichprobenunsicherheit und fehlende Vergleichbarkeit kommen hinzu.

**Freigegebene Wirkungen.** Keine. Weder ein Gesamtindex noch eine Rangfolge wird berechnet. Die unbekannte Wirkung bleibt leer.

## Offline prüfen

Im Projektstamm mit Python ab 3.9 und Zeitzonendaten für Berlin.

```sh
python3 -B pilot/g3/pruefen.py
python3 -B pilot/g3/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_g3.py'
```

`from pilot.g3.pruefen import bericht, pruefe` und `d = pruefe(bericht())` liefern unter `zeit` die Tageskonten und unter `messblaetter` die neun Messfragen. `beobachtungen`, `historische_befunde` und `freigegebene_wirkungen` bleiben getrennt. `pfad` enthält die Teilgruppen und Sperrgründe. Die Wiederholung prüft die gebundenen Fassungen und die konkrete Ausgabe. Eine eigene Erhebung oder externe Begutachtung ist damit nicht verbunden.
