# Einmalige Stundenanpassung und zeitliche Umsetzung

**Q.4 · Entwicklungsrechnung vom 23. Dezember 2026 · Mindestlohn 2015 und Oktober 2022**

Die bisherige Regel konnte die Arbeitszeit derselben Person im selben Betrieb immer wieder kürzen, obwohl der bereits gezahlte Mindestlohn unverändert blieb. Q.4 trennt drei Vorgänge. Wann greift die Lohnanhebung im einzelnen Job? Wie viele Monatsstunden sollen dadurch insgesamt entfallen? Wie schnell wird diese Kürzung umgesetzt?

**Bei sofortiger Umsetzung steigt der modellierte Bruttounterschied nach zwölf Monaten von +15,15 auf +22,82 € für 2015 und von +8,90 auf +17,17 € für 2022.** Im zweiten Fall erklärt die geänderte Behandlung der Minijobgrenze mehr als die Begrenzung auf einen Kürzungsplan. Der Befund hängt von der Modellwahl ab. Unter anderen Annahmen ergeben sich auch negative Mittel.

[Studien und Messproblem](Wiederholung.md) · [Zwischenbilanz](Zwischenbilanz.md) · [Stundenregel](stufen.py) · [Rechnung](stufenlauf.py) · [Tests](../../test_stufen_lohn.py)

## Was sich am Ergebnis ändert

Alle Beträge sind mittlere Differenzen **mit gegenüber ohne Eingriff** je Person der festen Ausgangsgruppe. Das Modell zählt das nominale Hauptjobbrutto bei fehlendem Hauptjob mit null. Es vergleicht Januar 2016 bzw. Oktober 2023 mit dem jeweiligen simulierten Gegenverlauf im selben Monat. In jeder Welt gehen dieselben 720 synthetischen Ausgangsfälle mit acht gepaarten Zufallsfolgen ein. Keine Hochrechnung auf Deutschland.

| Änderung in dieser Reihenfolge | Januar 2016 | Oktober 2023 |
|---|---:|---:|
| Bisherige Referenz der Zwischenbilanz, erneute Kürzung möglich | +15,15 € | +8,90 € |
| Einmaliger Bedarf, sofort umgesetzt, alte Angebotsbildung | +22,82 € | +12,00 € |
| Zusätzlich neue Obergrenze für Minijobangebote ab Oktober 2022 | +22,82 € | +17,17 € |
| Gleiche Regel, auf drei Monate verteilt | +24,63 € | +17,22 € |
| Auf sechs Monate verteilt | +27,31 € | +17,29 € |
| Auf zwölf Monate verteilt | +31,53 € | +17,43 € |

Die zweite Zeile reproduziert die frühere Einmalprobe. Der isolierte Wechsel von der alten Regel zu dieser Probe ergibt +7,67 und +3,10 €. Die zusätzliche Änderung der Angebotsbildung ergibt 2022 weitere +5,18 €. Alle Differenzen beruhen auf ungerundeten Zahlen. Die Reihenfolge ist wichtig, weil sich die Mechanismen beeinflussen.

**Was bedeutet „sofort“?** Die volle Kürzung erfolgt, sobald die Lohnregel in diesem Job erstmals greift. Der Lohn selbst kann sich später als im Reformmonat anpassen. Wir verwenden die Einmonatsvariante als einfachsten Vergleich. Die [Literaturprüfung](Wiederholung.md) liefert keine repräsentative Verteilung der Umsetzungsdauer. Keine der vier Varianten erhält eine empirische Wahrscheinlichkeit.

## Zeitverlauf

Die Spalte „Erste 12 Monate“ addiert die monatlichen Differenzen von T bis T+11. T+12 ist ein separater Stichtag. Die letzte Spalte misst bezahlte Monatsstunden je Ausgangsperson einschließlich der Fälle ohne Job.

