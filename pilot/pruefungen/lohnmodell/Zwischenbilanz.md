# Was wissen wir über das Monatsbrutto nach einer Mindestlohnerhöhung?

**Wissenschaftliche Zwischenbilanz · 23. Dezember 2026 · interner Entwicklungsstand nach Q.3**

**Das Modell zeigt, unter welchen Annahmen sich ein höherer Stundenlohn in mehr Monatsbrutto übersetzt. Die Richtung für die gesamte Ausgangsgruppe ist über die geprüften Annahmen hinweg offen.** Für 2015 entscheidet vor allem, wie stark und wie oft Betriebe die Stunden anpassen. Für 2022 entscheidet ein kleiner zusätzlicher Beschäftigungsausfall zusammen mit der unterstellten regulären Lohnentwicklung. Die öffentliche Evidenz grenzt diese Kombination bisher zu wenig ein.

| Eingriff | Spanne der Modellmittel in € | Negative Mittel von 128 | Davon ohne zusätzlichen Ausfall | Vorzeichen wechselt allein mit Zufallsstart |
|---|---:|---:|---:|---:|
| 2015, 8,50 € bei 450 € | −52,59 bis +74,50 | 20 | 8 | 16 |
| 2022, 12 € bei 520 € | −22,93 bis +54,28 | 48 | 0 | 34 |
| 2022, nur 12 € bei 450 € | −22,92 bis +91,27 | 24 | 0 | 26 |

Jede Zeile enthält 128 Kombinationen mit je acht gepaarten Zufallsfolgen. Ein Mittel bezieht sich auf alle 720 synthetischen Ausgangspersonen und acht Folgen. Die dritte Spalte zählt negative Mittel, die vierte deren Teilmenge unter 64 Kombinationen ohne Zusatzrisiko. Die letzte Spalte zählt Fälle mit positiven und negativen Einzelstarts unabhängig vom Mittel. **Die Spannen sind weder empirische Unsicherheitsintervalle noch Grenzen der tatsächlichen Wirkung.** Auch 48 von 128 ist keine geschätzte Wahrscheinlichkeit. Mehrere Schalter können im selben Szenario wirkungslos sein.

[Prüfplan](robustheit.json) · [Monatsrechnung](robustpfade.py) · [Auswertung](robustheit.py) · [Interaktive Ansicht erzeugen](robustansicht.py) · [Tests](../../test_robustheit_lohn.py)

## 1. Was wir messen können

Das [ursprüngliche Protokoll L1](../../../forschung/p04/lohn.md) fragt nach dem laufenden nominalen Monatsbrutto aus **allen abhängigen Jobs** derselben ursprünglich Anspruchsberechtigten. Die Auswahl soll vor einem glaubwürdigen Reformsignal liegen. Fehlende Informationen über den Verbleib bleiben offen. Nachweislich kein abhängiger Job bedeutet null. Zwölf Vorperioden, Informationsstand, Ausnahmen und Vergleichsgruppe sind Teil des Prüfdesigns.

Die Simulation beantwortet eine engere Frage. Wie groß ist das mittlere Brutto **im modellierten Hauptjob** mit Eingriff abzüglich des Betrags ohne Eingriff, genau zwölf Monate nach Inkrafttreten? Beide Verläufe starten mit denselben Personen. Wer dann keinen modellierten Hauptjob hat, zählt mit null. Auch Aufsteiger und Betriebswechsler bleiben im Nenner. Der Wert ist ein einzelner Monat. Für Jahresverdienst, Nebentätigkeiten, verfügbares Haushaltseinkommen, Kaufkraft und Lebenszufriedenheit fehlen weitere Größen.

| Merkmal | Einführung | Oktoberstufe |
|---|---|---|
| Auswahl im Modell | Oktober 2013 unter 8,50 € | Juli 2022 ab 10,45 bis unter 12 € |
| Monat T und Ziel T+12 | Januar 2015 und Januar 2016 | Oktober 2022 und Oktober 2023 |
| Ohne Eingriff | Keine allgemeine Untergrenze, 450 € | Julischritt bleibt bei 10,45 €, 450 € |
| Modellierter Eingriff | 8,50 €, 450 € | 12 € und 520 €, zusätzlich beide einzeln |

