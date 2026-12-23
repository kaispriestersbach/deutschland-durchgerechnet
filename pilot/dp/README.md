# D-P · Externe Prüfung der Implementierung

[Auftrag #15](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/15) · [Acht Prüftage](auftrag-0.3.1.json) · [Prüfakte und Votenbogen](votum.md) · [Formale Prüfung](pruefen.py) · [Tests](../test_dp.py)

**Offen, 23.12.2026.** Geplant sind acht externe Personentage in den Pilotwochen 14 und 15, zusätzlich zu den 100 internen Tagen. Der tatsächliche Aufwand ist unbekannt. Es liegen keine externe Besetzung, Unabhängigkeitserklärung, Nachprüfung oder schriftliche Abnahme vor. Der [technische Kandidat C3.2](https://github.com/kaispriestersbach/deutschland-durchgerechnet/commit/10fa69ad86354eedc069ea5fcc1d4b1e7b173637) enthält die korrigierte Verarbeitung der Jobdaten. [D2](../d2/README.md) hat ihn noch nicht zur Prüfung übergeben. Die Ergebnisse und geprüften Korrekturen aus [D1](../d1/README.md) stehen aus.

[P11](../../forschung/p11/README.md) behandelt das Forschungsdesign in fünf separat kalkulierten Tagen. Hier prüft die externe Fachperson U die fertige Implementierung. Beide Prüfungen haben eigene Versionen, Rollenbelege, Befundlisten und Voten. Die Forschungsleitung L entscheidet erst in [D3](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/16) über jede weitere Nutzung. Weder ein Softwaretest noch ein KI-Beitrag zählt als menschliche Prüfung.

Die archivierte [Fassung DP.1](auftrag.json) bleibt Teil der historischen Prüfungen F5 und H1. Für diesen Auftrag gilt DP.2.

## Vor der Einsicht

L und U dokumentieren Auftrag, Kompetenzen, Auftraggeber, Vergütung, Geldgeber und Einflussrechte. Bindungen an Parteien, Datengeber, Betroffene oder Umsetzungsteam einschließlich früherer Mitarbeit, Mandate, Beteiligungen und Beratung je mit Zeitraum, Folgen und ausdrücklich »keine«, »vorhanden« oder »ungeklärt« festhalten. [P01](../../forschung/p01/README.md) gilt auch für Vertretungen. Bei ungeklärtem Konflikt die betroffenen Schritte aussetzen. Eine unbeteiligte Vertretung wiederholt diese Schritte selbst.

Die Übergabe braucht eine nach D1 geprüfte D2-Fassung, eine vollständige Quellrevision, die SHA-256-Werte von ZIP und darin enthaltener Datei `pilot/d2/bestand.json` sowie einen getrennt bestätigten Beleg von L. U vergleicht die Kennungen vor dem Ausführen fremden Codes. Bei Abweichung die Übergabe stoppen. D-P-Unterlagen getrennt vom unveränderten D2-Archiv halten. Keine personenbezogenen Protokolle, Volltexte oder Zugangsdaten ins Repository legen.

## Arbeitsauftrag für acht externe Tage

**Vor der ersten Ausführung** die eigenen erwarteten Beträge, Minuten, Status und Begründungen gemäß den Eingaben der Tage 2–7 festhalten, datieren und getrennt verwahren. Erst dann Projektlösungen, Solltabellen und Exporte aufdecken. Bereits bekannte Ergebnisse kennzeichnen. Für jede Aufgabe mindestens einen eigenen Gegenfall ergänzen. Fehlende Zeit oder Zugänge als ungeprüft ausweisen.

| Tag | Aufgabe und eigenständiger Prüfweg |
|---|---|
| 1 · D2 | Bestätigten Stand in frischer Umgebung nachbauen. Betriebssystem, Python, Paketstände, Befehle und Laufzeiten protokollieren. D2-Archiv mit `python3 -B pilot/d2/pruefen.py --vergleich PFAD_ZUM_ZIP` gegen die Neuberechnung prüfen. Alle 24 Haushalte und vier Ausgabedateien getrennt abgleichen. Dateiauswahl, Protokolle und Freitext auf unzulässige Inhalte prüfen. |
| 2 · L1 | Januar 2027, 100 Stunden zu 13,50 €. Je 85, 90, 95, 100 und 110 Stunden zu 15 € nachrechnen. Satz, Zeit und Zusammenspiel getrennt herleiten. Den Wechselpunkt und den unveränderten Lauf prüfen. [B4](../b4/README.md) H19–H23 mit Mehrfachjob, fehlendem Beleg, Abgang und unbekanntem Status gegen [B1](../b1/README.md) abgrenzen. Welche Personen gehen bei einer reinen Beschäftigtenauswahl verloren? |
| 3 · K1 | Woche ab 06.07.2026, Bedarf mit Wegen 8–15 Uhr an fünf Tagen, alter Platz 8–13 Uhr. 7–14 und 8–15 mit Ausfall, unbekanntem Mittwoch, Ablehnung samt Altplatz und überlappendem Ersatz rechnen. Bei H05 zwei Kinder zugleich betreuen. Für [P09](../../forschung/p09/README.md) die Verlagerung von vier Plätzen zwischen zwei Orten getrennt von der Ausgangsgruppe bilanzieren. |
| 4 · B2 | Aus den [Originalregelbelegen](../b2/README.md) die Nachbarwerte um 556 € und 2.000 €, die Arbeitnehmerbeiträge für 1.349,15 € und 1.350,55 € sowie den Tarif für 15.000 € zu versteuerndes Jahreseinkommen herleiten. Juliwissen 2024 und rückwirkenden Tarif trennen. Rohwerte und beide Rundungsschritte vergleichen. GETTSIM mit der dokumentierten Umgebung separat wiederholen. Unzugängliche Zweitmodelle kennzeichnen. |
| 5 · C1 | Für H03 und H04 aus [C1](../c1/README.md) die Monatskonten für Juni und Juli sowie das Jahr aus den einzelnen Zahlungen rekonstruieren. Den fiktiven Kontoeingang vom Netto unterscheiden. Interne Zuweisung konsolidieren. Bei offener Finanzierung, Zusatzabgabe und Kürzung die belastete Seite benennen. Eine vollständige Gegenbuchung doppelt zufügen. Eine ausgeglichene Summe allein genügt nicht. |
| 6 · B3 | Aus [B3](../b3/README.md) Q25, Tabellen 2 und 5, und Q27, Tabellen 3 und 4, im Original vergleichen. Zielgröße, Skala, Ausgangsgruppe, Abgänge, Unsicherheit, Gegenbefunde und Übertragbarkeit festhalten. Für eine Randstunde in einer bestehenden Kita die Abgrenzung zu neuem Zugang prüfen. Einen unzulässigen Transfer von Elternzufriedenheit auf Kindeswohl und eine Doppelzählung vermittelter Wirkungen versuchen. |
| 7 · C2 | Anhand [A2](../a2/README.md) und [C2](../c2/README.md) eine Betragsforderung und ein reines Verfahrensziel nachschlagen. Gleichen Text verdeckt und mit vertauschten Namen von A und B getrennt kodieren lassen. Dissens samt Einwänden sichern. [C4](../c4/README.md) auf falsche Datierung, abweichende Grundgesamtheit, Brutto-/Nettoverwechslung, nicht gedeckte Finanzierung und asymmetrische Schocks prüfen. |
| 8 · C3 | [Anzeige](../c3/README.md) per Tastatur und bei 320 Pixel Breite prüfen. Auswahl, Zurücksetzen, Quellen, CSV und Druck für A mit geschlossenem Mittwoch und B mit 85 Stunden vergleichen. Offene Werte von null trennen. D1-Fehler bis zum Nachtest der korrigierten Fassung verfolgen. Auflagen, abweichende Stimmen und verbleibende Grenzen je Teil schriftlich festhalten. |

Für genau definierte Rechenfälle gelten die [P10](../../forschung/p10/README.md)-Toleranzen von null Cent bzw. Minuten nach der vorgeschriebenen Rundung. Basis, Variante und Differenz einzeln vergleichen. Einen bekannten Modellfehler zu reproduzieren bestätigt dessen Auftreten. Die betroffene Regel bleibt gesperrt. Zugang, Verständlichkeit, Identifikation und reale Übertragbarkeit brauchen eigene Belege.

## Was an L zurückgeht

Den [Votenbogen](votum.md) für jeden der acht Teile ausfüllen. Je Aussage die zulässige Reichweite, ausdrückliche Ausschlüsse und die erforderliche erneute Prüfung benennen. Für jeden Befund Quellstelle, Version, Ursache, Folgeausgaben, Verantwortung, Frist und Gegenstimmen erhalten. Die reale Akte bleibt im geschützten Bereich. Nur eine bereinigte Fassung nach vereinbarter Ausgabekontrolle weitergeben.

- **Kritisch** betrifft unter anderem eine potenziell falsche Aussage, Zuordnung oder unzulässige Datenausgabe. Betroffene Teile einschließlich Folgeausgaben sofort sperren. Bei unklarer Reichweite den gesamten Lauf sperren. Eine andere unbeteiligte Fachperson prüft erneut.
- **Erheblich** erfordert eine begründete Einschränkung. Außerhalb des abgegrenzten Bereichs bleibt die Aussage gesperrt.
- **Hinweis** betrifft die Nachvollziehbarkeit ohne erkennbaren Einfluss auf das Urteil. Korrektur und Frist weiterverfolgen.

Die technische Liste führt alle offenen Auflagen bis zur Nachprüfung als Sperren für die uneingeschränkte Nutzung. Geänderte Programmdateien erfordern einen neuen D2-Stand und eine eigene D-P-Akte. Alte Befunde mit Herkunft in die neue Akte übernehmen, dort neu prüfen und alle betroffenen Folgeausgaben wiederholen. Die Nachprüfung muss zum **selben Paket wie das abschließende Votum** gehören. Ein alter Test schließt keine neue Auflage. Bei fehlender Nachprüfung bleibt sie offen.

## Vorbereitung lokal prüfen

Python ab 3.9 und Standardbibliothek im Projektstamm. Die Befehle erzeugen keine menschlichen Einträge. Das Prüfen einer späteren externen Kopie ist im [Votenbogen](votum.md) beschrieben.

```sh
python3 -B pilot/dp/pruefen.py
python3 -B pilot/dp/pruefen.py --json
python3 -B pilot/dp/pruefen.py --vorlage
python3 -B -m unittest discover -s pilot -p 'test_dp.py'
```
