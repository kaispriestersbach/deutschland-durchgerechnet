# P07 · Wer antwortet, in welcher Sprache und mit welchem Verfahren?

**Aus veröffentlichten Tabellen lassen sich Unterschiede in Teilnahme, Sprachwahl und fehlenden Antworten nachweisen.** Wie dieselbe Person bei anderer Sprache oder Befragungsform geantwortet hätte, bleibt offen. Für [P07](../../../forschung/p07/README.md) bleiben E3 und S3 gesperrt. Die Probe betrifft diese beiden Messblätter. Sie liefert weder Mindestfallzahlen noch Wirkungen eines Parteiprogramms.

```sh
python3 -B pilot/pruefungen/messvergleich/pruefen.py --json
python3 -B -m unittest discover -s pilot -p test_messvergleich.py
```

Offline ab Python 3.9. [werte.json](werte.json) enthält ausschließlich ausgewählte publizierte Aggregatwerte. [bericht()](pruefen.py) prüft die Dateistände der Übertragung und der [Messblätter](../../../forschung/p07/messblaetter.json), rechnet mit diesen Tabellen und gibt Grenzen der Aussagekraft mit aus. Die Prüfsummen erkennen nachträgliche Änderungen. Eine unabhängige Zweiterfassung steht aus.

## Teilnahme und Fragebogensprache

