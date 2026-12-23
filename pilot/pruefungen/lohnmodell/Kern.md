# Was passiert nach einem reformbedingten Stellenverlust?

**Q.1 · Interne Strukturprüfung mit synthetischen Fällen · keine empirische Schätzung**

In Q.1 hat jede Person ab der Reform zwei eigene Erwerbsverläufe. Ein verlorener Job bleibt verloren, bis in diesem Verlauf ein neuer zustande kommt. Ein höherer Monatsverdienst kann dazu führen, dass dieselbe Person ein anderes Angebot ausschlägt. Beide Wege erhalten dieselben äußeren Gelegenheiten. Der Vergleich findet erst nach der Simulation statt.

[Monatsübergang](kern.py) · [Rechnung für beide Reformen](kernlauf.py) · [Tests](../../test_kern.py) · [Ausgangspunkt der Revision](Kausalitaet.md)

## Eine Person, zwei Verläufe

Die Person arbeitet vor Oktober 2022 bei A für 10,50 € pro Stunde und 160 Stunden im Monat. Für diesen [konstruierten Test](../../test_kern.py) beträgt das reguläre Abgangsrisiko null. Mit dem Sprung auf 12 € steigt es einmalig auf 0,3 × (12 / 10,50 − 1) ≈ 4,29 %. Das gemeinsame Los 0,02 liegt nur im Reformfall unter der Schwelle.

| Monat | Gemeinsames Ereignis | Ohne Oktoberreform | Mit Oktoberreform |
|---|---|---:|---:|
| Oktober | Abgangslos 0,02 | A · 1.680 € | ohne Hauptjob · 0 € |
| November | Kein erfolgreicher Kontakt | A · 1.680 € | ohne Hauptjob · 0 € |
| Dezember | B bietet 100 Stunden zu 13 € | A · 1.680 € | B · 1.300 € |
| Januar | C bietet 100 Stunden zu 15 € | A · 1.680 € | C · 1.500 € |

Der Dezemberjob ist für die suchende Person attraktiv. Wer noch bei A arbeitet, verdient dort mehr und lehnt ab. Im Januar ist C besser als B, aber schlechter als A. **Obwohl die Person inzwischen in beiden Verläufen wieder arbeitet, beträgt der Abstand noch −180 €.** Die Annahme, dass beim Wechsel nur das Monatsbrutto zählt, ist selbst eine Vereinfachung.

## Was von Monat zu Monat weitergegeben wird

```mermaid
flowchart LR
    S["Gleicher Start"] --> A["Eigener Zustand ohne Reform"]
    S --> B["Eigener Zustand mit Reform"]
    E["Gleiches Angebot und gleiche Lose"] --> X["Monatsregel mit bisheriger Politik"]
    E --> Y["Monatsregel mit neuer Politik"]
    A --> X --> A
    B --> Y --> B
    X --> D["Vergleich der Monatsbruttos"]
    Y --> D
```

Der Zustand enthält den Betrieb, den Stundenlohn, die bezahlten Stunden und die Dauer im Betrieb oder ohne Hauptjob. Das Brutto wird auf Cent gerundet. Die Beschäftigungsform folgt aus Brutto, geltender Grenze und Stunden. Ohne Hauptjob zählen null Euro. Dieser Sammelzustand ist keine Messung registrierter Arbeitslosigkeit.

Ein einziger Übergang gilt für alle Jahre und Varianten. Er kennt nur den eigenen Vormonat, die bisherige und die jetzt geltende Politik sowie das aktuelle Ereignis. Ein fester Zufallsstrom pro Jahr, Start und Person liefert monatlich ein Angebot und sechs Lose, auch wenn sie ungenutzt bleiben. Weder der Abgang in einem Zweig noch die Reihenfolge der Varianten verschiebt spätere Ziehungen.

### Beispielregeln für bewegliche Verläufe

Alle Zahlen in diesem Abschnitt sind **gesetzte Testwerte**. Es gibt keine Anpassung an die bekannten Reformergebnisse.

