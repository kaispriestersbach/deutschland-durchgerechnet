# Was passiert mit Geld und Zeit im selben Haushalt?

[Messplan P07](../../../../../forschung/p07/README.md) · [Literatur und Prüfregeln](Evidenz.md) · [Evidenzregister](evidenz.json) · [Rechnung](soziales.py) · [Tests](../../../../test_soziales2015.py)

**Synthetische Entwicklungsrechnung für 2015/16.** Die folgenden Zahlen beschreiben bewusst gewählte Situationen. Anteile, Betriebsreaktionen und Ausgaben für Wege und Betreuung sind unkalibriert. Die Ergebnisse erlauben keine Hochrechnung auf Deutschland.

## Warum das Vorzeichen kippt

Im Januar 2016 sinkt bei den künstlichen Alleinerziehenden das Budget nach Warmmiete im Mittel um **5,65 €**. Dabei nehmen wir an, dass Betriebe bei bindender Lohnuntergrenze das Stundenangebot um 10 % reduzieren und das monatliche Austrittsrisiko bei einer Lohnlücke im bisherigen Hauptjob um 0,7 Prozentpunkte erhöhen. Mit reiner Anhebung des Stundenlohns stiege das Budget im selben Versuch um **2,65 €**.

Unter beiden Betriebsreaktionen sinken die bezahlte Zeit um 326 Minuten und die Wegezeit um 42 Minuten im Monat. Von diesen 368 Minuten gehen rechnerisch 276 in zusätzliche eigene Betreuung. **92 Minuten bleiben ohne Zuordnung.** Die folgenden Werte zeigen, was sich bei denselben Erwerbsverläufen durch drei verschiedene Kostenannahmen ergibt.

| Annahme für Wege und Betreuung | Durchschnittliche Budgetänderung | Rechnung |
|---|---:|---|
| Keine eigenen Kosten | −5,65 € | Ausgangswert nach Steuern, Beiträgen, modellierten Zahlungen und Warmmiete |
| 4 € je Wegpaar, 240 € monatlicher Betreuungsplatz | −2,85 € | Rund 2,80 € weniger Fahrtkosten, gleiche Pauschale |
| 4 € je Wegpaar, 3 € je externe Betreuungsstunde | +10,96 € | Zusätzlich rund 13,81 € weniger Betreuungskosten |

Die zweite Rechnung unterstellt eine feste Buchung auch bei vorübergehendem Ausstieg, die dritte eine sofort anpassbare Betreuung. Zeit und Kosten folgen dem [Haushaltsversuch](Haushalte.md). Die Rechtsrechnung stammt aus dem [Modell historischer Standardfälle](Recht.md). Die Zusatzkosten werden nur im Budget abgezogen. Es gibt keine Rückwirkung auf Arbeitsentscheidungen, Steuern, Freibeträge oder Leistungsansprüche. Das ist eine Sensitivitätsrechnung.

## Die gemeinsame Verteilung

Jeder Vergleich hat dieselben 36.864 Profil-Lauf-Paare. Die Tabelle gilt für die alleinerziehende Person mit beiden Betriebsreaktionen und ohne eigene Wege- und Betreuungskosten. Die Zeilen beziehen sich auf das Haushaltsbudget, die Spalten auf die rechnerische Restzeit der ersten erwachsenen Person.

| Budget | Weniger Restzeit | Gleiche Restzeit | Mehr Restzeit | Gesamt |
|---|---:|---:|---:|---:|
| Weniger | 0 | 2 | 13.767 | 13.769 |
| Gleich | 0 | 21.070 | 169 | 21.239 |
| Mehr | 286 | 148 | 1.422 | 1.856 |

Im Median ändern sich weder das Budget noch die Restzeit. Bei 13.767 Paaren fallen weniger Geld und mehr Restzeit zusammen. Davon bleibt in 13.181 Paaren in beiden Welten eine Beschäftigung bestehen. **Bei 586 Paaren fehlt der Job im Reformpfad vollständig.** Wer jede zusätzlich verbleibende Minute als Wohlfahrtsgewinn wertet, würde diese Fälle übersehen.

In der Datei teilt `basis_nach_jobstatus` dieselben Zellen zusätzlich nach vorhandenem Jobbestand im Zielmonat auf. Die erste Angabe bezeichnet die Gegenwelt, die zweite den Reformpfad. `job_leer` bedeutet mindestens einen Job in der Gegenwelt und keinen im Reformpfad. Das ist eine nachträgliche Beschreibung. Für Gruppenvergleiche zählt ausschließlich der Ausgangsstatus.

Jede Person hat ein eigenes Zeitkonto. Die zweite erwachsene Person hat im Modell feste Arbeits-, Wege- und Betreuungszeiten, sodass ihre Differenzen null sind. Die Zeitwerte in `ziel` betreffen die erste Person, `extern_min` die extern angesetzte Betreuung des Kindes. Für den Januar mit 31 Tagen sind pro Tag acht Stunden Schlaf und drei Stunden sonstige Tätigkeiten reserviert. Vom verbleibenden Monatskontingent gehen bezahlte Arbeit, Wege und eigene Betreuung ab. Ohne Aufzeichnungen über tatsächliche Zeitverwendung, überlappende Tätigkeiten und Erwerbswünsche sind Freizeit, unfreiwillige Unterbeschäftigung, Betreuungslücken und Wohlbefinden offen. Die P07-Messungen Z1–Z6 brauchen vollständige Tagebücher.