[F1](../../f1/README.md) nennt Oktober 2013 als zu prüfenden Kandidaten. [F6](../../f6/README.md) setzt für den Reformpfad 2022 vorläufig bereits im Mai 2020 an. Im Juli 2022 war der Oktoberschritt bekannt. Eine frühere Reaktion kann also schon in der Auswahl stecken. Der Julischritt ist hier vorausgesetzt. Änderungen im Übergangsbereich, Ausnahmen und Bestandsschutz sind nicht nachgebaut. In beiden Jahren stammen 335 Vollzeit-, 113 Teilzeit- und 272 Minijobfälle aus denselben 1.584 synthetischen Ausgangsfällen. Eine Hochrechnung auf Deutschland wäre unbegründet.

Die Rückmeldung des FDZ bestätigt die Messlücke beim tatsächlichen monatlichen Abrechnungsbrutto. Betriebsverbleib, gemeldetes Entgelt über Beschäftigungszeiträume und Monatsabrechnungen über alle Arbeitgeber sind unterschiedliche Informationen. Die Analyse nutzt ausschließlich vorhandene öffentliche Tabellen und synthetische Fälle.

## 2. Welche früheren Ergebnisse Bestand haben

**Messung und Auswahl.** Die [Kalibrierung mit veröffentlichten Tabellen](../lohn2015/ruecktest/simulation/Kalibrierung.md) zeigt für eine bestimmte Gruppe umgewandelter Minijobs nach einem Jahr 90,4 % in Beschäftigung und 77,2 % im alten Betrieb. Ein Betriebsabgang darf daher nicht als Verdienstausfall verbucht werden. Die [synthetische Ausgangsgruppe](../lohn2015/ruecktest/simulation/Bevoelkerung.md) reproduziert 2014 wichtige SOEP-Mittelwerte, darunter 6,79 € je Stunde und 774,18 € Monatsbrutto gegenüber 775,23 €. Die gemeinsame Verteilung der späteren Löhne, Arbeitszeiten und Abgänge bleibt offen.

