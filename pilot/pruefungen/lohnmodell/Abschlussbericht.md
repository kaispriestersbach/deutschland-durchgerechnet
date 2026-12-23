# Mindestlohn und Monatsverdienst

## Wissenschaftlicher Abschlussbericht

**Deutschland durchgerechnet · 23. Dezember 2026 · Modellstand Q.4**

Wie verändert sich das monatliche Brutto der ursprünglich Betroffenen ein Jahr nach einer Mindestlohnerhöhung? Wir untersuchen die Einführung von 8,50 € im Januar 2015 und die Anhebung auf 12 € im Oktober 2022. Für beide Ereignisse haben wir öffentlich zugängliche Tabellen und Studien mit einer Simulation synthetischer Erwerbsverläufe verbunden.

> **Ergebnis der Untersuchung.** Für vergleichbare fortbestehende Beschäftigungen gibt es Belege für steigende Stundenlöhne und sinkende Arbeitszeiten. Wie hoch der zusätzliche Monatsverdienst über alle Jobs der ursprünglichen Gruppe nach einem Jahr ausfiel, bleibt offen. Die verfügbaren Daten sichern auch die Richtung dieses Gesamteffekts nicht ab.

### Was Q.4 für den Hauptjob berechnet

| Reform | Beispiel T+12 | Spanne der Belastungsproben | Negative Mittel |
|---|---:|---:|---:|
| Januar 2015 | +22,82 € | −17,22 bis +79,46 € | 18 von 256 |
| Oktober 2022 | +17,17 € | −12,29 bis +61,70 € | 64 von 256 |

Die Beispiele setzen eine sofortige Stundenanpassung bei wirksamer Lohnanhebung voraus. Die Spannen umfassen vier Umsetzungsdauern und je 64 Kombinationen weiterer Annahmen. Die Szenarien sind ungewichtet und teils strukturell ähnlich. Die Häufigkeiten haben keine Wahrscheinlichkeitsinterpretation.

### Was wir gelernt haben

**Der Gegenverlauf entscheidet mit.** Je schneller niedrige Löhne ohne Reform aufholen, desto kleiner kann die zusätzliche Wirkung der Lohnuntergrenze ausfallen. Die Langfristvergleiche zeigen, dass das Modell Niedriglohnphasen noch unzureichend abbildet.

**Der Nenner verändert die Frage.** Ein höherer Verdienst beim selben Arbeitgeber kann mit Verlusten nach Stellenwechseln oder Beschäftigungsunterbrechungen einhergehen. Eine Auswertung der Verbleibenden allein verfehlt die Ausgangsfrage.

**Abschlussentscheidung.** Q.4 ist eingefroren. Die Modellphase endet mit einer bedingten Szenarienrechnung. Eine Freigabe für Wirkungsprognosen, politische Ranglisten oder Hochrechnungen auf Deutschland liegt nicht vor.

## Forschungsfrage und Messung

### Der ursprünglich vereinbarte Maßstab

Das [Protokoll L1](../../../forschung/p04/lohn.md) definiert die Gruppe vor dem frühesten glaubwürdigen öffentlichen Signal der Reform. Jede Person mit mindestens einem anspruchsberechtigten Job unter der künftigen Schwelle zählt einmal. Die Zuordnung bleibt auch bei Aufstieg, Wechsel oder Austritt bestehen.

Der Zielwert ist die mittlere Differenz aus dem Verdienst mit und ohne zusätzlichen gesetzlichen Schritt im Monat T+12. T bezeichnet den ersten Geltungsmonat. Für jede Person wird das laufende nominale Brutto aller abhängigen Jobs im Verdienstmonat summiert, einschließlich zuordenbarer Zuschläge und bezahlter Mehrarbeit. Einmalzahlungen und Transfers bleiben außen vor.

**Null oder fehlend?** Wer nachweislich keinen abhängigen Verdienst hat, geht mit null ein. Ein unbekannter Verbleib bleibt eine Datenlücke. Bei drei Personen mit 1.500 €, 0 € und einem unbekannten Betrag lässt sich der gesuchte Mittelwert nicht bestimmen.

### Was die Simulation davon abdeckt

| Merkmal | Einführung 2015 | Oktoberstufe 2022 |
|---|---|---|
| Auswahl im Modell | Oktober 2013, unter 8,50 € | Juli 2022, 10,45 bis unter 12 € |
| Reformmonat und Ziel | Januar 2015 und Januar 2016 | Oktober 2022 und Oktober 2023 |
| Ohne Eingriff | Keine allgemeine Untergrenze, 450 € | Juliwert 10,45 € und 450 € |
| Mit Eingriff | 8,50 € und 450 € | 12 € und 520 € |
| Simulierte Monate vor T nach Auswahl | 14 | 2 |

Q.4 berechnet ausschließlich das Brutto eines modellierten Hauptjobs. Ohne diesen Job zählt null. Es gibt keine gesonderten Abrechnungen für Nebenjobs, Überstunden oder rückwirkende Korrekturen. Der Monatswert im Zielmonat ist vom kumulierten Mehrverdienst im ersten Jahr zu unterscheiden.

### Der zeitliche Vorbehalt

