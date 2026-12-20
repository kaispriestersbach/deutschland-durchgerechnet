# E3 · Wann entlastet Wohngeld das Haushaltsbudget?

[Auftrag #19](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/19) · [Berechnung](wohnung.py) · [Prüfbericht](pruefen.py) · [Gegenproben](../test_e3.py) · E3.1 vom 20.12.2026

**Eine Nachzahlung im April hilft erst im April beim Bezahlen der Rechnungen.** Im Beispiel geht es um 200 € für Februar. Bei sofortigem Eingang bleiben im Februar 760 €, bei späterer Zahlung 560 €. Genauso viel bleibt zunächst ohne Antrag. Erst der Verlauf zeigt den Unterschied.

[Zugangsstand E1](../e1/README.md) · Keine Mikrodaten, keine Gewichte, keine Hochrechnung und keine Rechtsfreigabe. Drei getrennte Rechenproben behandeln die Basisformel, den Zahlungsweg und die Wohnkosten im Kalenderjahr. Ereignisse, Einkommen und Beträge werden zwischen diesen Fällen weder übertragen noch geschätzt. Die amtlichen Statistiken sind ausschließlich öffentliche Vergleichswerte.

## Im Projektstamm wiederholen

Python ab 3.9 mit Standardbibliothek. Die Prüfungen laufen offline.

```sh
python3 -B pilot/e3/pruefen.py
python3 -B pilot/e3/pruefen.py --json
python3 -B -m unittest discover -s pilot -p test_e3.py
```

Der JSON-Bericht hält Monats- und Jahreswerte getrennt. Geldbeträge stehen in ganzen Cent, die ausdrücklich bezeichneten B2-Eingaben und Veröffentlichungswerte in ihren Originaleinheiten. Ein offener Betrag bleibt `null`. Der Prüfer vergleicht den vollständigen Bericht mit einer Neuberechnung. Die Tests enthalten getrennt hergeleitete Sollwerte.

## 1 · Wie weit reicht die gesetzliche Formel?

Für die [B4-Einpersonenhaushalte](../b4/faelle.json) gilt der [B2-Prüfstand](../b2/README.md) vom 22.02.2025. M ist die bereits bestimmte anrechenbare Miete. Y ist das vorgegebene monatliche Gesamteinkommen nach der Wohngeldregel. Weder die tatsächlichen Wohnkosten noch das verfügbare Einkommen des Haushalts lassen sich daraus ableiten.

| Fall | Wohnkosten | M | Y | Basisbetrag | Antrag | Anspruch und Zahlung |
|---|---:|---:|---:|---:|---|---|
| H17 | 650 € | 500 € | 604 € | 363 € | ja | offen |
| H18 | 700 € | 500 € | 734 € | 314 € | nein | offen |

[§ 19 WoGG](https://www.gesetze-im-internet.de/wogg/__19.html) mit [Anlage 2](https://www.gesetze-im-internet.de/wogg/anlage_2.html) und [Anlage 3](https://www.gesetze-im-internet.de/wogg/anlage_3.html) bildet die Grundlage der beiden Grenzproben. Der Prüfer kontrolliert die [archivierten B2-Ergebnisse](../b2/freigabeliste.json) gegen die Dezimalrechnung. Vor der Rundung auf ganze Euro ergeben sich 363,49902328 € und 313,50018348 €. Die getrennte Bürgergeldprobe derselben Fälle betrifft einen Erwerbsfreibetrag. Sie belegt keine Leistungszahlung und keinen Leistungsausschluss.

**Grenzen der Rechtsprüfung.** Die verlinkten Normen dienen der heutigen Prüfung der Regellogik. Für eine historische Rechtsauskunft wäre die am jeweiligen Stichtag gültige Fassung gesondert nachzuweisen. Das Modell nimmt bereits geklärte Tatbestände an.

- [§§ 7](https://www.gesetze-im-internet.de/wogg/__7.html) und [8 WoGG](https://www.gesetze-im-internet.de/wogg/__8.html) regeln die Ausschlüsse bei bestimmten Leistungen einschließlich der berücksichtigten Unterkunftskosten sowie deren zeitlichen Verlauf. Im Test eines alleinlebenden Menschen mit ausdrücklich bestätigtem Ausschluss ist das Potenzial null. Darlehen, laufende Verfahren, mögliche Ausnahmen und Mischhaushalte verlangen eine eigene Prüfung. In diesen Fällen bleibt der Wert offen.
- [§ 20 Abs. 2 WoGG](https://www.gesetze-im-internet.de/wogg/__20.html) betrifft unter anderem Fälle, in denen alle Haushaltsmitglieder dem Grunde nach Ausbildungsförderung erhalten könnten. Ausschließlich als Darlehen gewährte Förderung und bestehende Bewilligungszeiträume erfordern gesonderte Prüfung. Das Beispiel setzt den Ausschluss ausdrücklich voraus.
- Nach [§ 21 WoGG](https://www.gesetze-im-internet.de/wogg/__21.html) führt ein errechneter Monatsbetrag unter 10 € zu keinem Anspruch. Die Tests vergleichen 9 und 10 €. Weitere Ausschlüsse wie eine missbräuchliche Inanspruchnahme wegen erheblichen Vermögens müssen eigenständig belegt werden.

## 2 · Ein Leistungsmonat, mehrere Zahlungswege

Der gesonderte Kunstfall hat bei erfüllten Voraussetzungen ein vorgegebenes Potenzial von 200 € für Februar 2025. Beobachtungsende ist der 30. April. Monatlich stehen 1.300 € vor dieser einen Beihilfe zur Verfügung. 700 € Wohnkosten und 40 € Fahrtkosten ergeben 560 € Rest. Weitere Leistungsmonate, neue Ansprüche und Zinsen bleiben außen vor.

| Ereignis | Februar | März | April | Einordnung |
|---|---:|---:|---:|---|
| Zahlung am 12.02. | 760 € | 560 € | 560 € | Für Februar eingegangen |
| Zahlung am 04.04. | 560 € | 560 € | 760 € | Für Februar eingegangen, zwei Kalendermonate später |
| Kein Antrag | 560 € | 560 € | 560 € | Nichtinanspruchnahme nur unter der Annahme erfüllter Voraussetzungen |
| Entscheidung ausstehend | 560 € | 560 € | 560 € | Antrag bleibt offen |
| Bewilligt, noch keine Zahlung | 560 € | 560 € | 560 € | Festgesetzt sind 200 € |
| Ausschluss und Ablehnung | 560 € | 560 € | 560 € | Festgesetzt sind 0 € |
| Zahlungsbelege fehlen | offen | offen | offen | Konto und mögliche Direktzahlung prüfen |

[§ 22 WoGG](https://www.gesetze-im-internet.de/wogg/__22.html) setzt einen Antrag voraus. Der reguläre Beginn nach [§ 25 Abs. 2](https://www.gesetze-im-internet.de/wogg/__25.html) ist der Erste des Antragsmonats, bei später erfüllten Voraussetzungen der entsprechende spätere Monat. Unsere Probe behandelt nur den einfachen Erstantrag im Leistungsmonat. Ausnahmen etwa nach Ablehnung anderer Leistungen werden nicht automatisch berechnet. [§ 26 WoGG](https://www.gesetze-im-internet.de/wogg/__26.html) sieht monatliche Vorauszahlung vor. Die verspätete Zahlung ist ein frei gesetztes Ereignis. Sie illustriert keine gesetzliche Bearbeitungsfrist.

Die Funktion `bezug` verbindet eine vollständige Zahlung mit ihrem Leistungsmonat und bucht sie nur am Eingangstag. Weitere Empfänger, Teilzahlungen, Verrechnungen, Vorschüsse und Rückforderungen brauchen eigene Buchungsregeln. In den Beispielen gilt der Zahlungseingang beim Haushalt als vollständig dokumentiert, außer wenn Belege ausdrücklich fehlen. Eine fehlende Zahlung bis April belegt keinen dauerhaften Nichtbezug. [P07 R7](../../forschung/p07/messblaetter.json) verlangt für eine Bezugsquote Haushalte mit belegtem Anspruch. Dafür fehlen die Daten. Weder Motive noch Wahrscheinlichkeiten werden angesetzt.

## 3 · Wer liegt über 40 Prozent?

[Q15 · Eurostat](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Glossary%3AHousing_cost_overburden_rate) bezieht sich auf Personen in Haushalten mit einer Wohnkostenlast von **mehr als 40 %**. Beide Größen werden um Wohnbeihilfen bereinigt. Für das getrennte Kalenderjahr 2025 prüft `wohnjahr` ohne Rundung, ob

```text
5 × (Wohnkosten vor Beihilfe − Wohnbeihilfe)
  > 2 × (verfügbares Einkommen einschließlich Beihilfe − Wohnbeihilfe)
```

Das Restbudget ist verfügbares Einkommen einschließlich Beihilfe abzüglich ungekürzter Wohn-, Betreuungs- und Fahrtkosten. Keine zweite Gutschrift der Beihilfe. Die Kosten umfassen im Beispiel alle vorgegebenen Wohnkosten des Jahres. Die konkrete Zuordnung zu Erhebungsfeldern bleibt offen.

| Fall | Einkommen inkl. Beihilfe | Wohnen | Beihilfe | Belastung | Rest nach zusätzlich 600 € Fahrtkosten |
|---|---:|---:|---:|---|---:|
| Grenze | 13.200 € | 6.000 € | 1.200 € | 4.800 / 12.000 = 40 %, keine Überlastung | 6.600 € |
| Ein Cent mehr | 13.200 € | 6.000,01 € | 1.200 € | über 40 % | 6.599,99 € |
| Höhere Miete, Hilfe fest | 13.200 € | 7.200 € | 1.200 € | 50 % | 5.400 € |
| Keine Hilfe | 12.000 € | 6.000 € | 0 € | 50 % | 5.400 € |

Bei einem Nenner von null oder darunter bleibt das Merkmal gemäß [P07 R2](../../forschung/p07/messblaetter.json) ungeklärt. Das ist unsere Prüfsperre. Ein negativer Geldrest kann trotzdem ausgewiesen werden. Ist die Beihilfe im bekannten Einkommen enthalten, ihre Höhe aber unbekannt, bleibt der Rest berechenbar und die Belastung offen. Fehlen nur Fahrtkosten, verhält es sich umgekehrt. Ein Einzelfall liefert keine Bevölkerungsquote.

## Amtliche Referenz ohne Kalibrierung

[Q16 · Destatis, Mitteilung 373 vom 30.09.2024](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/09/PD24_373_22311.html) nennt für Deutschland am 31.12.2023 **1.173.550 Wohngeldhaushalte**. Rund 98 % waren reine Wohngeldhaushalte. Deren monatlicher Anspruch betrug im Mittel 297 €, bei Teilhaushalten 247 €. Die Ländertabelle nennt für das **gesamte Jahr** 4.317,1 Millionen Euro gezahltes Wohngeld nach Angaben des BMWSB. Weder die exakte Zahl reiner Haushalte noch die jährlichen Ausgaben werden aus dem gerundeten Anteil oder einem Monatsbetrag hochgerechnet. Die bereits bekannten Vergleichswerte sind kein unabhängiger Rücktest für F2.
