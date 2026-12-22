# Wann kommt das Geld im Haushalt an?

[Haushaltsrechnung](Recht.md) · [Bezugsannahmen](Bezug.md) · [Erwerbsverläufe](Soziales.md) · [Programm](leistungsverlauf.py) · [Tests](../../../../test_leistungsverlauf2015.py)

**Synthetische Prüfung für Januar 2015 bis Januar 2016.** Für eine alleinerziehende Person mit 900 € brutto und einem vierjährigen Kind fehlen in unserem Beispiel im Januar und Februar je 424,67 € gegenüber dem Modellbedarf, wenn die erste Zahlung im März erfolgt. Im März kommen 1.369,34 € für diese beiden Monate nach. Eine Rechnung nach Leistungsmonaten allein würde die zwischenzeitliche Lücke übersehen.

## Das Monatskonto

Die Bruttokaltmiete beträgt 420 €, die Warmmiete 550 €, die Mietenstufe III. Im April steigt der Lohn, im Juni fällt er aus, ab September fließt er wieder. Wir unterstellen in diesem Belastungstest, dass auch jeder Folgeantrag erst im ersten Monat des neuen Zeitraums gestellt und zwei Monate später abgerechnet wird. Alle Spalten in Euro. Rückzahlungen sind als positive Abzüge dargestellt.

| Monat | Brutto | Modellanspruch | Laufend | Nachzahlung | Rückzahlung | Verfügbar | Bedarfslücke |
|---|---:|---:|---:|---:|---:|---:|---:|
| Januar 2015 | 900 | 684,67 | 0 | 0 | 0 | 901,97 | 424,67 |
| Februar | 900 | 684,67 | 0 | 0 | 0 | 901,97 | 424,67 |
| März | 900 | 684,67 | 684,67 | 1.369,34 | 0 | 2.955,98 | 0 |
| April | 1.500 | 342,85 | 684,67 | 0 | 0 | 1.998,46 | 0 |
| Mai | 1.500 | 342,85 | 342,85 | 0 | 341,82 | 1.314,82 | 11,82 |
| Juni | 0 | 1.142,64 | 342,85 | 0 | 0 | 526,85 | 799,79 |
| Juli | 0 | 1.142,64 | 0 | 799,79 | 0 | 983,79 | 342,85 |
| August | 0 | 1.142,64 | 0 | 0 | 0 | 184,00 | 1.142,64 |
| September | 900 | 684,67 | 684,67 | 2.285,28 | 0 | 3.875,92 | 0 |
| Oktober | 900 | 684,67 | 684,67 | 0 | 0 | 1.622,64 | 0 |
| November | 900 | 684,67 | 684,67 | 0 | 0 | 1.590,64 | 0 |
| Dezember | 900 | 684,67 | 684,67 | 0 | 0 | 1.590,64 | 0 |
| Januar 2016 | 1.600 | 281,00 | 0 | 0 | 0 | 1.392,95 | 0 |

Modellanspruch, laufende Zahlung und Korrekturen umfassen ALG II einschließlich Sozialgeld, Wohngeld und Kinderzuschlag. „Verfügbar“ enthält zusätzlich den Nettolohn und den zeitlich zugeordneten Kindergeldzufluss einschließlich der im Oktober 2015 angesetzten Nachzahlung. Die Warmmiete steckt im Bedarf und wird erst für das Budget von den verfügbaren Mitteln abgezogen. Der volle Monatsbedarf beträgt 2015 hier 1.326,64 € und ab Januar 2016 1.336,44 €.

Im April zahlt das Modell den bisherigen Satz weiter und verrechnet die Überzahlung im Mai. Im Juni kehrt sich der Fehler um. Der Leistungsweg wechselt im letzten Monat von ALG II zu 141 € Wohngeld und 140 € Kinderzuschlag. Diese 281 € sind am Stichtag offen und im Journal für März 2016 vorgemerkt. Es fehlen keine beantragten Beträge in der Bilanz.

Die sechs Monatslücken summieren sich auf 3.146,44 €. Kann der Haushalt alle Überschüsse nach Deckung des Bedarfs übertragen, genügen 849,34 € zu Beginn. Das ist der größte kumulierte Fehlbetrag einschließlich eines Starts bei null. Diese Grenze setzt Ausgleich innerhalb des Monats voraus. Sie erlaubt keine Aussage über Mietrückstände, verfügbare Ersparnisse oder tatsächlich entgangenen Konsum.

## Was aus historischen Regeln stammt

