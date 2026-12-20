# Wie viele Beobachtungen brauchen wir und welche Vergleiche scheitern?

[P07](README.md) · [Planungsrechnung](planung.py) · [Ausfalldiagnose](diagnose.py) · [Gegenproben](../test_p07_planung.py)

**Arbeitsstand 20.12.2026.** Die Fallzahl hängt von der konkreten Aussage ab. Die Werkzeuge prüfen die Größenordnung für alle 58 Messblätter und zeigen, wie sich Ausfälle auf einen Anteil auswirken können. Die zuständigen Personen müssen die Planungswerte vor Einsicht in Zielwerte festlegen. Es gibt keine empirische Freigabe. Die folgenden Beispiele benötigen nur Python und arbeiten offline.

## Beispiel zur erheblichen Entbehrung S7

Laut den [Erstergebnissen der EU-SILC 2023 in Deutschland](https://www.destatis.de/DE/Presse/Pressemitteilungen/2024/04/PD24_147_63.html) waren 6,9 % der Bevölkerung erheblich materiell und sozial benachteiligt. Dieser gerundete Anteil dient hier als Anhaltspunkt für eine einzelne Quote in einer ähnlichen Grundgesamtheit. In einer Teilgruppe kann der Anteil deutlich anders liegen.

Wie viele Personen bräuchte man bei einer gewünschten Genauigkeit von ±1 Prozentpunkt für ein zweiseitiges 95-%-Intervall? Die Toleranz ist eine Beispielannahme. Im zweiten Szenario prüfen wir außerdem eine um 50 % größere Varianz durch das Erhebungsdesign und 80 % auswertbare Fälle. Beides sind Testeingaben.

| Anteil | Designeffekt | Auswertbar | Benötigt nach Ausfällen | Ausgangszahl |
|---|---:|---:|---:|---:|
| 6,9 % | 1 | 100 % | 2.468 | 2.468 |
| 6,9 % | 1,5 | 80 % | 3.702 | 4.628 |
| 50 % als größte mögliche Binärvarianz | 1 | 100 % | 9.604 | 9.604 |

```sh
python3 forschung/p07/planung.py --indikator S7 --parameter '{"halbbreite":0.01,"anteil":0.069,"designeffekt":1.5,"ruecklauf":0.8}'
python3 forschung/p07/planung.py --indikator K1
python3 forschung/p07/planung.py
```

Der letzte Aufruf rechnet je Blatt ein **künstliches Beispiel**. Bei Parametereingabe sind `halbbreite`, `designeffekt` und `ruecklauf` immer erforderlich. Rücklauf bezeichnet hier den Anteil vollständig auswertbarer Einheiten an allen ursprünglich einbezogenen Berechtigten. Bei Längsschnitten ist der für das ganze Messfenster verwendbare Anteil relevant. Bei Anteilshalbbreiten bedeutet 0,01 einen Prozentpunkt. Bei Mittelwerten und Verhältnissen gelten die Einheiten der Karte.

## Rechenwege und Grenzen

Die Näherung für eine einzelne Gruppe verwendet n = (z × σ / h)² für gewünschte Halbbreite h. z ist das Standardnormalquantil bei 1 − 0,05 / (2k) für k gemeinsam geplante Intervalle des Blatts. Die [Bonferroni-Aufteilung](https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm) bezieht sich hier nur auf die angegebenen Ausgaben innerhalb einer Gruppe. Ein geplanter Vergleich über mehrere Gruppen oder Blätter braucht eine eigene Fehlerkontrolle. Die Ausgabe nennt das Niveau pro Intervall und die verwendete Standardabweichung. Bei S1 gehört die ausgegebene Standardabweichung zum Anteilsmodell. Für den Mittelwert kommt separat die Obergrenze von fünf Punkten hinzu.

| Planungsregel | Was als Eingabe benötigt wird | Rechenprobe bei vollständiger, unabhängiger Beobachtung |
|---|---|---|
| Mittel | `streuung` aus unabhängigen Vorperioden. | h = 0,1 × σ ergibt 385 Einheiten. Das kann etwa auf Z1 je Person und Wochentag angewandt werden. |
| Anteil | σ² = p × (1 − p). Ohne `anteil` wird p = 0,5 zur Varianzplanung verwendet. | Bei fünf Prozentpunkten 385 Einheiten. Für K3 und S6 je zwei Ausgaben, zusammen 503 Fälle je Gruppe. |
| Verteilung | Je Stufe eine Anteilsplanung mit p = 0,5 als Varianzobergrenze. Klassen für E2 und P4 mit `klassen` angeben und Grenzen separat festhalten. | S1 mit elf Stufen und zusätzlichem Mittelwert verlangt für fünf Prozentpunkte und `mittel_halbbreite` = 0,5 Punkte rund 821 Fälle. Für Mittel auf 0–10 gilt σ ≤ 5. |
| Verhältnis | P3 mit R = Summe Kinderminuten / Summe Personalminuten. Für jedes unabhängige Aggregat den Rest Y − R × X aus Kinderminuten Y und Personalminuten X ermitteln. `streuung` der Reste durch `nenner_mittel` von X teilen. | Bei Streuung 2 und mittlerem Nenner 4 in derselben Zeiteinheit ergeben sich für h = 0,05 rund 385 Einheiten. Kleine oder instabile Nenner gefährden die [Näherung](https://online.stat.psu.edu/stat506/Lesson04). |
| Haupttest | [P04](../p04/README.md) verlangt `delta` in Cent für L1 bzw. Wochenminuten für K1. `streuung` meint die Streuung **der Veränderung**, nicht der Ausgangswerte. | Bei h = δ = 0,2 × σ etwa 476 unabhängige Einheiten je Arm, insgesamt 952. Diese standardisierte Eingabe ist keine projektseitige Relevanzgrenze. |

Bei G2 genügt das Intervall für Ja unter den gültigen Ja/Nein-Antworten. S4 umfasst elf Stufen und den oberen Antwortbereich, G3 je 29 mögliche Tageszahlen in drei Ansichten. Für E2 und P4 demonstrieren fünf Klassen den Ablauf. Die Klassierung muss vor der Erhebung begründet werden. Bei K10 entsprechen 25 mögliche Summenwerte den zwölf dreistufigen Items. Für S3 gibt es ebenfalls 25 Werte, auf einer fachlich anderen Skala.

Für die zwei Hauptfragen rechnen wir vereinfachend mit gleich großen, voneinander unabhängigen Armen gleicher Streuung. Bei α = 0,025 und z = Φ⁻¹(1 − α/2) darf der Standardfehler höchstens min(h/z, δ/(z + Φ⁻¹(0,8))) betragen. Je Arm werden näherungsweise 2 × (σ / maximaler Standardfehler)² Fälle benötigt. Ungleiche Größen, Schichtung, gestaffelte Einführung, wiederverwendete Vergleichsgruppen und räumliche Abhängigkeit verlangen die Simulation aus P04.

Der [Designeffekt](https://wwwn.cdc.gov/nchs/NHANES/tutorials/ReliabilityOfEstimates.aspx) ist das Verhältnis der Varianz im geplanten Design zur Varianz bei einfacher Zufallsauswahl. Die ungerundete Fallzahl wird damit multipliziert, aufgerundet und anschließend durch den auswertbaren Anteil geteilt und erneut aufgerundet. Die [WHO-Planungsanleitung](https://cdn.who.int/media/docs/default-source/ncds/ncd-surveillance/steps/part2-section2.pdf?download=true#page=5) beschreibt die Korrekturen. Derselbe Faktor eignet sich selten für alle Kennzahlen. Viele Minuten derselben Einrichtung ersetzen keine unabhängigen Einrichtungen. Vor Freigabe müssen Simulationen auch seltene Antwortklassen, schwankende Gewichte, Ausfallmechanismen und die tatsächliche Abdeckung der Intervalle prüfen.

## Ausfälle nach Gruppe, Sprache, Modus und Welle

```sh
python3 forschung/p07/diagnose.py
python3 -m unittest discover -s forschung -p 'test_p07*.py'
```

Der erste Aufruf verwendet [erfundene Zählwerte für G2](beispiel.json). Alternativ kann ein Pfad zu einer zulässigen Aggregatdatei gleichen Aufbaus angegeben werden. Pro Lauf genau ein binäres Merkmal mit festgelegter Definition verwenden. Für eine Antwortverteilung jede Kategorie getrennt gegen alle übrigen prüfen. Nur disjunkte Zellen, eindeutige Beobachtungseinheit, keine Gewichte, keine Einzelangaben. Ausgabe und kleine Zellen unterliegen weiter P03.

- Das vorgegebene Raster enthält auch erwartete Kombinationen ohne Daten. Eine nicht gelieferte Zelle, kein berechtigter Fall und ein vollständiger Ausfall unter Berechtigten haben verschiedene Bedeutungen.
- Jede Gegenüberstellung variiert genau eine Achse. Bei Sprache X und Papier haben in Gruppe A drei von sieben Antwortenden Hilfe erwartet, in B fünf von zehn. In A waren aber zehn Personen berechtigt. Wenn keine oder alle drei unbekannten Antworten positiv sind, liegt A bei 30 bis 60 %. Für A minus B sind **−20 bis +10 Prozentpunkte** möglich. Selbst die Richtung ist offen.
- Die Grenzen gelten für die einbezogenen Berechtigten vor Stichprobenunsicherheit. Unterschiede nach Sprache oder Modus können an der Zusammensetzung der Gruppen liegen. Ein Intervall ohne null belegt weder einen Effekt noch die Vergleichbarkeit. Das Beispiel enthält eine Welle, also keine zeitliche Prüfung.

## Was bereits aus Originalquellen folgt

**Sprachfassungen.** Das [IAB dokumentiert in PASS](https://fdz.iab.de/unsere-datenprodukte/personen-und-haushaltsdaten/pass/wichtige-hinweise-zur-datenqualitaet-einzelner-variablen-in-den-fremdsprachigen-erhebungsinstrumenten/) Korrekturen zu arabischen, russischen und ukrainischen Fragebögen. Für bestimmte Fragen steht −4 dort für eine irrtümlich nicht gestellte Frage. Beim [SOEP-Item plh0182](https://paneldata.org/soep-core/datasets/pl/plh0182) steht derselbe Wert für eine unzulässige Mehrfachantwort. Ein gemeinsamer automatischer Ausfallcode wäre sachlich falsch. Die konkrete Variable, Version, Sprache und Welle müssen in der jeweiligen Korrekturliste nachgesehen werden. Aus dem Hinweis folgt keine pauschale Sperre für Personen einer Sprache.

**Erhebungsform und Gruppe.** Die [RKI-Auswertung, Anhangstabelle 10](https://edoc.rki.de/bitstream/handle/176904/13098/JHealthMonit_2025_4_Panel_Depression_Angst.pdf?isAllowed=y&sequence=1#page=18) nennt bei Erwachsenen für PHQ-8 ≥ 10 in GEDA 2023 einen Anteil von 14,4 % und im Panel 2024 von 20,8 %. Bei den 18- bis 29-Jährigen stehen 19,4 % und 32,4 % nebeneinander. Das sind veröffentlichte Schätzungen zu einem Schwellenwert. S3 betrachtet den gesamten Summenwert. Die [Methodenstudie des RKI](https://edoc.rki.de/handle/176904/13101) zeigt anhand der Erhebungen 2024, dass sich neben dem Modus auch Erreichbarkeit und Fragebogendesign unterscheiden. Die Differenzen taugen daher weder als gesicherter Zeittrend noch als Korrekturfaktor oder politische Wirkung.

## Was vor der Abnahme fehlt

1. **Je Blatt und Ausgabe** müssen die Verantwortlichen die Zielpräzision in Originaleinheiten und den Geltungsbereich dokumentieren. Für L1 und K1 fehlt außerdem die fachlich begründete kleinste relevante Änderung. Die Rechenproben lassen `mindestfallzahl` bewusst offen.
2. **Je Datenfassung** fehlen geprüfte Berechtigtenzahlen, Ausfallgründe, Gewichte, gemeinsame Zeitfenster und unabhängige Verbünde. Für diese Kombination die Fallzahl und Zahl unabhängiger Gruppen vor Einsicht in Zielwerte simulieren.
3. **Je beabsichtigtem Vergleich** braucht es gleichwertige Instrumente und Filter, geprüfte Übersetzungen sowie Daten zur Überlappung der Erhebungsformen. Für Skalen die Messgleichheit und für alle Gruppen die Empfindlichkeit gegenüber selektiven Ausfällen belegen. Bei offenen Befunden bleibt die Gegenüberstellung gesperrt.
4. **Vor wissenschaftlicher Verwendung** sind Datenrechte, unabhängige Prüfung und Entscheidung nach P01 erforderlich. Eine politische Wirkung braucht zusätzlich den geprüften Kausalnachweis.
