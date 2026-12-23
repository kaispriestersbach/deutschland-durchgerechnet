# Wie weit tragen öffentliche Daten beim Mindestlohn?

**Deutschland durchgerechnet · Arbeitsstand 22.12.2026 · F1 und F6**

Für die **Beschäftigung** lassen sich Gruppenquoten aus öffentlichen Tabellen nachbilden. Für den **Monatsverdienst** ist vor allem entscheidend, wie aktuell die Arbeitszeiten sind. Für die ursprüngliche Frage fehlt weiterhin der Verdienst derselben Menschen über alle Jobs im Januar 2016.

Die Auswertung ist ein nachträglicher Test. Die späteren Werte sind von der jeweiligen Anpassung rechnerisch getrennt, waren aber bei der Planung einsehbar. Das Verfahren ist weder vorregistriert noch unabhängig geprüft. Kein Zugang zu Einzeldaten war erforderlich.

## 1 · Was nach einem Jahr aus den Beschäftigten wurde

Im Januar 2015 wechselte eine Gruppe aus Minijobs in ausschließlich sozialversicherungspflichtige Beschäftigung. **Ein Jahr später waren 90,4 % beschäftigt, 77,2 % im selben Betrieb.** Wer nur diesen Betrieb sieht, übersieht also bei 13,2 % der Ausgangsgruppe eine Beschäftigung anderswo. Diese Differenz lässt sich aus öffentlichen Daten bestimmen. Über die Höhe des Verdienstes nach einem Wechsel sagt sie nichts aus.