Für 2015 ist der Auswahlmonat ein Kandidat. Für 2022 war der Oktoberschritt im Juli schon bekannt. Der Prüfplan F6 setzt ein mögliches frühes Signal bereits im Mai 2020 an. Vorwegnahmen können daher die Zusammensetzung und die Ausgangslöhne verändern. Simulierte Vorperioden ersetzen die in L1 verlangten zwölf beobachteten Monate bis zum Informationsschluss nicht.

Die Ausnahmen vom Mindestlohn, tarifliche Sonderwege, der Übergangsbereich und Bestandsschutz sind nur unvollständig erfasst. Zum Prüfdesign siehe [F1](../../f1/README.md) und [F6](../../f6/README.md).

## Die empirische Grundlage

### Von öffentlichen Tabellen zur Ausgangsgruppe

Ausgangspunkt sind 1.584 synthetische Hauptjobs. Unter der ersten Schwelle liegen 720 Personen, davon 335 in Vollzeit, 113 in Teilzeit und 272 in geringfügiger Beschäftigung. Weitere 864 liegen im Nachbarband. Die Konstruktion orientiert sich am SOEP-Querschnitt für 2014 bei Bonin et al. [1]. Für 2022 wird diese Struktur auf neue Lohnbänder übertragen. Ein repräsentativer zweiter Querschnitt fehlt.

| Unter 8,50 € im Hauptjob | SOEP 2014 | Synthetische Gruppe |
|---|---:|---:|
| Vollzeit / Teilzeit / geringfügig | 46,5 / 15,6 / 37,8 % | 46,53 / 15,69 / 37,78 % |
| Stundenlohn einschließlich laufender Zulagen | 6,79 € | 6,79 € |
| Wochenstunden | 26,12 | 26,14 |
| Monatsbrutto | 775,23 € | 774,18 € |

Die Annäherung an ausgewählte Mittelwerte ist ein Kalibrierungserfolg. Identische Mittelwerte lassen unterschiedliche Verteilungen von Stunden, Löhnen und Abgangsrisiken zu. Auch die Rundung auf Fallzahlen führt zu kleinen Abweichungen. Die synthetische Gruppe enthält keine beobachteten Personenakten.

### Was die Beschäftigungsstatistik belegt

Der IAB-Arbeitsmarktspiegel [2] verfolgt unter anderem Personen, die im Januar 2015 nach mindestens drei Monaten ausschließlicher Minijobbeschäftigung in ausschließlich sozialversicherungspflichtige Beschäftigung wechselten. Nach zwölf Monaten waren 90,4 % beschäftigt und 77,2 % im Ausgangsbetrieb. Die Differenz von 13,2 Prozentpunkten zeigt, wie viel eine alleinige Betrachtung des Betriebs übersehen kann. Diese Teilgruppe ist enger als die L1-Kohorte.

### Wo die Daten enden

Die Auskunft des FDZ der BA im IAB bestätigt die zentrale Messlücke. Die dort betrachteten administrativen Daten beruhen auf Meldungen für Beschäftigungszeiträume. Daraus lässt sich die tatsächliche Lohnabrechnung jedes einzelnen Monats nicht vollständig rekonstruieren. Eine Verteilung des gemeldeten Entgelts über Tage kann gerade den Zeitpunkt einer Anpassung verdecken.

Die Untersuchung nutzt frei zugängliche Studien, Tabellen und synthetische Fälle. Ein Zugang zu individuellen Abrechnungsdaten oder eine externe Auftragsauswertung lag nicht vor. Die [Ausgangsgruppenprüfung](../lohn2015/ruecktest/simulation/Bevoelkerung.md) und der [Quotenvergleich](../lohn2015/ruecktest/simulation/Kalibrierung.md) dokumentieren die Abgrenzungen.

## Der Test an einer zweiten Reform

### Was der unveränderte Transfer gezeigt hat

Die für 2015 entwickelte Gruppenregel B wurde vor der Anpassung an die Oktoberstufe auf 2022 übertragen. Der Vergleich nutzt die monatliche Verdiensterhebung aus Bossler, Chittka und Schank [3]. Er betrifft Jobs, die an beiden Enden eines Zeitfensters beim gleichen Arbeitgeber beobachtet werden. Der öffentliche Sektor ist in dieser Auswertung ausgeschlossen.

| Oktober 2022, in Logpunkten | Studie | Regel B, Profil Bonin | Fehler |
|---|---:|---:|---:|
| Stundenlohn | +5,65 | +8,71 | +3,06 |
| Bezahlte Zeit | −1,11 | −6,67 | −5,56 |
| Monatsbrutto | +4,54 | +2,03 | −2,51 |

Die Studie vergleicht das Lohnband 10,45 bis 11,99 € mit 12,00 bis 12,99 €. Vom Wachstumsabstand Juli bis Oktober wird der vorherige Abstand Juni bis September abgezogen. Für das Brutto ergibt Tabelle B1 der Arbeitsfassung 100 × (0,0489 − 0,0035) = 4,54 Logpunkte. Das entspricht ungefähr 4,6 %. Der Modellwert entspricht rund 2,1 %. Das zweite Profil nach Burauel liefert ebenfalls 2,03 Logpunkte beim Brutto.

> **Der Transfer scheiterte.** Regel B überschätzte sowohl den Anstieg des Stundenlohns als auch die Verringerung der Arbeitszeit. Die überschätzte Stundenreaktion überwog. Die spätere Entwicklung kannte diese Vergleichswerte bereits.

### Warum dieses Ergebnis Q.4 nicht validiert

