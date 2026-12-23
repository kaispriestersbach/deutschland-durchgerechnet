# Kürzen Arbeitgeber nach derselben Mindestlohnerhöhung wiederholt die Stunden derselben Person?

**Literaturprüfung und Diagnose der Zwischenbilanz · 23. Dezember 2026 · Deutschland 2015 und Oktober 2022**

**Ergebnis.** Unter den geprüften frei zugänglichen Studien fand sich keine belastbare Quote für eine zweite arbeitgeberseitige Kürzung im selben fortbestehenden Arbeitsverhältnis nach einer einzelnen Reform. Es gibt Belege für Stundenrückgänge sowie für verschiedene betriebliche und persönliche Motive. Wie oft dieselben Personen mehrfach betroffen waren, bleibt offen. Weder null Wiederholungen noch die bisherige Häufigkeit im Modell sind damit empirisch belegt.

[Zwischenbilanz](Zwischenbilanz.md) · [Unveränderte Monatsregel](robustpfade.py) · [Eigene Messung](wiederholung.py) · [Tests](../../test_wiederholung_lohn.py)

## Welche Information würde die Frage beantworten?

Für die Wiederholungsquote unter bereits Betroffenen brauchen wir die Zahl der Menschen mit mindestens zwei getrennten Kürzungen, geteilt durch die Zahl mit mindestens einer Kürzung. Zusätzlich interessiert der Anteil mit mindestens zwei Kürzungen an allen unmittelbar vor der Reform unter der neuen Schwelle Beschäftigten. Das erste Maß hängt auch davon ab, wie lange nach dem ersten Eingriff noch beobachtet wird. Eine späte erste Kürzung lässt weniger Zeit für eine zweite.

Gezählt werden soll ab dem Übergang vom Vormonat zum Reformmonat bis einschließlich T+12, innerhalb einer durchgehenden Beschäftigung beim selben Arbeitgeber. Ein Arbeitgeberwechsel beendet die Beobachtung dieses Beschäftigungsverhältnisses. Eine spätere Änderung des gesetzlichen Mindestlohns wäre ein neuer Eingriff. Für Oktober 2022 zählt deshalb eine etwaige Kürzung im Juli nicht als erste Oktoberreaktion.

**Beispiel mit bezahlten Monatsstunden bei gleichem Arbeitgeber**

| Person | September | Oktober | November | Dezember | Tatsächliche Rückgänge |
|---|---:|---:|---:|---:|---:|
| A | 100 | 96 | 96 | 96 | 1 |
| B | 100 | 98 | 96 | 96 | 2 |
| C | 100 | 100 | 96 | 96 | 1 |

A und C zusammen haben in jedem Monat dieselben Durchschnittsstunden wie zwei Personen mit Verlauf B. Trotzdem beträgt die Wiederholungsquote einmal 0 % und einmal 100 %. Selbst zwei sichtbare Rückgänge könnten aus einer einzigen gestaffelten Vereinbarung stammen. Für zwei Arbeitgeberentscheidungen braucht es zusätzlich Angaben zu Zeitpunkt, Anlass und Initiative. Für eine kausale Aussage ist ein Vergleich mit dem Verlauf ohne Reform nötig.

## Was die Studien messen

Gezielte Suche in deutsch- und englischsprachigen Publikationen zu den beiden deutschen Reformen, insbesondere in den Berichten der Mindestlohnkommission, beim IAB, in IZA-Forschungsberichten und in den Anhängen der Beschäftigtenstudien. Suchbegriffe umfassten Arbeitszeitverkürzung, wiederholt, Arbeitszeit reduziert, betriebliche Anpassungen, same employer, monthly panel, hours reductions und one-month differences. Einschluss für eine direkte Quote hätte getrennte Kürzungsereignisse je Person, denselben Arbeitgeber, eine einzelne Reform, ein dokumentiertes Zeitfenster und einen Nenner verlangt. Gezielte Evidenzprüfung, keine vollständige systematische Übersicht aller Länder.

