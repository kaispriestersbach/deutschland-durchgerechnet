# Was die Haushalte tatsächlich ausgaben

**EVS 2023 · Explorative Gegenprüfung vom 23.12.2026 zu [#91](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/91).** Die [Feinanschreibung des Statistischen Bundesamts](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Publikationen/Downloads-Konsumausgaben/statistischer-bericht-evs-feinanschreibung-nahrungsmittel-getraenke-tabakwaren-2152603239005.html) weist für 9.965 erfasste Haushalte monatlich im Mittel 333,77 € für Nahrungsmittel aus. In der niedrigsten Einkommensklasse sind es 175,51 €, ab 5.000 € Haushaltsnettoeinkommen 468,09 €. Alleinlebende geben durchschnittlich 202,57 € aus, Paare mit Kindern 492,66 €. Diese Beträge gelten je Haushalt. Größe, Zusammensetzung und Einkommen variieren gemeinsam.

[Ausgabenprofile lesen](Profile.md) · [Warengruppen prüfen](waren.csv) · [Preisstudien vergleichen](Preisstudien.md) · [Studienplan](../Studie.md)

Die amtliche Veröffentlichung vom 16.06.2026 lag am 22.02.2025 noch nicht vor. Die bereits ausgewerteten Zahlen eignen sich zur Entwicklung und späteren Gegenprüfung. Für einen historischen Wahlvergleich und eine unabhängige Validierung bleiben sie gesperrt.

## Was in den Zahlen steckt

Quelle aller EVS-Auszüge ist die [unveränderte Arbeitsmappe](EVS-2023.xlsx), © Statistisches Bundesamt (Destatis), 2025, siehe Impressum. [Qualitätsbericht zur EVS](https://www.destatis.de/DE/Methoden/Qualitaet/Qualitaetsberichte/Einkommen-Konsum-Lebensbedingungen/einkommens-verbrauchsstichprobe-2023.pdf?__blob=publicationFile&v=4#page=28). Die Prüfsumme der heruntergeladenen Datei steht in [quelle.py](quelle.py). Die Auswertung liest alle neun Tabellenpaare jeweils in der Druckansicht und im maschinenlesbaren Blatt. Ein neuer Datenstand verlangt eine neue Prüfung.

| Datei | Einheit und Bezug |
|---|---|
| [basis.csv](basis.csv) | 36 Zeilen aus 63231-b01. Erfasste Haushalte, Hochrechnung in Tausend in beiden Fassungen und Personen je Haushalt in Zehnteln. |
| [waren.csv](waren.csv) | 191 Betragszeilen aus 63231-01, darunter Summen, Unterpositionen und Auslandsvermerk. Beide Zeilennummern, Betrag, Anteil, Menge, Einheiten, Qualitätszeichen und erster Rechtsabgleich. |
| [gruppen.csv](gruppen.csv) | 1.475 Beobachtungen aus 63231-02 bis 08. Je Gruppenwert 25 Positionen, Druckzelle des Betrags und Verweis auf die feinere Tabelle. |
| [profile.csv](profile.csv) | 59 Spalten der sieben Tabellen einschließlich wiederholter Gesamtwerte und überlappender Untergruppen. Fehlende Basiswerte bleiben leer. |
| [szenarien.csv](szenarien.csv) | 25 Spalten aus 04 bis 06 nach Weglassen wiederholter Gesamtspalten, je zwei alternative Körbe und drei Weitergabeannahmen. |

Alle Beträge sind monatliche Bruttoausgaben in Cent, Anteile in Zehntelprozent und Mengen in Zehnteln der angegebenen Einheit. Leere Statusfelder kennzeichnen reguläre Werte. Klammern kennzeichnen eingeschränkte Aussagekraft. Ein Minuszeichen für nichts vorhanden und ein Schrägstrich für einen nicht ausgewiesenen Wert bleiben unterscheidbar. Beide erhalten keinen numerischen Ersatz. X bezeichnet eine nicht sinnvolle Angabe. Weder „darunter“ noch übergeordnete Summen zu ihren Teilbeträgen addieren.

Der breitere Posten mit Getränken und Tabakwaren beträgt hier 429,84 €. Die [andere EVS-Tabelle](../Bevoelkerung.md) liefert 436 € und Dezile. Die Feinanschreibung unterscheidet acht Einkommensklassen. Zwischen den Tabellen werden weder Anteile noch Gewichte übertragen. Aus den getrennten Mittelwerten lässt sich keine gemeinsame Verteilung von Einkommen, Haushaltstyp und Produkten rekonstruieren.

## Zwei Widersprüche im Original

1. **Haushalte mit 1.000 bis unter 1.300 € netto.** In 63231-b01, C12 stehen 2.341 Tausend, in csv-63231-b01, G9 stehen 3.241 Tausend. Mit dem zweiten Wert ergeben die acht Klassen zusammen 41.737 Tausend Haushalte und 330,52 € Nahrungsmittelausgaben. Das widerspricht der Gesamtzeile. Beide Werte und ein Warnfeld bleiben erhalten. Nur die interne Kontrolle verwendet C12. Die Angabe bleibt bis zur Klärung durch Destatis offen. Das Gruppenmittel von 183,45 € steht unabhängig davon in 63231-04, D7.
2. **Kaffeegruppe.** Bei der Mengenangabe 935 weist 63231-01, B166 Gramm aus, csv-63231-01, E161 dagegen X. Die Beträge stimmen überein. Aus der Menge wird kein Preis abgeleitet.

Drei getrennte Gegenrechnungen verwenden jeweils disjunkte Gruppen. Ausgewiesen ist die Summe der Produkte aus Gruppenmittel und hochgerechneter Haushaltszahl geteilt durch deren Summe. Die Kontrollgrenze berücksichtigt die Rundung auf Cent und Tausend Haushalte. Sie beschreibt allein die rechnerische Genauigkeit.

| Achse und Spalten | Erfasst | Tausend Haushalte | Monatsmittel in € |
|---|---:|---:|---:|
| Gesamtzeile | 9.965 | 40.836 | 333,77 |
| Größe 02 C–G | 9.965 | 40.836 | 333,7651 |
| Nettoeinkommen 04 C–J mit C12 | 9.965 | 40.837 | 333,7614 |
| Typ 05 C, F, H, I, J | 9.965 | 40.837 | 333,7680 |

## Welche Waren kämen für die Reform infrage?

Der [erste Abgleich](steuer.py) verwendet die Zeilen der konkreten Veröffentlichung. Die amtliche Tabelle liefert keine eindeutige Zolltarifzuordnung je Kauf. Ausgangspunkt für Lieferungen im Inland sind [§ 12 Abs. 1 und Abs. 2 Nr. 1 UStG](https://www.gesetze-im-internet.de/ustg_1980/__12.html) und [Anlage 2](https://www.gesetze-im-internet.de/ustg_1980/anlage_2.html). Die Nummern in der Datei verweisen auf diese Anlage. Für den zeitlichen Vergleich siehe [UStH 2023](https://ao.bundesfinanzministerium.de/usth/2023/A-Umsatzsteuergesetz/IV-Steuer-und-Vorsteuer/Paragraf-12/paragraf-12-anlage-2.html) und den [Fassungsvergleich zum 01.01.2025](https://www.buzer.de/gesetz/5509/al210320-0.htm). Die Prüfung der historischen Warenpositionen und der Programmauslegung durch zwei unabhängige Personen steht aus.

| Einordnung | Zeilen | Beispiel und Begründung |
|---|---:|---|
| Kandidat | 104 | Brot unter Nr. 31, modelliert mit 7 %. Bei zusammengefassten Gruppen ist die Einordnung nur eine Prüfannahme. |
| Offen | 61 | Nr. 3 und 28 enthalten Ausnahmen bei Meeresfrüchten und Kaviar. Bei Milchmischgetränken ist unter Nr. 35 der Anteil von mindestens 75 % Milch oder Milcherzeugnissen zu prüfen. |
| Reformumfang offen | 4 | Kaffee und Tee zur Zubereitung können unter Nr. 12 fallen. Ihre Einbeziehung in die politische Forderung bleibt offen. |
| Ausgeschlossen | 22 | Etwa Säfte nach der Ausnahme in Nr. 32, abgepacktes Wasser nach Nr. 34, Tabak und der Auslandsvermerk. |

Diese Zählung misst die Dokumentation der Zeilen. Sie ergibt keinen Anteil am Umsatz. Nur für Getreide gibt es in den gröberen Haushaltstabellen eine als Kandidat markierte Nahrungsmittelgruppe. Eine darin enthaltene Restposition bleibt ungeklärt. Auch die 6,01 € für Käufe im Ausland betreffen sämtliche Waren zusammen und lassen sich keiner einzelnen Gruppe abziehen. Der begünstigte Inlandsbetrag bleibt für jede Gruppe leer.

## Wie viel würde eine Weitergabe rechnerisch ändern?

Für die Rechenprobe gelten entweder alle 57,04 € der Getreidegruppe oder alle 333,77 € Nahrungsmittelausgaben fiktiv als im Inland begünstigt. Bei festen Mengen und vollständiger Weitergabe von 7 auf 5 % wären das 1,07 € beziehungsweise 6,24 € weniger pro Monat. Die Körbe überschneiden sich und bilden keine Unter- oder Obergrenze. Der [Rechner](modell.py) nutzt die [Rundung der Fallstudie](../studie.py) je Monatsmittel. Bei Getreide ergibt sich durch getrennte Cent-Rundung ein Cent Mindererlös. Die Summe aus Ersparnis und Erlösänderung entspricht stets dem Steuerausfall.

Die Weitergabe wird in Basispunkten angegeben. 0, 5.000 und 10.000 bedeuten 0, 50 und 100 %. Die [Literatursichtung](Preisstudien.md) rechtfertigt keine feste Quote. Einkaufsreaktionen, Gegenfinanzierung, Stichprobenunsicherheit und Verteilungswirkungen innerhalb der Gruppen bleiben offen.

## Wiederholen

Im Projektstamm mit Python ab 3.9 ohne Netzzugriff ausführen. Der erste Befehl vergleicht alle abgeleiteten Dateien bytegenau. Der zweite erneuert sie bei beabsichtigten Änderungen.

```sh
python3 -B forschung/machbarkeit/evs2023/pruefen.py
python3 -B forschung/machbarkeit/evs2023/pruefen.py --schreiben
```
