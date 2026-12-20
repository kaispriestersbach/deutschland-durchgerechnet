# P03 · Daten, Zugänge und Ersatzrechnungen

[Auftrag #33](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/33) · [Datenkatalog](katalog.json) · [Indikatoren](../register.json) · [Verantwortung](../p01/README.md)

**Stand 20.12.2026.** Für beide Pilotfragen fehlen noch gemeinsam beobachtete Merkmale. Wir können einzelne Jobs und Wochenpläne durchrechnen. Die Verteilung der Folgen auf alle Beschäftigten oder Familien bleibt offen. Der Katalog dokumentiert öffentlich zugängliche Unterlagen. Wir haben keine Mikrodaten beantragt, bezogen oder verknüpft.

## Wie sich die 15 Zielgrößen prüfen lassen

Die 20 Zuordnungen in `felder` beschreiben jeweils ein Messangebot, seine Grenzen und eine Alternative. Die Kennung `quelle` verweist auf Welle, Veröffentlichung, Rechte, Freigabeweg und Originalbelege unter `quellen`. Die Einheit in der Inventur beschreibt das Beobachtete, die Einheit im Register das angestrebte Ergebnis. Die Abweichung ist fachlich zu prüfen. Aus dem Projektverzeichnis lassen sich alle Angaben für einen Indikator gemeinsam anzeigen.

```sh
python3 forschung/p03/pruefen.py
python3 forschung/p03/pruefen.py --indikator K1
```

Der erste Aufruf kontrolliert Pflichtfelder, Verweise, Abdeckung und Datumslogik. Ob ein Merkmal in der konkreten Auslieferung vollständig und vergleichbar ist, bleibt eine eigene Prüfung.

| Ziel | Geprüfte Spur | Konsequenz für die erste Rechnung |
|---|---|---|
| L1, L2, L4 | [Verdiensterhebung](https://www.forschungsdatenzentrum.de/de/10-21242-62361-2022-04-00-3-1-0) je Job. Im SOEP betrifft [pglabgro](https://paneldata.org/soep-core/datasets/pgen/pglabgro) den Hauptjob des Vormonats. [pgemplst](https://paneldata.org/soep-core/datasets/pgen/pgemplst) erfasst den Status im Interview. | Eine Person mit Nebenjob braucht beide Abrechnungen. Code 5 allein belegt keinen Nullverdienst des Vormonats. Bei fehlendem Status bleibt der Wert offen. |
| L3, S1 | [Zeitdruck 2021](https://www.diw.de/documents/publikationen/73/diw_01.c.882549.de/diw_ssp1276.pdf#page=59) und [Lebenszufriedenheit 2023](https://www.diw.de/documents/publikationen/73/diw_01.c.970614.de/diw_ssp1525.pdf#page=174) | Filter, Wiederbefragung und Zeitpunkt separat nachweisen. Aus zwei Fragen in verschiedenen Jahren folgt keine Wirkungskette. |
| K1, K2, K4 | [KiBS](https://doi.org/10.17621/kibs2023) zu Bedarf und erlebten Schließtagen. [ZVE](https://www.forschungsdatenzentrum.de/de/10-21242-63911-2022-00-00-3-1-1) zu Aktivitäten und Wegen. | Ohne gemeinsamen Tagesverlauf nur synthetische Pläne. Aus Elternberichten lassen sich keine Schließtage je Einrichtung hochrechnen. |
| K3 | [Schuleingangsuntersuchungen in Schleswig-Holstein](https://www.sciencedirect.com/science/article/pii/S0927537118301106) | Aufstockung von Halbtagsplätzen und zuverlässigere Öffnung getrennt prüfen. |
| S2 | [PASS](https://fdz.iab.de/unsere-datenprodukte/personen-und-haushaltsdaten/pass/) und [Wohngeldstatistik](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/09/PD24_373_22311.html) | Anspruch, tatsächliche Zahlung und bereits im Einkommen enthaltenen Bezug abgleichen. Keinen mittleren Anspruch zum Haushaltseinkommen addieren. |
| S3 bis S5 | [GEDA](https://edoc.rki.de/handle/176904/10531), [OECD](https://www.oecd.org/en/publications/oecd-survey-on-drivers-of-trust-in-public-institutions-2024-results-country-notes_a8004759-en/germany_9f727e4a-en.html), [SCP](https://doi.org/10.60532/scp.2021-22.w1-2.v1) | Depressive Symptome, institutionelles Vertrauen, Besuche und Einsamkeit getrennt halten. |
| S6, S7 | [EU-SILC 2023, Erstergebnisse](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/04/PD24_147_63.html) | Das Einkommen bezieht sich auf 2022. Erhebliche Entbehrung benötigt sieben von 13 Kriterien. Eine Einkommensänderung bestimmt diese Antworten nicht. |

## Gegenprobe mit identischen Wochensummen

Ein Kind braucht montags bis freitags jeweils 8–15 Uhr Betreuung. Beide Musterverträge umfassen 35 Wochenstunden. Für die Beispiele deckt das realisierte Angebot allein die formelle Betreuung. Wir rechnen je Tag die Minuten des Bedarfs außerhalb der Vereinigung aller verfügbaren Fenster.

| Realisiertes Angebot | Offene Minuten der Woche |
|---|---:|
| 8–15 Uhr, durchgehend | 0 |
| 7–14 Uhr, durchgehend | 300 |
| 7–14 Uhr, Mittwoch geschlossen | 660 |
| 7–14 Uhr, Mittwoch Ersatz 9–13 Uhr | 420 |

Am Schließtag waren im zweiten Plan schon 60 Minuten offen. Hinzu kommen 360 Minuten. Eine Stunde Großelternhilfe am Nachmittag verringert die verbleibende private Lücke, K1 bleibt unverändert. Bei einem Arbeitsweg von je 20 Minuten bleiben im ersten Plan höchstens 8:20–14:40 Uhr am Arbeitsplatz. Zusätzliche Erwerbsstunden setzen ein passendes Arbeitsangebot voraus. Keine der vier Varianten erhält eine geschätzte Häufigkeit.

## Zugangsmatrix und Freigabe

| Bereich | Was dort liegt | Wer prüfen muss |
|---|---|---|
| Öffentlich zugängliche Unterlagen und künstliche Fälle im Repo | Methoden, Belege und Beispiele. Öffentliche Tabellen zu KITA, WG, SILC, GEDA und OECD als Referenzen. | A und B prüfen die Abgrenzung. Z prüft zulässige Nutzung und Quellenstand. |
| Geschützte Umgebung außerhalb von Git, Demo und automatisierten Tests | VE, SOEP, PASS, KIBS, ZVE und SCP sind grundsätzlich beantragbar. Für SEE ist der Zugangsweg ungeklärt. | Z dokumentiert je Produkt Institution, Personen, Zweck, Kosten, Laufzeit, Verknüpfungsrecht, Löschtermin und Vertragsbeleg. Alle Projektzugänge und Kosten sind offen. |
| Kontrollierte Ausgabe außerhalb des Repos bis zur Freigabe | Nur zulässige Aggregate mit Versionskennung und dokumentiertem Prüfverlauf. | Z prüft kleine Gruppen, Differenzbildung über frühere Ausgaben und Vorgaben des Anbieters. U prüft die Aussage unabhängig, L entscheidet nach P01. |

Ohne genehmigten Zugang keine eigene Hochrechnung. Vor jeder Zusammenführung Einheit, Schlüssel, Zeitfenster und gemeinsame Verteilung belegen. Ein ähnliches Haushaltseinkommen oder dieselbe Region reichen dafür nicht. Auch das [Public Use File der ZVE](https://www.forschungsdatenzentrum.de/de/10-21242-63911-2022-00-00-4-1-1) benötigt Registrierung und eigene Prüfungen. Seine [Gewichte](https://www.forschungsdatenzentrum.de/sites/default/files/zve_2022_puf_mdr-prodf_v2.pdf#page=21) unterscheiden sich vom Scientific Use File.

## Informationsschluss am 22.02.2025

`historisch` bezieht sich auf die dokumentierte Fassung. Nur »vorher« kommt zeitlich infrage. »Später« und »ungeklärt« bleiben ausgeschlossen. Bei fehlendem exakten Datum steht `verfuegbar_ab` auf `null`. Der Text zur Veröffentlichung kann bereits eine spätere Aktualisierung belegen. Das gilt etwa für den verwendeten ZVE-Produktbericht.

Für einen historischen Lauf sind [SOEP-Core v39 EU, 1984–2022](https://doi.org/10.5684/soep.core.v39eu) und [PASS 0623 v1](https://doi.org/10.5164/IAB.PASS-SUF0623.de.en.v1) aus dem Publikationsjahr 2024 eigene Prüfkandidaten. Vor einer Verwendung müssen Zugänglichkeit, damalige Version, Variablen, Fehlerhinweise und Gewichte separat belegt werden. Eine später korrigierte Fassung gehört in eine gesonderte Vergleichsrechnung.