## Was über 13 Monate sichtbar wird

Wir verfolgen jede Erwerbsperson von Januar 2015 bis einschließlich Januar 2016 und zählen zwölf Übergänge zwischen Nachbarmonaten. Ist die Person bereits im Januar 2015 ohne Job, zählt der Monat zur Lücke. Ein vorausgegangener Abgang wird daraus nicht konstruiert. Am Ende des Fensters laufende Pausen werden nur bis zum Zielmonat gemessen. Wechsel zwischen Jobs mit fortbestehender Beschäftigung sind keine Abgänge aus Beschäftigung.

| Kennzahl für die alleinerziehende Konstellation | Ohne zusätzliche Untergrenze | Mit beiden Betriebsreaktionen |
|---|---:|---:|
| Monate ohne Job im Mittel | 0,77 | 0,94 |
| Längste zusammenhängende Pause in Monaten im Mittel | 0,76 | 0,92 |
| Größter Bruttorückgang zum Vormonat im Mittel | 213,71 € | 232,88 € |
| Größter Budgetrückgang zum Vormonat im Mittel | 62,10 € | 68,04 € |

Der größte Rückgang ist pro Verlauf das Maximum der zwölf Werte aus Vormonat minus Folgemonat, mindestens null. Wir mitteln erst anschließend. Die nominalen Budgets enthalten auch Rechtsänderungen und den modellierten Kindergeldzufluss. Jeder Monat verwendet die aktuelle Lohnkonstellation wie bei einem Neuantrag. Bewilligungszeiträume, verzögerte Zahlungen und Arbeitslosengeld I fehlen. Die Rechnungen sind daher keine beobachteten Risikoverläufe.

Für die Monate unter Modellbedarf vergleichen wir verfügbare Mittel inklusive Kindergeld vor Wohnkosten mit dem Bedarf inklusive Warmmiete. Der vollständige Bezug deckt den Bedarf hier konstruktionsbedingt. Im Gegenfall ohne ALG II, Wohngeld und Kinderzuschlag behalten wir das Kindergeld bei. Beide Extreme sind Annahmen. Eine Bedarfslücke ist weder eine gemessene Entbehrung noch die Armutsgefährdung nach S6. Für S2 fehlt insbesondere ein belegter Zahlungseingang, auch der Ausgangsmonat 2013 wird nicht rechtlich rekonstruiert.

## Reproduktion und Leseschlüssel

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen. Für einen Funktionstest mit zwei Regionen und zwei Läufen `--kurz` anhängen und einen eigenen Ausgabeordner verwenden.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.soziales --ausgabe output/forschung/abc/c
python3 -B -m unittest pilot.test_soziales2015
```

- Die Datei `ergebnis.json` enthält unter `haushalte` vier alternative Haushaltstypen, je Typ die Pfade `anhebung` und `beides`. Die kontrafaktische Referenz ist jeweils derselbe Verlauf ohne zusätzliche Untergrenze. Mehrfach verwendete Profile dürfen weder über Haushaltstypen noch über Pfade summiert werden.
- Im [Gruppenversuch](Gruppen.md) sind die 1.152 Ausgangsprofile in 24 künstlichen Regionen mit Startwert 2015 festgelegt. Die sechs Zellen in `ausgangsgruppen` stehen für kurze Zeit, Teil- und Vollzeit mit einem oder zwei Jobs im Oktober 2013. Abgänge verbleiben im Nenner. Bei einem fehlenden Monat oder einer offenen Abrechnung bricht das Programm ab.
- `verlauf` bezieht sich auf alle 13 Monate, `ziel` auf Januar 2016. Beide rechnen mit Ausgangsmiete und vollständigem Bezug, soweit keine Variante ausgewiesen ist. `varianten` vergleicht im Zielmonat zusätzlich keinen Bezug der drei Leistungen, 200 € geringere Kalt- und Warmmiete oder die beiden Kostenvarianten. Im Kostenvergleich entspricht die Verteilung der Zeitwerte in allen Varianten derselben Rechnung.
- `ohne` und `mit` sind Mittelwerte, `delta` der Mittelwert der Paardifferenzen. Geldbeträge stehen in Cent, Zeit in Minuten. Die neun Dezile der Differenzen verwenden jeweils den aufgerundeten Rang, der fünfte Wert ist der untere Median. `anzahl` zählt alle drei Richtungen. Der Monte-Carlo-Standardfehler `mcse` entspricht der Stichprobenstandardabweichung der 32 gepaarten Laufmittel geteilt durch die Wurzel aus 32. Er erfasst nur die Zufallsstreuung des Versuchs.
- Die Tests prüfen gegen Handrechnungen, Kontenerhaltung, vollständige Gruppen und den bestehenden Rechtslauf. Die Übereinstimmung mit demselben Rechtsmodul ist eine Konsistenzprüfung. Externe Validierung, repräsentative Gewichte, unabhängige Freigabe und Befragungsdaten bleiben offen.
