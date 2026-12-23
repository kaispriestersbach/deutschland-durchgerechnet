# Mindestlohn 2015 · Was ändert eine realistischere Ausgangsgruppe?

**Deutschland durchgerechnet · Entwicklungsrechnung vom 22.12.2026**

Mit der neu zusammengesetzten Gruppe steigt das simulierte Monatsbrutto im Januar 2016 in Variante B um **12,37 € oder 17,92 €** je Ausgangsperson. Die Unterschiede entstehen durch zwei veröffentlichte Tabellen zur Beschäftigung und Lohnentwicklung. Bereits ein Wechsel der Annahme zur Lohnreaktion senkt die Ergebnisse auf **2,13 € und 3,54 €**.

**Für die weitere Arbeit** übernehmen wir den Aufbau der Ausgangsgruppe als wählbare Variante. Die Jobregel A liefert unplausible Einzelreaktionen. Die Gruppenrechnung B bleibt ein Vergleich. Keine der Rechnungen belegt den tatsächlichen Effekt für Deutschland.

## 1 · Wie gut die Ausgangsgruppe die Daten trifft

Die [Tabellen 4.4 bis 4.6 von Bonin et al. (2018), S. 86–89](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2#page=86) liefern einen gewichteten Querschnitt aus dem SOEP v33 für 2014. Branchen mit eigenem Mindestlohn sind ausgenommen. Der Datensatz enthält 1.184 Beobachtungen unterhalb von 8,50 € und 811 im angrenzenden Band. Der Vergleich nutzt Arbeitnehmer und ihren Hauptjob. Die [früher verwendeten Destatis-Tabellen](Kalibrierung.md) zählen Jobs, einschließlich möglicher Nebenjobs.

| Unter 8,50 € | Altes Panel | Neues Panel | SOEP 2014 |
|---|---:|---:|---:|
| Vollzeit | 33,33 % | 46,53 % | 46,5 % |
| Teilzeit | 33,33 % | 15,69 % | 15,6 % |
| Geringfügig | 33,33 % | 37,78 % | 37,8 % |
| Stundenlohn einschließlich laufender Zulagen | 8,09 € | 6,79 € | 6,79 € |
| Streuung des Stundenlohns | 0,28 € | 1,21 € | 1,21 € |
| Wochenstunden | 22,47 | 26,14 | 26,12 |
| Streuung der Wochenstunden | 11,67 | 13,04 | 13,05 |
| Monatsbrutto | 787,12 € | 774,18 € | 775,23 € |
| Streuung des Monatsbruttos | 409,37 € | 431,76 € | 440,79 € |

Die Streuung ist die Standardabweichung. Die frühere Zahl von 8,07 € bezog sich auf den Grundlohn. Hier ist die laufende Zulage mitgerechnet. Die in der letzten Prüfung verwendeten 6,90 € stammen aus einer anderen Studienauswertung. Jetzt verwenden wir die differenzierteren Angaben aus derselben Tabelle wie die Arbeitszeit.

**Gegenprobe beim Monatsbrutto.** Die Monatswerte blieben beim Anpassen außen vor. Mit 774,18 € liegt die Rechnung 1,05 € unter dem veröffentlichten Mittel. Bei sozialversicherungspflichtig Beschäftigten ergibt sie 1.032,28 € gegenüber 1.030,61 €, bei geringfügig Beschäftigten 349,07 € gegenüber 355,42 €. In der Vergleichsgruppe sind es insgesamt 1.198,21 € gegenüber 1.202,43 €. Das ist ein interner Konsistenztest. Das SOEP berechnet den Stundenlohn selbst aus Verdienst und Arbeitszeit. Ein guter Treffer im Mittel kann Unterschiede in Teilgruppen verdecken.

### Wie wir die 1.584 Kunstpersonen aufgebaut haben

- Wir behalten 720 ursprünglich Betroffene, 864 Vergleichspersonen, 24 Kunstregionen, individuelle Kennungen und die Nebenjobs bei. Das Verhältnis der Gruppengrößen ist konstruiert. Deutschlandweite Fallzahlen, Steuern oder Gesamtkosten lassen sich daraus nicht hochrechnen.
- Tabelle 4.5 bestimmt die Formanteile. Wir normieren die gerundeten Anteile auf 100 %. Tabelle 4.6 bestimmt Mittel und Streuung von Vertragslohn und Wochenstunden für reguläre und geringfügige Jobs in beiden Lohnbändern. Die Wochenstunden werden mit dem Faktor 4,33 des Berichts in Monatsstunden umgerechnet. Das Modell behandelt sie als Näherung für bezahlte Stunden.
- Für jedes Band bilden wir Kombinationen aus Löhnen in 5-Cent-Schritten und 12 bis 210 Monatsstunden in Zweierschritten. Bei 3,00 € beginnt das untere Band, bei 8,50 € das Vergleichsband bis unter 10 €. Für kurze Jobs verwenden wir bis 450 € Monatsbrutto und weniger als 30 Wochenstunden. Teilzeit unter den übrigen Jobs liegt ebenfalls unter 30 Wochenstunden. Das ist eine vereinfachte Zuordnung beim Start.
- Auf dieser Menge suchen wir die Verteilung mit maximaler Entropie, die die vorgegebenen Momente trifft. Das heißt, wir verwenden die gleichmäßige Verteilung als Ausgangspunkt und passen ihre Gewichte an die Tabellenwerte an. Aus 256 geschichteten Ziehungen pro Teilgruppe behalten wir diejenige mit der kleinsten Abweichung bei den vorgegebenen Merkmalen. Region und Branche werden nicht eigens kalibriert.
- So entstehen **68** Personen unter 5 €, **108** zwischen 5 und unter 6 €, **179** zwischen 6 und unter 7 €, **234** zwischen 7 und unter 8 € und **131** zwischen 8 und unter 8,50 €. Diese Häufigkeiten sind rekonstruiert. Die publizierten Mittelwerte und Streuungen legen die tatsächliche Feinstruktur nicht eindeutig fest.

## 2 · Was mit Beschäftigung und Löhnen passiert

Für die Zeit vor der Reform verwenden wir zwei getrennte Übergangstabellen für 2012 bis 2014. Beide beschreiben, in welcher Lohngruppe sich Personen zwei Jahre später befinden oder ob sie dann keine Beschäftigung mehr haben. Die Zeilen für Personen ohne Beschäftigung liefern auch Informationen zum Wiedereinstieg.

| Ausgangslohn unter 8,50 € | Bonin et al. | Burauel et al. |
|---|---:|---:|
| 2014 ohne Beschäftigung | 5,74 % | 27,40 % |
| 2014 weiterhin unter 8,50 € | 51,85 % | 37,90 % |
| 2014 mindestens 8,50 € | 42,41 % | 34,60 % |
| Vergleich 2014–2016, am Ende ohne Beschäftigung | 6,89 % | 21,70 % |
| Modell 2014–2016, am Ende ohne Beschäftigung | 6,17 % | 28,47 % |

Die ersten drei Zeilen beziehen sich auf die untere Gruppe von 2012, die letzten beiden auf die von 2014. Rundungen können zu Abweichungen von 100 % führen.

[Bonin et al., Tabellen 8.9 und 8.10, S. 137–138](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2#page=137) verwenden einen ungewichteten Längsschnitt und vier Zustände. Die Zweijahreszeile 2012 umfasst 540 Beobachtungen unter 8,50 €. [Burauel et al. (2020), Abschnitt 3 und Tabelle 5](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) beschreiben ein Panel mit Gewichten und fünf Zuständen. Die Grenzen oberhalb von 8,50 € unterscheiden sich. Beide arbeiten mit SOEP v33. Welche Auswahl- oder Gewichtungsentscheidungen die Unterschiede erklären, lässt sich aus den Tabellen allein nicht auflösen. Deshalb bilden wir keinen Durchschnitt. Die frühere Diagnose einer generell zu stabilen Beschäftigung war zu weitgehend. Sie hängt vom gewählten Vergleich ab.

**Monatsraten.** Wir normieren die Zeilen der jeweiligen Vorreformmatrix und suchen eine nichtnegative Übergangsmatrix, die nach 24 Anwendungen die publizierten Anteile nachbildet. Für die Simulation runden wir die kumulierten Monatswahrscheinlichkeiten auf 1/10.000. Die letzte Lohnklasse und der Zustand ohne Job sind jeweils eigene Zustände. Für einen Job unter 8,50 € beträgt die monatliche Wahrscheinlichkeit eines Übergangs aus Beschäftigung dann 0,31 % bei Bonin und 1,67 % bei Burauel. Die rechnerischen Wiedereinstiege aus dem gemeinsamen Zustand ohne Job betragen 1,44 % und 0,37 %. Eine solche Rate gilt auch für Menschen, die schon länger keine Arbeit haben. Die Tabellen belegen keine individuellen Monatsraten.

**Gegenprobe nach zwölf Monaten.** Beim Zweijahresmodell nach Bonin liegen nach zwölf Monaten rechnerisch 71,05 % noch unter 8,50 €. Die separate Einjahreszeile 2013 bis 2014 weist 59,19 % aus. Die Abweichung beträgt **11,86 Prozentpunkte**. Umgekehrt ergeben die aus dem Einjahresfenster abgeleiteten Monatsraten nach 24 Monaten nur 38,19 % gegenüber 51,85 %. Zeitfenster und Stichproben unterscheiden sich. Eine einheitliche, zeitlich konstante Monatsdynamik ist damit schlecht abgesichert.

## 3 · Wie die Verhaltensregeln abschneiden

Alle Beträge zeigen das mittlere zusätzliche Monatsbrutto im Januar 2016 im Vergleich zum jeweiligen Pfad ohne Reform. Die 720 Ausgangspersonen bleiben im Nenner, auch nach Betriebswechsel, bei Nebenjobs und bei vollständiger Erwerbsunterbrechung. Negative Werte bedeuten im Modell weniger Einkommen.

| Ausgangsgruppe und Dynamik | Alte Reaktion | A mit früheren Parametern | A erneut angepasst | B nach Gruppen |
|---|---:|---:|---:|---:|
| Frühere Kunstgruppe | −6,20 € | −18,62 € | −18,62 € | +12,21 € |
| Neue Gruppe, alte Übergänge | +24,58 € | −13,77 € | −4,87 € | +13,56 € |
| Neue Gruppe, Bonin 2012–2014 | +40,26 € | −4,49 € | +21,79 € | +17,92 € |
| Neue Gruppe, Burauel 2012–2014 | +26,83 € | −3,52 € | +18,63 € | +12,37 € |
| Neue Gruppe, Bonin 2013–2014 | +29,91 € | −3,52 € | −2,50 € | +17,37 € |

**Allein der Austausch der Ausgangsgruppe** erhöht das Ergebnis der alten Reaktion um 30,78 €. Die alte Reaktion unterstellt 90 % Anhebungen, 5 % Stundenkürzung und 0,35 Prozentpunkte zusätzliches monatliches Austrittsrisiko bei bindender und eingehaltener Lohnuntergrenze. A und B lassen den zusätzlichen Austrittszuschlag entfallen. Die regulären Arbeitsmarktübergänge bleiben bestehen.

### A · Nur Jobs mit einer Anhebung ändern die Stunden

Wir passen die [Jobregel aus dem ersten Versuch](Reaktionen.md) mit acht getrennten Simulationsstarts neu an. Die angestrebten Änderungen der logarithmierten Vertragsstunden betragen −2,54 bzw. −13,47 Punkte. Für die Wahrscheinlichkeit einer Anhebung verwenden wir den Anteil unter 8,50 € unter den 2016 Beschäftigten aus der jeweiligen Studie. Das ist eine Anpassung an bereits bekannte Reformdaten. Die Höhe der Anhebung lässt sich daraus nur unter Modellannahmen herleiten.

| Berechnete Reaktion bei einer Anhebung | Bonin, zwei Jahre | Burauel, zwei Jahre | Bonin, ein Jahr |
|---|---:|---:|---:|
| Anhebungswahrscheinlichkeit | 26,73 % | 38,51 % | 6,23 % |
| Stunden regulärer Jobs | +20,01 % | +14,54 % | −14,32 % |
| Stunden kurzer Jobs | −84,49 % | −75,20 % | fast −100 % |

Das Gleichungssystem zwingt die gesamte Anpassung auf wenige unmittelbar angehobene Jobs. Es erzeugt dabei für reguläre Jobs teils sogar Stundenverlängerungen, obwohl der Gruppenwert negativ ist. Beim Einjahresprofil bliebe in den betroffenen kurzen Jobs praktisch keine Arbeitszeit übrig. **A scheidet als Verhaltensregel aus.** Die positiven Eurobeträge der Zweijahresmodelle ändern diese Beurteilung nicht.

### B · Löhne und Stunden nach früherer Beschäftigungsform

Die [Lohnstudie, Tabelle 8](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) liefert +4,57 und +15,51 Punkte für den Stundenlohn. Die [Arbeitszeitstudie, Tabellen 4.10 und 8.14](https://www.mindestlohn-kommission.de/shareddocs/downloads/de/Abgeschlossene-Forschungsprojekte/2018/auswirkung-beschaeftigung-arbeitszeit.pdf?__blob=publicationFile&v=2) liefert −2,54 und −13,47 Punkte für die vertragliche Zeit. Alle Werte sind 100 × Log-Koeffizient. Für die im Juni 2014 unter 8,50 € Bezahlten ändern wir den späteren Hauptverdienst mit dem Faktor exp((Lohnwert + Stundenwert) / 100). Nebenverdienste bleiben in B gleich. Eine zusätzliche mechanische Anhebung entfällt.

| Januar 2016 in B | Bonin, zwei Jahre | Burauel, zwei Jahre |
|---|---:|---:|
| Nur Lohnreaktion | +76,13 € | +52,86 € |
| Mit Stundenreaktion | +17,92 € | +12,37 € |
| Veränderung der Monatsstunden | −5,48 | −4,05 |
| Anfangs geringfügig beschäftigt | +16,39 € | +11,22 € |
| Anfangs Teilzeit | +17,21 € | +11,83 € |
| Anfangs Vollzeit | +19,41 € | +13,48 € |

**Warum die positiven Beträge nur begrenzt aussagekräftig sind.** Die Summen der übernommenen Koeffizienten sind mit +2,03 und +2,04 fast identisch und positiv. B gibt damit die Richtung der Änderung bereits weitgehend vor. Die neue Bevölkerung bestimmt vor allem, bei wem und auf welches Brutto diese Faktoren wirken.

Beim separat geschätzten Monatsverdienst weisen [Burauel et al., Tabelle 7](https://www.degruyterbrill.com/document/doi/10.1515/jbnst-2018-0077/html) +6,58 Punkte aus, mit einem Standardfehler von 3,40. B liefert rund +2,03, A je nach Zweijahresprofil −4,12 oder −3,52. Die Modelle reproduzieren die Regressionskontrollen und historischen Trendvergleiche der Studie nicht. Die Monatswerte blieben beim Anpassen außen vor, waren aber bekannt. Auch B ist empirisch nicht bestätigt.

## 4 · Wie empfindlich ist die Rechnung?

**Übertragung auf Oktober 2013.** Die öffentlichen Gruppenwerte stammen aus 2014. Für den Vergleich zum bisherigen Modell übertragen wir sie auf Oktober 2013. Der historische Informationsstand zum damaligen Zeitpunkt ist damit nicht rekonstruierbar. Der Vorlauf wiederholt die neuen Ausgangswerte und dient ausschließlich der technischen Schnittstelle. Er ist für Vortrendtests ungeeignet.

Im Juni 2014 wählen wir für den Studienvergleich erneut alle dann Beschäftigten unter der Grenze aus dem gesamten Panel aus. Ihr Hauptjobbrutto beträgt im Modell nach Bonin 770,81 €, nach Burauel 773,54 €. Der jeweilige Durchschnittslohn liegt bei 6,77 € und 6,78 €. Die alten Übergänge hätten den neuen Lohn schon auf 7,29 € gehoben. Die neuen Übergänge verwenden die synthetischen Ausgangsjobs erneut als Angebote. Dies begrenzt die Aussagekraft des Vergleichs.

**Anderer Beginn.** In einer separaten Rechnung starten die 720 Modellpersonen direkt im Juni 2014 unter der Schwelle. Dann folgt für Januar 2016 in B **+22,54 €** mit Bonin und **+17,40 €** mit Burauel. Die Monate davor entfallen, die personenbezogenen Zufallsfolgen beginnen neu. Dieser Vergleich verändert sowohl die Auswahl als auch die Beobachtungsdauer. Er ersetzt die Oktobergruppe nicht.

**Andere Lohnannahmen.** Für Klassenwechsel, Wiedereinstiege sowie Betriebs- und Formwechsel ziehen wir im unteren und angrenzenden Band aus den aufgebauten Jobs. Bei Burauel ergänzen wir 10 bis unter 10,50 € und 10,50 bis unter 12 € mit gleichmäßig verteilten Löhnen. Die Ergänzungen und die jeweils höchste Klasse sind vereinfachend Vollzeit mit 160 Monatsstunden. Im obersten Band setzen wir 15 € an. Verändern wir bei Bonin diesen Satz auf 12 €, sinkt B von 17,92 € auf 16,59 €. Beginnt das Gitter der Ausgangslöhne bei 4 € statt bei 3 €, ergibt B 17,85 €. Betriebswechsel, Nebenjobs und die vereinbarten Lohnsockel des Grundmodells bleiben synthetisch. Die Klassenübergänge beziehen sich auf den Grundlohn vor Sockeln, während die Auswertung den ausgezahlten Modelllohn nutzt.

**Unsicherheit der Reaktionen.** Ersetzen wir die getrennten Lohnkoeffizienten durch den gemeinsamen Wert +6,47 bei unveränderten Stundenkoeffizienten, ergibt B nur +3,54 € bzw. +2,13 €. Verschieben wir alle vier Schätzwerte gleichzeitig um jeweils einen Standardfehler nach unten und oben, ergeben sich bei Bonin −52,32 € und +96,39 €, bei Burauel −36,36 € und +66,82 €. Das sind gezielte Belastungsproben. Ohne die gemeinsame Verteilung der Schätzwerte ist daraus kein Konfidenzintervall abzuleiten. Der reine Simulationsfehler des Mittels von 0,21 € bzw. 0,12 € umfasst diese Unsicherheit nicht.

## 5 · Konsequenz und Reproduktion

Der wichtigste offene Punkt ist die Zuordnung der Reaktion zu den späteren Jobs. Ein aussagekräftiger nächster Test müsste für Betriebswechsler, durchgehend im selben Betrieb Beschäftigte und Wiedereinsteiger prüfen, wie viel der anfänglichen Lohnlücke ohne Reform bestehen bleibt. Eine höhere Zahl an Zufallsstarts würde diese Frage nicht beantworten.

Die acht Lernstarts 3001–3008 bestimmen die Parameter von A. Die 16 weiteren Starts 2015–2030 sind Kennungen für Zufallsfolgen. Die Hauptvergleiche verwenden je Start dieselben Personenlose und regionalen Schocks. Alle 15 früheren Varianten wurden im alten Panel mit ihren Einzelwerten reproduziert. Das Verfahren ist explorativ. Es wurden weder vertrauliche Einzeldaten verarbeitet noch wissenschaftliche Freigaben erteilt.

[Zahlenauszüge](bevoelkerung.json) · [Aufbau und Simulation](bevoelkerung.py) · [Stichtagsprüfung](stichtag.py) · [Verhaltensregeln](reaktionen.py) · [Tests](../../../../test_bevoelkerung2015.py) · [Vorheriger Bericht](Reaktionen.md)

Im Projektstamm mit Python ab 3.9 und der Standardbibliothek ausführen.

```sh
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.bevoelkerung
python3 -B -m pilot.pruefungen.lohn2015.ruecktest.simulation.stichtag
python3 -B -m unittest pilot.test_bevoelkerung2015 pilot.test_reaktionen2015
```

Die Ausgaben liegen unter `output/forschung/bevoelkerung/`. Die CSV enthält eine Zeile je Kunstperson. Die Geldspalten sind in Cent. Die beiden JSON-Dateien enthalten auch die einzelnen Simulationsstarts.
