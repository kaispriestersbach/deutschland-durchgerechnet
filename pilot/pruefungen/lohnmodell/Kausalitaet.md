# Welche Mindestlohnwirkungen kann das Modell zeigen?

**Interne kausale Bestandsaufnahme · P.1 mit Vergleich zu O.1 · erste Revisionsphase**

**Für Oktober 2022 steht die Richtung schon vor der Rechnung fest.** Das modellierte Brutto im Hauptjob kann durch die Reform steigen oder gleich bleiben. Ein Rückgang ist im Hauptlauf rechnerisch ausgeschlossen. Damit trägt das Ergebnis von +31,37 € eine Aussage über die Größe unter den gesetzten Annahmen. Es liefert keine empirische Prüfung des Vorzeichens. Für 2015 sind individuelle Verluste möglich, allerdings nur über wenige vorgegebene Wechsel.

[Regelregister mit Quellen und Gegenproben](Regelregister.md) · [Modellbericht P.1](Hoehe.md) · [Prüfprogramm](kausalpruefung.py) · [Tests](../../test_kausalpruefung.py)

## 1. Was genau verglichen wird

Die Zielgröße ist der mittlere Unterschied im **nominalen Brutto des Hauptjobs in einem einzelnen Zielmonat**. Der Nenner bleibt über die beiden Szenarien gleich. Bei fehlendem modelliertem Hauptjob zählen null Euro. Der Zustand „ohne“ fasst auch Zustände wie Selbständigkeit und Ausbildung zusammen. Andere Einkommen, Steuern, Transfers, Nebenverdienste und gesamtwirtschaftliche Beschäftigung sind außerhalb der Zielgröße.

| Merkmal | Einführung 2015 | Erhöhung 2022 |
|---|---|---|
| Auswahl für den Eurobetrag | Oktober 2013 unter 8,50 € | Juli 2022 ab 10,45 bis unter 12 € |
| Größe | 720 synthetische Personen aus 1.584 | Dieselbe synthetische Grundgesamtheit, umgerechnete Löhne und angepasste Minijobstunden |
| Gegenverlauf | Ohne Einführung, bisherige 450-€-Regel und früher Modelltarif bleiben | Julischritt bleibt, 10,45 € und 450-€-Regel bleiben |
| Eingriff | 8,50 € ab Januar 2015 bei 450 € | 12 € ab Oktober 2022 mit 520-€-Regel für die Stundenbegrenzung |
| Zielmonat | Januar 2016, 27 Monate nach Auswahl | Oktober 2023, 15 Monate nach Auswahl |
| Vergleich mit Studien | Andere Auswahl ab Juni 2014, dann Beschäftigung im jeweiligen Wellenmonat | Wechselnde Juli-, August- und Septembergruppen, drei Monate später im selben Betrieb |

Der Zielmonat ist T+12, im Programm der 13. Monat einschließlich Einführung. Das Ergebnis ist weder eine Jahressumme noch ein Durchschnitt über das erste Jahr. Die 720 Fälle sind keine repräsentative Hochrechnung. Wer erst unmittelbar vor der Reform unter die Schwelle fällt, kann außerhalb der ursprünglichen Kohorte liegen. Umgekehrt bleiben frühere Niedriglohnfälle auch nach einem Aufstieg im Nenner.

Für die synthetische Gruppe S berechnen wir im Modell den Durchschnitt von E[B¹(T+12) − B⁰(T+12) | S]. B⁰ ist das simulierte Brutto ohne Reform, B¹ der bedingte Erwartungswert mit den zugeschalteten Regeln. Der Vergleich 2022 verändert zwei Vorgaben gleichzeitig. Die Wirkung einer isolierten Anhebung des Stundenlohns lässt sich daraus ohne weitere Annahmen nicht ablesen.

## 2. Wie das Ergebnis im Code entsteht

Die frühere Skizze mit zwei fortgeschriebenen Erwerbsverläufen war zu weitgehend. [Die Pfaderzeugung](hoehenpfade.py) erzeugt für jede Variante den monatlichen Hintergrundverlauf. [Die Auswertung](interaktion.py) setzt die Reformreaktionen an ausgewählten Zeitpunkten darauf. Die beiden Werte teilen sich also mehr als dieselben Zufallszahlen.