| Reform und Umsetzung | T | T+3 | T+6 | T+12 | Erste 12 Monate | Stunden T+12 |
|---|---:|---:|---:|---:|---:|---:|
| 2015 sofort | +4,71 € | +12,88 € | +19,33 € | +22,82 € | +190,78 € | −2,40 |
| 2015 in 3 Monaten | +6,33 € | +14,75 € | +21,34 € | +24,63 € | +212,36 € | −2,19 |
| 2015 in 6 Monaten | +6,73 € | +17,26 € | +24,05 € | +27,31 € | +238,69 € | −1,89 |
| 2015 in 12 Monaten | +6,93 € | +18,93 € | +27,69 € | +31,53 € | +271,48 € | −1,40 |
| 2022 sofort | +32,14 € | +25,13 € | +21,94 € | +17,17 € | +278,42 € | −0,15 |
| 2022 in 3 Monaten | +35,85 € | +25,20 € | +21,98 € | +17,22 € | +284,49 € | −0,14 |
| 2022 in 6 Monaten | +36,77 € | +26,92 € | +22,07 € | +17,29 € | +292,94 € | −0,14 |
| 2022 in 12 Monaten | +37,24 € | +28,60 € | +24,01 € | +17,43 € | +307,75 € | −0,13 |

**Warum laufen die Ergebnisse auseinander?** 2015 starten im Januar nur 219 von 1.888 Plänen im Beobachtungsfenster (11,6 %). Im Oktober 2022 sind es 4.452 von 4.952 (89,9 %). Gezählt werden alle Betriebsphasen. Die Zahl der Pläne und die Summe ihrer ursprünglichen Kürzungsziele sind in den vier Beispielen je Jahr gleich. Bei zwölf Monaten Laufzeit sind am Stichtag 2015 noch 1.175 Pläne offen, für 2022 nur 353. Wechsel können außerdem den Rest entfallen lassen. Die Differenz zur sofortigen Variante am Stichtag beträgt dadurch +8,70 bzw. +0,25 €. Der kürzere Beobachtungszeitraum seit Beginn vieler Pläne begrenzt die Aussage über die langfristige Wirkung.

### Wer profitiert im Modell?

Die Gruppen beziehen sich auf die ursprüngliche Auswahl, auch bei späterem Statuswechsel. „Weniger“ und „mehr“ sind Anteile der 5.760 Verläufe mit einer Bruttodifferenz unter bzw. über null am Stichtag. Der Rest hat in beiden Welten denselben Betrag.

| Sofortige Umsetzung | Vollzeit (335) | Teilzeit (113) | Minijob (272) | Weniger | Mehr |
|---|---:|---:|---:|---:|---:|
| 2015 | +30,39 € | +19,54 € | +14,87 € | 6,18 % | 21,88 % |
| 2022 | +15,97 € | +11,03 € | +21,21 € | 16,96 % | 51,79 % |

Das mittlere Brutto der gesamten Gruppe steigt von 726,23 auf 749,05 € und von 1.120,88 auf 1.138,05 €. Obwohl die Beispiele kein zusätzliches Ausfallrisiko setzen, können unterschiedliche Stunden, Statuszuordnungen und Folgeverläufe die Beschäftigung verändern. Die Differenz beim Hauptjobanteil beträgt −0,14 bzw. −0,03 Prozentpunkte.

### Die 520-Euro-Grenze separat betrachtet

Die bisherige Angebotsregel begrenzte einen fortgeführten Minijob bei 12 € je Stunde schon vor der Reaktion auf 450 / 12 = 37,5 Stunden. Q.4 lässt ab Oktober 520 / 12 ≈ 43,33 Stunden zu. Sie füllt die Zeit nicht automatisch bis zur Grenze auf. Die Mindeststundenzahl eines regulären Angebots wird weiterhin nach der alten Zuordnung berechnet. Erst das erreichte Brutto bestimmt den tatsächlichen Status unter der neuen Grenze. Die alternative Anhebung auch der Untergrenze regulärer Angebote ergibt +17,27 € bei sofortiger Umsetzung. In der alten Angebotsvariante sind es +12,00 €.

Die wirtschaftlichen Eingriffe lassen sich zusätzlich getrennt einschalten. Gegenüber 10,45 € und 450 € ergeben sich bei sofortiger Umsetzung für **12 € allein +12,02 €**, für **520 € allein +4,60 €** und für die Wechselwirkung **+0,55 €**. Zusammen ergeben sie +17,17 €. Dieser Vergleich beantwortet eine andere Frage als die Korrektur der früheren Angebotsbildung bei bereits eingeschaltetem Paket.

## Wie die Regel arbeitet

