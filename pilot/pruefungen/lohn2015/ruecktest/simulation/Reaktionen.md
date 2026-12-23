# Wie verändert der Mindestlohn den Monatsverdienst im Modell?

**Deutschland durchgerechnet · Mindestlohn 2015 · Entwicklungsrechnung vom 22.12.2026**

Im bisherigen Modell sinkt das Monatsbrutto je Ausgangsperson um **6,20 €**. Nehmen wir nur das zusätzlich angenommene Austrittsrisiko heraus, bleiben **−0,66 €**. Die beiden neuen Rechnungen mit Studienwerten ergeben **−18,62 €** und **+12,21 €**. In beiden Rechnungen sinkt die bezahlte Arbeitszeit um ungefähr drei Stunden im Monat. Der entscheidende Unterschied ist, wessen Stundenlohn wie stark steigt.

Die Beträge gelten für **720 künstliche Personen im Januar 2016**. Wir vergleichen in jedem Szenario mit denselben Lebensläufen ohne zusätzlichen Eingriff. Es gibt keinen empirisch abgesicherten Eurobetrag für Deutschland. Auch die beiden Vorzeichen bilden keine Unter- und Obergrenze.

## 1 · Wie sich das Ergebnis zusammensetzt

| Regel für Januar 2016 | Änderung Stunden | Änderung Brutto | Simulationsfehler des Mittels |
|---|---:|---:|---:|
| Bisherige Reaktion | −2,73 | −6,20 € | 1,03 € |
| Bisherige Reaktion ohne zusätzliches Austrittsrisiko | −2,03 | −0,66 € | 0,17 € |
| Volle Anhebung auf 8,50 € bei unveränderten Stunden | 0,00 | +18,40 € | 0,36 € |
| A · Nur Anpassung der Löhne in einzelnen Jobs | 0,00 | +7,35 € | 0,14 € |
| A · Mit Anpassung der Stunden | −3,06 | −18,62 € | 0,30 € |
| B · Nur Lohnreaktion der früheren Gruppen | 0,00 | +44,41 € | 0,49 € |
| B · Mit Anpassung der Stunden | −3,32 | +12,21 € | 0,10 € |

Die Zeilen sind Alternativen. Nur innerhalb von A oder B lässt sich der jeweilige Stundenbeitrag durch Subtraktion berechnen. In A kostet er rund 26 €, in B rund 32 €. Die Fehlerspalte erfasst ausschließlich die Streuung der 16 Simulationsstarts bei festen Parametern. Sie unterschätzt die gesamte Unsicherheit erheblich.

**Austritte.** Bisher erhöht das Modell bei einer bindenden Lohnlücke und positivem Los das monatliche Austrittsrisiko um 0,35 Prozentpunkte. Das senkt die Beschäftigungsquote der Ausgangsgruppe im Januar um 0,67 Prozentpunkte. Ohne diesen Zuschlag steigt das Ergebnis um 5,54 €. Reguläre Abgänge, Wiedereinstiege und Betriebswechsel laufen weiter.

