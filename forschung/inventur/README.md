# Wie weit trägt der Vergleich der sieben Programme?

**Gesamtinventur vom 23. Dezember 2026** · [Entwicklungsplan und Stoppregeln](../../konzept/Entwicklungsplan-0.4.1.md) · [35 Themen × 7 Parteien](Felder.md) · [Einzelne Forderungen](spur.csv) · [18 P1-Fragen](fragen.csv)

**Der gemeinsame Lauf zeigt bereits, unter welchen Annahmen einzelne Gruppen gewinnen oder verlieren.** Er trägt noch kein Urteil über die sieben Gesamtprogramme. Beim gleichen Programmausschnitt der Union gewinnt das unterste Einkommenszehntel bei Kreditfinanzierung im Mittel 190 € im Jahr. Bei halber Umlage verliert es 85 €, bei voller Umlage nach Einkommen 374 €, bei voller Umlage nach Erwachsenen 1.363 €. Wer die Lücke trägt, entscheidet hier schon über die Richtung.

## Wie häufig kippt das Ergebnis?

[Nachrechnung für 2026](finanzierung.csv) im [gemeinsamen Lauf 2621e0b](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/2621e0b857a3a24154f8564313021a147e062472/forschung/simulation). Die ersten vier Spalten zeigen die mittlere Budgetänderung in Euro pro synthetischer Kernfamilie und Jahr, einschließlich Alleinlebender. Darin stecken auch Preiseffekte und Vermögensteuer. Rechts steht, bei wie vielen Gruppen der Mittelwert je nach Finanzierung positiv und negativ ausfällt.

| Ausschnitt | Kredit | Halb nach Netto | Ganz nach Netto | Je Erwachsenem | Zehntel mit Wechsel | Haushaltstypen mit Wechsel |
|---|---:|---:|---:|---:|---:|---:|
| AfD | +3.748 | +2.079 | +322 | +320 | 4/10 | 2/6 |
| BSW | +5.169 | +2.838 | +385 | +381 | 5/10 | 1/6 |
| CDU/CSU | +1.905 | +927 | −103 | −104 | 7/10 | 4/6 |
| FDP | +3.265 | +1.596 | −161 | −164 | 7/10 | 5/6 |
| Grüne | +347 | −17 | −400 | −401 | 8/10 | 4/6 |
| Die Linke | −525 | −528 | −532 | −532 | 0/10 | 0/6 |
| SPD | +276 | −37 | −366 | −367 | 7/10 | 5/6 |

**38 von 70** Kombinationen aus Partei und Einkommenszehntel und **21 von 42** Kombinationen aus Partei und Haushaltstyp wechseln das Vorzeichen. Selbst bei einer von uns gewählten Schwelle von mehr als 100 € auf beiden Seiten der Null bleiben 33 bzw. 20. Die Schwelle dient allein der Gegenprobe. Die Gruppen überschneiden sich. Die Zählung sagt nichts über den Anteil betroffener Personen. Ein stabiles Vorzeichen über diese vier Wege lässt andere Unsicherheiten offen.

Wir halten das Modell mit Reaktionen, das Jahr, die Ausgangsgruppen und die ausgewählten Regeln fest. Nur die Finanzierung der verbleibenden Lücke variiert. Konsum und Rückfluss reagieren mit. Die vier Wege sind gemeinsame Modellannahmen. Die tatsächlich vorgeschlagenen Einsparungen, Finanzierungsquellen und ihre Empfänger müssen wir einzeln zuordnen. Überschüsse bleiben Guthaben. Ein Kredit verschiebt Lasten in spätere Jahre. [Annahmen und Grenzen](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/2621e0b857a3a24154f8564313021a147e062472/forschung/simulation/Methode.md)

## Vom Programm zur Rechnung

| Programm | Registerpositionen | Davon Maßnahmen | P1 aller Arten | Teilregelbezüge | Reine Referenzen |
|---|---:|---:|---:|---:|---:|
| AfD | 1.167 | 580 | 43 | 1 | 0 |
| BSW | 784 | 353 | 30 | 5 | 0 |
| CDU/CSU | 1.589 | 768 | 36 | 4 | 0 |
| FDP | 1.037 | 608 | 27 | 2 | 0 |
| Grüne | 2.543 | 1.445 | 43 | 3 | 1 |
| Die Linke | 1.756 | 1.161 | 57 | 11 | 0 |
| SPD | 1.433 | 626 | 26 | 3 | 2 |

Die [25 eigenen Festlegungen](basis/regeln.csv) verweisen direkt auf 32 Kennungen. Davon gehören 28 zu Maßnahmen und eine zu einer Ablehnung. Drei weitere bestätigen den Vergleichspfad. **Von 262 P1-Positionen haben 13 einen Teilregelbezug, drei einen Referenzbezug und 246 keinen einzeln nachweisbaren Bezug in dieser Tabelle.** Eine Verknüpfung kann nur einen Teil einer Forderung betreffen. Mehrere Kennungen können dieselbe Rechnung stützen. Der ifo-Block wirkt zusätzlich, ohne jeden Tarif- und Transferbeitrag einzeln auszuweisen. Aus den Anzahlen lässt sich daher kein Prozentwert für die politische oder finanzielle Vollständigkeit ableiten.

