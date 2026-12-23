# Sieben Wahlprogramme als Auftrag an die Simulation

**Vertiefung zu #81** · [Familien und Transferfälle](r2/familien/README.md) · [Prüfplan für SOEP und PASS](r2/familien/Datenplan.md)

**Aktueller Arbeitsauftrag 0.3.1** · Für die [Lebensmittelsteuer](../machbarkeit/Studie.md) die Fundstelle, die Eingangsgrößen der Haushalte und die Rechnung bis zum Staatshaushalt prüfen. Der [Zwölfwochenplan](../../konzept/Entwicklungsplan-0.3.1.md) stellt die breite Umsetzung von R3 bis R8 zurück.

**Konsolidiertes Regelregister · Bundestagswahl 2025 · 22. Dezember 2026**

**#81 · Externer Abgleich** · [Kalibrierung und neue Verteilungsrechnung](r2/abgleich/README.md) · [Studien, Referenzjahre und offene Annahmen](r2/abgleich/Methode.md)

**#81 · Erweiterte Verteilungsrechnung** · [Wer gewinnt und wer verliert unter welchen Annahmen?](r2/ausbau/README.md) · [Forderungen und Lücken](r2/ausbau/ergebnisse/regeln.csv) · [Parameter und Gegenproben](r2/ausbau/Methode.md)

**Steuern, Vermögen, Erbschaften und Transfers** · [Wer gewinnt oder verliert in zwölf Testhaushalten?](r2/README.md) · [Annahmen und Grenzen](r2/Methode.md) · [Programmbelege](r2/ergebnisse/quellen.csv)

**Gemeinsames Referenzmodell** · [Sieben Testhaushalte, zwei Betriebe und öffentliche Konten](r1/README.md) · [Rechenweg und Grenzen](r1/Methode.md) · [Annahmen in 40 Läufen](r1/annahmen.csv)

[Welche Haushalte gewinnen oder verlieren bei den sieben Programmausschnitten?](r2/haushalte/README.md) Die gemeinsame Rechnung verbindet #81 und #92 und zeigt, wann sich das Vorzeichen ändert.

**Gemeinsame Ausgangshaushalte für #92** · [Einkommen, Familie, Vermögen, Konsum und Sozialleistungsbezug](../bevoelkerung/README.md) · Synthetische Profile auf Grundlage der EVS 2018

**Ausarbeitung der 18 vorrangigen Fragen** · [Gemeinsames Referenzszenario und Gegenfinanzierung](r0/p1/Rahmen.md) · [108 Auslegungsfälle mit offenen Annahmen](r0/p1/README.md)

Für den Modellbau ist die [gemeinsame Arbeitsfassung](r0/konsens/README.md) der Einstieg. Im [Register](r0/konsens/register.csv) sind 10.309 Positionen aus beiden Lesungen mit ihrer Herkunft und offenen Annahmen erfasst. Der [Prüfplan](r0/konsens/fragen.csv) bündelt 32 Auslegungsfragen. 18 haben vor dem jeweiligen Vergleich Vorrang. Die folgenden Zahlen zur Erstlesung beschreiben den Ausgangsstand.

Die [Erstlesung in R0](r0/README.md) ordnet alle 13.882 Textteile ein. Die [9.485 Profile nach Thema](r0/profile.md) zeigen für jede erfasste Position die Programmstelle, die vorgeschlagene Übersetzung ins Modell und eine offene Frage. 400 Profile enthalten einen Zahlenwert. Zielgrößen, Beispiele, Fristen und Tarifregeln haben unterschiedliche Funktionen. Der [Bearbeitungsstand nach Programm und Feld](r0/matrix.csv) weist auch die noch offene Kombination aus.

Die [blinde Zweitcodierung](r0/zweit/README.md) vergleicht beide Erfassungen auf Ebene der 13.882 Textteile. Bei 5.415 Unterschieden in Erkennung, Anzahl, Art oder Themenfeld liegt jeweils ein Prüfvotum vor. [Konkrete Nachträge](r0/zweit/nachtraege.csv) zeigen, wie sich das auf die geplanten Regeln auswirkt.

