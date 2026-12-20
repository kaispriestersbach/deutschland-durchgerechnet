# B4 · 24 künstliche Haushalte für Grenztests

[Auftrag #8](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/8) · [Fallbestand mit Sollwerten](faelle.json) · [Berechnung](faelle.py) · [Prüfbericht](pruefen.py) · [Negative und positive Tests](../test_b4.py)

**B4.1 vom 20.12.2026.** Die Auswahl zielt auf Fehler bei Statuswechseln, Rundungen, Zeitfenstern und unvollständigen Belegen. Alle Fälle sind konstruiert und ohne Forschungszugang reproduzierbar. Jeder Fall hat genau eine erwachsene Person. Paare, komplexe Unterhaltsbeziehungen und gemeinsame Veranlagungen fehlen. Aus Häufigkeiten dieser Auswahl kann man keine Anteile in Deutschland ableiten. Unabhängige menschliche Nachrechnung, Datenzugang und [Startbeschluss](../../forschung/p12/entscheidung.json) stehen aus.

## Welche Lebenslagen sind abgedeckt?

Die Zahl bei Kindern bezeichnet das Alter in Jahren. Beträge in **Cent pro Monat**. Bei Kosten gilt die Reihenfolge Wohnen, Betreuung, Fahrt. »–« bedeutet keine Position, »?« einen unbelegten oder fachlich ungeeigneten Wert. Das letzte Feld benennt die genau zu prüfenden [B2-Einzelregeln](../b2/README.md) einschließlich Sperrfällen.

| ID | Merkmal | Alter | Kinder | Sorgearbeit oder Betreuung | Jobs | Soll brutto | Kosten | Soll Kosten | B2 |
|---|---|---:|---|---|---:|---:|---:|---:|---|
| H01 | A1 Basis und Lohnschritt | 34 | 4 | Angehörige | 135000 | 135000 | 80000 / 12000 / 5000 | 97000 | – |
| H02 | A1 Mehrstunden und fehlender Mittwoch | 36 | 5 | ohne Hilfsplan | 165000 | 165000 | 92000 / 16000 / 6000 | 114000 | – |
| H03 | Regulär ohne Kinder | 30 | – | keine | 320000 | 320000 | 65000 / 0 / 4900 | 69900 | RV AV KV PV KG |
| H04 | Regulär mit Kitakind | 30 | 4 | Kita | 320000 | 320000 | 85000 / 18000 / 6000 | 109000 | RV AV KV PV KG |
| H05 | Regulär mit Geschwistern | 30 | 3, 7 | gemeinsame Hilfe | 320000 | 320000 | 105000 / 21000 / 9000 | 135000 | RV AV KV PV KG |
| H06 | Cent unter Minigrenze | 52 | – | Elternpflege | 55599 | 55599 | 36000 / 0 / 0 | 36000 | Mini Midi KG |
| H07 | Genau Minigrenze | 41 | 9 | Hort | 55600 | 55600 | 60500 / 3200 / 0 | 63700 | Mini Midi RV KG |
| H08 | Erster Cent im Übergang | 32 | 6 | Hort | 55601 | 55601 | 64500 / 4500 / 2800 | 71800 | Mini Midi RV KG |
| H09 | RV-Rundung darunter | 27 | – | keine | 134915 | 134915 | 53000 / 0 / 4100 | 57100 | RV KG |
| H10 | RV-Rundung darüber | 31 | 2 | Tagespflege | 135055 | 135055 | 68000 / 12500 / 3000 | 83500 | RV KG |
| H11 | Cent unter Midiende | 38 | 4, 6 | Kita und Hort | 199999 | 199999 | 89000 / 11300 / 1200 | 101500 | Midi RV KG |
| H12 | Genau Midiende | 55 | – | Partnerpflege außer Haus | 200000 | 200000 | 74000 / 0 / 5800 | 79800 | Midi RV KG |
| H13 | Erster Cent regulär | 43 | 12 | Angehörige | 200001 | 200001 | 79800 / 0 / 8400 | 88200 | Midi RV AV KG |
| H14 | Cent unter KV-Grenze | 47 | – | keine | 551249 | 551249 | 137000 / 0 / 11500 | 148500 | KV KG |
| H15 | Genau KV-Grenze | 39 | 8, 11 | Hort | 551250 | 551250 | 162000 / 12500 / 7900 | 182400 | KV KG |
| H16 | Oberhalb RV- und AV-Grenze | 50 | 15 | keine | 805050 | 805050 | 189000 / 0 / 18500 | 207500 | RV AV KG |
| H17 | Wohngeldbasis mit Antrag | 36 | – | keine | 100000 | 100000 | 65000 / 0 / 4000 | 69000 | WG BG KG |
| H18 | Wohngeldbasis ohne Antrag | 40 | – | Elternpflege | 120000 | 120000 | 70000 / 0 / 3600 | 73600 | WG BG KG |
| H19 | Haupt- und Nebenjob | 35 | 6, 9 | geteilte Abholung | 152000 + 30000 | 182000 | 90000 / 13000 / 8300 | 111300 | KG |
| H20 | Zweiter Job ohne Beleg | 46 | 10 | Hort | 168000 + ? | ? | 83000 / 5000 / ? | ? | KG |
| H21 | Belegter Abgang | 29 | 1 | eigene Betreuung | – | 0 | 81000 / 0 / 0 | 81000 | KG |
| H22 | Status unbekannt | 44 | 8 | ungeklärt | – | ? | 67000 / ? / 0 | ? | – |
| H23 | Allein selbstständig | 53 | – | Angehörigenpflege | – | ? | 94000 / 0 / 9000 | 103000 | – |
| H24 | Archivgrenze Juli 2024 | 37 | 5, 8 | Kita und Hort | 53800 | 53800 | 68000 / 6500 / 3000 | 77500 | Mini KG |

- **H01 und H02** verbinden die beiden [A1-Muster](../a1/README.md) mit getrennten Kalendern. Der Modelllohn bezieht sich auf Januar 2027, die Betreuung auf 6.–12. Juli 2026. Rechtsdatum 01.01.2027 bezeichnet nur die fiktive Auswertungsperiode. Für diesen Monat ist keine Rechtsregel aus B2 unterstellt. H01 bildet den Basisjob ab, H02 den gesondert vorgegebenen Job mit 110 Stunden. Die Zeitpläne verändern keine Erwerbszeit.
- **H03–H05** sind Vergleichspunkte mit identischem Monatsbrutto von 3.200 Euro, Alter 30, null bis zwei Kindern, gewerblichem Einzeljob, gesetzlicher Krankenversicherung, Testzusatzbeitrag 250 Basispunkte und Wohn- und Arbeitsort außerhalb Sachsens. H05 prüft zusätzlich gemeinsame Betreuung zweier Geschwister. Die Bezeichnung »regulär« betrifft das gewählte Beitragsprofil.
- **H06–H18** prüfen Grenzwerte und Rundungsfehler. Für H17 und H18 ist die anrechenbare Miete mit 500 Euro separat vorgegeben. Die Wohnkosten sind höher. Die Eingabe Y beträgt 604 bzw. 734 Euro. Nur H17 hat einen Antrag gestellt. Die Wohngeldformel belegt keine Zahlung. Beide Bürgergeldproben betreffen allein den Erwerbsfreibetrag, ohne höhere Absetzungen. Es gibt keine Addition der beiden Leistungen.
- **H19–H23** trennen vollständige und unvollständige Mehrfachjobs, belegten Abgang, unbekannten Verbleib und reine Selbstständigkeit. H21 enthält einen ausdrücklichen Nullbeleg. Bei H22 fehlen Status und Verdienst. H23 weist 210.000 Cent Gewinn getrennt außerhalb der L1-Ausgangsgruppe aus. Für H20 fehlt der Fahrtkostenbeleg, für H22 der Betreuungsbetrag. In beiden Fällen bleibt die Kostensumme offen.
- **H03–H23** beziehen sich auf Februar 2025 mit Rechtsdatum und Wissensgrenze 22.02.2025. **H24** hat stattdessen den Stand 01.07.2024. Kindergeld wird nur mit vorgegebener Anspruchszahl geprüft. Die Kinderzahl allein löst keine Zahlung aus.

## Unabhängiger Rechenweg für die beiden Kernfragen

Die vor B1 festgehaltenen [Handwerte](../a1/referenzen.json) und der Fallbestand bleiben von den Rechenfunktionen getrennt. Die Eingaben und Sollwerte waren bei der Implementierung bekannt. Die folgenden Kontrollen kommen ohne Modellaufruf aus.

**L1.** Für H01 sind 100 × 13,50 = 1.350 Euro vorgegeben. Bei unveränderten Stunden ergeben 100 × 15 = 1.500 Euro, also 150 Euro mehr. Bei H02 kommen 10 × 15 = 150 Euro hinzu. Das ergibt 1.650 Euro und gegenüber dem Ausgangswert 300 Euro mehr. Davon entfallen 150 Euro auf den höheren Satz, 135 Euro auf die zusätzlichen Stunden zum alten Satz und 15 Euro auf deren Zusammenspiel. Beiträge nur einmal zählen.

**K1.** Von 8 bis 15 Uhr werden einschließlich Wegezeit sieben Stunden pro Werktag gebraucht. Von 8 bis 13 Uhr sind fünf gedeckt. Die wöchentliche Ausgangslücke beträgt 5 × 120 = 600 Minuten. Bei H01 schließt die Verlängerung bis 15 Uhr die ganze Lücke. H02 deckt 7–14 Uhr an vier bekannten Tagen nur sechs passende Stunden je Tag. Der Mittwoch trägt zwischen 0 und 420 Minuten zur Lücke bei. Die Woche liegt damit bei 240 bis 660 Minuten und die Änderung bei −360 bis +60. Bei H05 ergeben die beiden parallelen Einsätze montags von 13 bis 15 Uhr 240 Kindminuten und 120 Minuten einer helfenden Person.

## Prüfumfang und Sperren

| [P10](../../forschung/p10/README.md) | Ausführbare Kontrolle |
|---|---|
| GELD | B4 vergleicht jeden Betrag und die Belege. B1 prüft die vollständigen L1-Handwerte. Die P10-Gegenprobe wiederholt auch die Nullreform. |
| ZEIT | B4 prüft den fehlenden Mittwoch und Geschwister. B1 prüft alle K1-Tage. P10 prüft zusätzlich 300 gegen 120 Minuten und 1.200 Minuten für Dritte. |
| BESTAND und BILANZ | Der getrennte P09-Verbund in der P10-Gegenprobe prüft acht zusätzliche Plätze, acht verbleibende Anmeldungen, Verdrängung und ausgeglichene Konten. Die 24 B4-Haushalte bilden keinen solchen Verbund. |
| STICHTAG | P10 akzeptiert den 22.02.2025 und verwirft den 23.02. sowie das fehlende Datum. Jeder B2-Punkt muss exakt zu Rechtsdatum, Wissensgrenze, Regel und Eingabe passen. |

Bei allen Rechenproben gilt Nulltoleranz. Beträge und Minuten werden ohne Zwischenrundung als ganze Zahlen verarbeitet. Centbruchteile sperren die Lohnrechnung. Für die B2-Einzelproben gelten deren getrennte [Rundungsregeln und Sollwerte](../b2/soll.py). Der Bericht prüft das archivierte Ergebnis gegen diese Formeln. Die gesamte RV-Gruppe im Übergangsbereich bleibt wegen der Abweichungen bei H09 und H10 gesperrt, auch die Einzelpunkte H08, H11 und H12 mit null Cent Differenz. Die 19 empirischen Prüfaufträge aus P10 bleiben gesperrt.

## Ausführen und exportieren

Ab Projektstamm mit Python ab 3.9 und Standardbibliothek. Die Ausgabe erfolgt auf der Standardausgabe.

```sh
python3 -B pilot/b4/pruefen.py
python3 -B pilot/b4/pruefen.py --json
python3 -B pilot/b4/pruefen.py --csv
python3 -B -m unittest discover -s pilot -p 'test_b4*.py'
```

`pilot.b4.faelle.haushalte()` liefert 24 geprüfte Fallobjekte. Schlüssel wie H04-P1 und H04-J1 bezeichnen die erwachsene Person und ihren ersten Job. Die Kinderliste folgt der Reihenfolge K1, K2 im Haushalt. `pruefe_b2(h)` prüft die Eingrenzung der Einzelregeln. Über die technische Freigabe des jeweiligen Punkts entscheidet zusätzlich das B2-Archiv. Es gibt keine Nettoregel und keinen Anspruch auf eine Leistung aus der Kombination von Einzelproben.

Der JSON-Bericht trennt `fehler`, `b2_sperren` und allgemeine fachliche Sperren. Pro Haushalt kennzeichnet `offen` jeden fehlenden Wert unter `werte` mit einem Pfad, Grund und nächsten Prüfschritt. Die CSV enthält eine Zeile je Feld. In `wert_json` bleiben die Werte als JSON-Literale erhalten. So steht bei H21 für das Brutto `0` mit Status `vorhanden`, bei H22 `null` mit Status `offen`. Auch leere Listen, Wahrheitswerte und Texte lassen sich unterscheiden. Die Regelvermerke stehen im JSON-Prüfbericht. Ein Fehler stoppt den Export aller Haushalte und liefert einen Fehlerstatus.

Eingaben und Sollwerte sind gemeinsam über SHA-256 der mit `json.dumps(..., sort_keys=True, allow_nan=False)` geordneten JSON-Daten in UTF-8 fixiert. Schon zwei gegensätzliche Kostenänderungen mit unveränderter Summe werden erkannt. Für eine fachliche Änderung die Fälle, Begründungen, Sollwerte und Tests erneut prüfen und die Fassung mit neuem Fingerabdruck dokumentieren.
