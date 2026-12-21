# Warum unterscheiden sich Lohnabzug und EUROMOD-Steuer?

[Budgetvergleich](Budgetabgleich.md) · [Lohnabzug](Recht.md) · [Rechnung](steuerabgleich.py) · [Tests](../../../../test_steuerabgleich2015.py)

**Die Steuerposten beider Modelle lassen sich im gesamten Zusatzraster rechnerisch ineinander überführen.** Aus den Löhnen und den gesetzten Haushaltsmerkmalen reproduziert die letzte Rechenstufe alle 4.240 externen Monatsbeträge auf den Cent. Der mittlere absolute Abstand beim ursprünglichen Steuerabzug beträgt 11,07 €. Das ist ein Befund über die Programmlogik. Er bescheinigt keinem der beiden Modelle die Richtigkeit eines historischen Steuerbescheids.

## Bleiben die widersprüchlichen Budgetrichtungen bestehen?

Ja. Für eine Diagnose ersetzen wir im Projektkonto nur Lohnsteuer und Solidaritätszuschlag durch den gesamten EUROMOD-Steuerposten. Alle übrigen Posten bleiben eingefroren. Der mittlere absolute Budgetabstand sinkt von **12,18 auf 2,51 €**. Über 10 € liegen noch 181 statt 1.339 Fälle. Alle 39 entgegengesetzten Vorzeichen der 4.224 Lohnschritte bleiben bestehen. Acht weitere kommen hinzu. Da die Transferansprüche vom Nettoeinkommen abhängen, ist dieser isolierte Austausch keine konsistente Neuberechnung eines Haushalts.

