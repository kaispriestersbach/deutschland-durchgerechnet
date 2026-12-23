# Mindestlohn 2015 im Rücktest

[Konzept als PDF](Mindestlohn-2015-Ruecktest.pdf) · [Erste Machbarkeitsprüfung](Machbarkeit.md) · [Arbeitsbogen und Fragen an Datenstellen](Arbeitsbogen.md) · [Rechenproben](pruefen.py)

**Deutschland durchgerechnet · F1 / L15 · Konzept und Umsetzungsplan · Entwurf 0.1 · 20.12.2026**

Weiterführende Umsetzung · [Synthetische Erwerbsbiografien, interaktive Ansicht und Prüfung der Verfahren](simulation/README.md)

## 01 · Was der Test entscheiden soll

**Hätten wir Ende 2014 abschätzen können, wie viel die Menschen unterhalb der neuen Lohngrenze im Januar 2016 insgesamt verdienen würden? Und wie viel davon wäre dem Mindestlohn zuzurechnen?** Wir prüfen beide Fragen getrennt. Nur für die erste gibt es einen unmittelbar beobachtbaren Zielwert.

Ein Beschäftigter verdient 8 Euro und arbeitet 100 bezahlte Stunden. Bei 8,50 Euro wären es mit derselben Arbeitszeit 850 Euro. Sinken die Stunden auf 92, bleiben 782 Euro. Trotz höherem Stundenlohn fehlen zum Ausgangsmonat 18 Euro. Was er ohne das Gesetz verdient hätte, wissen wir damit noch nicht. Das Beispiel ist erfunden.

| Prüfauftrag | Woran wir ihn beurteilen |
|---|---|
| A · Verdienst unter der Reform | Vor Öffnung der Zielwerte hinterlegtes Gruppenmittel gegen das gemessene Monatsbrutto. Schlägt das Modell die einfache Rechnung bei gleichbleibenden Stunden? |
| B · Beitrag der Reform | Modellierte Differenz mit und ohne Gesetz gegen eine eigenständig geschätzte Bandbreite. Voraussetzung ist ein belastbarer Vergleich. Dies ist die eigentliche Projektfrage L1. |
| C · Soziale Folgen | Arbeitszeit, Beschäftigung, Jobwechsel und Lebenszufriedenheit getrennt prüfen. Eine gute Lohnrechnung sagt über diese Folgen wenig aus. |

### Was hier noch blind sein kann