Die Vergleichsgruppe wird je Fenster im jeweiligen Startmonat gebildet. Die drei Herbstfenster enthalten alle den Oktoberschritt. Sie zeigen keine drei voneinander unabhängigen Kürzungsereignisse. Die Differenz im Betriebsverbleib beträgt im Oktober −1,33 Prozentpunkte gegenüber null in B. Die Autoren bewerten das Muster über die Monate als wenig stabil.

Der [Transferbericht](../lohn2022/Transfer.md) prüft eine kurzfristige relative Veränderung. Q.4 berechnet dagegen eine Eurodifferenz nach zwölf Monaten für die ganze Ausgangsgruppe. Auch eine perfekte Übereinstimmung beim kurzen Fenster würde spätere Abgänge, Rückkehr und Nebenjobs offenlassen.

Für 2015 unterscheiden sich die Studienfenster, Stundenkonzepte und Vergleichsgruppen ebenfalls [1, 4, 5]. Die Befunde rechtfertigen getrennte Modellvarianten. Eine einheitliche individuelle Anpassungsgeschwindigkeit folgt daraus nicht.

## Was die Modellgenerationen gelehrt haben

Die Werte bezeichnen zusätzliche Euro im Monat T+12. Bis F stehen die Profile Bonin und Burauel nebeneinander, ab G die damaligen Profilmittel. B für 2022 verwendet die in C neu gerechnete Lohnskala. Zwischen den Zeilen ändern sich teils mehrere Annahmen. Die Reihe dokumentiert die Entwicklung und erlaubt keine Rangfolge der Modellgüte.

| Stand und Schwerpunkt | 2015 | 2022 |
|---|---:|---:|
| A verworfen, B nach Ausgangsform | 17,92 / 12,37 | 30,15 / 24,21 |
| C · Lohnlücke des jeweiligen Jobs | 34,04 / 23,80 | 24,28 / 19,67 |
| D · Geschwindigkeit der Lohnreaktion | 28,58 / 19,98 | 32,15 / 26,05 |
| E · Stunden nach Beschäftigungsform | 30,78 / 21,53 | 40,96 / 33,17 |
| F · Umwandlungen und Abgänge | 31,49 / 22,03 | 40,96 / 33,17 |
| G · Reguläre Erwerbsübergänge | 25,57 | 36,89 |
| H · Stunden auf neuen Pfaden | 23,91 | 36,70 |
| I · Wechsel und Arbeitszeit zusammen | 23,47 | 36,70 |
| J · Interne und externe Formwechsel | 23,35 | 36,10 |
| K · Wechsel nach Lohn und Arbeitgeber | 22,33 | 34,80 |
| L · Individuelle Lohnsteigerungen im Betrieb | 35,58 | 38,30 |
| M · Lohnaufstieg und Lohnabstieg | 32,46 | 25,75 |
| N · Eigener Lohntrend 2022/23 | 32,46 | 52,41 |
| O · Sinkende, konstante und steigende Löhne | 26,75 | 32,60 |
| P · Höhe der Änderungen nach Ausgangslohn | 21,64 | 31,37 |

### Drei Gründe für den Wechsel der Modellarchitektur

**Einzelverläufe.** A erzeugte unplausible Einzelreaktionen. In P betrug die mittlere Erhöhung bei den simulierten Lohnsteigerungen im frühen unteren Band 32,83 %. Bei 7,24 % dieser Erhöhungen verdoppelte sich der Lohn mindestens. Das Modell konzentrierte die Anpassung an Gruppenmittel auf zu wenige Fälle.

**Gegenwelt.** Von M zu N sank der Verdienst ohne Reform 2022 stärker als der Verdienst mit Reform. Deshalb stieg die Differenz. In O sanken im unteren Band des gleichen Betriebs im 2022er Vergleich rund 17 % der Löhne, rund 6 % blieben gleich. Das sind simulierte Anteile auf Grundlage historischer Verteilungen [10].

**Rückwirkung.** P legte Reformreaktionen auf gemeinsame Hintergrundpfade. Die Folgen eines Abgangs setzten sich unzureichend fort. 2022 waren zusätzliche Verluste im Hauptlauf ausgeschlossen. Die [kausale Prüfung](Kausalitaet.md) und die [Zwischenbilanz](Zwischenbilanz.md) begründen daher den Wechsel zu getrennten Verläufen.

## Wie tragfähig ist der Verlauf ohne Reform?

Q.1 trennt die beiden Erwerbsverläufe. Seine illustrativen Reformwerte von +64,19 und +24,38 € dienten der Funktionsprüfung. Q.2 und Q.3 untersuchen zunächst ausschließlich den Verlauf ohne Reform. Erst die Zwischenbilanz verbindet diese Basis wieder mit Reformreaktionen.

### Anpassung und zurückgehaltene Vergleiche

| Mittlerer absoluter Fehler in Prozentpunkten | Q.1 | Q.2 | Q.3 |
|---|---:|---:|---:|
| Beschäftigungsform nach einem Jahr | 7,52 | 0,45 | 0,44 |
| Lohnklasse nach einem Jahr | 17,71 | 0,54 | 0,38 |
| Lohnklasse nach zwei Jahren | 15,40 | 10,08 | 3,62 |

