# Wie gehen Ziele und unbezifferte Maßnahmen in die Rechnung ein?

**Beschlossen von der Projektleitung am 28. Dezember 2026.** Umgesetzt in [Lauf 7](lauf7/README.md). Vorschlag und Text stammen von KI. Eine unabhängige Fachprüfung steht aus.

**Kern und Ziele werden getrennt gerechnet und immer nebeneinander gezeigt.** Der Kern enthält nur, was das Programm selbst beziffert oder eindeutig festlegt. Die zweite Spalte heißt „mit Zielen und Annahmen“ und umfasst alles, was Lauf 6 bucht. Eine Aussage über Mehrheiten gilt erst als stabil, wenn beide Spalten übereinstimmen.

## Die Regel im Wortlaut

Für jede Programmstelle gelten dieselben Fragen, bei Einnahmen wie bei Ausgaben.

1. **Nennt das Programm eine Höhe oder legt es die Änderung eindeutig fest?** Es ändert einen Satz, zahlt einen Betrag, setzt einen Preis fest, schafft etwas ab oder stellt eine genannte Zahl von Menschen ein. Dann gehört die Stelle zum **Kern**, auch wenn das Register sie als Ziel führt. Beispiel ist das Ticket für 49 €.
2. **Steht nur ein messbares Ergebnis im Programm?** Der Weg dorthin fehlt, etwa bei einer Quote oder einem Personalbestand. Dann gehört die Stelle in die Spalte **mit Zielen und Annahmen**. Dort gilt das Ziel als erreicht, im genannten Jahr oder nach gleichmäßigem Aufbau bis 2029.
3. **Steht eine Maßnahme ohne Höhe im Programm, die Lauf 6 trotzdem bucht?** Auch sie gehört in die zweite Spalte. Wir nennen die Studie oder die eigene Annahme, aus der die Höhe stammt.
4. **Fehlt eine brauchbare Annahme?** Dann bleibt der Posten **offen** und zählt nicht als null. Er fehlt in beiden Spalten.

Es zählt der Wortlaut des Programms, nicht allein der Eintrag im Register. Schätzungen der Parteien selbst, etwa 17 und 18 Mrd. € bei der Linken, erscheinen als Parteiangabe neben dem Ergebnis.

## Grenzfälle

