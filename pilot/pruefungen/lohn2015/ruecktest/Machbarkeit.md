# F1 · Lässt sich der Januarverdienst der ursprünglich Betroffenen messen?

**Zwischenstand vom 22.12.2026 · Arbeitspaket 0 begonnen** · [Konzept](README.md) · [Prüfbogen](Arbeitsbogen.md) · [#21](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/21) · [#72, Punkte 30 und 31](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72)

**Die bisher geprüften Standardquellen reichen einzeln für die geplante Hauptfrage nicht aus.** Der SOEP-Fragebogen erfasst den Vormonat des Interviews. Das Tagesentgelt in den Beschäftigungsmeldungen verteilt dagegen einen Gesamtbetrag über einen Meldezeitraum. Beide Größen können vom tatsächlich im Januar 2016 verdienten Brutto über alle abhängigen Jobs abweichen. Eine Verknüpfung oder ergänzende Abrechnung ist weder belegt noch bewilligt.

**Für eine der drei angefragten Stellen liegen die Erstauskunft und eine Antwort auf unsere Nachfrage vor.** Das [FDZ der Statistischen Ämter](#auskunft-der-statistischen-ämter) bestätigt zwei unabhängige Ausschlussgründe für die damaligen Verdiensterhebungen. Der Januar 2016 fehlt und die ursprünglich Betroffenen lassen sich nicht weiterverfolgen. Die Anfragen an das IAB und das SOEP sind getrennt zu bewerten.

Es gab keinen Zugriff auf Forschungsdaten und keine unabhängige Freigabe. Der [Methodenvergleich](simulation/Robustheit.md) verwendet ausschließlich Kunstfälle. Die zehn Arbeitstage im Konzept sind ein Plan. Die beiden offenen Abnahmekriterien bleiben offen.

## 1 · Vorwissen und Daten, die verdeckt bleiben müssen

| Bereits öffentlich und für die Entwicklung bekannt | Vor einer neuen Prüfung getrennt verwahren |
|---|---|
| [F1.1](../../../f1/README.md) mit Q25 zu Lebenszufriedenheit und der Vorfassung Q26 zu Lohn- und Arbeitszufriedenheit. Der Abgleich mit der Verlagsfassung von Q26 steht aus. | Noch unbenutzte Einzeldaten, Ausfallquoten und exakte Zielwerte je Ausgangsgruppe. Vorwissen, frühere Zugriffe und Überschneidungen der Stichproben je Rolle erklären. |
| [Vergleiche von Dustmann und Caliendo](../README.md) einschließlich möglicher Lohnübertragungen und Placebos. | Kontrollverläufe, spätere Tarifreaktionen, Wechsel, Abgänge, Nachmeldungen und Fehler gegenüber der hinterlegten Modellrechnung. |
| [Acht datierte Hinweise zum Vorlauf](../../vorlauf/lohn2015.md) und die unten ausgewerteten Erhebungsunterlagen. | Die tatsächliche Gruppenbesetzung nach der endgültigen Festlegung von B, soweit sie Folgedaten verrät. Jede historische Eingabe braucht eine eigene Verfügbarkeitsprüfung. |

Das Vorwissen umfasst auch die Literatur zu Nebentätigkeiten und zum Betriebspanel aus [Abschnitt 4 des Konzepts](README.md#04--welche-daten-den-test-tragen-könnten). Nur bislang unbenutzte Zielauszüge können verdeckt geprüft werden. Der Fall bleibt Teil der Entwicklung.

## 2 · Der Kalender schränkt das SOEP stärker ein als die Jahreszahl vermuten lässt

[2013, Frage 77](https://www.diw.de/documents/publikationen/73/diw_01.c.570648.de/diw_ssp0180.pdf#page=20) und [2016, Frage 81](https://www.diw.de/documents/publikationen/73/diw_01.c.571045.de/diw_ssp0345.pdf#page=19) beziehen sich auf den letzten Monat. Unter der Annahme eines Kalendermonats muss das Personeninterview im **Folgemonat** stattgefunden haben.

| Verdienstmonat | Benötigtes Interview | Befund zur Feldarbeit |
|---|---|---|
| September 2013, Gegenprobe | Oktober 2013 | Für die Gruppen A–H und J/K weist Tabelle 2.1 bereits Ende September jeweils 100 % bearbeitete Haushalte aus. Daraus lässt sich keine ausreichend große Oktobergruppe belegen. |
| Oktober 2013, bisheriger Kandidat für B | November 2013 | Die Tabelle für diese Gruppen endet im Oktober. Eine tragfähige Novemberstichprobe ist nicht nachgewiesen. |
| Januar 2016, T+12 | Februar 2016 | Bis Ende Februar waren 40,6 % der Brutto- und 41,7 % der Nettohaushalte abschließend bearbeitet. Die Zahl der geeigneten Personen mit einem Januarwert ist unbekannt. |

Belege sind jeweils Tabelle 2.1 und ihre Fußnoten im [Methodenbericht 2013](https://www.diw.de/documents/publikationen/73/diw_01.c.570768.de/diw_ssp0222.pdf#page=24) und im [Methodenbericht 2016](https://www.diw.de/documents/publikationen/73/diw_01.c.583629.de/diw_ssp0493.pdf#page=24). Beide Tabellen geben kumulierte Anteile nach letztem Haushaltskontakt an. Sie zählen keine individuellen Verdienstangaben. Gedruckte 100 % können gerundet sein. Aus diesen Angaben weder null Interviews noch eine personenbezogene Abdeckungsquote ableiten. Die neue Stichprobe M ist in den beiden genannten Spalten für 2013 nicht enthalten.

**Konsequenz.** Den Ausgangsmonat anhand der Ankündigung bestimmen, auch wenn ein anderer Monat mehr Antworten böte. Selbst ein belegtes Paar passender Interviews liefert noch keine zwölf monatlichen Vorwerte. Für die soziale Begleitfrage lassen sich andere Interviewmonate in einem gesonderten Plan zulassen.

## 3 · Welche Felder die Datenstellen bestätigen müssten

| Prüfpunkt | Fundstelle und Befund | Offener Nachweis |
|---|---|---|
| Damaliger Stand | [DIW zur Auslieferung](https://www.diw.de/de/diw_01.c.504489.de/soeben_veroeffentlicht__soep_version_30__1984-2013.html) von v30beta im Dezember 2014. Vorläufige Gewichte für M. | Archivierte Dateien, Stand der Variablen und Rechte. Die endgültige v30 vom Mai 2015 getrennt halten. |
| Nebentätigkeiten | [SOEP 2016, Fragen 93–98](https://www.diw.de/documents/publikationen/73/diw_01.c.571045.de/diw_ssp0345.pdf) erfasst unter anderem einen Vormonatsbetrag und die aktuelle Anzahl der Nebentätigkeiten. | Welche Tätigkeiten deckt der Betrag ab? Sind ausgeschiedene und parallele abhängige Jobs vollständig, selbstständige Einkünfte getrennt und Zeiträume identisch? |
| Person und Betrieb | [SIAB 7523, Datenreport 02/2025, Abschnitte 5.1–5.3](https://doku.iab.de/fdz/reporte/2025/DR_02-25.pdf) beschreibt persnr_siab, betrnr_siab und quelle. | Verknüpfbarkeit innerhalb des genehmigten Auszugs, Geltungsbereich der Meldungen und Grenzen bei Wechsel. Ein fehlender Meldesatz kann auch eine Erfassungslücke sein. |
| Zeitraum | Derselbe Report unterscheidet begorig/endorig der Originalmeldung von begepi/endepi der aufgeteilten Episode. | Für Ausgangsinformationen, die über die Originalmeldung gemittelt sind, deren Ende prüfen. Eine im Oktober endende Teilepisode kann aus einer bis Dezember reichenden Meldung stammen. |
| Geld | [SIAB, Abschnitt 5.5.1](https://doku.iab.de/fdz/reporte/2025/DR_02-25.pdf#page=46) leitet tentgelt in der Beschäftigtenhistorik aus Zeitraumentgelt und Kalendertagen ab. Kappung und Einmalzahlungen beachten. | Laufende Bruttobeträge nach Verdienstmonat und Job mit Korrekturen und belegten Nullen. Das Rechenbeispiel unten zeigt die Lücke. |
| Stunden | [SIAB 7521, Datenreport 02/2023](https://doku.iab.de/fdz/reporte/2023/DR_02-23.pdf#page=12) dokumentiert korrigierte Zusatzangaben für 2010–2014. | Zeitbezug, Messart, tatsächlich 2014 verfügbare Fassung und gesonderte Stundenquelle 2016. Eine spätere Dokumentation belegt keinen damaligen Zugang. |
| Vergleich der Verdienststruktur | [VSE 2014, Metadaten](https://www.forschungsdatenzentrum.de/sites/default/files/vse_2014_on-site_mdr2.pdf#page=47) beschreiben MVERDIENSTGESAMT für April, ARBEITSSTUNDENBEZAHLT ohne Überstunden und UEBERSTUNDENBEZAHLT. Fehlende Stunden konnten aus Wochenstunden mal 4,345 ergänzt werden. | Laut FDZ lassen sich gemeldete, geschätzte und aus Wochenstunden berechnete Werte von ARBEITSSTUNDENBEZAHLT nicht unterscheiden. Eine Auswertung nur gemeldeter Stunden ist damit ausgeschlossen. |
| Geltungsbereich | [Historische §§ 20, 22 und 24](https://media.offenegesetze.de/bgbl1/2014/bgbl1_2014_39.pdf#page=9) und [Fallunterscheidungen in F1](../../../f1/README.md). | Nachweis je Job und Zeitraum für Alter, Abschluss, Ausbildung, Praktikumsart, Vorbeschäftigung, Langzeitarbeitslosigkeit, vorrangige Tarife und Zustellung. Unbekannte Ansprüche nicht als Kontrolle zählen. |
| Soziale Messung | [SOEP 2013, Frage 158](https://www.diw.de/documents/publikationen/73/diw_01.c.570648.de/diw_ssp0180.pdf) und [2016, Frage 175](https://www.diw.de/documents/publikationen/73/diw_01.c.571045.de/diw_ssp0345.pdf) fragen nach gegenwärtiger Lebenszufriedenheit. | Gleiche Personen, Teilnahme nach Arbeitsplatzverlust, Filter, Modus und Vergleichbarkeit der Skala gemäß [P07](../../../../forschung/p07/README.md). Der Interviewzeitpunkt ist kein Verdienstmonat. |

### Auskunft der Statistischen Ämter

**Standort Hessen, 22.12.2026 · Fachliche Zusammenfassung.** Für die angefragten Einzeldaten setzt das FDZ eine wissenschaftliche Einrichtung voraus. Für veröffentlichte Aggregate verweist es auf [GENESIS](https://www-genesis.destatis.de/). Auch mit einem bewilligten Zugang blieben die folgenden Messgrenzen bestehen.

| Prüfpunkt | Befund für den Rücktest 2015 |
|---|---|
| Zeitpunkt | Die VSE 2014 und 2018 sowie die freiwilligen Erhebungen 2015, 2016, 2017 und 2019 beziehen sich beim Monatsverdienst auf April. Damit fehlen die zwölf monatlichen Vorwerte und der Januar 2016. Siehe [FDZ-Übersicht](https://www.forschungsdatenzentrum.de/de/sonstige-wirtschaftsstatistiken/vse) und [Produktbericht 2016/17, EF14U1](https://www.forschungsdatenzentrum.de/sites/default/files/ve_2016_2017_on-site_mdr2.pdf#page=57). |
| Personen | Die Erhebungen erfassen eine Auswahl der Beschäftigten. Laut FDZ lassen sich diese weder über die Zeit noch zwischen Betrieben verfolgen. Selbst ein Wechsel des Zielmonats auf April würde die Frage nach denselben Menschen und allen ihren Jobs offenlassen. |
| Betriebe | Betriebe lassen sich grundsätzlich verknüpfen. Die jeweils rund 10.000 Betriebe der freiwilligen Erhebungen sind keine Angabe zur Zahl der mit der VSE verknüpfbaren Betriebe. Für einen Vergleich wären Überschneidung, freiwillige Teilnahme, Gewichte und Wechsel in der Belegschaft zu prüfen. |

**Mögliche Zusatzfrage.** Wie veränderte sich die Verteilung der Stundenverdienste in den wiederholt erfassten Betrieben von April 2014 bis April 2016? Scheiden beispielsweise niedrig bezahlte Kräfte aus, kann der Durchschnitt steigen, obwohl niemand mehr verdient. Dieser Vergleich erlaubt weder eine Aussage über den Januarverdienst der Ausgangsgruppe noch für sich genommen über den Reformbeitrag.

**Nachfrage zum Arbeitgeberwechsel.** Das FDZ bestätigt, dass sich Beschäftigte nach einem Arbeitgeberwechsel auch dann nicht weiterverfolgen lassen, wenn beide Betriebe zur Stichprobe gehören. Einen zusätzlichen Weg zur Zusammenführung paralleler Jobs hat das FDZ in der Antwort nicht genannt.

Das [VE-Beschäftigtenpanel 2022–2024](https://www.forschungsdatenzentrum.de/de/10-21242-62361-2024-00-01-1-1-0) ermöglicht monatliche Vergleiche innerhalb eines Beschäftigungsverhältnisses. In die Kennung EF3 fließen Betrieb, pseudonymisierte Personalnummer und Geburtsdatum ein. Eine Person mit mehreren Jobs kann daher mehrfach im Panel erscheinen. EF3 allein reicht daher nicht aus, um Verdienste über Arbeitgeber hinweg zu summieren oder nach einem Abgang null Euro anzusetzen. Siehe [Methodenbericht, Abschnitte 2.5.2 und 2.7](https://www.forschungsdatenzentrum.de/sites/default/files/ve_beschaeftigtenpanel_2022_2024_mdr_teil1.pdf#page=13) und [Produktbericht, EF3 und EF4](https://www.forschungsdatenzentrum.de/sites/default/files/ve_beschaeftigtenpanel_2022_2024_mdr_teil2_0.pdf#page=8).

Für den [Rücktest 2022](../../lohn2022/README.md#was-das-beschäftigtenpanel-ergänzen-kann) ergibt sich daraus eine eigene Frage zu fortbestehenden Minijobs. Der dort benötigte Vorlauf beginnt bereits 2019.

### Was EVS und Mikrozensus beitragen können

Das FDZ hat zwei Haushaltsbefragungen vorgeschlagen. Wir haben anhand der veröffentlichten Unterlagen geprüft, ob sich damit der Bruttoverdienst derselben Personen über alle abhängigen Jobs im Januar 2016 bestimmen lässt.

| Quelle | Grenze für den Rücktest 2015 | Mögliche ergänzende Prüfung |
|---|---|---|
| [Einkommens- und Verbrauchsstichprobe (EVS)](https://www.forschungsdatenzentrum.de/de/haushalte/evs) | Die Erhebung findet [alle fünf Jahre](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Vermoegen-Schulden/aktuell_evs2023.html) statt. Zwischen den Erhebungen 2013 und 2018 fehlt der Januar 2016. | Jeder Haushalt führt ein Quartal lang Buch über Einnahmen und Ausgaben. Für vergleichbare Haushaltstypen ließen sich einzelne Ausgaben im [Haushaltsmodell](simulation/Haushalte.md) auf Plausibilität prüfen. |
| [Mikrozensus, Produktbericht 2014](https://www.forschungsdatenzentrum.de/sites/default/files/mz_2014_on-site_mdr2_produkt.pdf#page=7) | Die Jahrgänge 2012 bis 2015 lassen sich auf Personenebene verknüpfen. Die [vollständig neue Stichprobe 2016](https://www.forschungsdatenzentrum.de/sites/default/files/mz_ab_2005_on-site_mdr1_statistik_v3.pdf#page=17) unterbricht diese Verbindung vor dem Zielmonat. | Das [persönliche Nettoeinkommen 2022](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Haushalte-Familien/Methoden/Downloads/mikrozensus-glossar-2022.pdf?__blob=publicationFile&v=4#page=11) ermöglicht Vergleiche nach Einkommensklassen. Die Angabe für den Vormonat umfasst neben Erwerbseinkommen etwa Renten und Wohngeld. Daraus lässt sich der genaue Bruttoverdienst aus Beschäftigung nicht ablesen. |

Auch für die [beiden Zielmonate 2023](../../lohn2022/README.md#was-das-beschäftigtenpanel-ergänzen-kann) gibt es eine zeitliche Grenze. Juli liegt im dritten Quartal, Oktober im vierten. Kein einzelnes EVS-Haushaltsbuch deckt beide Monate ab. Ein Vergleich der Quartale würde unterschiedliche Haushalte gegenüberstellen.

Diese Einordnung beruht auf den Erhebungsunterlagen. Wir haben keine Einzeldaten ausgewertet. Die Fragen nach vollständigen Personenverläufen und echten Monatsabrechnungen bleiben für IAB, SOEP und mögliche Abrechnungspartner offen.

## 4 · Technische Gegenproben mit erfundenen Daten

Zwei Beschäftigte arbeiten jeweils vom 1. Januar bis zum 29. Februar 2016. Für jede Person liegt genau eine Meldung über 60 Kalendertage vor. Wir nehmen zur Veranschaulichung weder Sonderzahlungen noch Kappung an.

| Verlauf | Januar | Februar | Meldesumme | Rechnerischer Tageswert |
|---|---:|---:|---:|---:|
| A | 1.000 € | 1.200 € | 2.200 € | 2.200 € / 60 |
| B | 1.200 € | 1.000 € | 2.200 € | 2.200 € / 60 |

**Trotz identischem Tageswert liegen die Januarverdienste 200 Euro auseinander.** Eine Verteilung nach Kalendertagen ergäbe in beiden Fällen gerundet 1.136,67 Euro für Januar. Das wäre eine Annahme. Der Monatsbetrag ist aus dieser Meldung allein nicht eindeutig bestimmbar.

Weitere Prüfungen im [Programm](pruefen.py) und in den [Tests](../../../test_ruecktest2015.py) betreffen den Folgemonat, später verfügbare Fassungen, eine über B hinausreichende Originalmeldung, fehlende Nebenjobs, widersprüchliche Nullbelege und die feste Stundenrechnung. Die [Sensitivitätsprobe](kunstprobe.py) zeigt den Rangwechsel zwischen Modell und Referenz aus Abschnitt 7. Die Programme nutzen keine Forschungsdaten. Getrennte Rechenfunktionen reichen für eine organisatorisch verdeckte Abgabe nicht aus.

Im Projektstamm mit Python ab 3.9 ausführen.

```sh
python3 -B pilot/pruefungen/lohn2015/ruecktest/pruefen.py
python3 -B -m unittest pilot.test_ruecktest2015
```

## 5 · Vorläufige Entscheidung und nächste Schritte

| Auftrag | Stand | Nächster entscheidender Nachweis |
|---|---|---|
| A · Verdienst unter Reform | Exakte Messung zurückgestellt | Z klärt zuerst, ob echte Monatsabrechnungen über Betriebswechsel und parallele Jobs hinweg einschließlich Abgängen verfügbar sind. Sonst die Frage nach gemeldeter Beschäftigung am 31.01.2016 getrennt planen. |
| B · Reformbeitrag | Gesperrt | A und B sichten unabhängig die früheren Signale und Sonderregeln. Vor Zielzugriff Vergleichsgruppen, mögliche Übertragung, Drift, Ausfälle, Schwellen und Präzision mit L und U begründen. |
| C · Begleitfragen | Als eigener Entwurf weiterverfolgen | Z klärt die Verknüpfbarkeit der SOEP-Wellen und Interviewdaten. Für die Arbeitszeit und Arbeitsdruck fehlen eigene durchgängige Messnachweise. |

**Nächster organisatorischer Schritt.** Träger, unabhängige Rollen, Finanzierung und geschützte Umgebung klären. Rückmeldungen zu den [Fragen an die Datenstellen](Arbeitsbogen.md#fragen-für-die-datenstellen) nach Monatsbezug, Vollständigkeit und zulässigen Zugriffswegen auswerten. Die Voranfragen begründen noch keinen Datenzugang. Für die eigentliche Prüfung braucht es anschließend getrennte Zugriffsrechte, eine protokollierte Abgabe, eine vom Modellteam unabhängige Zielauswertung und ein schriftliches Votum. Bis dahin keine empirische Freigabe.
