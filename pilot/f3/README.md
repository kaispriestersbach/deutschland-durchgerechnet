# F3 · Was sagt der Kita-Stichtag über die Modellfamilie?

[Auftrag #23](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/23) · [Tabellenwerte](werte.json) · [Rechnung](pruefen.py) · [Tests](../test_f3.py)

**Literaturprüfung vom 20.12.2026.** Bei der Modellmutter kann sich die Betreuungslücke von 600 auf null Minuten verkürzen, obwohl das Kind vorher und nachher in die Kita geht. Die Stichtagsstudie untersucht gerade den Wechsel zur Teilnahme. Aus ihr lässt sich die Veränderung der Lebenszufriedenheit dieser Mutter nicht beziffern. Für alle 36 geprüften Kombinationen bleibt der Wirkungsparameter offen.

## Q27 · Was änderte sich an der Altersgrenze?

[Schmitz, European Journal of Population 36, 171–196](https://pmc.ncbi.nlm.nih.gov/articles/PMC7113341/) beschreibt den ab Januar 1996 eingeführten Anspruch auf öffentlich geförderte Halbtagsbetreuung ab drei Jahren. Bei fehlenden Plätzen konnten Gemeinden vorübergehend feste Eintrittstermine verwenden. Der Beginn des Betreuungsjahres folgte meist dem landes- und jahresspezifischen Schuljahresbeginn zwischen Juli und September. Wer kurz danach drei wurde, musste unter Umständen fast ein Jahr warten. Die örtliche Anwendung war freiwillig und dauerte teils über 1998 hinaus.

**Vergleich.** Für das jüngste Kind der Geburtsjahrgänge 1992 bis 2000 verbindet die Studie Geburtsmonat und -jahr im SOEP v31 mit dem letzten Starttermin im jeweiligen Wohnsitzland. Die Zuordnung vergleicht Kinder beiderseits von 36 Monaten zu diesem Termin. Im Methodentext steht »älter als 36 Monate«. Die genaue Kodierung von Gleichständen und angebrochenen Monaten wäre im Originalcode zu überprüfen. Der geschätzte Sprung ist lokal, die Hauptspezifikation verwendet aber das Altersfenster von null bis sechs Jahren, individuelle feste Effekte und beidseits eigene lineare und quadratische Altersterme.

**Tatsächliche Nutzung.** Im Interview, meist im Frühjahr, wird erhoben, ob das Kind betreut wird. Das Eintrittsdatum fehlt. Der Beginn zum letzten Starttermin ist eine Annahme. Der Stichtag verändert die Wahrscheinlichkeit der Teilnahme, ohne sie festzulegen. Für Mütter gibt es 7.897 Beobachtungen von 1.743 Mutter-Kind-Paaren. Für Väter sind es 6.833 von 1.593 Paaren. Fußnote 10 definiert den Vater als aktuellen, mit der Mutter zusammenlebenden Partner. Fehlende Zielwerte oder wichtige Kovariaten führen zum Ausschluss. Die wiederholten Beobachtungen beider Gruppen ergeben zusammen 14.730, keine entsprechende Zahl unabhängiger Familien.

### Vier getrennte Rechenproben

Tabellen 3 und 4. Die erste Stufe ist der Sprung der Teilnahme in Prozentpunkten. Die beiden nächsten Größen betreffen die allgemeine Lebenszufriedenheit auf einer Skala von 0 bis 10. Das lokale Ergebnis gilt unter den Identifikationsannahmen für Familien, die gerade wegen der Grenze teilnehmen. In [werte.json](werte.json) steht der Standardfehler jeweils an zweiter Stelle im Zahlenpaar.

| Elternteil und Zusatzkontrollen | Teilnahme | Berechtigung | Berechtigung / Anteil | Lokale Teilnahme laut Tabelle | Näherung 95 % für lokale Teilnahme |
|---|---:|---:|---:|---:|---:|
| Mutter ohne | +16,7 | +0,088 | 0,527 | +0,528 | 0,093 bis 0,963 |
| Mutter mit | +16,8 | +0,087 | 0,518 | +0,518 | 0,087 bis 0,949 |
| Vater ohne | +17,1 | +0,038 | 0,222 | +0,221 | −0,206 bis 0,648 |
| Vater mit | +17,3 | +0,039 | 0,225 | +0,223 | −0,200 bis 0,646 |

Der Quotient verwendet den Anteil als Dezimalzahl. Alle vier Ergebnisse sind unter Druckrundung vereinbar. Für Väter mit Kontrollen reicht der Quotient beispielsweise von 0,2219 bis 0,2290. Die Einzelintervalle verwenden jeweils den eigenen robusten Standardfehler und das 97,5-%-Quantil der Standardnormalverteilung. Sie sind unbereinigt für Mehrfachvergleiche. Der Quotientenfehler wird nicht rekonstruiert.

**Abgrenzung zum [ersten Prüfplan](../q27-plan.md).** Die [ursprüngliche Probe](../q27.md) umfasst nur die Spalten 1–3. Hier kommen die Spalten 4–6, regionale Vergleiche und Diagnose nach Kenntnis der Arbeit hinzu. Die Zuordnung folgt Tabellenkopf und Kontrollzeile. Der Hinweis unter beiden Tabellen nennt abweichend die Spalten 3–5. In Tabelle 4 ist zudem die Paarzeile als Mutter-Kind gekennzeichnet. Die Zuordnung folgt dort dem Stichprobentext. Diese Widersprüche bleiben offen.

**Weitere Diagnose.** Tabelle 2 nennt in Spalte 1 für den Teilnahmeeffekt 0,167 bei Standardfehler 0,025. Für die einzelne Restriktion eines Koeffizienten von null ergibt sich (0,167 / 0,025)² = 44,622. Selbst bei Druckrundung liegt dieser Wert zwischen 42,633 und 46,741. Der Begleittext nennt einen robusten F-Wert von 319,09. Ob sich dieser Test auf dieselbe Restriktion bezieht, ist ohne Testbefehl und Varianzschätzung ungeklärt. Die Zahl dient hier nicht als Nachweis der Instrumentstärke.

### Lassen sich die Eltern vergleichen?

Für den lokalen Effekt ohne Zusatzkontrollen ergibt die Differenz der gedruckten Schätzungen 0,528 − 0,221 = 0,307. Mit Standardfehlern a und b und unbekannter Korrelation ρ der Schätzfehler beträgt der rechnerische Standardfehler der Differenz √(a² + b² − 2ρab). Die Rechnung variiert ρ, ohne die Korrelation der Schätzfehler mit der Korrelation der Elternantworten gleichzusetzen.

| Angenommenes ρ | Standardfehler | Differenz ± 1,96 Standardfehler |
|---:|---:|---:|
| −1 | 0,440 | −0,555 bis 1,169 |
| 0 | 0,311 | −0,303 bis 0,917 |
| 0,5 | 0,220 | −0,124 bis 0,738 |
| 1 | 0,004 | 0,299 bis 0,315 |

Die Endpunkte sind mathematische Grenzfälle. Die gemeinsame Stichprobe und Kovarianz sind unbekannt. Die betroffenen Familien können sich zwischen den Gruppen unterscheiden. Es gibt keinen belastbaren Test eines Geschlechterunterschieds und keinen Nachweis eines Nulleffekts bei Vätern. Der Bericht wiederholt die Sensitivität für beide Spezifikationen und die Berechtigung.

### Vergleichbarkeit und Gegenproben

- **Versorgungsengpass.** In Tabelle 2, Spalten 3–6, springt die Nutzung im Westen um 21,2, im Osten um 1,8 Prozentpunkte. Für den Osten reicht die näherungsweise Spanne von −6,43 bis 10,03. Kreise mit geringer bzw. hoher Versorgung zeigen 24,1 bzw. 11,0 Prozentpunkte. Die regionale Versorgung wurde teils interpoliert, Jahre nach 2002 entfielen in diesem Vergleich. Sie misst keinen individuellen Fehlbedarf. Diese Ergebnisse betreffen ausschließlich die erste Stufe.
- **Sortierung und andere Einflüsse.** Geburtenplanung, Umzüge, unterschiedliche kommunale Vergabe, saisonale Erwerbswechsel und zeitgleiche Gebühren- oder Familienhilfen könnten die Vergleichbarkeit beeinträchtigen. Die lokale Deutung setzt einen stetigen sonstigen Verlauf, fehlende präzise Sortierung und keine durch die Berechtigung ausgelösten gegenläufigen Teilnahmeentscheidungen voraus. Schon die Sicherheit einer Zusage könnte das Befinden ohne tatsächliche Teilnahme verändern und so die Ausschlussannahme verletzen.
- **Prüfungen im Artikel.** Laut Robustheitsabschnitt zeigen sich keine statistisch erkennbaren Sprünge bei Alter und Bildung der Mutter, Partnerschaft, Geschwistern und Partnereinkommen. Auch die älteren Kohorten 1986–1991 und eine Scheingrenze links vom Stichtag liefern dort keine signifikanten Sprünge. Engere Fenster mindern die Präzision, die lineare Spezifikation liefert kleinere Schätzer. Die Anhänge A5–A7 und Abbildungen A7–A8 konnten hier nicht separat nachgerechnet werden. Fehlende Signifikanz belegt keine Äquivalenz.

## Q38 · Ausfälle und wahrgenommene Strukturqualität

[DJI-Preprint 1/2026, Abb. 3, S. 20](https://www.dji.de/fileadmin/user_upload/dasdji/publikationen/Broschueren_2026/DJI_Preprint_1-2026_Qualitaetskrise.pdf#page=23) zur [DJI-Meldung](https://www.dji.de/veroeffentlichungen/pressemitteilungen/detailansicht/article/1730-unerwartete-kita-schliessungen-gehen-mit-verstaerkten-zweifeln-an-der-qualitaet-einher.html). Die gewichtete KiBS-Auswertung 2023/24 vergleicht Nutzende mit unterschiedlich langen ungeplanten Schließungen im laufenden Kita-Jahr. Die 8.184 wiederholt Befragten sind die Überlappung beider Wellen. Die einzelnen Zellbesetzungen fehlen hier. Die Standardfehler berücksichtigen Wiederholungen je Personenkennung.

| Quelle und Alter | Keine Schließung | Bis eine Woche | Länger | Kurz bzw. lang minus keine |
|---|---:|---:|---:|---:|
| Krippe, Grafik | +0,41 | +0,09 | −0,49 | −0,32 / −0,90 |
| Krippe, Begleittext | +0,42 | +0,09 | −0,49 | −0,33 / −0,91 |
| Kindergarten, Grafik | +0,21 | −0,23 | −0,83 | −0,44 / −1,04 |

Die Grafik und der Begleittext weichen bei der Krippe um 0,01 ab. Die [P05-Karte](../../forschung/p05/betreuung.json) folgt dem Text. Die Differenzen der z-Werte lassen sich direkt bilden. Für längere Ausfälle berichtet die Grafik zusätzlich Cohen’s d von −1,07 und −1,12, jeweils p < 0,001 gegen keine Schließung. Für dessen Nachrechnung fehlen gruppenspezifische Streuungen und Gewichtungsdetails. Personalmangel kann sowohl Schließungen als auch Qualitätsurteile beeinflussen. Erinnerung und Auswahl der Nutzenden können verzerren. Diese Befunde bleiben wegen des Erscheinungsjahrs 2026 außerhalb eines historischen Laufs mit Informationsschluss 22.02.2025. Sie bestimmen weder allgemeines Vertrauen noch einen Abschlag pro Schließtag.

## Q39 · Ganztagsanteil und Entwicklung des Kindes

[Felfe und Zierow, Labour Economics 55, Tabellen 6 und 7A, Fußnote 20](https://kops.uni-konstanz.de/bitstreams/fd3ee4af-596b-4ffe-aac6-e8a49319e01d/download) untersuchen Schuleingangsuntersuchungen 2004–2011 in Schleswig-Holstein. Die Exposition ist der mittlere kommunale Anteil ganztägiger Plätze von Geburt bis Schuleintritt. Die Regression enthält Gemeinde- und Kohorteneffekte. Für das Beispiel der Studie mit 20 Prozentpunkten mehr Ganztagsanteil multiplizieren wir Steigung und auf Gemeindeebene gruppierten Standardfehler mit 20. Die Zielgrößen sind positiv kodierte ärztliche Beurteilungen. Alle Angaben sind Änderungen in Prozentpunkten.

| Gruppe und Spezifikation | Schulfähigkeit | Motorik | Sozial-emotionale Reife |
|---|---:|---:|---:|
| Gesamt, Tab. 6 | +0,86 | +0,88 | −5,36 |
| Gesamt, mit Gemeindetrend | −0,30 | −0,32 | −1,74 |
| Teilgruppe, Tab. 6 | +7,40 | +4,16 | −9,38 |
| Teilgruppe, mit Gemeindetrend | +3,76 | +2,62 | −4,06 |

Die 7.304 Kinder aus Einwandererfamilien mit niedriger formaler Elternbildung nach Studiendefinition sind in den 86.901 Kindern der Hauptanalyse enthalten. Die Vorfassung zählt nicht als zweite Studie. Für die Reife insgesamt ergibt −0,268 × 20 = −5,36, gerundet wie in Fußnote 20 rund −5,4. Das näherungsweise 95-%-Intervall reicht von −10,26 bis −0,46, mit Gemeindetrend von −4,52 bis +1,04. Gemeinsame kommunale Veränderungen, Auswahl der Teilgruppe und mehrere Zielgrößen begrenzen die Deutung. Die tatsächliche Nutzung einer zusätzlichen Stunde und die wöchentliche Lücke des einzelnen Kindes bleiben offen.

## Übergabe und verbleibende Arbeit

[B1](../b1/README.md) ergibt für die Woche ab 06.07.2026 bei Bedarf von 8 bis 15 Uhr mit Platz von 8 bis 13 Uhr eine formelle Lücke von 600 Minuten. Ein Angebot von 7 bis 14 Uhr lässt 300 Minuten offen. 8 bis 15 Uhr lässt null Minuten offen, mit geschlossenem Mittwoch 420. Bei fehlendem Mittwochsbericht bleibt der Punktwert leer. Die privaten Hilfen ändern die formelle Lücke nicht.

Die Transferprüfung kreuzt Mutter, Vater und andere Bezugsperson mit vorhandener, fehlender und unbekannter Ausgangslücke sowie Zugang, Zeitfenster, Ausfall und kommunalem Ganztagsanteil. Jeder Eintrag nennt drei konkrete Hindernisse. [P06](../../forschung/p06/README.md) trennt den Gesamtweg K20 von Planbarkeit K18 und Budget K19. Die drei Wege dürfen nicht addiert werden. K1 misst Minuten, K3 Kindesentwicklung, K4 Ausfälle und S1 elterliches Befinden. [E4](../e4/README.md) liefert ausschließlich die Sperren für Hochrechnung und Verknüpfung. Es werden keine Fälle kombiniert. Für [P10 TRANSFER und KITA](../../forschung/p10/README.md) fehlen gemeinsame Beobachtungen, Zielgewichte, passender Horizont und vorab festgelegte Toleranzen. Der Anteil außerhalb gemeinsamer Unterstützung ist unbestimmt.

**Für eine echte Replikation** wären Nutzungsrechte, SOEP v31 mit regionaler Zuordnung, historische Startkalender, Stichprobencode, Angaben zu fehlenden Werten und Originalbefehle für Standardfehler und Tests erforderlich. Danach sind die Tabellen einschließlich Placebos, Sortierung, Bandbreiten und gemeinsame Kovarianz auf denselben Familien nachzuprüfen. Für Q38 fehlen zugelassene KiBS-Daten und Auswertungscode, für Q39 die verknüpften Schuleingangs- und Angebotsdaten. Zur Übertragung auf die Modellfamilien wären zusätzlich vergleichbare Ausgangsbedarfe, Angebote und Ablehnungen, tatsächliche Nutzung, Zeitfenster und gleich gemessene Zielgrößen erforderlich. Eine unabhängige fachliche Prüfung steht aus.

## Offline ausführen

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek.

```sh
python3 -B pilot/f3/pruefen.py
python3 -B pilot/f3/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_f3.py'
```

`from pilot.f3.pruefen import bericht, pruefe` und `d = pruefe(bericht())` liefern unter `q27`, `q38` und `q39` getrennte Literaturwerte und Nachrechnungen. `transfer` enthält die begründeten Sperren. Die festgelegten Auszüge sind über SHA-256 gebunden. Die Gegenrechnung der Ausgabe schützt vor veränderten Werten und zusätzlichen Feldern. Sie ersetzt keine externe Replikation.
