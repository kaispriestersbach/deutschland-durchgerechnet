# Mindestlohn 2015 · Was können wir bereits prüfen?

[Zum Modell](README.md) · [Rücktestplan](../README.md) · [Historische Machbarkeit](../Machbarkeit.md)

Die drei Versuche verwenden unterschiedliche künstliche Daten. Die Ergebnisse dürfen weder über die Versuche gepoolt noch auf Deutschland hochgerechnet werden. Für den historischen Fall fehlen weiterhin geeignete freigegebene Forschungsdaten, unabhängige Prüfung und ein vor der Öffnung fixierter Analyseplan.

| Versuch | Was wir gelernt haben | Konsequenz für die weitere Arbeit |
|---|---|---|
| [A · Blindprobe](Blindprobe.md) | Identische Beobachtungen lassen zwei Wirkungen mit umgekehrten Vorzeichen zu. Die vorsichtige Spanne lässt in sämtlichen auswertbaren Durchläufen die Richtung offen. | Störgrößen mit unabhängigen Vorperioden und fachlichen Belegen eingrenzen. Ohne belastbare Grenzen nur den Gruppenunterschied berichten. |
| [B · EUROMOD](Budgetabgleich.md) | 39 von 4.224 Lohnschritten ergeben entgegengesetzte Budgetrichtungen. | Zuerst die Fälle 12741 und 12742 zum Kinderzuschlag mit einer unabhängigen historischen Rechnung prüfen. Monatslohnsteuer und Jahressteuer getrennt abgleichen. |
| [C · Zeit und Geld](Soziales.md) | Bei Alleinerziehenden kann allein der gewählte Betreuungstarif die mittlere Budgetänderung von negativ zu positiv drehen. | Tarife, tatsächlich änderbare Buchungen, Zeitverwendung und Erwerbswünsche erheben. Die [Literatursichtung](Evidenz.md) bestimmt offene Messfragen. |

## Was die Folgeversuche zeigen

Bei 1.770 € Monatsbrutto können im Modell 4,69 € Unterschied beim Steuerabzug über 85 € Kinderzuschlag entscheiden. Im zweiten Versuch erkennt ein künstlicher Vergleichsmarkt mit weitgehend gemeinsamen Störungen eine positive Wirkung besonders oft. Trifft eine Krise nur diesen Vergleichsmarkt, verursacht dieselbe Regel häufig Fehlalarme. Die [beiden Vertiefungen](Vertiefung.md) zeigen die Rechenschritte, die verbleibenden Unterschiede und die Grenzen der Aussagekraft.

## Eigene Grenzprüfung im Haushaltsmodell

Das [Programm](schwellen.py) variiert für Januar 2015, Januar und Juli 2016 vier Haushaltskonstellationen, zwei Miethöhen und einen zusätzlichen Job mit 0 oder 200 € im Monat. Der erste Lohn steigt von 0 bis 3.000 € in Schritten zu 10 €. Ein Lohn von null bedeutet im Versuch, dass dieser Job fehlt. Übrige Annahmen wie in [Recht](Recht.md) und [Bezug](Bezug.md). Juli 2016 ist ein zusätzlicher Rechtsfall außerhalb der Erwerbsbiografien.

48 Reihen ergeben 14.448 Konten und jeweils 14.400 Lohnschritte pro Bezugsannahme. Die Werte werden für fünf Bezugsszenarien in Tausendstel Cent gespeichert. Für jedes Intervall mit verschiedenen Leistungswegen an den Endpunkten kontrollieren wir zusätzlich alle Centpaare. So finden wir 254 Wechsel, darunter kurze Wechsel durch Rundungen. Innerhalb von Intervallen mit gleichen Endpunkten können weitere Wechsel liegen. Die Funktion prüft außerdem die beiden Centpaare unmittelbar um die gesetzten Lohngrenzen und bei zwei Jobs um die Summe von 450 €. Zwei reguläre Jobs bleiben außerhalb des Modells.

**Beispiel für die Startansicht.** Alleinerziehend, Januar 2016, 550 € Warmmiete, kein Nebenjob. Bei einer Erhöhung von 2.010 auf 2.020 € brutto steigt der Nettolohn um 5,38 €. Im Modell entfallen 75 € Kinderzuschlag und es kommen 30,57 € ALG II hinzu. Mit vollständigem Bezug sinkt das Budget nach Warmmiete von 1.155,49 auf 1.116,44 €. Ohne Bezug der drei Transfers steigt es um 5,38 €. Der genaue Sprung hängt von der ungeprüften Anspruchsgrenze ab. Die Wohnkosten in diesem internen Beispiel weichen vom separaten EUROMOD-Raster ab.

## Die interaktive Auswertung erstellen

Aus dem Projektstamm mit Python ab 3.9 arbeiten. Vor der Zusammenführung die externe [Gegenrechnung B](Budgetabgleich.md#reproduktion) mit Ausgabe in `output/forschung/abc/b` ausführen. Die übrigen Schritte benötigen nur die Standardbibliothek. Die Blindprobe schützt vorhandene Abgaben vor Änderungen. Für geänderten Code einen neuen Laufordner wählen.

```sh
M=pilot.pruefungen.lohn2015.ruecktest.simulation
Z=output/forschung/abc
python3 -B -m "$M.blindprobe" --ausgabe "$Z/a"
python3 -B -m "$M.schwellen" --ausgabe "$Z/b"
python3 -B -m "$M.soziales" --ausgabe "$Z/c"
python3 -B -m "$M.evidenz" --ausgabe "$Z/c"
python3 -B -m "$M.auswertung" --ausgabe "$Z"
python3 -B -m unittest pilot.test_blindprobe2015 pilot.test_budgetabgleich2015 pilot.test_schwellen2015 pilot.test_soziales2015
```

Die Datei `Auswertung.html` funktioniert offline und enthält die verwendeten Ergebnistabellen. Unter B den Bezug wechseln und zur kleinsten Budgetänderung springen. Unter C dieselben Erwerbsverläufe mit pauschaler und stundenweiser Betreuung vergleichen. Die Studie öffnet sich jeweils über den Link in ihrer Karte. Hinter den Links liegen externe Seiten.
