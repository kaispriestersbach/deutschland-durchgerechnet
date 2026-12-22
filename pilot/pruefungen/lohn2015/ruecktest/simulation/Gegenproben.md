# Mindestlohn 2015 · Zwei Gegenproben

[Ausgangslage](Vertiefung.md) · [23 Fälle im Detail](Budgetursachen.md) · [Vergleichsgruppen](Vergleichsgruppen.md) · [Offline-Auswertung](gegenproben.py) · [Tests](../../../../test_gegenproben2015.py)

**Synthetische Versuche ohne empirische Freigabe.** Wie viel von einer Lohnerhöhung bleibt, kann von einzelnen Rundungsschritten abhängen. Ob sich eine Lohnerhöhung auf die Reform zurückführen lässt, hängt unter anderem von der Eignung des Vergleichsmarkts ab. Die beiden Versuche betreffen verschiedene Zielgrößen und werden getrennt ausgewertet.

## Wie stabil sind die Vorzeichen bei einem anderen Lohnschritt?

Die [Rekonstruktion](Budgetursachen.md) erklärt alle 23 gegenläufigen Änderungen der beiden angeglichenen Varianten. Zwei betreffen das Wohngeld 2015. In 17 Fällen genügt allein die Änderung der Kürzungsregel beim Kinderzuschlag 2016, in drei weiteren der gleichzeitige Wechsel beider Regeln. In einem Fall bleibt danach eine Null gegenüber einem Minus von einem Cent. Mehrere Rundungsschritte können diesen Rest erklären.

Im Anschluss variieren wir die Schrittweite und prüfen **alle** zulässigen Startlöhne der vier Reihen für Alleinerziehende, einschließlich der zuvor unauffälligen. Bei identischem Jahr und gleicher Miete vergleichen wir die auf Cent gerundeten Budgets der beiden Endpunkte. „Gegenläufig“ erfordert zwei strikt entgegengesetzte Vorzeichen. „Beide über 1 €“ ist eine Teilmenge davon. Die Festlegung von 1 € dient zur Veranschaulichung. „Einseitig null“ zählt Schritte, bei denen nur eine der beiden Budgetänderungen null ist.

| Mehr brutto | Paare | Gegenläufig | Beide über 1 € | Einseitig null |
|---:|---:|---:|---:|---:|
| 10 € | 1.056 | 23 | 8 | 7 |
| 20 € | 1.052 | 7 | 2 | 6 |
| 30 € | 1.048 | 12 | 4 | 8 |
| 50 € | 1.040 | 0 | 0 | 6 |
| 100 € | 1.020 | 1 | 0 | 4 |

Bei 50 € verschwindet jeder strikte Vorzeichenkonflikt, bei 100 € tritt wieder einer auf. Größere Schritte können mehrere Sprünge überdecken. Die Startlöhne liegen auf demselben Zehn-Euro-Raster. Viele Vergleiche nutzen dieselben Konten. Die Zahlen sind keine unabhängigen Beobachtungen und liefern keine Bevölkerungshäufigkeiten. Die Auswahl der Schrittweiten ist explorativ.

Auch ein Regelwechsel kann Konflikte verschieben. Bei 10 € mehr Lohn verbleiben mit der gleitenden Kürzung allein sieben gegenläufige Änderungen. Fünf davon waren bereits in der Ausgangsliste, bei 12724 ergibt sich nun null und zwei Konflikte kommen bei 12725 und 12727 hinzu. Beim Wechsel der Wohngeldregel allein kommt ein Konflikt ab 10879 hinzu. Werden beide Regeln ersetzt, bleiben sieben einseitige Nullen und keine strikt entgegengesetzten Vorzeichen. Eine größere Übereinstimmung mit einem anderen Programm liefert keinen Grund zur Änderung des historischen Hauptmodells.

Für die Fachprüfung sind die damalige [Wohngeldformel](https://www.buzer.de/gesetz/8380/al52304-0.htm) und [Anlage 2 im Fassungsvergleich 2015/16](https://www.buzer.de/gesetz/8380/al52320-0.htm) entscheidend. Im Jahr 2015 gilt für Miete und Einkommen die Zuordnung zu den Zehn-Euro-Intervallen, ab 2016 entfällt dieser Schritt. In beiden Fassungen wird am Ende auf volle Euro gerundet. Für den Kinderzuschlag beschreibt [§ 6a Abs. 4 BKGG ab Juli 2016](https://rvrecht.deutsche-rentenversicherung.de/SharedDocs/rvRecht/05_Normen_und_Vertraege/02_A-B/BKGG/0006a/0006a_2016_07_01.html) eine stufenweise Kürzung um 5 € je 10 € überschießender Erwerbseinkünfte. Die hier abgebildeten Löhne sind alternative Antragsfälle. Ob eine laufende Bewilligung bei einer Lohnänderung sofort angepasst wurde, bleibt offen.

## Wie stabil ist die Auswahl des Vergleichsmarkts?

Das [Auswahlverfahren](Vergleichsgruppen.md) belässt die Lohnbänder im ersten Markt unverändert. Im zweiten Markt prüft es zuerst fünf Voraussetzungen, dann die Übereinstimmung je Branche in drei früheren Fenstern. Ein viertes Fenster kann die Wahl verwerfen. Ein anderer Markt rückt dann nicht nach.

In 10.000 künstlichen Läufen mit einer zulässigen Trendabweichung von ±20 € finden wir bei einer wahren Wirkung von +40 € insgesamt 9.880 richtige Richtungsentscheidungen. Dieselben beobachteten Daten sind mit einer Wirkung von −40 € und einem Trend von +80 € vereinbar. In diesem Fall sind alle 9.880 Entscheidungen falsch. Bei einer Krise ausschließlich im Vergleichsmarkt ergeben sich 9.410 Fehlalarme. Beide Störungen verletzen die enge Trendgrenze. Bei ±80 € ergibt keine der neun Welten eine Richtungsentscheidung.

**Folge für den Rücktest.** Ohne unabhängige Belege für eine zulässige Trendabweichung und eine ausreichende Abdeckung der Ausgangsgruppen bleibt die kausale Richtung offen. Für den historischen Fall ist bislang kein zusätzlicher Markt belegt. Ein bestandener synthetischer Test ersetzt weder die historischen Daten noch die unabhängige Begutachtung.

## Offline-Ansicht und Wiederholung

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen. Für eine geänderte Auswahlregel einen neuen Ausgabeordner verwenden.

```sh
M=pilot.pruefungen.lohn2015.ruecktest.simulation
V=output/forschung/fortgang
python3 -B -m "$M.gegenproben" "$V"
python3 -B -m unittest pilot.test_gegenproben2015 pilot.test_budgetursachen2015 pilot.test_vergleichsgruppen2015
```

Die Datei `Gegenproben.html` zeigt alle 23 Fälle und die Ergebnisse der Marktwahl. `lohnschritte.json` enthält die Anfangsnummern der gegenläufigen Paare für fünf Lohnschritte und vier Varianten. Die Ansicht berechnet beide Programme neu. Der separate [Abgleich der Rekonstruktion mit den externen Tabellen](Budgetursachen.md#reproduktion) erfordert die Ergebnisse der früheren EUROMOD-Läufe.
