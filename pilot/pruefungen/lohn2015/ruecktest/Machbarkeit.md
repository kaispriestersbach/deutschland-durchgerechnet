# F1 · Lässt sich der Januarverdienst der ursprünglich Betroffenen messen?

**Zwischenstand vom 22.12.2026 · Arbeitspaket 0 begonnen** · [Konzept](README.md) · [Prüfbogen](Arbeitsbogen.md) · [#21](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/21) · [#72, Punkte 30 und 31](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72)

**Die bisher geprüften Standardquellen reichen einzeln für die geplante Hauptfrage nicht aus.** Der SOEP-Fragebogen erfasst den Vormonat des Interviews. Das Tagesentgelt in den Beschäftigungsmeldungen verteilt dagegen einen Gesamtbetrag über einen Meldezeitraum. Beide Größen können vom tatsächlich im Januar 2016 verdienten Brutto über alle abhängigen Jobs abweichen. Eine Verknüpfung oder ergänzende Abrechnung ist weder belegt noch bewilligt.

**Zwei der drei angefragten Stellen haben geantwortet.** Das [FDZ der BA im IAB](#auskunft-des-fdz-der-ba-im-iab) bestätigt, dass seine Verwaltungsdaten den tatsächlichen Monatsverdienst nicht abbilden. Bei den damaligen Verdiensterhebungen der [Statistischen Ämter](#auskunft-der-statistischen-ämter) fehlen sowohl der Januar 2016 als auch die Zuordnung derselben Personen über die Zeit. Die Antwort des SOEP steht noch aus.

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
| Person und Betrieb | [SIAB 7523, Datenreport 02/2025, Abschnitte 5.1–5.3](https://doku.iab.de/fdz/reporte/2025/DR_02-25.pdf#page=34) beschreibt persnr_siab, betnr_siab und quelle. | Verknüpfbarkeit innerhalb des genehmigten Auszugs, Geltungsbereich der Meldungen und Grenzen bei Wechsel. Ein fehlender Meldesatz kann auch eine Erfassungslücke sein. |
| Zeitraum | Derselbe Report unterscheidet begorig/endorig der Originalmeldung von begepi/endepi der aufgeteilten Episode. | Für Ausgangsinformationen, die über die Originalmeldung gemittelt sind, deren Ende prüfen. Eine im Oktober endende Teilepisode kann aus einer bis Dezember reichenden Meldung stammen. |
| Geld | [SIAB, Abschnitt 5.5.1](https://doku.iab.de/fdz/reporte/2025/DR_02-25.pdf#page=46) leitet tentgelt in der Beschäftigtenhistorik aus Zeitraumentgelt und Kalendertagen ab. Kappung und Einmalzahlungen beachten. | Laufende Bruttobeträge nach Verdienstmonat und Job mit Korrekturen und belegten Nullen. Das Rechenbeispiel unten zeigt die Lücke. |
| Stunden | [SIAB 7521, Datenreport 02/2023](https://doku.iab.de/fdz/reporte/2023/DR_02-23.pdf#page=12) dokumentiert korrigierte Zusatzangaben für 2010–2014. | Zeitbezug, Messart, tatsächlich 2014 verfügbare Fassung und gesonderte Stundenquelle 2016. Eine spätere Dokumentation belegt keinen damaligen Zugang. |
| Vergleich der Verdienststruktur | [VSE 2014, Metadaten](https://www.forschungsdatenzentrum.de/sites/default/files/vse_2014_on-site_mdr2.pdf#page=47) beschreiben MVERDIENSTGESAMT für April, ARBEITSSTUNDENBEZAHLT ohne Überstunden und UEBERSTUNDENBEZAHLT. Fehlende Stunden konnten aus Wochenstunden mal 4,345 ergänzt werden. | Laut FDZ lassen sich gemeldete, geschätzte und aus Wochenstunden berechnete Werte von ARBEITSSTUNDENBEZAHLT nicht unterscheiden. Eine Auswertung nur gemeldeter Stunden ist damit ausgeschlossen. |
| Geltungsbereich | [Historische §§ 20, 22 und 24](https://media.offenegesetze.de/bgbl1/2014/bgbl1_2014_39.pdf#page=9) und [Fallunterscheidungen in F1](../../../f1/README.md). | Nachweis je Job und Zeitraum für Alter, Abschluss, Ausbildung, Praktikumsart, Vorbeschäftigung, Langzeitarbeitslosigkeit, vorrangige Tarife und Zustellung. Unbekannte Ansprüche nicht als Kontrolle zählen. |
| Soziale Messung | [SOEP 2013, Frage 158](https://www.diw.de/documents/publikationen/73/diw_01.c.570648.de/diw_ssp0180.pdf) und [2016, Frage 175](https://www.diw.de/documents/publikationen/73/diw_01.c.571045.de/diw_ssp0345.pdf) fragen nach gegenwärtiger Lebenszufriedenheit. | Gleiche Personen, Teilnahme nach Arbeitsplatzverlust, Filter, Modus und Vergleichbarkeit der Skala gemäß [P07](../../../../forschung/p07/README.md). Der Interviewzeitpunkt ist kein Verdienstmonat. |

### Auskunft des FDZ der BA im IAB

**Voranfrage zur SIAB · Auswertung vom 22.12.2026.** Die drei Antworten betreffen unterschiedliche Teile des Prüfplans.

1. **Monatsbrutto.** Betriebe übermitteln über die Sozialversicherung keine monatlichen Lohnabrechnungen. Das FDZ bietet kein ergänzendes Datenprodukt mit den angefragten Monatswerten an. Arbeitgeber und Lohnabrechnungsdienstleister sind mögliche Anlaufstellen. Dem FDZ ist dort kein etablierter Zugang für Externe bekannt.
2. **Wissensstand Ende 2014.** Eine SIAB-Fassung mit den angefragten Merkmalen und dem passenden zeitlichen Stand existiert laut FDZ nicht. Andere archivierte Fassungen stellt es nur in begründeten Replikationsfällen bereit. Welche Einzelangaben zum Herbst 2013 bis Ende 2014 verfügbar waren, bleibt offen. Eine heutige Rekonstruktion wäre eine rückblickende Analyse.
3. **Beschäftigung am 31.01.2016.** Das FDZ hält diese Stichtagsfrage mit der SIAB grundsätzlich für untersuchbar. Die Antwort klärt weder die genaue Abgrenzung der Ausgangsgruppe noch die Behandlung paralleler Meldungen, Betriebswechsel und Erfassungslücken.

**Zugang.** Die wissenschaftliche Einrichtung, an der die Forschenden tätig sind, muss einen Antrag stellen und nach positiver Prüfung einen Nutzungsvertrag schließen. Das FDZ schließt keine Verträge mit Privatpersonen und übernimmt keine Auftragsauswertungen. Auch wenn nur eine Ergebnistabelle benötigt wird, müssen zugelassene Forschende die Auswertung selbst durchführen. Siehe [FDZ zu § 282 Abs. 7 SGB III](https://fdz.iab.de/datenzugang/rechtsgrundlagen/) und [Antrag und Datenfernverarbeitung](https://fdz.iab.de/datenzugang/gastaufenthalt/).

**Vorschlag für Prüfauftrag C.** Für welchen Anteil der im Ausgangsmonat B als niedrig entlohnt eingestuften Personen liegt am 31.01.2016 mindestens eine Beschäftigungsmeldung vor? Vor einem Antrag klären, ob sich Stunden und Entgelt für B in der gewählten Fassung zeitlich passend zuordnen lassen. Fehlt diese Grundlage, lässt sich die Gruppe unter 8,50 Euro so nicht bestimmen.

- Die Ausgangsgruppe vor der Auswertung festlegen und jede Person im Nenner behalten. Im Zähler zählt jede Person mit mindestens einer gültigen Beschäftigungsmeldung am Stichtag einmal. Reine Einmalzahlungen ausschließen und Unterbrechungen gesondert prüfen.
- Ein Beispiel mit erfundenen Daten zeigt den Unterschied. Wer anfangs nur bei einer Bäckerei und am Stichtag bei derselben Bäckerei und einem Café gemeldet ist, zählt einmal als beschäftigt. Ein Betrieb ist hinzugekommen. Das belegt keinen Wechsel. Auch bei vollständig anderen Betriebsnummern kann der Arbeitgeber derselbe sein, etwa nach einem Filialwechsel. Siehe [Datenreport, Abschnitt 5.1.2](https://doku.iab.de/fdz/reporte/2025/DR_02-25.pdf#page=34).
- Fehlende Meldungen und unklare Zuordnungen getrennt ausweisen. Beides belegt weder Erwerbslosigkeit noch null Euro Verdienst. Die Stichtagsquote allein misst auch keinen ursächlichen Beitrag des Mindestlohns.

### Auskunft der Statistischen Ämter

**Standort Hessen, 22.12.2026 · Erstauskunft und Antwort auf die Nachfrage.** Für die angefragten Einzeldaten setzt das FDZ eine wissenschaftliche Einrichtung voraus. Für veröffentlichte Aggregate verweist es auf [GENESIS](https://www-genesis.destatis.de/). Auch mit einem bewilligten Zugang blieben die folgenden Messgrenzen bestehen.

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

Diese Einordnung beruht auf den Erhebungsunterlagen. Wir haben keine Einzeldaten ausgewertet. Für den Rücktest bräuchten wir weiterhin eine Quelle, die den monatlichen Verdienst derselben Personen auch über Betriebswechsel hinweg vollständig erfasst.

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

### Was passiert, wenn wir nur den ursprünglichen Betrieb sehen?

Der [Versuch zur Betriebssicht](simulation/betriebssicht.py) verwendet ausschließlich synthetische Verläufe. Wir wählen im Oktober 2013 dieselben 720 Personen aus und vergleichen im Januar 2016 zwei Modellläufe. Der Pfad „Reaktion“ lässt unter anderem Stundenkürzungen und zusätzliche Austritte zu. Der Pfad „ohne“ enthält keinen zusätzlichen Eingriff. Ausgangsgruppe und Zufallsziehungen bleiben gleich. Die eingeschränkte Sicht beginnt erst bei der Auswertung des Zielmonats.

| Monatliches Brutto je Person im Modell | Ohne Eingriff | Mit Reaktion | Differenz |
|---|---:|---:|---:|
| Alle 720 Personen, alle Jobs | 837,69 € | 830,90 € | −6,79 € |
| Nur Personen mit Job im ursprünglichen Hauptbetrieb, alle Jobs | 831,13 € | 837,14 € | +6,00 € |
| Dieselbe Auswahl je Pfad, nur Lohn aus dem ursprünglichen Hauptbetrieb | 815,34 € | 821,12 € | +5,78 € |

**Schon die Auswahl dreht das Vorzeichen.** Im ersten Pfad sehen wir im ursprünglichen Hauptbetrieb noch 338 Personen, im zweiten 325. Wir vergleichen dadurch unterschiedlich zusammengesetzte Gruppen. Das Ausblenden weiterer Jobs verändert die Differenz anschließend um rund −0,22 €. Alle Differenzen beruhen auf ungerundeten Mitteln.

Im Pfad „Reaktion“ fehlen beim Blick auf den Ausgangsbetrieb 395 Personen. Im Modell arbeiten davon 351 anderswo und 44 haben keinen Job. Bei 47 der 325 sichtbaren Personen fehlt zusätzlich Verdienst aus einem anderen Betrieb. Die vollständige künstliche Welt macht diese Unterscheidung möglich. Aus einer fehlenden Abrechnung allein ließe sie sich nicht ableiten.

Das Beispiel belegt einen möglichen Messfehler. Vorzeichen, Größen und Wechselhäufigkeiten sind keine empirischen Befunde für Deutschland. Reproduktion im Projektstamm mit `python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.betriebssicht` (Startwert 2015, 24 Regionen).

## 5 · Vorläufige Entscheidung und nächste Schritte

**Aktueller Arbeitsweg ohne externe Partner.** Die [Kalibrierung mit öffentlichen Daten](simulation/Kalibrierung.md) prüft Beschäftigung und Betriebsverbleib an IAB-Gruppenquoten sowie Monatsverdienste an Destatis-Tabellen. Sie erweitert die [Querschnitte 2022](../../lohn2022/README.md) um weitere Zeitpunkte. Die folgenden Daten- und Zugangsfragen bleiben für eine spätere empirische Prüfung dokumentiert. Die Partnersuche ruht.

| Auftrag | Stand | Nächster entscheidender Nachweis |
|---|---|---|
| A · Verdienst unter Reform | Mit den geprüften IAB- und Verdienstdaten nicht messbar | Z prüft bei möglichen Abrechnungspartnern zuerst, ob sie für dieselben Personen den Vorlauf und Januar 2016 einschließlich paralleler Jobs, Wechsel und belegter Abgänge abdecken. Der historische Informationsstand ist gesondert nachzuweisen. |
| B · Reformbeitrag | Gesperrt | A und B sichten unabhängig die früheren Signale und Sonderregeln. Vor Zielzugriff Vergleichsgruppen, mögliche Übertragung, Drift, Ausfälle, Schwellen und Präzision mit L und U begründen. |
| C · Beschäftigung | Stichtagsvergleich grundsätzlich möglich | Z klärt wissenschaftlichen Träger, Auswertungsteam und Eignung der Stundenangaben für die Ausgangsgruppe vor einem SIAB-Antrag. |
| C · Weitere Begleitfragen | SOEP-Antwort ausstehend | Z klärt die Verknüpfbarkeit der SOEP-Wellen und Interviewdaten. Für Arbeitszeit und Arbeitsdruck fehlen durchgängige Messnachweise. |

**Bei einer späteren Wiederaufnahme der Partnersuche.** Träger, unabhängige Rollen, Finanzierung und geschützte Umgebung klären. Rückmeldungen zu den [Fragen an die Datenstellen](Arbeitsbogen.md#fragen-für-die-datenstellen) nach Monatsbezug, Vollständigkeit und zulässigen Zugriffswegen auswerten. Die Voranfragen begründen noch keinen Datenzugang. Für die eigentliche Prüfung braucht es anschließend getrennte Zugriffsrechte, eine protokollierte Abgabe, eine vom Modellteam unabhängige Zielauswertung und ein schriftliches Votum. Bis dahin keine empirische Freigabe.
