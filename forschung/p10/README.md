# P10 · Woran wir eine unzureichende Rechnung erkennen

[Auftrag #40](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/40) · [Prüfmatrix](matrix.json) · [Messfunktionen](validierung.py) · [Gegenproben](../test_p10.py)

**Fassung 1 vom 20.12.2026.** Festgelegt ist der Entwurf für 24 Prüfungen. Fünf technische Prüfungen laufen mit konstruierten Fällen. Für 19 weitere Prüfaufträge fehlen noch empirische Voraussetzungen. Die [Evidenzsichtung P05](../p05/README.md) ist offen. Die unabhängige Prüfung und die Entscheidung über die wissenschaftliche Nutzung stehen aus. Es wurden weder zurückgehaltene Daten eingesehen noch Prognosen abgegeben.

## Was ein Bestehen bedeutet

1. **Exakte Rechnungen.** Für Geld, Zeit, Kapazität und Bilanz sind Mindestvorteil und Fehlertoleranz null. Belege, Vorzeichen und beide Zustände müssen einzeln stimmen. Eine falsche Basis und eine ebenso falsche Reform können dieselbe Differenz ergeben. Im [P09-Fall](../p09/README.md) werden 135.000 und 150.000 Cent, 300 und 120 Minuten je Ausgangskind, 1.200 zusätzliche Minuten im Nachbarort und acht zusätzliche Plätze im Verbund geprüft. Bei fehlendem Mittwoch müssen 240 bis 660 Minuten möglich bleiben. Ungeklärte Centbruchteile und fehlende Angaben dürfen keine gerundeten Treffer erzeugen. Eine Reform ohne Regeländerung muss überall eine Differenz von null ergeben.
2. **Empirische Aussage.** Die Matrix dokumentiert je Prüfung Ziel, Kenntnisstand, Prüfdaten, Referenz, Fehlermaß samt Einheit und Sperrgrund. Ein `null` für Toleranz oder Mindestdifferenz sperrt die Entscheidung. Der generische Grenztest verlangt einen Fehler höchstens in Höhe der Toleranz und einen Gewinn gegenüber der Referenz mindestens in Höhe der Mindestdifferenz. Eine Gleichheitsprüfung ohne geforderten Vorteil braucht später eine begründete Null für den Mindestvorteil. Bei Placebos ist der relevante Vergleich die Nähe zu null. Ungeeignete Daten oder ein unzureichender Vergleich sperren unabhängig vom Zahlenwert.
3. **Grenzen vorab begründen.** L und U legen je Ziel, Gruppe und Horizont in Originaleinheiten die kleinste entscheidungsrelevante Differenz fest. Die zulässige Modellabweichung muss zur späteren Verwendung und zum Messfehler passen. Mit unabhängigen Vorperioden Streuung, Ausfälle, Verbundgröße und Intervallabdeckung simulieren. Für Hauptwirkungen gelten genau die [beiden Tests aus P04](../p04/README.md) mit 97,5-%-Intervallen und mindestens 80 % geplanter Teststärke bei der relevanten Änderung. Für Vorhersagen sind eigene Fehlergrenzen nötig. [P07](../p07/planung.md) liefert erste Planungsrechnungen.
4. **Prüfstand erhalten.** Vor dem ersten Ergebnis die konkrete Matrix samt Verfahren, Grenzwerten, Quellfassungen, Code, Zufallsstarts, Gruppenzuordnung, Prüfzeit, Begründungen und Zuständigkeiten versionieren. Z protokolliert Zugang und zulässige Ausgabe, U prüft getrennt, L entscheidet nach [P01](../p01/README.md). Änderungen erzeugen eine neue Fassung mit Anlass, Vorgänger und bereits bekannten Ergebnissen. Nach Anpassung nur an neuen unbenutzten Prüfdaten bestätigen. Die alte Verfehlung bleibt dokumentiert. Zur Prüfung der Modellqualität siehe [AQuA Book](https://www.gov.uk/guidance/the-aqua-book).

## Entwicklung, Kalibrierung und Prüfung trennen

| Abschnitt | Datenschnitt | Wofür er verwendet werden darf |
|---|---|---|
| Entwicklung | Künstliche P04- und P09-Fälle, Befunde 2015, alle schon bekannten Publikationen | Entwurf und Fehlerbehebung. Keine unabhängige Bestätigung. |
| Kalibrierung | Vorab ausgewählte frühere Perioden und getrennte Verbünde | Parameter und Rechenwege festlegen. Unsicherheit des Datenstands dokumentieren. |
| Strukturprüfung | Vorab reservierte Kombinationen aus Region, Haushaltstyp und Erwerbsform | Median und Dezile mit der gleich abgegrenzten Referenz vergleichen. Stichprobenfehler je Zelle berücksichtigen. Keine gemeinsame Haushaltsverteilung aus unverbundenen Jobdaten ableiten. |
| Historischer Rücktest | Getrennt verwahrte Einzeldaten zu den späteren Reformen, sofern erhältlich | Eingefrorene Spezifikation nachbauen. Publizierte Ergebnisse zu 2022 sind bereits bekannt. |
| Künftige Prüfung | Erst nach Abgabe beobachtete Quartale und separat archivierte Revisionen | Ausschließlich die vorher bezeichneten Prognosegrößen bewerten. |

Für Strukturtests zusammenhängende Haushalte, Personen mit mehreren Jobs und abhängige Regionen vorab zu unteilbaren Verbünden zusammenfassen. Die Funktion `trenne` prüft eindeutige, disjunkte Verbundlisten. Sie kann verdeckte Beziehungen nicht erkennen. Für Zeitreihen sind frühere Beobachtungen derselben Reihe erlaubt. Die künftigen Zielquartale dürfen bei Schätzung, Auswahl und Intervallbildung nicht auftauchen. Im Wahlvergleich zählt nur die bis einschließlich 22.02.2025 tatsächlich verfügbare Fassung. Der Wohngeldbestand vom 31.12.2023 ist ein bekannter [Plausibilitätsvergleich](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/09/PD24_373_22311.html). Reine Haushalte, Teilhaushalte und jährliche Zahlungen haben verschiedene Nenner.

## Drei getrennte Mindestlohnfragen

Die [amtliche Zeitreihe](https://www.destatis.de/DE/Themen/Arbeit/Verdienste/Mindestloehne/Tabellen/mindestlohnbereich.html) liefert den zeitlichen Bezug. Die in der Matrix angegebenen Stichtage begrenzen das zulässige Vorwissen. Die Ausgangsgruppenbildung kann deutlich früher liegen. Vor jeder Anwendung müssen die damals bekannten Ausnahmen, Ankündigungen und Datenstände rekonstruiert werden.

| Stufe | Zielmonat L1 | Welchen Vergleich wir verwerfen |
|---|---|---|
| Einführung Januar 2015 | Januar 2016 | Ein Anstieg nur bei Weiterbeschäftigten beantwortet die Frage für alle ursprünglich Betroffenen nicht. |
| Erhöhung Juli 2022 | Juli 2023 | Das P04-Band von 100 bis unter 110 % von 10,45 € reicht bei ganzen Cent von 10,45 bis 11,49 €. Es liegt vollständig unter der Oktobergrenze von 12 €. |
| Erhöhung Oktober 2022 | Oktober 2023 | Die Zuteilung nach einem bereits durch die Julistufe veränderten Lohn kann die Gruppen verschieben. |

**Für beide Stufen 2022 liegt B vor dem frühesten glaubwürdigen Signal beider Schritte.** Wer bei fortbestehender Berechtigung und unverändertem Lohn im Juliband liegt, wäre im Oktober ebenfalls betroffen. Die [Gegenprobe](../test_p10.py) untersucht alle Centwerte. Ohne unabhängige Variation ist bei T+12 kein isolierter Julieffekt identifiziert. Für den gesamten Pfad bräuchte man einen plausibel unbeeinflussten Vergleich. Der zusätzliche Oktoberschritt verlangt eine Gegenwelt mit Julischritt und ohne Oktoberanhebung. Geänderte Minijobgrenzen, Tarifanpassungen und Ausstrahlung sind gesondert zu prüfen.

- Zwölf Vorperioden, Scheinänderung zwischen B−11 und B−6 und Alternativbänder aus [P04 Lohn](../p04/lohn.md) prüfen. Die Plausibilität einer Trendabweichung unabhängig von den Zielwerten begründen. Im Beispiel aus P04 bleiben 30 Euro Unterschied. Bei einer zusätzlichen unbehandelten Drift von 30 Euro verschwindet er, bei 40 Euro bleiben −10 Euro. Das ist eine algebraische Probe. Für die spätere robuste Inferenz [Rambachan und Roth](https://doi.org/10.1093/restud/rdad018) einschließlich [Korrektur](https://doi.org/10.1093/restud/rdad056) prüfen.
- Alle Jobs und Abgänge einbeziehen. Fehlende Einkommen nach Gruppe variieren, bei unbelegter Obergrenze keine enge Spanne ausgeben. Bei [Betreuung](../p04/betreuung.md) den Angebotseffekt von der Nutzung trennen. Gegen noch nicht angekündigte Regionen, Personalabzug im Umland und veränderte Nachfrage prüfen. Eine Stichtagsstudie erfordert eigene Prüfungen der Sortierung, anderer Sprünge und Reichweite.
- Vor Übertragung gleiche Leistung, Population, Horizont und Messung nachweisen. Unterschiede in den Merkmalen, die den Effekt verändern, je Ausgangsgruppe berichten. Ohne gemeinsame Datenbereiche keine Punktschätzung für die fehlenden Gruppen. Eine Studie zu Elternzufriedenheit belegt keine kindliche Entwicklung. [Methodisches Beispiel zur Übertragung](https://pubmed.ncbi.nlm.nih.gov/32253789/).

## Vorhersage mit künftigem Prüfdatum

**Testgegenstand ist der deutsche Nominallohnindex** nach Vollzeit, Teilzeit und geringfügiger Beschäftigung aus [GENESIS 62361-0013](https://genesis.destatis.de/datenbank/online/statistic/62361/table/62361-0013), derzeit 2025 = 100. Diese beobachtbare externe Reihe prüft eine Vorhersagemethode. Sie ersetzt weder den Monatsverdienst aller Ausgangspersonen L1 noch einen politischen Wirkungsnachweis. Ein späterer Simulator braucht eine vorab begründete Abbildung auf diese Reihe und eine eigene Abgabe.

| Vorgeschlagener Termin in Berlin | Vorgehen |
|---|---|
| 30.11.2028, Tagesende | Je Gruppe Q1–Q3 aus 2008–2028 in der bis dahin verfügbaren Fassung sichern. Fehlende Werte, ungeklärte Methodenbrüche oder geänderte Indexbasis stoppen die vorgesehene Abgabe. |
| 15.12.2028, spätestens Tagesende | Eingaben, Berechnung und alle neun Punktprognosen je Modell inklusive Intervallen extern datierbar hinterlegen. Ohne fristgerechte Abgabe kein prospektiver Test. |
| Q1, Q2 und Q3 2029 | Erste Veröffentlichung jeder Zielzelle mit Datum und Fassung unverändert archivieren. |
| 31.03.2030 | Alle drei Gruppen separat gegen die ersten beobachteten Werte prüfen. Keine ersatzweise Auswahl anderer Quartale. |
| 30.09.2030 | Dann verfügbare Fassung als eigene Revisionsprüfung berichten. Keine nachträgliche Änderung der Vorhersagen. |

Für jedes Quartal übernimmt die einfache Fortschreibung das entsprechende Vorjahresquartal. Das Gegenmodell addiert noch einmal den Zuwachs desselben Quartals von 2027 auf 2028 in Indexpunkten. Je Modell, Gruppe und Quartal die absoluten Ein-Schritt-Fehler der Jahre 2010–2028 aus den jeweils beiden Vorjahren derselben archivierten Fassung bilden. Radius des nominellen 90-%-Intervalls ist der 18. kleinste der 19 Fehler, untere Grenze mindestens null. Die Abhängigkeit zwischen Jahren und Revisionen verhindert eine garantierte Abdeckung.

Fehler ist Prognose minus Beobachtung. Je Gruppe mittleren absoluten Fehler (MAE), mittleren vorzeichenbehafteten Fehler, Anteil inklusive Rand getroffener Intervalle, mittlere Breite und [Winkler-Score](https://otexts.com/fpptr/distaccuracy.html) berichten. Letzterer addiert zur Breite das 20-Fache des Abstands außerhalb des 90-%-Intervalls. Für MAE und Score ist der Gewinn der Referenzfehler abzüglich Modellfehler. Bei drei Quartalen je Gruppe gibt es nur vier mögliche Trefferquoten. Selbst drei Treffer sind kein Nachweis zuverlässiger Kalibrierung. Weitere unabhängige Prüfzeiträume vorher festlegen.

## Vier verschiedene Quellen von Unsicherheit

| Prüfung | Numerische Gegenprobe und Folgerung |
|---|---|
| Parameter | Die Paare (10 €, 120 h) und (12 €, 100 h) ergeben jeweils 1.200 €. Freies Neukombinieren erzeugt zusätzlich 1.000 und 1.440 €. Gemeinsame Ziehungen erhalten die Paarung. Später Verteilung und Abhängigkeit aus unabhängigen Daten belegen. [JRC zu abhängigen Eingaben](https://publications.jrc.ec.europa.eu/repository/handle/JRC114459) |
| Modellstruktur | Die Marktproben aus P09 liefern bei vier freien Einheiten je nach Regel null oder vier zusätzliche Einheiten. Auch bei gleicher Menge weichen Preise und Verdrängung voneinander ab. Jede Struktur bei gleichem Außenpfad gesondert berichten. |
| Vorannahmen | Für eine künstliche Normalbeobachtung 1 mit Standardfehler 1 ergeben Normalpriore mit Mittel 0 bzw. −2 und Standardabweichung 1 die Posterior-Mittel +0,5 bzw. −0,5. Vor und nach Anpassung Prognoseverteilungen gegen plausible Werte prüfen. Bei realer Bayes-Anwendung zusätzlich Konvergenz, Fehlanpassung und neue Daten prüfen. [Bayesian Workflow](https://arxiv.org/abs/2011.01808) |
| Szenarien | 100 auf 110 und 200 auf 190 ergeben −10 bis +10 als Spanne der gepaarten Differenzen. Für jeden benannten Schock eigene Basis und Reform ausweisen. Keine Vertrauensgrenzen oder Wahrscheinlichkeiten daraus ableiten. |

## Lokal nachrechnen

```sh
python3 forschung/p10/pruefen.py
python3 -m unittest discover -s forschung -p 'test_p10*.py'
```

Die Prognoseprobe verwendet erfundene Indexverläufe. `vorhersage` verarbeitet ausschließlich Eingangsreihen, `auswerten` erhält die gespeicherten Prognosen und genau eine spätere Beobachtungsfassung. Archivierung, Zeitstempel, Datenrechte und unabhängige Voten sind damit noch nicht hergestellt.
