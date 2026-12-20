# E1 · Was lässt sich ohne Forschungszugang rechnen?

[Auftrag #17](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/17) · [Zugangsprotokoll](protokoll.json) · [Vergleichswerte](referenzen.json) · [Ausgabeprobe](ausgabe.py) · [Tests](../test_e1.py)

**E1.2 vom 20.12.2026.** Vorarbeit ohne Entscheidung aus [#16](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/16). Es gibt keinen Vertrag, keinen genehmigten Speicherort für Forschungsdaten und keine benannte verantwortliche Person. Der öffentliche Weg berechnet künstliche Fälle. Veröffentlichte Statistiken bleiben getrennte Referenzen. Eigene nationale Ergebnisse, Verknüpfungen und die Verarbeitung von Einzeldaten sind gesperrt.

**Korrektur vom 20.12.2026.** [E1.1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/e36e5449749713d0e30efe016ff80e508875c49b/pilot/e1) bezeichnete die Befragten beider GEDA-Zeiträume fälschlich als Erwachsene. Die erste Altersgruppe in Tabelle 1 umfasst 15- bis 29-Jährige. Beide Gesamtanteile gelten ab 15 Jahren. Für einen Vergleich nur ab 18 Jahren brauchen wir eine gesonderte Auswertung. Die Prozentsätze bleiben gleich. Alte Exporte sind für diese Gruppenangabe zurückzuziehen und neu zu erzeugen. [F5.2](../f5/README.md) prüft den korrigierten Stand.

## Den Ersatzweg ausführen

Im Projektstamm mit Python ab 3.9 und Standardbibliothek. Die drei Befehle brauchen keinen Netzzugang.

```sh
python3 -B pilot/e1/pruefen.py
python3 -B pilot/e1/pruefen.py --json
python3 -B -m unittest discover -s pilot -p test_e1.py
```

[pruefen.py](pruefen.py) verbindet die zwölf Produkte und 20 Zuordnungen aus [P03](../../forschung/p03/katalog.json) mit allen 51 Eingaben aus [A3](../a3/felder.json). Der JSON-Bericht nennt pro Eingabe den Schlüssel, die Fundstelle, Welle, Bezugszeit, Zugangsstatus, Grenzen, Ersatzweg und Zuständigkeit. Pro Quelle sind Nutzung, erforderliche Umgebung, tatsächlicher Speicherstatus, Vertrags- und Löschbeleg sowie die Ausgabekontrolle verzeichnet. Abweichungen von den gebundenen Fassungen stoppen den Lauf.

| Gruppe | Heutiger Umfang | Vor weiterer Nutzung |
|---|---|---|
| VE, SOEP, PASS, KiBS, ZVE, SCP | Öffentliche Instrumente und [unversendete Anfragen](../a3/anfragen.md). Kein Datenbezug. | Institution, Zweck, konkrete Personen, Welle, Zeitraum, zulässige Felder, Verarbeitung, Kosten, Verknüpfungs- und Ausgaberechte mit der Datenstelle klären. |
| SEE | Nur Literatur zur Schuleingangsuntersuchung. Zuständige Stelle ungeklärt. | Landeszuständigkeit, historische Instrumente, Messbrüche und Zugangsweg zuerst klären. |
| KITA | Dokumentation zur Personalrelation. Veröffentlichungszeitpunkt ungeklärt. | Kein historischer Tabellenwert und keine Umrechnung in nutzbare Minuten. |
| WG, GEDA, OECD, SILC | Sieben veröffentlichte Vergleichswerte mit Quelle bis zum 22.02.2025. | Ausgangsfassung, Bezugsgruppe und Zitat unabhängig prüfen. Kein Recht auf Rohdaten abgeleitet. |

**Beispiel.** Für `K1-KIBS/wunsch_beginn` dokumentiert A3 die Felder KW007a–g. Ein Wunsch belegt keinen tatsächlich verfügbaren Platz. Der Ersatz ist ein konstruierter Wochenplan. Auch die 24 geprüften [B4-Fälle](../b4/README.md) liefern nur Beispiele. H21 enthält einen belegten Nullverdienst, H22 einen unbekannten. Das Programm summiert keine Einkommen über Haushalte und setzt keine Bevölkerungsgewichte ein.

## Öffentliche Referenzen prüfen

- [Destatis, Wohngeld 2023](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/09/PD24_373_22311.html) nennt zum Jahresende 1.173.550 Haushalte insgesamt. Die durchschnittlich 297 Euro je Monat betreffen nur reine Wohngeldhaushalte. Diese beiden Größen dürfen nicht zum Ausgabenvolumen multipliziert werden.
- [RKI, GEDA, Tabelle 1](https://edoc.rki.de/bitstream/handle/176904/10531/JHealthMonit_2022_04_Depressivitaet_COVID-19_GEDA_2019_2020.pdf?isAllowed=y&sequence=1#page=4) berichtet 9,2 und 7,6 Prozent der Befragten ab 15 Jahren mit depressiver Symptomatik in den beiden Zeiträumen. Das sind Befragungswerte, keine Einzeldiagnosen.
- [OECD, Deutschland, Abb. 1](https://www.oecd.org/en/publications/oecd-survey-on-drivers-of-trust-in-public-institutions-2024-results-country-notes_a8004759-en/germany_9f727e4a-en.html) fasst für 2023 die Antworten 6 bis 10 beim Vertrauen in die Bundesregierung zusammen. Der Anteil beträgt 36 Prozent.
- [Destatis, EU-SILC 2023, Erstergebnisse](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/04/PD24_147_63.html) berichtet 14,3 Prozent Armutsgefährdung und 6,9 Prozent erhebliche materielle und soziale Entbehrung. Für die Armutsgefährdung gilt das Einkommensjahr 2022.

## Warum auch eine zweite Tabelle geprüft werden muss

Die [ONS-Methodik zu Differenzbildung, Abschnitt R5](https://cy.ons.gov.uk/methodology/methodologytopicsandstatisticalconcepts/disclosurecontrol/policyonprotectingconfidentialityintablesofbirthanddeathstatistics) beschreibt Rückschlüsse durch überlappende Tabellen. Die folgende **Kunstprobe** verwendet zwölf frei gesetzte Beträge von 100 bis 210 Cent in Zehnerschritten. Sie ist keine Vorgabe einer deutschen Datenstelle.

1. Alle zwölf Beträge ergeben 1.860 Cent, die ersten elf ergeben 1.650 Cent. Die Differenz von 210 Cent würde den letzten Einzelbetrag offenlegen. Die Prüfung sperrt die Teilgruppe auch bei umgekehrter Reihenfolge, weil die Gesamtgruppe als bekannt gilt.
2. Die ersten fünf und die folgenden sechs Beträge ergeben 600 und 1.050 Cent. Erst gemeinsam mit der Gesamtsumme verraten sie denselben Einzelbetrag. Die Prüfung berücksichtigt alle zuvor akzeptierten Gruppen. Für jede Zugehörigkeitskombination zählt sie die Fälle. Eine Klasse mit weniger als drei Mitgliedern stoppt die Ausgabe. Zwei getrennte Sechsergruppen bestehen die technische Probe.
3. Der Hilfsprozess erhält ausschließlich den geprüften Programmtext mit eingebauten Kunstwerten in einem leeren Arbeitsordner. Der Hauptprozess akzeptiert nur die vier erwarteten Prüfvermerke. Ein zusätzliches Feld, ein ungeprüfter Gruppenschlüssel, ein falscher Betrag oder ein Prozessfehler stoppt die Ausgabe.

Der Wert drei ist eine Testkonvention. Prozessgrenze und Testverfahren bilden **keine geschützte Umgebung**. Die Probe erkennt weder jedes Zusatzwissen noch Dominanz, identische Werte oder Risiken über verschiedene Datenstände hinweg. Das Testprotokoll gilt nur innerhalb der jeweiligen Abfragefolge. Vor realer Nutzung wäre ein verbindliches, gemeinsames Ausgaberegister über frühere Auswertungen, Personen, Veröffentlichungen und Revisionen in der genehmigten Umgebung erforderlich.

## Wer noch entscheiden muss

Gemäß [P01](../../forschung/p01/README.md) soll Z für jedes Feld verantwortlich sein. `person: null` dokumentiert die fehlende Besetzung. Vor Zugriff müssen die Einrichtung und L eine Person und Vertretung mit Mandat benennen. Personenbezogene Nachweise gehören in ein zugriffsbeschränktes Register außerhalb des Projekts. Z klärt die Bedingungen, T prüft den vorgesehenen Speicherort und die technische Trennung. A und B prüfen die Abgrenzung unabhängig. Z dokumentiert die Ausgabekontrolle samt früheren Tabellen und ggf. der Zustimmung der Datenstelle. U prüft die fachliche Aussage, L entscheidet über die Weitergabe. Änderungen an Rechten, Personen, Quellen oder Einsatzgebiet verlangen eine neue Fassung. Der heutige Prüfer kann durch bloßes Umschalten einer Statusangabe keinen Forschungszugang erteilen.