Welche Politik verändert das verfügbare Einkommen, wer bezahlt sie und was verändert sich selbst dann, wenn das Einkommen gleich bleibt? Zur Beantwortung brauchen wir gemeinsam geführte Haushalte, Betriebe, öffentliche Konten und Bevölkerungsverläufe. Ein Verlust von Aufenthaltsrechten oder der Zugang zu Pflege braucht neben Geldgrößen eine eigene Auswertung.

[35 Themen mit PDF-Fundstellen](themen.md) · [105 Antworten auf 15 Vergleichsfragen](vergleich.csv) · [34 Prüffälle](prueffaelle.csv) · [Entwicklungsplan 0.3](../../konzept/Entwicklungsplan-0.3.md) · [Aufgaben auf GitHub](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/72)

## Ausbau nach dem Machbarkeitsnachweis

Für die erste gemeinsame Rechenprobe brauchen wir einen Haushalt mit Erwerbs- und Kapitaleinkommen, einen Betrieb mit ausgewiesener Eigentümerschaft und eine öffentliche Kasse. Dieselben Personen altern, können ein Kind bekommen, zuziehen, ausreisen oder in Rente gehen. Für jeden Eingriff führen wir den Weg über die Beteiligten bis zum Budget und zum tatsächlichen Zugang zu Leistungen nach.

1. **Regel und Referenz sichern.** R0 und R1 beginnen parallel. Zuerst Quellenstand, Referenz, Finanzierung und Währung klären. Dann die [priorisierten Regeln](r0/konsens/README.md) mit ihren Verknüpfungen und Parametern am Original fachlich prüfen. R1 gleicht Einnahmen und Ausgaben für denselben Rechtsstand ab. R7 und R8 prüfen von Beginn an, welche institutionellen und rechtlichen Voraussetzungen den Pfad verändern oder ausschließen.
2. **Verteilung und Bevölkerung gemeinsam testen.** R2 und R3 bilden den ersten verbundenen Fall. Für die heute Betroffenen, die spätere Wohnbevölkerung und die öffentlichen Kassen kann dasselbe Paket unterschiedlich ausfallen.
3. **Reale Anpassung ergänzen.** R4 bis R6 führen Arbeitsstunden, Nachfrage der Betriebe, Investitionen, Preise und knappe Leistungen ein. R7 ergänzt Partnerreaktionen und alternative Vertragslagen. Zuerst direkte Rechnung, dann jeweils ein zusätzlicher Mechanismus, zuletzt der gemeinsame Lauf.
4. **Je Aussage entscheiden.** R9 verlangt unabhängige Gegenproben, Umfang, Datenweg, Zuständigkeit und Aufwand. An einzelnen Mechanismen können wir schon früher arbeiten. Eine gemeinsame Rangliste ist für unterschiedliche Reichweiten und ungeklärte Rechte ungeeignet.

Die [frühere Auswertung F4](../../pilot/f4/README.md) behandelte drei Fragen zu Lohn, Betreuungsfenstern und Wohngeld. Von 21 Fällen enthielten sechs eine bezifferte Teilregel. Keiner trug eine vollständige Rechnung. Das erklärt die Lücke. Die historischen Mindestlohnfälle 2015 und 2022 bleiben zum Prüfen der Lohnreaktionen erhalten. Weitere Vertiefungen warten auf eine konkrete Frage aus dem Programmvergleich. Zugangsfristen, unabhängige Sichtungen und bereits terminierte Prognoseprüfungen bleiben davon unberührt.

## Was die Reihenfolge begründet

Wir beurteilen für jedes Feld zuerst den Unterschied der Instrumente, die Reichweite, die Schwere für einzelne Gruppen einschließlich Rechten, die mögliche Haushaltswirkung, die Dauer und die Abhängigkeiten zu anderen Eingriffen. Eine einzelne existenzielle Wirkung oder eine für alle Rechnungen benötigte Größe kann Vorrang begründen. Es gibt keine Gewichtung nach Seitenzahl, Anzahl von Forderungen oder Partei. Die [Anforderungsmatrix](anforderungen.csv) dokumentiert je Feld den Grund, vorhandene Vorarbeiten, Datenbedarf, Messgrößen, Gegenprobe und verbundene Felder. Die Prioritäten sind fachliche Vorschläge. Eine empirische Schätzung von Reichweiten und Kosten steht aus.