- Für ALG II verwenden wir die damalige Regeldauer von sechs Monaten und volle Kalendermonate ab dem Antragsmonat. [§ 37 Abs. 2 SGB II](https://www.buzer.de/gesetz/2602/al55993-0.htm) regelt die Rückwirkung auf den Monatsersten. [§ 41 Abs. 1 SGB II bis Juli 2016](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/05_Normen_und_Vertraege/01_Sozialgesetzbuch/02_SGB_II/0041/0041_2011_04_01.html) sieht monatliche Vorauszahlung und unter bestimmten Bedingungen längere Bewilligung vor. Die Vergleichsrechnung ordnet pünktliche Zahlungen dem versorgten Monat zu. Ein Bankeingang am Ende des Vormonats wird nicht eigens modelliert.
- Für den Kinderzuschlag nutzen wir [§ 6a Abs. 2 BKGG bis Juni 2016](https://www.buzer.de/gesetz/1166/al0-55219.htm) mit sechs Monaten und regulärem Beginn ab Antrag. Wir setzen Anträge zum Monatsbeginn. Sonderfälle rückwirkender Anträge bleiben offen.
- Beim Wohngeld nutzen wir die zwölfmonatige Regeldauer und den normalen Antragsbeginn gemäß [§ 25 WoGG](https://www.buzer.de/gesetz/8380/al52308-0.htm). Verkürzungen und Sonderregeln nach Ablehnung anderer Leistungen fehlen. [§ 27 WoGG](https://www.buzer.de/gesetz/8380/al52310-0.htm) unterscheidet beispielsweise eine Verringerung des Gesamteinkommens um mehr als 15 % mit Antrag und eine mehr als vorübergehende Erhöhung um mehr als 15 % mit möglicher Neufestsetzung von Amts wegen. Der Versuch verwendet den jeweiligen Monatsbetrag aus dem statischen Modell als Vergleichsmaß. Eine rechtliche Fortschreibung des Wohngeldbescheids mit dieser Schwellenprüfung, künftigen Einkünften und Übergangsrecht fehlt.
- [§ 48 SGB X](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/05_Normen_und_Vertraege/01_Sozialgesetzbuch/10_SGB_X/pp_0026_50/0048/0048_2001_01_01.html) und [§ 50 SGB X](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/05_Normen_und_Vertraege/01_Sozialgesetzbuch/10_SGB_X/pp_0026_50/0050/0050_2002_06_29.html) betreffen Aufhebung und Erstattung. Unsere automatische Korrektur im Folgemonat ist eine Versuchsannahme. Die Rechtsvoraussetzungen für Aufhebung, Festsetzung, Aufrechnung und Einziehung werden im Einzelfall nicht geprüft.

## Wie wir die Zahlungszeitpunkte verändern

Ausgangspunkt ist für jede Leistung der positive Betrag der bisherigen [Haushaltsrechnung](transfers.py) im jeweiligen Monat. Diese statische Rechnung legt weiterhin fest, welche Leistungen zusammenpassen. Ein Betrag von null beendet die Episode sofort. Eine bereits vorgemerkte Nachzahlung bleibt erhalten. Bei einem neuen Leistungsweg erfolgt keine automatische Überbrückung. Ein späterer Zahlungsfluss verändert die folgenden Anspruchsberechnungen und die Erwerbsentscheidungen hier nicht.

| Variante | Zugang und Zeitpunkt |
|---|---|
| `sofort` | Alle Anträge und Zahlungen im Leistungsmonat. Reproduziert die statischen Haushaltskonten. |
| `verzoegert` | Alle beantragen ab dem ersten positiven Monat und bei jeder Erneuerung. Erste Zahlung zwei Monate später einschließlich Nachzahlung. Die laufende Zahlung folgt danach bei Änderungen für einen Monat dem Vorwert. Die Differenz wird im Folgemonat ausgeglichen. |
| `bestand` | Wie verzögert, aber alle im Januar 2015 positiven Leistungen laufen schon. Die Zahl der verstrichenen Monate ist je Profil und Lauf gleichverteilt von 0 bis 11, bei sechsmonatigen Leistungen modulo 6. Keine offenen Anfangsposten. |
| `spaet` | Wie verzögert, zusätzlich einen Monat bis zu jedem Antrag warten. Vorangehende Monate bleiben unbezahlt. |
| `quoten` | Wie verzögert, Zugang je Haushalt über eine feste gemeinsame Schwelle von 0 bis 999. Beantragt wird bei Werten unter 569 für ALG II, 134 für Wohngeld und 118 für Kinderzuschlag. |
| `kein` | Keine Anträge auf die drei Leistungen. Kindergeld bleibt im Konto. |

Im Antragsszenario mit Quoten verwenden wir die [Orientierungswerte zum Bezug](Bezug.md). Deren Deutung als dauerhafte Antragsneigung ist eine zusätzliche, ungeschätzte Annahme. Der gemeinsame Schwellenwert verknüpft die Anträge, verschiedene Bewilligungsdauern können die Zahlungstermine dennoch trennen. Es gibt keine beobachteten Anträge, Zahlungen oder Bearbeitungsdauern. Die Messgröße P07 R7 bleibt gesperrt.

## Was die Wahl des Startmonats verändert

Wir übernehmen die [Erwerbsverläufe](Soziales.md) in vier Läufen ab Startwert 2015 mit je 1.152 Profilen aus 24 Regionen. Alle 4.608 gepaarten Profile erhalten den gleichen Haushaltstyp und die günstigere Mietvariante des obigen Beispiels. Schwelle und Phase bleiben innerhalb eines Paares gleich. Beide Betriebsreaktionen bedeuten die gesetzten Stundenkürzungen und das zusätzliche Austrittsrisiko. Es liegt keine Hochrechnung vor.

| Variante | Monate unter Bedarf | Offene Nachzahlungen Ende Januar 2016 | Offene Rückzahlungen | Budgetdifferenz Januar 2016 | Budgetdifferenz über 13 Monate |
|---|---:|---:|---:|---:|---:|
| Sofort | 0,00 | 0,00 € | 0,00 € | −7,16 € | −80,75 € |
| Verzögert | 4,90 | 719,19 € | 0,00 € | −23,78 € | −98,88 € |
| Bestand | 3,80 | 393,11 € | 7,15 € | −3,26 € | −86,16 € |
| Später Antrag | 5,83 | 30,00 € | 14,30 € | +0,75 € | −102,88 € |
| Feste Quoten | 8,00 | 395,33 € | 0,00 € | −24,11 € | −191,23 € |
| Kein Bezug | 12,03 | 0,00 € | 0,00 € | −25,27 € | −293,97 € |

Alle Werte sind Mittel über die Profile und Läufe. Die ersten drei Ergebnisspalten beziehen sich auf die Welt mit beiden Betriebsreaktionen. Die letzten beiden zeigen den Unterschied zur Welt ohne Reform bei derselben Bezugsregel. Der Januarwert kann bei späterem Antrag sogar positiv werden, während die Summe über 13 Monate negativ bleibt.

**Ein gemeinsamer Start erzeugt künstliche Fälligkeitsspitzen.** Fangen alle im Januar 2015 an, fallen bei durchgehendem ALG-II-Bezug die Erneuerungen in den Juli 2015 und gerade wieder in den Zielmonat Januar 2016. Die Bestandsvariante zeigt, wie stark bereits die Verteilung der Startzeitpunkte die Rechnung verändert. Sie braucht für eine historische Nutzung vor dem ersten Monat belegte Bewilligungsstände und offene Beträge. Für beide Varianten fehlen insbesondere die tatsächlichen Aktenverläufe, Bearbeitungszeiten und unabhängige Bescheidprüfungen.

## Reproduktion und Saldenkontrolle

Mit Python ab 3.9 im Projektstamm ausführen. Für zwei Regionen und zwei Läufe `--kurz` ergänzen und einen eigenen Ordner verwenden.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.leistungsverlauf --ausgabe output/forschung/dynamik/leistungen
python3 -B -m unittest pilot.test_leistungsverlauf2015
```

In `ergebnis.json` enthalten die beiden Beispiele unter `beispiele` Monatskonten und Journale. Für jede Buchung stehen Leistungsart, Leistungsmonat, Zahlungsmonat und Betrag fest. Negative Journalbeträge sind Rückzahlungen. `bewilligt_cent` bezeichnet den im Modell letztlich zugeordneten Betrag unter der Annahme erfolgreicher Antragstellung, auch wenn ein Bescheid noch aussteht. Für jeden Monat müssen die kumulierten zugeordneten Beträge abzüglich der bisherigen Nettozahlungen gleich den offenen Nachzahlungen abzüglich der offenen Rückzahlungen sein. Keine Zahlung nach Januar 2016 fließt in das Budget der 13 Monate ein.

Unter `panel.mittel` sind `ziel_budget_cent`, `offen_cent` und `schuld_cent` Stichtagswerte, `reserve_cent` ist der mittlere benötigte Anfangsbetrag und `reserve_500_fehlt` der Anteil über 500 €. Die übrigen Größen sind Mittel der jeweiligen Summen über 13 Monate. Die Summe der monatlichen Lücken ignoriert Überträge. Alle Eingangsrechnungen sind in ganzen Cent, Mittelwerte können davon abweichen.
