# Prüfauftrag für die Arbeitsfassung 0.3.1

**P11 · Paketfassung 5 vom 23.12.2026 · Offen.** Die Forschungsleitung bittet um getrennte Befunde je Aussage. Besetzung, Unabhängigkeit, Auftragserteilung, Übergabe, Rückmeldungen und Entscheidung stehen aus. Das [bisherige Verfahren](README.md) gilt für die fünf Grundproben. Dieser Zusatz erweitert den Gegenstand auf Konzept 0.3, ausgewählte Regeln aus R0, die Rechnungen R1 und R2 sowie die Lebensmittelsteuer. Der frühere Aufwand umfasst diese Erweiterung noch nicht.

Fassung 4 übernimmt die aktualisierte R2-Rechnung und ihre Dokumentation aus PR #94. Die verlinkten Kalibrierungsdaten liegen separat im Repository. Dateiauswahl und Prüfauftrag bleiben gegenüber Fassung 3 unverändert.

Fassung 5 kennzeichnet die Wahldemo als Teil des KI-Experiments und aktualisiert die Darstellung des Links zur eigenen Simulation. Die [Vorfassung 4](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/8f45a8f450c1c6baa7e6e37c3384574c80c31a7f/forschung/p11/paket.json) bleibt abrufbar. Die 160 ausgewählten Dateien, Rechenregeln und Prüfaufträge bleiben in ihrem Umfang unverändert. Es liegen weiterhin keine externen Befunde oder Freigaben vor.

## Ergänzende Prüfungen zu Fassung 5

Vor Einsicht in die Zuordnung die [EVS-Originaltabellen](../machbarkeit/evs2023/EVS-2023.xlsx) getrennt auswerten. Haushaltszahlen und Einheiten in beiden Darstellungen abgleichen. Je eine plausible und eine gemischte Warenposition unabhängig am historischen Recht und am Programm prüfen. Danach mit den [Befunden](../machbarkeit/evs2023/README.md) vergleichen. Für die [Preisstudien](../machbarkeit/evs2023/Preisstudien.md) zwei getrennte Volltextsichten und dokumentierte Gegenbefunde verlangen. Rechenproben und bundesweite Verteilung getrennt beurteilen.

## Vor der Einsicht

Die Leitung hält die vollständige Revision und Paketkennung getrennt fest. Prüferinnen und Prüfer erklären mögliche Bindungen vorab und dokumentieren Umfang und Ausnahmen im [Prüfbogen](votum.md). Autorenschaft und fachliche Abnahme trennen. Wer an einer Rechnung mitgewirkt hat, kann sie erläutern. Das Votum gibt eine unbeteiligte Fachperson ab. Keine personenbezogenen Unterlagen ins Repo übernehmen.

1. **Programm und Recht.** Zwei Personen übersetzen die Originalstelle auf Seite 24 des [Programms](https://www.spd.de/fileadmin/Dokumente/Beschluesse/Programm/2025_SPD_Regierungsprogramm.pdf#page=24) vor Einsicht in die Codierung getrennt in Personenkreis, Ware, Betrag, Zeitpunkt und Ausnahmen. Abweichungen durch eine dritte Person klären. Für die spätere Prüfung der sieben Programme zuerst Regeln mit möglichem Vorzeichenwechsel und zusätzlich je Partei und Themenfeld auch übereinstimmende und ausgeschlossene Textteile ziehen. Ziehung, Nenner und Ausfälle vorab dokumentieren.
2. **Finanzwissenschaft.** Eigene Handwerte für 107 € bei keiner, halber und voller Weitergabe sowie einen selbst gewählten Rundungsfall festhalten. Jeweils Endpreis, Erlös und Staat vergleichen. Bei R2 H1 ohne Antrag mit passender und unpassender Referenz prüfen. Den Betrag und das Vorzeichen vor und nach Finanzierung getrennt berichten.
3. **Statistik und Arbeitsmarkt.** Die EVS-Warengruppe gegen den Teilkorb und die gemeinsame Verteilung gegen die Ränder prüfen. Für L1 alle Jobs, Wechsel und unbeobachtete Monate abgrenzen. Preise, Verhalten und Persistenz benötigen unabhängige Zielwerte. Die Liste M1.sha256 dokumentiert einen getrennten lokalen Stand. Das ZIP enthält keine M.1-Laufdaten. Ohne Zusatzmaterial bleibt diese Replikation ausdrücklich offen.
4. **Sozialforschung.** Für K1 die Entlastung vor Ort und die Folgen für Nachbarorte bei fehlenden Tagesnachweisen getrennt prüfen. Vor neuen Daten für L1 und K1 Relevanzgrenze, Ausfälle, unabhängige Einheiten und den Umgang mit gemeinsamen Störungen festlegen. Teststärke und Intervallabdeckung im vorgesehenen Design überprüfen.

## Technische Wiederholung im entpackten Paket

```sh
python3 -B forschung/p11/pruefen.py
python3 -B forschung/programmauftrag/r1/pruefen.py
python3 -B forschung/programmauftrag/r2/pruefen.py
python3 -B forschung/machbarkeit/pruefen.py
python3 -B -m unittest discover -s forschung
node forschung/test_demo.cjs
```

Der Auszug aus R0 dient dem Quellenabgleich und den ausgewählten Rechnungen. Für die vollständige Erstsichtung und alle Querverweise die vereinbarte Git-Revision verwenden. Geschützte Einzeldaten gehören in die zugelassene Umgebung.

| Aussage | Eigener Sollwert und Quelle | Abweichung, Richtung und Schwere | Grenze, Nachprüfung und Votum |
|---|---|---|---|
| Begünstigter Teilkorb und Preisweitergabe | | | |
| Verteilung und Finanzierungsweg | | | |
| Lohnausfall und Dauer | | | |
| Betreuungsverbund | | | |

Befunde außerhalb der belegten Reichweite sperren die jeweilige Aussage. P12 dokumentiert die spätere Leitungsentscheidung getrennt vom Fachurteil. Der Beschluss über die Arbeitsreihenfolge erteilt keine fachliche Freigabe.