Die [Feldmatrix](matrix.csv) unterscheidet 179 offene Felder, 28 ungeklärte Beiträge im ifo-Paket, vier reine Paketfelder, drei Paketfelder mit Teilregel, 19 weitere Teilregelfelder, drei Referenzen, sieben gemeinsame Finanzierungsszenarien und zwei Felder ohne eigene Registerposition. Eine offene Position ist keine Nullwirkung. Die Feldzuordnung folgt dem Register. So stehen Sportvereine auch unter Familie. Die [P1-Fragen](fragen.csv) überschneiden sich, Q01 gilt für alle 262 Positionen. Ein Bezug bei Q02 belegt noch keine vollständige Finanzierung.

## Was tatsächlich zusammenläuft

| Bestandteil | Was vorhanden ist | Wo der Vergleich endet |
|---|---|---|
| [R0 und P1](../programmauftrag/r0/p1/README.md) | Register, Programmnachweise, Annahmen, Varianten und Buchungswege | Eine ausgearbeitete Lesart ist noch keine ausgeführte Berechnung. Die Zweitcodierung durch KI ersetzt kein unabhängiges Fachurteil. |
| [R1](../programmauftrag/r1/README.md) | Sieben künstliche Haushalte, zwei Betriebe, öffentliche Ebenen und Gegenkonten, monatlich 2026–29 | Ein konstruiertes Paket prüft Wechselwirkungen. Die getrennten Staatskonten fehlen in dieser Tiefe im gemeinsamen Lauf. |
| [Bevölkerung #92](../bevoelkerung/README.md) und [R2](../programmauftrag/r2/README.md) | 267 synthetische Profile aus 35 Gruppen der EVS 2018 sowie separate Fallrechnungen und Teilstichproben | Vermögen, Bezug und Konsum im selben Fall beruhen teilweise auf Zuordnung. Der gemeinsame Lauf rekonstruiert eine eigene Bevölkerung aus Gruppen. Ergebnisse verschiedener Grundgesamtheiten lassen sich nicht summieren. |
| [Gesamtlauf #100](https://github.com/kaispriestersbach/deutschland-durchgerechnet/pull/100) | ifo-Steuer-, Beitrags- und Transferpaket sowie Teile von Lohn, Ernährung, Klima, Betrieben, Renten und Vermögen. 2026–29 mit Verteilung, Armut, Nachfrage und Finanzierung | Die Jahresrechnung nutzt auch Informationen nach dem historischen Stichtag. Es fehlen vollständige Jahresrechtsstände und Übergänge. Arbeitsangebot ist keine Beschäftigungsprognose. Inländische Nachfrage misst kein BIP. |
| [Lohn und Betreuung](../../pilot/README.md), [Lebensmittel](../machbarkeit/README.md), [Demo](../../demo.html) | Wiederverwendbare Fallprüfungen, Preisweitergabe und anschauliche Beispiele | Die gemeinsame Rechnung übernimmt ausgewählte Impulse. Sie simuliert weder den kompletten Dienstplan noch regionale Plätze, Ladenpreise oder den gesamten Warenkorb. Die Demo ist ein separater Vergleich. |
| [Soziale und institutionelle Folgen](Felder.md) | Einkommensverteilung und Armutsmaße im Lauf, weitere Zielgrößen im Auftrag | Aufenthaltsstatus, Pflegebedarf, Rechtszugang, Zeit und Teilhabe bleiben eigenständige offene Ergebnisse. Ein Eurobetrag deckt sie nicht ab. |

### Welche Lücken ändern die Aussage?

* **Wohlhabende Haushalte.** Bei der Linken reicht das modellierte jährliche Vermögensteueraufkommen im [Sensitivitätsvergleich](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/2621e0b857a3a24154f8564313021a147e062472/forschung/simulation/README.md) von 24,2 bis 72,6 Mrd. € bei gleichem Mittel an der Spitze. Die Verteilung innerhalb der Spitze entscheidet mit über den Staatssaldo. Erbfälle wie bei `fdp-10.1` fehlen dort. Laufendes Einkommen, Liquidität, Eigentum und einmalige Erbschaft getrennt ausweisen.
* **Rente.** `bsw-30.4` und `N76` erzeugen Zuschläge, `N77` und `N78` entsprechen der Referenz. Wer nach 45 Jahren ausscheiden könnte (`afd-14.3`), welche Beiträge entfallen und wer länger arbeitet, fehlt.
* **„Remigration“ und Währung.** Für die AfD stehen unter anderem Abschiebung vollziehbar Ausreisepflichtiger (`N72`), freiwillige Rückkehr (`N73`) und Änderungen der Duldung im Register. Es gibt keine gemeinsame Zahl tatsächlich Ausreisender. Eine nationale Währung (`afd-53.2`) betrifft zusätzlich die Vergleichbarkeit von Löhnen, Schulden und Kaufkraft. Beides fehlt im Geldvergleich.
* **Armut und Teilhabe.** Beim BSW sinkt im Mischfall 2026 der Anteil unter der festen Grenze um 1,33 Prozentpunkte und steigt unter der mitwandernden um 1,51 Punkte. Beide Maße gehören nebeneinander. Beim BSW-Vereinszuschuss (`bsw-33.1`) wären maximal 150 € fürs erste Jahr, tatsächlicher Beitrag, freie Plätze, zusätzliche Eintritte und Bundesausgaben getrennt zu prüfen. Der Zuschuss allein sagt wenig über die Teilnahme.

## #81 pausiert

[Entwurf #98, Stand 0461e68](https://github.com/kaispriestersbach/deutschland-durchgerechnet/tree/0461e683e4df433669ce93888b79cd8f61aac4c1/forschung/programmauftrag/r2) dokumentiert den historischen Bezugspunkt. Die [Robustheitsbilanz](../bevoelkerung/bilanz/README.md) berücksichtigt zusätzlich den Paarlauf bei `3473c50` und die Finanzierung aus #102. Der Ausbaustand ordnet [877 Positionen](basis/r2.csv) ein, darunter 239 Schnittstellen und 163 offene Positionen. Die Kennzeichnung stammt allein aus dem Ausbau. Spätere Diagnosen und die Integration in #100 werden getrennt beurteilt.

[40 veröffentlichte Vergleichswerte](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/0461e683e4df433669ce93888b79cd8f61aac4c1/forschung/programmauftrag/r2/leistungen/README.md) prüfen einzelne Leistungsschritte. Bei [168 bezifferten Familien- und Vergleichsfällen](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/0461e683e4df433669ce93888b79cd8f61aac4c1/forschung/programmauftrag/r2/familien/README.md) sinkt der mittlere absolute Abstand durch drei Diagnoseannahmen von 356 auf 215 € jährlich. Bei Paaren mit zwei Kindern steigt er von 406 auf 435 €. Eine allgemeine Übernahme dieser Annahmen wäre unbegründet. SOEP und PASS wurden für diese Diagnose nicht selbst ausgewertet. Die Anträge bleiben Entwürfe. [Wiederaufnahmebedingungen](../../konzept/Entwicklungsplan-0.4.1.md)

## Reproduktion

Der Ausgangsstand auf main ist `c291157`. Die Inventur bindet zwei Entwürfe an feste Commits. Sie schließt spätere und uncommittete Arbeiten an der eigenen Steuerintegration in #100 aus. Für spätere Läufe müssen zusätzlich deren eigene Eingaben und Verknüpfungen geprüft werden.

```sh
python3 -B forschung/inventur/pruefen.py
python3 -B -m unittest forschung.test_inventur
```

Der erste Befehl erzeugt alle Auswertungen im Speicher aus [Register](../programmauftrag/r0/konsens/register.csv), P1, Anforderungen und den drei Auszügen in `basis/` und vergleicht sie bytegenau. `--schreiben` erneuert die Auswertungen. Die Einzelspur enthält die gekürzte Lesart mit PDF-Seite, der Schlüssel ID führt zu allen Belegen und offenen Annahmen im Register. Leere R2-Felder liegen außerhalb der Ausbautabelle. In der Finanzierungstabelle bedeutet D1 das unterste, D10 das oberste Zehntel nach bedarfsgewichtetem Ausgangseinkommen. Die sechs Typen unterscheiden Erwachsene und Kinderzahl.

Mit beiden Commit-Objekten im lokalen Git-Speicher lässt sich auch die Herkunft der drei Auszüge aus dem Projektstamm prüfen. Die Neuberechnung läuft in einem separaten temporären Ordner.

```sh
ziel=$(mktemp -d)
git archive 2621e0b857a3a24154f8564313021a147e062472 | tar -xf - -C "$ziel"
git show 0461e683e4df433669ce93888b79cd8f61aac4c1:forschung/programmauftrag/r2/ausbau/ergebnisse/regeln.csv > "$ziel/r2.csv"
(cd "$ziel" && python3 -B -m forschung.simulation.pruefen --lokal --ziel lauf)
python3 -B forschung/inventur/pruefen.py --abgleich "$ziel/lauf" "$ziel/forschung/simulation/regeln.csv" "$ziel/r2.csv"
```

Der Abgleich prüft zusätzlich sämtliche Feldstände, Anzahlen und Bezüge gegen die erzeugte Feldertabelle. Das ist eine technische Wiederholung desselben Modells. Die empirische und unabhängige fachliche Prüfung bleibt offen.