Die Ergebnisse von [Dustmann und Kollegen](https://doi.org/10.1093/qje/qjab028), [Caliendo und Kollegen](https://doi.org/10.1007/s00181-022-02288-4) und weiteren Studien sind im [Projekt](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/pilot/pruefungen/lohn2015/README.md) bekannt. Das lässt sich nicht rückgängig machen. Eine unabhängige Stelle kann neue Zielauszüge, genaue Gruppenwerte und Modellfehler bis zur verbindlichen Abgabe zurückhalten. Auch dann bleibt 2015 ein Entwicklungsfall. Echte Zukunftsprognosen gehören in [#47](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/47).

> **Empfehlung für die erste Entscheidung.** Zuerst über zehn Arbeitstage klären, ob Daten zum damaligen Wissensstand und eine passende spätere Messung zusammenkommen. Bis dahin nur öffentliche Dokumente und erfundene Fälle nutzen. Ein begründetes Nein zur Messbarkeit ist ein verwertbares Ergebnis.

Grundlage sind [#21](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/21), die Punkte 30 und 31 in [#72](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72) und [F1.1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/pilot/f1/README.md). Dieser Vorschlag ergänzt die Protokolle. Er ist weder registriert noch freigegeben. Forschungsdaten, sichere Ablage und unabhängige Voten stehen aus.

## 02 · Welche Zeit zählt?

Drei Termine erfüllen verschiedene Zwecke. **Der Ausgangsmonat B bestimmt, wen wir untersuchen. Der Informationsschluss bestimmt, was das Modell wissen darf. Der Zielmonat bestimmt, wogegen wir es prüfen.** Ein Datensatz von 2013 kann zu spät veröffentlicht worden sein. Eine Zahl aus 2014 kann bereits eine Anpassung enthalten.

| Zeitpunkt | Festlegung und praktische Folge |
|---|---|
| Vor dem ersten glaubwürdigen Signal | B ist der letzte volle Monat vor dem Signal. Das Modell nutzt für Gruppen und Kalibrierung nur Verläufe bis B. Zwölf volle Monatswerte einschließlich B sind das Minimum für die Vorprüfung. |
| Oktober und November 2013 | Am [23. Oktober](https://www.deutschlandfunk.de/wer-hat-angst-vorm-mindestlohn-100.html) berichteten Medien über konkrete Branchenreaktionen. Der [Koalitionsvertrag, S. 68](https://www.bundestag.de/resource/blob/194886/koalitionsvertrag.pdf#page=68) nennt Betrag und Beginn. Eine Ankündigung und ihre tatsächliche Wirkung sind getrennt zu belegen. |
| 31. Dezember 2014 | Äußerste Wissensgrenze. Nur damals veröffentlichte und für den definierten Nutzerkreis zugängliche Fassungen, Rechtsregeln, Tarifpfade und externe Prognosen. Keine tatsächlich realisierte Konjunktur von 2015 oder 2016. |
| Januar 2015 | T ist der erste gesetzliche Geltungsmonat. Für regulär erfasste Arbeit gelten 8,50 Euro brutto pro Zeitstunde gemäß [BGBl. I 2014, S. 1348, Art. 1](https://media.offenegesetze.de/bgbl1/2014/bgbl1_2014_39.pdf#page=4). |
| Januar 2016 | T+12 bezeichnet den Verdienstmonat. Ein Jahresdurchschnitt wäre eine andere Zielgröße. Die Auswertungsstelle dokumentiert Nachmeldungen und spätere Korrekturen getrennt. |

### Ausgangsmonat vor der Einsicht begründen

[F1 nennt Oktober 2013 als Kandidaten](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/pilot/pruefungen/vorlauf/lohn2015.md). Dafür reichen die zwölf Monate von November 2012 bis Oktober 2013. Für September 2013 braucht man bereits Oktober 2012 bis September 2013. Für einen Anlass im März 2013 beginnt der Vorlauf im März 2012.

Zwei Personen prüfen unabhängig datierte Verhandlungstexte, Tarifrundschreiben und Arbeitgeberreaktionen. Sie dokumentieren Betrag, Reichweite, Startfenster, Umsetzungsaussicht und Gegenbelege. Bei Dissens entscheidet eine dritte Person anhand der Belege. Ein glaubwürdiges früheres Signal zieht B vor. Alle Varianten bekommen neu gebildete Gruppen und eigene Nenner. Keine Auswahl nach dem günstigsten Vortrend.

> **Schutz vor späterem Wissen.** Benutzt ein Lohnwert für B auch Meldetage nach B, ist er als reiner Ausgangswert ungeeignet. Das Team prüft deshalb den gesamten Bezugszeitraum jeder Meldung. Ein abgeschnittenes Datum allein genügt nicht.

## 03 · Wen wir zählen und was wir messen

Wir folgen dem [Lohnprotokoll L1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/forschung/p04/lohn.md). Zur Ausgangsgruppe gehört jede Person, die in B mindestens einen nach der untersuchten Regel erfassten Job in Deutschland unter 8,50 Euro hat. Wir fragen, wie die spätere Regel auf die damals beobachteten Merkmale anzuwenden wäre. In B bestand damit noch kein allgemeiner Mindestlohnanspruch.

### Erforderliche Datensätze im geschützten Arbeitsraum

| Ebene und Schlüssel | Pflichtfelder und Prüfungen |
|---|---|
| Quelle und Fassung | Erhebungs-, Melde- und Verdienstzeitraum, erste Verfügbarkeit, Berichtigung, Datenwörterbuch, Prüfsumme, Rechte und zulässige Ausgabe. Historische und revidierte Fassungen trennen. |
| Person × Job × Monat | Stabile pseudonyme Schlüssel auch bei Wechsel. Beginn, Ende, Arbeitsort, Betrieb, Branche, Beschäftigungsform, Tarif, Anspruch, maßgeblicher Stundensatz, laufendes Brutto, Zuschläge, bezahlte Zeit und Sonderzahlungen getrennt. |
| Person × Monat | Vollständigkeit des Jobverzeichnisses, Summe laufender Verdienste, Status und Beleg für Null, Ausfallgrund, Wegzug und Tod. Korrekturen dem Verdienstmonat zuordnen. Doppelzählungen ausschließen. |
| Person × Interview | Nur falls zugelassen. Befragungsdatum, Referenzmonat, Wortlaut, Skalenanker, Sprache, Erhebungsart, Filter, Antwortstatus und Gewichte. Eigene Freigabe für Verknüpfungen. |

### Drei Regeln, die das Ergebnis verändern können

**1. Anspruch je Job prüfen.** Nach der [Originalfassung, §§ 20, 22 und 24](https://media.offenegesetze.de/bgbl1/2014/bgbl1_2014_39.pdf#page=9) unter anderem Alter und Berufsabschluss, Ausbildung, Praktikumsart und Dauer, Langzeitarbeitslosigkeit vor Jobbeginn, Branchentarife und Zeitungszustellung prüfen. Sonderpfade monatsgenau abbilden. Bei ungeklärtem Anspruch keine Zuordnung zur Kontrolle.

**2. Person einmal zählen.** Der niedrigste erfasste Satz bestimmt die Zuordnung. Gleichstände entscheidet erst der höhere Ausgangsverdienst, dann die feste Jobkennung. Ein sicher betroffener Job reicht. Spätere Wechsel, Austritte und Neuzugänge verändern diese Ausgangsgruppe nicht.

**3. Alle abhängigen Jobs summieren.** Nominale Cent einschließlich bezahlter Mehrarbeit und zurechenbarer Zuschläge, ohne Einmalzahlungen, Transfers oder selbstständige Einkünfte. Nachgewiesen kein abhängiger Verdienst ergibt null. Ein verlorener Kontakt oder ein fehlender Nebenjob ergibt eine Lücke. Ein Monatslohn geteilt durch vereinbarte Stunden ist kein sicherer Nachweis des rechtlich maßgeblichen Stundensatzes.

## 04 · Welche Daten den Test tragen könnten

**Keine der bisher geprüften Standardquellen belegt allein den vollständigen Verlauf.** Die erste Aufgabe besteht darin, eine echte monatliche Abrechnung von einem rechnerischen Monatswert zu unterscheiden. Den Stand der drei Voranfragen dokumentiert die [Machbarkeitsprüfung](Machbarkeit.md).

### 1 · IAB und Forschungsdatenzentrum der Bundesagentur für Arbeit

Die [SIAB](https://fdz.iab.de/unsere-datenprodukte/personen-und-haushaltsdaten/siab/) enthält Beschäftigungsepisoden einschließlich geringfügiger Beschäftigung. Der [Datenreport 02/2023](https://doku.iab.de/fdz/reporte/2023/DR_02-23.pdf#page=12) beschreibt korrigierte Stundeninformationen 2010–2014. [Moonlighting and the Minimum Wage, Abschnitt 2](https://doku.iab.de/discussionpapers/2023/dp0823.pdf#page=10) zeigt, wie Haupt- und Nebenjobs gemeinsam untersucht werden können.

**Grenze.** Das [Tagesentgelt, FDZ 02/2025, S. 44–45](https://doku.iab.de/fdz/reporte/2025/DR_02-25.pdf#page=46) verteilt gemeldetes Entgelt auf Kalendertage der Ursprungsmeldung. Es kann Sonderzahlungen enthalten. Mit 31 multipliziert liefert es keinen gesicherten Januarverdienst. Ein nachträglich erstelltes Stundenmodul darf nicht ungeprüft in das Modell von 2014 einfließen.

**Nachtrag vom 22.12.2026.** Laut [Auskunft des IAB](Machbarkeit.md#auskunft-des-fdz-der-ba-im-iab) bietet das FDZ weder die angefragten Monatsabrechnungen noch eine SIAB-Fassung mit dem benötigten historischen Stand und Merkmalsumfang an. Archivierte Fassungen sind begründeten Replikationsfällen vorbehalten.

> **Eigene Begleitfrage zu Beschäftigung.** Für welchen Anteil der Ausgangsgruppe liegt am 31. Januar 2016 mindestens eine Beschäftigungsmeldung vor? Das IAB hält diese Frage grundsätzlich für untersuchbar. Vor einem Antrag brauchen wir eine wissenschaftliche Einrichtung mit eigenem Auswertungsteam und eine belastbare Zuordnung der niedrig entlohnten Personen im Ausgangsmonat. [Zählweise und Grenzen](Machbarkeit.md#auskunft-des-fdz-der-ba-im-iab)

### 2 · DIW Berlin und SOEP

Das [DIW dokumentiert](https://www.diw.de/de/diw_01.c.504489.de/soeben_veroeffentlicht__soep_version_30__1984-2013.html) für Dezember 2014 die Freigabe von **v30beta** bis 2013. Für die damalige neue Stichprobe M waren die Gewichte vorläufig. Die endgültige v30 vom Mai 2015 ist eine andere Fassung. Archivzugang, Feldliste, Gewichte und stabile Verknüpfbarkeit über Versionen erfragen.

Die Personenfragebögen [2013, Frage 77](https://www.diw.de/documents/publikationen/73/diw_01.c.570648.de/diw_ssp0180.pdf#page=20) und [2016, Frage 81](https://www.diw.de/documents/publikationen/73/diw_01.c.571045.de/diw_ssp0345.pdf#page=19) erheben den Vormonat. Im Februar 2016 Befragte können Januar abbilden. Die Welle insgesamt kann das nicht. Interviewauswahl, Nebentätigkeiten und fehlende Monatsfolgen begrenzen L1. Die soziale Begleitfrage bleibt lohnend.

### 3 · Statistische Ämter und mögliche Abrechnungspartner

**Nachtrag vom 22.12.2026.** Laut [FDZ-Auskunft](Machbarkeit.md#auskunft-der-statistischen-ämter) scheiden die damaligen Verdiensterhebungen als Quelle für den Januarverdienst der Ausgangsgruppe aus. Sie erfassen den April und erlauben nur die Verknüpfung von Betrieben über die Zeit. Für einen eigenen Betriebsvergleich siehe [Ohlerts Betriebspanel 2014/15](https://doi.org/10.1515/jbnst-2024-0025).

Offen bleibt, ob andere Stellen echte Monatsabrechnungen einschließlich paralleler Jobs und Betriebswechsel bereitstellen können. Aus dem Ausscheiden aus einer einzelnen Lohnbuchhaltung lässt sich keine Erwerbslosigkeit ableiten.

## 05 · Wie wir zwei Verläufe simulieren

Wir bauen die Rechnung schrittweise auf. Alle Varianten verwenden dieselben Personen, denselben Informationsstand und dieselben externen Annahmen. Für jeden Lauf speichern wir das erwartete Brutto im Januar 2016 mit und ohne Mindestlohn sowie die Differenz. **Die einfachste plausible Rechnung ist der Maßstab für den zusätzlichen Aufwand.**

| Modell | Vorgehen vor Einsicht in die Prüfdaten |
|---|---|
| R0 · Ohne zusätzlichen Eingriff | Ausgangsjobs und bezahlte Stunden beibehalten. Bereits verbindliche Tarifschritte fortschreiben. Für den Rest dieselbe vorab festgelegte Lohnfortschreibung in allen Läufen verwenden. Fehlt ein belastbarer Pfad, konstante Nominallöhne ausdrücklich als Szenario ausweisen. |
| R1 · Feste Stunden | R0 mit gesetzlicher Untergrenze je berechtigtem Job und Monat, allen bekannten Übergängen und vollständiger Einhaltung. Nur die verbleibende Lücke schließen. Zeiten, Jobs und sonstige Bezüge bleiben gleich. Die Differenz R1 minus R0 ist die einfache Wirkungsreferenz. |
| M · Bewegliche Erwerbsverläufe | Monatlich Übergänge zwischen Beschäftigungsformen, Jobwechsel, zusätzliche Jobs, Austritt und Wiedereintritt modellieren. Bedingte Stunden und Verdienste je Job fortschreiben. Den identischen Algorithmus mit und ohne gesetzliche Änderung ausführen. |

### Ein erster umsetzbarer Modellvorschlag

Für M zunächst ein diskretes Übergangsmodell je Person. Der Zustand enthält Hauptbeschäftigungsform einschließlich ohne Job und einen Nebenjobindikator. Monatliche Übergangswahrscheinlichkeiten mit einer multinomialen Regression schätzen. Ausgangslohn, Dauer, Branche, Region und Kalendermonat gehen als vorab definierte Merkmale ein. Bedingte Stunden und Löhne gemeinsam aus vergleichbaren früheren Verläufen ziehen. Betriebswechsel und Mehrfachjobs müssen im gezogenen Verlauf erhalten bleiben.

Nur ausreichend lange frühere Monatsfolgen zur Schätzung nutzen. Personen und verbundene Betriebe der verdeckten Prüfung bei der Kalibrierung ausschließen. Mehrere historische Starttermine mit gleichem Horizont aufrollen. Jede Trainingsperiode endet vor ihrem Prüffenster. Varianten und Parameterwahl ausschließlich anhand dieser älteren Fenster festlegen. Zwölf Vorwerte für die Trendprüfung reichen dafür allein nicht aus.

**Reformreaktionen sind eine eigene Annahme.** Aus normalen Übergängen lässt sich die Reaktion auf eine neue nationale Lohnuntergrenze nicht lernen. Nur bis zum Informationsschluss zugängliche Evidenz mit begründetem Übertragungsweg für Stunden, Einhaltung, Austritt und Lohnabstände zulassen. Ohne solche Evidenz R1 und getrennte Szenarien zeigen. Kein nachträglich passender Hauptwert.

> **Abgabe.** Beide Pfade mit gleichen Zufallszahlen paaren. Mittelwerte, Vorzeichen, Intervalle, Ausfallannahmen und Unterschiede zu R1 getrennt hinterlegen. Bei identischer Rechtsregel muss die paarweise Differenz exakt null sein.

## 06 · Woran wir eine Wirkung erkennen würden

Die Zielgröße ist das mittlere Monatsbrutto der Ausgangsgruppe mit Reform abzüglich ihres hypothetischen Bruttos ohne Reform, jeweils im Januar 2016. Diesen zweiten Wert beobachten wir nie. Eine vom Modell getrennte Analyse schätzt deshalb zunächst nur einen **Unterschied der Veränderungen**.

### Festgelegter Vergleich aus P04

Innerhalb jeder Kombination aus Ausgangsarbeitsmarktregion, Branche und Beschäftigungsform die mittlere Änderung seit B unterhalb der Grenze berechnen. Die entsprechende Änderung im Vergleichsband abziehen. Alle Personen innerhalb einer Gruppe und Schicht zählen gleich. Schichtergebnisse nach dem Anteil der ursprünglich Betroffenen gewichten. Ohne belegte Auswahlgewichte gilt die Aussage für die Untersuchungspopulation.

| Rolle | Maßgeblicher Stundenlohn in B | Zweck |
|---|---|---|
| Betroffene | unter 8,50 € | Feste Ausgangsgruppe |
| Hauptvergleich | 8,50 bis unter 9,35 € | Vorab festgelegter Kontrast |
| Eng | 8,50 bis unter 8,925 € | Besondere Nähe zur Grenze |
| Fern | 9,35 bis unter 10,20 € | Andere Entfernung, andere Zusammensetzung |

Vor der Zuordnung keine Rundung. Das enge Band ist Teil des Hauptbands. Alle drei Vergleichsbänder liegen in einem Bereich, in dem [Dustmann und Kollegen, Abschnitt III](https://academic.oup.com/qje/article/137/1/267/6355463) Hinweise auf mitsteigende Löhne finden. Auch die fernere Gruppe kann betroffen sein. Ein nachträglicher Wechsel auf höhere Löhne löst das Problem unterschiedlicher Trends nicht.

### Vier Versuche, den Vergleich zu widerlegen

1. **Vorwegnahme und Aufholung.** Alle zwölf Vorwerte mit Unsicherheit zeigen. Scheintermin B−6 mit Zuordnung in B−11 und Vergleich von B−11 bis B−6. Zusätzlich nach dem Mittel der letzten drei vollständigen Monate einteilen. Frühere Signaltermine separat durchrechnen.
2. **Übertragung.** Tarifabstände, Verflechtungen von Betrieben, Pendelräume und Branchenänderungen untersuchen. Alternativ eine vorab definierte regionale Betroffenheit prüfen. Sie beantwortet eine andere Frage und dient nur der Gegenprüfung.
3. **Auswahl.** Beschäftigte, Wechsler, erwiesene Nullverdienste und fehlende Verläufe je Arm zeigen. Fehlende Vergleichszellen sperren den Gesamtkontrast. Eine Teilpopulation erhält einen eigenen Bericht.
4. **Abweichende Trends.** Plausible Grenzen vorab mit unabhängigen Vorperioden begründen. Einen unauffälligen Vortrend nicht als Beweis werten. Die [Sensitivitätsanalyse nach Rambachan und Roth](https://doi.org/10.1093/restud/rdad018) als methodische Gegenprüfung dokumentieren.

> **Abbruchregel.** Wenn auch nach der Prüfung keine glaubwürdige Gegenwelt übrig bleibt, berichten wir ausschließlich die beobachteten Unterschiede. Eine nationale Beschäftigungswirkung lässt sich daraus nicht ableiten.

## 07 · Wann das Modell überzeugt

### A · Fehler beim beobachteten Verdienst

Für dieselben Ausgangspersonen den vorhergesagten Mittelwert mit Reform minus gemessenen Mittelwert berechnen. **Der absolute Betrag dieses Fehlers** in Cent pro Person und Monat ist das Hauptmaß für A. Das Vorzeichen zeigt Über- oder Unterschätzung. Gegen R1 vergleichen. Zusätzlich absolute Fehler je Ausgangsform und Region mit festen Ausgangsanteilen gewichten. So fallen Fehler auf, die sich im Gesamtmittel aufheben.

### B · Fehler bei der zugeschriebenen Wirkung

Für jeden plausiblen Wert der Wirkung den Abstand zur modellierten Wirkung und zur mechanischen Referenz R1 minus R0 berechnen. Beispiel für die Plausibilitätsprüfung mit C als beobachtetem Unterschied der Änderungen, d als Unterschied der Trends ohne Reform und s als Reformwirkung in der Kontrollgruppe.

> **Wirkung in der betroffenen Gruppe = C − d + s.** Ein mitsteigender Vergleichslohn verkleinert den sichtbaren Abstand. Eine ohnehin stärkere Aufholung der Betroffenen vergrößert ihn. Beide Korrekturen müssen sich auf das Monatsbrutto derselben Schichten beziehen.

**Erfundene Gegenprobe in Euro je Monat.** Bei C = 25 und einem Modellwert von 25 gegenüber einer mechanischen Referenz von 45 sieht der Modellwert zunächst perfekt aus. Alle Zeilen verwenden denselben beobachteten Kontrast. Die letzten beiden Spalten sind absolute Fehler.

| Annahme | d | s | Wirkung | Modell | Referenz |
|---|---|---|---|---|---|
| Parallele Trends, keine Übertragung | 0 | 0 | 25 | 0 | 20 |
| Kontrollgruppe gewinnt ebenfalls | 0 | 10 | 35 | 10 | 10 |
| Zusätzlich schwächerer Trend der Betroffenen | −5 | 10 | 40 | 15 | 5 |

Schon beim dritten Szenario ist die einfache Rechnung näher am Ziel. Die Zahlen begründen keine empirischen Grenzen. Sie zeigen, welche Annahme das Urteil ändern kann.

### Vorschlag für eine vorab zu beschließende Regel

Für A und B getrennt die maximal zulässige Abweichung und den geforderten Mindestvorteil gegenüber der jeweiligen Referenz festlegen. Vorteil ist der absolute Referenzfehler abzüglich des absoluten Modellfehlers. Beide Bedingungen müssen über den gesamten zugelassenen Unsicherheitsbereich gemeinsam halten. Bei überall verfehlter Regel lautet das Urteil »verfehlt«, bei wechselndem Urteil »unentschieden«. Bei fehlender Messung, Identifikation oder Begründung lautet es »nicht prüfbar«.

Diese Regel ergänzt [P10](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/forschung/p10/README.md) als Vorschlag. Ein einzelner Treffer belegt keine allgemeine Prognosegüte. A und B erhalten getrennte Urteile und keinen Gesamtscore.

## 08 · Wie viel Unsicherheit ist tragbar?

### Vor dem ersten Ergebnis festlegen

**Relevanz.** Betroffene und unabhängige Fachleute begründen getrennt, welcher monatliche Betrag eine konkrete Entscheidung verändern würde. Leitung und unabhängige Prüfung dokumentieren die kleinste relevante Änderung δ einschließlich Dissens. Fehlertoleranz und Mindestvorteil je Prüfung sind eigene Entscheidungen. Alle drei Arten von Grenzen bleiben bis zur Begründung offen.

**Präzision.** An unbenutzten früheren Zeiträumen mit realistischen Gruppengrößen und Ausfällen mindestens 2.000 künstliche Durchläufe je Konstellation planen. Null, +δ und −δ, gemeinsame Betriebsschocks, wechselnde Stunden, Lohnmessfehler und selektive Abgänge simulieren. Anteil falscher Treffer, Intervallabdeckung, Halbbreite und Teststärke einschließlich Simulationsfehler berichten. Das sind bei 80 % Teststärke rund 0,9 Prozentpunkte Monte-Carlo-Standardfehler. Bei Grenzfällen Zahl der Wiederholungen erhöhen.

Die [P04-Vorgaben](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/forschung/p04/README.md) sind mindestens 80 % Teststärke bei beiden relevanten Richtungen und geplante Intervallhalbbreite höchstens δ. Für eine spätere bestätigende L1-Anwendung bleibt es bei einem zweiseitigen Test auf 2,5 % Niveau und 97,5-%-Intervall. Der Betreuungspilot behält seinen Anteil. Der Entwicklungsfall verbraucht keinen zusätzlichen Haupttest und erhält kein bestätigendes Gütesiegel.

### Bei einem zulässigen Lauf

1. **Gemeinsame Schwankungen.** Ganze Ausgangsarbeitsmarktregionen mit sämtlichen Personen, Jobs und Monaten 9.999-mal ziehen. Schichtung, Zufallsstart und Abhängigkeitsprüfung vorher festlegen. Quantile 1,25 % und 98,75 % berichten. Bei leeren nötigen Zellen, untrennbaren überregionalen Schocks oder zu wenigen unabhängigen Gruppen die Inferenz aussetzen.
2. **Paarweise Auswertung.** In jeder Wiederholung auf denselben Einheiten Modell, Referenz und Vergleich neu auswerten. Vorab festgelegte Schätzschritte wiederholen. Unsicherheit aus Kalibrierung, Stichprobe, Datenrevision und Verhaltensannahmen getrennt zeigen. Die Spezifikation bleibt unverändert. Prognoseintervalle und Vertrauensintervalle für Wirkungen getrennt beurteilen.
3. **Fehlende Verdienste.** Je Arm und Schicht gilt für das Mittel der Anteil Beobachteter mal deren Mittel plus der fehlende Anteil mal das angenommene Mittel der Fehlenden. Für beide Arme einzeln und gemeinsam variieren. Die Werte zeigen, bei denen Vorzeichen, δ oder Modellurteil kippen. Ohne begründete Obergrenze ist kein geschlossenes Intervall gesichert.

> **Kein nachträglicher Ausweg.** Die Beschränkung auf Beschäftigte mit unverändertem Arbeitgeber darf erklären, wie Selektion wirkt. Sie beantwortet nicht die Frage nach allen ursprünglich Betroffenen.

## 09 · Was wir zusätzlich über Menschen lernen

Dass der Monatslohn steigt, kann mit weniger Stunden, einem zweiten Job oder höherem Arbeitsdruck einhergehen. Wir wollen diese Verläufe sichtbar machen. Es gibt keinen Umrechnungsschlüssel von Euro in Lebenszufriedenheit.

| Frage | Beobachtung und Grenze |
|---|---|
| Wer arbeitet noch? | Anteil der Ausgangsgruppe in abhängiger Beschäftigung, beim selben Betrieb, nach Wechsel und ohne nachgewiesenen Status. Abgang aus einem Betrieb und Abgang aus Beschäftigung unterscheiden. |
| Wer arbeitet wie lange? | Bezahlte Monatsstunden über alle Jobs, Vertragszeit und berichtete tatsächliche Zeit getrennt. Bei nachgewiesenem Ausscheiden null bezahlte Stunden, kein Stundenlohn von null. |
| Wie verteilt sich der Verdienst? | Zusätzlich Median und vorab bestimmte Quantile, Anteil mit Rückgang und Anteil mit Nullverdienst. Minijob, Teilzeit, Vollzeit und Mehrfachbeschäftigung nach Ausgangsstatus. Kleine Zellen schützen. |
| Wie geht es den Betroffenen? | Gegenwärtige allgemeine Lebenszufriedenheit separat. Arbeitszufriedenheit nur unter den jeweils Befragbaren. Arbeitsdruck benötigt eine eigene, vergleichbare Frage. Ohne Messung bleibt er offen. |

### Eigenständige Begleitstudie bei lückenhaften Monatsdaten

**Vorschlag für das SOEP.** In den Altstichproben 2013 vor dem festgelegten Signal befragte abhängig Beschäftigte mit plausibler Lohnzuordnung definieren. Vormonatsbrutto durch die mit 52/12 multiplizierte vereinbarte Wochenstundenzahl teilen. Als Gegenprobe tatsächliche Wochenzeit einsetzen. Fälle mit abweichenden Bezugszeiten, unklarer Berechtigung und Nebenjobs separat ausweisen. Als niedrig gilt ein geschätzter Satz unter 8,50 Euro.

Für dieselben Personen die gegenwärtige Lebenszufriedenheit in [2013, Frage 158](https://www.diw.de/documents/publikationen/73/diw_01.c.570648.de/diw_ssp0180.pdf) und [2016, Frage 175](https://www.diw.de/documents/publikationen/73/diw_01.c.571045.de/diw_ssp0345.pdf) prüfen. Nur die aktuelle 0-bis-10-Angabe verwenden. Interviewmonat, Kontext, Sprache, Erhebungsart und Skalenverständnis nach [P07](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/forschung/p07/README.md) abgleichen. Auch nach Jobverlust weiterverfolgen. Für fehlende Antworten Grenzen mit 0 und 10 rechnen.

Erst bei belegter Vergleichbarkeit die Veränderung der Verteilung und des Mittelwerts zur nahen Lohngruppe explorativ vergleichen. Sonst nur Verteilungen innerhalb vergleichbarer Gruppen und Fassungen. Die [bereits bekannte SOEP-Studie](https://www.diw.de/documents/publikationen/73/diw_01.c.584177.de/diw_sp0969.pdf) dient der Methodenkritik. Eine neue Auswertung mit denselben Befragten ist keine unabhängige Replikation.

> **Eigener Auftrag.** Die Begleitstudie braucht eine eigene Registrierung. Wellen statt Verdienstmonate und angenäherte Löhne ändern die Frage. Auch ein gutes Ergebnis schließt L1 nicht ab.

## 10 · Wer wann welche Daten sehen darf

Die Trennung beginnt vor dem ersten Datenabruf. Das Vorgehen orientiert sich an [Forschung zu Verzerrungen bei Sekundäranalysen](https://doi.org/10.1007/s10654-021-00839-0) und am [Forschungsauftrag P01](https://github.com/kaispriestersbach/deutschland-durchgerechnet/blob/dbfe608b6267a29cd91dc7dab5bdb144a6c960a6/forschung/p01/README.md). Wir protokollieren für jede Person bekannte Studien, frühere Zugriffe und Interessenkonflikte. Eine bloße Zusicherung, die Literatur zu ignorieren, genügt nicht.

| Schritt | Zugriff, Ergebnis und Kontrollpunkt |
|---|---|
| 1 · Rollen benennen | L leitet und entscheidet, U prüft unabhängig. A und B sichten Quellen getrennt, D schlichtet. T verantwortet den Code, Z den Zugang. Niemand gibt die eigene Arbeit frei. Die Auswertung der Zielwerte übernimmt eine vom Modellteam getrennte befugte Person. |
| 2 · Bereiche trennen | Z richtet nach Genehmigung in der zugelassenen Umgebung einen Eingabebereich und einen gesperrten Prüfbereich ein. Modellteam nur mit historischen Eingaben und Kunstfällen. Keine späteren Austrittsmarker, bereinigten Gewichte, Ausfallzahlen, Dateinamen mit Ergebnissen oder zusammenfassenden Zielwerten. |
| 3 · Analyseplan hinterlegen | Version, Rechte, Quellen, B, Gruppenregeln, Vergleich, Ausfallplan, Schwellen, simulierte Präzision, Zufallsstarts, Auswertungsprogramm und Abweichungsregeln unabhängig datieren, etwa in einem externen Register. Keine geschützten Inhalte öffentlich hinterlegen. |
| 4 · Abgabe versiegeln | Vor dem Öffnen Modell und beide Referenzen, Prognosen je vorab definierter Gruppe, Intervalle und erwartete Reformdifferenz mit Prüfsummen bei Z abgeben. Unabhängige Auswertung hinterlegt ihren Code getrennt und kennt die Modellwerte bis zum Abschluss der Vergleichsschätzung nicht. |
| 5 · Einmal zusammenführen | Z prüft Rechte, Rollen und Prüfsummen. Getrennte Auswertung erzeugt zunächst den Zielbericht, versieht ihn mit Zeitnachweis und führt erst dann beide Teile zusammen. U wiederholt Stichproben und Gegenproben. Z kontrolliert jede zulässige Ausgabe, L entscheidet je Aussage. |

**Bei einem Datenleck** Zeitpunkt, betroffene Felder und Personen dokumentieren. Jeden betroffenen Test als Entwicklung einstufen. Eine unverbrauchte Reserve nur nutzen, wenn sie zuvor unabhängig abgegrenzt wurde. Bei Programmfehlern ursprüngliche Ausgaben aufbewahren und Korrekturen als neue Fassung kennzeichnen. Keine zweite verdeckte Chance mit denselben Zahlen.

**Veröffentlichung.** Auch Nullbefunde, verfehlte Ziele und Abbrüche berichten. Nur freigegebene Aggregate, Code ohne Forschungsdaten, Datenbeschreibung und Abweichungsprotokoll veröffentlichen. Keine Mikrodaten, Zugriffsschlüssel, persönlichen Erklärungen oder gesperrten Ausgaben ins öffentliche Repository.

## 11 · Die ersten zehn Arbeitstage

**Ziel ist eine schriftliche Entscheidung pro Prüfauftrag.** Das erste Arbeitspaket benötigt keine Zielwerte. Die Frist gilt für unsere Dokumentenprüfung. Rückmeldungen von Datenstellen oder externe Voten sind darin nicht eingeplant.

| Tage | Zuständigkeit und Arbeit | Prüffähiges Ergebnis |
|---|---|---|
| 1–2 | Projektkoordination und T trennen bekannte Resultate von möglichen neuen Auszügen. Rollen, Interessen und noch fehlende Mandate erfassen. | Liste des Vorwissens, Zuordnung der Zuständigkeiten und ausdrücklich gesperrte Werte. |
| 3–4 | A und B prüfen getrennt die datierten Signale und die historische Rechtsfassung. D klärt strittige Zuordnungen. | Kandidat für B mit Gegenposition, Vorfenster und Fallkatalog für Ausnahmen. Ohne Besetzung nur Vorarbeit. |
| 3–5 | Z prüft parallel die Dokumentation der Datenanbieter. Für jedes Pflichtfeld Bezug, Lieferdatum, Version und Messfehler eintragen. | Feldliste mit Belegen, Lücken und konkreten Rückfragen. Keine Datenübermittlung. |
| 6–7 | T und Analyse bauen eine getrennte Abgabe mit Kunstfällen nach. Fehlender Nebenjob, Nullverdienst, später korrigierte Fassung und Übertragung auf Kontrollen als Fehlerfälle verwenden. | Prüfprotokoll mit erwarteter Sperre je Fall. Die Auswertung muss die Rangumkehr aus Abschnitt 7 reproduzieren. |
| 8–9 | Methodenprüfung legt den Entwurf für Ausfallgrenzen, Schwellenfindung und Präzisionssimulation vor. Abhängigkeiten und Kosten bei Datenstellen getrennt erfassen. | Liste der noch zu begründenden Parameter. Kostenangebot und Wartezeiten dürfen offen bleiben. |
| 10 | L und U bewerten die Messbarkeit getrennt. Ohne Besetzung bleibt der Sachstand vorläufig. | Je Ziel eine Entscheidung mit Beleg, nächster verantwortlicher Person und Termin zur erneuten Prüfung. |

### Drei mögliche Entscheidungen

**Vollständigen Test vorbereiten.** Historische Eingaben, exakte Verdienstmonate, Anspruch, alle Jobs und nachgewiesene Abgänge sind grundsätzlich verfügbar. Nun Rechte, Stichprobenqualität, Vergleich und Präzision prüfen.

**Frage eingrenzen.** Bei vollständiger Zielmessung ohne historische Eingaben ist nur eine rückblickende Analyse möglich. Bei fehlender Gegenwelt bleibt A möglich. Bei bloßen Meldespannen separat die Wahrscheinlichkeit einer registrierten Beschäftigung am 31. Januar 2016 untersuchen. Ohne geeignete Ausgangsgruppe keine Zuordnung zum Mindestlohn.

**Zurückstellen.** Fehlt auch für die engere Frage eine tragfähige Messung, die Lücke mit Quelle und Bedingung für eine Wiederaufnahme veröffentlichungsfähig dokumentieren. Eine ausstehende Antwort bleibt offen.

## 12 · Vom Datenzugang zum Ergebnisbericht

Die Pakete sind Planungsschätzungen in Personentagen (PT), keine Zusagen. Start jeweils erst nach dem vorigen Nachweis. Die ersten zehn Arbeitstage können mehrere Personen parallel beschäftigen. Die späteren Pakete setzen die projektweiten Entscheidungen voraus.

| Paket | Umfang | Verantwortlich und Abnahmekriterium |
|---|---|---|
| 0 · Machbarkeit | 8–12 PT | Koordination, A/B, T und Z liefern den Vorbericht aus Abschnitt 11. L und U entscheiden bei vorhandenen Mandaten über das weitere Vorgehen. |
| 1 · Vereinbarungen | 4–8 PT | Z und Träger klären Zwecke, Recht, sichere Umgebung, Verknüpfungen, Aufbewahrung, Löschung und Export. Ohne schriftliche Genehmigung keine Einzeldaten. |
| 2 · Ausgangslage | 8–12 PT | Analyse und T reproduzieren den historischen Stand, prüfen Lohnklassen, Zellen, Ausfälle, Gewichte und Wechsel. Z bestätigt die Trennung von Eingaben und Prüfung. |
| 3 · Modell und Prüfung | 12–20 PT | Modellteam und getrennte Auswertung implementieren R0, R1, gegebenenfalls M, Vergleich und Präzisionssimulation. U prüft die Gegenproben. L zeichnet den Plan vor der Abgabe ab. |
| 4 · Öffnung | 4–6 PT | Z und getrennte Auswertung dokumentieren Abgabe, Vergleich, einmalige Zusammenführung und Abweichungen. Bei Sperre Abbruchbericht. |
| 5 · Replikation | 5–8 PT | Unabhängige Prüfung und Leitung dokumentieren Reproduktion, Fehler, Unsicherheit und Grenzen. Z genehmigt die zulässigen Ausgaben. |

**Gesamtansatz für den vollständigen Weg 41–66 PT.** Ohne Wartezeiten, Gebühren, Beschaffung neuer Daten, gesonderte SOEP-Begleitstudie und bereits geplante projektweite Prüfungen. Die Spanne nach Paket 0 mit den tatsächlichen Anforderungen neu kalkulieren. Kosten ergeben sich aus PT je Rolle mal vereinbartem Satz zuzüglich Gebühren und Infrastruktur.

### Anschluss an den bestehenden Entwicklungsplan

Die [Designprüfung #41](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/41) und der [Startbeschluss #42](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/42) bleiben offen. Die Grenzen gehören zu [#1](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/1). Vor regulärem Datenbetrieb gelten die Pilotentscheidung [#16](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/16), der Zugang [#17](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/17), die Stichprobenprüfung [#18](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/18) und die Verteilungsprüfung [#20](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/20). Vorarbeiten schließen keine dieser Aufgaben.

> **Abnahme von #21.** Punkt 30 braucht die belegte historische Eingabefassung und fixierte Ausgangsgruppen. Punkt 31 braucht die tatsächlich ausgeführten Gegenproben mit dokumentierten Grenzen. Der Plan allein erfüllt keinen der beiden Punkte. Auch nach erfolgreicher Prüfung bleibt die Übertragbarkeit auf spätere Reformen eine eigene Frage.