Bei den [Kinderzuschlagsfällen 12741 und 12742](Budgetabgleich.md#ein-beispiel-zum-nachrechnen) steigen die Projektabzüge von 105,25 auf 107,33 €, die EUROMOD-Steuer von 109,53 auf 112,02 €. Der Tausch macht aus der Budgetänderung von −79,13 € einen Rückgang um 79,54 €. EUROMOD selbst kommt auf +5,47 €. Für den großen Unterschied bleibt die Prüfung der Transfergrenzen entscheidend.

## Zerlegung der Steuerlast

Die Rechenstufen sind kumulativ. Jede Zeile zeigt die **mittlere absolute Abweichung zur externen Steuer in Euro pro Monat**. Es handelt sich um 1.060 künstliche Fälle je Spalte für einen Haushaltstyp, je zur Hälfte September 2015 und Juli 2016. Je Lohn und Jahr gibt es zwei Mietvarianten mit derselben Steuer. Bei den Paaren bezeichnet die Zahl den monatlichen Zweitlohn.

| Rechenstand | Allein | Ein Elternteil | Paar 1.000 € | Paar 2.600 € | Gesamt |
|---|---:|---:|---:|---:|---:|
| Laufender Lohnabzug | 2,70 | 7,07 | 27,33 | 7,19 | 11,07 |
| Endgültiger Jahresstand des Lohnabzugs durch zwölf | 2,25 | 3,45 | 26,29 | 7,59 | 9,90 |
| Gemeinsame Tarifrechnung bei Paaren | 2,25 | 3,45 | 13,59 | 9,97 | 7,31 |
| Vorsorgeabzug des externen Modells | 0,87 | 4,33 | 7,95 | 11,94 | 6,27 |
| Ohne Sonderausgabenpauschale | 0,05 | 3,58 | 6,51 | 10,13 | 5,07 |
| Ohne Abrundung der Tarifgrößen | 0,00 | 3,53 | 6,41 | 10,02 | 4,99 |
| Vergleich der Kinderentlastung | 0,00 | 3,55 | 6,41 | 10,02 | 4,99 |
| Externe Basis des Solidaritätszuschlags | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |

**Beispiel 13445.** Beim Paar mit 3.500 und 1.000 € brutto im Juli 2016 beträgt der laufende Abzug zusammen 606,65 €. Die gemeinsame Tarifrechnung bei zunächst unveränderten persönlichen Abzügen senkt ihn auf 521,60 €. Die folgenden Stufen ergeben 525,62 €, 527,38 €, 527,43 €, 527,43 € und letztlich 536,33 €. Der absolute Abstand muss nicht in jedem Schritt sinken. Gegenläufige Beiträge können sich gegenseitig aufheben. Die Zerlegung hängt von der Reihenfolge ab.

## Rechenregeln und Belege

1. **Monat und Jahr.** Der Projektwert stammt aus dem [Lohnabzug nach Programmablaufplan](Recht.md). Für September 2015 gilt im Projekt noch der vorherige Tarif. Der [BMF-Plan für Dezember 2015, Einleitung](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Steuern/Steuerarten/Lohnsteuer/Programmablaufplan/2015-09-08-PAP-dezember-2015-anlage-2.pdf?__blob=publicationFile&v=3) beschreibt die Nachholung. Die zweite Stufe verwendet den endgültigen Jahresstand des Lohnabzugs für konstanten Lohn, geteilt durch zwölf. Eine Centabweichung kann schon durch die monatliche Aufteilung entstehen.
2. **Paar.** Die Klassen IV/IV ohne Faktor ergeben zwei Einzelabzüge. Wir legen anschließend die beiden Bemessungsgrundlagen zusammen, wenden den Tarif zweimal auf die Hälfte an und behalten zunächst die persönlichen Abzüge bei. Siehe [§ 32a Abs. 5 EStG 2016](https://ksth.bundesfinanzministerium.de/esth/2016/A-Einkommensteuergesetz/IV-Tarif/Paragraf-32a/inhalt.html) und [Tarifformeln des BMF](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Oeffentliche-Finanzen/Datensammlungen-zur-Steuerpolitik/datensammlung-zur-steuerpolitik-2019.pdf?__blob=publicationFile#page=30). Diese isolierte Zwischenstufe ist ein Rechenexperiment.
3. **Vorsorge und weitere Abzüge.** Die Gegenrechnung verwendet je beschäftigter Person 1.000 € Werbungskosten und bei Alleinerziehenden 1.908 € Entlastung. Im Raster bildet EUROMOD unter `tintapv_s` 60 bzw. 64 % des Arbeitnehmerbeitrags zur Rentenversicherung sowie den vollen Kranken- und Pflegebeitrag ab. Die Projektvorsorge hat eine Mindestberechnung und eine abweichende Krankenkomponente. Der [BMF-Programmablaufplan 2016](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Steuern/Steuerarten/Lohnsteuer/Programmablaufplan/2015-11-16-PAP-2016-anlage-1.pdf?__blob=publicationFile&v=3) setzt für die verwendeten Steuerklassen 36 € Sonderausgabenpauschale an. Im synthetischen EUROMOD-Datensatz ist `tintasp_s` null. Bei einer echten Veranlagung gesondert klären, welche Beiträge ansetzbar sind, etwa die [Kürzung bei Krankengeldanspruch nach § 10 EStG](https://ao.bundesfinanzministerium.de/esth/2016/A-Einkommensteuergesetz/II-Einkommen/5-Sonderausgaben/Paragraf-10/inhalt.html).
4. **Tarif und Kinder.** Die externe Formel rechnet im Raster ohne Abrundung auf volle Euro. Für Eltern vergleicht sie die tarifliche Steuer je Recheneinheit mit der Steuer nach Abzug von 3.576 € bzw. 3.624 € zuzüglich des halben Jahreskindergelds. Die günstigere Variante ändert 30 Rasterwerte. Bei Paaren werden zwei solche Einheiten gerechnet. Für den SolZ ergibt die Rechnung mit der aus diesem Vergleich resultierenden Last statt der Steuer auf die um den Kinderbetrag geminderte Basis die beobachtete externe Summe. Je Einheit gilt hier der kleinere Betrag aus 5,5 % der Last und 20 % des positiven Teils oberhalb 972 € pro Jahr. Gerade die Kinderberücksichtigung bedarf einer gesonderten fachlichen Prüfung. Vgl. [§ 3 Abs. 2 und 2a SolzG im Lohnsteuer-Handbuch 2017](https://lsth.bundesfinanzministerium.de/lsth/2017/B-Anhaenge/Anhang-27/I/anhang-27-I.html) als späteren Vergleich und die damaligen Lohnsteuerpläne.
5. **Externe Modellquelle.** [EUROMOD J2.0+](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2026-02/EUROMOD_RELEASES_J2.0%2B.zip), `XMLParam/Countries/DE/DE.xml`, Systeme DE_2015 und DE_2016, Abschnitte `tin_de`, `tinit_de`, `tinjt_de`. Die Formeln wurden nach Einsicht in Modell und Ausgaben rekonstruiert. Zwei zusätzliche Läufe mit der JRC-Engine 3.8.8 und Connector 0.3.1 prüfen je Fall die Haushaltssummen von `temp_taxinc`, `tintaee_s`, `tintalp_s`, `tintasp_s`, `tintapv_s`, `txc_s`, `tinjt_s`, `tinit_s` und `ils_tax`. Alle Abstände liegen unter 10⁻⁹ € pro Monat. Die beiden Felder für die individuelle und gemeinsame Steuer enthalten im Endauszug bereits den Zuschlag.

Die Ergebnisse gelten ausschließlich für dieses Raster regulärer Löhne von 860 bis 3.500 € je erster Person. Das Verfahren setzt durchgehend dasselbe Monatsentgelt an. Tatsächliche Jahresverläufe, Bescheide, abweichende Steuerklassen, Mehrfachjobs, Minijobs und die ursprünglichen 10.000 heterogenen Fälle bleiben außerhalb dieser Prüfung. Die Projektabrechnung bleibt unverändert.

## Reproduzieren

Aus dem Projektstamm. Die reine Gegenrechnung benötigt Python ab 3.9 und aus dem [vorherigen Lauf](Budgetabgleich.md#reproduktion) die vier externen TSV-Dateien und `referenz.json`. Der erste Befehl für die Rechnung benötigt keine JRC-Installation. Er schreibt die grundlegende Bilanz ohne Zusatzprüfung. Für die Zwischenwerte die dort dokumentierte Umgebung nutzen.

```sh
M=pilot.pruefungen.lohn2015.ruecktest.simulation.steuerabgleich
B="$PWD/output/forschung/abc/b"
S="$PWD/output/forschung/vertiefung/steuer"
E="$PWD/output/forschung/fortsetzung/euromod"
python3 -B -m "$M" "$B" "$S"
python3 -B -m unittest pilot.test_steuerabgleich2015

HOME="$S" DOTNET_ROOT="$E/dotnet-x64" DOTNET_CLI_HOME="$S" PYTHONNET_RUNTIME=coreclr PYTHONPATH="$E/package:$PWD" \
  "$E/venv64/bin/python" -Bu -m "$M" "$B" "$S" --modell "$E/EUROMOD_RELEASES_J2.0+" > "$S/lauf.log" 2>&1
python3 -B -m "$M" "$B" "$S" --probe
```

Jeder Aufruf ersetzt `stufen.csv` und `ergebnis.json`. Die CSV enthält monatliche positive Steuerlasten in Cent. `abstand_cent` vergleicht jeweils die Stufe mit der externen Last, `schritt_cent` jeweils die neue mit der vorherigen Stufe. Die Option `--probe` liest die beiden zusätzlich erzeugten Tabellen `steuer-2015.tsv` und `steuer-2016.tsv`. Ohne diese Option oder einen neuen Engine-Lauf bleibt `zwischenwerte` leer.