[Koschollek et al., 12. September 2024](https://doi.org/10.1186/s12874-024-02328-w) untersuchten GEDA Fokus von November 2021 bis Mai 2022. Die Registerstichprobe umfasst 18- bis 79-Jährige in 120 gezogenen Gemeinden mit einer der fünf ausgewählten Staatsangehörigkeiten. Auch weitere Staatsangehörigkeiten waren möglich. Die Gruppen sind keine Sprachgemeinschaften. Diese Querschnittsstudie lag vor dem Stichtag 22. Februar 2025 vor.

[Tab. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11391769/#Tab2) wird für jede Gruppe und insgesamt an allen vier kumulierten Kontaktständen geprüft. Die Zeilen enthalten der Reihe nach vollständige Interviews I (mindestens 80 % beantwortet), Teilinterviews P, Verweigerung oder Abbruch R, Nichtkontakt NC, Sonstige O, unbekannter Haushaltsstatus UH, sonstige Unbekannte UO, nicht Zugehörige NE und die drei gedruckten Quoten. Mit K = I + P + R + O und N = K + NC + UH + UO ergeben sich Teilnahme I/N, Kooperation I/K und Kontakt K/N. Alle 72 Quoten stimmen auf eine Dezimalstelle. Die letzte Erhebung erreicht 6.038 von 33.436 − 539 = 32.897 Personen (18,4 %). Die übrigen Personen haben keine beobachteten Zielwerte für diese Prüfung.

[Abb. 2, S. 12](https://edoc.rki.de/server/api/core/bitstreams/1c9c3f8d-acf6-48d9-9dda-f1742947248a/content#page=12) enthält je Gruppe das gültige n und vier beschriftete Prozentanteile. Die beiden deutschen bzw. übersetzten Kategorien werden jeweils addiert. Beide Sprachen gleich oft zu verwenden ist eine eigene Antwort.

| Staatsangehörigkeit | Teilnahme am Ende | Sprachangabe vorhanden / fehlt | Nur oder meist Deutsch | Nur oder meist Übersetzung |
|---|---:|---:|---:|---:|
| kroatisch | 18,0 % | 1.203 / 20 | 60,2 % | 35,3 % |
| italienisch | 17,9 % | 1.186 / 19 | 60,5 % | 35,2 % |
| polnisch | 21,4 % | 1.175 / 18 | 64,9 % | 29,2 % |
| syrisch | 23,9 % | 1.188 / 21 | 25,7 % | 69,7 % |
| türkisch | 13,8 % | 1.196 / 12 | 62,2 % | 35,3 % |

Die aus den gültigen Gruppengrößen rekonstruierten Gesamtanteile entsprechen den veröffentlichten 54,7 % und 40,9 % innerhalb der Rundung (maximal 0,15 Prozentpunkte bei zwei gerundeten Komponenten und einem gerundeten Gesamtwert). 90 Angaben zur Fragebogensprache fehlen. Bei der separaten Frage nach Deutschkenntnissen fehlen 91. Über ihre Überschneidung ist keine Aussage möglich. Der Abstand von 40,5 Prozentpunkten zwischen syrischer und polnischer Gruppe bei der Übersetzungsnutzung belegt unterschiedliche Nutzung. Es fehlt eine gekreuzte Auswertung von Sprache, Modus, Ausgangsmerkmalen und Gesundheitsantwort sowie eine kontrollierte Zuweisung. Der Anteil der Personen, die bei rein deutscher Befragung ausgefallen wären, ist unbekannt.

## E3 und Grenzen der Übertragung auf S3

[Tab. 1 und 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11391769/#Tab3) liefern die Definitionen und die voneinander getrennten Gruppen der frühen, mittleren und späten Teilnahme sowie die Gesamtwerte. Die 1.999 frühen Fälle stammen aus Phase I, 1.860 weitere aus II/III und 2.179 weitere aus IV. Nach der Web-Einladung folgten Erinnerungen, ein Papierangebot und in größeren Gemeinden Hausbesuche mit Interviewangebot. Zeitpunkt, Zusammensetzung und Modus verändern sich gemeinsam. Spät Teilnehmende vertreten keine endgültigen Ausfälle.

* **E3** · Beim allgemeinen Gesundheitsurteil (MEHM) entfallen früh 19,5 % (95-%-KI 17,8–21,2) und spät 25,1 % (23,4–27,0) auf die drei ungünstigeren Kategorien. Trotz nur sechs fehlender Angaben unter allen Teilnehmenden beträgt der Abstand 5,6 Prozentpunkte. Das SOEP-Item ple0008 verlangt die fünf Einzelkategorien und Messungen im Verlauf. Diese bleiben hier unbeobachtet.
* **S3** · Die Fokus-Studie verwendet PHQ-9 ab 10 Punkten. Die Anteile betragen früh 25,4 % und spät 17,2 %, insgesamt fehlen 122 Werte. Die entgegengesetzte Richtung gegenüber dem allgemeinen Gesundheitsurteil schließt eine pauschale Korrektur aus. PHQ-9 geht in keine PHQ-8-Rechnung ein.

Jede Zelle in Tabelle 3 enthält gültiges n, Prozentwert und beide Grenzen des veröffentlichten 95-%-Intervalls. Die Gültigen summieren sich je Merkmal zum Gesamtwert. Das mit gültigen n berechnete Mittel prüft auf Rundungsverträglichkeit (0,10 Prozentpunkte). Es ersetzt keine Modellrechnung mit Einzeldaten.

## S3 · PHQ-8 und unterschiedliche Ausfallquoten

Die folgenden RKI-Auswertungen vom Dezember 2025 dienen **ausschließlich der späteren Prüfung**. Selbst bei älteren Feldzeiten dürfen diese Ergebnisse nicht in den Informationsstand vor der Wahl eingehen.

Das [Indikatorenblatt, S. 76–78 und 86](https://edoc.rki.de/bitstream/handle/176904/13110/GBE%20-%20Indikatorenbl%C3%A4tter_Methodeneffekte_JHealthMonit_2025_4-1.pdf?isAllowed=y&sequence=1#page=86) berichtet den Anteil mit PHQ-8 ≥ 10 in den letzten zwei Wochen ab 18 Jahren. Das ist ein Ausschnitt aus S3. Der vollständige Summenwert 0–24, die 15- bis 17-Jährigen und die Prüfung aller acht Antworten pro Person fehlen.

Für GEDA 2019/20, 2022, 2023, 2024 und RKI-Panel 2024 C sind je neun Zellen erfasst (insgesamt, fünf Alters- und drei CASMIN-Bildungsgruppen). Jede Zeile enthält Anteil, 95-%-Grenzen, gültiges und fehlendes n sowie gedruckten Ausfallanteil. Altersgruppen summieren sich getrennt für gültige und fehlende Werte exakt. Die Bildungsgruppen lassen einen Rest, etwa 52 gültige und 10 fehlende Fälle 2019/20. Alter und Bildung sind zwei Gliederungen derselben Befragung. Keine Addition über Gliederungen oder Wellen.

2019/20 ergeben 447 / (22.261 + 447) roh 1,968 % fehlende Werte. Der Bericht weist 2,4 % aus. Die veröffentlichten Ausfallanteile steigen von 1,2 % bei 18–29 auf 5,6 % bei 80+, im Panel 2024 von 1,8 % auf 8,2 %. Das Blatt nennt eine Alters- und Geschlechtsstandardisierung nach ESP 2013. Aus den Fallzahlen allein ist die prozentuale Aufbereitung nicht reproduzierbar. Rohanteile und Druckwerte bleiben getrennt. Das sind Ausfälle innerhalb der Erhebungen, keine Teilnahmequoten.

## Drei Fundstellen für denselben Jahresvergleich

Die PHQ-8-Prävalenzen der 18- bis 29-Jährigen unterscheiden sich je nach Fundstelle. In Klammern stehen die publizierten 95-%-Intervalle.

| Quelle | GEDA 2023 in % | RKI-Panel 2024 in % | Abstand in Prozentpunkten |
|---|---:|---:|---:|
| Indikatorenblatt S. 86, ESP 2013 | 20,7 (16,9–25,0) | 32,8 (30,6–35,1) | +12,1 |
| [Fachbeitrag, Annex Tab. 10, S. 18](https://edoc.rki.de/bitstream/handle/176904/13098/JHealthMonit_2025_4_Panel_Depression_Angst.pdf?sequence=1#page=18), gewichtet | 19,4 (16,0–23,5) | 32,4 (30,2–34,7) | +13,0 |
| [Derselbe Beitrag, Fließtext S. 8](https://edoc.rki.de/bitstream/handle/176904/13098/JHealthMonit_2025_4_Panel_Depression_Angst.pdf?sequence=1#page=8) | 19,4 (16,0–23,5) | 32,8 (30,6–35,1) | +13,4 |

Auch insgesamt stehen 14,6 → 21,2 % im Blatt neben 14,4 → 20,8 % im Annex. [Abschnitt 2.2](https://doi.org/10.25646/13554) beschreibt mehrstufige Gewichte je Panel-Fragebogen samt Anpassung an aktuelle Bevölkerungsstatistiken und verweist für die Trendgewichtung auf die [Methodenarbeit](https://doi.org/10.25646/13558). Eine andere Zielbevölkerung bei der Standardisierung könnte Abstände erklären. Warum der Fließtext beim ersten Wert samt Intervall dem Annex und beim zweiten dem Blatt entspricht, bleibt offen. Der Test hält diese Abweichung sichtbar. Für neun Gruppen werden Blatt und Annex getrennt ausgegeben. Kein Mittelwert und keine stillschweigende Berichtigung.

**Sensitivität ausschließlich innerhalb des Indikatorenblatts.** Abschnitt 7.2 schätzt anhand von sechs Erhebungen einschließlich GEDA 2014/15 den Unterschied zwischen Registerstichprobe mit schriftlicher Teilnahme und Telefonstichprobe mit Interview. Die Zeilen enthalten Schätzer und 95-%-Grenzen in Prozentpunkten. Für 18–29 Jahre ergibt die Rechnung 12,1 − 11,2 = 0,9. Setzt man bei festen beobachteten Prävalenzen die Grenzen 6,4 und 16,0 ein, reicht der Rest von −3,9 bis +5,7. Das ist kein Trendintervall. Es fehlen die gemeinsame Unsicherheit und Kovarianzen. Stichprobenziehung, Teilnahme, Kalenderzeit, Feldlänge und Modus lassen sich hier nicht isolieren.

Laut Blatt variieren die geschätzten Methodenunterschiede mit Alter und Bildung (berichtete Gruppentests p = 0,010 und 0,035). Bei 18–29 Jahren liegen die Schätzer für Frauen und Männer um 18,5 − 7,1 = 11,4 Prozentpunkte auseinander (p = 0,003 laut Blatt). Die Tests werden übernommen, nicht neu geschätzt. Eine allgemeine Korrektur um 4,2 Punkte würde diese Unterschiede verdecken.

**Vor einer Freigabe** sind die abweichenden Schätzer zu klären, Sprachfassungen kognitiv zu testen und innerhalb vergleichbarer Gruppen in einem kontrollierten Sprach- und Modusvergleich zu prüfen. Für S3 sind die Antworten je Item einschließlich Ausfallcode, Gruppenunterschiede im Antwortverhalten bei gleicher Belastung sowie Messinvarianz zu untersuchen. Für E3 fehlen vergleichbare Antwortschwellen und der Verlauf. Für beide braucht es designgerechte Unsicherheit, effektive Fallzahlen, eine vorab begründete Präzisionsgrenze und Sensitivität gegenüber selektiven Ausfällen. Die hier beobachteten n setzen keine Schwelle.