| Quelle und Beobachtungseinheit | Relevanter Befund | Grenze für die Wiederholungsfrage |
|---|---|---|
| [Bellmann et al., IAB-Kurzbericht 18/2016, Abb. 3](https://doku.iab.de/kurzber/2016/kb1816.pdf#page=5) | Im Herbst 2015 meldeten 18,0 % der betroffenen Betriebe eine Arbeitszeitreduzierung **oder** Arbeitsverdichtung als bereits ergriffene Maßnahme. | Selbst die zwei Maßnahmen sind in der Antwort zusammengefasst. Keine Personenzählung. |
| [Bonin et al., SOEP, Tabelle 4.10](https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=109) und [Tabelle 8.14](https://ftp.iza.org/report_pdfs/iza_report_83.pdf#page=153) | Drei aufeinanderfolgende Beobachtungsjahre. Für sozialversicherungspflichtig Beschäftigte wird die vertragliche Zeit gegenüber 2014 für 2015 um 3,75 % niedriger geschätzt, für 2016 um 2,54 %. Nur der erste Wert ist signifikant. Bei Minijobs sind beide Schätzungen unpräzise. | Veränderungen jeweils zur Ausgangswelle. Kein Anteil mit Rückgang in beiden Übergängen. Aus den zwei Koeffizienten folgt auch kein gesicherter Unterschied zwischen den Jahren. |
| [IAB-Stellenerhebung IV/2022, Sonderauswertung in Abb. 4.1, S. 152](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Bericht/fuenfter-bericht.pdf?__blob=publicationFile&v=4) | 15,1 % der direkt betroffenen Betriebe gaben an, als Reaktion auf die Zwölf-Euro-Stufe bereits Arbeitszeit reduziert zu haben. | Abfrage bereits ergriffener Maßnahmen im vierten Quartal. Weder Häufigkeit je Person noch vollständiges Folgejahr. Der Wert ist auch keine Obergrenze für einen Beschäftigtenanteil. |
| [Bossler, Chittka und Schank, Abschnitt 5 und Abb. 3](https://www.degruyterbrill.com/document/doi/10.1515/ger-2025-0062/html) | Die monatliche Verdiensterhebung verknüpft Beschäftigte im selben Betrieb an beiden Enden eines Zeitfensters. Die Autoren schätzen für Oktober rund −1,1 % bei bezahlten Stunden ohne Überstunden relativ zur Vergleichsgruppe. | Die veröffentlichten Ergebnisse geben durchschnittliche Veränderungen wieder. Die Beschäftigtenanalyse reicht bis Dezember 2022. |
| [Bachmann et al., MLK-027, Daten und Methoden](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Auswirkungen-Loehne-Arbeitszeiten.pdf?__blob=publicationFile&v=3) | Die Verdiensterhebung vergleicht April 2022 mit April 2023. | Zwischen den Messpunkten liegen Juli- und Oktoberstufe. Es fehlt die Abfolge einzelner Kürzungen. |
| [Koch et al., Abschnitt 5.3](https://docs.iza.org/report_pdfs/iza_report_97.pdf) und [Fuchs et al., S. 32–33](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2025/Bedeutung-Paketdienstbranche.pdf?__blob=publicationFile&v=3) | Interviews beschreiben Kostenbegrenzung, Erhalt des Minijobstatus, Umwandlungen sowie eigene Wünsche der Beschäftigten nach mehr Freizeit. In der Zustellung schildern Betriebe unterschiedliche Reaktionen auf die angepasste Verdienstgrenze. | Qualitative Hinweise zur Initiative und zum Mechanismus. Keine repräsentative Häufigkeit wiederholter Entscheidungen. |

### Warum die Monatsdaten für 2022 am nächsten kommen

In [Tabelle B1 der Arbeitsfassung](https://docs.iza.org/dp17575.pdf#page=39) wird das Lohnband 10,45–11,99 € mit 12,00–12,99 € verglichen. Nach Abzug des vorangehenden Wachstumsabstands Juni–September von −0,33 Logpunkten ergeben sich folgende Werte.

| Zeitfenster | Abstand in Logpunkten | Bereinigt |
|---|---:|---:|
| Juli → Oktober | −1,44 | −1,11 |
| August → November | −1,41 | −1,08 |
| September → Dezember | −1,14 | −0,81 |

Alle drei Fenster enthalten denselben Oktoberschritt. Die Lohnklasse wird jeweils im Startmonat bestimmt. Ein dauerhafter Rückgang allein im Oktober kann alle drei Werte negativ machen. Die Beträge dürfen weder summiert noch als drei aufeinanderfolgende Kürzungen interpretiert werden. Die [Einmonatsprüfung, Abbildung C10](https://docs.iza.org/dp17575.pdf#page=49) zeigt als letzten Übergang September → Oktober. Auch die Spezifikation mit individuellen festen Effekten weist keine gemeinsamen Ereignishäufigkeiten aus. Arbeitsfassung und Fachartikel zählen als eine Untersuchung.

## Was die bisherige Simulation tatsächlich zählt

Die [Zwischenbilanz, Abschnitt 6](Zwischenbilanz.md) zählt, ob die elastische Stundenregel in **irgendeiner** durchgehenden Betriebsphase zweimal greift. Das ergibt 570 von 5.760 Verläufen 2015 und 2.152 von 5.760 im Jahr 2022, also 9,90 und 37,36 %. Diese Werte wurden reproduziert. Ein niedrigeres reguläres Lohnangebot kann nach der ersten Anhebung erneut unter die feste Grenze fallen. Der ausgezahlte Lohn bleibt dann an der Grenze, während die Regel die bereits verkürzte Zeit nochmals reduzieren kann.

Für den engeren Vergleich wählen wir aus derselben ursprünglichen Kohorte diejenigen mit Hauptjob und Lohn unter der neuen Grenze unmittelbar vor T. Die Zählung endet beim ersten Abgang oder externen Wechsel. Für die Anteile bleiben die ausgeschiedenen Fälle im Nenner. Bei einem internen Wechsel kann sich die Arbeitszeit ebenfalls ändern. Die folgenden Werte sind **synthetisch**. Acht Zufallsfolgen für dieselben 720 Personen erzeugen keine unabhängige Bevölkerungsstichprobe.

| Kriterium im Ausgangsbetrieb bis T+12 | 2015 | 2022 |
|---|---:|---:|
| Ausgangsverläufe unter der neuen Grenze in T−1 | 2.874 | 4.967 |
| Zweimal oder öfter greift die elastische Regel | 428 (14,89 %) | 2.043 (41,13 %) |
| Mindestens zweimal greift die Regel und die bezahlte Zeit sinkt jeweils zum Vormonat | 406 (14,13 %) | 2.026 (40,79 %) |
| Dieselben Ereignisse, jeweils mindestens eine Monatsstunde weniger | 296 (10,30 %) | 173 (3,48 %) |
| Bei einer erneuten Regelauslösung steigt zugleich der ausgezahlte Stundensatz zum Vormonat | 0 | 0 |

Unter den Verläufen mit mindestens einer Regelauslösung samt sichtbarem Stundenrückgang erfüllen 406 von 1.258 bzw. 2.026 von 4.477 diese Bedingung erneut. Das sind 32,27 und 45,25 %. Beim Filter von mindestens einer Monatsstunde ändern sich beide Nenner. Die bedingten Anteile betragen dann 28,22 und 14,08 %. Der Filter ist eine ergänzende Messprobe. Eine Stunde ist keine empirisch begründete Schwelle. Auch allein durch die Verringerung täglicher Schichtzeiten können kleinere Kürzungen real sein.

**Ein weiterer Mechanismus bei Minijobs 2022.** Auch bei höchstens einer elastischen Kürzung gibt es Stundenrückgänge durch die reguläre Angebotsbildung. Im Beispiel wird dabei zunächst noch mit 450 € gerechnet. Bei 12 € je Stunde kann ein zuvor auf 43 Stunden angelegter Minijob dadurch im nächsten Monat auf 37,5 Stunden zurückfallen. Im Gegenversuch gilt die neue Grenze von 520 € bereits beim Angebot. Unter den 1.800 unmittelbar betroffenen Minijobverläufen sinkt bei Einmalregel der Anteil mit zwei beliebigen Stundenrückgängen von 70,00 auf 14,17 %. Das beschreibt eine Modellannahme. Die Zählung umfasst hier alle Ursachen, auch reguläre Formwechsel.

## Konsequenz für das Modell

Die freie Evidenz trägt keine neue numerische Wiederholungswahrscheinlichkeit. Die bisherigen Szenarien bleiben dokumentiert. Für die nächste Modellfassung würde ich den einmaligen Anpassungsbedarf je Reform und bestehendem Arbeitsverhältnis vom Zeitpunkt seiner Umsetzung trennen. Arbeitgeber können eine beschlossene Kürzung in mehreren Schritten umsetzen. Ein unverändert gezahlter Mindestlohn liefert allein keinen Beleg für einen neuen Anpassungsbedarf. Neue gesetzliche Stufen, Vertragsänderungen und tatsächliche Wechsel gehören getrennt erfasst. Die unbegrenzte Wiederholung bei erneutem fiktivem Lohnangebot würde ich nur als Belastungsprobe führen. Das ist eine methodische Empfehlung, keine empirisch bestätigte Einmalregel.

Die informativste zusätzliche Auswertung wäre eine gemeinsame Häufigkeitstabelle in der monatlichen Verdiensterhebung. Für den im September 2022 festgelegten Personenkreis wären null, eine und mindestens zwei getrennte Senkungen auszuweisen, jeweils mit Beschäftigungsdauer, Abgängen, Ausgangsform und Vergleichsgruppe. Den Übergang September → Oktober und weitere Rückgänge bis Dezember separat kreuzen. Für das volle Modellfenster wären Monate bis Oktober 2023 nötig. Kalendertage, bezahlte Überstunden, Fehlzeiten, Stundenrundung und Formwechsel wären getrennt zu prüfen. Die Initiative des Arbeitgebers erfordert darüber hinaus verknüpfte Angaben zu den Entscheidungen. Eine Auswahl nur der Verbleibenden oder nur der bereits Gekürzten eignet sich ohne weitere Annahmen nicht als kausale Vergleichsgruppe.

### Reproduktion der Messdiagnose

Vom Projektstamm mit Python und NumPy ausführen. Die Modellregeln und die Dateien der bisherigen Sensitivitätsanalyse bleiben unverändert.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m pilot.pruefungen.lohnmodell.wiederholung
python3 -B -m unittest pilot.test_wiederholung_lohn pilot.test_robustheit_lohn
```

Die Datei `output/forschung/lohnkern/Wiederholung.json` enthält Zähler und Nenner nach Jahr, Variante und Ausgangsform. Die Gruppe `unter` ist die engere Auswahl vor T, `durchgehend` beschränkt sie zusätzlich auf Verbleib bis T+12. `beides` verlangt gleichzeitige Regelauslösung und Rückgang, `rueckgang` zählt alle Ursachen. `spaetere_regel_mit_lohnplus` prüft erst ab der zweiten Auslösung. Für die letzte Tabellenzeile zählt daher das Feld `mindestens_eins`.
