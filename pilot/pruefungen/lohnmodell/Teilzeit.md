# Wechsel zwischen Vollzeit und Teilzeit im selben oder in einem anderen Betrieb

**Deutschland durchgerechnet · Entwicklungsrechnung J.1 · 22. Dezember 2026**

Die [Folgerechnung K.1](Lohnwechsel.md) trennt die Übergänge nach Ausgangslohn und untersucht den Lohnzuwachs bei Betriebswechseln.

Im Modell bleiben die meisten Beschäftigten beim Wechsel zwischen Vollzeit und Teilzeit im selben Betrieb. Wie viele Stunden die neue Stelle umfasst, ist für die einzelne Person wichtig. Für das durchschnittliche Monatsplus der gesamten Ausgangsgruppe verändert die getrennte Stundenregel gegenüber einer gemeinsamen Stundenzahl je Zielgruppe das Ergebnis beider Reformen jeweils um **rund einen Cent**.

Gegenüber [I.1](Interaktion.md) ändert sich mehr. Die neue Verteilung der Betriebswechsel verändert auch, wer beim bisherigen Arbeitgeber bleibt und wer ein neues Lohnangebot bekommt. Nach zwölf Monaten sinkt der mittlere Bruttoeffekt von **23,47 auf 23,35 €** für 2015 und von **36,70 auf 36,10 €** für 2022. Die historischen Bruttovergleiche trifft I.1 etwas besser. J.1 eignet sich zur Untersuchung der Wechsel. Als Prognose würde ich die neue Fassung noch nicht bevorzugen.

## Was die Daten für ein Jahr hergeben

