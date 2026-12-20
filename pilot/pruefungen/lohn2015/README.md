# F1 · Wie empfindlich ist der Vergleich für die Mindestlohneinführung 2015?

[Konzept des Rücktests](ruecktest/README.md) · [Erste Machbarkeitsprüfung](ruecktest/Machbarkeit.md)

[Auftrag #21](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/21) · [Gebundener F1-Stand](../../f1/README.md) · [Zahlenauszüge](tabellen.json) · [Rechnung](pruefen.py) · [Tests](../../test_lohn2015.py)

**Ergänzung vom 20.12.2026.** Selbst das weiter entfernte F1-Vergleichsband von 9,35 bis unter 10,20 € liegt vollständig in einer Lohngruppe, die Dustmann und Kollegen als möglicherweise mitbetroffen einstufen. In ihrer Einteilung sinkt der Kontrast beim Stundenlohnwachstum von 0,054 auf 0,039, wenn wir die mittlere anstelle der oberen Gruppe zum Vergleich heranziehen. Die beiden Kontrollgruppen beantworten daher unterschiedliche Fragen. Ob der Lohn gerade im engeren F1-Band tatsächlich mitstieg, bleibt offen.

## Erster Prüfweg · Lohnhöhe, Verbleib und Scheinzeitpunkt

Dustmann, Lindner, Schönberg, Umkehrer und vom Berge, [Reallocation Effects of the Minimum Wage, QJE 137(1), 2022, S. 267–328](https://academic.oup.com/qje/article/137/1/267/6355463), online am 20.08.2021. Maßgeblich sind Abschnitte II.B und III.A–B, insbesondere **Tabelle II, Panel A–D, Spalten 1–5 und Anmerkung**. Wir verwenden die dort gedruckten Regressionskoeffizienten und Standardfehler. Für die Intervallgrenzen folgen wir dem Tabellenkopf. Der Fließtext verwendet teilweise eine andere Randkonvention. Grenzfälle lassen sich aus den publizierten Zahlen allein nicht erneut zuordnen.

Die Studie vergleicht Zweijahresänderungen, jeweils relativ zum Fenster 2011–2013. Für das Reformfenster werden 2014 und 2016, für die Placeboprüfung 2012 und 2014 verglichen. Ausgangslohn und Gruppenzugehörigkeit beziehen sich jeweils auf den Beginn des Fensters. Die drei Spalten umfassen 4,50 bis unter 8,50 €, 8,50 bis unter 12,50 € und 12,50 bis unter 20,50 €. Spalte 4 vergleicht unten mit oben, Spalte 5 Mitte mit oben. Kontrolliert werden unter anderem Alter, Ausbildung, Beschäftigungsumfang, Branche und Kreis. Die Standardfehler sind nach Kreis gruppiert.

| Ziel | Reformfenster unten − oben (SE) | Placebo unten − oben (SE) | Reformfenster Mitte − oben | Reformfenster unten − Mitte aus Sp. 1 und 2 |
|---|---:|---:|---:|---:|
| A · Wachstum des angenäherten Stundenlohns | 0,054 (0,0019) | 0,009 (0,0005) | 0,015 | 0,039 |
| B · Wachstum des Tageslohns | 0,093 (0,0020) | 0,011 (0,0009) | 0,025 | 0,068 |
| C · Am zweiten Stichtag beschäftigt, 0/1 | 0,008 (0,0005) | 0,002 (0,0004) | 0,002 | 0,006 |
| D · Änderung in Vollzeitäquivalenten | 0,023 (0,0008) | 0,006 (0,0005) | 0,007 | 0,016 |

**Beispiel A.** Gegen die obere Gruppe ergeben 0,060 − 0,006 = 0,054, gegen die mittlere 0,060 − 0,021 = 0,039. Der Unterschied beträgt 0,015. Der Placebokontrast aus Spalte 4 erreicht ein Sechstel des Reformkontrasts und ist gegenüber seinem Standardfehler deutlich von null entfernt. Die Differenz 0,054 − 0,009 = 0,045 ist eine Empfindlichkeitsrechnung. Für ihre Interpretation als Korrektur müsste die frühere Abweichung im späteren Zeitraum fortbestehen. Das ist unbelegt. Für die selbst gebildeten Kontraste fehlen die Kovarianzen. Die Ausgabe lässt ihre Standardfehler offen.

**F1-Anschluss.** Der [F1-Plan](../../f1/plan.json) nennt die rechts offenen Bänder 100–110 %, 100–105 % und 110–120 % von 8,50 €. Ihre Obergrenzen betragen 9,35 €, 8,925 € und 10,20 €. Alle drei liegen im mittleren Studienband. Der Abstand zur oberen Gruppe könnte auf Lohnübertragungen oder auf andere Unterschiede zwischen den Gruppen zurückgehen. Eine weiter entfernte Gruppe kann zugleich andere Branchen und Konjunkturverläufe aufweisen. Keine der Gruppen ist dadurch als unbeeinflusste Gegenwelt bestätigt.

**Austritte.** Panel C setzt Beschäftigung am ersten Stichtag voraus. Für das Gegenereignis, am zweiten Stichtag nicht beschäftigt zu sein, kehrt sich das Vorzeichen um. Die Kontraste betragen −0,8 Prozentpunkte im Reformfenster und −0,2 im Placebofenster. Daraus folgen weder absolute Austrittszahlen noch vollständige Erwerbsverläufe. Ein zwischenzeitlicher Austritt mit Wiedereinstieg bleibt möglich. Panel D setzt für Vollzeit, Teilzeit, geringfügige Beschäftigung und Nichtbeschäftigung die Werte 1, 0,5, 0,2 und 0 an. Diese Zuordnung misst keine bezahlten Stunden.

**Messgrenze.** Die administrative Stichprobe erfasst Hauptjobs zum 30. Juni, schließt Auszubildende und Personen außerhalb von 18–59 Jahren aus und verwendet im Individualansatz eine 50-%-Zufallsstichprobe nach Vorauswahl. Für A und B müssen Personen auch am zweiten Stichtag beschäftigt sein. Die Stundeninformation endet 2014. Spätere Stundenlöhne werden aus Tageslohn und durchschnittlicher Arbeitszeit je Beschäftigungsstatus angenähert. Änderungen innerhalb dieser Kategorien sind deshalb besonders relevant.

**Abweichende letzte Stelle.** Panel C im Placebo ergibt aus den ersten und dritten Spalten 0,004 − 0,001 = 0,003, publiziert sind in Spalte 4 jedoch 0,002. In Panel D ergibt die mittlere minus obere Gruppe 0,002 − 0,001 = 0,001 gegenüber 0,002 in Spalte 5. Der Prüfer erhält die publizierten Zahlen. Er verlangt, dass für einen gemeinsamen ungerundeten Wert der dritten Spalte beide Kontraste mit der Druckpräzision vereinbar sind. Das gelingt hier. Die genaue Ursache ist damit nicht bewiesen.

## Zweiter Prüfweg · Tatsächliche Arbeitszeit und Monatslohn

Caliendo, Fedorets, Preuss, Schröder und Wittbrodt, [The short- and medium-term distributional effects of the German minimum wage reform](https://link.springer.com/article/10.1007/s00181-022-02288-4), online am 05.09.2022. Die [Stichprobenabgrenzung, Abschnitte 3.2–3.3 und Tabelle 1](https://d-nb.info/1273431677/34#page=7) sowie [Gleichungen 1 und 2 und Tabelle 2, PDF-S. 18–19](https://d-nb.info/1273431677/34#page=18) beruhen auf SOEP v35. Die Auswertung nutzt 88 Raumordnungsregionen. Die Behandlungsintensität ist der durch den regionalen Durchschnitt der Anteile normierte Anteil der berechtigten Beschäftigten mit vertraglichem Stundenlohn unter 8,50 €. Sie bezieht sich im Hauptmodell auf 2013, im Placebo auf 2012. Die Ergebnisse nach Quintilen beziehen sich auf die regionale Lohnverteilung. Sie lassen sich keiner der drei Eurogruppen der ersten Studie gleichsetzen.

| Erstes Quintil · logarithmiertes Ziel | Placebo 2014 gegen 2013 | 2015 gegen 2014 | 2016–2018 gegen 2014 |
|---|---:|---:|---:|
| Stundenlohn | −0,005 (0,936) | +0,085 (0,044) | +0,206 (0,000) |
| Tatsächliche Arbeitsstunden | +0,004 (0,924) | −0,056 (0,096) | −0,099 (0,032) |
| Monatsbrutto | 0,000 (0,994) | +0,015 (0,720) | +0,091 (0,116) |

Hier stehen **gedruckte p-Werte** in Klammern. 0,000 ist eine gerundete Angabe. Kleine Placebokoeffizienten bei großen p-Werten sichern keine Gleichwertigkeit. Die regionalen Placebos und der Vergleich nach Ausgangslohn nutzen verschiedene Identifikationsannahmen. Ein günstiger Befund auf einer Ebene entkräftet keine Warnung auf der anderen.

Für eine Einheit der normierten Intensität ergibt die Umrechnung `100 × (exp(β) − 1)` aus den gerundeten Log-Koeffizienten für 2015 rechnerisch +8,87 %, −5,45 % und +1,51 %. Das sind Transformationen von drei Regressionskoeffizienten. Eine Hochrechnung auf alle ursprünglich betroffenen Beschäftigten wäre unbelegt.

Der naive Schluss vom Stundenlohn auf das Monatsbrutto scheitert selbst auf der Log-Skala. 0,085 − 0,056 = 0,029 liegt 0,014 über dem separat ausgewiesenen Monatskoeffizienten. Das überschreitet die maximal 0,0015 aus der Rundung dreier Werte auf drei Nachkommastellen. Die Studie beschreibt unter anderem Überstundenanpassungen und die Begrenzung extremer Stundenlöhne. Ohne Rohdaten lässt sich der Rest nicht zuordnen. Als weitere Gegenprobe weist das vierte Quintil 2015 einen negativen Monatskoeffizienten von −0,046 (p = 0,006) aus. Das ist ein Befund zu einer anderen Gruppe und kein direkter Test einer bestimmten Lohnübertragung.

Tabelle 1 enthält 55.310 Jahresbeobachtungen über 2013–2018. Von 2014 auf 2015 geht ihre Zahl von 10.336 auf 9.065 zurück. Die Stichprobe umfasst 2015 also 1.271 Beobachtungen weniger als 2014. Daraus lässt sich keine Anzahl verlorener Stellen ableiten. Die Studie beschränkt sich auf Beschäftigte mit den erforderlichen Informationen.

## Reichweite und Wiederholung

Beide Veröffentlichungen kamen nach dem F1-Rechtsschluss vom 31.12.2014. Die Scheinfenster enden 2014, also nach der spätestens am 27.11.2013 dokumentierten Ankündigung. Sie können Vorwegnahme enthalten. Weder der F1-Scheinzeitpunkt April 2013 noch der dort geforderte Verlauf bis Januar 2016 über alle Jobs einschließlich Abgängen ist damit reproduziert. Lebenszufriedenheit und Arbeitsdruck fehlen in diesen Tabellen. Die bestehenden Vergleiche Q25 und Q26 bleiben getrennt. Es gibt keine eigene Mikrodatenanalyse, unabhängige Prognoseprüfung oder Übertragung auf die Stufen 2022.

```sh
python3 -B pilot/pruefungen/lohn2015/pruefen.py --json
python3 -B -m unittest discover -s pilot -p test_lohn2015.py
```

Der Offline-Lauf prüft die SHA-256-Werte des unveränderten F1-Plans und der manuell erfassten Zahlenauszüge. Die Tabellen wurden für diese Ergänzung eingesehen. Bei einer neuen Fassung müssen Quelle und Transkription erneut geprüft werden.