| Vorrang | Bedeutung für den Plan | Beispiel für eine falsche Schlussfolgerung |
|---|---|---|
| A | Früh spezifizieren. Ein Gruppenvergleich, die Gesamtbilanz oder ein rechtlich möglicher Pfad hängt davon ab. | Eine niedrigere Steuer scheint alle zu entlasten, während der Ersatz einer Leistung unter den Tisch fällt. |
| B | Für die betroffene Aussage vor der Freigabe ergänzen. Zeitliche und örtliche Engpässe durchprüfen. | Im Haushalt steht mehr Geld für Betreuung, die Kita schließt weiterhin vor dem Schichtende. |
| C | Begrenzter örtlicher Fall mit eigenem Prüfweg. Für die konkrete Teilhabefrage kann er ausschlaggebend sein. | Ein Beitrag wird günstiger, aber der Verein hat eine Warteliste. |

Unabhängig davon bezeichnet **D** eine grundsätzlich direkt berechenbare Regel, **E** eine empirisch zu untersuchende Reaktion, **S** ein bedingtes Szenario und **Q** eine rechtliche oder qualitative Einordnung. Ein Feld kann mehrere Wege erfordern. Die Tabelle benennt den Schwerpunkt. Im [engeren Vergleich](vergleich.csv) wird jede Lesart einzeln eingestuft. Bei D kann noch der Tarif fehlen. Bei E braucht es eine geeignete Studie mit Vergleichsgruppe, Zeitfenster und Übertragbarkeit. Bei S erscheinen Varianten mit denselben äußeren Annahmen. Bei Q lassen sich Betroffene und Verfahren darstellen, auch wenn ein Geldwert ausscheidet.

## Vier Fragen, an denen sich der Entwurf entscheiden lässt

### Wer profitiert bei hohen Einkommen und großen Vermögen?

