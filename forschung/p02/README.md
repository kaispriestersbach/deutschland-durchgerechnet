# P02 · Welches Modell trägt welche Aussage?

Arbeitsstand vom 20.12.2026 für [Issue #32](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/32) · [Sieben Modellsteckbriefe mit Quellen](modelle.json) · [Rechenprobe](probe.py)

**Für den Lohnfall empfehlen wir eine eigene Bruttorechnung mit gezielten Prüfungen gegen GETTSIM. Für die Kita brauchen wir einen eigenen Vergleich von Zeitfenstern.** Die Probe zeigt, warum wir selbst für einen einzelnen Steuerparameter zwischen dem Geltungszeitraum und dem damaligen Wissensstand unterscheiden müssen.

## Was die offene Probe gezeigt hat

Wir haben [GETTSIM 1.4.0](https://pypi.org/project/gettsim/1.4.0/) auf jeweils drei künstliche Personen mit einem einzigen, gleichbleibend bezahlten Job angewandt. Für jede Person wird geprüft, ob das Monatsbrutto höchstens der Verdienstgrenze entspricht. Die Sollgrenzen stammen aus den [Geringfügigkeits-Richtlinien, S. 3](https://www.minijob-zentrale.de/SharedDocs/Downloads/DE/Rundschreiben/Geringf%C3%BCgigkeitsrichtlinien-2023.pdf?__blob=publicationFile&v=3#page=3). Eine Kontrollrechnung multipliziert den Stundenlohn mit 130, teilt durch drei und rundet auf volle Euro auf, gemäß [§ 8 Abs. 1a SGB IV](https://www.gesetze-im-internet.de/sgb_4/__8.html).

| Abgefragter Stichtag | Mindestlohn im Paket | Einen Cent darunter | Genau an der Grenze | Einen Cent darüber |
|---|---:|---:|---:|---:|
| 01.07.2024 | 12,41 €/h | 537,99 € · ja | 538,00 € · ja | 538,01 € · nein |
| 22.02.2025 | 12,82 €/h | 555,99 € · ja | 556,00 € · ja | 556,01 € · nein |

Alle sechs Zuordnungen stimmen. Mehrfachjobs, schwankende Verdienste, Ausnahmen und die Höhe tatsächlicher Beiträge bleiben ungeprüft. Die Testfälle messen keine Beschäftigungsreaktion.

**Der Einkommensteuertarif enthält eine spätere Änderung.** Bei der Abfrage zum 01.07.2024 liefert das Paket für 2024 eine Tarifgrenze von 11.784 €. Die Quellenangabe im Paket verwendet das Veröffentlichungsdatum 05.12.2024. Das [Gesetz vom 02.12.2024](https://www.recht.bund.de/bgbl/1/2024/386/VO.html) wurde an diesem Tag verkündet. Das BMF dokumentiert den [ursprünglichen Betrag von 11.604 €](https://www.bundesfinanzministerium.de/Monatsberichte/Ausgabe/2024/01/Inhalte/Kapitel-3-Analysen/3-1-wichtigste-steuerliche-aenderungen-2024.html?nn=237786) und die [rückwirkende Erhöhung um 180 €](https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/das-aendert-sich-2025.html). Für eine abschließende Jahresrechnung ist die Rückwirkung relevant. Für eine damalige Erwartung im Juli bleibt dieser Tarif gesperrt. Zum Wahlinformationsschluss im Februar 2025 war die Änderung bereits bekannt. Welche Parameter der ZEW-Lauf für Juli verwendete, ist separat zu rekonstruieren.

Die folgenden Zahlen sind ausgelesene Paketwerte. Sie dienen beim erneuten Ausführen zum Erkennen von Änderungen. Eine vollständige Steuer-, Beitrags- oder Leistungsberechnung steht aus.

| Regel oder Parameter | 01.07.2024 | 22.02.2025 |
|---|---:|---:|
| Allgemeiner Rentenbeitragssatz | 18,6 % | 18,6 % |
| Erste obere Grenze des Einkommensteuertarifs | 11.784 € | 12.096 € |
| Monatlicher Kindergeldsatz | 250 € | 255 € |
| Wohngeldformel, Koeffizient b für eine Person | 0,0004991 | 0,0004797 |

## Entscheidung für den Mindestlohn

**Rechenweg.** Für jeden anspruchsberechtigten Job den höheren Wert aus Ausgangslohn und neuer Untergrenze mit bezahlter Zeit multiplizieren. Die vollständige Einhaltung und unveränderte Zeit sind Annahmen. Erst dann über Jobs je Person summieren. Bei einer Person mit mehreren Jobs ist die Summe allein keine Grundlage für die sozialversicherungsrechtliche Einstufung. Für den Übergang zum Haushaltsbudget S2 jede anwendbare Regel gesondert prüfen, inklusive Rundung, Bezugsperiode und Stand der Veröffentlichung. Fehlende Angaben lassen das Netto offen.

**Einfache Alternative.** Bei einer Person mit einem Job von 100 Stunden und 13,50 €/h bringt der Sprung auf 15 €/h bei festen Stunden 150 € mehr im Monat. Bei 90 Stunden zu 15 €/h bleibt der Betrag gegenüber der Ausgangslage gleich. Das sind zwei bedingte Rechnungen. Für L1 nach zwölf Monaten fehlen unter anderem die zukünftigen Stunden und der Beschäftigungsstatus der Ausgangspersonen.

**Auswahl und Ausschlüsse.** GETTSIM kommt für einzeln bestätigte Budgetregeln infrage. [EUROMOD J2.0+](https://euromod-web.jrc.ec.europa.eu/news-and-events/news/new-euromod-stable-release-2026q1) ist die bevorzugte Zweitrechnung mit künstlichen Haushalten. Beim Import bereits angepasster Löhne die [Option MWA](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2026-02/Y16_CR_DE.pdf) ausgeschaltet lassen. Abweichungen zwischen Monats- und Jahreseinkommen, Haushaltszuordnung oder Leistungsbezug zuerst aufklären.

- [ZEW-EviSTA, S. 11–14](https://www.zew.de/fileadmin/FTP/gutachten/Bundestagswahlprogramme_ZEW_2025.pdf#page=12) liefert einen veröffentlichten Paketvergleich. Auf Juli-Basis setzt das ZEW für die 15-Euro-Forderung 14,59 € an, um den Anstieg um 2,18 € gegenüber 12,82 € im Jahr 2025 zu erhalten. Eine direkte Übernahme von 15 € bei einer Basis von 12,41 € würde den Vergleich verändern.
- [ifo, Bericht 145](https://www.ifo.de/DocDL/ifo_Forschungsbericht_145_Transferentzug.pdf#page=15) eignet sich als methodische Referenz für Arbeitsangebot und Inanspruchnahme. Die dortige Transferreform beantwortet die Stundenfrage im Lohnfall nicht. [ifo Working Paper 335](https://www.ifo.de/DocDL/wp-2020-335-bloemer-peichl-ifo-microsimulation-model.pdf#page=4) beschreibt gemeinsame Codewurzeln mit dem ZEW. Eine Übereinstimmung beider Modelle wäre daher nur eingeschränkt als unabhängige Bestätigung zu werten.
- QUEST, ENV-Linkages und PANTA RHEI scheiden für einzelne Jobs aus. Ihre Stärke liegt in der Untersuchung möglicher gesamtwirtschaftlicher Rückwirkungen.

## Entscheidung für Betreuung

**Rechenweg.** Für K1 die Bedarfszeiten einschließlich nötiger Wege pro Kind und Tag festhalten. Nur tatsächlich nutzbare, zugeteilte Zeiten berücksichtigen. Ausfälle abziehen und überlappende Fenster vereinigen. Die Minuten im Bedarf außerhalb dieser Fenster über die Woche summieren. Freiwillige Hilfe K2 getrennt ausweisen. Ein Zeitgewinn kann die helfende Person entlasten. Zusatzverdienst, Stress und Kindesentwicklung brauchen eigene Nachweise.

**Einfache Alternative.** Fünf Tageszeilen auf Papier genügen als Gegenprobe für den [Beispielfall](../../konzept/Konzept.md). Bei Bedarf von 8 bis 15 Uhr und einem Angebot von 7 bis 14 Uhr fehlt täglich die letzte Stunde, insgesamt 300 Minuten. Ein Angebot von 8 bis 15 Uhr lässt bei einem kompletten Schließtag 420 Minuten offen. Ohne Uhrzeiten sind solche Varianten Szenarien. Gleiche Wochensummen können verschiedene Lücken verdecken.

**Ausschlüsse.** Für keines der sieben geprüften Modelle ist in der betrachteten Fassung eine Berechnung des individuellen Betreuungsfensters belegt. GETTSIM und EUROMOD sind erst bei anschließenden Budgetvarianten sinnvoll. ZEW und ifo liefern dafür publizierte Vergleiche beziehungsweise Verhaltensansätze. [QUEST](https://web.jrc.ec.europa.eu/policy-model-inventory/explore/models/model-quest-print/), [ENV-Linkages](https://www.oecd.org/en/publications/investing-in-climate-for-growth-and-development_16b7cbc7-en/full-report/modelling-framework-for-the-oecd_e403ed47.html) und [PANTA RHEI](https://downloads.gws-os.com/2020_11_27_cc_43_2020_politikinstrumente-klimaanpassung.pdf#page=59) arbeiten auf Länder- oder Sektorebene.

## Probe wiederholen

Aus dem Projektverzeichnis mit `uv` in einer frischen temporären Umgebung ausführen. Getestet auf macOS mit Apple Silicon und Python 3.12.16. Die [Paketliste](requirements.txt) hält die hier installierten Versionen fest. Auf anderen Plattformen kann die Verfügbarkeit passender Binärpakete abweichen.

```sh
umgebung=$(mktemp -d)
uv venv --python 3.12.16 "$umgebung/venv"
uv pip install --only-binary=:all: --python "$umgebung/venv/bin/python" -r forschung/p02/requirements.txt
uv pip check --python "$umgebung/venv/bin/python"
"$umgebung/venv/bin/python" forschung/p02/probe.py
```

Der zweite Lauf aus dem lokalen Paketcache in einer frischen Umgebung reproduzierte beide Ergebniszeilen und Parameterstände. Bei Abweichungen stoppt die Probe mit einem Fehler. Die 2026 veröffentlichte Software dient zur nachträglichen Prüfung. In historischen Läufen muss die damalige Verfügbarkeit jeder verwendeten Eingabe separat belegt werden.

## Übergabe an P09 und P10

Die [Steckbriefe](modelle.json) beziehen sich auf konkrete Dokumente und Anwendungen. Wo eine Programmversion oder Lizenz ungeklärt ist, bleibt der Einsatz auf den dokumentierten Vergleich beschränkt. Es wurden weder Modellzugänge angefragt noch geschützte Mikrodaten bezogen. Der Aufwand ist eine Einschätzung für die nächste Nutzung im Projekt. Gering bedeutet eine direkt wiederholbare Probe oder Tabellenprüfung, mittel einen weiteren Softwareaufbau und hoch die Beschaffung von Daten, externe Läufe oder eine methodische Neuentwicklung.

P09 sollte pro Regel Geltungsdatum, Datum der Bekanntgabe, Paketversion und verwendeten Wert getrennt speichern. P10 sollte die sechs Grenzfälle als Regressionstests übernehmen, zusätzliche Referenzfälle unabhängig berechnen lassen und den Dezember-Tarif in einer Juli-Prognose als Fehlerfall prüfen. Die wissenschaftliche Freigabe bleibt offen.