[Bachmann et al. (2018), Tabelle 21](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/vergleich-datenquellen.pdf?__blob=publicationFile&v=2#page=56) beobachten im SOEP von 2013 bis 2014 unterhalb von 12 € Stundenlohn 103 Wechsel aus 1.958 Vollzeitstellen und 134 Wechsel aus 1.306 Teilzeitstellen. Der Nenner enthält auch Personen, die später einen Minijob haben oder die Gruppe der abhängig Beschäftigten verlassen. Diese ungewichteten Quoten bleiben wie in [G.1](Normal.md) die Anker für beide Reformen.

| Ausgang → Ziel | SOEP insgesamt | Modell intern | Modell extern | Davon extern unter allen Wechslern |
|---|---:|---:|---:|---:|
| Vollzeit → Teilzeit | 5,26 % | 4,52 % | 0,74 % | 14,03 % |
| Teilzeit → Vollzeit | 10,26 % | 8,49 % | 1,77 % | 17,25 % |

Die mittleren beiden Spalten sind **berechnete Jahreswahrscheinlichkeiten** je Ausgangsform. Sie beruhen auf einer Kombination verschiedener Studien. Intern bedeutet dieselbe Betriebskennung an beiden Stichtagen. Extern umfasst hier auch eine Rückkehr in Beschäftigung bei einem neuen Betrieb nach einer Unterbrechung. Konzerninterne Wechsel über Betriebsgrenzen lassen sich nicht erkennen.

### Wie aus Stellenwechseln Betriebswechsel werden

1. [Gash, Mertens und Romeu Gordo (2010), Anhang A.1 und A.2](https://www.diw.de/documents/publikationen/73/diw_01.c.347227.de/diw_sp0268.pdf#page=35) unterscheiden Wechsel der Stelle im SOEP 1996 bis 2006. Die deutsche Stichprobe umfasst Frauen von 20 bis 59 in Partnerschaften. Unter den Übergängen in Teilzeit entfallen 0,24 von 2,72 Prozentpunkten auf eine andere Stelle, also 8,82 %. In Gegenrichtung sind es 0,39 von 2,88 bzw. 13,54 %. Wir vermuten einen Druckfehler. A.2 beschriftet das vierte Paar erneut als Vollzeit → Vollzeit. Als Teilzeit → Vollzeit ergibt es 2,88 / (22,89 + 2,88) = 11,18 % gegenüber 11,15 % in A.1. Die Differenz ist mit gerundeten Zellen vereinbar. Für die Wechsel aus Vollzeit in Teilzeit ergeben sich 6,61 % gegenüber 6,62 %. Auch bei gleichbleibender Beschäftigungsform gibt es Stellenwechsel.
2. [Knaus und Otterbach (2016), Tabellen A.4 und A.5](https://docs.iza.org/dp9735.pdf#page=30) trennen Stellenwechsel innerhalb des Arbeitgebers und über Arbeitgebergrenzen. Unter Personen mit mehr als 2,5 Stunden Verkürzungswunsch entfallen 2.813 von 3.475 beobachteten Stellenwechseln auf andere Arbeitgeber. Bei Verlängerungswunsch sind es 1.271 von 1.429. Wir multiplizieren diese Anteile mit den Stellenwechselquoten. Bei gleicher Form verwenden wir den gepoolten Anteil. Die Beschäftigten können ihren Stundenumfang auch ohne Stellenwechsel ändern.
3. Für über zwölf Monate durchgehend regulär Beschäftigte ergeben sich so 7,14 % bzw. 12,04 % externe Wechsel unter den jeweiligen Formwechslern. Die Studien zeigen weder dieselbe Personengruppe noch lückenlose Monatsverläufe. Wir verwenden die Anteile näherungsweise für diese Pfade. Die im Modell ansonsten separat erfassten Unterbrechungen sollen so nicht zweimal eingehen. Die Gleichsetzung von Arbeitgeber und Betrieb sowie die Übertragung auf beide Geschlechter, Lohnbänder und Reformen sind Annahmen.
4. Wir potenzieren den Vollzeit- und Teilzeitblock der Monatsmatrix aus G mit zwölf. Jede Jahreszelle multiplizieren wir mit ihrem internen Anteil. Den Rest pro Zeile übernimmt ein Sammelzustand für das Verlassen dieses Blocks oder Betriebs. Daraus bestimmen wir die Monatsmatrix, die nach zwölf Schritten diese Verteilung liefert. Der Quotient aus interner und ursprünglicher Monatszelle ergibt die Verbleibswahrscheinlichkeit beim jeweiligen Übergang. Bei einem direkten Formwechsel sind dadurch monatlich 3,47 % der Wechsel in Teilzeit und 8,56 % der Wechsel in Vollzeit extern. Bei gleicher Form sind es 0,39 % bzw. 0,31 % für Vollzeit bzw. Teilzeit. Für Wege mit Minijob gilt weiterhin die bisherige 1,8-%-Regel zwischen beschäftigten Monaten. Nach einer Lücke beginnt ein neuer Betrieb.

**Kontrolle an den simulierten Lebensläufen** · Von 14.176 Vollzeitstarts gehen im ersten Jahr 602 intern und 107 extern in Teilzeit. Von 4.208 Teilzeitstarts gehen 332 intern und 76 extern in Vollzeit. Das sind 5,00 und 9,70 % insgesamt. Unter durchgehend regulären Verläufen entfallen 43 von 644 bzw. 50 von 381 Wechseln auf andere Betriebe. Die Zufallsziehungen erklären Abweichungen von den theoretischen Quoten. Dieselben 16 Starts werden in beiden Profilen und Reformen verwendet. Die Zahlen beziehen sich auf das gesamte synthetische Panel je Profil und enthalten wiederholte Beobachtungen derselben Personen.

## Wie viele Stunden hat die neue Stelle?

Die folgende Tabelle zeigt **simulierte bezahlte Monatsstunden im Monat des direkten Wechsels** ohne Reform. Sie enthält die Monatsschwankungen. In Klammern stehen die gezählten Wechsel der ersten zwölf Monate pro Profil. Einzelne Personen können mehrfach wechseln.

| Richtung | 2015 intern | 2015 extern | 2022 intern | 2022 extern |
|---|---:|---:|---:|---:|
| Vollzeit → Teilzeit | 103,5 (795) | 94,2 (21) | 88,5 (795) | 79,0 (21) |
| Teilzeit → Vollzeit | 172,0 (498) | 194,1 (48) | 160,5 (498) | 183,3 (48) |

**Der Zeitpunkt macht einen Unterschied.** Vergleicht man stattdessen die Beschäftigungsform und den Betrieb im Ausgangsmonat mit dem Stand ein Jahr später, ergeben sich folgende Mittelwerte im Zielmonat. Hier können auf den ersten Wechsel weitere Angebote, Unterbrechungen oder Wechsel folgen.

| Richtung | 2015 intern | 2015 extern | 2022 intern | 2022 extern |
|---|---:|---:|---:|---:|
| Vollzeit → Teilzeit | 101,2 | 89,3 | 89,7 | 85,0 |
| Teilzeit → Vollzeit | 170,8 | 176,9 | 162,0 | 171,7 |

### Wie wir die Stunden schätzen

Die **Niveaus** kommen aus der Verdienststatistik. Für April 2014 nennt die [Mindestlohnkommission in Abbildung 34](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Bericht/erster-bericht.pdf?__blob=publicationFile&v=2#page=109) unter 8,50 € im Mittel 23,8 bezahlte Wochenstunden in Teilzeit und 40,1 in Vollzeit. Für April 2022 nennt [Abbildung 3.9](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Bericht/fuenfter-bericht.pdf?__blob=publicationFile&v=4#page=130) unter 9,87 € 20,4 und 37,5 Stunden. Beide Erhebungen schließen bezahlte Überstunden aus. Das 2022er Band liegt unter den unmittelbar vor Oktober betroffenen Löhnen. Die Gegenprobe mit [SOEP, Abbildung 3.10](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Bericht/fuenfter-bericht.pdf?__blob=publicationFile&v=4#page=131) verwendet 21,9 und 40,5 vereinbarte Wochenstunden unter 10,50 €. Alle drei Angaben sind Querschnitte.

Für den **Abstand** berechnen wir aus den Tabellen A.4 und A.5 von Knaus und Otterbach jeweils die Differenz der tatsächlichen Stundenänderung zu vergleichbaren Personen ohne Stellenwechsel. Männer und Frauen gehen je zur Hälfte ein. Bei Verkürzungswunsch ergibt das extern −2,11 und bei internem Stellenwechsel +0,02 Wochenstunden. Bei Verlängerungswunsch sind es +5,22 und +5,91. Wer im Betrieb die Arbeitszeit ändert, kann seine bisherige Stelle behalten. Wir gewichten daher die zweite Differenz mit dem Anteil interner Stellenwechsel an allen internen Formwechseln. Die rechnerische Differenz extern gegenüber intern beträgt **−2,11 bzw. +5,12 Wochenstunden**.

Der gewichtete Durchschnitt der beiden neuen Angebote entspricht vor Rundung dem jeweiligen Bestandsmittel. Für den externen Anteil q bei direkten Wechseln und die Differenz D gilt intern Mittelwert − q × D und extern Mittelwert + (1 − q) × D. Wir rechnen mit 4,33 Wochen je Monat, runden per Zufallsziehung und lassen das Angebot bis zum nächsten neuen Angebot fortbestehen. Die Grenze von 450 € in der Welt ohne Reform kann die Stunden in Teilzeit anheben. Im Modell trennen 130 Monatsstunden die Angebote, in der SOEP-Übergangstabelle 31 Wochenstunden und in der Verdienststatistik die betriebsübliche Arbeitszeit. Monatsschwankungen können die Grenze überschreiten.

**Wie belastbar ist das?** Die Studie zu Arbeitszeitwünschen schätzt Änderungen tatsächlicher Stunden innerhalb eines Jahres. Darunter sind auch Personen, die in derselben Beschäftigungsform bleiben. Die Verwendung als sofortiger Abstand bezahlter Stunden nach einem Statuswechsel ist eine starke Annahme. Insbesondere die knapp 194 Monatsstunden in externer Vollzeit 2015 entsprechen rund 45 Wochenstunden. Für eine solche Höhe gibt es in den verwendeten Tabellen keinen direkten Nachweis. Die Variante mit gleichen Zielstunden prüft die Rechnung ohne diesen Abstand.

## Der offene Widerspruch beim niedrigen Ausgangslohn

[Vom Berge und Umkehrer, IAB Discussion Paper 8/2023, S. 21–22](https://doku.iab.de/discussionpapers/2023/dp0823.pdf#page=21) nennen für Beschäftigte ohne Nebenjob beim selben Arbeitgeber in der betroffenen Gruppe rund 2 % Wechsel in Teilzeit vor Einführung und schätzen einen zusätzlichen Anstieg um 1,28 Prozentpunkte. Für die Modellprüfung nehmen wir Vollzeitkräfte mit 3,50 bis unter 8,50 € im Juni 2014, die im Juni 2015 im selben Betrieb sind und an beiden Stichtagen keinen Nebenjob haben.

| Rechnung | Regulär im engen Juni-Vergleich | Zusätzlicher Reformwechsel | Jahresquote für alle Vollzeitstarts laut Matrix | Monatsplus Januar 2016 |
|---|---:|---:|---:|---:|
| I.1 | 4,63 % | +1,28 Pp. | 5,26 % | 23,47 € |
| J.1 | 4,74 % | +1,28 Pp. | 5,26 % | 23,35 € |
| IAB-Niveau übertragen | 1,83 % | +1,27 Pp. | 2,19 % | 23,97 € |

Für die Gegenprobe senken wir ausschließlich die monatliche Wahrscheinlichkeit Vollzeit → Teilzeit zugunsten von Vollzeit → Vollzeit, bis bei betriebstreuen Vollzeitstarts rechnerisch 2 % erreicht werden. Nach Eingrenzung auf das tatsächliche Modellband und die Nebenjobbedingung ergeben die Auswertungsstarts 1,83 %. Die anderen Monatszeilen bleiben gleich. Die 5,26 % im breiteren SOEP-Nenner gehen bei dieser pauschalen Übertragung verloren. **Die Aufteilung nach Betrieben allein erklärt das zu hohe Ausgangsniveau im engen Vergleich nicht.** Für eine gemeinsame Schätzung bräuchten wir Übergänge nach Ausgangslohn und Nebenjobstatus innerhalb derselben Stichprobe.

## Was beide Reformen am Monatsbrutto ändern

Durchschnittliche Änderung des monatlichen Hauptverdienstes gegenüber demselben Verlauf ohne den jeweiligen Reformschritt. Alle Personen der festen unteren Ausgangsgruppe bleiben im Nenner, auch bei späterem Ausscheiden. Die Einteilung folgt dem Hauptjob im Oktober 2013 bzw. Juli 2022. Die Werte mitteln die beiden Lohnprofile.

| Ausgangsform | Personen | Januar 2016 I | Januar 2016 J | Oktober 2023 I | Oktober 2023 J |
|---|---:|---:|---:|---:|---:|
| Minijob | 272 | +14,55 € | +14,65 € | +16,59 € | +16,48 € |
| Teilzeit | 113 | +16,50 € | +16,54 € | +25,87 € | +25,02 € |
| Vollzeit | 335 | +33,06 € | +32,72 € | +56,68 € | +55,77 € |
| **Alle** | **720** | **+23,47 €** | **+23,35 €** | **+36,70 €** | **+36,10 €** |

Der mittlere Stundenunterschied liegt in J bei −1,98 und −0,53 Stunden pro Monat. Die Bruttoeffekte der Lohnprofile Bonin und Burauel liegen bei 23,46 und 23,25 € bzw. 36,14 und 36,06 €. Die Eurobeträge sind Modellergebnisse. Uns fehlen verknüpfte Abrechnungen, um sie direkt zu überprüfen.

### Welcher Teil der Änderung zählt?

| Variante | Januar 2016 | Oktober 2023 |
|---|---:|---:|
| I.1 | 23,470 € | 36,699 € |
| Neue Betriebswechsel, bisherige Stundenregel | 22,735 € | 36,117 € |
| Neues Stundenniveau, gleiche Stunden intern und extern je Richtung | 23,342 € | 36,095 € |
| J.1 mit getrennten Stunden | 23,354 € | 36,101 € |
| J mit festen Reaktionsfaktoren aus I | 23,354 € | 36,262 € |
| J mit alten Stunden für zusätzliche Teilzeitwechsel | 22,849 € | — |
| J mit vereinbarten SOEP-Stunden als Niveau | — | 36,275 € |

2015 wirken zwei Änderungen gegeneinander. Die neue Verteilung der Betriebswechsel senkt das Plus zuerst um 74 Cent. Die Stundenregeln heben es wieder um 62 Cent an. Dabei erhalten auch die **zusätzlichen** internen Teilzeitwechsel nun etwa 103 Stunden anstelle der 78,5 bzw. 80 aus I. Allein diese Übertragung macht bei sonst gleichen Regeln 50 Cent aus. In der Variante mit bisheriger Stundenregel wird der interne Median wie in I auf den jeweils neuen Lernpfaden bestimmt.

2022 verändert vor allem die Häufigkeit von Betriebswechseln das Ergebnis. Mit dem Betrieb ändert sich im Modell auch das Lohnangebot. Zusätzlich ändert sich die Auswahl der Personen, die im selben Betrieb bleiben und in den Stundenvergleich eingehen. Wie in I sind zusätzliche reformbedingte Übergänge im Oktober auf null gesetzt. Das bleibt eine Annahme. Die Gegenproben sind keine Konfidenzintervalle.

## Vergleich mit den Studien

Zusätzlicher Wachstumsunterschied im Monatsbrutto gegenüber der benachbarten Lohngruppe unter weiter Beschäftigten in Logpunkten. Die SOEP-Wellen und die überlappenden Dreimonatsfenster folgen [D.1](Tempo.md). Quellen sind [Burauel et al., Tabelle 7](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) und [Bossler, Chittka und Schank, Tabelle B1](https://docs.iza.org/dp17575.pdf#page=39).

| Vergleich | Studie | I.1 | J.1 | Arbeitszeit J.1 |
|---|---:|---:|---:|---:|
| Welle 2015 | +1,09 | +1,90 | +1,92 | −0,78 |
| Welle 2016 | +6,58 | +4,47 | +4,45 | −2,14 |
| Oktober 2022 | +4,54 | +4,48 | +4,46 | −1,11 |
| November 2022 | +4,13 | +4,48 | +4,47 | −1,10 |
| Dezember 2022 | +4,68 | +4,46 | +4,44 | −1,09 |

Der mittlere absolute Fehler beim Monatsbrutto steigt von 1,458 auf 1,482 Logpunkte für 2015 und von 0,211 auf 0,218 für 2022. Bei gleichem Gewicht beider Reformen steigt er von **0,834 auf 0,850**. Beträge der Fehler werden vor der Mittelung über Profile und Fenster genommen. Die Bruttowerte bleiben außerhalb der Kalibrierung. Sie waren bereits bekannt. Die wenigen Vergleiche erlauben keine statistisch gesicherte Rangfolge.

Die [Stundenschätzung aus I](Interaktion.md) wird auf acht Lernstarts wiederholt. Für 2015 bleiben die Faktoren bei 0,028 für Minijobs und 0,319 für reguläre Beschäftigung. Für 2022 ergeben sich 0,302 und 0,124. Gegenüber den [vertraglichen SOEP-Stunden](Stundenneu.md) der ursprünglichen Gruppen beträgt der Fehler 2015/16 nun 4,35 statt 4,31 Logpunkte. Bei den bezahlten Stunden 2022 bleibt er gerundet bei 0,10. Der Oktober gehört zu den Lernzielen.

## Reproduktion und Prüfstand

[Parameter und Quellen](teilzeit.json) · [Pfade und monatliche Wahrscheinlichkeiten](teilzeitpfade.py) · [Auswertung](teilzeit.py) · [Tests](../../test_teilzeit.py)

Im Projektstamm mit Python ab 3.9, Standardbibliothek und den lokalen Ergebnissen aus H.1 und I.1. Die Berechnung verwendet einen Prozess mit regelmäßigen Pausen.

```sh
python3 -B -m pilot.pruefungen.lohnmodell.teilzeitpfade
python3 -B -m pilot.pruefungen.lohnmodell.teilzeit
python3 -B -m unittest pilot.test_teilzeit
```

Die Ausgaben liegen unter `output/forschung/teilzeit/`. Die Variante I reproduziert alle bisherigen Lohn-, Stunden- und Bruttokontraste sowie die Euro- und Stundenwerte der festen Gruppen in beiden Profilen und Reformen mit maximaler Abweichung null. Acht Lernstarts und 16 getrennte Prüfstarts nutzen dieselben 1.584 synthetischen Personen. Die technische Prüfung ersetzt keine unabhängige empirische Validierung oder wissenschaftliche Freigabe.