1. Bei Beschäftigung zählt die Form des Vormonats. Bis zur bisherigen Grenze gilt die Stelle als Minijob, darüber unter 130 Monatsstunden als Teilzeit, sonst als Vollzeit. Mit 8 % Wahrscheinlichkeit steigt der Stundenlohn zunächst um 3 %.
2. Die verbleibende relative Lücke ist g = max(0, Mindestlohn / angebotener Stundenlohn − 1). Das monatliche Abgangsrisiko beträgt 2,5 % im Minijob, 1,5 % in Teilzeit, 1 % in Vollzeit, jeweils zuzüglich 0,3 × g. Bei Abgang beginnt die Suche im Folgemonat. Nach einer vollen Lohnanhebung entfällt die Lücke im selben Job.
3. Bei Verbleib und neuen Angeboten wird der Mindestlohn sofort vollständig eingehalten. Neue Stunden = bisherige bzw. angebotene Stunden × (alter bzw. angebotener Lohn / angehobener Lohn)<sup>η</sup> mit η = 0,3. Bei bisherigen Minijobs und Angeboten bis zur jeweils geltenden Grenze werden mit 50 % Wahrscheinlichkeit die Stunden zusätzlich auf Grenze / neuen Lohn begrenzt. Andernfalls kann die Stelle in reguläre Beschäftigung übergehen. Die neue Form beeinflusst das nächste Abgangsrisiko.
4. Wer bleibt, erhält mit 3 % Wahrscheinlichkeit Kontakt zu einem Angebot. Ein Wechsel setzt einen anderen Betrieb und höheres Monatsbrutto als bei Verbleib voraus. Wer sucht, hat anfangs 22 % Kontaktchance. Nach d Monaten ohne Stelle beträgt sie 0,22 / (1 + 0,1 × (d − 1)). Die Freigabechance für ein Angebot beträgt 1 − 0,3 × g des Angebots. Wahrscheinlichkeiten werden auf das Intervall von null bis eins begrenzt. Die Reaktionskoeffizienten für Abgang und Freigabe können in Gegenproben auch das Vorzeichen wechseln.

### Auswahl und Kalender

Aus dem [synthetischen Ausgangspanel](pfade.py) kommen 1.584 Hauptjobs. Daraus werden Angebote gleichverteilt gezogen. Simuliert werden die 720 zu Beginn unter der neuen Schwelle liegenden Personen mit 272 Minijobs, 113 Teilzeit- und 335 Vollzeitstellen. Dieser Nenner bleibt auch nach Jobverlust oder Lohnaufstieg fest.

| Merkmal | 2015 | 2022 |
|---|---|---|
| Auswahl | Oktober 2013 unter 8,50 € | Juli 2022 ab 10,45 € bis unter 12 € |
| Volle Monate bis zum Vormonat | 14 | 2 |
| Reformmonat T | Januar 2015 | Oktober 2022 |
| Basis | kein allgemeiner Mindestlohn, 450 € | 10,45 €, 450 € |
| Paket | 8,50 €, 450 € | 12 €, 520 € |
| Zielmonat T+12 | Januar 2016 | Oktober 2023 |

Für 2022 wird die [einfache Bandumrechnung](../lohn2022/transfer.py) verwendet. Die Ausgangsstunden der Minijobs sind auf ganze Stunden bis 450 € begrenzt. Damit braucht die Übertragung keinen späteren Septemberwert. Beide Jahre teilen dieselben synthetischen Ausgangspersonen. Die Modellrechnung verwendet keine individuellen Tarife, Nebenjobs, Steuern, Transfers, Ausnahmen oder Vorwegnahme der Reform.

## Welche Ergebnisse lässt die Konstruktion zu?

**Isolierte Gegenprobe mit festen Stellen.** Reguläre Änderungen, Wechsel, Abgänge und die zusätzliche Stundenbegrenzung sind ausgeschaltet. Pro Person beträgt das Verhältnis der Monatsbruttos vor Rundung (neuer Lohn / alter Lohn)<sup>1−η</sup>. Damit steht für jedes dieser Experimente fest, welches Vorzeichen die Implementierung liefern muss.

| Stundenreaktion | Differenz 2015 in T+12 | Differenz 2022 in T+12 |
|---|---:|---:|
| η = 0, Stunden bleiben gleich | +187,88 € | +47,03 € |
| η = 1, Brutto bleibt gleich | 0,00 € | 0,00 € |
| η = 1,5, Stunden sinken überproportional | −70,99 € | −22,49 € |

Alle 720 Einzelpaare pro Jahr haben jeweils die erwartete Richtung. Diese Extremfälle sind Rechenprüfungen. Sie geben keine empirische Bandbreite an.