```mermaid
flowchart TD
    A["Ausgangslohn, Form, Stunden, Betrieb"] --> B["Hintergrund im Monat t"]
    U["Reguläre Wechsel, Lohnangebote und Schocks"] --> B
    B --> C["Hintergrund im Folgemonat"]
    B --> D["Brutto ohne Reform"]
    B --> E["Lohnlücke und mögliche Zusatzwechsel"]
    R["Reform, Zeitpunkt und Minijobgrenze"] --> E
    A --> E
    E --> F["Verbleib mit Lohn- und Stundenreaktion"]
    E --> G["2015 auch Umwandlung, Abgang oder Teilzeit"]
    F --> H["Erwartetes Brutto mit Reform"]
    G --> H
    D --> I["Eurodifferenz in fester Kohorte"]
    H --> I
    B --> J["Auswahl für Studienfenster"]
    J --> K["Relativer Logeffekt unter Beschäftigten"]
    F --> K
    G --> K
    G -. fehlende Fortschreibung .-> L["Jobsuche, Wiedereinstieg und Lohn nach Reformwechsel"]
    F -. fehlende Fortschreibung .-> L
```

Durchgezogene Pfeile zeigen die Rechenschritte. Gestrichelte Pfeile markieren fehlende Wirkungswege. Die Grafik beschreibt die Implementierung. Für eine empirische Identifikation müssten zusätzlich unter anderem regionale Nachfrage, Betriebsproduktivität, individuelle Arbeitszeitwünsche, Messfehler und indirekte Effekte auf die Vergleichsgruppe berücksichtigt oder begründet ausgeschlossen werden.

**Beispiel.** Fällt im Reformszenario ein Minijob weg, bekommt dieser Zweig im betreffenden Monat null Euro. Sobald der Hintergrundpfad den ursprünglichen Minijob verlässt, endet der Zusatzimpuls. Es gibt keine eigene Suche nach einem Folgejob aus der reformbedingten Erwerbslosigkeit heraus. Wer ohne Reform im Zielmonat keinen Hauptjob hätte, kann im Modell durch die Reform auch keinen zusätzlichen Hauptjob erhalten. Die Annahmen betreffen damit Verluste und Gewinne.

## 3. Welche Vorzeichen die Regeln zulassen

Für eine bestehende Stelle mit Stundenlohn w und Mindestlohn m setzt [Regel.effekt](regel.py) die positive Loglücke g = max(0, ln(m/w)) an. Die Stunden sinken bei voller Anhebung logarithmisch um c = max(η × g, d). Dabei ist η der angepasste Stundenfaktor, d der zusätzliche Begrenzungsbedarf beim Minijob. Für den Verbleib ergibt sich

**ΔB = q × B⁰ × (exp(g − c) − 1).**

Das Gewicht q liegt zwischen null und eins. Die Schätzung beschränkt η auf denselben Bereich. Für den Deckel gilt d ≤ g, denn das Modell verwendet höchstens 450 € als Bezugsverdienst und mindestens 450 € als Grenze. Also gilt immer c ≤ g und damit ΔB ≥ 0. Auch ein stärkerer Beschäftigungsrückgang durch Stundenkürzungen als der Lohnzuwachs ist in diesem Zweig ausgeschlossen. Bei g = 0 erzeugt die Verbleibsregel keinen Anstieg oberhalb der Schwelle.

* **2022** sind alle zusätzlichen Übergänge deaktiviert. Reguläre Abgänge finden in beiden Szenarien statt und tragen null zur Differenz bei. Der Deckel kann unter der Modellannahme w ≥ 10,45 € nicht binden. Selbst 450 € × 12 / 10,45 ergeben nur 516,75 €. Darüber hinaus begrenzt der Code die Bezugsgröße bei monatlichen Schwankungen auf 450 €. Das ist eine Eigenschaft der Modellregel. Ihre Rechnung deckt keine weiteren möglichen Verhaltenswirkungen der 520-€-Grenze ab.
* **2015** können Abgänge und Wechsel nach Teilzeit einen Verlust erzeugen. In P.1 entfallen am Zielmonat rund 0,54 % des erwarteten Gewichts der Ausgangsgruppe auf Zweige mit negativem Effekt. Das ist keine beobachtete Verlustquote. Rund 0,28 % des Gesamtgewichts entfallen auf Zusatzwechsel trotz inzwischen geschlossener Lohnlücke. Die Berechtigung hängt am früheren Zustand. Ob dieser Impuls fortbesteht, verlangt einen eigenen Test.