**Übertragung auf ein anderes Ereignis.** Die unveränderte [Gruppenregel B aus 2015](../lohn2022/Transfer.md) liefert im Oktober 2022 bei Verbleib im Betrieb +2,03 statt +4,54 Logpunkten für das Monatsbrutto. Sie überschätzt Lohnanstieg und Stundenkürzung. Der Vergleich zieht den Abstand Juni–September vom Abstand Juli–Oktober ab und vergleicht mit dem Nachbarband. Die [Tabelle B1 von Bossler, Chittka und Schank](https://docs.iza.org/dp17575.pdf#page=39) liefert dafür 100 × (0,0489 − 0,0035). Das ist die aussagekräftigste Warnung vor ungeprüfter Übertragung. Die späteren Fassungen kennen diese Zielwerte. Die drei Herbstfenster überlappen.

**Entwicklung bis P.1.** Die Tabelle fasst archivierte Rechnungen zusammen. Bei B bis F stehen die Profile Bonin und Burauel getrennt, danach die berichteten Profilmittel. B für 2022 verwendet die in C neu gerechnete Lohnskala. Die Beträge sind Euro am jeweiligen T+12. Frühe Fassungen halten Nebenjobs in beiden Welten gleich. Änderungen zwischen Zeilen können gleichzeitig neue Hintergrundpfade, Reaktionen und Auswahlregeln enthalten.

| Modell und wesentliche Änderung | 2015 | 2022 |
|---|---:|---:|
| [A und B](../lohn2015/ruecktest/simulation/Reaktionen.md) · A mit unplausiblen Einzelreaktionen, hier B nach Ausgangsform | 17,92 / 12,37 | 30,15 / 24,21 |
| [C](README.md) · Lücke im jeweiligen Job | 34,04 / 23,80 | 24,28 / 19,67 |
| [D](Tempo.md) · Geschwindigkeit | 28,58 / 19,98 | 32,15 / 26,05 |
| [E](Arbeitszeit.md) · zwei Stundenfaktoren, drei als Gegenprobe | 30,78 / 21,53 | 40,96 / 33,17 |
| [F](Wechsel.md) · Umwandlungen und Abgänge | 31,49 / 22,03 | 40,96 / 33,17 |
| [G](Normal.md) · reguläre Erwerbsübergänge | 25,57 | 36,89 |
| [H](Stundenneu.md) · Stunden auf neuen Pfaden | 23,91 | 36,70 |
| [I](Interaktion.md) · Stunden und Zusatzwechsel | 23,47 | 36,70 |
| [J](Teilzeit.md) · interne und externe Wechsel | 23,35 | 36,10 |
| [K](Lohnwechsel.md) · Ausgangslohn und Betriebswechsel | 22,33 | 34,80 |
| [L](Wachstum.md) · Lohnzuwächse im Betrieb | 35,58 | 38,30 |
| [M](Mobilitaet.md) · Auf- und Abstiege | 32,46 | 25,75 |
| [N](Trend.md) · eigener Trend 2022/23 | 32,46 | 52,41 |
| [O](Starrheit.md) · sinkende, gleiche und steigende Löhne | 26,75 | 32,60 |
| [P](Hoehe.md) · Höhe der Änderungen nach Ausgangslohn | 21,64 | 31,37 |

Die feiner modellierten Wechsel von I bis K änderten die Gesamtmittel wenig. Allein der Übergang M → N verdoppelte dagegen annähernd den 2022er Betrag. Mit halbierter Streuung ergab N 34,34 €. In P senkte eine alternative reguläre Lohnentwicklung das Ergebnis auf 23,28 € und **verbesserte zugleich** die Passung im Herbst 2022. Die mittlere absolute Abweichung fiel dort von 0,328 auf 0,200 Logpunkte. Der kurzfristige Vergleich entscheidet somit nicht über die Höhe nach einem Jahr. Von O zu P verschlechterte sich der gleich über beide Ereignisse gewichtete Fehler von 0,770 auf 0,885 Logpunkte.

**Warum die alte Richtung wenig bewies.** Die [kausale Prüfung](Kausalitaet.md) und das [Regelregister](Regelregister.md) zeigen die mechanische Abfolge in P. Die volle Lohnlücke hätte bei festen Stunden und Jobs 62,29 / 38,49 € ergeben. Nach zeitlicher Gewichtung blieben 37,73 / 36,77 €, nach Stundenreaktion 26,28 / 31,37 €, nach Deckel 21,94 / 31,37 € und nach Zusatzwechseln 21,64 / 31,37 €. 2022 waren zusätzliche Verluste im Hauptlauf ausgeschlossen. Diese Abfolge ist reihenfolgeabhängig.

**Verlauf ohne Reform.** [Q.1](Kern.md) zeigt, wie ein Jobverlust auch nach Wiedereinstieg fortwirken kann. Seine Beispielwerte +64,19 / +24,38 € verwenden illustrative Parameter. [Q.2](Basis.md) erreicht für die angelernten Einjahresübergänge mittlere absolute Fehler von 0,45 Prozentpunkten für die Beschäftigungsform und 0,54 für das Lohnband. Der zurückgehaltene Zweijahresvergleich verfehlt mit 10,08 Punkten die interne Fünf-Punkte-Marke in allen acht Starts.

[Q.3](Persistenz.md) senkt diesen Fehler auf 3,62 Punkte, verwendet nun aber zwei Zweijahreswerte zur Kalibrierung. Nach drei Jahren liegen unter den Beschäftigten 54,14 % im niedrigen Bereich gegenüber 66 % im Studienvergleich. Nach fünf Jahren unter den betrachteten Vollzeitfällen sind es 57,44 % gegenüber 74,80 %. Zeiträume, Schwellen und Auswahl unterscheiden sich. Der Abstand bleibt ein Warnsignal. Bei monatlicher bzw. jährlicher Neubewertung liegen nach fünf Jahren etwa 45 % der Beschäftigten unter 8,50 €, aber nur 1,30 bzw. 4,05 % der Ausgangsgruppe durchgehend über alle 60 Monate. Jahresstände lassen verschiedene Monatsgeschichten zu.

**Kausalität und Folgegrößen.** In der [Blindprobe](../lohn2015/ruecktest/simulation/Blindprobe.md) erzeugen +40 und −40 € identische Beobachtungen. Die [Vergleichsverfahren](../lohn2015/ruecktest/simulation/Robustheit.md) helfen bei beobachtbaren Ausfällen und zufälligen Messfehlern. [Gemeinsame Störungen](../lohn2015/ruecktest/simulation/Schocktest.md) können trotz ruhiger Vorperioden zu Fehlalarmen führen. Die getrennten [Haushalts-, Budget- und Zeitversuche](../lohn2015/ruecktest/simulation/Versuche.md) zeigen zusätzliche Schwellen bei Leistungen und Betreuung. Die [23 erklärten Budgetabweichungen](../lohn2015/ruecktest/simulation/Budgetursachen.md) betreffen eine angeglichene Diagnosevariante. Diese Versuche haben andere Daten und Zielgrößen. Für eine gemeinsame Hochrechnung fehlt die Verknüpfung.

## 3. Wie das neue Experiment die Modellteile verbindet

Q.2 und Q.3 enthalten keine eigene Reformreaktion. Für diesen Vergleich verbindet eine separate Monatsrechnung die regulären Übergänge mit den vorhandenen Verhaltensregeln. Vor T sind die Pfade identisch. Ab T erhält jeder Zweig eigene Zustände bei denselben äußeren Zufallszahlen je Person und Monat. Andere Status können dadurch zu verschiedenen Angeboten, Abgängen und Wiedereinstiegen führen. Die Uhr läuft 14 bzw. zwei Monate vor T und 13 Monate einschließlich T.

**Grenze des Gesamtvergleichs.** Die neue Rechnung deckt den Erwerbs- und Bruttoverlauf vom Start bis zum Ziel ab. Sie ersetzt die illustrativen Suchregeln aus Q.1 durch Q.2/Q.3. Innerhalb eines unveränderten Lohnbands bleibt der reguläre Satz konstant. Der N-Trend für 2022/23, die individuellen Lohnänderungen aus O/P, frühere Betriebswechselmodelle, gemeinsame Konjunkturschocks und das Haushaltsmodell laufen nicht parallel mit. Mehrere dieser Regeln beschreiben denselben Übergang widersprüchlich. Die früheren Resultate bleiben daher separate Strukturvergleiche. Eine durchgängige empirische Validierung aller Module liegt nicht vor.

| Schalter | Erste Stufe | Zweite Stufe |
|---|---|---|
| Regulärer Verlauf | Q.2, aktuelle Klasse | Q.3, zusätzlich Anfangs- und Betriebseintrittsklasse zu gleichen Gewichten |
| Umsetzung | D-Gewicht als fester individueller Zufallsschwellenwert | sofort bei jeder Lücke |
| Stunden | halbe P-Faktoren | doppelte P-Faktoren |
| Minijobdeckel | Überschreitung mit möglichem Statuswechsel | Stunden bei Lohnanhebung auf Grenze begrenzen |
| Zusatzwechsel | aus | Minijob oder Vollzeit zu Teilzeit bei erster wirksamer Lücke |
| Ausfall | kein Zusatz | einmalig 3,2 % bei erster wirksamer Lücke, alle Formen |
| Fortschreibung | eigener regulärer Lohn und reguläre Stunden | angehobener Satz und bezahlte Stunden wirken im Folgemonat weiter |

Der realisierte Status und Stunden nach Umwandlung wirken in beiden Stufen weiter. Das reguläre Angebot wird zunächst bei 450 € gebildet. Danach gelten Reformlohn und jeweilige Statusgrenze. Ein zusätzlicher Ausfall führt bei bestehendem Job in den Modellstatus arbeitslos, bei gescheitertem Einstieg bleibt der vorherige Außenstatus. Die weitere Rückkehr folgt demselben regulären Mechanismus. Ausfall und Zusatzwechsel belegen getrennte Enden desselben Zufallsloses.

Für Monat t ab null gilt 2015 der Anteil 1 − (1 − 0,0690768)^(t+1), 2022 konstant 0,95541024. Ein festes Personenlos übersetzt die Gewichte in einen Aktivierungszeitpunkt. Das ist eine neue Annahme. Bei wirksamer Anhebung auf m betragen die Stunden vor einem möglichen Deckel h × (w/m)^η. Für Vollzeit und Teilzeit gilt η = 0,31944 bzw. 0,11958, für Minijobs 0,05130 bzw. 0,27423, jeweils 2015 / 2022. Grundlage sind [D/E](arbeitszeit.json) und [P](Hoehe.md). Wirkungsgewicht und individuelle Befolgung sind empirisch verschieden.

Die Testwerte sind bewusst breite Eingriffe. [Vom Berge und Umkehrer, Tabelle 4](https://doku.iab.de/discussionpapers/2023/dp0823.pdf#page=22) berichten 1,28 Prozentpunkte für Vollzeit zu Teilzeit und 1,74 für Minijob zu regulär. [Bossler, Liang und Schank, Tabelle 8](https://ying-liang.com/pdf/Paper_MW_minijobs.pdf#page=13) berichten 0,037 für reguläre Beschäftigung und 0,032 für Nichtbeschäftigung je Einheit regionaler Betroffenheit. Bei 0,432 ergeben sich rund 1,60 und 1,38 Punkte. **Die Übertragung der unskalierten 3,7 % auf Minijobs, der 1,28 % auf Vollzeit und der 3,2 % auf alle Stellen beider Jahre ist ein Stresstest.** Diese Werte sind keine geschätzten individuellen Risiken. Dasselbe gilt für die Übertragung regulärer Übergänge von vor 2015 auf 2022.

Vor der Hauptrechnung wurden sieben zweistufige Faktoren, die Grenzvarianten, acht Starts und das strikte Vorzeichenkriterium festgelegt. Die Untersuchung ist eine interne Entwicklung mit bekannten historischen Befunden. Alle 2⁷ Kombinationen werden gleich gewichtet. Je Kombination gibt es 5.760 Verläufe pro Welt, keine 5.760 unabhängigen Menschen. Ein Vorzeichen gilt hier nur dann als robust, wenn es bei jeder Kombination und jedem Start strikt gleich bleibt. Die Zusatzdiagnosen in Abschnitt 6 werden separat gezählt.

## 4. Welche Annahmen die Ergebnisse bewegen

Jede Eurozahl ist der mittlere Unterschied beim Umschalten von der ersten auf die zweite Stufe bei sonst gleichen Einstellungen, gemittelt über 64 Paare. Der Prozentwert zeigt den Anteil an der Streuung der 128 Zellmittel, an dem der Faktor **einschließlich Wechselwirkungen** beteiligt ist. Er hängt von der Wahl der Stufen ab. Solche Anteile überschneiden sich.

| Faktor | 2015 in € | Anteil | 2022 Paket in € | Anteil | 2022 nur Lohn in € | Anteil |
|---|---:|---:|---:|---:|---:|---:|
| Q.2 → Q.3 | −10,78 | 22,3 % | −18,08 | 48,0 % | −18,86 | 29,4 % |
| Sofort statt Modelltempo | +4,61 | 13,8 % | +0,04 | 0,1 % | +0,66 | 0,1 % |
| Halber → doppelter Stundenfaktor | −38,79 | 70,1 % | −6,47 | 3,0 % | −9,97 | 4,4 % |
| Deckel aktiv | −8,00 | 3,2 % | 0,00 | 0,0 % | −32,35 | 39,0 % |
| Zusatzwechsel aktiv | −0,17 | <0,1 % | +2,90 | 0,5 % | +2,22 | 0,2 % |
| Zusatzrisiko 3,2 % | −10,28 | 5,1 % | −25,17 | 41,0 % | −25,34 | 23,6 % |
| Fortschreibung aktiv | −5,49 | 16,0 % | +10,85 | 34,6 % | +10,63 | 20,7 % |

**2015.** Der größere Stundenfaktor senkt das Mittel in jedem Paar um 18,76 bis 75,33 €. Alle 20 negativen Mittel liegen auf dieser Stufe. Die sofortige Umsetzung kann je nach anderen Regeln zwischen −39,07 und +37,04 € bewirken. Frühe Anhebung lässt mehr Zeit für höhere Löhne, aber auch für wiederholte Stundenanpassungen.

**2022.** Ohne Zusatzrisiko reichen die 64 Paketmittel von +2,11 bis +54,28 €, mit Zusatzrisiko von −22,93 bis +26,82 €. Die Ausfallannahme senkt alle 64 Mittel um 23,22 bis 27,45 €. Selbst ohne Zusatzrisiko kann der Einzelstart bis −6,64 € reichen. Bei 450 € dominiert zusätzlich der Deckel. Bei 520 € kann er im Hauptaufbau rechnerisch nicht binden, weil selbst 450 × 12 / 10,45 nur 516,75 € ergeben.

**Wichtigste Wechselwirkung.** Die folgende Tabelle mittelt die jeweils übrigen fünf Schalter. In Q.2 erhöht die Fortschreibung den ausgewiesenen Betrag, in Q.3 senkt sie ihn. Q.3 kann jemanden trotz angehobenen Lohns wegen der bisherigen Niedriglohnklasse wieder in eine niedrige Angebotsklasse zurückführen. Wird dann erneut gekürzt, kann sich die Stundenzahl über die Zeit vermindern.

| Hintergrund | 2015 ohne / mit Fortschreibung | 2022 Paket ohne / mit Fortschreibung |
|---|---:|---:|
| Q.2 | +18,83 / +29,60 € | +3,89 / +35,10 € |
| Q.3 | +24,31 / +2,56 € | +6,17 / −3,35 € |
| Unterschied der Fortschreibungseffekte | −32,52 € | −40,74 € |

Rechenweg der Varianzzerlegung für alle 127 nichtleeren Teilmengen S der sieben Schalter mit Codierung −1 und +1. Der Koeffizient ist der Mittelwert des Zellwerts multipliziert mit dem Produkt der Codes in S. Die Quadrate summieren sich zur Rastervarianz. Doppelte Einzelkoeffizienten ergeben die obigen Euroeffekte, vierfache Paarkoeffizienten die Differenzen der Differenzen. Die reinen Haupteffekte erklären zusammen 72,7 % bzw. 72,8 % der Streuung, reine Paarinteraktionen 24,1 % bzw. 27,1 %. Der Rest entfällt auf höhere Ordnungen. Beim reinen Lohnschritt 2022 sind es 82,8 % und 17,2 %. Das Verfahren beschreibt dieses ausgewogene Raster. Es schätzt keine Verteilung empirischer Parameter.

### Vorzeichen nach Zeit und Ausgangsform

| Zahl negativer Mittel von 128 | T | T+3 | T+6 | T+12 |
|---|---:|---:|---:|---:|
| 2015 | 0 | 2 | 16 | 20 |
| 2022 Paket | 32 | 40 | 46 | 48 |
| 2022 nur Lohn | 40 | 28 | 26 | 24 |

| Ausgangsform | 2015 Spanne in € | Negativ | 2022 Paket Spanne in € | Negativ |
|---|---:|---:|---:|---:|
| Vollzeit | −101,19 bis +86,28 | 43 | −47,59 bis +84,06 | 56 |
| Teilzeit | −30,67 bis +49,77 | 16 | −17,66 bis +39,42 | 48 |
| Minijob | −5,32 bis +72,51 | 2 | −1,08 bis +29,09 | 4 |

Für keine Ausgangsform ist das Vorzeichen durchgehend gesichert. Die kleinste Gruppe, Teilzeit, wechselt 2022 in 84 von 128 Zellen über die acht Starts das Vorzeichen. Bei der gesamten Gruppe sind 2015 in 94 Zellen alle Starts positiv und in 18 alle negativ. 2022 sind es 68 und 26. Über die 1.024 Zell-Start-Mittel je Reform reichen die Ergebnisse von −60,42 bis +82,08 € und von −43,92 bis +61,88 €. Diese Streuung erfasst Zufallsziehungen bei festen Personen. Ein neues Bevölkerungspanel, Schätzfehler der Studien und gemeinsame Schocks fehlen.

## 5. Ein durchgerechnetes Beispiel und seine Grenzen

Zur Orientierung verwenden wir Q.3, D-Tempo, einfache P-Faktoren, Deckel und Fortschreibung ohne zusätzlichen Ausfall oder Zusatzwechsel. Diese Konvention liegt zwischen den beiden Stundenstufen und wird separat gerechnet. Es gibt keine empirische Begründung, diesen Punkt als beste Schätzung zu wählen.

| Größe je Ausgangsperson | 2015 | 2022 Paket |
|---|---:|---:|
| Differenz T / T+3 / T+6 in € | +4,71 / +12,03 / +16,42 | +31,30 / +19,50 / +15,13 |
| Brutto ohne / mit Eingriff T+12 | 726,23 / 741,38 € | 1.120,88 / 1.129,78 € |
| **Differenz T+12** | **+15,15 €** | **+8,90 €** |
| Kleinster und größter Start | +9,79 bis +18,12 € | +2,13 bis +15,71 € |
| Monatsstunden | −3,29 | −0,80 |
| Anteil mit Hauptjob, Prozentpunkte | −0,16 | −0,03 |
| Positive / negative individuelle Differenzen | 19,93 / 8,18 % | 40,94 / 21,94 % |
| Beitrag mit Job in beiden Welten | +16,21 € | +9,12 € |
| Beitrag mit Job nur ohne Reform | −1,06 € | −0,22 € |
| Beitrag mit Job nur mit Reform | 0,00 € | 0,00 € |

Die Beiträge verwenden stets die ganze Ausgangsgruppe. Individuelle Differenzen beziehen sich auf die gewählte Paarung der Zufallszahlen. Aus zwei marginalen Verteilungen wäre der Anteil der Personen mit Verlust nicht eindeutig bestimmt. Auch ohne **zusätzlichen** Ausfall können sich reguläre Abgänge über unterschiedliche Beschäftigungsformen verschieben.

### Sensitivität des Beispiels bei unveränderten übrigen Regeln

| Änderung | 2015 | 2022 Paket |
|---|---:|---:|
| Q.2 statt Q.3 | +24,44 € | +46,79 € |
| Nur Anfangsprofil / nur Eintrittsprofil in Q.3 | +15,02 / +14,56 € | +8,10 / +9,47 € |
| Lohnprüfung im Betrieb jährlich | +20,76 € | +8,36 € |
| Weder Lohn noch Stunden fortschreiben | +26,38 € | +17,62 € |
| Nur Lohn / nur Stunden fortschreiben | +36,22 / −27,52 € | +15,06 / −21,38 € |
| Zusatzwechsel, dazu Ausfall nur bei Minijobs¹ | +14,60 € | +10,13 € |
| 30 % Ausfall nur bei erstmaliger wirksamer Lücke an einem Wiedereinstieg | +13,56 € | +7,97 € |
| Einheitliches η = 0 / 1 / 1,5 | +42,96 / −31,48 / −61,13 € | +17,60 / −38,23 / −63,41 € |

¹ Nur das Ausfallrisiko ist auf Minijobs begrenzt. Der Wechselschalter umfasst zusätzlich Vollzeit zu Teilzeit. Bei η = 1 bleibt das Brutto einer einzelnen unveränderten Stelle bei Anhebung vor weiteren Beschränkungen gleich. Der dynamische Verlauf kann dennoch Verluste zeigen. Nur Stunden fortzuschreiben erzeugt einen besonders problematischen Fall, weil dieselbe Lücke wiederholt auf bereits gekürzte Stunden treffen kann.

| Einmaliges Zusatzrisiko bei erster wirksamer Lücke | 0 % | 3,2 % | 5 % | 10 % | 15 % | 20 % | 30 % |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 in € | +15,15 | +8,18 | +4,17 | −8,67 | −21,76 | −35,81 | −56,98 |
| 2022 Paket in € | +8,90 | −14,53 | −25,20 | −58,53 | −95,56 | −132,56 | −204,56 |

Der erste beobachtete Vorzeichenwechsel liegt hier 2015 zwischen 5 und 10 %, 2022 zwischen 0 und 3,2 %. Eine genaue Schwelle lässt sich daraus nicht ableiten. 2022 stehen bei 3,2 % einem Beitrag von +7,79 € mit Job in beiden Welten −22,31 € aus einseitigem Stellenverlust gegenüber. Der Beschäftigungsabstand beträgt dann −1,72 Prozentpunkte. Ein einmaliges Risiko und der Beschäftigungsstand ein Jahr später sind verschiedene Größen.

**Startlöhne und Paket 2022.** Die Q-Ausgangsgruppe verdient im Schnitt 11,51 €. Die [alternative Abbildung](README.md) mit Exponent 2,472 übernimmt näherungsweise ein späteres Septembermittel von 11,17 € schon für Juli. Damit steigt das Beispiel von +8,90 auf +19,71 €, bei Q.2 von +46,79 auf +57,89 €. Die Änderung betrifft auch die zugehörigen Angebote und Minijobstunden.

Bei ursprünglicher Skala ergeben sich für Q.3 gegenüber 10,45 € / 450 € allein durch die neue Grenze −0,14 €, allein durch den Lohn +8,90 € und gemeinsam +8,90 €. Die Wechselwirkung beträgt vor Schlussrundung +0,13 € und reicht im Raster von −38,44 bis +1,68 €. Ohne Deckel wechseln bei 450 € einige Minijobs durch Überschreiten der Grenze in reguläre Formen mit anderen künftigen Stunden. Bei 520 € entfällt dieser Weg oft. So verschiebt die zusätzliche Grenze bei ausgeschaltetem Deckel das Ergebnis im Mittel um −31,89 €, mit Deckel um +0,45 €. Das ist ein Effekt der Status- und Stundenregeln. Eine kausale Bewertung der tatsächlichen Grenzanhebung wäre daraus nicht gerechtfertigt.

## 6. Gezielte Gegenproben nach Sichtung des ersten Rasters

Die folgenden drei weiteren Raster zu jeweils 128 Kombinationen prüfen auffällige Mechanismen. Die Hauptrechnung bleibt unverändert.

| Geänderte Regel | Spanne in € | Negative Mittel | Davon ohne Ausfall | Beispiel |
|---|---:|---:|---:|---:|
| 2015, höchstens eine fortwirkende elastische Kürzung je Betriebsphase | −17,22 bis +78,27 | 12 | 2 | +22,82 € |
| 2022 Paket, dieselbe Begrenzung | −16,76 bis +54,74 | 48 | 0 | +12,00 € |
| 2022 Paket, 520 € schon bei regulärer Angebotsbildung | −18,48 bis +61,22 | 42 | 0 | +14,11 € |

In der Beispielrechnung wurde die elastische Kürzungsregel in 9,90 % bzw. 37,36 % der Verläufe mindestens zweimal innerhalb derselben Betriebsphase ausgelöst. Die Einmalregel greift nur bei aktiver Fortschreibung. Nach einer Unterbrechung oder einem Betriebswechsel beginnt die Zählung neu. Der separate Minijobdeckel bleibt wirksam. Die Gegenprobe beseitigt 2015 sechs der acht negativen Mittel ohne Zusatzrisiko. Bei der Angebotsprobe 2022 ändern sechs Zellen das Vorzeichen. Keine der beiden Modellentscheidungen ist durch die bisherigen Stichtagstabellen festgelegt.

## 7. Wissenschaftliches Urteil und Konsequenz

1. **Beibehalten** würde ich die feste Ausgangsgruppe, die getrennten Pfade, den Vergleich nach Beschäftigungsform, die Zerlegung des Oktoberpakets und die ausdrückliche Unterscheidung zwischen Stichtag und durchgehender Beschäftigung. Damit lassen sich prüfbare Mechanismen formulieren.
2. **Offenlassen** würde ich den Eurobetrag und die Richtung für alle ursprünglich Betroffenen. Auch die Rangfolge der Reformen ist instabil. Q.2 und Q.3 drehen im Beispiel die Reihenfolge um. Alle drei längeren Vergleiche, der rückblickende Übertragungsversuch und die künstlichen Identifikationsproben sprechen gegen eine Prognosefreigabe.
3. **Die nächste Entscheidung sollte an einer prüfbaren Lücke hängen.** Für 2015 braucht es Evidenz, wie häufig Stunden beim selben Arbeitgeber nach einer ersten Kürzung nochmals fallen. Für 2022 braucht es den zusätzlichen Nettoverlust von Hauptjobs einschließlich Wiedereinstieg, getrennt von Betriebswechsel und Umklassifizierung. Daneben ist ein unabhängiger Ausgangslohnverlauf für 2022 entscheidend. Zunächst sollten vorhandene öffentliche Tabellen nur dann als neue Prüfung dienen, wenn Nenner, Zeitfenster und Vergleich zur fraglichen Regel passen und die Werte noch nicht zur Anpassung verwendet wurden.
4. **Stoppregel als Vorschlag.** Solange solche Vergleiche fehlen, die Modellstände einfrieren und gegensätzliche Szenarien gemeinsam berichten. Eine weitere Detailkalibrierung ist erst informativ, wenn ein vorab benannter, bisher ungenutzter Vergleich zwischen konkurrierenden Regeln entscheiden kann. Selbst dann bleibt für L1 die Lücke bei allen Jobs und dem glaubwürdigen Gegenverlauf bestehen.

## Reproduktion

Vom Projektstamm aus mit Python und NumPy starten. Ausgeführt mit Python 3.12 und NumPy 2.3.5 in einem Prozess. Die Offline-Ansicht liest nur die lokale Ergebnisdatei beim Erzeugen.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m pilot.pruefungen.lohnmodell.robustheit
python3 -B -m pilot.pruefungen.lohnmodell.robustansicht
python3 -B -m unittest pilot.test_robustheit_lohn
```

Unter `output/forschung/lohnkern/` enthält `Robustheit.json` Plan, Starts, Zellmittel, Beiträge, Interaktionen und Zusatzrechnungen. `Robustheit.csv` enthält die 384 Haupt- und 384 Diagnosezeilen. Schalter 0 und 1 folgen der Reihenfolge in Abschnitt 3, „stunden“ ist der Multiplikator, „ausfall“ ein Anteil. `Robustheit.html` filtert alle sechs Raster offline. Der Eintrag „52000“ je Hintergrund unter „kontrolle“ in der JSON-Datei verwendet den alten Stundenlohn. Geldbeträge sind vor der Anzeige ungerundet gemittelt.

**Kontrollen.** Für Start 11 wurden für alle 720 Personen beider Jahre über sämtliche Vor- und Folgemonate Status, Brutto, Lohn und Stunden gegen die bisherigen Einzelpfade in fünf Hintergrundvarianten geprüft. Die vollständig ausgeschaltete Reform reproduziert in der Rasterrechnung jeden Basiszustand. Die Tests prüfen außerdem eine direkte Lohnanhebung, konstantes Brutto bei η = 1 im ersten Monat für Vollzeit, Ausfall, Einmalregel, Reihenfolge, Zellzahl, Gruppenmittel und eine analytisch bekannte Varianzzerlegung. Die 191 bisherigen und sechs neuen technischen Tests bestanden. Das bestätigt die geprüften Rechenwege. Eine unabhängige fachliche Begutachtung steht aus.