**Bewegliche Verläufe.** Vier Ziehungsfolgen (11, 23, 37, 53) ergeben 2.880 Verlaufspaare je Variante. Die folgenden Beträge sind mittlere Unterschiede im nominalen Hauptjobbrutto des jeweiligen Monats. Die Personenzahl bleibt 720.

| Eingriff gegenüber Basis | T | T+3 | T+12 | Höher / gleich / niedriger in T+12 |
|---|---:|---:|---:|---:|
| 2015 Einführung | +27,67 € | +49,31 € | +64,19 € | 1.512 / 1.296 / 72 |
| 2022 nur 12 € | +17,53 € | +22,90 € | +18,03 € | 1.913 / 916 / 51 |
| 2022 nur 520 € | +0,06 € | +0,10 € | +1,60 € | 170 / 2.697 / 13 |
| 2022 beides | +19,29 € | +23,09 € | +24,38 € | 2.001 / 851 / 28 |

Im Zielmonat 2022 ergibt sich ein Zusammenspiel von **+4,75 €** als Brutto mit beiden Änderungen minus Brutto mit jeweils nur einer Änderung plus Brutto der Basis. Die höhere Grenze kann unmittelbar die Stundenbegrenzung ändern und im Folgemonat über die Beschäftigungsform wirken. Die Zerlegung ist eine Rechenidentität im Beispiel.

| Verlauf beim vollständigen Paket | 2015 | 2022 |
|---|---:|---:|
| Abgänge allein im Reformzweig bei zwei Vorjobs, T bis T+12 | 164 | 42 |
| Davon bis T+12 wieder eingestiegen | 132 | 28 |
| Davon noch ohne Wiedereinstieg | 32 | 14 |
| In T+12 nur in der Basis beschäftigt | 36 | 17 |
| In T+12 nur mit Reform beschäftigt | 10 | 1 |
| In T+12 in beiden beschäftigt, aber in verschiedenen Betrieben | 143 | 53 |

Die ersten drei Zeilen zählen Episoden. Die übrigen Zeilen zählen Verlaufspaare am Stichtag. Ein ausgebliebener Einstieg kann ebenfalls einen Unterschied erzeugen. Nach einem einseitigen Abgang kann auch der Vergleichsjob enden. Deshalb müssen die 14 offenen Episoden und die 17 Paare mit Job nur in der Basis nicht übereinstimmen.

## Prüfstand und Grenzen

Die Tests prüfen unter anderem identische Politik, identischen Vorlauf, Reihenfolge der Varianten, verkürzten Horizont, Rückkehr, Wechsel, Stundenbegrenzung, Beschäftigungsgewinne und Monatsbilanzen. Die lokale Ausgabe enthält für T bis T+12 beide Bruttoniveaus, die Verteilung der Vorzeichen, Eintritte, Abgänge, Betriebswechsel, noch offene Suchzeiten und die Wechselwirkung für 2022.

**Q.1 beantwortet eine Strukturfrage.** Die zeitliche Abfolge lässt jetzt auch Verluste und Folgewirkungen zu. Richtung und Höhe realer Effekte bleiben offen. Die Basisraten, der Angebotspool ohne berufliche oder regionale Passung, die vollständige Einhaltung und das Fehlen betriebsweiter Schocks sind starke Annahmen. Es fehlen insbesondere empirische Suchdauern, eine Trennung von Lohn und Messfehler sowie unabhängige Vergleichsdaten. Die vier Ziehungen liefern kein Konfidenzintervall. Die Beträge ersetzen keine P.1-Schätzung und sind wegen der anderen Grundlagen auch kein isolierter Vorher-nachher-Vergleich der Modelländerung.

Als Nächstes sollte der Verlauf ohne Reform anhand separat festgelegter Zielgrößen geprüft werden. Dafür kommen Beschäftigungsdauer, Wiedereinstieg nach Suchdauer, Wechsel und Lohnänderungen im gleichen Betrieb infrage. Die empirische Kalibrierung und die wissenschaftliche Freigabe bleiben offen.

## Reproduktion im Projektstamm

```sh
python3 -B -m pilot.pruefungen.lohnmodell.kernlauf
python3 -B -m unittest pilot.test_kern
```

[Lokale Ergebnisse](../../../output/forschung/lohnkern/Ergebnisse.json) · Die Rechnung benötigt keine gespeicherten P.1-Ergebnisse.
