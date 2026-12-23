# R0 · Vom Wahlprogramm zur Einzelregel

**Bundestagswahl 2025 · Arbeitsstand vom 22. Dezember 2026 · [Aufgabe #79](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/79) bleibt offen.**

[18 P1-Fragen und 108 Auslegungsfälle](p1/README.md) · [Referenzszenario und Gegenfinanzierung](p1/Rahmen.md) · [Alle 262 P1-Positionen](p1/positionen.csv)

**Aktuelle Arbeitsfassung** · [Konsolidierung beider Lesungen](konsens/README.md) · [10.309 Positionen](konsens/register.csv) · [Auslegungsfragen und Gegenproben](konsens/fragen.csv) · [Zuordnung der bisherigen Kennungen](konsens/herkunft.csv)

**Für alle 13.882 Textteile gibt es eine Erstentscheidung.** Die [9.485 Profile in 35 Themen](profile.md) unterscheiden konkrete Maßnahmen, Ziele, Erhalt, Ablehnungen und Prüfaufträge. Die [Herleitung](#wo-das-modell-entscheidungen-braucht) zeigt, welche Angaben wir einzeln ausgearbeitet haben und wo das Modell zunächst einen regelbasierten Vorschlag macht. Die [blinde KI-Zweitcodierung und der Abgleich](zweit/README.md) liegen separat vor. Die folgenden Register und Zahlen beschreiben den eingefrorenen Erststand. Die fachliche Abnahme und die Freigabe zur Berechnung stehen aus.

[Alle Einträge](regeln.csv) · [Parameter](parameter.csv) · [7 Programme × 35 Felder](matrix.csv) · [Alle Textteile](passagen.csv) · [Stichprobe](stichprobe.csv) · [Was die Simulation leisten muss](../README.md)

## Was wir pro Haushalt und Person auseinanderhalten müssen

| Frage | Was die Programme unterscheiden | Konsequenz für die Simulation |
|---|---|---|
| Wer verlässt das Land? | Die AfD fasst unter „Remigration“ mehrere Instrumente zusammen. Sie nennt unter anderem den Vollzug bei vollziehbarer Ausreisepflicht, freiwillige Rückkehr, die Einleitung von Widerrufsverfahren, Verhandlungen über Rücknahme, Vorrang für bestimmte Gruppen und erleichterte Ausweisung. [PDF S. 102](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=102) und [S. 108–109](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=108) | `afd-71.1` bis `afd-71.6` als unterschiedliche Schritte führen. Die Aussagen zur rechtlichen Umsetzbarkeit sind Parteipositionen. Rechtslage, Einzelfall, andere Aufenthaltstitel, Rechtsbehelf, Rücknahme und Vollzugskapazität gesondert beurteilen. Nur beobachtete oder als Szenario ausgewiesene Ausreisen ändern den Wohnbestand. |
| Was passiert vor der Ausreise? | [BSW und SPD](profile/MI.md) nennen unterschiedliche Verfahrensfristen. Die Union unterscheidet bei Leistungen für Geflüchtete aus der Ukraine nach Neuankunft, die AfD trennt den Leistungswechsel vom Arbeitszugang. Die FDP schlägt einen eigenen Sozialstatus vor. Die Grünen benennen Bedingungen für die Ausreise, die Linke lehnt Abschiebungen ab. | Für dieselbe Ausgangskohorte pro Monat Aufenthalt, Arbeitserlaubnis, tatsächlich geleistete Arbeit, Leistungsart und Wohnort führen. Verfahrensbeginn und Entscheidung definieren. Bestandsfälle und Neuzugänge trennen. Folgen für Ausgereiste separat zeigen, damit ein Wechsel der Grundgesamtheit nicht als Einkommensgewinn erscheint. |
| Wie hoch ist die Rente? | [SPD und Grüne](profile/RE.md) nennen mindestens 48 % beim gesetzlichen Rentenniveau, die Linke 53 %. BSW nennt mindestens 75 % im Durchschnitt bezogen auf im Arbeitsleben erzieltes Netto. Die AfD nennt gut 70 % des letzten Netto als Vergleich beim Ziel, das westeuropäische Niveau zu erreichen. | Für jeden Nenner eine eigene Kennzahl. Eintrittsalter, Beitragsjahre, Wartezeiten, individuelles Einkommen und Finanzierung der Kassen separat bestimmen. Die genannten Systemziele erzeugen keine unmittelbare Auszahlung je Person. |
| Wer profitiert bei hohen Einkommen und Vermögen? | [AfD, BSW, Union, FDP, Grüne, Linke und SPD](profile/VE.md) unterscheiden sich schon bei Abschaffung, Ablehnung, nationaler Option oder tatsächlicher Erhebung. Die SPD nennt hier keine Schwelle. BSW nennt drei Schwellen. Die Linke unterscheidet Privat- und Betriebsvermögen, laufende Steuer, einmalige Abgabe und Erbschaft. | Erwerbseinkommen, Kapitalerträge, Nettovermögen, vererbte Beträge und Unternehmensanteile einzeln erfassen. Ranggruppen vor dem Eingriff festlegen. Pro Gruppe absolute und relative Belastung sowie Anteil an der Gesamtentlastung zeigen. Spitzenvermögen, Bewertung, Stundung und Verhaltensänderungen als eigene Unsicherheiten behandeln. |
| Was ändert sich für ein Kind im Verein? | [BSW, Linke, Grüne, Union, FDP, SPD und AfD](profile/SP.md) betreffen unter anderem Beiträge, Leistungsabruf, Pauschalen, Sportstätten und Unterricht. | Kosten der Familie, Einnahmen des Vereins, ehrenamtliche Vergütung, freie Plätze, tatsächliche Teilnahme und Zugang zum Unterricht sind verschiedene Ergebnisse. Aus einer Sportstättensanierung folgt kein bestimmter Rabatt auf den Jahresbeitrag. |

## Welche Annahmen das Ergebnis drehen können

Die Zahlen hier sind **synthetische Gegenproben** aus [fallproben.py](fallproben.py). Die Eingaben sind frei gewählt. Sie prüfen die Übersetzung der Regeln. Sie erlauben keine Aussage über Parteiwirkungen in Deutschland.

| Test | Aus dem Programm | Ergänzung für den Test und Ergebnis |
|---|---|---|
| Geburt bei der AfD | 20.000 € Rückzahlung oder künftige Gutschrift, Rentenanspruch bleibt bestehen. [S. 21](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=21) und [S. 148](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=148) | Ein Beitragskonto, eine Geburt. 19.999 € bisherige Beiträge führen im Test zur Gutschrift, 20.000 € zur Rückzahlung. Die zweite Fundstelle erzeugt keine zweite Zahlung. Gemeinsame Konten, frühere Geburten und ein unverbrauchter Rest bleiben offen. |
| BSW-Rente | [Untergrenzen und Erhöhung](profile/RE.md) | Annahme gleicher Monatsbasis. Bei 900 € Ausgangsrente und 40 Jahren ergeben zuerst 120 € mehr und dann die Untergrenze 1.500 €. In umgekehrter Reihenfolge ergeben sich 1.620 €. Die Reihenfolge ist zu klären. |
| BSW-Vermögensteuer | [1 %, 2 % und 3 % ab 25 Mio., 100 Mio. und 1 Mrd. €](profile/VE.md) | Ein steuerlich bewertetes Vermögen von 120 Mio. € ohne weitere Abzüge. Bei 2 % auf den gesamten Wert entstehen 2,4 Mio. €. Bei stufenweiser Belastung nur der jeweiligen Teilbeträge entstehen 750.000 € plus 400.000 €. Beide Tarifvarianten bleiben offen. |
| Selbst genutztes Wohneigentum | [Freibeträge von Union und FDP](profile/WO.md) | Ersterwerb für 800.000 €, zwei Erwachsene und ein Kind. Bei Teilnahme des Landes bleiben nach Union 150.000 € Bemessungsgrundlage, ohne Teilnahme 800.000 €. Bei der FDP bleiben bei einem Freibetrag je Objekt 200.000 €. Das sind steuerliche Bemessungsgrundlagen vor Anwendung eines Steuersatzes. |
| Investitionsförderung | [Grüne und SPD](profile/UN.md) | 20.000 € Maschinen und 80.000 € Gebäude. Bei vollständiger Begünstigung der Maschinen ergeben beide Ansätze hier 2.000 €. Die Übereinstimmung gilt nur für diesen Warenkorb. Laufzeit, andere Güter und Verlustfälle brauchen weitere Fälle. |
| Sportverein | [BSW und Linke](profile/SP.md) | Angenommene Erstattung höchstens bis zum Beitrag. Bei 180 € Jahresbeitrag verbleiben im BSW-Test 30 € im ersten und 180 € im zweiten Jahr. Bei gebührenfreiem Zugang der Linken verbleiben jeweils 0 €. Finanzierung der entfallenden Gebühren und Teilnahme bleiben offen. |
| Sprachförderung des BSW | [Deutschtest ab drei Jahren](profile/BI.md), [Pflicht und Beitragsfreiheit bei festgestelltem Bedarf](profile/KI.md) | Bei gleichem Förderbedarf bedeutet ein fehlender Kitaplatz einen zusätzlichen Platzbedarf. Bei einem Kind mit vorhandenem Platz und 120 € Monatsbeitrag entstehen 120 € Entlastung und kein zusätzlicher Platzbedarf. Ohne Ergebnis des Tests bleibt die Rechnung offen. |
| Elterngeld der SPD | [Gesamtdauer und Aufteilung](profile/FA.md) | Für zwei Elternteile sind zweimal sechs reservierte und sechs frei verteilbare Monate zusammen 18. Die angegebene Gesamtdauer dient als Kontrollsumme. Umgang mit Alleinerziehenden, paralleler Nutzung und ungenutzten Monaten klären. |

## Wie weit die Auswertung trägt

Die sieben Langfassungen im [Quellenregister](../../../pilot/a2/register.json) umfassen 644 PDF-Seiten. Von den zuvor offenen **12.165 Textteilen** führen jetzt **7.277** zu Einträgen und **4.888** zu einer begründeten Kontextentscheidung. Die Auswertung schließt alle 282 Textteile der Kurz- und Schlussübersichten ein. Auch die frühere [Stichprobe](stichprobe.csv) wurde wieder einbezogen. Ihre damalige Bewertung bleibt zum Vergleich erhalten.

Im [Gesamtinventar](passagen.csv) sind damit 8.800 Textteile mit Einträgen verknüpft, 4.893 als Kontext und 189 als Rahmenmaterial ausgewiesen. Unter den 3.440 Textteilen ohne thematischen Worttreffer auf Inhaltsseiten tragen 1.813 einen Anker. Der Rest enthält zum Beispiel Begründungen, Gliederung und sprachliche Fortsetzungen. Ein Treffer kann auf denselben Satz wie ein anderer verweisen. Die Stichprobe erlaubt keine Schätzung einer Trefferquote.

| Programm | Zuvor offene Textteile | Jetzt insgesamt mit Anker | Kontext ohne eigenen Anker | Registereinträge | Eigene Profile | Felder mit Erstbeleg von 35 |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 1.418 | 1.027 | 711 | 1.188 | 1.111 | 35 |
| BSW | 1.065 | 656 | 561 | 762 | 724 | 35 |
| CDU/CSU | 2.152 | 1.397 | 966 | 1.661 | 1.466 | 35 |
| FDP | 1.155 | 928 | 385 | 1.042 | 993 | 35 |
| Bündnis 90/Die Grünen | 2.642 | 2.081 | 836 | 2.452 | 2.378 | 35 |
| Die Linke | 1.973 | 1.520 | 686 | 1.719 | 1.597 | 35 |
| SPD | 1.760 | 1.191 | 748 | 1.290 | 1.216 | 34 |
| **Gesamt** | **12.165** | **8.800** | **4.893** | **10.114** | **9.485** | **244 von 245** |

Die Spalten zu Ankern und Kontext zählen alle Textteile außerhalb des Rahmenmaterials. Die 496 älteren [Fundstellen](../fundstellen.csv) bleiben ein thematisches Leseverzeichnis. Gegenüber dem ersten Register mit 1.726 Einträgen sind 8.388 hinzugekommen. Ein Satz kann mehrere Regeln enthalten und eine Regel über mehrere Seiten reichen. Die Zahl der Einträge sagt wenig über die Größe der Wirkung aus.

- **9.485 Positionen** umfassen 7.134 Maßnahmen, 1.517 Ziele, 404 Ablehnungen, 300 Festlegungen zum Erhalt und 130 Prüfaufträge. Ein Ziel braucht ein Instrument. Für Ablehnung und Erhalt muss zuerst geklärt werden, was ohne Eingriff passieren würde. Bei einem Prüfauftrag die Referenz beibehalten, bis eine Umsetzungsvariante ausdrücklich gewählt ist.
- **594 Mehrfachnennungen und Überschneidungen** verweisen auf eine Position im selben Programm. Die engere oder weitere Formulierung jeweils am Original vergleichen. Die übrigen 20 Begründungen und 15 Beispiele im Regelregister haben keinen eigenen Rechenwert. Zusätzlich gibt es Begründungen und Beispiele unter den Kontextentscheidungen.
- **Offen bleibt die Kombination SPD und Währung/Zahlungsverkehr (GA).** Auch nach diesem Durchgang ist keine Leerstelle unabhängig bestätigt. Ein Erstbeleg in einem Feld erlaubt keinen Rückschluss auf die Position zu anderen Instrumenten dieses Feldes.

## Wo das Modell Entscheidungen braucht

Die [Themenübersicht](profile.md) führt zu 35 Tabellen mit PDF-Seiten, Lesarten und Modellfragen. Alle 9.485 Positionen haben in [parameter.csv](parameter.csv) eine eigene Zeile. Die Spalte **Herleitung** unterscheidet drei Bearbeitungsstände.

| Herleitung | Profile | Wie die Angaben entstanden sind |
|---|---:|---|
| Einzellesung | 202 | Die erste Vertiefung hat die Felder einzeln ausgearbeitet. Auch diese Profile sind fachlich offen. |
| Einzelwert mit Modellvorschlag | 304 | Ergänzende Einzelangaben wie Beträge, Bedingungen und Grenzen wurden mit regelbasierten Vorschlägen zur Modellierung kombiniert. |
| Modellvorschlag | 8.979 | Themenfeld, Instrument, Aussageart und Wortlaut bestimmen die vorgeschlagenen Gruppen, Bezugsgrößen und Fragen. Einzelne Zuordnungen wurden nach dem Abgleich gezielt präzisiert. |

Die KI-gestützte Erstlesung trennt die **Lesart** der Programmstelle von der **Modellierung**. Ein Vorschlag kann zu weit gefasst sein oder an einer Verneinung, einem Spaltenwechsel oder einem Rückbezug scheitern. Gleiche Modellprobleme verwenden wiederkehrende Fragen. So ist bei Zuschüssen regelmäßig auch die Inanspruchnahme offen. Die Vorschläge wurden nicht zeilenweise unabhängig bestätigt. Wer die Folge einer Regel berechnet, muss Zielgruppe, Rechnungseinheit, Voraussetzungen, Ausnahmen und Zuständigkeit am Original und an der gewählten Referenz prüfen.

**400 Profile haben einen Zahlenwert**, darunter 312 Maßnahmen. Auch Bandbreiten, Bezugsbeträge, Nullpreise, Fristen, Obergrenzen und politische Ziele sind darin enthalten. Für die übrigen 9.085 Positionen steht im Wertfeld ein `?`. Ein Verbot kann über eine Zugangsbedingung modellierbar sein. Ein genannter Eurobetrag kann für eine Rechnung noch unbrauchbar sein. In 9.121 Profilen ist die Zeit, in 9.396 die Zuständigkeit und in 9.424 die Finanzierung ungeklärt. Diese Zahlen beschreiben den Erfassungsstand. Insbesondere bei Zielen und Ablehnungen können einzelne Angaben entfallen. Sie messen keine Versäumnisse einer Partei.

Ein `?` bedeutet **ungeklärt**. Die Angabe kann fehlen, außerhalb des Ausschnitts stehen oder für die Regel entfallen. Erst die fachliche Prüfung trennt diese Fälle. Die Zahl null wird nur bei einer entsprechenden Aussage angesetzt, etwa bei einer Gebührenbefreiung oder einem Steuersatz von null. Auch dann können Trägerkosten bleiben. Bezugsdauer, Stichtag, tatsächliche Einführung und Finanzierung sind separat zu prüfen.

### Fälle, in denen eine einzelne Zahl oder ein einzelner Satz täuscht

| Programm und Textstelle | Getrennt behandeln | Offene Entscheidung |
|---|---|---|
| [Union, S. 9 und 65](profile/BI.md) sowie [S. 9 und 64](profile/VI.md) | Die Übersicht fordert verpflichtende Sprachtests und die Abschaffung des Selbstbestimmungsgesetzes. Die Langpassagen nennen ein Pflichtprogramm bei sprachlichem Förderbedarf und unabhängige psychologische Gutachten für Minderjährige. | Test vor Förderentscheidung abbilden. Bei Gesetzeswechsel Anschlussrecht und Anwendungsbereich der Gutachten klären. |
| [Grüne, S. 119](profile/JU.md) und [weitere Stelle derselben Seite](profile/VI.md) | Ein Prüfauftrag zur Zustimmungslösung und eine ausdrückliche Reformabsicht stehen nebeneinander. | Varianten mit Prüfung und mit tatsächlicher Änderung getrennt führen. Vor der Auslegung keinen doppelten Eingriff ansetzen. |
| [FDP, S. 16](profile/ST.md) und [Übertrag](profile/FI.md) | Einmalige Erhöhung, Dynamisierung und Übertrag ungenutzter Sparerfreibeträge. | Höhe, Index, Verfall und Verbrauchsreihenfolge bestimmen. Die Übertragung erfordert ein Konto über mehrere Jahre. |
| [Linke, S. 15](profile/RE.md) | Die rund 1.400 € beschreiben die damalige Armutsrisikogrenze. Zur Lücke kommen Kranken- und Pflegeversicherung und gegebenenfalls ein Mietzuschuss hinzu. | Einkommen, aktuelle Grenze, Haushaltseinheit sowie regionale Wohnkosten klären. Den Bezugsbetrag nicht pauschal auszahlen. |
| [AfD, S. 96](profile/AU.md) | Rücknahmebereitschaft und Kooperation bei der Identitätsfeststellung sind zwei Bedingungen der Entwicklungshilfe. | Erfüllung beider Bedingungen, tatsächlichen Mittelabfluss und tatsächliche Ausreisen separat erfassen. |
| [BSW, S. 3 und 41](profile/JU.md) | Verfahrensende, Rückzahlung von Bußgeldern und Ausnahmen bei Strafverfahren unterscheiden. | Welche Fälle sind erfasst? Eine Zahlung je Bescheid prüfen, auch wenn sie in der Übersicht erneut vorkommt. |
| [SPD, S. 28](profile/GE.md) und [Getränkeabgabe](profile/AG.md) | Getrennte Reduktionsziele für Zucker, Salz und Fett sowie eine Abgabe auf zuckerhaltige Getränke. | Produktgruppen, Einheit und Höhe je Ziel sowie Staffelung der Abgabe klären. Rezepturänderung, Preisweitergabe und Kaufverhalten sind eigene Annahmen. |

Auch aufeinanderfolgende Schritte können verschiedene Parameter haben. Bei den Grünen sind die Förderdauer und die Förderhöhe für [effiziente Wärmenetze](profile/EN.md) getrennt erfasst. Beim [digitalen Euro](profile/GA.md) nennt die Union fünf gemeinsame Bedingungen. Die Kostenfreiheit ist Voraussetzung für die Offenheit gegenüber einer Einführung. Sie löst keine Einführung aus.

Die ergänzenden [Grenzfälle](../../test_programmregeln.py) prüfen auch den Unterschied zwischen Zeitvorgabe und Geldbetrag. Die Sportmilliarde der Union bezieht sich auf die kommende Wahlperiode, die 30 Minuten Sport auf einen Tag. Die Grünen nennen 30 Versicherungsjahre für die Garantierente, ohne damit die Rentenhöhe festzulegen. Beim Unterhaltsvorschuss unterscheidet sich die Hälfte des Kindergelds von einer unbezifferten Teilanrechnung. Für die SPD stehen 55 € je Tonne CO₂ im Jahr 2025 und höchstens 65 € im Jahr 2026 in getrennten Profilen. Bei der Linken reicht für das vorgeschlagene Flugverbot eine Strecke unter 500 km **oder** eine Bahnreise unter fünf Stunden.

## Wie die Dateien zusammenhängen

1. [regeln.csv](regeln.csv) enthält die Lesart, Art, Seite und den stabilen Schlüssel ID. Die führende Zahl nach dem Programmkürzel ist eine laufende Gruppennummer. Zusätze tragen ein `z` vor der Kennung des Textteils. Feld bezeichnet das Modellthema, Fundstelle den älteren Lesebereich. Beide können voneinander abweichen. Bezug nennt die Position, an der das Profil für eine Mehrfachnennung geführt wird.
2. [passagen.csv](passagen.csv) enthält den Rückweg. `afd-102-007` bezeichnet Teil 7 der PDF-Seite 102. Die Textkennung besteht aus den ersten 20 Hex-Zeichen des SHA-256 des normalisierten Textteils in UTF-8. Die [Fortsetzungen](fortsetzungen.csv) verbinden fortlaufende Belege. [Zusatzanker](zusatzanker.csv) halten getrennte Fragmente fest, ohne dazwischenliegenden Text einer anderen Spalte zu übernehmen. [Kontext](kontext.csv) dokumentiert die übrigen Entscheidungen auf Inhalts- und Übersichtsseiten.
3. [parameter.csv](parameter.csv) verwendet denselben Schlüssel ID. Der Operator beschreibt den Eingriff oder die Funktion einer Zahl. Eine Paketkennung gruppiert innerhalb eines Programms zusammen zu prüfende Positionen. Ohne eigene Bezeichnung dient der Textteil als vorläufige Gruppe. Gleiches Paket bedeutet weder Addition noch Wahlrecht. Bedingungen, Alternativen und Reihenfolge einzeln prüfen.
4. [feldfragen.csv](feldfragen.csv) ergänzt eine Modelleinheit und eine offene Frage je Feld. [anforderungen.csv](../anforderungen.csv) verknüpft sie mit Datenbedarf, Messung und Gegenprobe.
5. [matrix.csv](matrix.csv) zählt eine Position nur bei einer Erstlesung mit inhaltlicher Aussage. Mehrfachnennungen, Beispiele, Begründungen und Suchvorschläge begründen keinen eigenen Erstbeleg. Keine Tabelle ist als ausführbares Reformpaket freigegeben.

## Reproduzieren und unabhängig prüfen

Vom Projektstamm mit Python ab 3.9 und für die lokale PDF-Prüfung mit Poppler wie im [Leseverzeichnis](../README.md).

```sh
python3 forschung/programmauftrag/r0/pruefen.py
python3 -m unittest discover -s forschung -p test_programmregeln.py
python3 forschung/programmauftrag/pruefen.py --archiv output/forschung/btw2025/programme --lokal
python3 forschung/programmauftrag/r0/pruefen.py --archiv output/forschung/btw2025/programme --lokal
```

Der letzte Aufruf prüft die sieben PDF-Prüfsummen, Seiten, Textkennungen und Verknüpfungen. Er erzeugt unter `output/forschung/programmauftrag-2025/r0/` die durchsuchbare `index.html` mit Textumfeld und den neutralen `lesebogen.csv`. Die HTML-Datei zeigt die Erstlesung. Für getrennte Codierungen nur die Originale und je eine leere Kopie des Lesebogens verwenden. Den Bogen beim Import als Text lesen. Mehrere Maßnahmen je Textteil auf eigenen Zeilen mit eigener Kennung erfassen. Keine Originaltexte in Git übernehmen.

Nach fachlichen Änderungen mit `--archiv … --inventar-schreiben` die abgeleiteten Dateien `matrix.csv`, `passagen.csv`, `profile.md` und die 35 Dateien unter `profile/` neu erzeugen und die Differenzen prüfen. Die zugrunde liegenden Lesarten, Anker und Parameter sind redaktionelle Daten. Der Prüfer reproduziert ihre Verknüpfungen und die Herkunft der Textteile. Er entscheidet nicht über Textbedeutung oder politische Wirkung.

**Stand in #79.** Die [Gegenprüfung](zweit/README.md) vergleicht alle Textteile, auch ohne Suchtreffer und in den Übersichten. Die [Vorschläge je Konflikt](zweit/abgleich.csv) und [Nachträge](zweit/nachtraege.csv) verändern diese Erstlesung nicht. Vor einer fachlichen Freigabe die Regeltexte, Gruppen, Beträge, Ausnahmen und Querverweise einzeln gegen das Original prüfen. Die verantwortliche Fachperson und die Begründung je Entscheidung dokumentieren. Früheste belegte Verfügbarkeit der konkreten PDF und politischer Umsetzungsstichtag sind getrennt nachzuweisen. Die früheren Blindtests #2 und #10 bleiben unberührt.
