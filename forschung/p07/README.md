# P07 · Wer gewinnt Zeit, wer hat mehr Geld und wie erleben Menschen das?

[Auftrag #37](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/37) · [58 Messblätter](messblaetter.json) · [Datenzugänge](../p03/README.md) · [Hauptfragen](../p04/README.md) · [Rechenproben](messung.py) · [Fallzahlplanung und Ausfälle](planung.md)

**Arbeitsfassung 1 vom 20.12.2026.** Zu den 15 Kennzahlen aus dem Register kommen 43 Vorschläge für die sozialen Dimensionen im [Konzept](../../konzept/Konzept.md#geld-zeit-und-reale-möglichkeiten) und in [Phase 0](../../konzept/Phase-0.md#p07--ein-messplan-für-lebensqualität). Wir haben Definitionen, verfügbare Instrumente und bekannte Vergleichsrisiken anhand öffentlicher Unterlagen geprüft. Für keinen der 58 Werte liegt hier eine empirische Prüfung der Gruppenunterschiede oder eine Freigabe als politische Wirkung vor. Es gibt keine Gesamtnote.

## Ein Beispiel aus einer Familie

Zwei Kinder werden von ihrer Großmutter betreut. Sie hilft montags von 14 bis 15 Uhr beim ersten und von 14:15 bis 15 Uhr beim zweiten Kind. Die Kita deckt künftig beide Fenster vollständig ab. Die Mutter kümmert sich in beiden Wochen ab 15 Uhr unverändert eine Stunde um die Kinder.

| Perspektive | Was sich aus dem Plan ergibt | Was offen bleibt |
|---|---|---|
| Erstes und zweites Kind | Die formelle Lücke K1 sinkt um 60 bzw. 45 Minuten. Mit der bisherigen verlässlichen Hilfe war die Restlücke K5 schon vorher null. | Anwesenheit K6, Entwicklung K3 und Wohlbefinden K10 separat messen. |
| Großmutter | Die eigene Hilfezeit K2 sinkt um **60 Minuten**. Die beiden Intervalle überlappen sich. | Die Verwendung der Stunde ergibt sich erst aus ihrem Tagebuch. |
| Mutter | Ihre eigene Betreuungszeit bleibt gleich. | Erwerbszeit, Stress und Zufriedenheit brauchen eigene Beobachtungen. |
| Personal | Aus dem Familienplan ist keine zusätzliche Besetzung bekannt. | Tatsächliche Dienstzeiten, Vertretung und parallele Aufgaben erheben. |

[Die Tests](../test_p07.py) prüfen auch den Wechsel zwischen Helfenden und fehlende Aufzeichnungen. Pro Tag und Person werden überlappende Minuten derselben Hilfe vereinigt. Gleichzeitige Hilfe von zwei Menschen beansprucht jeweils deren eigene Zeit. Eine Person in mehreren Rollen behält eine Kennung. Minuten je Kind, je helfender Person und je Beschäftigten bleiben getrennt.

## Wo welche Messung steht

| Weg ins Messblatt | Getrennte Ergebnisse |
|---|---|
| L1–L4 und A1–A4 | Bruttolohn, bezahlte Zeit, Druck und Beschäftigung. Mehrarbeit, Planbarkeit sowie Lohn- und Arbeitszufriedenheit. |
| S2, S6, S7 und R1–R7 | Budget, Armutsrisiko und Entbehrung. Armutslücke, Wohnkosten, Reserven, Rückstände, Erwerbsintensität, AROPE und Wohngeldbezug. |
| K1–K4 und K5–K10 | Formelle Lücke, Hilfe, Entwicklung und Schließungen. Restlücke, Anwesenheit, längste Lücke, aktueller Bedarf, kurzfristige Ausfälle und kindliches Wohlbefinden. |
| Z1–Z8 und P1–P4 | Erwerb, Wege, Sorge, Schlaf, Freizeit, übrige Tätigkeiten, Pflege und Erwerbswunsch. Für Personal Ausfälle, Besetzung, Arbeitslast und Druck. |
| S1, S3 und E1–E6 | Lebenszufriedenheit und depressive Symptome. Finanzielle Sorgen, erwarteter Jobverlust, eigene Gesundheit, Belastung je Elternteil, Kontrolle und Selbstwirksamkeit. |
| S5 und G1–G6 | Einsamkeit, Besuche, Nothilfe, Teilhabe, Kontakte zwischen Altersgruppen, Zugehörigkeit und soziale Distanz. |
| S4 und V1–V2 | Vertrauen je Institution, Mitsprache und erlebte Verfahrensgerechtigkeit. |

Aus dem Projektverzeichnis gibt der zweite Befehl eine vollständige Karte einschließlich der gemeinsamen Prüfregeln und der bekannten Datenlücken aus. Die leere Verweisliste bei Erweiterungen bezeichnet fehlende eigene P03-Zuordnungen. Eigene Fragen sind Vorschläge für einen Verständlichkeitstest. Sie wurden noch nicht eingesetzt.

```sh
python3 forschung/p07/pruefen.py
python3 forschung/p07/pruefen.py --indikator S3
python3 -m unittest discover -s forschung -p 'test_p07*.py'
```

**Leseregel.** B und T beziehen sich auf das jeweilige [Lohnprotokoll](../p04/lohn.md) oder [Betreuungsprotokoll](../p04/betreuung.md). Nur L1 und K1 sind vorab als Hauptfragen vorgesehen. Die übrigen Messungen sind explorativ. Ein höherer Wert beschreibt die angegebene Richtung, seine Bewertung bleibt offen. Verteilungen mit Anteilen je Stufe zeigen, bei metrischen Daten zusätzlich Median und Dezile. Wenn vergleichbare Ausgangsbeobachtungen vorliegen, Gewinn, Verlust und unveränderte Fälle getrennt ausweisen. Gruppen nach ihrer Ausgangsposition bilden. Neue Kontakte, Abgänge und fehlende Angaben mit eigenem Nenner dokumentieren.

## Vier fachliche Prüfungen vor dem Vergleich

1. **Einheit und Zeitpunkt abgleichen.** Der [Katalog P03](../p03/katalog.json) zeigt konkrete Hindernisse. Jobdaten reichen für L1 nur bei vollständiger Verknüpfung über Personen und Monate. Für K4 liefern die Elternberichte der [DJI-Studie, Abb. 2.1](https://www.dji.de/fileadmin/user_upload/dasdji/publikationen/Broschueren_2025/DJI-Kinderbetreuungsreport_2024_Studie3_Passung.pdf#page=19) gruppierte Häufigkeiten im laufenden Kitajahr. Einrichtungstage brauchen einen Kalender. Für Z1–Z6 je Person und vollständigem Normaltag 1.440 eindeutige Hauptminuten verlangen. Nebenaktivitäten und Pflege separat führen. Bei einer Zeitumstellung die Tageslänge gesondert klären. Der Test verarbeitet nur Tage mit 24 Stunden.
2. **Wortlaut und Erhebungsform abgleichen.** Für jede Gruppe Fassungen, Übersetzungen, Filter, Bezugsdauer, Antwortreihenfolge und Modus gegenüberstellen. Nach dem [Verfahren der European Social Survey](https://www.europeansocialsurvey.org/sites/default/files/2024-09/ESS10_Quality_Report.pdf#page=25) übersetzen, prüfen, Unterschiede entscheiden, vorab erproben und dokumentieren. Besonders den [Hinweis des IAB zu fehlerhaften Übersetzungen in PASS](https://fdz.iab.de/unsere-datenprodukte/personen-und-haushaltsdaten/pass/wichtige-hinweise-zur-datenqualitaet-einzelner-variablen-in-den-fremdsprachigen-erhebungsinstrumenten/) je Item und Version prüfen. Bei Moduswechsel eine Teilstichprobe möglichst zufällig den beiden Verfahren zuweisen. Für die Abweichung vorab eine sachlich begründete Toleranz festlegen. Fehlt ein belastbarer Brückenvergleich, Ergebnisse nach Modus trennen. Siehe [OECD zu Erhebungseffekten](https://www.oecd.org/en/publications/oecd-guidelines-on-measuring-subjective-well-being-2025-update_9203632a-en/full-report/measuring-subjective-well-being_b4b53f27.html).
3. **Vergleichbarkeit der Skala belegen.** Bei mehreren Items zunächst die Struktur, dann Ladungen und für Mittelwertvergleiche auch Interzepte bzw. Schwellen über Gruppen und Zeit prüfen. Abweichende Items und Empfindlichkeit gegenüber ihrer Auswahl offenlegen. [Putnick und Bornstein](https://pmc.ncbi.nlm.nih.gov/articles/PMC5145197/) beschreiben diese Prüfungen. Bei Einzelitems stattdessen Verständnis, Anker und Antwortverhalten mit unabhängigen Vergleichsdaten untersuchen. Ohne Nachweis höchstens die Verteilung innerhalb derselben Gruppe, Fassung und Erhebungsform beschreiben. Die [OECD zu Kindern](https://www.oecd.org/en/publications/why-and-how-to-measure-children-s-subjective-well-being_78eb787c-en/full-report.html) dient der aktuellen Planung. Für K10 fehlt noch die Erprobung in der Zielgruppe.
4. **Selektiven Ausfall begrenzen.** Je Ausgangsgruppe, Sprache, Modus und Welle Zahl der Berechtigten, erreichten Personen, gültigen Antworten und Gründe für Ausfälle zeigen. Ein Beispiel für differenzierte Rohcodes liefert [SOEP plh0182](https://paneldata.org/soep-core/datasets/pl/plh0182). Die lokalen Kürzel in den Karten ergänzen die Originalcodes. Wenn 7 von 10 Berechtigten antworten und 3 zustimmen, liegt der Anteil in der Ausgangsgruppe zwischen 30 und 60 %. Der Anteil 3/7 beschreibt allein die Antwortenden. Bei unbeschränkten Größen ohne vertretbare Grenzen die Aussage aussetzen. Für die Hauptfragen gelten die strengeren Vorgaben aus P04.

## Welche Fallzahl reicht?

[Die Planungsanleitung](planung.md) zeigt je Kennzahl die erforderlichen Eingaben. Sie rechnet ein Szenario mit den veröffentlichten Entbehrungsquoten durch und prüft an einer künstlichen Befragung, wie fehlende Antworten die Richtung eines Unterschieds offenlassen. Bei einem Vergleich von Sprache oder Befragungsmodus halten wir die anderen Merkmale konstant. Echte Vergleichsdaten fehlen weiterhin.

```sh
python3 forschung/p07/planung.py --indikator S1
python3 forschung/p07/diagnose.py
```

Alle Karten enthalten eine Planungsregel und `mindestfallzahl: null`. Das bedeutet **keine freigegebene Fallzahl**. Für L1 und K1 bleibt die Entscheidung an P04 gebunden. Die benötigten Fallzahlen folgen aus relevanter Änderung, Streuung, Ausfällen und Zahl unabhängiger Gruppen. Für zusätzliche Messungen vor Einsicht in Zielwerte die tolerierbare Intervallhalbbreite h je Untergruppe und geplante Ausgabe festlegen. Ohne diese Angaben bleibt der Gruppenvergleich gesperrt.

Eine Rechenprobe für einen einzelnen Anteil unter unabhängigen gleich gewichteten Beobachtungen verwendet die Näherung n = aufrunden((1,96 × σ / h)²). Bei σ = 0,5 und einer rein beispielhaften Halbbreite von fünf Prozentpunkten ergeben sich 385 auswertbare Personen **je Gruppe**. Die Funktion verwendet das ungerundete Normalquantil. Für tatsächliche Anteilsintervalle geeignete Verfahren wie [Wilson](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) unter ihren Voraussetzungen prüfen. Familien, Betriebe, Einrichtungen, ungleiche Gewichte, Ausfälle, mehrere Kategorien und seltene Ereignisse erfordern eine eigene Simulation des Designs. Ausgabegrenzen des Datengebers gelten zusätzlich.

## Grenzfälle und Quellen

- **Kinder.** K3 orientiert sich an der [Vorfassung von Felfe und Zierow](https://conference.iza.org/conference_files/SUMS_2015/zierow_l21761.pdf#page=11). Auch die [Zeitschriftenfassung, Tabelle 6](https://kops.uni-konstanz.de/bitstreams/fd3ee4af-596b-4ffe-aac6-e8a49319e01d/download) wertet Motorik und sozial-emotionale Reife getrennt aus. Die [Karte Q39](../p05/betreuung.json) dokumentiert Unterschiede der Stichprobe und der Angebotsmessung zwischen den Fassungen. Die konkrete Untersuchungsnorm für eine neue Region bleibt offen. Für K10 kommt der [Kiddy-KINDL-Selbstbericht für Vier- bis Sechsjährige](https://www.kindl.org/contacts/german/) mit [dokumentierter Auswertung](https://www.kindl.org/deutsch/auswertung-1/auswertung-von-hand/) in Betracht. Er erfasst gesundheitsbezogene Lebensqualität. Für die erste Probe beschränken wir uns auf vollständige Antworten. Die Anleitung enthält zusätzlich Regeln für unvollständige Angaben. Vor einer Auswertung braucht es deshalb eine Prüfung auf Verzerrung bei Ausfall. Er sagt allein wenig darüber, wie ein Kind die Betreuung erlebt. Vor Einsatz müssen Rechte, altersgerechtes Verständnis, Sprache und Antwortfähigkeit geprüft sein. Jüngere Kinder bleiben für diese Skala außerhalb des Geltungsbereichs.
- **Geld.** Für S6 und R1 das verfügbare Jahreseinkommen nach [Destatis](https://www.destatis.de/Europa/DE/Thema/Bevoelkerung-Arbeit-Soziales/Soziales-Lebensbedingungen/Armutsgefaehrdung-Definition.html) durch das Äquivalenzgewicht teilen. Erste erwachsene Person 1, weitere Personen ab 14 Jahren 0,5, jüngere Kinder 0,3. Für die feste Schwelle die Ausgangsschwelle mit dem Verhältnis der Preisindizes fortschreiben. Preisreihe und Basisjahr je Lauf fixieren. Bei [R2 nach Eurostat](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Glossary%3AHousing_cost_overburden_rate) liegen genau 40 % noch nicht über der Schwelle.
- **Überlappende Risiken.** [Eurostat im AROPE-Glossar](https://ec.europa.eu/eurostat/statistics-explained/index.php?stable=0&title=Glossary%3AAt_risk_of_poverty_or_social_exclusion_%28AROPE%29) verwendet für die heutige Definition von R5 höchstens 20 % des Erwerbspotenzials, [Destatis](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Glossar/erwerbslosenhaushalt.html) schreibt weniger als 20 %. Deshalb exakt 20 % separat zählen, Produktcode vor jeder Freigabe abgleichen und beide Varianten prüfen. Erwerbspotenzial grundsätzlich für 18- bis 64-Jährige mit den jeweils dokumentierten Ausnahmen für Studium, Ruhestand und ältere Inaktive bilden. Das Kriterium für Personen bis 64 Jahre anwenden. Für R6 nur auf Personenebene mit S6 und [S7](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Glossar/materielle-und-soziale-entbehrung.html) vereinigen.
- **Erleben.** [SOEP 2023](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf) liefert für A4, E1, E3 und S1 die Fragen 1, 186, 142 und 214. Die [PHQ-8-Regel des RKI](https://edoc.rki.de/server/api/core/bitstreams/3aee8e4e-cca9-4f57-9e23-56512f0aa925/content#page=76) grenzt depressive Symptome über 14 Tage ein. Elterliche Belastung E4 und beruflicher Druck L3 bleiben eigenständig. Die [OECD-Länderangaben](https://www.oecd.org/en/publications/oecd-survey-on-drivers-of-trust-in-public-institutions-2024-results-country-notes_a8004759-en/germany_9f727e4a-en.html) und das [Zusammenhaltspanel](https://doi.org/10.60532/scp.2021-22.w1-2.v1) liefern verschiedene Beobachtungen. Daraus entsteht kein gemeinsamer Personenverlauf.

Für jede spätere Nutzung dokumentiert Z den zulässigen Datenzugang. Unabhängige Prüfung und Entscheidung folgen [P01](../p01/README.md). Quellen nach dem historischen Informationsschluss dienen ausschließlich der heutigen Methodenarbeit oder einer späteren Gegenprüfung. Die Strukturtests prüfen die Sperren dieser Fassung. Sie leisten keine empirische Validierung.
