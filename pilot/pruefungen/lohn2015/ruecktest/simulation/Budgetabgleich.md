# Wie viel bleibt nach Steuern, Transfers und Warmmiete?

[Modell](Recht.md) · [Komponentenvergleich](Euromod.md) · [Programm](budgetabgleich.py) · [Offline-Tests](../../../../test_budgetabgleich2015.py)

**In 39 von 4.224 künstlichen Lohnschritten zeigen Projekt und EUROMOD entgegengesetzte Budgetänderungen.** In zehn dieser Fälle beläuft sich die Veränderung auf beiden Seiten auf mehr als einen Euro. Die Unterschiede betreffen Aussagen über Gewinner und Verlierer. Eine empirische Freigabe lässt sich aus dieser Modellgegenrechnung nicht ableiten.

## Ein Beispiel zum Nachrechnen

Alleinerziehende Person mit vierjährigem Kind, 250 € Bruttokaltmiete und 340 € Warmmiete. Für das Projekt gilt Juli 2016, für EUROMOD das System DE_2016. Der Monatslohn steigt von 1.760 auf 1.770 €. Die beiden Zeilen haben in der Ausgabedatei die IDs 12741 und 12742.

| Rechnung | Kinderzuschlag vorher | danach | Budget vorher | danach | Änderung |
|---|---:|---:|---:|---:|---:|
| Projekt | 85,00 € | 0 € | 1.230,27 € | 1.151,14 € | −79,13 € |
| EUROMOD mit Westgrenze | 0 € | 0 € | 1.140,99 € | 1.146,46 € | +5,47 € |
| EUROMOD mit zusätzlicher Änderung beim Mehrbedarf | 82,63 € | 0 € | 1.223,61 € | 1.146,46 € | −77,15 € |

Bei 1.760 € brutto bleiben im Projekt nach 359,48 € Beiträgen, 105,25 € Steuern und 330 € Erwerbstätigenfreibetrag 965,27 € anrechenbar. Die modellierte KiZ-Höchstgrenze liegt bei 970,02 € aus 404 € Regelbedarf, 145,44 € Mehrbedarf, 260,58 € Wohnanteil und 160 € Zuschlag. Bei 1.770 € steigt das anrechenbare Einkommen auf 971,14 €. Der Kinderzuschlag entfällt. Es handelt sich um zwei Neuberechnungen mit gleichbleibendem Monatslohn je Fall. Der Zeitpunkt einer tatsächlichen Bescheidänderung ist offen.

## Design und Ergebnisse

Zwei Versuche verwenden die vier [Haushaltstypen](Haushalte.md), in beiden Fällen ohne Bevölkerungsgewichte. Jeder Haushalt wird in beiden Programmen separat abgerechnet. Zielgröße ist das verfügbare Einkommen abzüglich der **tatsächlich gesetzten** Warmmiete. Alle Differenzen sind Projekt minus EUROMOD.

**1. Bestehende Serie.** Die 10.000 [Prüffälle](Pruefstand.md) umfassen unterschiedliche Mietenstufen und Monate einschließlich Kindergeldnachzahlung und Dezemberkorrektur. EUROMOD rechnet mit einem System pro Jahr. 1.960 Fälle mit mehreren Jobs der ersten Person sind ausschließlich diagnostisch enthalten, weil die Übergabe an EUROMOD nur deren Lohnsumme enthält. In den übrigen 8.040 Fällen beträgt der mittlere absolute Budgetabstand 129,43 €. Werden im Projekt nur die anerkannten Wohnkosten auf die externen Zwischenwerte gesetzt, sinkt er auf 40,82 €. Die tatsächliche Warmmiete bleibt dabei als Ausgabe unverändert. Im Extremfall 377 werden statt 1.110,17 € nur 397 € anerkannt. Die Differenz von 713,17 € verschwindet in dieser Variante vollständig. Sie sagt nichts darüber aus, welcher Betrag am Wohnort angemessen wäre.

**2. Abgestimmtes Raster.** Für September 2015 und Juli 2016 setzen wir je Typ zwei Bruttokaltmieten an, 250 € und den Höchstbetrag der Mietenstufe III. Für ein bis drei Personen kommen im Jahr 2015 jeweils 67, 85 oder 95 € Heizkosten hinzu, im Jahr 2016 jeweils 70, 90 oder 100 €. Der Adapter prüft die Übereinstimmung der anerkannten Wohnkosten in beiden Programmen. Der einzige Erstlohn steigt in 10-€-Schritten von 860 bis 3.500 €. In den Paarfällen kommt der jeweils feste zweite Lohn hinzu. Die 16 Reihen zu je 265 Punkten ergeben 4.240 Fälle und 4.224 paarweise Änderungen. Die künstlichen Lohnstufen dienen der Grenzprüfung, auch wenn sie bei den eingetragenen Modellstunden unter einer Lohnuntergrenze lägen.