Q.2 kalibriert die Einjahreswerte aus SOEP-Tabellen [1, 6]. Der zunächst zurückgehaltene Zweijahresvergleich verfehlt in allen acht Zufallsfolgen die interne Orientierung von fünf Prozentpunkten. In Q.3 gehen zwei Zweijahreswerte direkt in die Anpassung ein. Die Verbesserung auf 3,62 Punkte ist deshalb eine Anpassungskontrolle. Jede Tabellenzelle zählt gleich. Der Grenzwert ist keine statistische Signifikanzschwelle.

### Längere Zeiträume bleiben problematisch

| Anteile am jeweiligen Stichtag | Studie | Q.2 | Q.3 |
|---|---:|---:|---:|
| Drei Jahre, beschäftigt unter allen Ausgangsfällen | 76,00 % | 68,36 % | 68,36 % |
| Davon niedrig bezahlt | 66,00 % | 34,86 % | 54,14 % |
| Fünf Jahre, Vollzeit unter doppelt Ausgewählten | 60,31 % | 55,07 % | 55,40 % |
| Davon mit niedrigem Verdienst | 74,80 % | 37,71 % | 57,44 % |

Das DIW [7] untersucht 2010 bis 2013 mit einer beweglichen relativen Schwelle. Mosthaf et al. [8] betrachten niedrig bezahlte Vollzeitbeschäftigte von 1998 und 1999 erneut im Jahr 2003. Das Modell nähert die Schwellen mit 9,15 bzw. 9,30 € je Stunde und im zweiten Vergleich mit 1.472,20 € im Monat an. Abweichende Jahre, Stichproben und Schwellen begrenzen die Aussagekraft.

**Stichtag und Dauer.** In einem eigenen Versuch mit fester Grenze liegen nach fünf Jahren 45,16 % der Beschäftigten unter 8,50 €. Nur 1,30 % der gesamten unteren Startgruppe bleiben durchgehend darunter. Bei jährlicher Lohnprüfung sind es 45,31 und 4,05 %. Ähnliche Endstände lassen sehr verschiedene Monatsgeschichten zu. Details stehen in [Basis](Basis.md) und [Persistenz](Persistenz.md).

## Was in Q.4 tatsächlich berechnet wird

### Die gemeinsame Ausgangslage

Jeder der 720 Fälle erhält acht Zufallsfolgen. Die beiden Vergleichswelten nutzen je Person und Monat dieselben äußeren Zufallszahlen. Ab T entwickeln sich Beschäftigung, Lohn und Zeit getrennt. Damit kann eine andere Beschäftigungsform bereits im nächsten Monat zu einer anderen Verlaufsgeschichte führen. Die 5.760 Verläufe je Welt sind Wiederholungen derselben synthetischen Ausgangsfälle.

**Beschäftigung.** Aus acht Erwerbszuständen und drei Lohnklassen werden monatliche Übergänge abgeleitet. Q.2 bildet die Jahresmatrizen über zwölf Schritte nach. Die Monatsfolge ist damit nicht eindeutig bestimmt. Die externe Wechselrate stammt aus 3.772 freiwilligen Wechseln bei 56.483 Beobachtungen [9]. Ihre Anwendung auch auf Minijobs und beide Reformjahre ist eine Näherung.

**Lohn.** In Q.3 zählen das persönliche Startband und das Eintrittsband im aktuellen Betrieb jeweils zur Hälfte. Die Gewichte sind gesetzt. Bei unveränderter Klasse bleibt der reguläre Lohn grundsätzlich konstant. Die frühen Bandgrenzen 8,50 und 10 € werden für 2022 auf 12 und 13 € abgebildet. Der offene obere Bereich wird für Ziehungen auf eine Breite von zwei Euro begrenzt.

### Die Reaktion auf die Reform

Die Anhebung greift bei einem zu niedrigen Angebot, sobald das individuelle Los unter dem zeitabhängigen Gewicht liegt. Im Monat j ab T gilt 2015 das Gewicht 1 − (1 − 0,0690768)^(j+1), 2022 konstant 0,95541024. Die Verwendung von Gruppenbefunden als individuelle Auslöseregel ist eine Annahme.

Für angebotene Monatsstunden h, Ausgangslohn w und neue Schwelle m gilt bei der ersten wirksamen Lücke der Kürzungsbedarf D = h × [1 − (w/m)^η]. Der Faktor η stammt aus P. Die Interpretation als endgültiges Ziel ist neu.

| Stundenfaktor | 2015 | 2022 |
|---|---:|---:|
| Vollzeit und Teilzeit | 0,31944 | 0,11958 |
| Minijobs | 0,05130 | 0,27423 |

**Was entfällt.** Der eigene N-Trend für 2022/23, die individuellen Änderungsverteilungen aus O/P, frühere separate Wechselmodelle, gemeinsame Konjunkturschocks und die Haushaltsrechnung sind keine parallelen Bestandteile von Q.4. Ihre Regeln überlagern sich zum Teil. Die älteren Rechnungen dokumentieren alternative Annahmen. Siehe [Monatsrechnung](robustpfade.py) und [Stufenregel](stufen.py).

## Ein Kürzungsplan, mehrere Schritte

Ein wiederholt zu niedriges fiktives Lohnangebot konnte in der früheren Regel dieselbe Arbeitszeit mehrfach verkürzen. Bei den erneuten Auslösungen im untersuchten Ausgangsbetrieb stieg der tatsächlich gezahlte Stundensatz im Modell kein weiteres Mal. Das war der Anlass, Bedarf und Umsetzung zu trennen.