1. **Beginn.** Die bisherige individuelle Lohnaktivierung bleibt bestehen. Ein fixes Zufallslos wird im Monat j ab T mit dem bisherigen Gewicht aus [D/E](arbeitszeit.json) verglichen. 2015 ist es 1 − (1 − 0,0690768)^(j+1), 2022 konstant 0,95541024. Bei der ersten wirksamen Lücke zwischen regulärem Angebot w und Mindestlohn m im bestehenden oder neu begonnenen Job wird einmal geplant. Entscheidend ist das Angebot, ein Anstieg zum Vormonat ist dafür keine notwendige Bedingung.
2. **Umfang.** Bei h angebotenen Monatsstunden ist das Kürzungsziel D = h × [1 − (w/m)^η]. Der Stundenfaktor aus [P](Hoehe.md) bleibt für Vollzeit und Teilzeit bei 0,31944 bzw. 0,11958, für Minijobs bei 0,05130 bzw. 0,27423, jeweils 2015 und 2022. Die Übertragung auf ein endgültiges Ziel ist eine Modellannahme. Insbesondere kann ein kurzfristig gemessener Faktor bei langer Umsetzung eine andere Bedeutung haben. Es gab keine Nachschätzung.
3. **Umsetzung.** Im Schritt j von k ist kumuliert j × D / k fällig. Schon erfüllte Beträge und seit Planbeginn bereits erreichte Stundenrückgänge einschließlich des separaten Minijobdeckels werden bis D angerechnet. Maßgeblich ist der größere dieser beiden Werte. Nur ein positiver Rest bis zum fälligen Betrag wird abgezogen. Spätere Aufstockungen setzen die Erfüllung nicht zurück. Der Deckel kann über D hinaus wirken.
4. **Wechsel.** Ein regulär gezogener interner Formwechsel verwirft den offenen Rest und lässt die Sperre gegen einen zweiten Bedarf bestehen. Eine reine rechnerische Umklassifizierung der bezahlten Stelle ist kein eigener Wechselbeschluss. Eine modellierte reformbedingte Umwandlung ersetzt die elastische Kürzung. Nach Unterbrechung oder externem Wechsel kann die neue Stelle einen eigenen Plan erhalten. Die beiden Reformen laufen getrennt, je Lauf gibt es einen gesetzlichen Schritt.

Beispiel mit η = 1 als Rechentest. Aus 108 Stunden und einem Lohnanstieg von 11 auf 12 € folgt ein Ziel von neun Stunden weniger. Bei drei Schritten entstehen 105, 102 und 99 Stunden. Fällt das reguläre Angebot im zweiten Monat schon auf 100 Stunden, werden daraus 105, 100 und 99. Ein späteres Angebot unter 12 € löst in dieser Betriebsphase keinen weiteren Plan aus.

### Ein Plan kann mehrere sichtbare Rückgänge erzeugen

Wie in der [Messdiagnose](Wiederholung.md) zählen wir hier nur bis zur ersten Unterbrechung oder zum ersten Betriebswechsel. Der Nenner bleibt bei 2.874 bzw. 4.967 Verläufen mit Job unter der neuen Schwelle unmittelbar vor T. Die Zählung reicht von T bis einschließlich T+12.

| Mindestens zwei Ereignisse im Ausgangsbetrieb | 2015 sofort | 2015 in 3 Monaten | 2022 sofort | 2022 in 3 Monaten |
|---|---:|---:|---:|---:|
| Getrennte Kürzungspläne | 0 % | 0 % | 0 % | 0 % |
| Bezahlte Zeit sinkt zum Vormonat, alle Ursachen | 4,80 % | 40,08 % | 9,16 % | 87,74 % |
| Zeit sinkt und gleichzeitig wird eine Rate abgezogen | 0 % | 38,38 % | 0 % | 86,79 % |
| Wie zuvor, jeweils mindestens eine Monatsstunde weniger | 0 % | 25,47 % | 0 % | 0 % |

Die erste Zeile ist konstruktionsbedingt. Im Dreimonatsbeispiel 2022 haben 4.311 Verläufe mindestens zwei zeitgleiche Rückgänge und Raten. Kein Verlauf erreicht dabei zweimal eine volle Stunde Rückgang. Die Aufteilung vieler kleiner Ziele in gleich große Bruchteile erzeugt diese hohe Ereigniszahl. Die Ergebnisse sind empfindlich gegenüber Stundenrundung und Messschwelle. Sie erlauben keine Aussage über die reale Zahl der Arbeitgeberentscheidungen.

## Belastungsrechnung