## 4. Was die einzelnen Schritte rechnerisch beitragen

Kontrollrechnung mit unveränderten P.1-Parametern auf denselben gespeicherten Hintergrundzellen. Jede Zeile ergänzt den vorigen Schritt. Angegeben ist jeweils der **bis dahin erreichte** zusätzliche Monatsverdienst pro Ausgangsperson. Eine andere Reihenfolge kann die Zuordnung zu den einzelnen Schritten ändern.

| Eingeschaltete Regeln | Januar 2016 | Oktober 2023 |
|---|---:|---:|
| Volle Lohnlücke schließen, Stunden und Jobs fest | +62,29 € | +38,49 € |
| Zusätzlich zeitliches Gewicht q | +37,73 € | +36,77 € |
| Zusätzlich geschätzte Stundenreaktion | +26,28 € | +31,37 € |
| Zusätzlich Minijobgrenze | +21,94 € | +31,37 € |
| Zusätzlich konkurrierende Übergänge | **+21,64 €** | **+31,37 €** |

Der letzte Schritt 2015 beträgt vor Rundung −0,29 €. Umwandlungen tragen +2,19 €, Abgänge −1,44 € und Vollzeitwechsel in Teilzeit −1,04 € bei. Jeder Wert berücksichtigt auch, welche Reaktion bei Verbleib durch den Wechsel entfällt. Diese Differenzen sind keine separat identifizierten kausalen Beiträge. 2015 liegt das Gewicht q im Zielmonat bei 60,57 %, 2022 bei 95,54 %. Das sind Anpassungsgewichte und keine gemessenen Befolgungsquoten.

**Ausgangslöhne und Stunden bleiben entscheidend.** Im frühen Lauf steigt das Brutto ohne Reform von 760,35 € in O.1 auf 830,18 € in P.1. Die rechnerische Lücke sinkt zugleich von 75,34 € auf 62,29 €. Das geschieht vor Anwendung der Reformreaktion. Unter 8,50 € verdoppeln sich in P.1 rund 7,24 % der simulierten Löhne mit Erhöhung im selben Betrieb mindestens. Die Anpassung des Gruppenmittels an [Burauel et al., Tabelle 6](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) liefert dafür keinen Häufigkeitsbeleg. Wie viel auf tatsächliches Aufholen, Auswahl oder Messfehler entfällt, bleibt offen.

## 5. Welche Vergleiche unabhängig sind

| Information | Verwendung | Aussagekraft als Prüfung |
|---|---|---|
| SOEP 2013/14 und ältere Übergänge | Ausgangsverteilung, reguläre Mobilität und Lohnziele | Treffer bei denselben Größen sind Anpassungskontrollen. Die beiden Profile teilen Quellen und Personen. |
| SOEP-Wellen 2015/16 | Beide Stundenlohnkontraste bestimmen die zeitliche Kurve. April-Stundenrelationen stammen aus einer weiteren Studie. | Das Monatsbrutto enthält zusätzliche Information. Es teilt die Lohnkomponente und war bei der Entwicklung bekannt. |
| Juni 2015 | Kalibrierung der zusätzlichen Übergänge und ihrer Gewichte | Keine unabhängige Bestätigung der Übergänge durch die wiedergegebenen Juni-Anteile. |
| Oktober 2022 | Stundenlohn für q, Stunden insgesamt und im Minijob für η | Der Monatskontrast ergibt sich im Modell als Summe der beiden Logkomponenten. Die enge Passung ist teilweise konstruiert. |
| November und Dezember 2022 | Benachbarte, bei Wahl der Kurvenform bekannte Zeitfenster | Eingeschränkte zeitliche Gegenprobe mit überlappenden Gruppen. |
| Median und Tarife 2022/23 | Rückblickende Konstruktion der Löhne ohne Oktoberschritt | Können selbst von der Reform beeinflusst sein. Der Quartalswert für Oktober 2023 enthält spätere Monate. |
| Acht Lernstarts und 16 getrennte Prüfstarts | Neue Zufallsfolgen für dieselben synthetischen Personen | Prüfen die Simulation bei anderen Ziehungen. Es gibt keine neue empirische Stichprobe. |
| Hauptjobbrutto der 720 nach zwölf Monaten | Gesuchte Szenariodifferenz | Für diesen Nenner und Zeitpunkt liegt kein unabhängiger empirischer Zielwert vor. |

