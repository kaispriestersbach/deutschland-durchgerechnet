# E2 · Reichen passende Regionsanteile für eine Hochrechnung?

[Auftrag #18](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/18) · [Prüfplan](plan.json) · [Kunstfälle](muster.json) · [Prüfwerte](pruefwerte.json) · [Rechnung](struktur.py) · [Tests](../test_e2.py)

**Synthetische Vorarbeit vom 20.12.2026.** Beide Regionsränder stimmen nach der Kalibrierung genau. In sechs von acht Gruppen scheitert mindestens eine zusätzliche Prüfung. Im Beispiel fehlt eine ganze Kombination trotz korrekter Ränder. Es gibt keinen Datenzugang, keine unabhängige Prüfung und keine Hochrechnung für Deutschland.

## Zwei getrennte Bestände

**E2** verwendet 26 erfundene Haushalte mit 50 Personen und 26 Jobs. Erhebungsjahr 2025, Einkommensmonat Dezember 2024. Die Beträge sind vorgegebene verfügbare Modellbeträge in Cent für diesen Monat. Die Kategorien für Arbeitsstunden und Haushaltszusammensetzung beziehen sich ebenfalls auf diesen Monat. Spätere Erhebungsjahre sind kein Beleg für die Verfügbarkeit einer Datenfassung am 22.02.2025. Die Fälle dienen allein der technischen Entwicklung.

Die erste Stelle N oder S bezeichnet ein künstliches Gebiet. A steht für eine alleinlebende Person, F für zwei Erwachsene mit einem Kind unter 14. Eine Person arbeitet im Modell unter 30 Wochenstunden (T) oder mindestens 30 (V). Die zweite erwachsene Person hat im Modell keinen Job. Im Familienfall gibt es zwei Steuerfälle, das Kind ist für die Zuordnungsprobe mit dem ersten Elternteil erfasst. Eine Leistungsgemeinschaft je Haushalt ist vorgegeben. Insgesamt entstehen 38 Steuerfälle und 26 Leistungsgemeinschaften. Die Zuordnungen testen Schlüssel und unterstellen weder Veranlagung noch Leistungsanspruch.

**B4** bleibt ein separater Schlüsseltest ohne E2-Gewichte. [24 Musterhaushalte](../b4/README.md) mit jeweils einem Erwachsenen erhalten für die Probe je einen künstlichen Steuer- und Leistungsfall. Es gibt je einen Haushalt im Juli 2024, 21 im Februar 2025 und zwei im Januar 2027. Die Prüfung kontrolliert jeden Monat separat. Eine Person mit zwei Jobs hat genau eine Personenkennung. Jedes Mitglied gehört genau einem Haushalt und je einem Fall der beiden Arten an. Fehlende, doppelte, haushaltsfremde und Kindern zugeordnete Jobs werden zurückgewiesen, soweit die festgelegten B4-Eingaben und Schlüssel dies erkennen lassen. Die Muster haben kein tatsächliches Erhebungsjahr. Es gibt keinen Abgleich von Personen oder Einkommen zwischen B4 und E2.

## Kalibrierung und unabhängiger Rechenweg

1. Die künstlichen Startgewichte ergeben in N zusammen 25 und in S 10 Gewichtseinheiten. Der [Plan](plan.json) setzt die Ränder auf 50 und 10. Das Gewicht jedes Haushalts wird mit dem Faktor Zielrand geteilt durch Ausgangsrand multipliziert, in N mit 2 und in S mit 1. Das sind Testgewichte ohne Bevölkerungseinheit.
2. Erst nach dieser Rechnung liest das Programm die [separaten Prüfwerte](pruefwerte.json). Ihre Kombinationen aus Gebiet, Typ und Arbeitsumfang gehen nicht in die Kalibrierung ein. Die Werte sind konstruierte Entwicklungstests und waren beim Aufbau bekannt. Es gibt keine zurückgehaltenen echten Beobachtungen.
3. Das gewichtete Quantil ist der kleinste Betrag, bei dem der kumulierte Anteil mindestens 10, 50 oder 90 Prozent erreicht. Der zweite Rechenweg legt jeden Betrag entsprechend seinem kleinen ganzzahligen Prüfgewicht aus und nimmt die aufgerundete Rangposition. Beide müssen auf den Cent übereinstimmen. Diese Rangprobe vergrößert die Fallzahl nicht.
4. Die effektive Fallzahl nach der [Näherung von Kish, ONS Gleichung 12](https://www.ons.gov.uk/file?uri=%2Fmethodology%2Fmethodologicalpublications%2Fgeneralmethodology%2Fsurveymethodologybulletin%2Fsmb75spring2016.pdf#page=51) ist das Quadrat der Gewichtssumme geteilt durch die Summe der Gewichtsquadrate. Sie misst hier nur die Gewichtskonzentration. [Schichtung, Cluster und Zusammenhang von Gewichten und Zielgröße](https://search.r-project.org/CRAN/refmans/svyweight/html/eff_n.html) brauchen gesonderte Varianzschätzungen.

**Handkontrolle N-A-V.** Nach der Kalibrierung tragen die vier Beträge 1.900, 2.200, 2.600 und 3.300 € die Gewichte 2, 4, 2 und 4. Die Positionen 2, 6 und 11 ergeben 1.900, 2.200 und 3.300 €. Die effektive Fallzahl beträgt 144 / 40 = 3,6. Der erste Prüfwert 1.890 € weicht genau um den erlaubten Testbetrag ab.

## Vor dem Vergleich festgelegte technische Grenzen

Zulässig sind höchstens ein Prozentpunkt Fehler am Anteil der Zelle an allen 60 Gewichtseinheiten und höchstens 10 € absolute Abweichung **je** Quantil. Bei weniger als drei vollständigen Fällen, einer effektiven Fallzahl unter drei oder fehlender Unterstützung werden die Ergebnisquantile unterdrückt. Ein Einzelgewicht über der Hälfte des Zellgewichts oder ein fehlender Betrag sperrt die Übergabe. Diese Grenzwerte sind Testkonventionen. Die JSON-Dateien sind über SHA-256 an den Rechenweg gebunden.

| Gruppe | Ist / Soll in Gewichtseinheiten | Technischer Befund |
|---|---:|---|
| N-A-T | 8 / 8 | Beide Rechenwege und alle Prüfwerte stimmen. |
| N-A-V | 12 / 12 | P10 liegt genau auf der zulässigen Fehlergrenze. |
| N-F-T | 8 / 9 | Ein fehlender Betrag und abweichender Anteil. Ergänzungen verändern den Median. |
| N-F-V | 22 / 21 | Ein Haushalt trägt 16 von 22 Einheiten. Effektiv bleiben rund 1,81 Fälle. |
| S-A-T | 4 / 4 | Der Median liegt mit 1.150 € um 20 € unter der Referenz. |
| S-A-V | 2 / 2 | Nur zwei Haushalte. |
| S-F-T | 4 / 3 | Anteil um rund 1,67 Prozentpunkte zu hoch. |
| S-F-V | 0 / 1 | Keine Beobachtung. Gewichtung kann diese Lücke nicht schließen. |

Für N-F-T sind 1.500, 1.600 und 1.900 € bekannt. Bei vollständigen Fällen ergibt sich ein Median von 1.600 €. Ersetzt man die Lücke mit dem kleinsten bzw. größten beobachteten Betrag der Zelle, erhält man 1.500 bzw. 1.600 €. Diese Varianten prüfen Empfindlichkeit. Sie setzen weder einen Nullbetrag noch eine plausibilisierte statistische Ergänzung voraus.

Die empirische [P10-Prüfung STRUKTUR](../../forschung/p10/README.md) bleibt gesperrt. Toleranz und Mindestvorteil sind dort unbestimmt. Vor realer Anwendung braucht es getrennte Entwicklungs-, Kalibrierungs- und Prüfverbünde, einen Vergleich mit der Vorperiodenfortschreibung, zugelassene Daten, vorab begründete Grenzen und Stichprobenintervalle je Zelle. Die Jobverteilung der Verdiensterhebung und die Haushaltsverteilung sind getrennt zu validieren.

## Warum die gemeinsame Verteilung offen bleibt

Die [Dateninventur P03](../../forschung/p03/README.md) beschreibt Arbeitszeiten, Betreuungsbedarf und soziale Lage mit unterschiedlichen Einheiten, Zeitfenstern und Zugangsrechten. Es liegen keine gemeinsam beobachteten Fälle für diesen Dreiervergleich vor. Zwei künstliche Tabellen zeigen das Problem. Die Stellen bedeuten Vollzeit, Betreuungslücke und materielle Belastung, jeweils als Ja oder Nein.

| Welt | Vier Kombinationen | Alle drei zugleich |
|---|---|---:|
| I | 000, 011, 101, 110 | 0 von 4 |
| II | 001, 010, 100, 111 | 1 von 4 |

In beiden Welten trifft jedes Merkmal auf zwei Fälle zu. Sogar alle paarweisen Tabellen sind identisch. Trotzdem unterscheiden sich die Dreifachanteile. Das ist ein Gegenbeispiel zur Identifizierbarkeit aus Randverteilungen. Daraus folgt keine reale Häufigkeit und keine empirische Spanne. Verknüpfungen über ähnliche Einkommen, Wohnorte oder Haushaltsformen bleiben gesperrt.

## Ausführen und Übergabe an E4

Python ab 3.9 im Projektstamm. Der [Prüfer](pruefen.py) verwendet ausschließlich den [E1-Ersatzweg](../e1/README.md) und die festgelegten Projektdateien. Er nimmt keine freien Datensätze an. Unbekannte Ausgabezwecke werden abgewiesen. Änderungen oder zusätzliche Ausgabefelder scheitern im Vergleich mit der vollständigen Neuberechnung.

```sh
python3 -B pilot/e2/pruefen.py
python3 -B pilot/e2/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_e2.py'
```

`from pilot.e2.pruefen import fuer_e4` liefert mit `fuer_e4()` den Prüfplan und die acht Gruppen. Nur N-A-T und N-A-V enthalten unter `werte` sortierte Paare aus `basis_cent` und `gewicht` ohne Haushalts- oder Personenkennungen. Alle anderen Gruppen liefern `null` samt Sperrgründen. Die beiden bestandenen Gruppen sind **keine Ersatzbevölkerung**. Sie dürfen nur für getrennte technische Rechenbeispiele dienen. Nationale Summen und individuelle Verknüpfungen haben in dieser Schnittstelle keinen Ausgabepfad.