| Haushaltstyp | Fälle | Mittlerer absoluter Abstand | Größter Abstand | Abweichende Leistungskombination |
|---|---:|---:|---:|---:|
| Alleinlebend | 1.060 | 1,87 € | 5,78 € | 3 |
| Alleinerziehend | 1.060 | 12,59 € | 99,38 € | 87 |
| Paar, zweiter Lohn 1.000 € | 1.060 | 27,05 € | 75,92 € | 10 |
| Paar, zweiter Lohn 2.600 € | 1.060 | 7,19 € | 62,23 € | 0 |
| Gesamt | 4.240 | 12,18 € | 99,38 € | 100 |

In 331 Fällen sind die Budgetbeträge centgleich, in 1.339 liegen sie mehr als 10 € auseinander. Der mittlere vorzeichenbehaftete Abstand beträgt −6,56 €. Für die Lohnschritte beträgt der mittlere absolute Abstand der Änderungen 0,56 €, maximal 85,26 €. Eine Änderung von null zählt bei der Richtungsprüfung als weder positiv noch negativ. Die Klassen bei 1 € und 10 € beschreiben die Abstände. Es gibt keine nachträglich gesetzte Bestehensgrenze. Die Fälle sind abhängig und rein konstruiert.

## Wo die Rechnungen auseinanderlaufen

- **Abgaben.** Im Raster stimmen die Kindergeldbeträge durchgängig überein. Die Sozialbeiträge unterscheiden sich höchstens um einen Cent. Beim Steuerposten liegt der mittlere absolute Abstand bei 11,07 €. Das Projekt verwendet monatliche Lohnsteuer und Solidaritätszuschlag. Die JRC-Rechnung verwendet den Steuerposten des Jahressystems einschließlich der dortigen Behandlung von Paaren. Damit fehlt eine deckungsgleiche externe Prüfung der monatlichen Liquidität. Einzelne Beträge können sich über Transfers ausgleichen.
- **Leistungskombination.** Wir vergleichen nach Cent-Rundung, ob ALG II einschließlich Sozialgeld, Wohngeld und Kinderzuschlag positiv sind. Von den 100 Abweichungen entfallen 49 auf Kinderzuschlag allein im Projekt gegenüber SGB II extern, 27 auf Wohngeld mit Kinderzuschlag gegenüber SGB II. Die gesamte Kreuztabelle steht in `raster.pfade`, zuerst das Projekt. Bei 3.331 Fällen weisen beide Programme keine der drei Leistungen aus. Übereinstimmungen bei null sind daher häufig.
- **Kontrollrechnung für Alleinerziehende.** Das archivierte Modell J2.0+ setzt im Abschnitt `bchot_de` der beiden deutschen Systeme für ein Kind in der KiZ-Obergrenze den Satz `$bunnc_lone_rate1` von 12 % und einen Wohnanteil von 75,53 % ein. Das Projekt verwendet für ein vierjähriges Kind 36 % sowie 76,75 bzw. 76,64 %. Die zusätzliche Rechnung ändert ausschließlich den externen Satz in Gruppe 17 von 12 auf 36 %. Die externe Obergrenze `temp_77_s` steigt dabei für jeden Alleinerziehenden 2015 um 95,76 € und 2016 um 96,96 €. Im Beispiel steigt sie von 869,28 auf 966,24 €. Unter den 1.060 Alleinerziehenden im Raster sinkt der mittlere absolute Budgetabstand von 12,59 auf 6,96 €, die Zahl unterschiedlicher Leistungskombinationen von 87 auf 18. Die Kontrollrechnung folgt einer Auffälligkeit im ersten Lauf und ist explorativ.
- **Nebenwirkung der Kontrollrechnung.** Der Parameter wird auch außerhalb der KiZ-Formel verwendet. Unter allen 14.240 Fällen ändert sich das Budget zusätzlich bei 994 Paarfällen mit 1.000 € Zweitverdienst, einmal um 21 und sonst um 24 Cent. Die Gegenrechnung bleibt getrennt. Das ursprüngliche Modell und die Ergebnisse des Hauptvergleichs bleiben unverändert.