Die Projektleitung hat am 29. Dezember 2026 vier Grenzfälle entschieden. [Lauf 7](lauf7/README.md#was-kann-das-ergebnis-noch-kippen) zeigt zu jedem eine Gegenprobe.

| Posten | Entscheidung | Grund |
|---|---|---|
| Rente der Selbständigen bei SPD und Grünen | Zweite Spalte | Kein Beitrag genannt. Die SPD will „gute Lösungen“ (S. 25), die Grünen „faire Bedingungen“ (S. 98) |
| Familiensplitting der AfD | Kern | Das Programm beschreibt die Rechenregel (S. 60) |
| Minijobs bei BSW und Grünen | Kern | Die Änderung ist eindeutig, nur das Tempo ist bei den Grünen offen |
| Unternehmenssteuern bei FDP und Union, Netzentgelte bei den Grünen | Kern | Höchstwert genannt (S. 15 und S. 16) oder Übernahme ohne Einschränkung (S. 17). „Vollständig“ ist unsere Lesart |

BSW und Linke beziehen alle Erwerbstätigen ohne Vorbehalt in die Rente ein. Das bleibt im Kern.

**Kleinere Fälle.** Eine Bundeswehr mit 203.000 Soldatinnen und Soldaten ist ein Bestand, kein Schritt dorthin. Sie gehört in die zweite Spalte, ebenso die 100.000 Pflegekräfte in Krankenhäusern. Die Einstellung von 160.000 Lehrkräften und die Schaffung von 100.000 Stellen in Pflegeheimen bleiben im Kern.

**Zwei Beispiele wurden korrigiert.** Vor dem Beschluss der Regel nannte die KI das Familiensplitting der AfD und die Netzentgelte der Grünen als Maßnahmen ohne Höhe. Die Prüfung am Programmtext ergab eine andere Einordnung, die nun entschieden ist.

**Übrige Posten.** Die [Zuordnung](lauf7/zuordnung.csv) stammt von KI und wurde an Zweifelsfällen mit dem Programmtext verglichen. Außer den Grenzfällen hat die Projektleitung sie nicht einzeln bestätigt.

## Was wurde außerdem entschieden?

* **Körperschaftsteuer.** Beide Spalten rechnen mit 393,2 statt 261,1 Mrd. €. Das ist die Basis aus dem [Finanztableau in BT-Drucksache 21/323, S. 14](https://dserver.bundestag.de/btd/21/003/2100323.pdf#page=14), umgerechnet auf 2025. Die [Methode von Lauf 7](lauf7/Methode.md#welche-eingaben-sind-korrigiert) zeigt den Rechenweg.
* **Renten.** Der Zuschlag gilt für alle 26,2 Mio. Renten nach [DRV-Statistik Band 236, S. 23](https://www.deutsche-rentenversicherung.de/SharedDocs/Downloads/DE/Statistiken-und-Berichte/statistikpublikationen/statistikband_rente.pdf?__blob=publicationFile#page=23).
* **Neue Stellen.** Sie bleiben eine Gegenprobe. Wie viele Kräfte aus anderen Stellen kommen, ist nicht belegt.

Lauf 6 und die [eingefrorene Fassung](README.md) bleiben bytegleich.

# Grundlage der Entscheidung

Die folgenden Abschnitte geben die Vorlage wieder. Sie zeigte nur die vier größten Ziele und nicht, wie viel an Maßnahmen ohne Höhe hängt. Dieser Teil ist größer, etwa beim Tarif des BSW. Die Ergebnisse von Lauf 7 zeigen ihn erstmals.

## Warum braucht es eine Regel?

Das [Register](../../programmauftrag/r0/konsens/register.csv) unterscheidet Maßnahmen und Ziele. Die Hauptrechnung von Lauf 6 folgt dieser Unterscheidung nicht. Sie bucht einige Ziele als erreicht und lässt andere Vorhaben offen. Betroffen sind mindestens sechs Programme.

| Partei | Ziel im Register, PDF-Seite | So rechnet Lauf 6 | Größenordnung |
|---|---|---|---|
| CDU/CSU | Sozialbeiträge in Richtung 40 % (`union-4.1`, S. 14) | Beiträge sinken sofort auf 40 % | Lücke 2026 mit 96,8, ohne 67,6 Mrd. € |
| FDP | Kein weiterer Anstieg über 40 % (`fdp-z021022.1`, S. 21) | Beiträge sinken sofort auf 40 % | Lücke 2026 mit 175,6, ohne 146,1 Mrd. € |
| SPD | Rund 95 % der Steuerpflichtigen entlasten (`spd-27.1`, S. 23) | Vollständiger Tarif nach einer Lesart des ifo | Lücke 2026 mit 21,9, ohne 11,8 Mrd. € |
| Grüne | Arbeit und Kapital steuerlich angleichen (`gruene-z074001.2`, S. 74) | Kapitalerträge voll nach Tarif | Lücke 2026 mit 22,9, ohne 32,0 Mrd. € |
| CDU/CSU, Grüne | Forschung auf 3,5 % bzw. deutlich darüber (`union-16.1`, S. 28, `gruene-12.1`, S. 22) | Linear bis 2030, öffentlicher Anteil 29,8 % | je 0,9 Mrd. € 2026, 3,6 Mrd. € 2029 |
| Die Linke | 100.000 Pflegekräfte in Krankenhäusern (`linke-z018024.1`, S. 18) | Linearer Aufbau bis 2029 | rund 0,6 Mrd. € netto 2026, 2,2 Mrd. € 2029 |
| CDU/CSU | 203.000 Soldatinnen und Soldaten (`union-34.2`, S. 52) | Linearer Aufbau bis 2029 | 0,1 Mrd. € netto 2026, 0,6 Mrd. € 2029 |
| Grüne | Deutschlandticket für 49 € (`gruene-33.3`, S. 49) | Preis gilt sofort | 1,1 Mrd. € im Jahr |

Die ersten vier Zeilen stammen aus den [versionierten Gegenproben](lauf6/ergebnisse/annahmen.csv), die übrigen aus dem [Ausgabenmodell](../ausgaben/modell.py). Kleinere Fälle sind die Werbekürzung der AfD (`afd-z057001.1`), der Kinderfreibetrag der Union (`union-42.1`) und der Umbau der Minijobs bei der SPD (`spd-14.3`).

Umgekehrt fehlen Vorhaben, zu denen das Programm Zahlen nennt. Dazu gehören die Vermögensabgabe der Linken (`linke-11.1`) und ihre Änderungen bei Erbschaft- und Gewerbesteuer. Von 86 [Ausgabenposten](../ausgaben/ergebnisse/register.csv) sind 32 offen, von 50 [Deckungsposten](../deckung/ergebnisse/register.csv) 20.

## Welche Möglichkeiten gibt es?

| | A · Ziele gelten als erreicht | B · Nur bezifferte Maßnahmen | C · Beides nebeneinander |
|---|---|---|---|
| Vorteil | Nimmt jedes Programm beim Wort | Wenig Auslegung durch das Projekt | Zeigt, welche Aussage an einem Ziel hängt |
| Nachteil | Bucht Vorhaben ohne Instrument und Zeitplan | Lässt bei der SPD den ganzen Tarif weg | Zwei Zahlen je Ergebnis, mehr Aufwand |
| Risiko | Wer große Ziele nennt, bekommt große Wirkungen | Wer vage bleibt, steht günstiger da | Lesende wählen die passende Spalte |

Für C spricht, dass weder A noch B neutral ist. Die Wahl verschiebt Mehrheiten in beide Richtungen.

| Anteil mit Gewinn in %, 2026 | Netto, mit Ziel | ohne | Schutz, mit Ziel | ohne | Steuer, mit Ziel | ohne |
|---|---:|---:|---:|---:|---:|---:|
| CDU/CSU | 23,7 | 32,5 | 47,3 | **59,2** | 69,8 | 78,4 |
| FDP | 28,1 | 33,7 | 56,4 | 61,5 | 81,7 | 87,0 |
| Grüne | 62,6 | 50,2 | 65,0 | 56,8 | 69,0 | 64,7 |
| SPD | 55,6 | **25,2** | 68,5 | **43,0** | 81,3 | 56,5 |

Fett steht, wo die Mehrheit wechselt. „Ohne“ lässt jeweils nur das eine große Ziel aus den ersten vier Zeilen oben weg. Die kleineren Ziele sind darin weiter enthalten.
