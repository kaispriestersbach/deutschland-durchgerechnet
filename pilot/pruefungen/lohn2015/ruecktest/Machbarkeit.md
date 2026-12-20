# F1 · Lässt sich der Januarverdienst der ursprünglich Betroffenen messen?

**Zwischenstand vom 20.12.2026 · Arbeitspaket 0 begonnen** · [Konzept](README.md) · [Prüfbogen](Arbeitsbogen.md) · [#21](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/21) · [#72, Punkte 30 und 31](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72)

**Die bisher geprüften Standardquellen reichen einzeln für die geplante Hauptfrage nicht aus.** Der SOEP-Fragebogen erfasst den Vormonat des Interviews. Das Tagesentgelt in den Beschäftigungsmeldungen verteilt dagegen einen Gesamtbetrag über einen Meldezeitraum. Beide Größen können vom tatsächlich im Januar 2016 verdienten Brutto über alle abhängigen Jobs abweichen. Eine Verknüpfung oder ergänzende Abrechnung ist weder belegt noch bewilligt.

Dies ist eine erste Prüfung öffentlicher Dokumentation und erfundener Fälle. Die drei Voranfragen an die Datenstellen wurden inzwischen verschickt. Es gab keinen Zugriff auf Forschungsdaten und keine unabhängige Freigabe. Der [Methodenvergleich](simulation/Robustheit.md) verwendet ausschließlich Kunstfälle. Die zehn Arbeitstage im Konzept sind ein Plan. Die beiden offenen Abnahmekriterien bleiben offen.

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
| Vergleich der Verdienststruktur | [VSE 2014, Metadaten](https://www.forschungsdatenzentrum.de/sites/default/files/vse_2014_on-site_mdr2.pdf#page=47) beschreiben MVERDIENSTGESAMT für April, ARBEITSSTUNDENBEZAHLT ohne Überstunden und UEBERSTUNDENBEZAHLT. Fehlende Stunden konnten aus Wochenstunden mal 4,345 ergänzt werden. | Herkunft der Zeitwerte, anderer Berichtsmonat und fehlender Nachweis vollständiger Personenverläufe. Allenfalls Strukturvergleich. |
| Geltungsbereich | [Historische §§ 20, 22 und 24](https://media.offenegesetze.de/bgbl1/2014/bgbl1_2014_39.pdf#page=9) und [Fallunterscheidungen in F1](../../../f1/README.md). | Nachweis je Job und Zeitraum für Alter, Abschluss, Ausbildung, Praktikumsart, Vorbeschäftigung, Langzeitarbeitslosigkeit, vorrangige Tarife und Zustellung. Unbekannte Ansprüche nicht als Kontrolle zählen. |
| Soziale Messung | [SOEP 2013, Frage 158](https://www.diw.de/documents/publikationen/73/diw_01.c.570648.de/diw_ssp0180.pdf) und [2016, Frage 175](https://www.diw.de/documents/publikationen/73/diw_01.c.571045.de/diw_ssp0345.pdf) fragen nach gegenwärtiger Lebenszufriedenheit. | Gleiche Personen, Teilnahme nach Arbeitsplatzverlust, Filter, Modus und Vergleichbarkeit der Skala gemäß [P07](../../../../forschung/p07/README.md). Der Interviewzeitpunkt ist kein Verdienstmonat. |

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