Der [Einkommenstarif](themen.md#st) kann die Rangfolge anders verändern als die [Besteuerung von Vermögen und Erbschaften](themen.md#ve). Ein gut verdienender Mieter, eine Rentnerin im abbezahlten Haus und eine Familie mit Firmenanteilen können ähnliche laufende Budgets haben. Wir brauchen vier getrennte Konten für laufendes Einkommen, Konsum, Nettovermögen und Übertragungen. Firmenanteile werden der Eigentümerschaft genau einmal zugerechnet. Die Aufkommenswirkung einer Abschaffung hängt davon ab, welche Steuer im Basispfad tatsächlich erhoben wird.

Die Fälle V1–V7 prüfen unter anderem Abschaffung, Stufentarife, Lebensfreibetrag, Betriebsvermögen und Ersterwerb. Die Gegenrechnung hält die Ausgangsränge fest. Je Rang zeigen wir Euro und Prozent des verfügbaren Einkommens, Anteil der Gewinner und Verlierer und den Anteil an allen positiven Entlastungsbeträgen. Den letzten Anteil nur bei positivem Nenner ausweisen. Einkommen und Vermögen getrennt sortieren und kreuzen. Bei den obersten 10, 1 und 0,1 Prozent Stichprobengröße, Gewichtskonzentration und Untererfassung prüfen. Wenn die Spitze fehlt, historische Steuer- und Vermögensstatistiken als eigene Bandbreiten verwenden oder die Aussage sperren. Programmatische Mehreinnahmen bleiben Fremdschätzungen.

### Was würde die AfD unter „Remigration“ umsetzen?

Die [PDF-Seite 102 der AfD](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=102) unterscheidet verschärften Vollzug, freiwillige Rückkehr, Widerrufsverfahren und die Priorisierung bestimmter Gruppen. Die benachbarten Abschnitte behandeln unter anderem Einreise, Duldung und Leistungen. [Die anderen Programme](themen.md#mi) unterscheiden sich etwa bei Verfahrensdauer, Bundeszuständigkeit, Vorrang freiwilliger Ausreise, Ausschlüssen nach Zielland und Bleiberechten. Der Parteitext allein liefert weder eine Zahl künftiger Ausreisen noch die rechtliche Freigabe.

Für M1–M9 sind Entscheidungen, Rechtsmittel, Vollziehbarkeit, Rücknahme, Kapazität und tatsächliche Bewegung einzelne Ereignisse. Eine Staatsangehörigkeit, ein Geburtsort oder eine Einbürgerung löst keine Ausreise aus. Ein Fall mit mehreren Gründen kann nur einmal ausreisen. Familie, Wohnort, Beschäftigung, Beruf, Anerkennung von Abschlüssen und Leistungszugang über die Zeit verfolgen. Für die Prüfung zunächst dieselbe angenommene Zahl von Fortzügen bei unterschiedlicher Alters- und Erwerbsstruktur einsetzen. Anschließend den Umfang selbst unter rechtlich geprüften und kapazitätsabhängigen Varianten verändern.

Die Bilanz lautet **Endbestand = Anfangsbestand + Geburten − Sterbefälle + Zuzüge − Fortzüge**. Reine Statuswechsel ändern die Summe nicht. Neben Beschäftigung, Wertschöpfung, Steuern, Rentenbeiträgen, Kosten und Nachfrage zeigen wir getrennte Familien, Verfahrenszeit, Schutz und Teilhabe. Die Ausgangsgruppe bleibt auch bei Fortzug in der Auswertung. Fehlende Beobachtungen nach Wegzug werden gekennzeichnet. Ein steigender Durchschnitt der Verbleibenden allein belegt keine Verbesserung der Lage derselben Menschen.

### Was bedeuten die verschiedenen Rentenangaben?

[AfD, BSW, Union, FDP, Grüne, Linke und SPD](themen.md#re) stellen unterschiedliche Größen in den Vordergrund. Die AfD nennt gut 70 Prozent des letzten Netto als längerfristige Orientierung, das BSW mindestens 75 Prozent bezogen auf das im Erwerbsleben erzielte Netto. SPD und Grüne nennen mindestens 48 Prozent Rentenniveau, Die Linke 53 Prozent. Die Union verbindet Weiterarbeit mit einem Steuerfreibetrag, die FDP setzt auch auf Kapitaldeckung.

RE01–RE09 in der Spalte **Fall** der [Prüftabelle](prueffaelle.csv) prüfen dieselben Erwerbsbiografien mit unterschiedlichen Verläufen. Standardniveau vor Steuern, individuelle Ersatzquote, absolute Untergrenze, Nettorente nach Abzügen und verfügbares Haushaltseinkommen nach Wohn- und Pflegekosten erscheinen getrennt. Bei der BSW-Mindestrente jede Schwelle einen Monat davor und zum Stichtag rechnen. Beiträge, Steuerzuschüsse, Kapitalaufbau, Hinterbliebenenrecht, Zugang und Altansprüche über 2035 und 2045 verfolgen. Eine Zahlung für ein Kind kann Geld heute oder eine Beitragsgutschrift morgen sein. Die AfD-Fundstellen auf den PDF-Seiten 21 und 148 bezeichnen denselben Vorgang. Der [SPD-Pflegedeckel](themen.md#pf) bezieht sich auf den Pflegeanteil der stationären Langzeitpflege.

### Welche Rolle spielen Sportvereine?

[Die Programme setzen an verschiedenen Stellen an](themen.md#sp). Das BSW nennt bis zu 150 Euro für das erste Vereinsjahr eines Kindes. Union und FDP behandeln unter anderem Pauschalen für ehrenamtliche Tätigkeit, die Grünen den Leistungsabruf über Vereine, Die Linke auch kostenfreien Zugang und Investitionen, die SPD die Sanierung von Sportstätten. Die AfD-Passage zum Schulsport betrifft eine Befreiungsregel. Ein Vereinszuschuss lässt sich daraus nicht ableiten.

P1–P4 prüfen Zahlung, Steuerentlastung, Investition und Nutzung getrennt. Bei 80 Euro Jahresbeitrag kann ein reiner Kostenersatz höchstens 80 Euro betragen. In einer ausgelasteten Halle kann der Haushalt Geld sparen, ohne dass ein zusätzliches Kind teilnehmen kann. Auch Wegezeit, Barrierefreiheit, Mitgliedschaft vor Reform, Verdrängung, Warteliste und laufende Betriebskosten zählen.

## Von der Einzelregel zur Volkswirtschaft

- **Gleicher Rechts- und Datenstand.** Wahlvergleich mit Informationsschluss 22.02.2025, aktualisierte Rechnung und historische Rücktests bleiben getrennt. Inkrafttreten, voller Wirkungsmonat, Kalenderjahr und Pfad 2026–2029 dokumentieren. Unbekannte Termine als Varianten ausweisen.
- **Direkte Wirkung.** Brutto, Steuern, Beiträge, Transfers, tatsächlicher Bezug und feste Kosten je Haushalt, Betrieb und Gebietskörperschaft verbuchen. Interne Zuschüsse konsolidieren. Bei einer offenen Deckung den Betrag ausweisen. Ergänzende Finanzierung über Steuer, Kürzung oder Kredit ist eine eigene Variante, sofern sie dem Programm nicht entnommen werden kann.
- **Betriebe und Anpassung.** W1 und W2 zeigen den Unterschied zwischen gleicher nomineller Förderquote und unterschiedlicher Bemessungsgrundlage. Gewinne, Liquidität, Eigentum, zusätzliche Bestellung, importierte Maschine, verschobene Investition und tatsächlich entstandene Kapazität auseinanderhalten. Bei misslungenem Projekt können Kosten ohne Ertrag bleiben.
- **Rückwirkungen.** Arbeitsangebot und Nachfrage nach Beruf und Region, Löhne, Konsum, Investitionen, Importe, Exporte, Inflation, Zinsen und Staatsausgaben gemeinsam abstimmen. Reales BIP, BIP je Kopf, Beschäftigung, Stunden, Produktivität und verfügbares Realeinkommen getrennt berichten. Die inländische Wertschöpfung gegen die Verwendungsseite einschließlich Bestandsänderungen prüfen. Eingesparte Transfers sind keine zusätzliche Produktion.
- **Strukturbruch.** Nationale Währung, Binnenmarktzugang, Energieversorgung, Verteidigung oder Handelskonflikt ändern die Rahmenbedingungen. Vertragslage und Partnerreaktion als Szenarien führen. Eine nominale Umstellung aller Positionen erzeugt für sich keinen realen Gewinn. Bei fehlender belastbarer Variante bleibt die betroffene gesamtwirtschaftliche Aussage offen.
- **Fairer Vergleich.** Zu jeder Kennzahl erst die gemeinsame Schnittmenge der Maßnahmen zeigen, daneben die ausgelassenen und widersprüchlichen Bestandteile pro Partei. Einzelläufe und gemeinsamer Lauf decken Überschneidungen auf. Den Unterschied zwischen Paketwirkung und Summe der Einzeleffekte separat ausweisen. Wenn eine fehlende Regel die Richtung umkehren kann, die Richtung des Gesamturteils offenlassen.

## Zuständigkeiten und Übergaben

| Arbeit | Ergebnis vor der fachlichen Abnahme | Anschluss an den bisherigen Plan |
|---|---|---|
| [R0 · #79](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/79) · Fachredaktion und unabhängige Zweitlesung | Alle sieben Programme in einzeln prüfbare Regeln und offene Fragen übersetzen | A2, C2 und F4 als getrennte Pilotfälle |
| [R1 · #80](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/80) · Finanzwissenschaft und Daten | Gemeinsame Ausgangslage und geschlossene Staatskonten definieren | C1, E1 und G5 |
| [R2 · #81](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/81) · Mikrosimulation und Verteilungsforschung | Steuern, Vermögensspitze, Erbschaften und Transfers gemeinsam vergleichen | B2, E2, E3 und E4 |
| [R3 · #82](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/82) · Demografie, Sozialversicherung und Rechtsprüfung | Aufenthalt, Rückkehr, Erwerbsverläufe, Rente und Pflege verbinden | G1, G2 und G3 |
| [R4 · #83](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/83) · Arbeitsmarkt- und Sozialforschung | Arbeitszeit, Familie, Bildung und Versorgung als gemeinsame Zugangsfrage prüfen | F1, F3, F6 und G7 |
| [R5 · #84](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/84) · Unternehmensökonomie und Verwaltungsforschung | Betriebe, Finanzierung, Infrastruktur und staatlichen Vollzug abbilden | P08, G5 und G7 |
| [R6 · #85](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/85) · Regional-, Energie- und Umweltökonomie | Wohnkosten, Energie, Mobilität, Ernährung und Umwelt regional bilanzieren | F2, G4 und G7 |
| [R7 · #86](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/86) · Makroökonomie, Außenwirtschaft und Rechtsprüfung | EU-, Währungs-, Handels- und Sicherheitsszenarien vor dem Gesamtvergleich prüfen | G5 und G6 |
| [R8 · #87](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/87) · Rechts- und Sozialwissenschaft, Redaktion | Grundrechte, Institutionen, kulturelle und sportliche Teilhabe sichtbar machen | P07, G3 und G7 |
| [R9 · #88](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/88) · Forschungsleitung und unabhängiges Review | Vergleichsumfang, Aussagegrenzen und neuen Aufwand je Modul beschließen | P11/P12 zum Pilot, D3, F5 und H1–H3 je Freigabe |

Die zehn Aufträge haben zusammen 30 offene Kriterien. Die 50 bisherigen Kriterien aus 28 offenen Einzelaufträgen bleiben bestehen. Die 20 abgeschlossenen Vorarbeiten bleiben in ihrem damaligen Umfang abgeschlossen. Eine neue Anforderung ist keine rückwirkende Freigabe. Die 65 internen Tage für die Grundlagen und die 100 Tage für den Pilot bilden den früheren Zuschnitt ab. R9 soll erst nach Einschätzung der benötigten Daten, Fachrollen und Prüfung zu einem neuen Aufwand führen.

## Was vollständig erfasst ist und was offen bleibt

Die [sieben PDF-Fassungen mit Datum, Herkunft und SHA-256](../../pilot/a2/register.json) bilden den Korpus. CDU und CSU zählen zusammen. Weder Koalitionsverträge noch nachträgliche Äußerungen ergänzen stillschweigend Forderungen. PDF-Seite 1 ist das Titelblatt, auch wenn die gedruckte Zählung später beginnt. Der historische Nachweis der genauen Datei vor dem Informationsschluss ist von der Identität der heute geprüften Datei zu unterscheiden.

| Quelle | PDF-Seiten | Inhalt | Kurz- oder Schlussübersicht | Sonstige Seiten | Textteile | Thematische Einträge |
|---|---:|---:|---:|---:|---:|---:|
| [AfD](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf) | 177 | 141 | 0 | 36 | 1.774 | 104 |
| [BSW](https://bsw-vg.de/wp-content/themes/bsw/assets/downloads/BSW%20Wahlprogramm%202025.pdf) | 45 | 44 | 0 | 1 | 1.219 | 59 |
| [CDU/CSU](https://www.cdu.de/app/uploads/2025/01/km_btw_2025_wahlprogramm_langfassung_ansicht.pdf) | 82 | 70 | 8 | 4 | 2.382 | 57 |
| [FDP](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf) | 52 | 48 | 0 | 4 | 1.355 | 50 |
| [Bündnis 90/Die Grünen](https://cms.gruene.de/uploads/assets/Gruenes-Bundestagswahlprogramm-2025.pdf) | 160 | 145 | 0 | 15 | 2.947 | 87 |
| [Die Linke](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf) | 60 | 55 | 0 | 5 | 2.238 | 79 |
| [SPD](https://www.spd.de/fileadmin/Dokumente/Beschluesse/Programm/2025_SPD_Regierungsprogramm.pdf) | 68 | 62 | 1 | 5 | 1.967 | 60 |
| Gesamt | 644 | 565 | 9 | 70 | 13.882 | 496 |

- Die [Fundstellen](fundstellen.csv) enthalten eigene Zusammenfassungen der Abschnitte. Jede Seite ist mindestens einmal eingeordnet. Ein Eintrag kann mehrere Forderungen bündeln, ein Abschnitt mehrere Themen betreffen. Die 496 Einträge sind daher keine Zählung einzelner Maßnahmen. 26 weitere Einträge kennzeichnen Titel, Gliederung, Trennseiten und Abschlussmaterial (X), zwei markieren Kurz- und Schlussübersichten (K). Die Übersichten bleiben zum Prüfen abweichender Formulierungen erhalten.
- Der vollständige extrahierbare Text wurde seitenweise verarbeitet, normalisiert und in 13.882 Textteile zerlegt. Alle Teile bleiben lokal einschließlich Überschriften, Begründungen, Zahlen zum Ist-Stand und Passagen ohne Suchtreffer erhalten. Die Segmentgrenzen sind technisch. Eine Textschicht kann Trennfehler, falsch kodierte Zeichen oder Lücken enthalten. Für die endgültige Auslegung zählt die Originalseite einschließlich Nachbarseiten und Fußnoten.
- Der [Seitenindex](seiten.csv) zeigt Seitenbereiche, Textmengen und zusätzliche Suchhinweise. Die erste fachliche Zuordnung erfolgt nach Sinnabschnitten. Die Suchmuster sind eine unabhängige Suchhilfe für mögliche Auslassungen. Auf Inhaltsseiten haben 3.440 Textteile keinen Worttreffer für ein Feld. Sie bleiben im Seitenkontext auffindbar. Ein Treffer, etwa „Sport“ in „Transport“, genügt nie als Nachweis. Auch die Erwähnung einer Zahl ist keine Zusage.
- 35 Felder ergeben 245 Kombinationen mit den sieben Programmen. In 244 Zellen gibt es thematisch zugeordnete Belege. Für die SPD bleibt im Feld GA eine eigene Position offen. Steuerbetrug in bargeldintensiven Branchen ist unter ST erfasst. Eine belegte Zelle bedeutet weder eine vollständige Erfassung aller Details noch eine umsetzbare Regel. Die 105 engeren Vergleiche und 34 konkreten Fälle sind Vertiefungen mit überprüfbaren Textankern. Sie werden nicht zusätzlich gezählt.
- **Fachlicher Stand.** Drei getrennte KI-Agenten haben ohne Einsicht in die Erstlesung die sieben Programme im Seitenkontext codiert. Der [Abgleich für R0](r0/zweit/README.md) zeigt auch die abweichende Zuordnung von Schulsport. Eine menschliche Fachprüfung, die Prüfung der Rechtslage und die empirische Abnahme stehen aus. Für eine unabhängige fachliche Lesung nur die Originale und den leeren Erfassungsbogen bereitstellen. Die Vollständigkeit jeder einzelnen Forderung, Ausnahmeregel, Wiederholung und Wechselwirkung bleibt zu prüfen.

## Prüfung und lokale Lektüre

Vom Projektstamm aus mit Python ab 3.9 prüfen. Das [A2-Register](../../pilot/a2/README.md) beschreibt die PDF-Fassungen. Die Volltextprüfung nutzt zusätzlich Poppler, für die gespeicherten Zählungen in Version 26.06.0.

```sh
python3 forschung/programmauftrag/pruefen.py
python3 -m unittest discover -s forschung -p test_programmauftrag.py
python3 pilot/a2/pruefen.py --archiv output/forschung/btw2025/programme
python3 forschung/programmauftrag/pruefen.py --archiv output/forschung/btw2025/programme --lokal
```

Die letzte Zeile prüft alle sieben Dateien, Seitenzahlen und 139 Ankerverweise sowie die Wiedergabe der normalisierten Textteile. Sie erzeugt im ignorierten Ordner `output/forschung/programmauftrag-2025/` eine durchsuchbare `index.html` und ein seitenweises `seiten.jsonl`. In der HTML-Datei zwischen 35 Themen, den 15 Vergleichsfragen und der Volltextlektüre wechseln. Die Ansicht zeigt die originalen Textteile im Seitenzusammenhang und verlinkt auf die Online-Fassung. Diese lokalen Arbeitsdateien und die PDF-Originale gehören nicht in die Veröffentlichung.

Bei einer fachlichen Änderung die zugrunde liegenden CSV-Dateien aktualisieren, anschließend denselben Aufruf mit `--inventar-schreiben` ausführen und die Unterschiede in `seiten.csv` und `themen.md` prüfen. Die Spalten **Feld** und **Auftrag** verbinden Fundstelle, Bedarf und GitHub-Auftrag. Eine **Fall**-Kennung bezeichnet genau eine Gegenprobe. Die Prüfungen sichern Zuordnung und Reproduzierbarkeit. Ob eine Lesart richtig und ein Zusammenhang empirisch hinreichend belegt ist, erfordert ein gesondertes Urteil.