### Was die Studien zur Wiederholung sagen

Betriebsbefragungen [11, 12] berichten 2015 für 18 % der betroffenen Betriebe eine Kürzung oder Arbeitsverdichtung und 2022 für 15,1 % bereits reduzierte Arbeitszeiten. Fragestellung und Zeitraum unterscheiden sich. Aus diesen Betriebsanteilen folgt keine Personenquote. Jahresmittel und überlappende Monatsfenster liefern ebenfalls keine Zählung getrennter Arbeitgeberentscheidungen [1, 3].

**Regel in Q.4.** Pro Reform und durchgehender Betriebsphase wird höchstens ein Bedarf angesetzt. Die Umsetzung dauert ab der ersten wirksamen Anhebung einen, drei, sechs oder zwölf Monate. Frühere Kürzungen und die Wirkung des Minijobdeckels werden auf das Ziel angerechnet. Bei regulärem internem Formwechsel verfällt der Rest. Ein Betriebswechsel oder eine Unterbrechung erlaubt einen neuen Plan. Alle vier Dauern sind Szenarien.

**Beispiel.** Bei 108 Stunden und einem Lohnanstieg von 11 auf 12 € ergibt ein reiner Rechentest mit η = 1 eine Kürzung um neun Stunden. Drei Schritte führen zu 105, 102 und 99 Stunden. Sinkt das Angebot im zweiten Monat bereits auf 100 Stunden, verläuft die Anpassung über 105, 100 und 99.

### Warum Ereigniszahlen irreführen können

| Mindestens zwei Ereignisse bis T+12 | 2015 sofort | 2015 in 3 M. | 2022 sofort | 2022 in 3 M. |
|---|---:|---:|---:|---:|
| Stunden sinken, alle Ursachen | 4,80 % | 40,08 % | 9,16 % | 87,74 % |
| Stunden sinken bei Kürzungsrate | 0 % | 38,38 % | 0 % | 86,79 % |
| Dabei jeweils mindestens eine Stunde | 0 % | 25,47 % | 0 % | 0 % |

Gezählt wird bis zum ersten Wechsel oder Abgang im Ausgangsbetrieb. Der Nenner bleibt bei 2.874 bzw. 4.967 Verläufen mit Job unter der Schwelle unmittelbar vor T. 2022 zählen bei dreimonatiger Umsetzung 4.311 Verläufe mit mindestens zwei sichtbaren Rückgängen bei einer Rate. Keiner erreicht zweimal eine volle Monatsstunde. Aus einem einzigen Plan entstehen viele kleine Bewegungen. Die tatsächliche Häufigkeit bleibt offen. Siehe [Studienauswertung](Wiederholung.md).

## Ergebnisse für beide Reformen

### Monatsbrutto der gesamten Ausgangsgruppe

Die Referenz nutzt Q.3, das bisherige Lohntempo, eine sofortige Stundenanpassung, den Minijobdeckel und keine zusätzlichen reformbedingten Wechsel oder Ausfälle. Reguläre Übergänge bleiben aktiv. Die Einmonatsvariante dient als einfachster Vergleich. Ihre empirische Überlegenheit ist offen.

| Monatsbrutto je Person | Januar 2016 | Oktober 2023 |
|---|---:|---:|
| Ohne Eingriff | 726,23 € | 1.120,88 € |
| Mit Eingriff | 749,05 € | 1.138,05 € |
| Mittlerer Unterschied | +22,82 € | +17,17 € |
| Mittlere Differenz der Monatsstunden | −2,40 | −0,15 |
| Differenz des Hauptjobanteils in Prozentpunkten | −0,14 | −0,03 |

Beträge werden vor Rundung verglichen. Auch ohne gesondertes Ausfallrisiko können abweichende Statuszuordnungen die spätere Beschäftigung verändern.

### Verteilung nach ursprünglicher Beschäftigungsform

| T+12 | Vollzeit (335) | Teilzeit (113) | Minijob (272) | Brutto niedriger | Brutto höher |
|---|---:|---:|---:|---:|---:|
| 2015 | +30,39 € | +19,54 € | +14,87 € | 6,18 % | 21,88 % |
| 2022 | +15,97 € | +11,03 € | +21,21 € | 16,96 % | 51,79 % |

Die letzten beiden Spalten beziehen sich auf alle 5.760 Verläufe der jeweiligen Reform. Die übrigen Fälle haben im Zielmonat dasselbe Brutto in beiden Welten. Die Prozentanteile beschreiben die Zuordnung innerhalb der Simulation. Sie messen keine beobachteten individuellen Gewinne oder Verluste.

### Warum sich der Wert für 2022 fast verdoppelte

Die frühere Referenz der Zwischenbilanz ergab +15,15 und +8,90 €. Mit einmaligem Bedarf bei unveränderter Angebotsbildung waren es +22,82 und +12,00 €. Der alte Deckel begrenzte fortgeführte Minijobs bei 12 € je Stunde teils auf 37,5 Stunden. Q.4 lässt beim Angebot bis zu 43,33 Stunden zu. Diese Korrektur erhöht das Oktoberergebnis in dieser Reihenfolge um weitere 5,18 €.

