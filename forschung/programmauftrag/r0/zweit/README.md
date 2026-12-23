# Wo die zweite Lesung das Bild verändert

**Bundestagswahl 2025 · 22. Dezember 2026 · [#79](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/79) · Arbeitsergebnis der KI-Gegenprüfung**

Die [konsolidierte Arbeitsfassung](../konsens/README.md) zeigt, wie die folgenden Vorschläge in das [Register](../konsens/register.csv) eingegangen sind. Die [Änderungsliste](../konsens/aenderungen.csv) verbindet jeden Nachtrag und Zusatzbefund mit den betroffenen Regeln.

Alle **13.882 Textteile** aus sieben Programmen wurden ein zweites Mal ohne Einsicht in die erste Erfassung codiert. Drei KI-Agenten teilten sich die sieben Programme. Jeder Textteil erhielt ein zweites Urteil. Anschließend prüfte jeweils eine andere Gruppe die Unterschiede. Beide Lesungen bleiben unverändert.

**Am wichtigsten für den Modellbau sind die [78 Nachträge](nachtraege.csv).** Sie schlagen an 65 Stellen 35 Ergänzungen, 23 Verknüpfungen, 17 Präzisierungen, zwei Teile einer Aufspaltung und eine andere Feldzuordnung vor. Die Auswahl umfasst alle Fälle der [engen Auslassungsliste](auslassungen.csv), in denen die gewählte Seite eine Maßnahme oder Prüfung codiert hat. Hinzu kommen Fälle aus bereits erkannten Bündeln und aus übereinstimmenden Codes. Die 78 Zeilen enthalten auch Ziele und Bedingungen. Man darf sie weder als 78 neue Ausgaben noch pauschal als Zuwachs zu den 9.485 Profilen zählen.

[Fundstellen und Entscheidungen](abgleich.csv) · [Programme](programme.csv) · [35 Themen je Partei](matrix.csv) · [Zahlen und Fristen](zahlen.csv) · [Erstlesung](../README.md) · [Verfahren und Eingaben](verfahren/README.md)

## Was wir konkret ändern würden

| Originalstelle und Nachtrag | Befund | Konsequenz für die Simulation |
|---|---|---|
| AfD, PDF S. 21 und 148 · N70 | Die Erstlesung trennt Erstattung, Gutschrift und Rentenschutz. Die zweite fasst sie unter einer Geburtsleistung zusammen. | Ein Anspruch über 20.000 € pro Geburt. Vorbeiträge bestimmen den Zahlungsweg. Rentenschutz als Bedingung erfassen. Das relevante Beitragskonto und der Umgang mit Restguthaben bleiben offen. |
| AfD, S. 102 und 109 · N05, N72–73 | Der Begriff „Remigration“ umfasst verschiedene Verfahren und Gruppen. Einleitung der Rückführung, Überprüfung des Schutzes und Anreize zur freiwilligen Rückkehr haben unterschiedliche Voraussetzungen. | Überschneidungen je Person führen. Für eine Bestandsänderung ist der tatsächliche Abgang maßgeblich. Eine Verfahrenseinleitung legt weder das Ergebnis noch eine Zahl von Ausreisen fest. |
| BSW, S. 17 · N10, N74 | Die drei Sätze der Vermögensteuer bilden zusammen einen Tarif. Bei der Steuerbefreiung der gesetzlichen Rente nennt die Langstelle zusätzlich das Fehlen anderer Einkommen. | Grenzsatz und Satz auf das volle Vermögen als offene Varianten ausweisen. Bei der Rente Fälle knapp über 2.000 € im Monat und mit einem Euro Nebeneinkommen prüfen. |
| FDP, S. 34 und 48 · N45, N18 | Die Präventionsstrategie geht über die beispielhaft genannten Apps hinaus. Die Registrierung wehrfähiger Menschen ist ein eigener Vorgang neben der Ausgestaltung der Streitkräfte. | Programmstart, Leistungsanspruch und tatsächliche Nutzung unterscheiden. Ein Registereintrag löst keine Einberufung aus. |
| Grüne, S. 44 und 85 · N20, N46 | Auf die kurzfristige Fernwärmeaufsicht soll langfristig eine Preisregulierung folgen. Bei jungen Ehrenamtlichen kommt zur Förderung und Vernetzung die Anerkennung ihrer Arbeit hinzu. | Getrennte Zeitpunkte für Aufsicht und Regulierung. Aus dem Ziel der Anerkennung ergibt sich kein Geldbetrag. |
| Die Linke, S. 9 und 13 · N25, N27 | Beide Lesungen codieren auf S. 9 dieselbe Art und dasselbe Feld. Die Übertragung an eine demokratisch verwaltete Anstalt öffentlichen Rechts fehlt als eigener Schritt. Auf S. 13 steht neben dem Altschuldenfonds die volle Anrechnung kommunaler Finanzkraft. | Schwelle von mehr als 3.000 Wohnungen, Übertragung und Entschädigung auseinanderhalten. Die 100-prozentige Anrechnung verändert die Verteilung zwischen Ländern. Eine gesamtstaatliche Mehreinnahme ist gesondert zu begründen. |
| SPD, S. 26 und 29 · N34, N51–52 | Die 18 Monate beim Elterngeld sind die Summe der Teilansprüche. Das Ziel gleicher Wartezeiten und der Anspruch auf Beitragsminderung bei verfehlter Termingarantie stehen in zwei aufeinanderfolgenden Sätzen. | Bezugsdauer nur einmal buchen. Anspruchsauslöser, Nachweis und Höhe der Minderung getrennt bestimmen. |
| CDU/CSU, S. 34 und 43 · N37–38 | Der höhere Freibetrag für Mitarbeiterbeteiligungen wird wiederholt. Zentrale beschleunigte Asylverfahren sind ein eigenständiger Organisationsvorschlag neben Ausreisezentren. | Die Freibetragserhöhung einmal zählen. Zuständigkeit, Fallbestand und Kapazitäten der Verfahren bleiben zu bestimmen. |

Bei der **Rente** stehen die 48 % von SPD und Grünen sowie die 53 % der Linken für das gesetzliche Rentenniveau. Das BSW bezieht seine durchschnittlich mindestens 75 % auf das Netto im Erwerbsleben. Bei der AfD sind gut 70 % des letzten Netto eine Vergleichsgröße für das angestrebte westeuropäische Niveau. N71 und N75–78 trennen Nenner, Zeitbezug und Finanzierung. Diese Angaben erlauben keinen direkten Vergleich von Auszahlungen je Person.

## Wie oft die Lesungen übereinstimmen

A ist die [Erstlesung](../regeln.csv), B die [blinde Zweitcodierung](zweit.csv). Wir zählen, wo eine politische Position im jeweiligen Textteil **beginnt**. Ein Unterpunkt mit drei Maßnahmen zählt für diese erste Frage einmal. Ein wiederholter Beleg zählt am Fundort, für eine spätere Rechnung bleibt er mit dem Hauptbeleg verbunden. Bei A zählen nur die Registereinträge mit dem betreffenden Startanker. Für B gelten die [Regeln des Lesebogens](verfahren/auftrag.md).

| Programm | Textteile | Beide | Nur A | Nur B | Keine | Gleiche Entscheidung ja/nein | Konflikte¹ |
|---|---:|---:|---:|---:|---:|---:|---:|
| AfD | 1.774 | 894 | 46 | 78 | 756 | 93,01 % | 521 |
| BSW | 1.219 | 561 | 32 | 72 | 554 | 91,47 % | 384 |
| FDP | 1.355 | 801 | 32 | 110 | 412 | 89,52 % | 499 |
| Grüne | 2.947 | 1.789 | 66 | 239 | 853 | 89,65 % | 1.330 |
| Die Linke | 2.238 | 1.308 | 36 | 226 | 668 | 88,29 % | 858 |
| SPD | 1.967 | 990 | 28 | 292 | 657 | 83,73 % | 850 |
| CDU/CSU | 2.382 | 1.213 | 71 | 265 | 833 | 85,89 % | 973 |
| **Gesamt** | **13.882** | **7.556** | **311** | **1.282** | **4.733** | **88,52 %** | **5.415** |

¹ Konflikte umfassen auch Unterschiede der Anzahl, Art und Feldzuordnung bei beidseitigen Treffern. Umfang, Aufbau und Formulierungen der Programme unterscheiden sich. Die Tabelle misst das Verhalten der beiden Lesungen. Sie bewertet keine Partei.

- **Erkennung.** Beide Lesungen treffen bei 12.289 Textteilen dieselbe Ja-Nein-Entscheidung. Unter den 9.149 Stellen mit mindestens einem Treffer finden beide 7.556, also 82,59 %. Cohens κ beträgt 0,762 für die binäre Erkennung auf dem vollständigen Inventar. Geteilte Abschnitte, Wiederholungen und gemeinsame Modellfamilie begrenzen die Aussagekraft. Es gibt keinen unabhängigen Referenzstandard zur Messung der Richtigkeit.
- **Abgrenzung.** Bei 3.734 der 7.556 gemeinsamen Treffer stimmen die Kombinationen aus Art und Feld samt Häufigkeit überein. Bei 1.003 unterscheidet sich zunächst die Anzahl, bei gleicher Anzahl in 1.420 Fällen die Art, in 926 das Feld und in 473 beides. Insgesamt sind es 10.079 positive Einzelcodes in A und 11.081 in B einschließlich Mehrfachnennungen. Keiner dieser Werte ist die Zahl unterschiedlicher Reformen.
- **Kontext.** An 2.063 der 4.733 beiderseits negativen Stellen unterscheiden sich die Unterarten wie Begründung und Kontext. Beide Codes stehen im Abgleich. Diese Unterschiede wurden als eigene Kategorie erhalten und nicht einzeln geschlichtet, da beide dort keinen eigenen Eingriff ansetzen.
- **Ohne Suchtreffer.** Unter [3.440 Textteilen ohne Feldsignal auf Inhaltsseiten](abschnitte.csv) finden beide 1.368 Positionen, nur A 92, nur B 451. In den 282 Textteilen der Kurz- und Schlussübersichten sind es 159, zwei und 25. In der früheren [Stichprobe](../stichprobe.csv) entscheiden 16 beiderseits positiv und sechs beiderseits negativ. Die einzige einseitige Stelle, linke-034-037, nennt zwei Erstattungsbeispiele. Daraus folgt keine vollständige Tarifkurve. Die beiden einseitigen Treffer im Rahmenmaterial sind Titelslogans der Linken.
- **Felder.** 243 der 245 Kombinationen aus Partei und Thema tragen beidseitige Belege. Bei der AfD beruht der einzige A-Beleg für Sport auf Schulsport. B ordnet ihn der Schule zu. N06 erhält den Querverweis, Vereinsbeiträge bleiben davon unberührt. Für die SPD bleibt Währung und Zahlungsverkehr ohne eigenen Beleg. Die Bekämpfung von Steuerbetrug in bargeldintensiven Branchen ist ein Steuerinstrument. Keine der beiden Stellen ist als abschließend geprüfte Leerstelle freigegeben.

## Auslassungen und Streitfälle

**Ein einseitiger Treffer ist zunächst ein Hinweis.** An 635 der 1.282 Nur-B-Stellen enthält A bereits einen Verweis auf eine Position mit anderem Startpunkt. Beispielsweise liegt das Mobilitätsguthaben der SPD in A beim Satzanfang und in B beim Betrag von 500 € im folgenden Textteil. Auch der umgekehrte Fehler kommt vor. Bei der AfD steht die Kürzung der NGO-Zuwendungen in der Überschrift über einer Bestandsbeschreibung. B erfasst dort nur Kontext.

Die [enge Liste](auslassungen.csv) enthält nach der Gegenprüfung 119 Fälle einer möglichen expliziten Auslassung in A und 13 in B. Bei 85 der 119 Fälle codiert B ausschließlich Ziele. 40 der 119 liegen auf Inhaltsseiten ohne Suchtreffer. Die Liste erfasst nur Fälle, in denen das Prüfvotum ausdrücklich die einseitige Erkennung stützt. Auch mehrere neue Regeln innerhalb eines bekannten Bündels, implizite Anliegen und neue Lesarten sind möglich. Dazu im [vollständigen Abgleich](abgleich.csv) zusätzlich nach Aufteilung, Kombination, neuer Lesart und implizitem Ziel filtern.

Die drei Gruppen wechselten nach der fixierten Abgabe die Programme. Gruppe 1 prüfte Linke und Union, Gruppe 2 AfD, BSW und SPD, Gruppe 3 Grüne und FDP. Die Rotation prüfte Originalstellen mit den beiden Codierungen und den Lesarten aus A. Sie ist keine weitere blinde Lesung.

- Für alle 5.415 Konflikte stehen die [Voten der Prüfgruppen](voten.csv) fest, davon 1.977 mit eigenem Kurzgrund. Die übrigen verwenden eine begründete Kategorie. Die [Nachprüfung der Arbeitsleitung](nachpruefung.csv) hält 77 Entscheidungen und Präzisierungen gesondert fest. Unter anderem wurden 27 Fälle, in denen beide Enden desselben Satzes als Fortsetzung behandelt wurden, wieder am Beginn verankert.
- Nach dieser Prüfung folgen 1.113 Vorschläge A und 2.917 B. 627 betreffen Fortsetzungen, 545 Wiederaufnahmen. 120 kombinieren Lesarten, 88 schlagen eine neue vor, vier verwerfen beide als Kontext. **Ein Konflikt bleibt ausdrücklich offen.** Bei den Grünen auf PDF S. 119 stehen ein Prüfauftrag und eine Reformabsicht zur Zustimmungslösung. Der Text klärt die Abhängigkeit der Einführung vom Prüfergebnis nicht. Beide Belege erhalten und die Ausgestaltung offenlassen.
- Die übrigen Vorschläge sind vorläufig. Fachprüfung und Bestätigung jedes einzelnen Parameters, jeder Wiederholung sowie aller Annahmen stehen aus. Die blinde Codierung enthält 786 zusätzliche Notizstellen. Die [320 Zahlenhinweise](zahlen.csv) sind eine separate Auswahl. Für eine belastbare Abnahme auch Programmverfügbarkeit und Umsetzungsstichtag je Regel dokumentieren.

## Was beiden Lesungen entgangen sein könnte

Ein zusätzliches lokales Sprachmodell C las jeden Textteil einzeln. Es hatte keinen Seitenkontext. Die drei Prüfgruppen und die Arbeitsleitung haben [2.103 Stellen](sichtung.csv) nachgelesen, an denen C eine Position signalisierte, A und B keine eigene Position erkannten und A auch keinen Registerverweis hatte. Nach der Sichtung blieben [14 Hinweise mit Einzelentscheidung](zusatzpruefung.csv). Vier betreffen Ziele, drei die Zuordnung zu vorhandenen Regeln und sechs die Grenze zwischen politischem Einwand und Eingriff. Bei einer Stelle bleibt die Reichweite offen.

- Beim BSW auf PDF S. 37 lässt der Satz über Duldungen offen, auf welche Menschen sich die anschließende Ausreiseforderung erstreckt. Die Eingrenzung im Erstprofil zu `bsw-z037013.1` vor einer Berechnung zurückstellen. Aus der zitierten Bestandszahl keine Ausreisen ableiten.
- Bei den Grünen auf S. 95 steht neben dem Abbau von Stigmatisierung auch die Absicht, das Hilfsangebot zu vergrößern. Wartezeit kann eine Messgröße für Zugang sein. Die Stelle setzt keine konkrete Frist.
- Bei der Linken auf S. 37 ist die Kritik an der gewinnorientierten Aktiengesellschaft von der Forderung einer gemeinwohlorientierten Bahn zu unterscheiden. Die Ersatzrechtsform bleibt offen.

Die [maschinellen Signale](signale.csv) dienen ausschließlich der Suche. Die [Verfahrensbeschreibung](verfahren/README.md) nennt Auswahl, Zuordnung und Grenzen. Auch diese Gegenprobe kann gemeinsame Auslassungen übersehen.

## Dateien lesen und prüfen

Die Kennung besteht aus Programm, PDF-Seite und laufender Nummer auf der Seite. Das Programm kann auf einer anderen gedruckten Seitenzahl stehen. Der erste Buchstabe eines positiven Codes steht für Maßnahme (M), Ziel (Z), Ablehnung (A), Erhalt (E), Prüfung (P) oder Wiederholung (W). Es folgt das [zweistellige Feld](verfahren/felder). Mehrere Dreiergruppen bedeuten mehrere Positionen. K ist sonstiger Kontext, B Begründung oder Beispiel, X Gliederung oder Rahmen, F Fortsetzung.

Im Abgleich verbindet `Fall_im_Programm` die numerischen Querverweise der Prüfgruppe mit der jeweiligen Textteilkennung innerhalb desselben Programms. `A_Belege` enthält auch Nebenstellen. Bei einem Konflikt führt `Votum` zur vorgeschlagenen Seite A oder B und zum Grund. 0 steht für Kontext, 1 für ausdrückliche Auslassung, 2 für Art, 3 für Feld, 4 für Aufteilung, 5 für Bündelung, 6 für Art und Feld, 7 für eine implizite Position, 8 für die engere Auslegung, 9 für einen Ankerwechsel. T und N enthalten kombinierte bzw. neue Einzelcodes. F und R verweisen auf eine andere Hauptstelle, K verwirft beide Lesarten, ? hält einen Konflikt offen. Leere Vorschlagsfelder bedeuten, dass es keinen Konflikt nach der festgelegten Zählweise gab. In den Nachträgen markiert ? einen offenen Parameter. Angaben zu Einheiten und Bezugsgrößen können Modellvorschläge sein.

Vom Projektstamm mit Python ausführen. Die Prüfung liest die festgehaltenen Daten und benötigt weder Modellzugang noch Netzverbindung.

```sh
python3 forschung/programmauftrag/r0/zweit/abgleich.py
python3 -m unittest discover -s forschung -p test_zweitlesung.py
```

Mit `--schreiben` werden die fünf Auswertungstabellen neu erzeugt. Die [beiden Archivschritte](../README.md#reproduzieren-und-unabhängig-prüfen) vor `python3 forschung/programmauftrag/r0/zweit/abgleich.py --lokal` erzeugen den Volltextindex und den neutralen Bogen. Danach öffnet `output/forschung/programmauftrag-2025/r0/zweit/index.html` lokal die beiden Lesungen neben Original und Textumfeld. Sie lässt sich nach Thema, Programm, Fund, Bearbeitung und Suchsignal filtern. Der Export enthält die Prüfliste ohne Originaltext. Nur die Auswertungstabellen in Git übernehmen.

Die [Erstlesung](https://github.com/kaispriestersbach/deutschland-durchgerechnet/commit/ea356b87fb05d7f28d16a6e353c87e647a6fb879), die [blinde Codierung](https://github.com/kaispriestersbach/deutschland-durchgerechnet/commit/8562eadda5b734847cc1536fd11247e1da48bf82) und der [A/B-Vergleich](https://github.com/kaispriestersbach/deutschland-durchgerechnet/commit/7324758a7df5c7b301054f331d4b49aa475e6d75) sind getrennt versioniert.