Der [IAB-Arbeitsmarktspiegel 2/2017, Tabellen 5.1 und 5.2](https://doku.iab.de/forschungsbericht/2017/fb0217.pdf#page=29) unterscheidet den Januarbestand von Personen, die im Dezember keine Beschäftigungsmeldung hatten und im Januar neu dazukamen. [Tabelle 5.4](https://doku.iab.de/forschungsbericht/2017/fb0217.pdf#page=32) betrachtet die oben beschriebene Umwandlung. Voraussetzung sind drei vorangegangene Monate durchgehend ausschließlich geringfügig entlohnter Beschäftigung. Diese Gruppen überschneiden sich mit dem Gesamtbestand. Keine ist mit allen Personen unter 8,50 Euro im Herbst 2013 gleichzusetzen.

### Wie gut treffen wir die späteren Quoten?

Die Januargruppen 2012 und 2013 bestimmen die Modellraten. Die Januargruppen 2014 und 2015 liefern je vier Kontrollen, jeweils Beschäftigung insgesamt und im selben Betrieb nach sechs und zwölf Monaten. Jede der acht Abweichungen zählt gleich. Der mittlere absolute Fehler ignoriert das Vorzeichen. Kleinere Fehler sind besser.

| Gruppe | Bisheriges Modell | Angepasstes Modell | Mittel 2012/13 direkt | Nur 2013 direkt |
|---|---:|---:|---:|---:|
| Bestand | 5,80 | 0,16 | 0,15 | 0,10 |
| Neuzugänge | 20,85 | 1,60 | 0,73 | 1,58 |
| Umwandlungen | 3,88 | 0,74 | 0,76 | 1,05 |

*Mittlere absolute Fehler in Prozentpunkten. Die letzten beiden Spalten übertragen historische Quoten ohne monatliche Simulation.*

Das bisherige Modell unterschätzt beispielsweise den Verbleib im selben Betrieb nach zwölf Monaten für den Bestand 2015 deutlich. Es liefert 70,75 %, das angepasste Modell 83,67 % und das IAB 83,7 %. Für Umwandlungen liefert das angepasste Modell 75,02 % gegenüber 77,2 %. Die guten Treffer für den Bestand lassen sich also nur begrenzt übertragen. Bei Neuzugängen scheitert die Annahme konstanter Raten besonders deutlich. Nach sechs Monaten im selben Betrieb stehen 69,23 % im Modell den beobachteten 66,3 % der Januargruppe 2015 gegenüber.

**Entscheidung.** Die einfache Fortschreibung bleibt der Maßstab. Nur bei den Umwandlungen ist das angepasste Modell geringfügig genauer als beide einfachen Verfahren. Der Vorsprung von rund 0,02 Prozentpunkten gegenüber dem Mittel der Vorjahre ist kleiner als die Auflösung der veröffentlichten Einzelwerte. Die wenigen, voneinander abhängigen Kontrollen erlauben keine verlässliche Rangfolge.

### Wie wir Monatsraten aus zwei Stichtagen ableiten

Wir mitteln jede der vier Quoten über die beiden Lernjahre. Das Modell unterscheidet beschäftigt und ohne erfassten Job. Nach einer Unterbrechung oder einem Betriebswechsel ist eine Rückkehr in den alten Betrieb im Modell ausgeschlossen. Damit sind die geschätzten Raten Modellannahmen, die zu den Stichtagen passen. Die Daten beobachten die Zwischenmonate hier nicht.

| Monatliche Modellrate | Abgang | Wiedereinstieg | Betriebswechsel bei Verbleib in Beschäftigung |
|---|---:|---:|---:|
| Bisherige Kunstwerte | 1,50 % kurz, sonst 0,85 % | 18,00 % | 1,80 % |
| Bestand | 0,88 % | 5,65 % | 0,60 % |
| Neuzugänge | 5,85 % | 10,91 % | 0,10 % |
| Umwandlungen | 1,53 % | 10,38 % | 0,85 % |

Für die Beschäftigungsanteile E6 und E12 setzen wir r = (E6 − E12) / (1 − E6). Bei konstanten Monatsraten beträgt die Summe aus Abgang und Wiedereinstieg 1 − r^(1/6). Davon entfällt der Anteil (1 − E6) / (1 − r) auf den Abgang. Für den Verbleib im selben Betrieb passen wir eine konstante monatliche Bleibewahrscheinlichkeit an beide logarithmierten Quoten an. Daraus folgt der bedingte Betriebswechsel. Die Modellrechnung verwendet auf 1/10.000 gerundete Raten und rechnet die Zustandsanteile ohne Zufallsfehler fort. Wie im Kunstpanel startet das bisherige Modell mit je einem Drittel kurzer, mittlerer und langer Arbeitszeiten. Bei einheitlichen Abgangsraten spielt dieser Mix für die beiden Quoten keine Rolle.

**Rundungstest.** Werden die vier Lernmittel jeweils um ±0,05 Prozentpunkte verschoben, reichen die Wiedereinstiegsraten im Bestand über die 16 Eckkombinationen von 4,99 bis 6,32 %. Für Neuzugänge reicht die Wechselrate von 0,05 bis 0,15 %. Das sind Sensitivitäten gegenüber den gedruckten Stellen. Unsicherheit durch Auswahl und Modellannahmen kommt hinzu.

## 2 · Wie gut treffen wir Monatsverdienste?

[Destatis, Jobs im Mindestlohnbereich, Stand 7. Dezember 2026](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Mindestloehne/Tabellen/mindestlohnbereich.html) liefert den monatlichen Bruttoverdienst ohne Sonderzahlungen, Zuschläge und Überstundenvergütung. Wir vergleichen die drei Beschäftigungsformen für April, Juli und Oktober 2022 sowie April 2023 bis 2026. **Die 21 Werte beziehen sich auf Jobs im jeweiligen Lohnband.** Einzelne Personen können die Gruppe verlassen, neue können dazukommen.

Die Rechnung multipliziert den vorgegebenen gesetzlichen Stundensatz mit den jeweils angesetzten bezahlten Monatsstunden. Wir verwenden für Wochenwerte den Näherungsfaktor 4,345. Keine tatsächlich beobachteten Arbeitszeiten oder Durchschnittslöhne desselben Zielmonats gehen in die Vorhersage ein.

| Annahme | Vollzeit | Teilzeit | Minijob | Alle 21 Werte |
|---|---:|---:|---:|---:|
| Früheres Monatsbrutto unverändert | 141,71 € | 53,86 € | 18,14 € | 71,24 € |
| Bisherige Modellstunden 160 / 96 / 36 | 59,86 € | 57,63 € | 52,06 € | 56,51 € |
| Mittlere Stunden April 2015 bis 2019 | 56,09 € | 90,02 € | 42,46 € | 62,86 € |
| Feste Stunden April 2019 | 58,59 € | 68,27 € | 47,64 € | 58,17 € |
| Stunden des jeweils vorigen Tabellenzeitpunkts | 49,29 € | 12,24 € | 14,15 € | 25,23 € |

*Mittlerer absoluter Fehler in Euro je Job und Monat. Alle Zellen zählen gleich, unabhängig von der Zahl der Jobs. Die Zeile mit den bisherigen Stunden prüft nur diese Modellannahme. Die vollständige Biografiesimulation hat eine andere Zielgröße.*

Das historische Mittel liefert 160,85 / 98,72 / 35,19 Monatsstunden. Bei Teilzeit liegt es in allen sieben Kontrollen zu hoch. Seit 2022 stammt die Tabelle aus einer anderen Erhebung. Die letzte Variante darf jeweils neuere Informationen nutzen. Der Abstand zur vorigen Beobachtung beträgt zwischen drei und 36 Monaten. Wann die einzelnen Werte erstmals veröffentlicht wurden, ist hier nicht rekonstruiert.

**Zusätzliche Kontrolle nach Sichtung der ersten Ergebnisse.** Wie viel bringt die Aktualisierung innerhalb der neuen Erhebung? Mit drei festen Stundenmitteln aus April, Juli und Oktober 2022 liegt der Fehler über die zwölf Werte 2023–2026 bei 44,93 €. Mit jeweils vorigen Stunden sind es 29,40 €. Der Vergleich fällt je nach Beschäftigungsform unterschiedlich aus.

| Stundenbasis für 2023–2026 | Vollzeit | Teilzeit | Minijob |
|---|---:|---:|---:|
| Festes Mittel 2022 | 94,84 € | 31,85 € | 8,09 € |
| Jeweils vorige Erhebung | 68,83 € | 9,61 € | 9,77 € |

Ein Gegenbeispiel ist Vollzeit im April 2024. Die 35,3 Wochenstunden vom April 2023 ergeben bei 12,41 Euro pro Stunde rund 1.903 Euro. Destatis meldet 2.079 Euro und 38,6 Wochenstunden. Gerade bei einem Sprung der Arbeitszeit versagt eine einfache Fortschreibung.

**Quellenkontrolle.** Die Fußnote der Destatis-Tabelle nennt für 2026 abweichend 30,90 Euro. Wir setzen entsprechend dem [BMAS](https://www.bmas.de/DE/Arbeit/Arbeitsrecht/Mindestlohn/Informationen-zum-Mindestlohn/informationen-zum-mindestlohn-deutsch.html) und dem Tabellenband von 13,85 bis 13,94 Euro den Satz von 13,90 Euro an.

## 3 · Wie nah kommen wir an die Einführung 2015 heran?

Im April 2014 erfasst Destatis Jobs unter 8,50 Euro, ab 2015 nur ein schmales Band um die jeweils geltende Untergrenze. Wir verwenden die Wochenstunden von April 2014 und die Lohnregel des bestehenden Modells mit unveränderten Stunden. Für den Vergleich gewichten wir alle drei Spalten gleich nach den gerundeten Jobzahlen von April 2014. Dadurch entfällt die Verschiebung zwischen den drei Formen. Die Zusammensetzung innerhalb einer Form kann sich weiterhin ändern.

| Jobform | Modell bei 8,50 € | April 2015 beobachtet | April 2016 beobachtet |
|---|---:|---:|---:|
| Vollzeit | 1.480,99 € | 1.341 € | 1.336 € |
| Teilzeit | 878,99 € | 893 € | 805 € |
| Minijob | 332,39 € | 303 € | 306 € |
| Mit Jobanteilen 2014 | 709,03 € | 664,64 € | 645,70 € |

Die Gewichte beruhen auf 884.000, 880.000 und 2.209.000 Jobs. Die Summe weicht rundungsbedingt um 1.000 vom veröffentlichten Gesamtwert ab. Der Abstand im April 2016 von 63,33 Euro ist **kein Beleg für einen Einkommensverlust**. Der Ausgangsmonat liegt bereits nach den ersten Reformsignalen. Die spätere Gruppe ist anders definiert und der Zielmonat Januar fehlt.

## 4 · Was die neuen Raten im bisherigen Modell ändern

Wir setzen die drei Profile versuchsweise nacheinander für alle 720 synthetischen Personen ein. Das ist bewusst eine starke Übertragung. Die Ausgangspersonen bleiben gleich. Je Start verwenden beide Pfade dieselben Zufallsziehungen. Die bisherige Reaktion mit 5 % Stundenkürzung, 90 % Einhaltung und zusätzlichem Austrittsrisiko von 0,35 Prozentpunkten bei bindender Lücke bleibt eine Annahme. Eintrittslöhne, Nebenjobs und Arbeitszeitwechsel sind ebenfalls nicht empirisch kalibriert.

| Raten im Kunstversuch | Differenz Reaktion minus ohne Eingriff | Simulationsfehler des Mittels |
|---|---:|---:|
| Bisherige Raten | −6,20 € | 1,03 € |
| Bestand | −13,76 € | 1,11 € |
| Neuzugänge | −2,66 € | 0,79 € |
| Umwandlungen | −8,91 € | 1,24 € |

*Januar 2016, je künstlicher Ausgangsperson. Mittel aus 16 Starts von 2015 bis 2030, 24 Kunstregionen. Der Standardfehler misst die Streuung durch die Zufallsziehung. Die frühere Einzelrechnung mit Start 2015 ergab −6,79 Euro.*

Die Modellwerte hängen deutlich davon ab, welche Gruppe als Vorlage dient. Sie sind weder eine Schätzung noch eine Bandbreite für den tatsächlichen Reformbeitrag. Die Stundenprofile aus Abschnitt 2 bleiben separat, weil sie Jobs im jeweiligen Lohnband beschreiben und keine individuellen Stundenreaktionen.

## 5 · Konsequenz für die weitere Arbeit

- Für öffentliche Gruppenvergleiche stets die einfache Fortschreibung mitführen. Bei neuen Tabellenständen die Stunden aktualisieren und den letzten Datenstand für einen späteren Vergleich aufbewahren.
- Die drei Übergangsprofile bleiben wählbare Sensitivitäten. Es gibt keine belegte Zuordnung der ursprünglichen Niedriglohngruppe zu einem einzigen Profil.
- Für den nächsten Test vor Kenntnis neuer Werte den Zeitpunkt, die Zielgröße und die Vergleichsrechnung festhalten. Der historische personenbezogene Rücktest bleibt offen.

### Vorabvergleich für April 2027

Für den nächsten, heute unbeobachteten Termin ist ein [lokaler Prüfentwurf](April2027.json) gespeichert. Mit den Stunden vom April 2026 und dem [vom BMAS genannten Stundensatz von 14,60 Euro](https://www.bmas.de/DE/Arbeit/Arbeitsrecht/Mindestlohn/Informationen-zum-Mindestlohn/informationen-zum-mindestlohn-deutsch.html) ergeben sich monatlich **2.461,36 Euro für Vollzeit, 1.313,15 Euro für Teilzeit und 450,40 Euro für Minijobs** im Mindestlohnband. Das sind Prognosen für Gruppenmittel. Vergleiche sind das unveränderte Monatsbrutto 2026 und die bisherigen festen Modellstunden.

Für die erste vergleichbare Destatis-Veröffentlichung zum April 2027 zählt der mittlere absolute Fehler über die drei Formen. Fehlt eine Gruppe oder ändert sich die Definition wesentlich, entfällt die Gesamtwertung. Revisionen werden separat geprüft. Es gibt keinen unabhängigen Zeitnachweis.

### Reproduktion

[Tabellenauszüge](oeffentlich.json) · [Berechnung](kalibrierung.py) · [Modell](modell.py) · [Tests](../../../../test_kalibrierung2015.py) · [Messgrenzen](../Machbarkeit.md)

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen. Die Rechnung benötigt keine Verbindung zu den Datenstellen. Die Ergebnisse enthalten alle Einzelfehler, Raten und Startwerte. Die Standardläufe des Kunstmodells bleiben unverändert.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.kalibrierung
python3 -B -m unittest pilot.test_kalibrierung2015
```

Die Datei `output/forschung/kalibrierung/Ergebnisse.json` enthält keine personenbezogenen Daten. Im Modell bleiben der empirische Januarverdienst und der kausale Beitrag unbesetzt.