Die wirtschaftlichen Eingriffe lassen sich separat einschalten. Gegenüber 10,45 € und 450 € ergeben sich +12,02 € für den Lohnschritt allein, +4,60 € für die Grenze allein und +0,55 € für ihr Zusammenwirken. Das ergibt zusammen +17,17 €. Die isolierte Reform der Grenze und die Korrektur des Modellfehlers beantworten verschiedene Fragen.

## Wann die Anpassung sichtbar wird

Die Stundenanpassung beginnt für jede Person mit ihrer ersten wirksamen Lohnanhebung. Die Zeit bis dahin hängt vom Modell des Lohnverlaufs ab. „Sofort“ bedeutet daher nicht zwingend im Reformmonat.

| Reform und Dauer | T | T+3 | T+6 | T+12 | Erste 12 Monate |
|---|---:|---:|---:|---:|---:|
| 2015 sofort | +4,71 € | +12,88 € | +19,33 € | +22,82 € | +190,78 € |
| 2015 in 3 Monaten | +6,33 € | +14,75 € | +21,34 € | +24,63 € | +212,36 € |
| 2015 in 6 Monaten | +6,73 € | +17,26 € | +24,05 € | +27,31 € | +238,69 € |
| 2015 in 12 Monaten | +6,93 € | +18,93 € | +27,69 € | +31,53 € | +271,48 € |
| 2022 sofort | +32,14 € | +25,13 € | +21,94 € | +17,17 € | +278,42 € |
| 2022 in 3 Monaten | +35,85 € | +25,20 € | +21,98 € | +17,22 € | +284,49 € |
| 2022 in 6 Monaten | +36,77 € | +26,92 € | +22,07 € | +17,29 € | +292,94 € |
| 2022 in 12 Monaten | +37,24 € | +28,60 € | +24,01 € | +17,43 € | +307,75 € |

Die letzte Spalte summiert T bis einschließlich T+11. Alle vorherigen Spalten zeigen einzelne Monate. Die Kurven in der PDF-Fassung beruhen auf den gespeicherten Monatswerten der Referenz und der Zwölfmonatsvariante.

<!-- monatsgrafik -->

### Warum die Geschwindigkeit 2015 stärker wirkt

2015 beginnen 219 von 1.888 Kürzungsplänen im Januar (11,6 %). Für die Oktoberstufe sind es 4.452 von 4.952 (89,9 %). Bei zwölf Schritten sind am Stichtag noch 1.175 bzw. 353 Pläne offen. Ein Teil der offenen Kürzungen entfällt außerdem bei Wechseln.

Die Streckung von einem auf zwölf Monate verändert den Monatswert für 2015 um +8,70 € und für 2022 um +0,25 €. Dieser Unterschied hängt auch davon ab, wann die Beobachtung endet. Aus dem größeren Betrag zum Stichtag folgt kein dauerhafter Vorteil. [Monatsprofile und Kontrollrechnungen](Stufen.md)

## Sensitivität und Robustheit

### Prüfdesign

Pro Reform und Dauer kreuzen wir sechs Faktoren mit je zwei Stufen. Das ergibt 64 Kombinationen und insgesamt 512 Belastungsvarianten. Beide Welten schreiben Löhne und Stunden fort. Die einfachen Referenzbeispiele liegen außerhalb dieses Rasters. 30 ergänzende Vergleichsrechnungen einschließlich früherer Regeln ergeben zusammen 542 Zeilen.

| Faktor | Geprüfte Alternativen |
|---|---|
| Regulärer Verlauf | Q.2 oder Q.3 mit Lohnvorgeschichte |
| Lohnaktivierung | Bisheriges Tempo oder sofort |
| Stärke der Stundenreaktion | Halber oder doppelter Faktor |
| Zusätzlicher Minijobdeckel | Aus oder ein |
| Zusätzlicher Wechsel | Aus oder 1,28 % Vollzeit in Teilzeit und 3,7 % Minijob in Teilzeit |
| Zusätzliches Ausfallrisiko | Null oder einmalig 3,2 % bei erster wirksamer Lücke |

Die übertragenen Wechsel- und Ausfallwerte dienen als Belastungsannahmen [13, 14]. Die zugrunde liegenden Schätzungen beziehen sich auf andere Gruppen oder regionale Betroffenheit. Sie liefern keine individuellen Wahrscheinlichkeiten für beide Ereignisse.

### Wann sich das Vorzeichen ändert

| Dauer | Spanne 2015 in € | Negativ von 64 | Spanne 2022 in € | Negativ von 64 |
|---|---:|---:|---:|---:|
| Sofort | −17,22 bis +78,27 | 8 | −12,29 bis +61,66 | 16 |
| 3 Monate | −15,80 bis +78,79 | 4 | −12,18 bis +61,67 | 16 |
| 6 Monate | −12,71 bis +78,78 | 4 | −12,04 bis +61,68 | 16 |
| 12 Monate | −6,81 bis +79,46 | 2 | −11,69 bis +61,70 | 16 |

2015 sind ohne zusätzliches Risiko zwei Mittel negativ. Beide setzen Q.3, sofortige Lohn- und Stundenanpassung, den doppelten Stundenfaktor und den Deckel voraus. 2022 sind bei jeder Dauer genau die 16 Kombinationen aus Q.3 und Zusatzrisiko negativ. Bei sofortiger Anpassung kippt das Vorzeichen schon zwischen den Zufallsfolgen in neun bzw. zehn der 64 Zellen.

