# Erwerbsverläufe rund um die Mindestlohneinführung 2015

**[Gemeinsame Verhaltensregel für 2015 und 2022](../../../lohnmodell/README.md)** · Lohnlücke, Minijobgrenze, zeitlicher Verlauf und Übertragung auf die jeweils andere Reform.

**[Rücktest der unveränderten Gruppenregel von 2015 an der 12-Euro-Stufe](../../../lohn2022/Transfer.md)** · Vergleich mit den veröffentlichten Lohn- und Stundenreaktionen im Oktober 2022.

[Konzept](../README.md) · [L1-Protokoll](../../../../../forschung/p04/lohn.md) · [Prüfregeln](../../../../../forschung/p04/README.md) · [Tests](../../../../test_simulation2015.py) · [Auftrag #21](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/21)

**[Ausgangsbevölkerung und erneute Prüfung der Reaktionen](Bevoelkerung.md)** · Verteilung der Löhne und Arbeitszeiten im SOEP, Übergänge vor der Reform und Sensitivität gegenüber dem gewählten Stichtag.

**[Verhaltensreaktionen aus Studien](Reaktionen.md)** · Zwei Ansätze für Lohn und Arbeitszeit, getrennte Prüfung der Austritte und ein Gegenversuch mit niedrigeren Ausgangslöhnen. Beide Ansätze bleiben experimentell.

**[Kalibrierung mit öffentlichen Daten](Kalibrierung.md)** · Gruppenquoten aus dem IAB-Arbeitsmarktspiegel und Monatsverdienste aus Destatis-Tabellen, getrennte Prüfjahre und eine Gegenrechnung für April 2027. Die angepassten Übergangsraten sind als eigener Versuch verfügbar.

**Entwicklungsversuch 1 · ausschließlich erfundene Daten.** Die Software prüft, ob ein Verfahren unter bekannten Bedingungen die richtige Antwort liefert. Sämtliche Häufigkeiten, Löhne, Reaktionen und Abhängigkeiten dieses Grundversuchs sind konstruiert. Aus ihnen lässt sich keine Wirkung für Deutschland ableiten. Die historischen Eingaben, die Prüfung durch unabhängige Personen und die Zustimmung zur Datennutzung fehlen weiterhin.

**[Blindprobe, Haushaltsvergleich und soziale Folgen](Versuche.md)** · Acht künstliche Welten, vollständige Budgetvergleiche mit EUROMOD, gemeinsame Geld- und Zeitverteilung und interaktive Offline-Auswertung.

**[Zwei Vertiefungen](Vertiefung.md)** · Wann verändern Steuerabzüge den Kinderzuschlag? Wie abhängig ist die geschätzte Reformwirkung vom Vergleichsmarkt?

**[Zwei Gegenproben mit Offline-Ansicht](Gegenproben.md)** · Die [23 gegenläufigen Änderungen im Haushaltsbudget](Budgetursachen.md) einzeln nachrechnen und die [Auswahl eines Vergleichsmarkts](Vergleichsgruppen.md) vor dem Zielzeitraum prüfen.

**[Zahlungszeitpunkte und Krisen im Zeitverlauf](Dynamik.md)** · Wie viel Rücklage braucht ein Haushalt bei [verspäteten Leistungen](Leistungsverlauf.md)? Wann führen [gemeinsame Schocks in Regionen und Branchen](Schocktest.md) zu Fehlalarmen? Beide Versuche lassen sich offline erkunden.

**Erweiterung** · [Fünf Schätzverfahren unter zehn Bedingungen vergleichen](Robustheit.md)

**Gruppenwirkungen** · [Minijob, Teilzeit, Vollzeit, Mehrfachbeschäftigung und mögliche Betreuungskonflikte](Gruppen.md). Mit `--gruppen` den Grundlauf um den Gruppenvergleich ergänzen. `--voll` schließt ihn ebenfalls ein.

**Haushaltsebene** · [Vom Lohn zum Budget und zur verfügbaren Zeit](Haushalte.md). Mit `--haushalte` oder `--voll` vier Haushaltstypen, zwei Betreuungstarife und drei Transferannahmen am selben Gruppenpanel vergleichen.

**Historische Standardfälle** · [Lohnsteuer, Sozialversicherung, Kindergeld, Wohngeld, Kinderzuschlag und ALG II 2015/16](Recht.md). Mit `--recht` fünf Stichtage im selben Panel abrechnen. `--voll` enthält diese Prüfung ebenfalls. Nur definierte Arbeitnehmerhaushalte, keine vollständige Veranlagung.

**Inanspruchnahme** · [Modellanspruch, erwartete Zahlung und ungedeckter Bedarf](Bezug.md). Mit `--recht` oder `--voll` fünf Bezugsannahmen im selben Haushalt vergleichen. Die Studie für 2013 dient als Orientierung. Beobachtete Zahlungen für 2015/16 fehlen.

**Prüfstand** · [Fehlalarme, 10.000 synthetische Haushalte und externe Gegenrechnungen](Pruefstand.md). Die gesonderten Prüfungen erzeugen einen interaktiven Offline-Bericht. [Intervallvergleich](Unsicherheit.md) · [GETTSIM und EUROMOD](Referenzen.md)

**Folgeprüfungen** · [Wohngeldgrenzen](Wohngeldgrenzen.md) · [Sozialbeiträge](Beitragspruefung.md) · [EUROMOD-Läufe 2015 und 2016](Euromod.md) · [Nachweisbarkeit und Prognosefehler](Vorhersagbarkeit.md). Für die interaktive Teststärkekurve genügt Python ab 3.9.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.nachweis output/forschung/fortsetzung/Nachweis.html
```

## Ausprobieren

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek starten. Die vollständige Variante berechnet zusätzlich 32 Modellläufe, zwei Präzisionsversuche und den Methodenvergleich. Die Ausgabe landet unter `output/forschung/lohnlabor/`. Weitere Läufe im selben Ordner ersetzen die drei Ergebnisse. Für abweichende Einstellungen einen eigenen Ausgabeordner wählen.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation --voll
python3 -B -m unittest pilot.test_simulation2015
```

- **Simulation.html** lässt sich offline öffnen. Oben das Szenario wählen, eine Erwerbsbiografie auswählen und den Monatsregler bewegen. Unten die Vergleichsgruppe wechseln. Die Ansicht zeigt vorausberechnete Verläufe.
- **Bericht.json** enthält die Ergebnisse in Cent, Stunden und Personen, die Szenarien, Startwerte und Prüfsumme der Modellabgabe. Rationale Mittelwerte werden für den Export in Gleitkommazahlen umgewandelt.
- **Kunstverlaeufe.csv** enthält 247.104 Personenmonate über vier Pfade im Standardlauf. Jede Zeile fasst alle Jobs zusammen. Die Betriebskennung und Beschäftigungsform beziehen sich auf den Hauptjob. Bei einem Austritt bleiben beide leer. Das Feld `betroffen_B` bleibt über die gesamte Zeit gleich. Die 39 Monate und die vier Pfade zählen jeweils dieselben Personen.

Ohne `--voll` entfallen die Zusatzprüfungen. Mit `--seed 17 --regionen 12 --ausgabe output/forschung/versuch-17` lässt sich ein zweiter Versuch erzeugen. `--pruefen` führt eine kleine feste Gegenprobe im Speicher aus. Der vollständige Lauf unten verwendet Python 3.9.6, Startwert 2015 und 24 Regionen. [Modell](modell.py), [Auswertung](vergleich.py), [Versuchsablauf](versuch.py) und [Export](__main__.py) enthalten keinen Import für Einzeldaten.

## Was die Rechnung leistet

Die Planung folgt der Gliederung nach [Morris, White und Crowther](https://doi.org/10.1002/sim.8086). Sie trennt Untersuchungsziel, Datenerzeugung, Zielgrößen, Verfahren und Gütemaße. Dieser Bericht dokumentiert einen bereits ausgeführten Entwicklungsversuch. Eine Vorabregistrierung steht aus.

| Frage | Ziel und Fehlermaß |
|---|---|
| A · Monatsbrutto | Mittlerer abgerechneter Verdienst unter Reform im Januar 2016. Modell minus Prüfwert, absoluter Fehler sowie gewichtete absolute Fehler innerhalb der Ausgangsschichten. |
| B · Reformbeitrag | Mittlere personenbezogene Differenz der beiden möglichen Monatsverdienste. Nur im Versuch kennen wir beide. Fehler der Modellwirkung und des Gruppenvergleichs getrennt messen. |
| C · Arbeitswelt | Beschäftigung, bezahlte Stunden, Betriebswechsel, Mehrfachjobs, Nullverdienste, Rückgänge gegenüber B und Verteilungsmaße. Alle beziehen sich auf den ursprünglichen Nenner. Ereignisse können mehrfach auftreten. |
| Präzision | Wie oft enthalten nominell 97,5-prozentige Intervalle den eingebauten Wert? Wie oft schließen sie null fälschlich aus? Wie häufig erkennen sie definierte positive und negative Verschiebungen? |

**Drei getrennte Rechnungen.** Zuerst erzeugt das Modell seine Verläufe und fixiert die Zielbeträge je Person und Pfad per SHA-256. Danach erzeugt eine andere Regel die künstlichen Prüfwerte. Die Vergleichsrechnung erhält jeweils nur die benötigten Ausgangs- und Zielwerte. Erst bei der Auflösung verwenden wir zusätzlich die bekannte Gegenwelt. Eine Änderung der Prüfwerte muss den Abgabewert unverändert lassen. Diese technische Prüfung ersetzt weder einen unabhängigen Zeitnachweis noch die personelle Trennung nach P01.

## 1 · Wie die Biografien entstehen

**Ausgangslage.** 1.584 Personen in 24 fiktiven Regionen, zwei Branchen und drei Arbeitszeitformen ergeben 144 Schichten. In jeder Schicht liegen vier bis sechs Personen unter der Grenze und jeweils zwei in den Bereichen 850–<892,5, 892,5–<935 und 935–<1.020 Cent. Das ist eine bewusste Konstruktion für den Vergleich. Die Stundenformen kurz, teil und voll orientieren sich an 36, 96 und 160 bezahlten Monatsstunden. Sie bilden keine sozialrechtliche Einstufung ab.

Zwölf Monate von November 2012 bis einschließlich Oktober 2013 bilden den Vorlauf. Oktober bleibt Kandidat für B. Die Personen haben stabile Ausgangsjobs, einige zusätzlich einen Nebenjob. Ein vorübergehender Lohnrückgang von 862 auf 844 Cent in B ist in jeder Schicht eingebaut. Die niedrigste abgedeckte Rate entscheidet, bei Gleichstand der höhere Verdienst, dann die Jobkennung. Stundenlohn und laufendes Monatsbrutto sind getrennte Größen. Zuschläge fließen in das Brutto ein. Alle generierten Jobs sind regulär. Die Software kann ausgenommene Jobs getrennt behandeln und sperrt die Abrechnung bei Sonderpfaden oder ungeklärtem Anspruch. Eine vollständige Rechtsprüfung fehlt.

**Referenzen.** R0 hält Jobs, Stunden und sonstige Entgelte konstant. Ab Januar 2015 greift für ausgewählte Jobs in Branche B ein erfundener, bereits vereinbarter Sockel von 860 Cent. R1 hebt anschließend nur die verbleibende Lücke auf 850 Cent an. Der Ausgangsnenner von 720 Betroffenen bleibt auch bei Überschreiten der Grenze unverändert.

**Monatliche Dynamik.** Ab November 2013 zieht das Modell für jede Person und jeden Monat dieselben Angebote und Ereignislose in allen vier Pfaden. Die Reihenfolge der Personen ist für die individuellen Zufallsfolgen unerheblich. Jobverlust beendet in dieser Version alle Jobs gleichzeitig. Der Wiedereinstieg ist ab dem nächsten Monat möglich. Nebenjobs können unabhängig vom Wechsel des Hauptjobs beginnen und enden. Bei direktem Wechsel entstehen neue Job- und Betriebskennungen. Ein Wechsel der Stundenform allein erhält die Kennung.

| Übergang oder Größe | Erfundene Regel je Monat |
|---|---|
| Austritt und Rückkehr | Austritt 1,50 % bei kurzer Zeit, sonst 0,85 %. Wiedereinstieg 18 % bei vorheriger Lücke. |
| Bei Verbleib | 1,8 % Wechsel des Hauptjobs, sonst 1,2 % Neuziehung der Form, sonst im Januar ein Lohnschritt von −15, 0, 10 oder 25 Cent. Neue Stellen zahlen 775 bis 1.050 Cent. |
| Zweiter Job | Bei einem Job 1,4 % Zugang, bei zwei Jobs 7 % Ende des Nebenjobs. Maximal zwei gleichzeitige Stellen. |
| Bezahlte Zeit | Im Hauptjob eine regionale Abweichung von −3, 0 oder +3 Stunden und eine individuelle von −3 bis +3. Nebenjob 12 Stunden. Keine kumulierte Kürzung. |
| Reform | Ab Januar 2015 je Job auf das aktuelle Angebot nach dem Sockel anwenden. Ein festes Los je Job bestimmt die Einhaltung. Bei einer bindenden, eingehaltenen Grenze sinken je nach Szenario die Stunden, kaufmännisch auf volle Stunden gerundet. Das Zusatzrisiko betrifft den bisherigen Hauptjob. |

| Dynamischer Pfad | Einhaltung | Stundenkürzung | Zusätzliches monatliches Austrittsrisiko | Zuschlag bei 850–<935 Cent |
|---|---:|---:|---:|---:|
| Ohne Reform | entfällt | 0 % | 0 | 0 |
| Nur Lohnanhebung | 100 % | 0 % | 0 | 0 |
| Kürzere Zeit und Austritte | 90 % | 5 % | 0,35 Prozentpunkte | 0 |
| Stärkere Reaktionen | 80 % | 10 % | 0,70 Prozentpunkte | 20 Cent je Stunde |

Diese Regeln testen Mechanismen. Es gibt keine geschätzten Übergangswahrscheinlichkeiten, keine Nachfragegleichung, keine Anpassung der Preise und keine Rückkopplung über Steuern oder Haushalte. Die allgemeine Lebenszufriedenheit und der Arbeitsdruck bleiben leer. Für beides brauchen wir eigenständige Messungen. Eine Umrechnung aus Lohn und Zeit wäre unbegründet.

## 2 · Wo Modelle und Vergleiche scheitern

**Getrennte Prüfwelt.** Der Generator berechnet nur den Zielmonat. Er verwendet dieselben Ausgangspersonen und eine eigene Zufallsfolge. Pro Region schwankt die Zeit um bis zu sieben Stunden, individuell um weitere vier. Ohne Reform steigt der Ausgangssatz um zwölf Cent, mindestens auf den vereinbarten Sockel. Bei einem gemeinsamen Los unter 8 % endet jede Beschäftigung. Unter der Grenze erhöht die Reform diese Schwelle auf 9,5 %, hebt den Satz auf 850 Cent und reduziert die Zeit um drei Stunden. Von 850 bis unter 935 Cent kommen zwölf Cent hinzu. Bei Verbleib bleiben Zuschläge und der ursprüngliche Nebenjob erhalten.

In dieser Prüfwelt beträgt das Monatsbrutto unter Reform **788,12 Euro**, die bekannte Wirkung **+12,99 Euro**. Die folgenden Beträge sind künstliche Mittelwerte je ursprünglich betroffener Person im ersten Lauf.

| Modell | Brutto mit Reform | Absoluter Fehler A | Reformbeitrag | Absoluter Fehler B |
|---|---:|---:|---:|---:|
| R1 bei festen Jobs und Stunden | 852,73 € | 64,61 € | +38,86 € | 25,88 € |
| Nur Lohnanhebung bei beweglichen Jobs | 854,37 € | 66,25 € | +16,69 € | 3,70 € |
| Kürzere Zeit und Austritte | 830,90 € | 42,77 € | −6,79 € | 19,77 € |
| Stärkere Reaktionen | 820,36 € | 32,23 € | −17,33 € | 30,32 € |

**Das Modell mit dem kleinsten Fehler beim Verdienst verfehlt sogar die Richtung der Wirkung.** Sein kleinerer Fehler im Gesamtmittel verdeckt zudem einen mittleren absoluten Fehler von 311,13 Euro über die 144 Schichten. Diese sehr kleinen Gruppen enthalten viel Zufall. Eine Modellwahl anhand dieses Laufs wäre unzulässig.

Bei 32 Läufen mit festem Panel und wechselnden Zufallsstarts von 2015 bis 2046 liegen die mittleren dynamischen Beiträge bei +18,78, −6,10 und −16,91 Euro. Die Monte-Carlo-Standardfehler der gepaarten Differenzen betragen 0,25, 0,76 und 1,03 Euro. Sie messen den Zufall der Modellrechnung bei unveränderten Annahmen. Für die Streuung der unbekannten Verhaltensparameter liefern sie keine Aussage.

### Gegenprobe für den Gruppenvergleich

Zunächst je Ausgangsregion, Branche und Form die mittlere Veränderung in der Vergleichsgruppe von jener der Betroffenen abziehen. Dann die Schichten mit der Zahl der ursprünglich Betroffenen gewichten. Der beobachtbare Vergleich C enthält die Wirkung, den Unterschied der Trends ohne Reform d und die gegenläufig eingehende Wirkung auf das Vergleichsband s. Die Software prüft die Identität **Wirkung = C − d + s** vor dem Runden exakt.

| Vergleich | C | d | s | Bekannte Wirkung |
|---|---:|---:|---:|---:|
| Hauptband | 43,45 € | 38,36 € | 7,89 € | 12,99 € |
| Eng | 45,12 € | 42,58 € | 10,45 € | 12,99 € |
| Fern | 76,98 € | 64,00 € | 0,00 € | 12,99 € |

In der letzten Zeile gibt es keine Ausstrahlung. Der Fehler ist trotzdem am größten. Die Differenz ohne Reform enthält neben systematischen Unterschieden auch Zufall im jeweiligen Panel. Reale Daten zeigen weder d noch s direkt. Dezimalstellen in der Tabelle sind gerundet.

- **Vorlauf.** Für jeden der zwölf Monate stehen beide Gruppenmittel und die Änderung ihres Abstands samt regionalem Intervall im Bericht. Die Scheinreform im April 2013 mit Zuteilung im November 2012 ergibt −1,77 Euro. Bei Zuordnung nach dem Dreimonatsmittel wechseln 144 Personen aus der betroffenen Gruppe. Der Hauptvergleich beträgt dann 37,21 Euro für 576 Betroffene. Ein unauffälliger Vortrend darf keine automatische Freigabe auslösen, siehe [Roth 2022](https://doi.org/10.1257/aeri.20210236).
- **Selektion.** Unter den 669 Betroffenen mit Verdienst und ebenfalls auf Verbleib beschränkten Kontrollen beträgt C nur 9,48 Euro. Werden alle Nullverdienste verdeckt, sperrt die Software die vollständige Rechnung. Sie zeigt je Arm und Schicht Ausfälle und belegte Nullen. Als Sensitivität gilt dann in Euro näherungsweise C = 43,453 + 0,07083 × x − 0,08993 × y. Dabei sind x und y angenommene mittlere Verdienste der Fehlenden je Arm, über Schichten konstant. Die Kippwerte sind Szenarien. Ohne begründete Obergrenze bleibt die Spanne offen.
- **Widerlegung.** Sechs zusätzliche Rechnungen testen null, positive und negative Wirkung, eine reine Scheinwirkung, eine vollständig verdeckte Wirkung und eine Vorzeichenumkehr. Im letzten Fall ergeben +25 Euro Wirkung, −15 Euro Drift und +20 Euro Übertragung einen Vergleich von −10 Euro. Fehlende Vergleichszellen sperren den Gesamtvergleich.
- **Grenze der Korrektur.** Vor echten Daten die fachlich zulässigen Bereiche von d und s unabhängig begründen. Für rechteckige Bereiche reicht die Wirkung von C − d_max + s_min bis C − d_min + s_max. Bei gemeinsamen Einschränkungen nur zulässige Kombinationen auswerten. Eine formale Analyse nach [Rambachan und Roth](https://doi.org/10.1093/restud/rdad018) bleibt eine eigene Aufgabe.

## 3 · Wie zuverlässig sind die Intervalle?

Das regionale Bootstrap-Verfahren zieht vollständige Regionen mit Zurücklegen. Weil alle Schichten innerhalb der Region liegen und keine Parameter geschätzt werden, genügen je Region die Summe der mit Betroffenenzahlen gewichteten Schichtkontraste und deren Nenner. Jede Ziehung berechnet die Anteile neu. Bei 9.999 Wiederholungen verwenden wir die empirischen Quantile bei 1,25 % und 98,75 %. Im Hauptband reicht das Intervall für **C** von 12,55 bis 78,26 Euro. Es beschreibt die Streuung des Vergleichs bei regionaler Wiederziehung. Es löst das Problem unbekannter Trends und Übertragungen nicht.

**Eigene Simulation zur Intervallprüfung.** Je 2.000 Versuche mit 24 Regionen und Gewichten von 24, 30 oder 36 Personen. Die regionalen Differenzen sind normalverteilt mit 40 Euro Standardabweichung. Zusätzlich wirkt im zweiten Versuch eine gemeinsame normalverteilte Abweichung mit 12 Euro Standardabweichung auf alle regionalen Differenzen. Beide Versuche verwenden identische regionale Ziehungen. Eine konstante Verschiebung um ±25 Euro verschiebt beide Intervallgrenzen genau um denselben Betrag. Die 25 Euro dienen ausschließlich dem Test der Rechenmethode. Die Relevanzgrenze δ bleibt offen.

| Größe | Nur regionale Störungen | Zusätzlich gemeinsame Störung |
|---|---:|---:|
| Abdeckung bei nominal 97,5 % | 96,20 % | 78,05 % |
| Falscher Alarm bei nominal 2,5 % | 3,80 % | 21,95 % |
| Monte-Carlo-Standardfehler dieser Anteile | 0,43 Prozentpunkte | 0,93 Prozentpunkte |
| Ablehnung der Null bei −25 Euro | 79,65 % | 67,55 % |
| Ablehnung der Null bei +25 Euro | 79,65 % | 69,35 % |
| Mittlere Halbbreite | 17,88 € | 17,88 € |

**Die unveränderte Halbbreite täuscht.** Beim Wiederziehen von Regionen desselben Versuchs bleibt die gemeinsame Störung in jeder Ziehung erhalten. Der regionale Bootstrap kann diese zusätzliche Unsicherheit nicht erfassen. Schon der günstigere Fall unterschreitet die angestrebte Abdeckung. Die Ergebnisse begründen keine ausreichende Teststärke für L1. Die Abhängigkeit von der Zahl und Struktur der Gruppen ist auch ein Thema bei [Cameron und Miller](https://facultysites.dss.ucdavis.edu/research/Cameron_Miller_JHR_2015_February.pdf).

## 4 · Was vor einem historischen Test fehlen würde

1. **Daten und Kalender.** Oktober 2013 gegen frühere Signaltermine prüfen. Historisch verfügbare Fassungen sichern. Alle Jobs, tatsächlich bezahlte Stunden, Wechsel und belegte Nullen klären. Bei bloßen Tagesentgelten die engere Frage nach registrierter Beschäftigung separat verfolgen.
2. **Modelltraining.** Längere Vorperioden für bedingte Übergänge, Einhaltung, Lohn- und Stundenangebote beschaffen. Zeitlich gestaffelte Trainings- und Prüffenster ohne gemeinsame Personen und verbundene Betriebe definieren. Für Reformreaktionen eigenständige Evidenz mit damaliger Verfügbarkeit verlangen. Die Kunstparameter verwerfen.
3. **Prüfung erweitern.** An unabhängigen Vorperioden die tatsächlichen Zellgrößen, Lohnmessfehler, Betriebsschocks, selektive Ausfälle und überregionale Abhängigkeiten gemeinsam simulieren. Auch Kalibrierung, beide Referenzen und alle Schätzschritte innerhalb jeder Ziehung neu berechnen. Bei nicht trennbaren gemeinsamen Störungen die Inferenz aussetzen. Intervallverfahren vor Einsicht nach Abdeckung und Fehlerrate vergleichen.
4. **Entscheidung vorab absichern.** δ, Toleranzen und Mindestvorteile getrennt begründen, Präzision für beide Richtungen prüfen und den Analyseplan unabhängig registrieren. Befugte Personen kontrollieren die Abgabe, die getrennte Zielauswertung und die Freigabe. Bis dahin bleiben die Punkte 30 und 31 in #72 sowie #21 offen.
