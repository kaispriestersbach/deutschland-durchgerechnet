# Wie gehen Ziele und unbezifferte Maßnahmen in die Rechnung ein?

**Vorschlag an die Projektleitung vom 28. Dezember 2026 · nicht beschlossen.** Die Hauptwerte von [Lauf 6](lauf6/README.md) sind unverändert. Der Vorschlag stammt von KI. Eine unabhängige Fachprüfung steht aus.

**Empfehlung: Kern und Ziele getrennt rechnen und immer nebeneinander zeigen.** Der Kern enthält nur Maßnahmen, bei denen das Programm sagt, was der Staat tut und in welcher Höhe. Eine zweite, gleichrangige Spalte rechnet alle bezifferten Ziele als erreicht. Eine Aussage über Mehrheiten gilt nur dann als stabil, wenn beide Spalten übereinstimmen.

## Warum braucht es eine Regel?

Das [Register](../../programmauftrag/r0/konsens/register.csv) unterscheidet Maßnahmen und Ziele. Die Hauptrechnung folgt dieser Unterscheidung bisher nicht. Sie bucht einige Ziele als erreicht und lässt andere Vorhaben offen. Betroffen sind mindestens sechs Programme.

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

## Die Regel im Wortlaut

Für jede Programmstelle gelten dieselben drei Fragen, bei Einnahmen wie bei Ausgaben.

1. **Sagt das Programm, was der Staat tut und in welcher Höhe?** Er ändert einen Satz, zahlt einen Betrag, setzt einen Preis fest oder stellt eine genannte Zahl von Menschen ein. Dann gehört die Stelle zum **Kern**, auch wenn das Register sie als Ziel führt. Beispiel ist das Ticket für 49 €.
2. **Steht nur ein messbares Ergebnis im Programm?** Der Weg dorthin fehlt, etwa bei einer Quote oder einem Personalbestand. Dann gehört die Stelle zur Spalte **mit Zielen**. Dort wird das Ziel genau erreicht. Es gilt das genannte Jahr, sonst ein gleichmäßiger Aufbau bis 2029. Fehlt ein Tarif, nennen wir die verwendete Lesart.
3. **Fehlt beides?** Dann bleibt der Posten **offen**. Er zählt nicht als null. Wir nennen je Partei die Zahl der offenen Posten und ob sie die Lücke eher vergrößern oder verkleinern.

Schätzungen der Parteien selbst, etwa 17 und 18 Mrd. € bei der Linken, erscheinen als Parteiangabe neben dem Ergebnis. Sie gehen in keine der beiden Spalten ein, solange wir sie nicht nachrechnen können.

**Grenzfälle.** Eine Bundeswehr mit 203.000 Soldatinnen und Soldaten ist ein Bestand, kein Schritt dorthin. Nach dem Vorschlag gehört sie zu den Zielen, ebenso die 100.000 zusätzlichen Pflegekräfte in Krankenhäusern. Die Einstellung von 160.000 Lehrkräften und die Schaffung von 100.000 Stellen in Pflegeheimen bleiben im Kern. Die Einordnung im Register stammt aus KI-Lesungen. Vor einem neuen Lauf sollte die Projektleitung die Liste der Ziele einzeln bestätigen.

## Was ist zu entscheiden?

1. **Welche Regel gilt?** Empfehlung C mit dem Wortlaut oben.
2. **Welche Rechengrößen ändern sich im nächsten Lauf?** Zwei Korrekturen sind an der Quelle belegt, der dritte Punkt bleibt offen. Alle drei hängen nicht von der Zielregel ab.
   * *Körperschaftsteuer.* Empfehlung: Basis 429,5 statt 261,1 Mrd. €. Grundlage ist das [Finanztableau in BT-Drucksache 21/323, S. 14](https://dserver.bundestag.de/btd/21/003/2100323.pdf#page=14). Der Wert gilt in Preisen von 2028 und ist noch nicht auf 2025 umgerechnet. Das sollte vor dem neuen Lauf geschehen.
   * *Renten.* Empfehlung: Zuschlag für alle 26,2 Mio. Renten nach [DRV-Statistik Band 236, S. 23](https://www.deutsche-rentenversicherung.de/SharedDocs/Downloads/DE/Statistiken-und-Berichte/statistikpublikationen/statistikband_rente.pdf?__blob=publicationFile#page=23). Das BSW fordert ihn für alle Renten. Ein höheres Rentenniveau wirkt ebenfalls auf alle Rentenarten.
   * *Neue Stellen.* Empfehlung: weiter als Spanne zeigen. Wie viele Kräfte aus anderen Stellen kommen, ist nicht belegt.

Nach der Entscheidung entsteht ein **neuer Lauf mit eigenen Tabellen**. Lauf 6 und die [eingefrorene Fassung](README.md) bleiben bytegleich. Bis dahin gelten die Hauptwerte von Lauf 6 mit den dort genannten Einschränkungen.