Die [frühere Zwischenbilanz](Zwischenbilanz.md) enthielt zusätzlich Varianten ohne Fortschreibung. Dort waren 20 und 48 von jeweils 128 Mitteln negativ. Die Anteile sind wegen der veränderten Auswahl nicht direkt vergleichbar. Über alle Kombinationen und Starts ist die Richtung in keinem Jahr robust. Die Spannen sind keine Konfidenzintervalle.

## Grenzen der kausalen Interpretation

### Warum die Gegenwelt unbeobachtet bleibt

Die Simulation hält die Ausgangspersonen fest und erlaubt zwei Pfade. Die reale Entwicklung derselben Person ohne Reform ist unbeobachtbar. Gleiche Zufallszahlen machen Modellunterschiede leichter nachvollziehbar. Sie liefern keine Evidenz dafür, dass der angenommene Gegenverlauf zutrifft.

**Selektion und Zeit.** Eine Reform kann beeinflussen, wer im Betrieb bleibt, den Arbeitgeber wechselt oder aus der Beschäftigung ausscheidet. Die Gruppe der Verbleibenden kann dadurch zwischen den Welten unterschiedlich zusammengesetzt sein. Schon vor Inkrafttreten können Lohnanpassungen auftreten. Auch Löhne knapp oberhalb der Schwelle können mitreagieren.

**Messung und Abhängigkeit.** Ein aus Verdienst und gemeldeten Stunden abgeleiteter Stundenlohn kann wegen einer fehlerhaften Stundenangabe zugleich die Auswahl und die gemessene Veränderung verzerren. Im Dreijahresversuch verschiebt ein angenommener Stundenfehler von ±5 % den Niedriglohnanteil auf 45,04 bzw. 62,98 %. Diese Gegenprobe misst keine Häufigkeit realer Fehler.

### Was zusätzliche Methodenprüfungen zeigen

In einer [synthetischen Blindprobe](../lohn2015/ruecktest/simulation/Blindprobe.md) ließen sich identische Beobachtungen mit Wirkungen von +40 und −40 € erzeugen. Das Beispiel zeigt, wie ein anderer unbeobachteter Gegenverlauf das Ergebnis umkehren kann. Diese zwei Beträge sind keine Grenzen für die deutschen Reformen.

In einer separaten [Unsicherheitsprüfung](../lohn2015/ruecktest/simulation/Unsicherheit.md) deckte ein nominelles 97,5-Prozent-Intervall im Modell mit gemeinsamer Störung die vorgegebene Wirkung beim Blockverfahren nur in 85,10 % der Fälle ab. Mehr Ziehungen innerhalb derselben Daten beseitigen eine gemeinsame, unbeobachtete Störung nicht. Diese Intervalle gehören zum Methodenversuch und werden nicht auf Q.4 übertragen.

### Reichweite

Der individuelle Hauptjobpfad enthält keine gesamtwirtschaftlichen Rückwirkungen über Preise, Nachfrage oder Betriebsgründungen. Aus Monatsbrutto lassen sich weder Kaufkraft noch Haushaltseinkommen, Armutsrisiko, Sozialleistungsbezug oder Staatsfinanzen direkt ableiten. Die [Haushalts- und Budgetversuche](../lohn2015/ruecktest/simulation/Versuche.md) zeigen zusätzliche Schwellen bei Leistungen und Betreuung. Für eine gemeinsame Hochrechnung fehlt die empirische Verknüpfung.

> Die technische Prüfung bestätigt die Rechenwege innerhalb der festgelegten Regeln. Weder die Anzahl der Tests noch die Anzahl der Szenarien ersetzt eine unabhängige empirische Prüfung dieser Regeln.

## Offene Fragen und Abschlussentscheidung

### Welche zusätzliche Beobachtung würde etwas entscheiden?

**1 · Beschäftigungsverlust und Rückkehr.** Wie viele der ursprünglich Betroffenen haben im Zielmonat tatsächlich keinen abhängigen Job mehr? Erforderlich wäre eine feste Ausgangskohorte mit Betriebswechseln, Unterbrechungen, Rückkehr und Vergleichsgruppe. Erst damit ließe sich das für 2022 ausschlaggebende Zusatzrisiko von gewöhnlicher Fluktuation trennen.

**2 · Niedriglohnverläufe ohne Reform.** Wie lange bleiben niedrige Löhne bestehen, und wie oft kehren sie nach einem Aufstieg zurück? Ein unabhängiger Vergleich müsste zugleich Jahresstände, Monatsdauern, Lohnänderungen im selben Betrieb und Eintritte beobachten. Für 2022 wären zeitnahe unbeeinflusste Vergleichsverläufe besonders wertvoll.

**3 · Einmalige oder wiederholte Stundenkürzungen.** Benötigt werden monatliche gemeinsame Häufigkeiten von null, einer und mehreren Senkungen bei denselben Beschäftigten im selben Betrieb. Die erste Kürzung, spätere Rückgänge, bezahlte Überstunden, Abgänge und die Vergleichsgruppe sind getrennt zu erfassen. Angaben zur Initiative würden klären, wer die Anpassung veranlasste.

**4 · Abrechnung über alle Jobs.** Die ursprüngliche Frage verlangt die Summe der laufenden Monatsbruttos einschließlich Nebenjobs, den rechtlichen Anspruch und einen belastbaren Vorlauf. Für fehlende Werte wären dokumentierte Gründe und eine Analyse möglicher Verzerrungen erforderlich.