[Bossler, Chittka und Schank, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39) untersuchen die Lohn- und Stundenänderungen bei Beschäftigung im selben Betrieb an beiden Endpunkten. Dass sie kurzfristig keinen robusten Rückgang des Betriebsverbleibs finden, begründet keine exakte Null über zwölf Monate. Falls der Eingriff den Verbleib beeinflusst, kann sich zudem die Zusammensetzung der beobachteten Gruppe ändern. P.1 mittelt relative Wirkungen in ausgewählten Hintergrundzellen und lässt zusätzliche Abgänge im Studienvergleich aus. Die ursprüngliche Regressionsspezifikation und mögliche Selektionsänderungen werden nicht vollständig nachgebaut.

Auch die Vergleichsgruppe kann reagieren. [Bachmann et al., Abbildung 1](https://www.degruyterbrill.com/document/doi/10.1515/ger-2025-0099/html) finden Hinweise auf Lohnwirkungen oberhalb von 12 € und beschreiben Unsicherheit beim Vergleich der Datensätze. P.1 erfasst eine Person oberhalb der Schwelle bei späterem Unterschreiten, aber keine direkte Anhebung eines fortdauernd höheren Lohns zur Wahrung von Lohnabständen. Ein Gruppenunterschied allein liefert daher keinen absoluten Euroeffekt der unteren Gruppe.

**Konkrete Gegenprobe aus den vorhandenen Varianten.** Der mittlere absolute Fehler des Monatskontrasts im Herbst 2022 sinkt bei einem anderen regulären Wachstumspfad von 0,328 auf 0,200 Logpunkte. Der Jahresabstand im Monatsbrutto sinkt gleichzeitig von 31,37 € auf 23,28 €. Die Abweichung von 8,09 € zeigt Sensitivität gegenüber der Modellwahl. Sie ist kein Konfidenzintervall. Die Alternative verwendet ebenfalls rückblickende Informationen.

## 6. Konsequenz für die nächste Prüfung

1. **Zuerst die strukturelle Beschränkung prüfen.** Für beide Reformen den gleichen äußeren Vergleich definieren. Für den 2022er Eingriff Stundenlohn und Minijobgrenze getrennt schaltbar machen und die vier Kombinationen auswerten. Vorher festlegen, wie auch zusätzliche Abgänge, Einstellungen, Wechsel und deren Dauer geprüft werden. Keine Übernahme der frühen Raten als gesicherte spätere Wirkung.
2. **Den Hintergrund ohne Reform separat prüfen.** Wahre und beobachtete Löhne trennen. Auf einer bislang ungenutzten Periode mit dokumentiertem Reformkalender einheitliche Beschäftigtenauswahl, Jahres- und Zweijahresübergänge, Verdopplungen und Häufung bei 8,49 € prüfen. Die wiederholten synthetischen Vorwerte eignen sich nicht als empirischer Placebotest.
3. **Parameter vor einer externen Prüfung festhalten.** Vor Einsicht in neue Resultate Zielgruppe, Zeithorizont, zulässige Datenstände, Vergleichsgrößen, Unsicherheitsmaß und Entscheidungskriterien festlegen. Bei fehlendem Zielwert den betreffenden Test als offen führen. Ein erneuter Lauf mit den schon bekannten Reformen bleibt eine interne Prüfung.

Bis dahin eignen sich O.1 und P.1 für bedingte Szenarien. Eine Auswahl der bevorzugten Fassung anhand des kleinsten Herbstfehlers wäre nicht begründet. Diese interne Bestandsaufnahme ändert weder die Parameter noch den Freigabestatus.

## Reproduktion

Im Projektstamm mit den vorhandenen lokalen P.1-Ergebnissen ausführen.

```sh
python3 -B -m pilot.pruefungen.lohnmodell.kausalpruefung
python3 -B -m unittest pilot.test_kausalpruefung
```

Das Skript prüft Signaturen und Zellendateien, vergleicht Euro, Stunden und Niveaus in 18 Kombinationen aus Reform, Variante und Profil und schreibt [die lokale Prüfausgabe](../../../output/forschung/lohnhoehe/Kausalpruefung.json). Die zusätzliche Variante mit festen Stundenfaktoren nutzt dieselben P.1-Pfade und ist in den 18 Kombinationen nicht enthalten. Die Kontrollen verwenden die bestehenden Modellfunktionen. Sie prüfen Rechenweg und Einschränkungen, ohne neue Personenpfade zu erzeugen.