Für die neuen Rechnungen setzen wir den Zuschlag auf null. [Bonin et al., Tabelle 4.7](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2#page=92) finden für den Verbleib keinen statistisch eindeutigen Reformunterschied. Ihr Probit-Koeffizient −0,06 (SE 0,14) ist keine Änderung in Prozentpunkten. [Dustmann et al., Tabelle II C](https://academic.oup.com/qje/article/137/1/267/6355463) berichten für unten gegen oben +0,8 Prozentpunkte Beschäftigung und im früheren Vergleich +0,2. Beide Arbeiten messen Endzustände. Eine monatliche Austrittsrate lässt sich daraus allein nicht bestimmen. Der Nullzuschlag ist eine Vergleichsannahme.

## 2 · Welche Studienwerte wir verwenden

| Größe 2014 bis 2016 | Sozialversicherungspflichtig | Geringfügig |
|---|---:|---:|
| Vertragliche Arbeitszeit | −2,54 (1,95) | −13,47 (8,17) |
| Tatsächliche Arbeitszeit | −1,27 (2,04) | −13,42 (8,49) |
| Vertraglicher Stundenlohn | +4,57 (2,99) | +15,51 (6,90) |
| Monatsbrutto, separat zur Kontrolle | +3,54 (3,51) | +13,14 (9,21) |

Einheit jeweils 100 × logarithmischer Koeffizient, Standardfehler in Klammern. −13,47 entspricht nach Umrechnung rund −12,6 %. Bei einer Prozentänderung verwenden wir den Faktor exp(Koeffizient / 100).

- **Arbeitszeit.** [Bonin et al. (2018), Tabellen 4.9–4.11 und 8.14](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2) und [Burauel et al. (2020), Arbeitszeit, Tabellen 10 und 11](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0081/html) gehören zum selben Forschungszusammenhang. Die stärkere Evidenz für kürzere Vertragszeiten bei sozialversicherungspflichtig Beschäftigten betrifft 2015. Die beiden ausgewählten Vertragsschätzungen für 2016 unterscheiden sich auf dem 5-%-Niveau nicht eindeutig von null. Bei geringfügiger Beschäftigung liegt schon der frühere Vergleich 2012–2014 bei −11,98 (7,69).
- **Löhne und Übergänge.** [Burauel et al. (2020), Tabellen 5 bis 8](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) verwenden ebenfalls SOEP v33. Bei geringfügig Beschäftigten stehen in Tabelle 8 nur 163 Beobachtungen der betroffenen und 55 der Vergleichsgruppe für 2014. Die Stunden- und Lohnarbeiten überschneiden sich in den Daten. Auswahl, Kontrollvariablen und Zeitvergleiche sind verschieden. Die Kombination ist eine Modellannahme. Die Kovarianzen fehlen.
- **Ergänzende Prüfung.** [Caliendo et al., Tabelle 2](https://d-nb.info/1273431677/34#page=18) berichten im untersten regionalen Quintil für 2015 −0,056 bei tatsächlichen Stunden und +0,015 beim Monatsbrutto je Einheit der normierten regionalen Intensität. Wegen der anderen Gruppierung verwenden wir diese Werte nicht als individuelle Kürzung. Die [frühere Gegenprüfung](../../README.md) beschreibt die Abgrenzung.

Wir nutzen frei zugängliche Tabellen gezielt für die Einführung 2015. Eine systematische Doppelsichtung und eine unabhängige Prüfung stehen aus. Die Texte erschienen nach dem historischen Informationsschluss vom 31.12.2014. Die Ergebnisse eignen sich nur für die nachträgliche Entwicklung.

## 3 · Warum die Jobregel A an ihre Grenzen stößt

Von den im SOEP 2014 unter 8,50 € bezahlten Personen hatten 2016 laut Tabelle 5 der Lohnstudie 21,7 % keinen Job und 23,5 % weiterhin weniger als 8,50 € Stundenlohn. Unter den dann Beschäftigten sind das **23,5 / 78,3 = 30,01 %**. Dazu können Jobwechsel, Messfehler und andere Übergänge beitragen. Daraus lässt sich keine Quote von Rechtsverstößen ablesen.

Für die Anpassung setzen wir die beiden Befragungsjahre näherungsweise mit Juni 2014 und Juni 2016 gleich. Im Modell teilen wir Brutto einschließlich laufender Zulagen durch die bezahlten Stunden des ersten Jobs. Ohne Eingriff liegen in den acht Lernläufen 49,96 % der weiter oder wieder Beschäftigten unter der Grenze. Um auf 30,01 % zu kommen, müsste der Lohn bei **39,92 %** der verbleibenden Fälle angehoben werden. Das ist eine vom Modell abhängige Wahrscheinlichkeit. Sie ersetzt in A versuchsweise die früheren 90 %. Auf den gesetzlichen Status einzelner Fälle schließen wir daraus nicht.

**Wie wir die Stunden anpassen.** Wir vergleichen Personen unter 8,50 € mit Personen ab 8,50 € bis einschließlich 10 € im Ausgangsjahr. Für jede Ausgangsform berechnen wir, um wie viel häufiger die untere Gruppe im Zieljahr eine Anhebung erhält. Wir zählen die spätere kurze und die spätere längere Beschäftigung getrennt. Das ergibt zwei Gleichungen für die beiden gesuchten Änderungen der logarithmierten Stunden.

| Ausgangsform | Anhebung in längerem Job, Differenz | Anhebung in kurzem Job, Differenz | Stundenkontrast als Ziel |
|---|---:|---:|---:|
| Teil- oder Vollzeit | 14,62 Prozentpunkte | 0,82 Prozentpunkte | −2,54 |
| Kurz | 2,13 Prozentpunkte | 11,51 Prozentpunkte | −13,47 |

Weil nur so wenige Jobs den Gruppenunterschied tragen, müssten bei einer Anhebung die Stunden im längeren Job um **10,3 %**, im kurzen Job um **68,3 %** sinken. Diese extremen Einzelreaktionen sind rechnerische Konsequenzen der Regel. Die Studien weisen sie nicht aus. **Wir verwerfen A als Standard.** Dass die Gleichungen in den Lernläufen exakt aufgehen, reicht für eine glaubwürdige Erklärung nicht aus.

## 4 · Wie die Gruppenrechnung B funktioniert

Wir wenden die beiden Studienkoeffizienten für Lohn und vertragliche Stunden auf die frühere Gruppe an. Für die spätere Hauptbeschäftigung einer im Juni 2014 unter 8,50 € bezahlten Person ergibt sich bei damaliger Teil- oder Vollzeit der Faktor exp((4,57 − 2,54) / 100) und bei kurzer Beschäftigung exp((15,51 − 13,47) / 100). Das sind jeweils etwa **2,1 % mehr Brutto**. Die Ähnlichkeit der beiden Ergebnisse folgt aus den gerundeten Schätzungen und kann zufällig sein.

Wir übertragen den Faktor auch nach Betriebs- und Formwechseln. Das ist eine starke Annahme. Der Nebenjob bleibt in B unverändert, ein Monat ohne Beschäftigung bleibt bei null. Die Rechnung ersetzt alle Eingriffe aus A. Sie garantiert keinen bestimmten Stundenlohn für jeden einzelnen Job. Bei Anwendung des gemeinsamen Stundenlohnkoeffizienten +6,47 anstelle der beiden Gruppenwerte sinkt das Januarergebnis auf **+9,05 €**.

## 5 · Wo der Vergleich mit den Studien scheitert

Für diese Gegenprobe verwenden wir neue Zufallsziehungen. Die Monatskoeffizienten gingen in keine der Anpassungen ein. Sie waren bei der Entwicklung bekannt und stammen aus derselben Datenbasis. Der Vergleich ist keine unabhängige Validierung.

| Juni 2014 bis Juni 2016 als Näherung | Studie | A · Jobregel | B · Gruppen |
|---|---:|---:|---:|
| Ohne Beschäftigung am Ende | 21,70 % | 5,54 % | 5,54 % |
| Unter 8,50 € unter den am Ende Beschäftigten | 30,01 % | 30,76 % | 18,21 % |
| Kontrast beim Stundenlohn | +6,47 | +0,88 | +8,04 |
| Kontrast beim Monatsbrutto | +6,58 | −5,73 | +2,03 |

Die ersten beiden Zeilen beziehen sich auf die frühere Gruppe unter 8,50 €. Die letzten beiden zeigen 100 × Log-Koeffizient bzw. den modellierten Unterschied der mittleren Log-Änderungen gegenüber der höheren Gruppe. Das Modell bildet weder die Regressionskontrollen noch die früheren Vergleichsfenster nach. Bei B ergeben sich die Gesamtwerte aus dem künstlichen Gruppenmix.

B liegt beim Monatsbrutto näher am veröffentlichten Gesamtwert, verfehlt ihn aber um 4,55 Punkte. Schon getrennt nach Beschäftigungsform stehen +2,03 und +2,04 den separat geschätzten +3,54 und +13,14 gegenüber. Beim Anteil unter der Grenze liegt A näher. **Beide Modelle unterschätzen im ursprünglichen Mobilitätsprofil die Nichtbeschäftigung deutlich.** Der Abstand von 16,16 Prozentpunkten ist ein Fehler beim Vergleich von Niveaus. Wir dürfen ihn nicht als zusätzlichen reformbedingten Jobverlust ansetzen.

## 6 · Was der Ausgangslohn verändert

Die Kunstgruppe beginnt im Oktober 2013 bei einem durchschnittlichen Grundlohn von 8,072 €. [Burauel et al., Abschnitt 5.1](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) nennen für ihre Gruppe 2014 rund 6,90 €. Wir senken deshalb in einer nachträglichen Gegenprobe den Grundlohn der anfänglichen Hauptjobs aller 720 Betroffenen im Vorlauf um 1,17 €. Personen, Zufallszahlen, vereinbarte Sockel und Angebote neuer Jobs bleiben gleich. Die 2014er Gruppe kann sich dabei ändern.

| Januar 2016 | Bisheriges Ausgangsniveau | Tieferes Ausgangsniveau |
|---|---:|---:|
| Bisherige Reaktion | −6,20 € | +29,88 € |
| Bisherige Reaktion ohne zusätzliche Austritte | −0,66 € | +36,60 € |
| Volle Anhebung ohne Stundenänderung | +18,40 € | +63,85 € |
| A · Gleiche Parameter wie zuvor | −18,62 € | −6,00 € |
| A · Erneut an die Studienwerte angepasst | −18,62 € | +3,23 € |
| B · Gruppenrechnung | +12,21 € | +12,96 € |

Der **reine Wechsel des Ausgangsniveaus** erhöht die alte Rechnung um 36,08 €. In A sind es bei unveränderten Parametern 12,62 €. Erst die erneute Anpassung von A auf eine Anhebungswahrscheinlichkeit von 47,56 % und andere Stundenreaktionen hebt den Betrag über null. In B ist die prozentuale Anpassung schon vorgegeben. Dort wirkt die größere Lohnlücke nur indirekt über Gruppenzugehörigkeit und Höhe des Ausgangsbruttos.

Die Gegenprobe trifft das Niveau der Studie nur näherungsweise. Unter den im Juni 2014 unter 8,50 € Bezahlten verschiebt sich der mittlere Modelllohn einschließlich Zulagen von 8,10 € auf **7,16 €**. Neue Jobs, die Modelluntergrenze beim jährlichen Lohnsprung und die Auswahl wirken mit. Das frühere Datum, die enge Verteilung und die künstliche Besetzung der drei Jobformen bleiben Unterschiede. Auch nach erneuter Anpassung liegt A beim späteren Monatskontrast bei −2,73 statt +6,58.

## 7 · Wie empfindlich die Ergebnisse sind

| Raten für Abgang, Wechsel und Wiedereinstieg | Bisher | Ohne zusätzliche Austritte | A · Jobregel | B · Gruppen |
|---|---:|---:|---:|---:|
| Ursprüngliches Modell | −6,20 € | −0,66 € | −18,62 € | +12,21 € |
| IAB-Bestand | −13,76 € | +0,09 € | −21,77 € | +11,91 € |
| IAB-Neuzugänge | −2,66 € | −0,43 € | −10,68 € | +6,61 € |
| IAB-Umwandlungen | −8,91 € | −0,33 € | −19,23 € | +11,20 € |

Die drei [IAB-Profile](Kalibrierung.md) werden jeweils auf das gesamte Panel übertragen. A behält die am ursprünglichen Profil angepassten Parameter. Keines der Profile beschreibt genau unsere Zielgruppe.

- **Andere Stundendefinition.** In A ergibt die Übertragung tatsächlicher statt vertraglicher Stunden −8,01 €. Die Fortschreibung der Vertragseffekte von 2015 ergibt −37,26 €. Bezahlte, tatsächlich geleistete und vereinbarte Stunden können sich unterscheiden.
- **Lohnübertragung.** Mit einem zusätzlichen Faktor exp(0,015) zwischen 8,50 € und unter 9,35 € erreicht A −14,71 €. [Dustmann et al., Tabelle II A](https://academic.oup.com/qje/article/137/1/267/6355463) vergleichen eine wesentlich breitere mittlere Gruppe mit einer höheren. Wir verwenden die Zahl nur als Stresstest.
- **Unsichere Schätzwerte.** Verschieben wir beide Stundenkoeffizienten gleichzeitig um je einen Standardfehler nach unten und oben, ergibt A −32,05 € und −1,27 €. Verschieben wir in B zusätzlich die beiden Lohnkoeffizienten gleichgerichtet, ergeben sich −29,88 € und +58,62 €. Das sind bewusst gleichgerichtete Rechenbeispiele ohne bekannte gemeinsame Verteilung. Daraus ergibt sich kein Konfidenzintervall.
- **Unterschiedliche Jobformen.** Für anfangs kurze Jobs, Teilzeit und Vollzeit betragen die Mittel in A −25,82 €, −13,64 € und −16,41 €. In B ergeben sich +8,96 €, +12,36 € und +15,30 €. Die Zuordnung kurzer Jobs zur geringfügigen Beschäftigung und der übrigen zur Sozialversicherung ist eine Näherung. Im Modell ist sie kein geprüfter sozialrechtlicher Status.

## 8 · Entscheidung und Reproduktion

Wir behalten die ursprünglichen Regeln als dokumentierten Vergleich. A scheitert an extremen Einzelreaktionen und einem falschen Vorzeichen im Monatsvergleich. B dient als zweiter Vergleich für die Größenordnung einer Gruppenreaktion. Auch B trifft den Anteil unter der Schwelle und das Niveau der Beschäftigung unzureichend. **Für die nächste Modellfassung haben die Lohnverteilung vor der Reform und der Verbleib der damaligen Niedriglohngruppe Vorrang.** Insbesondere sollten wir vor der Reform beobachten, wie oft Personen auch ohne neue Regel in höhere Lohnklassen wechseln.

Die Januarfrage behält alle im Oktober 2013 ausgewählten Kunstpersonen einschließlich Erwerbsunterbrechungen, Betriebswechseln und Nebenjobs. Für den Studienvergleich benutzen wir dagegen das gesamte Kunstpanel und bilden die Gruppen im Juni 2014 neu. Die Log-Vergleiche setzen Beschäftigung an beiden Juni-Terminen voraus. Die Studienzeitpunkte sind Näherungen für die SOEP-Wellen. Für den Januar wenden wir die geschätzte Anpassung als Niveauänderung einmal an. Ein monatlicher Aufbau ist aus den Tabellen nicht bestimmbar.

Die 24 Regionen und die Ausgangspersonen bleiben fest. Acht Starts 3001–3008 dienen der Anpassung. Die 16 Starts 2015–2030 sind Zufallskennungen. Pro Start verwenden die Alternativen identische Ziehungen. Die frühere Regel arbeitet mit gerundeten Stunden und festen Losen. In A bilden wir den Erwartungswert über das Los, in A und B lassen wir Stundenbruchteile zu. Die Erweiterung bis Juni verändert keine Ziehung bis Januar. Alle 64 früheren Vergleichswerte aus vier Profilen wurden bis auf Rechenrundung reproduziert.

[Zahlenauszüge](reaktionen.json) · [Berechnung](reaktionen.py) · [Modell](modell.py) · [Tests](../../../../test_reaktionen2015.py) · [Ausgangsversuch](README.md)

Im Projektstamm mit Python ab 3.9 ausführen. Die Rechnung benötigt nur die Standardbibliothek und die lokalen Dateien.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.reaktionen
python3 -B -m unittest pilot.test_reaktionen2015
```

Die Ausgabe liegt unter `output/forschung/reaktionen/Ergebnisse.json`. Empirischer Januarverdienst und kausaler Beitrag bleiben offen. Es gab keinen Zugriff auf geschützte Mikrodaten und keine wissenschaftliche Freigabe.