### Entscheidung für die abgeschlossene Phase

Q.4 bleibt in der vorliegenden Fassung erhalten. Ein neuer Versuch ist fachlich erst sinnvoll, wenn eine bisher ungenutzte Beobachtung zwischen mindestens zwei konkret benannten Erklärungen unterscheiden kann. Vor ihrer Auswertung wären Zielgröße, Nenner, Zeitfenster, Vergleichsgruppe und ein mögliches Scheitern festzulegen. Eine geänderte Regel erhält eine neue Versionsnummer. Q.4 bleibt als Vergleich erhalten.

### Prüfstand und Reproduzierbarkeit

Die Entwicklungsprüfung umfasste 191 frühere und 17 weitere technische Tests. Zum Abschluss wurden die hinterlegten Modell- und Ergebnisdateien, 542 Tabellenzeilen, Gruppenmittel, Kontrollwerte und Vorzeichen geprüft. Für diesen Bericht gab es keine neue Kalibrierung und keinen neuen Reformlauf. Die wissenschaftliche Prüfung durch unabhängige Dritte steht aus.

[Dateistand, Prüfanleitung und Archivumfang](abschluss/README.md) · [Einzelberichte ab C](README.md) · [Regelregister der Vorläufer](Regelregister.md)

## Quellen und Belegstellen

Die Auswahl dokumentiert die zentralen empirischen Anker. Weitere Tabellen, Umrechnungen und Alternativen sind in den verlinkten Modellberichten und den archivierten Parameterdateien nachgewiesen. Die Literaturprüfung bezog sich auf frei zugängliche Evidenz. Es handelt sich um eine thematische Auswahl.

**[1] Bonin et al. (2018).** [Auswirkungen des gesetzlichen Mindestlohns auf Beschäftigung, Arbeitszeit und Arbeitslosigkeit](https://ftp.iza.org/report_pdfs/iza_report_83.pdf). Tabellen 4.4 bis 4.6, 4.10 sowie 8.9 und 8.10. Ausgangsgruppe, Zeit und Lohnübergänge.

**[2] IAB (2017).** [Arbeitsmarktspiegel, Ausgabe 3](https://doku.iab.de/forschungsbericht/2017/fb0217.pdf#page=32). Forschungsbericht 2/2017, Tabelle 5.4. Beschäftigung und Betriebsverbleib nach Umwandlung.

**[3] Bossler, Chittka und Schank.** [IZA Discussion Paper 17575, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39) und [Fachartikel im German Economic Review](https://doi.org/10.1515/ger-2025-0062). Eine Untersuchung in zwei Fassungen. Oktoberstufe und kurze Monatsfenster.

**[4] Burauel et al.** [Lohnwirkungen der Mindestlohneinführung](https://doi.org/10.1515/jbnst-2018-0077), Tabellen 6 und 7. [Arbeitszeitwirkungen](https://doi.org/10.1515/jbnst-2018-0081), Tabellen 10 und 11.

**[5] Ohlert.** [Heterogene Mindestlohnwirkungen](https://doi.org/10.1515/jbnst-2024-0025), Tabelle 6. Stunden und Beschäftigungsformen.

**[6] Bachmann et al. (2018).** [Vergleich von Datenquellen](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/vergleich-datenquellen.pdf?__blob=publicationFile&v=2#page=49), Tabellen 15 und 21. Erwerbszustände und Arbeitszeit nach Minijob.

**[7] Grabka und Schröder (2019).** [Der Niedriglohnsektor in Deutschland ist größer als bislang angenommen](https://www.diw.de/sixcms/detail.php?id=diw_01.c.618203.de), DIW Wochenbericht 14, Tabelle 2.

**[8] Mosthaf, Schnabel und Stephani (2011).** [Low-wage careers](https://doku.iab.de/zaf/2011/2011_3_zaf_mosthaf_schnabel_stephani.pdf#page=6), Tabellen 2 und 3. Langfristige Vollzeitverläufe.

**[9] Bachmann, Heinze und Klauser.** [Ruhr Economic Papers 1182](https://www.rwi-essen.de/fileadmin/user_upload/RWI/Publikationen/Ruhr_Economic_Papers/REP_25_1182.pdf#page=38), Tabelle A1. Freiwillige Betriebswechsel.

**[10] Bauer, Bonin und Sunde.** [IZA Discussion Paper 959](https://docs.iza.org/dp959.pdf#page=36), Abbildung 2. Historische westdeutsche Verdienständerungen.

**[11] Bellmann et al. (2016).** [IAB-Kurzbericht 18/2016](https://doku.iab.de/kurzber/2016/kb1816.pdf#page=5), Abbildung 3. Betriebliche Maßnahmen.

**[12] Mindestlohnkommission (2025).** [Fünfter Bericht](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Bericht/fuenfter-bericht.pdf?__blob=publicationFile&v=4), Abbildung 4.1, S. 152. IAB-Stellenerhebung IV/2022.

**[13] Vom Berge und Umkehrer.** [IAB Discussion Paper 8/2023](https://doku.iab.de/discussionpapers/2023/dp0823.pdf#page=22), Tabelle 4. Übergänge in Teilzeit.

**[14] Bossler, Liang und Schank.** [Untersuchung zu Minijobs](https://ying-liang.com/pdf/Paper_MW_minijobs.pdf#page=13), Tabelle 8. Betroffenheit und Übergänge.
