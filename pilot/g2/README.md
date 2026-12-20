# G2 · Wer pflegt und wie verändert sich das Alterseinkommen?

[Auftrag #27](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/27) · [Jahresrechnung](modell.py) · [Varianten und Prüfung](pruefen.py) · [Tests](../test_g2.py)

**G2.1 vom 20.12.2026.** Sieben erfundene Erwachsene zeigen, weshalb das heutige Gehalt für eine Rentenschätzung nicht ausreicht. Im selben Szenario fällt 2045 je nach unbekannter Vorgeschichte keine oder eine von zwei Personen des Jahrgangs 1968 unter die bewegliche Einkommensgrenze. Das sind Rechenbeispiele ohne Aussage über reale Ansprüche oder Häufigkeiten.

## 48 Varianten mit demselben äußeren Rahmen

Der [G1-Vertrag](../g1/README.md) liefert W2 mit konstantem Außenpfad 2025–2045 für beide Arme. W2 ist hier eine technische Kennung. Der Lauf übernimmt weder nationale Zahlen noch einzelne Personen aus G1. Er ist zeitlich vom historischen Wahlvergleich getrennt. Alle Geldbeträge in der Ausgabe sind ganze Jahrescent in Preisen von 2025. Die Beispielregeln gelten auch nach 2029 unverändert.

| Person | Geboren | Haushalt | Fiktiver Jahreslohn bei Vollzeit | Besonderheit |
|---|---:|---|---:|---|
| A | 1968 | H1 | 36.000 € | Angehörige von T |
| B | 1978 | H1 | 30.000 € | Angehörige von T |
| T | 1955 | H2 | 24.000 € | Bereits seit 2022 im Ruhestand, zeitweise auf Hilfe angewiesen |
| D | 1968 | H3 | 27.000 € | 1998 bis 2007 unbekannt |
| E | 1978 | H4 | 30.000 € | Durchgehende Erwerbsjahre |
| F | 1988 | H5 | 36.000 € | Durchgehende Erwerbsjahre |
| G | 1990 | H6 | 42.000 € | Durchgehende Erwerbsjahre |

Die Biografien beginnen im Kalenderjahr des 20. Geburtstags. Fünf Entscheidungen ergeben 3 × 2 × 2 × 2 × 2 Varianten, alle ohne Wahrscheinlichkeitsgewicht.

1. A oder B pflegt allein, oder beide teilen sich die Arbeit.
2. D hat in allen zehn offenen Jahren den angesetzten Lohn verdient oder keinen Lohn erhalten. Beide Möglichkeiten bleiben im Bericht. Sie begrenzen nicht alle möglichen Lebensläufe.
3. Der Staat zahlt für die Pflegepause einen fiktiven Beitrag oder unterlässt ihn.
4. Ab 2025 beginnt der Ruhestand im Kalenderjahr des 65. oder des 67. Geburtstags. Der Übergang beendet die Erwerbsphase zum Jahresanfang. T behält den früheren Übergang mit 67.
5. T stirbt vor dem Jahresbeginn 2033 oder überlebt bis Ende 2045. Die anderen sechs bleiben im Modell am Leben. Das ist eine einzelne Sensitivitätsprobe ohne Sterbetafel, Hinterbliebenenleistung oder individuelle Lebenserwartung.

## Zeit bleibt bei der pflegenden Person

Im konstruierten Fall braucht T nur 2026–2028 aktive unentgeltliche Hilfe im eigenen Haushalt. Die vollständige Musterwoche umfasst Montag bis Freitag 8–12 Uhr und am Wochenende null Minuten. Bei alleiniger Pflege überschneiden sich die erfassten Tätigkeiten von 8–11 und 10–12 Uhr. Die [Intervallrechnung aus B1](../b1/kern.py) zählt die gemeinsame Stunde je Person nur einmal. Im geteilten Fall übernimmt A 8–10 Uhr, B 10–12 Uhr. Die Probe prüft Abdeckung und Überschneidungen mit der Arbeit.

| Woche | A | B | Angenommene Folge für den Job |
|---|---:|---:|---|
| A allein | 1.200 min | 0 min | A pausiert, B arbeitet Vollzeit |
| B allein | 0 min | 1.200 min | B pausiert, A arbeitet Vollzeit |
| geteilt | 600 min | 600 min | Beide arbeiten halbtags |

Arbeitsfenster sind 12–20 oder 12–16 Uhr. Der Umfang der Lohnunterbrechung wird als Szenario gesetzt. Aus einer Pflegestunde folgt kein empirisch bestimmter Arbeitsausfall. Die Wochenwerte folgen der Zeitdefinition [Z7 aus P07](../../forschung/p07/messblaetter.json). Sie werden je Person und Geburtsjahrgang als Teilsicht ausgewiesen, ohne erneute Buchung als zusätzliche Sorgezeit. Es handelt sich um Wochen innerhalb des G2-Laufs, keine Messung der K1-Zielwoche. Bereitschaft, Wege und andere Belastungen fehlen.

## Was ein Pflegejahr in dieser Rechnung bewirkt

In jedem Erwerbsjahr zahlen Betrieb und beschäftigte Person jeweils 10 % des tatsächlichen Bruttolohns in die Modellkasse. Mit Pflegegutschrift zählt zusätzlich die Hälfte des entfallenen Lohns als Bemessungsgrundlage. Darauf entrichtet der Staat 20 %. Der zusätzliche jährliche Rentenbetrag entspricht 1 % der Summe aus Bruttolohn und fiktiver Ersatzgrundlage. Jedes Jahr mit positiven Beiträgen zählt genau einmal. Teilzeit und Pflegegutschrift zusammen ergeben weiterhin höchstens ein Beitragsjahr. Der Bestand an Anwartschaften wird erst ab Rentenzugang ausgezahlt.

**Handprobe A, Pflege allein, Zugang 2035 mit 67.** Von 47 möglichen Jahren entfallen drei Erwerbsjahre. Ohne Gutschrift bleiben 44 Beitragsjahre und 44 × 360 € = 15.840 € Modellrente pro Jahr. Mit Gutschrift zahlt der Staat je Pflegejahr 20 % von 18.000 € = 3.600 €. A hat 44 Erwerbsjahre und 47 Beitragsjahre. Die jährliche Modellleistung erhöht sich um 3 × 180 € auf 16.380 €. Bei geteilter Pflege und Gutschrift ergeben sich für A 16.650 € bei ebenfalls 47 Beitragsjahren.

### Kasse und Finanzierung

Die 2025 mit null angesetzte Reserve wird fortgeschrieben. Ein negativer Zwischenstand nach Beiträgen und Rentenausgaben wird durch einen staatlichen Zuschuss ausgeglichen. Die Konten für Betriebe, Haushalte, Staat und Kasse müssen in jedem Jahr zusammen null ergeben. Die staatliche Gegenfinanzierung durch Steuern, Schulden oder Umschichtung bleibt offen. Der Lauf bildet keine vollständige Staatsbilanz ab.

Für A als alleinige Pflegeperson mit Gutschrift zahlt die Gruppe 2026 bei 165.000 € Lohn je 16.500 € an Arbeitnehmer- und Arbeitgeberbeiträgen. Zusätzlich zahlt der Staat 3.600 €. Die Kasse leistet 11.280 € an T. Aus 28.920 € Anfangsreserve werden 54.240 €. Die Konten der Betriebe (−181.500 €), Haushalte (+159.780 €), des Staates (−3.600 €) und der Kasse (+25.320 €) gleichen sich aus.

Bei Rentenzugang mit **65**, voller Lohnhistorie von D und sonst gleichem Pflegefall benötigt die Kasse 2045 bei überlebender Person T einen Zuschuss von 45.810 €. Ohne T ab 2033 verbleiben 100.830 € Reserve und der Zuschuss entfällt. Die Differenz aus Reserve und Zuschuss beträgt 146.640 €, genau 13 × 11.280 €. Ein höheres Sterberisiko ist dadurch kein gesellschaftlicher Vorteil.

## Einkommensgrenzen und Kohorten

Das begrenzte Haushaltseinkommen umfasst Löhne abzüglich eigener Beiträge plus Renten. Steuern, weitere Sozialbeiträge, Vermögen und weitere Transfers fehlen. Gemäß der [Äquivalenzskala aus E4](../e4/README.md) teilen wir das Einkommen in H1 durch 1,5 und ordnen beiden Mitgliedern denselben Wert zu. Das stellt keine beobachtete innerfamiliäre Verteilung dar. Die Rangrechnung gewichtet jede lebende Person gleich und nimmt bei gerader Zahl den unteren Zentralwert.

Nach dem [Grundprinzip der Armutsgefährdung bei Destatis](https://www.destatis.de/Europa/DE/Thema/Bevoelkerung-Arbeit-Soziales/Soziales-Lebensbedingungen/Armutsgefaehrdung-Definition.html) verwenden wir 60 % des Medians aller Personen im jeweiligen Jahr und zusätzlich die in Kaufkraft feste Grenze von 2025. Als gefährdet zählt hier nur, wer strikt unter der jeweiligen Grenze liegt. Je Jahrgang stehen Zähler und Zahl der lebenden Personen ab 65. Bei fehlendem Nenner steht `null`. Der 65. Geburtstag und Rentenbeginn sind getrennte Ereignisse.

**Handprobe D, A pflegt allein, mit Gutschrift, Zugang 67, T lebt.** Im Jahr 2025 verdient D in beiden Varianten 27.000 €. 2045 ergeben 47 Beitragsjahre 12.690 €, bei zehn Jahren ohne Lohn sind es 9.990 €. Die bewegliche Grenze beträgt 12.192 €, die feste 19.440 €. Unter der beweglichen Grenze liegen im Jahrgang 1968 folglich 0/2 oder 1/2, unter der festen Grenze in beiden Varianten 1/2. Der Unterschied kommt allein aus der angenommenen Vorgeschichte.

## Empirische Grenzen und unabhängige Prüfung

Die gesetzliche Monatsrente berücksichtigt persönliche Entgeltpunkte, Rentenartfaktor und aktuellen Rentenwert ([§ 64 SGB VI](https://www.gesetze-im-internet.de/sgb_6/__64.html), [Deutsche Rentenversicherung](https://www.deutsche-rentenversicherung.de/SharedDocs/Glossareintraege/DE/R/rentenformel.html)). Für nicht erwerbsmäßige Pflege sind unter anderem Pflegegrad, zeitliche Verteilung und parallele Beschäftigung relevant. Die Beitragsgrundlage hängt auch von der Art der Leistung ab ([§ 3](https://www.gesetze-im-internet.de/sgb_6/__3.html) und [§ 166 SGB VI](https://www.gesetze-im-internet.de/sgb_6/__166.html)). Keiner der Kunstfälle belegt alle rechtlichen Voraussetzungen. Das Modul darf keine individuelle Leistung berechnen.

[Destatis](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/12/PD24_478_224.html) nennt für Dezember 2023 rund 3,1 Millionen überwiegend von Angehörigen versorgte Pflegebedürftige mit ausschließlich Pflegegeld. Diese Zahl enthält keine Pflegezeiten einzelner Angehöriger. Die [amtliche Armutsgefährdung für Menschen ab 65](https://www.destatis.de/DE/Im-Fokus/Rente/_inhalt.html) von 19,5 % aus EU-SILC 2025 bezieht sich auf eine andere Bevölkerung und Einkommensbasis. Beide Werte sind Kontext und dienen weder der Kalibrierung noch der Bestätigung.

Für eine unabhängige Abnahme fehlen mindestens die folgenden Prüfungen.

- Eine zweite fachkundige Person rechnet die oben genannten Handfälle einschließlich des Jahreswechsels und der getrennten Staatsbeiträge ohne Zugriff auf Modellergebnisse nach. Bei einer Abweichung von einem Cent oder einer Minute die technische Übernahme sperren.
- Vor einer Rechtsrechnung je Stichtag Fälle aus geprüften Versicherungsverläufen mit und ohne Teilzeit, Mehrfachpflege und unterschiedlichen Leistungsarten gegen die zuständige Stelle prüfen. Dazu zählen auch Fälle knapp unter und über den rechtlichen Zeitgrenzen. Rechtsversion, Bemessungsgrundlage und Zugang müssen nachvollziehbar sein.
- Getrennte Daten für Erwerbsverläufe, Pflegewochen, Haushaltsnettoeinkommen und Sterblichkeit sichern. Für zurückgehaltene Geburtsjahrgänge Fehlergrenzen, Ausfallregeln und unabhängige Prüfer vor Ergebniseinsicht festlegen. Bis dahin bleiben Hochrechnung, Programmwirkung und Kopplung gesperrt.

## Reproduktion

```sh
python3 -B pilot/g2/pruefen.py --json
python3 -B -m unittest discover -s pilot -p test_g2.py
```

Der JSON-Bericht enthält alle 48 Varianten mit Jahressummen über 2025–2045 und den Zieljahren 2035 und 2045. Unter `jahresbelege` stehen die vollständigen Personen- und Haushaltskonten für beide Vorgeschichten von D bei alleiniger Pflege durch A mit Gutschrift, Zugang 67 und Überleben von T. Beliebige andere Beispielverläufe lassen sich etwa mit `pilot.g2.modell.lauf("geteilt", "ohne_lohn", False, 65, 2033)` nachrechnen. `biografie` liefert auch die Jahre vor 2025 für die Prüfung der Vorgeschichte.