Der [historische § 21 Abs. 3 SGB II](https://www.buzer.de/gesetz/2602/Aenderungen_SGB_II_vom_01.08.2016.htm) benennt für ein Kind unter sieben Jahren 36 % Mehrbedarf. Bei der Übertragung auf den Kinderzuschlag sind die Höchstgrenze, die Vermeidung von Hilfebedürftigkeit, ein möglicher Verzicht und die Stufen des [damaligen § 6a BKGG](https://www.buzer.de/gesetz/1166/al0-55219.htm) getrennt zu prüfen. Unser Szenario enthält keinen Verzicht. Der [Jahresbericht der Bundesregierung](https://www.bundesregierung.de/resource/blob/974430/780486/b62fadaf56adc1899f25b1152713d081/2017-01-17-jahresbericht-pdf-data.pdf?download=1#page=63) datiert die Erhöhung 2016 auf Juli. Die Monatswahl orientiert sich an den im Lauf beobachteten Beträgen von 188 bzw. 190 € Kindergeld und maximal 140 bzw. 160 € Kinderzuschlag. Das [JRC](https://euromod-web.jrc.ec.europa.eu/overview/what-is-euromod) beschreibt grundsätzlich den 30. Juni als Standardstichtag. Die Jahressysteme bilden keinen monatsgenauen Zahlungsweg ab.

**Fachlich offene Fälle.** Für 12736, 12741/12742 und 13535/13536 sind jeweils die damalige Anrechnung, die Höchstgrenze mit Wohnanteilen und der Vorrang der Leistungen anhand einer unabhängigen historischen Fallrechnung zu prüfen. Auch die monatliche Besteuerung gegenüber der Jahresveranlagung, laufende Bewilligungen, Mehrfachjobs und tatsächliche Inanspruchnahme bleiben offen. Bis zur Klärung lassen sich aus diesen Fällen keine gesicherten Reformrichtungen für reale Haushalte ableiten.

## Reproduktion

Vorausgesetzt wird die in [Euromod.md](Euromod.md#reproduktion) beschriebene lokale Installation mit dem [Modell J2.0+](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2026-02/EUROMOD_RELEASES_J2.0%2B.zip), Connector 0.3.1 und Engine 3.8.8. Aus dem Projektstamm mit der dort beschriebenen x64-Umgebung ausführen. Die Engine verarbeitet ausschließlich die künstlichen Personenzeilen. Die gesamte Rechnung besteht aus vier Läufen, je zwei pro Jahr, mit 32.040 Personenzeilen über beide Jahre je Variante. Die vier dokumentierten Läufe endeten ohne Warnung oder Fehler.

```sh
E="$PWD/output/forschung/fortsetzung/euromod"
B="$PWD/output/forschung/abc/b"
mkdir -p "$B"
HOME="$B" DOTNET_ROOT="$E/dotnet-x64" DOTNET_CLI_HOME="$B" PYTHONNET_RUNTIME=coreclr PYTHONPATH="$E/package:$PWD" \
  "$E/venv64/bin/python" -Bu -m pilot.pruefungen.lohn2015.ruecktest.simulation.budgetabgleich \
  "$E/EUROMOD_RELEASES_J2.0+" "$B" > "$B/lauf.log" 2>&1
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.budgetabgleich "$E/EUROMOD_RELEASES_J2.0+" "$B" --nur-auswerten
python3 -B -m unittest pilot.test_budgetabgleich2015
```

Der Adapter verwendet dieselben Personenmerkmale wie der [Komponentenvergleich](Euromod.md), den Datensatztyp `DE_JAHR_hhot`, die Westgrenze und deaktivierte Schalter `MWA`, `BTA` und `BCA`. Für die erneute Auswertung genügen Python ab 3.9, die vier `extern-*.tsv` und `kontrolle-*.tsv` sowie `referenz.json`. Deren Prüfsummen erkennen versehentliche Änderungen. Die sieben Offline-Tests prüfen die Schnittstelle mit konstruierten Zeilen. Eine neue externe Rechnung benötigt weiterhin die Engine.

In `faelle.csv` stehen die Monatsbeträge in Cent, Abzüge mit negativem Vorzeichen. Extern wird `ils_dispy` nach Aufsummierung im Haushalt gegen `yem − ils_tax − ils_sicdy + ils_ben` geprüft. Die Leistungssumme setzt sich hier aus `bch00_s`, `bunnc_s`, `bsaot_s`, `bho00_s` und `bchot_s` zusammen. Beide Identitäten werden vor Rundung bis auf 10⁻⁹ € geprüft. Danach normalisieren wir auf neun Dezimalstellen und runden kaufmännisch auf Cent. Die getrennte Rundung der Posten kann einen Rest ergeben. In `schritte.csv` verweisen `von` und `bis` auf die laufenden IDs. In `ergebnis.json` stehen die ungewichteten Übersichten mit `freigabe=false` und `empirisch=null`.
