# R0 · Vom Wahlprogramm zur Einzelregel

**Bundestagswahl 2025 · Arbeitsstand vom 22. Dezember 2026 · [Aufgabe #79](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/79) bleibt offen.**

Am einfachsten beginnt die Prüfung bei den [202 Einträge mit konkreten Annahmen und PDF-Links](profile.md). Dort steht zum Beispiel, ob sich ein Prozentsatz auf das letzte Nettogehalt, das Einkommen im gesamten Erwerbsleben oder das gesetzliche Rentenniveau bezieht. Die drei Größen müssen wir getrennt auswerten.

[Alle Einträge](regeln.csv) · [Parameter](parameter.csv) · [7 Programme × 35 Felder](matrix.csv) · [Alle Textteile](passagen.csv) · [Stichprobe](stichprobe.csv) · [Was die Simulation leisten muss](../README.md)

## Was wir pro Haushalt und Person auseinanderhalten müssen

| Frage | Was die Programme unterscheiden | Konsequenz für die Simulation |
|---|---|---|
| Wer verlässt das Land? | Die AfD fasst unter „Remigration“ mehrere Instrumente zusammen. Sie nennt unter anderem den Vollzug bei vollziehbarer Ausreisepflicht, freiwillige Rückkehr, die Einleitung von Widerrufsverfahren, Verhandlungen über Rücknahme, Vorrang für bestimmte Gruppen und erleichterte Ausweisung. [PDF S. 102](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=102) und [S. 108–109](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=108) | `afd-71.1` bis `afd-71.6` als unterschiedliche Schritte führen. Die Aussagen zur rechtlichen Umsetzbarkeit sind Parteipositionen. Rechtslage, Einzelfall, andere Aufenthaltstitel, Rechtsbehelf, Rücknahme und Vollzugskapazität gesondert beurteilen. Nur beobachtete oder als Szenario ausgewiesene Ausreisen ändern den Wohnbestand. |
| Was passiert vor der Ausreise? | [BSW und SPD](profile.md#mi) nennen unterschiedliche Verfahrensfristen. Die Union unterscheidet bei Leistungen für Geflüchtete aus der Ukraine nach Neuankunft, die AfD trennt den Leistungswechsel vom Arbeitszugang. Die FDP schlägt einen eigenen Sozialstatus vor. Die Grünen benennen Bedingungen für die Ausreise, die Linke lehnt Abschiebungen ab. | Für dieselbe Ausgangskohorte pro Monat Aufenthalt, Arbeitserlaubnis, tatsächlich geleistete Arbeit, Leistungsart und Wohnort führen. Verfahrensbeginn und Entscheidung definieren. Bestandsfälle und Neuzugänge trennen. Folgen für Ausgereiste separat zeigen, damit ein Wechsel der Grundgesamtheit nicht als Einkommensgewinn erscheint. |
| Wie hoch ist die Rente? | [SPD und Grüne](profile.md#re) nennen mindestens 48 % beim gesetzlichen Rentenniveau, die Linke 53 %. BSW nennt mindestens 75 % im Durchschnitt bezogen auf im Arbeitsleben erzieltes Netto. Die AfD nennt gut 70 % des letzten Netto als Vergleich beim Ziel, das westeuropäische Niveau zu erreichen. | Für jeden Nenner eine eigene Kennzahl. Eintrittsalter, Beitragsjahre, Wartezeiten, individuelles Einkommen und Finanzierung der Kassen separat bestimmen. Die genannten Systemziele erzeugen keine unmittelbare Auszahlung je Person. |
| Wer profitiert bei hohen Einkommen und Vermögen? | [AfD, BSW, Union, FDP, Grüne, Linke und SPD](profile.md#ve) unterscheiden sich schon bei Abschaffung, Ablehnung, nationaler Option oder tatsächlicher Erhebung. Die SPD nennt hier keine Schwelle. BSW nennt drei Schwellen. Die Linke unterscheidet Privat- und Betriebsvermögen, laufende Steuer, einmalige Abgabe und Erbschaft. | Erwerbseinkommen, Kapitalerträge, Nettovermögen, vererbte Beträge und Unternehmensanteile einzeln erfassen. Ranggruppen vor dem Eingriff festlegen. Pro Gruppe absolute und relative Belastung sowie Anteil an der Gesamtentlastung zeigen. Spitzenvermögen, Bewertung, Stundung und Verhaltensänderungen als eigene Unsicherheiten behandeln. |
| Was ändert sich für ein Kind im Verein? | [BSW, Linke, Grüne, Union, FDP, SPD und AfD](profile.md#sp) betreffen unter anderem Beiträge, Leistungsabruf, Pauschalen, Sportstätten und Unterricht. | Kosten der Familie, Einnahmen des Vereins, ehrenamtliche Vergütung, freie Plätze, tatsächliche Teilnahme und Zugang zum Unterricht sind verschiedene Ergebnisse. Aus einer Sportstättensanierung folgt kein bestimmter Rabatt auf den Jahresbeitrag. |

## Welche Annahmen das Ergebnis drehen können

Die Zahlen hier sind **synthetische Gegenproben** aus [fallproben.py](fallproben.py). Die Eingaben sind frei gewählt. Sie prüfen die Übersetzung der Regeln. Sie erlauben keine Aussage über Parteiwirkungen in Deutschland.

| Test | Aus dem Programm | Ergänzung für den Test und Ergebnis |
|---|---|---|
| Geburt bei der AfD | 20.000 € Rückzahlung oder künftige Gutschrift, Rentenanspruch bleibt bestehen. [S. 21](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=21) und [S. 148](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=148) | Ein Beitragskonto, eine Geburt. 19.999 € bisherige Beiträge führen im Test zur Gutschrift, 20.000 € zur Rückzahlung. Die zweite Fundstelle erzeugt keine zweite Zahlung. Gemeinsame Konten, frühere Geburten und ein unverbrauchter Rest bleiben offen. |
| BSW-Rente | [Untergrenzen und Erhöhung](profile.md#re) | Annahme gleicher Monatsbasis. Bei 900 € Ausgangsrente und 40 Jahren ergeben zuerst 120 € mehr und dann die Untergrenze 1.500 €. In umgekehrter Reihenfolge ergeben sich 1.620 €. Die Reihenfolge ist zu klären. |
| BSW-Vermögensteuer | [1 %, 2 % und 3 % ab 25 Mio., 100 Mio. und 1 Mrd. €](profile.md#ve) | Ein steuerlich bewertetes Vermögen von 120 Mio. € ohne weitere Abzüge. Bei 2 % auf den gesamten Wert entstehen 2,4 Mio. €. Bei stufenweiser Belastung nur der jeweiligen Teilbeträge entstehen 750.000 € plus 400.000 €. Beide Tarifvarianten bleiben offen. |
| Selbst genutztes Wohneigentum | [Freibeträge von Union und FDP](profile.md#wo) | Ersterwerb für 800.000 €, zwei Erwachsene und ein Kind. Bei Teilnahme des Landes bleiben nach Union 150.000 € Bemessungsgrundlage, ohne Teilnahme 800.000 €. Bei der FDP bleiben bei einem Freibetrag je Objekt 200.000 €. Das sind steuerliche Bemessungsgrundlagen vor Anwendung eines Steuersatzes. |
| Investitionsförderung | [Grüne und SPD](profile.md#un) | 20.000 € Maschinen und 80.000 € Gebäude. Bei vollständiger Begünstigung der Maschinen ergeben beide Ansätze hier 2.000 €. Die Übereinstimmung gilt nur für diesen Warenkorb. Laufzeit, andere Güter und Verlustfälle brauchen weitere Fälle. |
| Sportverein | [BSW und Linke](profile.md#sp) | Angenommene Erstattung höchstens bis zum Beitrag. Bei 180 € Jahresbeitrag verbleiben im BSW-Test 30 € im ersten und 180 € im zweiten Jahr. Bei gebührenfreiem Zugang der Linken verbleiben jeweils 0 €. Finanzierung der entfallenden Gebühren und Teilnahme bleiben offen. |
| Sprachförderung des BSW | [Deutschtest ab drei Jahren](profile.md#bi), [Pflicht und Beitragsfreiheit bei festgestelltem Bedarf](profile.md#ki) | Bei gleichem Förderbedarf bedeutet ein fehlender Kitaplatz einen zusätzlichen Platzbedarf. Bei einem Kind mit vorhandenem Platz und 120 € Monatsbeitrag entstehen 120 € Entlastung und kein zusätzlicher Platzbedarf. Ohne Ergebnis des Tests bleibt die Rechnung offen. |
| Elterngeld der SPD | [Gesamtdauer und Aufteilung](profile.md#fa) | Für zwei Elternteile sind zweimal sechs reservierte und sechs frei verteilbare Monate zusammen 18. Die angegebene Gesamtdauer dient als Kontrollsumme. Umgang mit Alleinerziehenden, paralleler Nutzung und ungenutzten Monaten klären. |

## Wie weit die Auswertung trägt

Alle sieben im [Quellenregister](../../../pilot/a2/register.json) erfassten Langfassungen mit 644 PDF-Seiten wurden erneut verarbeitet. Jede der 496 thematischen [Fundstellen](../fundstellen.csv) wurde in eine oder mehrere Aussagen zerlegt. Zusätzlich stehen 268 Einträge mit eigener Textstelle im Register. Eine neue Aussage kann eine Bedingung, ein Ziel, eine weitere Fundstelle oder eine Gegenprobe sein. Die Anzahl ist kein Maß für Gewicht, Vollständigkeit oder Umsetzbarkeit eines Programms.

| Programm | Einträge mit Textanker | Davon mit Parametern | Felder mit Erstbeleg von 35 |
|---|---:|---:|---:|
| AfD | 370 | 43 | 35 |
| BSW | 168 | 30 | 35 |
| CDU/CSU | 217 | 21 | 35 |
| FDP | 180 | 21 | 35 |
| Bündnis 90/Die Grünen | 298 | 24 | 35 |
| Die Linke | 296 | 35 | 35 |
| SPD | 197 | 28 | 34 |
| **Gesamt** | **1.726** | **202** | **244 von 245** |

- **Erstlesung** kennzeichnet eine Zuordnung nach KI-gestützter Lektüre der Passage oder ihres Zusammenhangs. Darunter sind 1.349 Maßnahmen, 165 Ziele, 79 Ablehnungen, 45 Positionen zum Erhalt einer Regel, 36 Mehrfachnennungen und Überschneidungen, 20 Begründungen, 17 Prüfaufträge und 15 Beispiele. Auch ein Erstbeleg kann sich bei einer Zweitlesung ändern.
- **Suchvorschläge** waren eine Lesehilfe. Sie entstanden innerhalb der erfassten Seitenbereiche anhand von Wortstämmen, Zahlen und Worthäufigkeiten. Alle Kandidaten wurden mit dem extrahierten Text abgeglichen. Fehlerquellen bleiben etwa Spaltenwechsel, unvollständige Sätze, Überschriften, ungenaue Zusammenfassungen und unklare Rückbezüge. Neue unbestätigte Zuordnungen erhalten den Status `Suchvorschlag` und dürfen keine Parameter liefern.
- **Offen** ist die Kombination SPD und Währung/Zahlungsverkehr (GA). Ein fehlender Beleg erlaubt keine Aussage darüber, ob die Partei eine Regel beibehalten, abschaffen oder ändern will. In keiner Zelle ist bereits eine abschließend geprüfte Leerstelle festgestellt. Ein einzelner inhaltlicher Beleg genügt für die Zuordnung eines Feldes, auch wenn zu anderen Instrumenten desselben Feldes Angaben fehlen.
- **Passagen** und **Einträge** zählen Verschiedenes. 1.505 Textteile tragen Erstanker, weitere 23 wurden gezielt ohne Feldsignal geprüft. 189 Textteile auf Seiten mit Kennung X sind Rahmenmaterial. Für 12.165 Textteile steht die Einzelentscheidung noch aus, einschließlich der 282 Teile der Kurz- und Schlussübersichten. Auch auf Seiten ohne extrahierbaren Text bleibt die PDF-Sichtprüfung wichtig. Die [Stichprobe](stichprobe.csv) ist absichtlich ausgewählt und taugt nicht zur Schätzung einer Trefferquote.
- **Korrekturen am ersten Verzeichnis.** Die Union nennt auf S. 65 ein verpflichtendes Vorschulprogramm für Kinder mit Förderbedarf. Eine allgemeine Testpflicht lässt sich daraus nicht ableiten. Auf S. 64 benennt sie Gutachten für Minderjährige. Die vollständige Abschaffung des Selbstbestimmungsgesetzes ist dort nicht belegt. Bei der FDP stehen auf S. 15 Sonderabschreibungen zur Prüfung. Unter anderem entfällt der nicht belegte Hochwasserschutz bei der AfD auf S. 79–81. Die FDP behandelt Betriebskindergärten auf S. 31. Beim BSW gehören die kostenlosen Sportangebote auf S. 33 zur Betreuung während der Schulzeit. Die Linke fasst auf S. 34 energetische Sanierung und Heizungstausch im selben Budget zusammen. Bei den Grünen gibt es neben einer möglichen nationalen Vermögensteuer die ausdrückliche Unterstützung einer globalen Milliardärssteuer auf S. 73.

## Wie die Dateien zusammenhängen

1. [regeln.csv](regeln.csv) enthält die eigene Lesart und die Art der Aussage. Die ID ist ein stabiler Schlüssel. Die führende Zahl nach dem Programmkürzel ist eine laufende Gruppennummer, die PDF-Seite steht in der Spalte PDF. Zusätze tragen ein `z` vor der Kennung des Textteils. Feld bezeichnet das Modellthema, Fundstelle den älteren Lesebereich. Beide können voneinander abweichen. Ein Bezug verweist auf eine andere Nennung im selben Programm. Auch verkürzte oder abweichende Wiederholungen vor Übernahme vergleichen.
2. [passagen.csv](passagen.csv) enthält den Rückweg. `afd-102-007` bezeichnet Teil 7 der PDF-Seite 102. Die Textkennung sind die ersten 20 Hex-Zeichen des SHA-256 des normalisierten Textteils in UTF-8. Die [Fortsetzungen](fortsetzungen.csv) verbinden auseinandergerissene Belege. Ein Anker ist ein Einstieg in den Kontext. Bei abgerissenen Sätzen, Spaltenwechseln und uneinheitlicher Seitennummerierung die PDF und die Nachbarseiten prüfen.
3. [parameter.csv](parameter.csv) enthält für 202 ausgewählte Einträge aus allen 35 Feldern eine zweite, strukturierte Ebene. Der Schlüssel ist ID. Nur Programm und Paket zusammen bilden eine Gruppe. Der Operator beschreibt den Eingriff oder die Funktion der Zahl. Ein `?` bedeutet, dass die Angabe in dieser Lesung ungeklärt ist. Sie kann fehlen, außerhalb des Ausschnitts stehen oder für einen Einzelfall entfallen. Kein allgemeiner Stichtag, keine pauschale Finanzierung und keine Umdeutung in null. Der Wert null ist nur bei ausdrücklich kostenfreiem Zugang als Nutzungspreis eingetragen. Jede Zeile benennt eine offene Annahme. Der Umsetzungsbeginn ist auch bei festgelegter Bezugsdauer separat zu klären.
4. Bei den übrigen Einträgen sind die Einzelparameter noch auszuarbeiten. [feldfragen.csv](feldfragen.csv) enthält für alle 35 Felder eine vorgeschlagene Modelleinheit und eine offene Frage. Diese Vorschläge stammen aus dem Modellierungsauftrag. [anforderungen.csv](../anforderungen.csv) verknüpft sie mit Datenbedarf, Messung und Gegenprobe.
5. [matrix.csv](matrix.csv) zählt eine Position nur bei einer Erstlesung mit inhaltlicher Aussage. Mehrfachnennungen, Beispiele, Begründungen und bloße Suchvorschläge begründen keinen eigenen Erstbeleg. Keine der Tabellen ist als direkt ausführbares Reformpaket freigegeben.

## Reproduzieren und unabhängig prüfen

Vom Projektstamm mit Python ab 3.9 und für die lokale PDF-Prüfung mit Poppler wie im [Leseverzeichnis](../README.md).

```sh
python3 forschung/programmauftrag/r0/pruefen.py
python3 -m unittest discover -s forschung -p test_programmregeln.py
python3 forschung/programmauftrag/pruefen.py --archiv output/forschung/btw2025/programme --lokal
python3 forschung/programmauftrag/r0/pruefen.py --archiv output/forschung/btw2025/programme --lokal
```

Der letzte Aufruf prüft die sieben PDF-Prüfsummen, Seiten, Textkennungen und Verknüpfungen. Er erzeugt unter `output/forschung/programmauftrag-2025/r0/` die durchsuchbare `index.html` mit Textumfeld und den neutralen `lesebogen.csv`. Die HTML-Datei zeigt die Erstlesung. Für getrennte Codierungen nur die Originale und je eine leere Kopie des Lesebogens verwenden. Den Bogen beim Import als Text lesen. Mehrere Maßnahmen je Textteil auf eigenen Zeilen mit eigener Kennung erfassen. Keine Originaltexte in Git übernehmen.

Nach fachlichen Änderungen mit `--archiv … --inventar-schreiben` die abgeleiteten Dateien `matrix.csv`, `passagen.csv` und `profile.md` neu erzeugen und die Differenzen prüfen. Die zugrunde liegenden Lesarten, Anker und Parameter sind redaktionelle Daten. Der Prüfer reproduziert ihre Verknüpfungen und die Herkunft der Textteile. Er entscheidet nicht über Textbedeutung oder politische Wirkung.

**Offene Abnahme in #79.** Als Nächstes die restlichen Passagen einschließlich der Kurzfassungen und der Stellen ohne Suchtreffer am Original prüfen. Abweichende Definitionen, Richtungen und Beträge gesondert entscheiden. Zwei voneinander unabhängige Codierungen vor dem Vergleich einfrieren. Erst danach pro Programm und Feld übereinstimmende, nur einseitig erkannte und unterschiedlich abgegrenzte Maßnahmen getrennt zählen. Konflikt, Quellenstelle, Entscheidung, Begründung und verantwortliche Person dokumentieren. Früheste belegte Verfügbarkeit der konkreten PDF und politischer Umsetzungsstichtag sind getrennt nachzuweisen. Die früheren Blindtests #2 und #10 bleiben unberührt.
