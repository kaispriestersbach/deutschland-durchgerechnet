# Daten und Rechenweg für die Gegenproben zu #81

[Ergebnisse und Grenzen](README.md) · [Programme und Auslegungen](../Methode.md) · [Informationsschluss](../../r0/p1/Rahmen.md)

Der Informationsschluss für die Hauptrechnung ist der 22.02.2025. Die Ausgabe der Bundesbank vom April 2025 dient ausschließlich der nachträglichen Prüfung in den beiden Dateien mit dem Präfix `nachprobe`. Online verfügbare Fassungen, Preisreihen und die aus R2 übernommenen Tarifstände müssen vor einer historischen Freigabe auf ihre damalige Verfügbarkeit geprüft werden.

## Haushaltsbefragung der Bundesbank

Aus der [PHF 2021, Monatsbericht April 2023](https://publikationen.bundesbank.de/caas/v1/media/908138/data/e2e165ebfd607a852c0d780284d610a8#page=22) stammen die [Quantilgrenzen](schwellen.csv) und [Gruppenwerte](phf.csv). 4.119 Interviews. Seitenzahlen der gedruckten Ausgabe, Beträge in Euro je Haushalt. Das Jahreseinkommen ist brutto. Beim Vermögen zählen Bestände nach Schulden.

| Seite | Verwendung |
|---|---|
| 46 | Perzentile 5 bis 95 als Intervallgrenzen und veröffentlichte Gesamtmittel |
| 47 | Nettovermögen nach Vermögensrang sowie Mittel und Median nach Bruttorang |
| 48, 50 | Anteil der Eigentümer in Prozent und bedingtes Mittel des Finanz- bzw. Betriebsvermögens nach Vermögensrang |
| 56 | Brutto nach Bruttorang sowie Mittel und Median nach Vermögensrang |

**Randverteilungen.** Die sechs Gruppen umfassen 20, 20, 20, 20, 10 und 10 % der Haushalte. [Der Code](verteilung.py) zerlegt jeden Rand in 15 Intervalle mit je einem repräsentativen Betrag. In den mittleren Gruppen wird die relative Lage im jeweiligen Intervall so bestimmt, dass das Gruppenmittel stimmt. Unten werden die Mittelpunkte für 5–10 und 10–20 verwendet und die ersten 5 % als Rest berechnet. Dadurch sind 5 % der Vermögen nicht positiv, gegenüber rund 6,5 % im Bericht (S. 32). Publizierte Grenzen beschränken die Repräsentanten. Die Quantile der diskreten Verteilung selbst können davon abweichen.

Für 90–95 gilt der Intervallmittelpunkt. Ab Rang 99 werden die folgenden **frei gewählten** Mittel angesetzt. Das Intervall 95–99 trägt den Rest zum Mittel des obersten Zehntels. Ungeordnete oder grenzverletzende Beträge brechen den Lauf ab.

| Merkmal in Mio. € | 99–99,9 | 99,9–99,99 | 99,99–100 |
|---|---:|---:|---:|
| Brutto in allen Proben | 0,35 | 0,8 | 2 |
| Vermögen flach | 3,5 | 5 | 8 |
| Vermögen mittel | 4 | 12 | 50 |
| Vermögen konzentriert | 3 | 35 | 200 |

**Verknüpfung.** Die eigenen Gruppenmittel ergeben gewichtet 61.240 € und 316.940 €. Die Mittel nach jeweils anderem Merkmal ergeben 61.180 € und 316.910 €. Die [publizierten Gesamtmittel](ergebnisse/kontrollen.csv) sind 61.100 € und 316.500 €. Rundung und die Annahme exakter Gruppengrößen können zu Abweichungen beitragen. Für ein konsistentes System multiplizieren wir nur die beiden Reihen nach dem jeweils anderen Merkmal mit 61.240/61.180 bzw. 316.940/316.910. Die Rohwerte bleiben im [Abgleich](ergebnisse/abgleich.csv) erhalten.

Die [225 Zellen je Variante](ergebnisse/gewichte.csv) beginnen mit dem Produkt der Randgewichte. Eine iterative Entropieanpassung verändert die Zeilen mit exponentiellen Faktoren, bis das jeweilige Gruppenmittel stimmt, und normiert jede Zeile auf ihre feste Masse. Anschließend erfolgt derselbe Schritt für die Spalten. Die Iteration endet bei einem Zeilensummenfehler unter 10⁻¹¹ und einer Abweichung der Bruttomittel unter einem Cent. Die Tests prüfen beide Richtungen. Die Gewichte summieren sich je Variante auf eins. Sie messen Bevölkerungsanteile im Modell und enthalten keine Information über reale Fallzahlen oder Stichprobenfehler.

Die unabhängige Probe behält das Produkt bei. Die einseitige Probe passt nur Brutto nach Vermögen an und erhält die einzelnen Spaltensummen. Dadurch liegt das mittlere Vermögen des obersten Bruttozehntels rund 214.000 € unter dem angepassten Ziel. Die beidseitige Anpassung löst diesen Fehler konstruktionsbedingt. Die sechs Mediane jeder Richtung bleiben zur Prüfung außen vor. Trotz guter Mittel bleiben Abweichungen bis rund 67.000 € beim Vermögen. Diese Prüfung innerhalb derselben Erhebung ist keine externe Validierung.

Der [Gini und die Spitzenanteile](ergebnisse/spitze.csv) beziehen sich auf die diskreten Ausgangsverteilungen. Die Überschneidung misst den Anteil der vermögendsten x Prozent, der zugleich zu den einkommensstärksten x Prozent gehört. In der [nachträglichen Probe](ergebnisse/nachprobe_spitze.csv) halten wir das Vermögen der unteren 90 % fest. Ihr Beitrag zum Gesamtmittel geteilt durch 0,396 ergibt das neue Gesamtmittel für den [Vergleichswert von 60,4 %](https://publikationen.bundesbank.de/publikationen-de/berichte-studien/monatsberichte/monatsbericht-april-2025-954594?article=vermoegen-und-finanzen-privater-haushalte-in-deutschland-ergebnisse-der-vermoegensbefragung-2023--954598). Den Mehrbetrag verteilen wir gleichmäßig auf entweder 0,1 oder 0,001 % der Haushalte. Beim Teilen eines Intervalls bleiben die bedingten Einkommensanteile erhalten. Die ursprünglichen Vermögensmittel gelten dann ausdrücklich nicht mehr.

## Direkte Steuern und Rangfolge

[Rechenproben](proben.py) verwenden dieselben [Steuerfunktionen](../tarife.py) und Parameter wie die Fallrechnung. Die Personenstruktur im PHF-Raster ist **standardisiert**. Wir behandeln das Brutto vereinfachend als Summe aus Arbeitslohn und Kapitalertrag. Von diesem Brutto weisen wir 2 % des durchschnittlichen Finanzvermögens der Vermögensgruppe als Kapitalertrag zu, höchstens das gesamte Brutto. Die Vergleichsannahmen sind 0 % und 4 %. Der Rest ist Arbeitslohn. So entsteht kein zusätzliches Einkommen. Tatsächliche Renten, Selbständigkeit, Transfers und Abzugsbeträge lassen sich aus diesen Tabellen nicht individuell rekonstruieren.

Für Betriebsvermögen teilen wir jedes Gewicht nach der veröffentlichten Eigentümerquote auf. Bei Eigentümern entspricht der Firmenanteil dem Verhältnis aus bedingtem Betriebswert und mittlerem Nettovermögen der Gruppe, begrenzt auf 100 %. Der Rest zählt als Privatvermögen. Der Strich in der untersten Gruppe wird als Null angesetzt. Das ist eine Zurechnung, keine Beobachtung der Eigentümer. Die Variante „nur privat“ weist den gesamten Betrag privat zu. „Paar“ unterstellt eine bestehende Ehe mit nur einem Verdiener und weiterhin einer vermögenshaltenden Person.

Der Jahresvorteil ist die Steuer im Grundpfad abzüglich der Steuer im Programm. Erst alle direkten Steuern je Fall saldieren, dann Gewinne und Lasten getrennt summieren. Der Gewinnanteil einer Gruppe ist ihre gewichtete Summe positiver Beträge geteilt durch alle positiven Beträge. Für Lasten verwenden wir die Beträge der negativen Salden. Ohne Nenner bleibt das Feld leer. Gewinner- und Verliererquoten zählen hingegen Gewichte innerhalb einer Gruppe. Ranggleiche werden an jeder Schnittstelle proportional einbezogen. Die Gruppen in [gruppen.csv](ergebnisse/gruppen.csv) sind disjunkt je Achse, die oberen 10 / 1 / 0,1 % in [direkt.csv](ergebnisse/direkt.csv) ineinander enthalten. Ausgaben sind gerundet.

## Steuerfälle 2018

[Destatis B 2.1 und B 2.2, S. 22–25](https://www.destatis.de/DE/Themen/Staat/Steuern/Lohnsteuer-Einkommensteuer/Publikationen/Downloads-Lohn-und-Einkommenssteuern/lohn-einkommensteuer-2140710187004.pdf?__blob=publicationFile#page=23), jeweils Zeilen 2 bis 24. [Abschrift](steuer.csv) mit Untergrenze in Euro, Steuerpflichtigen, zu versteuerndem Einkommen und festgesetzter Einkommensteuer bzw. Jahreslohnsteuer in Tausend Euro. Faktor 1 steht für Grundtarif, 2 für Splittingtarif. Der Vergleich mit den Gesamtzeilen abzüglich der ersten Klasse ergibt exakt die Fallzahlen und höchstens 3.000 € Unterschied bei den gerundeten Beträgen. Der SHA-256-Wert des verwendeten PDF ist `b0ea41f15baaa0980c80df6b350b30f19edc70068e3b5ee8b8e9e334eab54ae5`.

Der [Rücktest](ergebnisse/ruecktest.csv) nutzt den [deutschen Tarif 2018 laut OECD, S. 322](https://www.oecd.org/content/dam/oecd/fr/publications/reports/2019/04/taxing-wages-2019_g1g9ff16/tax_wages-2019-fr.pdf#page=324). Für Splittingfälle halbieren wir das Einkommen, ermitteln die Steuer auf ganze Euro und verdoppeln sie. Die Steuerbeträge der Quelle gehen ausschließlich in die Fehlerberechnung ein. Ermäßigungen, Progressionsvorbehalt, Sonderregeln, Lohnsteuerfälle und die Verteilung innerhalb der Klassen können die Abweichungen beeinflussen. Ein Ausgleichsfaktor würde diese Probleme verdecken.

Der [Tarifvergleich](ergebnisse/tarif.csv) wendet auf beide Pfade die R2-Funktionen für 2026 an. Die Veranlagungsart bleibt gleich. Keine Anpassung des Splittings, kein Soli und kein zusätzlicher Kapitalabzug. Die Reihenfolge folgt dem gesamten zu versteuernden Einkommen je Steuerfall. „Mittel“ nimmt den Klassendurchschnitt, „Rand“ verteilt das Gewicht auf beide Klassengrenzen unter Erhalt der Fall- und Einkommenssumme. Bei der offenen Klasse dient das Doppelte des Mittels abzüglich der Untergrenze als zweiter Punkt. Die beobachteten Klassen begrenzen die Aussagekraft innerhalb des obersten Prozents.

„Nominal“ verwendet Euro von 2018. „Kaufkraft“ multipliziert alle Einkommen mit 119,3/98,1 aus dem [VPI 2024 und 2018](https://genesis.destatis.de/datenbank/online/statistic/61111/table/61111-0001) und den Faktoren 1,024 und 1,021 aus dem [HVPI-Modellpfad](../../r0/p1/pfad.csv). Der Wechsel der Indizes ist eine Sensitivitätsannahme. Keine Fortschreibung von Löhnen oder Bevölkerungsgewichten.

## Verbrauch 2018

Für die Fallstudie [#91](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/91) und die Ausgangsbevölkerung [#92](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/92) ist diese Rechnung nur eine öffentliche Orientierung. Die Klassen von 2018 sind keine Dezile. Sie liefern weder den steuerlich begünstigten Teilkorb noch die Einzelgewichte der EVS 2023. Alle hier verwendeten Prüfwerte gelten für spätere Studien als bereits gesehen.

[Destatis EVS 2018, Tabelle 1.3, S. 31–32](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Publikationen/Downloads-Konsumausgaben/evs-aufwendung-privater-haushalte-2152605189004.pdf?__blob=publicationFile#page=31), ergänzend Tabellen 5.8 und 6.1 für Ruhestand und Alleinlebende. [Acht Nettoklassen](evs.csv) aus 52.782 Haushalten, Hochrechnung in Tausend, Ausgaben je Haushalt und Monat in Euro. Die beiden Teilgruppen dienen nur als Summenkontrolle und können sich überschneiden. Die EVS deckt regelmäßige monatliche Haushaltsnettoeinkommen ab 18.000 € nicht ab.

Die [Preisrechnung](ergebnisse/preise.csv) hält Mengen konstant. Ausgangssätze im Modell sind 7 % für Lebensmittel und 19 % für Verpflegung. Die EVS umfasst auch Getränke und andere Positionen mit abweichender Besteuerung. Wir rechnen einmal mit vollständiger Zuordnung der beiden Kategorien, einmal mit halber Zuordnung und einmal ohne Preisweitergabe. Die Ausgangspreise enthalten die Steuer bereits. Bei voller Weitergabe entspricht der neue Preis dem alten multipliziert mit dem Verhältnis der Bruttofaktoren. Die relativen Vorteile beziehen sich auf die gesamten Konsumausgaben.

## Reproduktion

Vom Projektstamm aus, Standardbibliothek und lokale CSV-Dateien genügen.

```sh
python3 -B forschung/programmauftrag/r2/kalibrierung/pruefen.py
python3 -B -m unittest discover -s forschung -p test_r2_kalibrierung.py
```

Der erste Aufruf vergleicht alle elf erzeugten Tabellen byteweise. Mit `--schreiben` werden sie neu erstellt. [Kontrollen](ergebnisse/kontrollen.csv) enthalten technische Toleranzen für die Abschrift und Rundungsdifferenzen, keine statistischen Fehlergrenzen. Die laufende R2-Rechnung prüft zusätzlich Eingabestand, Referenzrolle, Modelljahr und Variante. Eine Reform ohne Antrag in H1 darf ausschließlich mit der Referenz ohne diesen Antrag verglichen werden.
