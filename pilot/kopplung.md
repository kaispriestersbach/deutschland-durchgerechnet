# Wann stimmen die Teilrechnungen überein?

[Rechnung](kopplung.py) · [Gegenproben](test_kopplung.py) · [Modellhaushalt und Betriebe](g5/README.md) · [Ausland](g6/README.md) · [Zuteilung](g7/README.md) · [Ansicht zum Ausprobieren](vergabe/README.md)

**Prüfstand vom 20.12.2026 zu [#30](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/30).** An zwei Stellen überschneiden sich die Modelle. G5 und G6 verfolgen dieselbe Zahlung. G4 und G6 sehen denselben Energiepreis. An keiner Stelle dürfen zwei Modelle die Belastung zweimal buchen. Beim dritten Vergleich G7 geht es um Zeiten einzelner Kinder. Eine Umrechnung in bezahlte Arbeitszeit wäre eine neue, unbelegte Annahme.

## Ein Transfer, zwei Rechenwege

In beiden Rechnungen beträgt der angenommene Transfer ab 2026 jährlich 1.000 Euro. 60 Prozent davon werden im ersten Schritt für Konsum verwendet, ein Fünftel davon für Importe. [G5](g5/README.md) und [G6](g6/README.md) müssen dafür jeweils 120 Euro ausweisen. G6 hält hier an. G5 berechnet in der Festpreisvariante auch Löhne, die durch die zusätzlichen Käufe im Inland entstehen. Ein Teil der Löhne fließt wieder in Konsum. Bei konstanten äußeren Bedingungen summieren sich die zusätzlichen Konsumimporte so auf 144,23 Euro. Die 120 Euro sind darin enthalten.

| Modellantwort 2030, Reform minus Basis | Konsum | Bruttolohn | Reallohn je Stunde in Preisen 2025 |
|---|---:|---:|---:|
| Ohne Reaktion | 0 € | 0 € | 0 € |
| Feste Preise | +721,15 € | +288,46 € | 0 € |
| Knappe Kapazität | +642,00 € | +100,00 € | −0,59 € |
| Feste Preise, Konsumquote 40 % | +450,45 € | +180,18 € | 0 € |
| Feste Preise, Konsumquote 80 % | +1.030,93 € | +412,37 € | 0 € |

W2 konstant, Beträge pro künstlichem Jahr nominal, außer der letzten Spalte. Die Rechnung mit knapper Kapazität lässt den Preis der im Inland gekauften Güter steigen. Der Stundenlohn bleibt nominal gleich. Der positive jährliche Lohnunterschied und der negative Unterschied der Kaufkraft pro Stunde sind daher vereinbar. Die Varianten sind weder geschätzt noch gewichtet.

**Finanzierung.** Der Staat leiht sich den Betrag im Ausland und finanziert auch Zinsen über Kredit. Ohne Steuerrückfluss stimmen G5 und G6 Jahre für Jahr überein. 2026 fällt kein Zins auf den Anfangsbestand an, 2027 sind es 20 Euro. Im Jahr 2030 sind es bei konstantem Außenpfad 82,43 Euro ohne Rückfluss und 77,68 Euro bei festem Preis und Rückfluss. Der Kredit ist kein weiterer Nachfrageimpuls.

## Was ein Vergleich der Differenzen allein übersieht

Beim zweiten W2-Pfad ändern sich 2030 mehrere äußere Bedingungen gemeinsam. Für beide Arme wird derselbe Jahresstand geprüft. Bei den in G6 angenommenen Reaktionen beider Gruppen entfallen auf den Musterbetrieb dann 360 statt 450 Exportstücke und 6.650 statt 9.500 Euro Investition. Die restlichen Kontingente gehen an andere Betriebe. Die Verschiebung trifft beide Arme, verschwindet also beim Subtrahieren. Deshalb enthält der Bericht auch die Niveaus der Basis. Es gibt keine Identifikation eines einzelnen Schockeffekts.

[G4](g4/README.md) berechnet im eigenen Beispielhaushalt die Energieausgaben einmal. G6 liest sie je Arm und Jahr. Der Prüfer vergleicht 84 Beträge und verlangt, dass kein Betrag nochmals gebucht wurde. Der Musterbetrieb in G6 ist keinem Haushalt zugeordnet.

## Gleiche Summe, andere Verteilung

In der [lokalen Ansicht](vergabe/README.md) bleiben bei Losfolge 37, zehn möglichen Dienstwechseln und Stand Juli 2026 jeweils acht Anträge offen. Die Warteschlange bedient erst diejenigen ohne Tauschbedarf. In den beiden Losverfahren sind je vier Familien jeder Gruppe noch ohne das passende Fenster. Variiert man nur die Zahl der möglichen Dienstwechsel, kann sich auch der Unterschied der beiden Losverfahren ändern.

Jeder Monatsstand von Januar 2026 bis Januar 2027 ist eine eigene Momentaufnahme. Über die Orte werden die Minuten je Woche saldiert, über die Monate wird diese Zahl nicht summiert. Ein späterer Schock darf die Zuteilung nicht rückwirkend beeinflussen. G7 hat keine beobachteten Übergänge bis 2045. Unbelegte Folgewirkungen, eine Gesamtwirkung und BIP bleiben leer.

## Nachrechnen

```sh
python3 -B pilot/kopplung.py
python3 -B pilot/kopplung.py --json
python3 -B -m unittest discover -s pilot -p 'test_kopplung.py'
```

Der Lauf berechnet die drei Prüfberichte neu. Die SHA-256-Werte binden die jeweiligen JSON-Ergebnisse mit sortierten Schlüsseln, UTF-8 und kompakten Trennzeichen. Der Abstand zur Referenz ist jeweils der Wert der Variante abzüglich des Werts der einfachen Rechnung. Bei G5 und bei G6 unter `reform_minus_basis` sind diese Werte bereits Differenzen zwischen beiden Armen. Bei G7 sind es Stände im Ausbau. Unterschiedliche Nenner oder Zeitachsen werden nie addiert. Solange die externe Prüfung aussteht, bleibt die empirische Kopplung gesperrt.
