# G1 · Wer erreicht 2035 und 2045 das Erwerbsalter?

[Auftrag #26](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/26) · [Kohorten](kohorten.py) · [Quellenauszug](q30.csv) · [Ausleser](q30.py) · [Rechnung](pruefen.py) · [Tests](../test_g1.py)

**G1.1 vom 20.12.2026.** In den drei betrachteten Varianten der amtlichen Vorausberechnung sinkt die Zahl der Menschen von 20 bis einschließlich 66 Jahren bis 2035 um rund 3,2 bis 4,9 Millionen gegenüber 2024. Wer tatsächlich erwerbstätig sein wird, bleibt offen. Der eigene Rechenlauf verwendet ausschließlich erfundene Jahrgänge.

## Zeitliche Trennung und amtliche Werte

Die [16. koordinierte Bevölkerungsvorausberechnung von Destatis, Q30](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Bevoelkerungsvorausberechnung/annahmen_ergebnisse_16te_kBv.html) wurde am **11.12.2025** veröffentlicht. Ihr Ausgangsbestand vom 31.12.2024 macht sie nicht rückwirkend für den [Wahlvergleich mit Informationsschluss 22.02.2025](../../forschung/p09/README.md) verfügbar. G1 ist eine spätere Entwicklungsrechnung. 2025 dient als erstes Fortschreibungsjahr. Dieselben Regeln gelten 2026–2029 und unverändert ab 2030 bis 2045. Parteivorhaben werden nicht fortgeschrieben.

Wir halten unter den 27 Varianten die Annahmen G2 und L2 fest. Für 2070 ergeben sie 1,47 Kinder je Frau und eine Lebenserwartung bei Geburt von 84,5 Jahren für Männer und 87,7 Jahren für Frauen. So lässt sich die Wanderungsannahme einzeln variieren. Die folgenden Stichtagszahlen in **Tausend Personen** stammen aus dem [Statistischen Bericht, Blatt csv-12421-b03](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Bevoelkerungsvorausberechnung/Publikationen/Downloads-Vorausberechnung/statistischer-bericht-bvb-deutschland-2070-5124202249005.html?nn=1446830).

| Destatis | Saldo 2025 → ab 2030 pro Jahr | 2035 gesamt | davon 20–66 | 2045 gesamt | davon 20–66 |
|---|---:|---:|---:|---:|---:|
| 1 · G2L2W1 | 150 → 150 | 80.858,1 | 46.382,3 | 77.916,7 | 44.710,5 |
| 2 · G2L2W2 | 225 → 250 | 81.985,7 | 47.233,3 | 80.334,2 | 46.452,1 |
| 3 · G2L2W3 | 300 → 350 | 83.113,2 | 48.084,2 | 82.751,8 | 48.193,6 |

2024 stehen 83.577,0 Tausend insgesamt und 51.247,2 Tausend im Erwerbsalter in der Mappe. Die Differenz zwischen W1 und W3 im Erwerbsalter erweitert sich von 1.701,9 Tausend im Jahr 2035 auf 3.483,1 Tausend im Jahr 2045. Diese Spannweite gilt allein bei festem G2 und L2. Sie ist kein Wahrscheinlichkeitsintervall. W2 hat keinen Vorrang. Unsicher bleiben auch Sterblichkeit, Geburten und mögliche Krisen.

Der [CSV-Auszug](q30.csv) enthält die drei Varianten für alle Jahre von 2024 bis 2045, ab 2025 als Szenarien. Er ergänzt Geburten, Sterbefälle und Wanderungssaldo aus Blatt `csv-12421-01`, Geschlecht insgesamt. Die Zahlen werden auf Personen umgerechnet und zur Entfernung binärer Darstellungsreste auf Hunderter gerundet. Bei maximal 50 Personen Rundung je Summand beträgt die rein rechnerische Prüfschranke für die drei Altersgruppen plus Gesamtzahl 200, für zwei Jahresbestände und drei Bewegungen 250. Die vorkommenden Reste liegen jeweils bei höchstens 100. Die Schranken prüfen die Abschrift und ersetzen keine fachliche Toleranz.

## Gegenprobe mit später bekannten Beobachtungen

Die [Jahresbestände](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Bevoelkerungsstand/Tabellen/familienstand-jahre-5-basis-2022.html), [Lebendgeborenen und Gestorbenen](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Sterbefaelle-Lebenserwartung/Tabellen/lrbev04.html) sowie [Wanderungen über die Bundesgrenzen, Zeile Insgesamt](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Wanderungen/Tabellen/wanderungen-nach-geburtsstaaten-jahr-05.html?nn=209080) sind eigene Veröffentlichungen von Destatis. Alle Werte hier in Personen.

| Jahr | Anfang | Geburten | Sterbefälle | Zuzüge | Fortzüge | Ende | ungeklärter Rest |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024 | 83.456.045 | 677.117 | 1.007.758 | 1.694.192 | 1.264.009 | 83.577.140 | +21.553 |
| 2025 | 83.577.140 | 654.241 | 1.006.588 | 1.479.944 | 1.244.944 | 83.467.117 | +7.324 |

Der Rest ist der veröffentlichte Endbestand abzüglich Anfangsbestand und beider Salden. Der [Qualitätsbericht zur Fortschreibung, S. 9](https://www.destatis.de/DE/Methoden/Qualitaet/Qualitaetsberichte/Bevoelkerung/bevoelkerungsfortschreibung-2024-auf-basis-zensus-2022.pdf?__blob=publicationFile&v=2#page=9) beschreibt gesonderte Korrekturen. Ihr genauer Beitrag hier ist ungeklärt. Auch die 140 Personen Abstand zwischen dem Jahresendbestand 2024 und dem Startwert der Mappe bleiben sichtbar. Kein Rest wird der Wanderung zugeschlagen.

Die Ansätze für Ende 2025 liegen bei W1 um 111.517 und bei W2 um 35.917 unter dem beobachteten Bestand. W3 liegt um 39.683 darüber. Allein der jeweilige Wanderungssaldo weicht um −85.000, −10.000 und +65.000 ab. Q30 erschien bereits im Dezember des Zieljahres. Diese bekannte Beobachtung eignet sich zur Fehlersuche. Daraus folgen keine Variantenwahl und keine unabhängige Bestätigung für 2035 oder 2045.

## Kunstkohorten zum Nachrechnen

Die 1.800 Kunstpersonen verteilen sich Ende 2024 auf 80 Jahrgänge von 0 bis 79 Jahren. Jeder Jahrgang zählt 20 Personen, die 50- bis 69-Jährigen jeweils 30. Jährlich kommen 10 Neugeborene hinzu. Aus den seit Geburt anwesenden Jahrgängen scheiden 20 im Alter 75 durch Tod und vier im Alter 45 durch Fortzug aus. 7, 9 oder 11 Personen ziehen im Alter 25 zu. Die Varianten spiegeln allein die Reihenfolge der Salden von Q30. Die konstanten künstlichen Ströme isolieren den Rechenweg. Die Alterswahl und die Fallzahlen besitzen keine empirische Bedeutung.

Für jede Kombination aus Geburtsjahr, Geschlecht, Aufenthaltsbeginn und Qualifikationsmerkmal gilt exakt **Ende = Anfang + Geburten − Sterbefälle + Zuzüge − Fortzüge**. Abgänge aus noch nicht vorhandenen Gruppen und negative Bestände sperren den Lauf. Das Alter folgt aus dem Kalenderjahr. Zugänge können frühestens im Folgejahr wieder ausscheiden.

Im Kunstfall W2 ergeben sich 2035 insgesamt 1.800 + 11 × (10 − 20 + 9 − 4) = 1.745 Personen, 2045 noch 1.695. Im Erwerbsalter sind 1.055 und 1.035. Bei zwei Jahren Wartezeit statt sofortigem Zugang fallen jeweils 18 Personen aus dem zugänglichen Potenzial heraus. Allein durch den Wechsel der Regel verändert sich die Altersstruktur nicht.

Die Rechnung trennt Aufenthalt seit Geburt, unter zwei, zwei bis vier und ab fünf Jahre. Der künstliche Abschlussstatus wechselt paarweise zwischen Abschluss, ohne Abschluss und offen. Die Gruppe steht für den angenommenen Status im Erwerbsalter, auch bei jüngeren Jahrgängen. Sie dient lediglich zur Aufteilung. Weder Wartezeit noch Abschlussstatus bilden deutsches Aufenthaltsrecht oder tatsächliche Arbeitsmarktchancen ab. Ein Gegentest ersetzt zwei Fortzüge durch zwei Zuzüge gleichen Alters. Trotz Saldo null ändert sich der Zugang. Für echte Schätzungen fehlen nach Alter und Aufenthaltsdauer getrennte Bruttoströme, Erwerbsquoten, Anerkennung von Abschlüssen, Sprachkenntnisse, Betreuung und Wohnzugang.

## Gemeinsamer Pfad für G2, G5 und G6

```python
from pilot.g1.pruefen import aussenpfad, pruefe_paar, bericht

basis = aussenpfad("W2", "bruch")
reform = aussenpfad("W2", "bruch")
vertrag = pruefe_paar(basis, reform)
jahr = vertrag["jahre"]["2035"]
kohorte = bericht()["varianten"][vertrag["variante"]]["2035"]
```

Jede Wanderungsvariante hat zwei technische Außenpfade. Der konstante Pfad verwendet die Feldnamen und Startwerte von P09, Indexbasis 2025 = 100, Zinsänderung null Basispunkte, Partnerreaktion aus. Im zweiten Pfad gilt ab 2030 eine angenommene Handelshürde mit Exportnachfrage 90, Importpreis 110, Energiepreis 120, Zinsänderung +100 Basispunkte, Investitionen 95 und Produktivität 98. Die Indizes sind vorgegebene Testwerte. Der Schock erzeugt keine automatische Wanderungsreaktion. Ein möglicher Zusammenhang müsste getrennt identifiziert werden.

Kennung, Variante, Stand, vollständige Jahresfolge und Werte müssen in beiden Armen dem vereinbarten Vertrag entsprechen. Andere Handelsannahmen oder ein gleichzeitig fest vorgegebener und endogen bestimmter Investitionspfad benötigen einen neuen Vertrag. G2 darf die Altersgruppen als technische Probe nutzen. Die wirtschaftliche Kopplung bleibt gesperrt.

## Reproduktion und offene Abnahme

```sh
python3 -B pilot/g1/pruefen.py --json
python3 -B -m unittest discover -s pilot -p test_g1.py
```

Optional vergleicht `python3 -B pilot/g1/pruefen.py --xlsx /pfad/zur/mappe.xlsx` alle 66 Zeilen erneut mit der lokal vorliegenden [Originalmappe, Version 3](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Bevoelkerungsvorausberechnung/Publikationen/Downloads-Vorausberechnung/statistischer-bericht-bvb-deutschland-2070-5124202249005.xlsx?__blob=publicationFile&v=3). Der Abgleich wurde bei der Erstellung durchgeführt. Beide SHA-256-Werte stehen in [q30.py](q30.py). Quelle der veränderten Tabellenauszüge ist das Statistische Bundesamt (Destatis), 2025.

Die nächste Prüfung muss die beobachteten Bilanzreste aufklären, historische Datenstände archivieren und getrennte, bisher ungesehene Jahrgänge oder spätere Ergebnisse vorab reservieren. Je Horizont sind Abstände nach Alter und Komponente gegen einfache Fortschreibung und die passende frühere Destatis-Fassung zu messen. Fachliche Toleranzen, Prüfdatum, Revisionen und ein unabhängiges Votum fehlen. Für 2035 und 2045 sind weder eigene nationale Zahlen noch kausale Programmeffekte freigegeben.