Je Dauer und Jahr variieren wir sechs Faktoren der [Zwischenbilanz](Zwischenbilanz.md#4-welche-annahmen-die-ergebnisse-bewegen) vollständig. Q.2 oder Q.3, bisheriges Lohntempo oder sofortige Aktivierung, halber oder doppelter Stundenfaktor, zusätzlicher Minijobdeckel an oder aus, Zusatzwechsel an oder aus, einmaliges Zusatzrisiko von 0 oder 3,2 %. Das Risiko ist eine Belastungsannahme. Beide Pfade schreiben ihre eigenen Stunden und Löhne fort. Die früheren Kombinationen ohne Fortschreibung entfallen, weil sie die umgesetzten Raten nicht speichern. Die 64 Varianten je Zeile sind daher nur mit der entsprechenden Teilmenge des alten Rasters vergleichbar. Die Beispiele mit einfachem Stundenfaktor stehen außerhalb des Rasters.

| Dauer | Spanne 2015 in € | Negativ von 64 | Davon ohne Zusatzrisiko | Spanne 2022 in € | Negativ von 64 | Davon ohne Zusatzrisiko |
|---|---:|---:|---:|---:|---:|---:|
| Sofort | −17,22 bis +78,27 | 8 | 2 | −12,29 bis +61,66 | 16 | 0 |
| 3 Monate | −15,80 bis +78,79 | 4 | 0 | −12,18 bis +61,67 | 16 | 0 |
| 6 Monate | −12,71 bis +78,78 | 4 | 0 | −12,04 bis +61,68 | 16 | 0 |
| 12 Monate | −6,81 bis +79,46 | 2 | 0 | −11,69 bis +61,70 | 16 | 0 |

2015 entstehen die beiden negativen Mittel ohne Zusatzrisiko bei Q.3, sofortiger Lohn- und Stundenreaktion, doppeltem Stundenfaktor und aktivem Deckel. 2022 sind bei jeder Dauer genau die 16 Kombinationen aus Q.3 und Zusatzrisiko negativ. Das lenkt den Blick auf die reguläre Erwerbsentwicklung und den zusätzlichen Nettoverlust von Hauptjobs. Die Spannen sind modellbedingte Szenarien. Sie haben keine statistische Überdeckungswahrscheinlichkeit.

**Grenze der Aussage.** Die Ausgangsgruppe stammt aus Oktober 2013 bzw. Juli 2022. Die zweite Auswahl liegt nach Bekanntwerden des Oktoberschritts. Die Unsicherheit des [reformfreien Lohnverlaufs](Persistenz.md), die fehlende Beobachtung aller Jobs und die Identifikationsprobleme aus [L1](../../../forschung/p04/lohn.md) bleiben bestehen. Die Ergebnisse zeigen, was die geänderte Annahme bewirkt. Eine unabhängige empirische Validierung steht aus.

## Reproduktion und Kontrollen

Vom Projektstamm mit Python und NumPy ausführen.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m pilot.pruefungen.lohnmodell.stufenlauf
python3 -B -m pilot.pruefungen.lohnmodell.stufenansicht
python3 -B -m unittest pilot.test_stufen_lohn pilot.test_wiederholung_lohn pilot.test_robustheit_lohn
```

Unter `output/forschung/lohnkern/` enthält `Stufen.html` den interaktiven Monatsvergleich, `Stufen.csv` die 512 Belastungsvarianten und 30 Vergleichsrechnungen, `Stufen.json` zusätzlich Monatsprofile und Ereigniszahlen für Q.4. In der CSV bezeichnet „Dauer“ die Umsetzung der Stunden und „sofort“ den separaten Schalter für die Lohnaktivierung. Leere Dauer kennzeichnet alte Regeln. Die Stundenbilanz in der JSON-Datei führt den Bedarf als Summe aus Raten, angerechneten Kürzungen, verworfenem Rest und offenem Rest. Das sind Änderungen der vereinbarten Monatsmenge, keine aufsummierten Ausfallstunden.

Die früheren Referenz- und Einmalergebnisse beider Jahre stimmen mit der archivierten Zwischenbilanz überein. Ausgeschaltete Eingriffe reproduzieren den Basisverlauf. Die Tests prüfen unter anderem Restbeträge, Deckel, Wechsel, Wiedereinstieg, Stapelreihenfolge und Einzelpfade. 191 frühere Tests und 17 Tests für Raster, Messdiagnose und Q.4 bestanden. Die 542 Tabellenzeilen wurden gegen die ungerundeten T+12-Werte und die Gruppengewichte geprüft.
