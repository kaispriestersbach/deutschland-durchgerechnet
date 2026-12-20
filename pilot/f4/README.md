# F4 · Was lässt sich aus sieben Wahlprogrammen vergleichen?

[Prüfansicht](../programmvergleich/programme.html) · [Auftrag #24](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/24) · [Ausgangsfragen und Umsetzungsvarianten](umsetzung.json) · [Rechnung](pruefen.py) · [Tests](../test_f4.py)

**F4.1 vom 20.12.2026 · Vorläufige Quellensichtung zum 22.02.2025.** Von 21 Feldern enthalten sechs eine bezifferte Teilregel. Keine der drei Untersuchungsfragen lässt sich für ein Programm vollständig durchrechnen. Beide unabhängigen Bewertungen je Feld fehlen. Alle Parteiwirkungen und der Vergleich von Salden bleiben gesperrt.

## Was die Abdeckung bedeutet

Die Auswahl folgt der [Projektregel aus dem Konzept](../../konzept/Konzept.md#wie-aus-einem-wahlprogramm-eine-regel-wird). CDU und CSU zählen mit dem gemeinsamen Programm einmal. Je Programm wird pro Thema genau **eine Frage** untersucht. Die 49 Fundstellen enthalten auch mehrere Suchbegriffe auf derselben PDF-Seite. Die Anzahlen messen weder die Bedeutung noch den Umfang der gesamten Programme.

| Gemeinsame Frage | Erfasst | Vollständig berechenbar | Teilweise berechenbar | Offen |
|---|---:|---:|---:|---:|
| Arbeit · Höhe und Beginn der allgemeinen Lohnuntergrenze | 7 | 0 | 4 | 3 |
| Familie · Tatsächlich passendes Betreuungsfenster | 7 | 0 | 1 | 6 |
| Wohnen · Wohngeldanspruch, Zugang oder Zahlung | 7 | 0 | 1 | 6 |

Die [A2-Fundstellen](../a2/register.json) belegen, wo die redaktionellen Zusammenfassungen zu überprüfen sind. Beschlussdatum, Dateifassung, Abruf und SHA-256 gehören zur Quelle. Die Erstverfügbarkeit genau dieser Dateien am Stichtag ist ungeklärt. Der Offline-Lauf prüft die gespeicherten Angaben. Ein neuer Abgleich mit den extern archivierten Originalen folgt der [A2-Anleitung](../a2/README.md).

[C2](../c2/README.md) unterscheidet den Quellentyp von der rechnerischen Abdeckung. Eine bestimmte Teilregel kann für die eigentliche Frage unvollständig sein. Ein fehlender Wert bleibt offen. Beispiele dafür sind der Personalschlüssel nach Altersgruppe und die Dreimonatsfrist für einen Wohngeldbescheid. Aus ihnen folgen weder zusätzliche Öffnungsminuten noch ein Zahlungstermin.

## Wie die Ebenen getrennt bleiben

| Ebene | Bedeutung |
|---|---|
| Programm | Vorläufige Paraphrase aus A2 mit PDF-Seiten und Suchbegriffen, Adressaten, Zeitraum, Finanzierung und Wechselwirkungen. |
| Institutionen | Zuständigkeiten und notwendige Schritte aus dem jeweiligen A2-Pfad. Rechtsstand und Zustimmung vor Anwendung fachlich prüfen. |
| Kapazität | Eigene Prüffrage je Feld und verlangter Vollzugsnachweis. Ein Plan belegt keine tatsächlich geleistete Zahlung, besetzte Schicht oder erledigte Fallzahl. |
| Einigungsvariante | Je Feld ein hypothetischer Kompromiss mit ausdrücklich verbleibender Lücke. Kein Verhandlungsergebnis, kein Mittelwert zweier Programme und keine Eintrittswahrscheinlichkeit. |
| Eigene Annahmen | Die C2-Prüfannahme bleibt vom Programmbefund getrennt. Das optionale Rechenbeispiel steht außerhalb aller 21 Felder. |

Die [P08-Blätter](../../forschung/p08/README.md) liefern für L1 und K1 die Prüflogik. Für SPD und Union gleicht der Prüfer die dort erfassten Fundstellen, Lohnziele und offenen Zeitfenster mit A2 und C2 ab. Die spätere Einigung und spätere Lohnverordnungen dienen in P08 der Gegenprüfung. Sie fließen in keine historische Variante hier ein. Für S2 wird die Trennung anhand des A2-Pfads auf Wohngeld übertragen. Dafür liegt kein eigenes abgeschlossenes P08-Blatt vor.

**Auflösung von Auslegungsfragen.** Das Kommissionsverfahren der Union bleibt ohne Eurobetrag. Der Januarstart im SPD-Beispiel gehört nur zur Prüfannahme. Beim Programm der Linken werden die Angaben zur ersten Lohnstufe und der spätere Zielwert getrennt gehalten. Der Vorrang konkurrierender Fortschreibungen bleibt offen. Die AfD-Passage zu Werkstätten bleibt als Sonderfall neben der Leermeldung für die allgemeine Lohnhöhe sichtbar. Ein ungeklärter Widerspruch zwischen den Registern stoppt den Aufbau. Für die spätere Fachentscheidung müssen A und B getrennt urteilen, D abweichende Auslegungen mit Beleg und Begründung entscheiden und die Leitung den Umfang neu festlegen.

## Welche Vergleiche scheitern

Der Integrationstest durchläuft alle 21 ungeordneten Programmpaare. Gleiche Feldanzahlen reichen nicht aus. Die Prüfung kontrolliert Themen, Stichtag, Pfad, Abdeckung, Regeltyp, Zielgruppe, Zeitraum und Finanzierung. Unbekannte oder nicht belegte Gegenfinanzierung sperrt den Saldo auch dann, wenn die übrigen Angaben übereinstimmen. Eine zusätzliche Gegenprobe isoliert diese Fehler an gleich gesetzten Testmerkmalen. Selbst identische Merkmale ersetzen weder die unabhängige Prüfung noch die fehlende empirische Freigabe aus [E4](../e4/README.md). Es gibt keine Rangfolge oder Wahlempfehlung.

**Lesbare Einzelrechnung.** Ein frei erfundener Job mit 80 bezahlten Stunden zu 17,10 statt 17,85 Euro ergibt 1.368 bzw. 1.428 Euro Monatsbrutto. Der Wechsel vom niedrigeren zum höheren Satz bringt bei unveränderter Zeit 60 Euro mehr. [B1](../b1/kern.py) rechnet in Cent und Minuten. Der Prüfer gleicht beide Beträge und die Differenz mit Handwerten ab. Die Funktion erhält keine Programmkennung. Aussagen über Netto, Beschäftigung oder Finanzierung bleiben offen.

## Offline prüfen

Im Projektstamm ab Python 3.9 mit der Standardbibliothek ausführen.

```sh
python3 -B pilot/f4/pruefen.py --json
python3 -B -m unittest pilot.test_f4
```

`from pilot.f4.pruefen import bericht, pruefe` und `daten = pruefe(bericht())` liefern die geprüfte Fassung für die Ansicht. Pro Programm und Thema steht beispielsweise `daten["felder"]["spd-arbeit"]` für genau einen Eintrag. Der Wert `wirkung` bleibt überall `null`. `eigenbeispiel` ist ein eigener Berichtsteil. Geänderte Seiten, Beträge, zusätzliche Felder oder Freigaben scheitern beim Vergleich mit der Neuberechnung. Aktualisierungen erfordern neue geprüfte Quellenstände.
