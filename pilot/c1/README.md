# C1 · Wer trägt den Zuschuss zur Kinderbetreuung?

[Auftrag #9](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/9) · [Rechnung](rechnung.py) · [Abgleich](pruefen.py) · [Tests](../test_c1.py)

**Künstliches Rechenbeispiel vom 20.12.2026.** Ein Haushalt erhält ab Juli monatlich 33,33 € zurück. Ein externes Fondsmitglied trägt 10 €. So bleiben monatlich 23,33 € zu finanzieren. Eine weitere Abgabe und ein gekürzter Bücherkauf schließen dieselbe Lücke auf unterschiedliche Weise. Die Beträge sind Modellannahmen ohne Parteizuschreibung. Die [Pilotentscheidung](../../forschung/p12/README.md) steht aus.

## Welche Daten die Rechnung trägt

Alle 24 [B4-Haushalte](../b4/README.md) gehen einzeln durch den Abgleich. Der Export enthält Brutto, Wohn-, Betreuungs- und Fahrtkosten, deren Summe sowie die verfügbaren Einzelregeln. Unbekannte Beträge bleiben leer. H21 hat einen belegten Nullverdienst, H22 einen unbekannten Erwerbsstatus. Bei H20 fehlt ein Jobbetrag. Ein Gewinn bei H23 ist kein Arbeitsentgelt.

**58 Abfragen in neun Regelarten.** Aus [B2](../b2/README.md) übernimmt C1 nur den exakten technischen Prüfpunkt aus Rechtsdatum, Wissensgrenze, Regel und Eingabe, nachdem B4 die Merkmale geprüft hat. Für Geldwerte gilt der bestätigte Vergleichswert einschließlich einer gegebenenfalls nötigen Cent-Rundung. Die B2-Abweichung führt ihre eigene Einheit mit. Die gesperrte RV-Gruppe im Übergangsbereich sperrt alle fünf entsprechenden Zuordnungen H08–H12. 53 übrige Zuordnungen liefern Einzelwerte. Das ist keine fachliche Freigabe.

- H01 und H02 betreffen Januar 2027. Die Testpunkte aus Februar 2025 gelten dort nicht. H24 bleibt beim Wissensstand Juli 2024 mit 538 € Minijobgrenze und 500 € Kindergeld für zwei vorgegebene Ansprüche.
- H17 und H18 liefern 363 bzw. 314 € aus der Wohngeldbasisformel. Im ersten Fall ist ein Antrag vorgegeben, im zweiten fehlt ein Antrag. Beide Zahlungen bleiben offen. Auch der Erwerbsfreibetrag ist keine Auszahlung.
- Ein zu versteuerndes Jahreseinkommen liegt für keinen Haushalt vor. Monatsbrutto wird daher weder in den Einkommensteuertarif eingesetzt noch als Jahresbasis hochgerechnet. **Netto und Budget nach Kosten bleiben für alle 24 Fälle auf `null`.** Für S2 fehlen weitere geprüfte Abzüge, Leistungsbezug und Haushaltsdaten.

## Ein separates Zahlungsbeispiel für H03, H04 und H05

Diese drei Profile haben einen vollen Monat mit 3.200 € Brutto, vollständigen Kosten und bestätigten Einzelwerten für RV, AV, KV, PV und Kindergeld. Die drei Beispiele laufen getrennt. Es gibt keine Addition über Haushalte und keine Hochrechnung.

Für das Modelljahr 2026 frieren wir die **Prüfbeträge vom 22.02.2025** ein. Wir unterstellen in der Basis zwölf identische Zahlungsmonate und konstante Preise von 2025, Index 100. Spätere Änderungen fließen nicht ein. Damit testen wir einen Kalender und die Buchungen, ohne einen Rechtsstand für 2026 zu behaupten.

Der Betrieb überweist im Beispiel **frei gewählte 2.100 €** an den Haushalt. Getrennt führt er die vier bestätigten Arbeitnehmeranteile an die Sozialversicherung ab. Bei H04 sind dies 297,60 + 41,60 + 273,60 + 57,60 = 670,40 €. Wie sich die verbleibenden 429,60 € zwischen Brutto und den beiden Zahlungen zusammensetzen, ist unbekannt. Wir verbuchen sie weder als Steuer noch als weitere Einnahme. Arbeitgeberanteile fehlen. Das Brutto selbst ist eine Vergleichsgröße und kein zweiter Kontoeingang. Der Modellrest des Haushalts beschreibt nur die aufgeführten Zahlungen.

| H04, Euro | Juni und Basis je Monat | Juli bei offener Deckung | Basis ganzes Jahr | Offene Deckung ganzes Jahr |
|---|---:|---:|---:|---:|
| Kontoeingang vom Betrieb | 2.100,00 | 2.100,00 | 25.200,00 | 25.200,00 |
| Kindergeld, Bezug angenommen | 255,00 | 255,00 | 3.060,00 | 3.060,00 |
| Wohnen, Betreuung, Fahrt | −1.090,00 | −1.090,00 | −13.080,00 | −13.080,00 |
| Zuschuss der Kommune | 0,00 | 33,33 | 0,00 | 199,98 |
| **Modellrest Haushalt** | **1.265,00** | **1.298,33** | **15.180,00** | **15.379,98** |
| **Öffentlicher Saldo im Ausschnitt** | **365,40** | **342,07** | **4.384,80** | **4.244,82** |

Die drei Kosten sind 850 €, 180 € und 60 €. Ab Juli 2026 erstattet die Kommune ein Drittel der Betreuungskosten bis zu einer förderfähigen Kostenbasis von 100 € monatlich. Wir nehmen Antrag, Bewilligung und Zahlung im selben Monat an. Die Kosten selbst bleiben unverändert. Monatlich auf den nächsten Cent gerundet werden sechsmal 33,33 € gezahlt. Einmal nach sechs Monaten gerundet wären es 200 €, also zwei Cent mehr. H05 hat 210 € Betreuungskosten und erreicht dieselbe Obergrenze. Bei H03 gibt es keine Betreuungsausgabe. Alle Varianten reproduzieren die Basis.

## Wer die Lücke trägt

Der Bund erstattet der Kommune den gesamten Zuschuss. Eine Zahlung zwischen öffentlichen Konten erscheint in den Einzelkonten und wird bei Einnahmen und Ausgaben des Gesamtstaats entfernt. Die kommunale Zahlung an den Haushalt bleibt erhalten. Der Saldo umfasst Bund, Kommune und Sozialversicherung in diesem Ausschnitt. Bei H04 betragen die externen Einnahmen im Juli 670,40 € Beiträge plus 10 € vom Fondsmitglied, die Ausgaben 255 € Kindergeld plus 33,33 € Zuschuss plus 50 € Bücher. Die fehlende Deckung ist die **Verschlechterung gegenüber der Basis**, unabhängig vom Vorzeichen des absoluten Saldos.

| Änderung zum Basisjahr je H04 oder H05, Euro | Haushalt | Fondsmitglied | Buchhandel | Staat | Ungedeckt |
|---|---:|---:|---:|---:|---:|
| Nur vereinbarter Beitrag | +199,98 | −60,00 | 0,00 | −139,98 | 139,98 |
| Zusätzlich Restbetrag als Abgabe | +199,98 | −199,98 | 0,00 | 0,00 | 0,00 |
| Statt Zusatzabgabe weniger Bücher | +199,98 | −60,00 | −139,98 | 0,00 | 0,00 |

Das fiktive externe Fondsmitglied zahlt je aktivem Fördermonat höchstens 10 € und höchstens den Zuschuss. Im Abgabenfall zahlt es auch den verbleibenden Betrag. Im Kürzungsfall sinkt der monatliche Auftrag für eine Bundesbibliothek von 50 auf 26,67 €. Über die entfallende Versorgung wissen wir nur, wie viel weniger eingekauft wird. Die Spalte »Ungedeckt« ist eine Diagnose und kein zusätzlicher Zahlungsstrom. Der pauschale Pro-Kopf-Ausgleich der [historischen Demo](../../demo.html) bleibt ein eigenständiges Gedankenexperiment.

## Übergaben und Prüfgrenzen

Der [Vertrag P09](../../forschung/p09/README.md) liefert Informationsschluss, Preisbasis, gemeinsamen Außenpfad und Zuständigkeiten. Der Export bezeichnet jede P09-Schnittstelle als aktiv oder ausgeschaltet. Plätze, Vergabe, Arbeitszeit, Marktreaktionen und Förderungen aus dem anderen P09-Beispiel werden nicht ein zweites Mal importiert. C1 ersetzt dessen Szenario durch die drei Einzelprofile. B4 verantwortet die Eingaben, B2 die Testpunkte und C1 die eigenen Zahlungsannahmen. Die Tabelle `vertrag.zahlungen` nennt je Vorgang in Reihenfolge Lieferant, zahlendes und empfangendes Konto.

Jede Buchung gehört zu Fassung, Profil, Variante, Monat, Zahlungsart und Konto. Die zwölf Einträge in `monate` und `delta_monate` folgen der gleichnamigen Kalenderliste auf oberster Ebene. Beträge in den Konten sind ganze Cent. Jeder Monat beginnt mit einem leeren Journal. Der Abgleich prüft die beiden Seiten einschließlich der Zahlungsquelle. Er verwirft auch eine vollständige doppelte Zahlung mit ausgeglichener Summe. Rückwirkungen sind abgeschaltet. Der vollständige Wiederholungslauf muss dasselbe Ergebnis liefern. Änderungen an Preisen, externen Impulsen oder nachträglich zugeschlagenen Zahlungen sperren den Vergleich.

Im Projektstamm, ab Python 3.9 und ohne Netz oder GETTSIM-Installation ausführen. Für die erneute Modellberechnung gilt der [B2-Live-Abgleich](../b2/README.md#wiederholen).

```sh
python3 -B pilot/c1/pruefen.py
python3 -B pilot/c1/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_c1*.py'
```

```python
from pilot.c1.pruefen import bericht, pruefe
from pilot.c1.rechnung import buchen

daten = pruefe(bericht())
juli = daten["paare"]["H04"]["offen"]["monate"][6]
print(buchen(juli["zahlungen_cent"]))
```
