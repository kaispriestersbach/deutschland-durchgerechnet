# B1 · Wie sich Lohn und Betreuungszeiten ändern können

[Auftrag #5](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/5) · [Konzept](../../konzept/Konzept.md#was-kommt-vom-höheren-stundenlohn-an) · [Handrechnung A1](../a1/README.md) · [Eingaben](faelle.py) · [Rechenregeln](kern.py) · [Tests](../test_b1.py)

**Synthetische Vorarbeit vom 20.12.2026.** Eine Modellfamilie, ein Job und ein Kind. Die Mutter arbeitet im Modell unabhängig vom Betreuungsplan genau die jeweils vorgegebenen Minuten. Bei unveränderter Erwerbszeit kann ein passenderes Angebot die Verwandte entlasten. Ob sie tatsächlich weniger hilft, bleibt offen. [#1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/1) und [#4](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/4) sind fachliche Voraussetzungen. Der [Startbeschluss](../../forschung/p12/entscheidung.json) und menschliche Prüfvoten stehen aus.

## Rechnen und überprüfen

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen. B1 benötigt weder Forschungsdaten noch Netz oder die getrennte A4-Umgebung.

```sh
python3 -B pilot/b1/pruefen.py
python3 -B pilot/b1/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_b1*.py'
```

[pruefen.py](pruefen.py) erstellt erst die Ergebnisse mit `bericht()` und ruft anschließend zweimal A1s `abgleichen()` auf. Die Eingaben sind fest in [faelle.py](faelle.py) hinterlegt. Keine Ergebniszahl wird aus den Sollwerten eingelesen. Ein Cent oder eine Minute Abweichung, ein veränderter Fehlstatus oder ein zusätzliches Feld in den Objekten L1 und K1 stoppt die Ausgabe. Die [Handwerte](../a1/referenzen.json) waren bei der Implementierung bekannt. Der Abgleich ist eine technische Wiederholung ohne unabhängige fachliche Prüfung.

## Modelljob im Januar 2027

`brutto(cent_pro_stunde, bezahlte_minuten)` multipliziert ganze Cent mit ganzen Minuten und dividiert einmal durch 60. Bei Centbruchteilen, fehlenden Zahlen, negativen Eingaben, Gleitkommazahlen oder Wahrheitswerten bricht die Funktion mit `ValueError` ab. Auch der Wert null muss ausdrücklich als ganze Zahl 0 vorgegeben werden. Einheiten eines unbeschrifteten Ganzzahlwerts muss der Aufrufer vorab kontrollieren.

| Euro je Stunde | Bezahlte Stunden | Brutto in Euro | Änderung in Euro |
|---:|---:|---:|---:|
| 13,50 | 100 | 1.350 | Basis |
| 15,00 | 100 | 1.500 | +150 |
| 15,00 | 95 | 1.425 | +75 |
| 15,00 | 90 | 1.350 | 0 |
| 15,00 | 85 | 1.275 | −75 |
| 15,00 | 110 | 1.650 | +300 |

Bei 110 Stunden zerlegt `zerlegung` den Zuwachs in 1,50 × 100 = 150 Euro für den Satz, 13,50 × 10 = 135 Euro für die Zeit und 1,50 × 10 = 15 Euro für das Zusammenspiel. Die drei Beträge erklären dieselben 300 Euro vollständig. Die zehn zusätzlichen **Monatsstunden** sind frei vorgegeben. Im zweiten Zeitbeispiel ergeben 5.840 Minuten ohne Zwischenrundung 1.314 und 1.460 Euro.

## Formelle Betreuung vom 6. bis 12. Juli 2026

`wochenplan(bedarf, angebot)` verarbeitet sieben Listen von Montag bis Sonntag. Lokale Tagesminuten schließen den Anfang ein und das Ende aus. Nachtdienste an Mitternacht aufteilen. Bei mehreren Einrichtungen muss die erreichbare Abfolge vorher feststehen. Überlappungen jeder Seite werden vereinigt. Nur der Schnitt der beiden Seiten zählt als passend. Die Wege sind hier im Bedarf der Mutter von 8 bis 15 Uhr an fünf Tagen enthalten.

| Reservierter, erreichbarer Platz | Geöffnet in Stunden | Davon passend | Lücke je Woche |
|---|---:|---:|---:|
| 8–13 Uhr | 25 | 25 | 10 h |
| 7–14 Uhr | 35 | 30 | 5 h |
| 8–15 Uhr | 35 | 35 | 0 h |
| 8–15 Uhr, Mittwoch geschlossen | 28 | 28 | 7 h |

Ein leeres Tagesangebot `[]` belegt null Minuten. Bei `None` fehlen die Öffnungszeiten. Die Lücke beträgt dann zwischen null und dem gesamten Bedarf dieses Tages. Fehlt bei der zweiten Variante der Mittwochsbericht, liegt die Wochenlücke zwischen 240 und 660 Minuten und die Änderung zwischen −360 und +60 Minuten. Ohne Bedarf an dem fehlenden Tag ist die Lücke bestimmbar, die Öffnungsdauer bleibt unbekannt. Fehlender Bedarf sperrt die Rechnung. Ersatz am Mittwoch von 9.15 bis 12.45 und von 12.15 bis 14.30 ergibt nach Vereinigung 315 Minuten und nur noch 345 fehlende Wochenminuten.

## Wer gewinnt Zeit?

Der Bericht trennt die [Rollen aus P06](../../forschung/p06/README.md) unter `rollen`. Die Mutter hat keinen zusätzlichen Freizeitposten. Das Kind behält seine formelle Lücke unabhängig von privater Hilfe. Die Einrichtung meldet Angebot und getrennt davon die noch unbelegte tatsächliche Besetzung.

Für die Verwandte sind drei weitere Pläne ausdrücklich angenommen. Sie hilft jeweils an fünf Tagen von 13 bis 15 Uhr, von 14 bis 15 Uhr oder gar nicht. Das ergibt 600, 300 und 0 Personenminuten, also eine mögliche Entlastung von 300 oder 600 Minuten gegenüber der Basis. Für Schließung, Ersatz und unbekannten Mittwoch liegt kein privater Plan vor. `hilfe` zählt sich überschneidende Fenster je Person und je Kind getrennt. Betreut eine Person zwei Kinder gleichzeitig zwei Stunden lang, ergeben sich 240 Kindminuten und 120 Personenminuten. Diese Konten werden nie addiert.

Die separate [P09-Probe](../../forschung/p09/README.md) beginnt mit anderen Öffnungszeiten. Von 20 Zusagen sind zwölf besetzbar. Acht Kinder erhalten keinen neuen Platz. Vier verlagerte Plätze mindern den Nettozuwachs auf acht. Im Nachbarort fällt das Zeitfenster von 8–15 auf 7–14 Uhr zurück. Die vier Betroffenen verlieren je Woche zusammen 1.200 passende Minuten. Sie bleiben eine eigene Gruppe.

## Fehlende Beobachtungen im Export

Die JSON-Ausgabe enthält neben L1, K1 und den Rollen das Verzeichnis `offene_felder`. Jeder fehlende Wert ist dort genau einmal mit `feldpfad` als JSON-Pointer, `grund` und `naechster_schritt` verzeichnet. Beispielsweise bleibt `/rollen/erwerbsperson/zufriedenheit` als `null` erhalten. [P07](../../forschung/p07/README.md) trennt Lebenszufriedenheit von Arbeitszufriedenheit, Arbeitsdruck und kindlichem Wohlbefinden. Weder Geld noch Zeit dienen als Ersatzmessung. Netto, tatsächliche Anwesenheit, Entlastung und beobachtete Erwerbsreaktion bleiben ebenfalls offen. Die Ausgabe erlaubt keine Hochrechnung und keine politische Wirkungsbehauptung.
