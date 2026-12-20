# A1 · Zwei Prüfaufträge vor Beginn des Piloten

[Auftrag #1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/1) · [Lohn](lohn.md) · [Betreuung](betreuung.md) · [Prüfplan](plan.json) · [Handwerte](referenzen.json) · Fassung 1 vom 20.12.2026

**Vorarbeit ohne Startbeschluss.** In der [P12-Vorlage](../../forschung/p12/entscheidung.json) steht bei beiden Musterfragen der Vorschlag »Weiter«. Die Zeichnung durch L und das Votum von U fehlen. [#42](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/42) bleibt Voraussetzung. Der Entwurf ergänzt [P04, Fassung 1](../../forschung/p04/versionen.json) um synthetische Kalender, exakte Sollwerte und technische Abbruchkriterien. Die wissenschaftlichen Zielgrößen bleiben unverändert.

## Was zu welchem Zeitpunkt bekannt sein darf

| Modus | Grenze des Vorwissens und Betrachtungszeitraum |
|---|---|
| Wahlvergleich | Bis einschließlich 22.02.2025 in Berlin tatsächlich verfügbare Fassungen. Damals bekannte künftige Stufen berücksichtigen. Keine nachträgliche Revision. Geplante Berichtsjahre 2026–2029. |
| Aktualisierte Rechnung | Für die technische Datumsprobe neuer Daten- und Rechtsstichtag 19.12.2026, Berichtsjahr 2027. Nur die gegenüber dem neuen Basispfad verbleibende Differenz ansetzen. Der echte Rechts- und Datenstand ist dafür noch zu belegen. |
| Historischer Rücktest | [P10 L22O](../../forschung/p10/README.md) mit Eingaben spätestens 30.09.2022, Ausgangsgruppe vor dem ersten Signal beider Stufen, Betrachtungsmonat Oktober 2022, Kalenderjahr 2022. Gegenwelt mit Juli- und ohne Oktoberschritt. Zielmonat Oktober 2023 separat prüfen. Publizierte Ergebnisse sind bekannt. Für K1 fehlen ein datierter Einführungsplan und ein geeigneter Vergleich. Der Rücktest bleibt ohne Ersatzdatum gesperrt. |

**Musterkalender** · Für die zwei Rechenproben sind das Signal am 19.02.2025 und der Beginn am 01.01.2026 frei gewählt. Sie beschreiben keine Partei oder tatsächliche Reform. Der erste volle Monat ist Januar 2026. Ein Jahreswert erfordert alle zwölf Monatsverläufe und die jeweiligen Geltungstage. L1 misst erst Januar 2027. Für K1 führt der 01.07.2026 zum folgenden Montag, dem 06.07.2026. Der Test endet am Sonntag, 12.07.2026. Diese Zeitpunkte bleiben auch bei verzögerter Durchführung fest.

## Lohn von Hand

Aus dem [Konzept](../../konzept/Konzept.md#was-kommt-vom-höheren-stundenlohn-an) stammt der Modelljob mit 100 bezahlten Stunden. Die Basis beträgt 100 × 1.350 = 135.000 Cent. Alle Varianten sind frei vorgegebene Monatsstunden.

| Rechnung in Cent | Monatsbrutto | Abzüglich 135.000 |
|---|---:|---:|
| 100 × 1.500 | 150.000 | +15.000 |
| 95 × 1.500 | 142.500 | +7.500 |
| 90 × 1.500 | 135.000 | 0 |
| 85 × 1.500 | 127.500 | −7.500 |
| 110 × 1.500 | 165.000 | +30.000 |

Die Schwelle liegt bei 135.000 ÷ 1.500 = 90 Stunden. Beim letzten Fall entfallen 100 × 150 = 15.000 Cent auf den Lohn, 10 × 1.350 = 13.500 auf die Stunden und 10 × 150 = 1.500 auf ihr Zusammenspiel. Zusätzliche Arbeit ist eine eigene Annahme.

**Neuer Randfall** · 5.840 Minuten sind 97 Stunden und ein Drittel einer Stunde. Die Basis ergibt 97 × 1.350 + 450 = 131.400 Cent. Die Variante ergibt 97 × 1.500 + 500 = 146.000 Cent. Der Unterschied beträgt 14.600 Cent. Dezimalstunden zwischendurch zu runden würde den Sollwert verändern.

## Betreuung von Hand

Der [Wochenbedarf](../../konzept/Konzept.md#wann-hilft-ein-zusätzlicher-kitaplatz) von 8 bis 15 Uhr einschließlich Wegen ergibt 5 × 420 = 2.100 Minuten. Am Wochenende ist er null. Die JSON-Intervalle enthalten lokale Tagesminuten einschließlich Beginn und ausschließlich Ende. Ein abweichender Mittwoch ersetzt den ganzen Regeltag. »Offen« meint die verfügbare Öffnungszeit. Die Lücke zählt nur die fehlenden Bedarfsminuten.

| Angebot | Offen | Davon passend | Lücke | Änderung zur Basis |
|---|---:|---:|---:|---:|
| 8–13 Uhr | 5 × 300 | 1.500 | 600 | 0 |
| 7–14 Uhr | 5 × 420 | 5 × 360 | 300 | −300 |
| 8–15 Uhr | 5 × 420 | 2.100 | 0 | −600 |
| 8–15 Uhr, Mittwoch geschlossen | 4 × 420 | 1.680 | 420 | −180 |

**Neuer Randfall** · Bei 7–14 Uhr steht mittwochs stattdessen am selben Ort Ersatz von 9.15 bis 12.45 und von 12.15 bis 14.30 Uhr bereit. Die 30 gemeinsamen Minuten zählen einmal. Die Vereinigung dauert 210 + 135 − 30 = 315 Minuten. Offen sind 4 × 420 + 315 = 1.995, passend 4 × 360 + 315 = 1.755 Minuten. Damit fehlen 345 Minuten, 255 weniger als bisher. Fehlt bei der Variante 7–14 Uhr der gesamte Mittwochsbericht, sind nur 240 bis 660 Minuten Lücke und damit −360 bis +60 Minuten Veränderung belegt.

**Zwei getrennte Kontrollen** · Die Verwandte deckt bisher die zehn offenen Stunden. Daraus entsteht kein zusätzlicher Zeitgewinn für die Mutter. Hilft eine Person montags von 13 bis 15 Uhr zwei Kindern gleichzeitig, sind das 240 Kindminuten und 120 Minuten ihrer Zeit. Im separaten [P09-Verbund](../../forschung/p09/README.md) reichen 20 Zusagen für 12 besetzbare Plätze. Acht Kinder erhalten keinen neuen Platz. Vier Abgänge im Nachbarort begrenzen den Nettozuwachs auf acht Plätze. Dort fehlen zusätzlich 4 × 300 = 1.200 Minuten. Die Nachbarkinder verändern den Nenner der Ausbaugruppe nicht.

## Vor Einsicht in Prüfergebnisse

Die Rechenwege wurden unabhängig von der späteren Implementierung für [B1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/5) arithmetisch hergeleitet und als feste Werte hinterlegt. Konzepttabellen und P09-Ergebnisse waren bekannt. Es gab keine unabhängige menschliche Nachrechnung. Die öffentlichen Muster dienen ausschließlich der Entwicklung.

- **Technik** · [P10](../../forschung/p10/matrix.json) verlangt null Abweichung für jeden einzelnen Betrag, jede Minute, jeden Bestand und jeden Belegstatus. Auch eine korrekte Differenz bei zwei fehlerhaften Ausgangswerten fällt durch.
- **Zurückzuhalten** · Der Plan nennt L22O und KITA samt Zielwerten und Fehlstatus. Z trennt die Prüfdaten vorab von Entwicklung und Kalibrierung, einschließlich aller verbundenen Personen, Haushalte und Gebiete. Auswahl, Kennung, Rechtsgrundlage und Zugriff sind offen. Keine unveröffentlichten Prüfdaten wurden eingesehen. Eine tatsächliche Reservierung ist noch nicht belegt.
- **Empirie** · Relevanz, Mindestvorteil und Fehlertoleranz sind unbekannt. Das sperrt die Prüfung. Gemäß [P04](../../forschung/p04/README.md) bleiben zwei zweiseitige Haupttests mit je 2,5 % Niveau, 97,5-%-Intervallen, mindestens 80 % geplanter Teststärke bei der relevanten Änderung und höchstens dieser Änderung als geplanter Intervallhalbbreite vorgesehen. Vor Einsicht müssen L und U Grenzen, unabhängige Gruppen, Ausfälle, Vorperioden, Präzision und Verfahren je Frage begründen. Geänderte Spezifikationen nach Einsicht benötigen eine neue Fassung und neue unbenutzte Prüfdaten.

## Offline prüfen

```sh
python3 pilot/a1/pruefen.py
python3 -m unittest discover -s pilot -p 'test_a1*.py'
```

Der Prüfer kontrolliert Fassungen, Prüfsummen und Sperren. Die spätere Implementierung übergibt an `abgleichen("L1-Muster", ist)` oder `abgleichen("K1-Muster", ist)` jeweils das vollständige Objekt unter dem gleichnamigen Schlüssel L1 oder K1 aus [referenzen.json](referenzen.json) mit ihren selbst berechneten Werten. Bereits ein zusätzliches Ergebnisfeld bricht den Vergleich ab. Die Negativtests versuchen getrennt jede Wirkungskennung aus P07, jeden P10-Auftrag und jede P12-Aussage als Ausgabe einzuschleusen. Der technische Vergleich erteilt keine fachliche Freigabe.
