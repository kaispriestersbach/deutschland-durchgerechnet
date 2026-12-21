# Wie sind die Centunterschiede bei den Sozialbeiträgen zu bewerten?

[GETTSIM-Vergleich](Referenzen.md) · [Rechtsstände](Recht.md) · [Gegenrechnung](beitragspruefung.py) · [Tests](../../../../test_beitragspruefung2015.py)

**Für die geprüften Standardfälle spricht die Evidenz für die bisherige Zwischenrundung.** Drei veröffentlichte Musterabrechnungen und zwei Gleitzonenbeispiele bestätigen alle 20 Arbeitnehmerbeträge. Eine zweite, separat programmierte Dezimalrechnung stimmt bei allen 112.368 Einzelwerten des GETTSIM-Prüfrasters mit der Projektsoftware überein. Das Modell bleibt unverändert.

## Was stützt diese Entscheidung?

Nach [§ 2 BVV in der damaligen Fassung](https://www.buzer.de/gesetz/7193/al0-68960.htm) gelten je nach Aufteilung der Beitragslast unterschiedliche Rundungsschritte. Die [Fassungshistorie](https://www.buzer.de/gesetz/7193/al142671.htm) verzeichnet zwischen Anfang 2013 und Anfang 2019 keine Änderung dieses Paragrafen. Absatz 1 regelt auch die Anteile, die der Beschäftigte allein trägt, und den Mindestbeitrag. Absatz 2 regelt die Gleitzone. Das [gemeinsame Rundschreiben von GKV-Spitzenverband, DRV Bund und Bundesagentur für Arbeit vom 9. Dezember 2014](https://www.deutsche-rentenversicherung.de/SharedDocs/Downloads/DE/Fachliteratur_Kommentare_Gesetzestexte/summa_summarum/rundschreiben/2014/dezember_gleitzone_ab_2015.pdf?__blob=publicationFile&v=1#page=17) konkretisiert die Berechnung in Abschnitten 4.3.2 und 4.3.3.

Für die Gleitzone setzt die Gegenrechnung die [ausmultiplizierten Jahresformeln der DRV](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/07_AktuelleWerte/D-G/awert_glzre.html?nn=1504662) in Euro ein. Bei Monatslohn L ergibt sich 2015 die Basis 1,2716875 × L − 230,934375 und 2016 die Basis 1,2759625 × L − 234,568125. Die Umsetzung in [abgaben.py](abgaben.py) interpoliert dagegen ganzzahlig zwischen den Grenzen. Die Gegenrechnung rundet die Basis kaufmännisch auf Cent. Sie verdoppelt für jeden Zweig den gerundeten halben Beitrag und zieht den gerundeten Arbeitgeberanteil aus dem tatsächlichen Lohn ab. Den KV-Zusatzbeitrag und gegebenenfalls den Kinderlosenzuschlag berechnet und rundet sie einzeln auf der reduzierten Basis.

### Fünf externe Beispiele

Die Tabelle zeigt sämtliche Beträge in Euro. Ausgangswert ist das monatliche sozialversicherungspflichtige Entgelt vor Anwendung der Zweiggrenzen. KV und PV enthalten die jeweils anfallenden Zuschläge.

| Quelle | Entgelt | KV | PV | RV | AV |
|---|---:|---:|---:|---:|---:|
| Gemeinsames Rundschreiben, Beispiel 8, 2015 | 550,00 | 32,00 | 5,71 | 36,17 | 5,81 |
| Lohn-Info, Januar 2016 | 600,00 | 39,56 | 5,43 | 43,20 | 6,94 |
| MICRODAT, Januar 2015, Fall 1 | 3.669,64 | 300,91 | 43,12 | 343,11 | 55,04 |
| MICRODAT, Januar 2015, Fall 2 | 4.208,17 | 338,26 | 48,47 | 393,46 | 63,12 |
| MICRODAT, Januar 2015, Fall 3 | 3.234,76 | 265,25 | 38,01 | 302,45 | 48,52 |

- Das [Rundschreiben, S. 35–36](https://www.deutsche-rentenversicherung.de/SharedDocs/Downloads/DE/Fachliteratur_Kommentare_Gesetzestexte/summa_summarum/rundschreiben/2014/dezember_gleitzone_ab_2015.pdf?__blob=publicationFile&v=1#page=35), nutzt 0,8 % KV-Zusatz und einen Kinderlosenzuschlag. Dieser Fall war bereits Bestandteil der [bisherigen Tests](../../../../test_recht2015.py). Der KV-Wert ist wegen der unterschiedlichen Kassenannahme nicht direkt mit den 0,9 % im GETTSIM-Raster vergleichbar.
- [Lohn-Info, Beispiel für Januar 2016](https://www.lohn-info.de/gleitzone_2016.html), verwendet 1,1 % KV-Zusatz und keinen Kinderlosenzuschlag. Hier ergeben auch die einzeln gerundeten GETTSIM-Beträge zusammen 95,13 €. Bei der KV liegt GETTSIM aber einen Cent darüber, bei der AV einen Cent darunter. Die Summe verdeckt beide Abweichungen.
- [MICRODAT, Beitragsabrechnung S. 54](https://www.microdat.de/wp-content/uploads/2016/04/Musterauswertungen_LOHN.pdf#page=54) und [Lohnjournal S. 58](https://www.microdat.de/wp-content/uploads/2016/04/Musterauswertungen_LOHN.pdf#page=58), mit 0,9 % KV-Zusatz und ohne Kinderlosenzuschlag. Die drei Fälle prüfen nur die Abzüge aus den ausgewiesenen SV-Entgelten. Gehaltsbestandteile, Zusatzversorgung, Steuern, Regionalmerkmale und die Bildung des SV-Bruttos bleiben außerhalb des Vergleichs. Die RV- und AV-Entgelte liegen unter beiden regionalen Bemessungsgrenzen.

**Warum ein einziger Cent so häufig vorkommt.** Für Fall 2 sind bei der KV nur 4.125 € anzusetzen. Der veröffentlichte Beleg trennt 301,13 € und 37,13 €. Das ergibt 338,26 €. Bei gemeinsamer Multiplikation mit 8,2 % entstehen 338,25 €. Alle 5.768 KV-Vergleiche des Jahres 2015 ab der KV-Grenze wiederholen diesen einen Unterschied.

## Gegenprobe im vollständigen Raster

Die Angaben zählen Differenzen der GETTSIM-Endbeträge zur Dezimalrechnung nach Cent-Rundung. Beschäftigte über 23, ohne oder mit einem Kind, ein voller Monat, ein gewerblicher Job, Rentenversicherungspflicht auch im Minijob, Rechengrößen West außerhalb Sachsens. Die Zusatzbeiträge entsprechen den Modellannahmen von 0,9 % bzw. 1,1 %.

| Entgeltbereich | Dezember 2015 | Januar 2016 | Größter Abstand |
|---|---:|---:|---:|
| Bis 450 € | 2 | 2 | 1 Cent |
| Über 450 € bis 850 € | 1.630 | 1.635 | 2 Cent |
| Über 850 € bis unter die KV-Grenze | 2.868 | 2.971 | 1 Cent |
| Ab der KV-Grenze | 5.768 | 0 | 1 Cent |
| Gesamt | 10.268 | 4.608 | 2 Cent |

Die vier Minijobdifferenzen entstehen beim selben Entgelt von 100,01 € mit zwei Kindermerkmalen und zwei Jahren. Bei einer Mindestbasis von 175 € entstehen 32,73 € Gesamtbeitrag und 15,00 € Arbeitgeberanteil. Die Differenz von 17,73 € liegt einen Cent über dem erst am Ende gerundeten Wert. Für diesen Centfall fehlt eine externe Musterabrechnung.

Die Gegenrechnung ist ein technischer Nachbau aus denselben historischen Regeln. Die 14.876 Differenzen sind keine voneinander unabhängigen Fehler. Die externen Beispiele sind veröffentlichte Muster, keine Stichprobe realer Abrechnungen. Sonderfälle wie Teilmonate, Beschäftigungen in Sachsen, mehrere Arbeitgeber oder Einmalzahlungen sind nicht geprüft. Die unabhängige fachliche Prüfung bleibt offen.

## Reproduktion ab Projektstamm

Python ab 3.9. Ohne Optionen läuft der Vergleich gegen die fünf übertragenen Beispiele. Für die PDF-Prüfung werden zusätzlich curl und pdftotext aus Poppler benötigt. Die CSV stammt aus dem [vollständigen GETTSIM-Lauf](Referenzen.md). Nur die Ergebnisbeträge und Verfahrensparameter der Beispiele werden in der Software hinterlegt.

```sh
python3 -B -m unittest pilot.test_beitragspruefung2015
ziel=output/forschung/fortsetzung/beitraege
mkdir -p "$ziel"
curl -fL https://www.microdat.de/wp-content/uploads/2016/04/Musterauswertungen_LOHN.pdf -o "$ziel/muster.pdf"
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.beitragspruefung \
    --muster "$ziel/muster.pdf" --details output/forschung/pruefstand/gettsim/details.csv > "$ziel/bericht.json"
```

Der PDF-Abgleich prüft die Dateiprüfsumme, alle fünf Spalten der drei Lohnjournalzeilen und die KV-Aufteilung im zweiten Fall. Die CSV-Prüfung verlangt alle vier Versicherungszweige in der ursprünglichen Reihenfolge, kontrolliert die Projektbeträge erneut und rundet die externen Rohbeträge wie im Ausgangsvergleich. Ausgelassene Prüfungen bleiben im JSON leer. Abweichungen des Projekts von den Beispielwerten oder der Dezimalrechnung beenden das Programm mit Fehlerstatus. GETTSIM-Differenzen bleiben im Bericht ausgewiesen.
