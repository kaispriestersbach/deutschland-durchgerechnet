# Wie die zusätzlichen Gegenfinanzierungen berechnet werden

[Ergebnisse](README.md) · [Register mit PDF-Seiten und Textteil](ergebnisse/register.csv) · [Modellcode](modell.py) · [Vorgängerrechnung](../finanzierung/Methode.md)

## Auswahl zum Stand c2697b2

Die 50 Einträge sind eine gezielte Auswahl aus dem [Programmregister](../../programmauftrag/r0/regeln.csv) für die Bundestagswahl 2025. Auswahlkriterien sind der Bezug zum bisherigen Modell, eine erkennbare Einnahme oder Kürzung sowie das Risiko einer mehrfachen oder sachfremden Anrechnung. Zur Reproduktion sind die Kennungen und die Behandlung in [programm.csv](programm.csv) festgelegt. Die Seiten beziehen sich auf die PDF-Zählung. Der Lauf prüft Partei und Quellenkennung. Eine vollständige Haushaltsschätzung aller Forderungen steht aus.

| Status | Anzahl | Behandlung |
|---|---:|---|
| variante | 8 | Zusätzlich berechnet, nur unter den folgenden Annahmen |
| enthalten | 9 | Schon im Ausgangssaldo berücksichtigt |
| doppelt | 2 | Erneute Nennung einer bereits berücksichtigten Forderung |
| bestand | 2 | Vermögensgeschäft, kein wiederkehrender freier Zufluss |
| gebunden | 2 | Bestehende oder angekündigte Gegenverwendung ungeklärt |
| rahmen | 7 | Fiskalregel oder Kreditspielraum ohne Einnahme |
| offen | 20 | Abgrenzung, Zahlungsstrom oder Wechselwirkung ungeklärt |

Eine offene Position wird außerhalb der zusätzlichen Rechnung geführt. Ihr Wert ist unbekannt. Die Zahlen beziehen sich auf die hier geprüften Positionen und sagen nichts über den Anteil des gesamten Wahlprogramms aus. Für alle Parteien gilt derselbe Vergleichspfad. Weder Wachstum noch erwartete Verwaltungsverbesserungen finanzieren automatisch Ausgaben.

## Was aus welchem Programm folgt

**AfD.** [PDF S. 55–57](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=55) und [S. 97](https://www.afd.de/wp-content/uploads/2025/02/AfD_Bundestagswahlprogramm2025_web.pdf#page=97) verlangen Kürzungen unter anderem bei Öffentlichkeitsarbeit und Entwicklungszusammenarbeit. Die genaue Auswahl und Höhe sind offen. Die [Antwort 21/6939 der Bundesregierung](https://www.bundestag.de/presse/hib/kurzmeldungen-1195030) nennt für 2025 rund 59,96 Mio. € über Mediaagenturen abgerechnete Maßnahmen. Wir rechnen ab 2026 mit der Hälfte als Einsparung und Umsatzverlust bei Medienanbietern. Für bilaterale Finanzzuschüsse verwenden wir ausschließlich Kapitel 2301, Titel 89611, Soll 1,683 Mrd. €. Bis 2029 werden im Szenario 25 % des Ausgangstitels eingespart. Pro Jahr steigen die Kürzungen um ein Viertel des Zielbetrags. Gegenkonto sind die ausländischen Empfänger. Die Inlandsanteile einzelner Projekte sind unbekannt. Länderkürzungen werden nicht nochmals addiert. Varianten kombinieren 25/10 oder 75/50 Prozent sowie allein die Werbekürzung. Verpflichtungen aus Vorjahren können die verfügbaren Beträge begrenzen. Pauschale Kürzungen für EU, Klima und NGOs bleiben offen.

**BSW.** [PDF S. 17](https://bsw-vg.de/wp-content/themes/bsw/assets/downloads/BSW%20Wahlprogramm%202025.pdf#page=17) umfasst Wertpapiere und Derivate. Der gemeinsame Kassamarkttest deckt davon einen Teil ab. Der Satz ist eine Modellannahme. Die Höhe der Vermögensteuer aus dem bestehenden Vermögensmodell und die Behandlung der Kapitalerträge bleiben unverändert. Share Deals, Aktienrückkäufe und die Erbschaftsteuer brauchen eigene Bemessungsgrundlagen. Die [Investitionsausnahme, S. 15](https://bsw-vg.de/wp-content/themes/bsw/assets/downloads/BSW%20Wahlprogramm%202025.pdf#page=15) ist kein laufender Finanzierungsbeitrag.

**CDU/CSU.** [PDF S. 79](https://www.cdu.de/app/uploads/2025/01/km_btw_2025_wahlprogramm_langfassung_ansicht.pdf#page=79) nennt mindestens 10 % weniger Personal in der Ministerial- und Bundestagsverwaltung. Das ist eine Kopfzahl. Wir übertragen die Untergrenze proportional auf ausgewählte Bezüge. Die [weitere Nennung auf S. 10](https://www.cdu.de/app/uploads/2025/01/km_btw_2025_wahlprogramm_langfassung_ansicht.pdf#page=10) wird einmal gezählt. Eine Ausgabenprüfung allein liefert keinen gesicherten Betrag.

**FDP.** [PDF S. 35–37](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=35) sieht weniger Stellen außerhalb der Sicherheitsbehörden vor. Die eigene Vergleichsannahme beträgt 10 % auf eine enge Teilmenge, alternativ 5 %. Weder Zielquote noch die im Modell geschnittenen Ressorts sind Vorgaben der Partei. Verkäufe staatlicher Beteiligungen verändern das Vermögen und können spätere Dividenden senken. Ohne Verkaufs-, Ertrags- und Tilgungsplan gibt es keine dauerhafte Deckung. Die [EEG-Regel für Neuanlagen, S. 18](https://www.fdp.de/sites/default/files/2024-12/fdp-wahlprogramm_2025.pdf#page=18) erlaubt keine Streichung der gesamten Förderung des Bestands.

**Grüne.** [PDF S. 73–74](https://cms.gruene.de/uploads/assets/Gruenes-Bundestagswahlprogramm-2025.pdf#page=73) will die unterschiedliche Besteuerung von Arbeit und Kapital verringern. Wir prüfen die vollständige Tarifintegration bei unverändertem Sparerbetrag von 1.000 € pro Person. Diese Lesart ist eine Annahme. Der [DIW-Vergleich, Abschnitt zu SPD und Grünen](https://www.diw.de/documents/publikationen/73/diw_01.c.936232.de/diw_aktuell_106.pdf) diskutiert die Tarifintegration ebenfalls. Das neue Steuerpaket verwirft die pauschale Alternative, berechnet Einkommensteuer, Familienkomponenten, Bedarfsleistungen und Rundfunkbefreiung neu und erhält den gemeinsamen Antragsrang. Die Einkommens- und Abgeltungsteuer werden gegeneinander verrechnet. Die Aufteilung auf Gebietskörperschaften folgt den Modellschlüsseln von #102. Die getrennte Beitragssensitivität für Kapital bleibt draußen. [PDF S. 40](https://cms.gruene.de/uploads/assets/Gruenes-Bundestagswahlprogramm-2025.pdf#page=40) sieht die Verwendung frei werdender Subventionsmittel für sozialen Ausgleich, Klima und Umwelt vor. Die Rechnung schreibt diese Mittel keinem zweiten Zweck gut. Bei der erweiterten Gewerbesteuerkürzung fehlen belastbare Gewinne nach Verlustverrechnung und regionaler Zuordnung.

**Die Linke.** [PDF S. 11–12](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=11) nennt 0,1 % je Finanztransaktion und schätzt jährlich 36 Mrd. €. Die Schätzung impliziert bei einfacher Zählung 36 Billionen € steuerbaren Umsatz. Wir zeigen sie als eigene Alternative. [S. 25](https://www.die-linke.de/fileadmin/user_upload/Wahlprogramm_Langfassung_Linke-BTW25_01.pdf#page=25) nennt die Steuer im Zusammenhang mit internationaler Gerechtigkeit erneut. Es erfolgt keine zweite Buchung. Eine feste Bindungsquote ist für den Ausschnitt nicht bestimmbar. Die 17 Mrd. € zur Erbschaftsteuer werden wegen Stundung, möglicher Sachleistungen und offener Zahlungsprofile separat ausgewiesen. Für 18 Mrd. € zur Gewerbesteuer fehlen die Abgrenzung von Anrechnung und Binnenzahlungen. Die 42 Mrd. € im Kontext der Unternehmensbesteuerung dürfen nicht pauschal zur bereits simulierten Erhöhung der Körperschaftsteuer addiert werden.

**SPD.** [PDF S. 19](https://www.spd.de/fileadmin/Dokumente/Beschluesse/Programm/2025_SPD_Regierungsprogramm.pdf#page=19) sieht eine möglichst europäisch abgestimmte Finanztransaktionssteuer vor. Das Modell unterstellt für die Probe dieselbe Basis und denselben Satz wie beim BSW. Die Tarifbesteuerung von Kapital ist im bisherigen Lauf enthalten. Für die zusätzliche Vermögensteuer und die Mindestbesteuerung bei der Übertragung großer Betriebsvermögen fehlen belastbare Tarife und Zeitprofile. Die 100 Mrd. € Startkapital des [Deutschlandfonds, S. 8](https://www.spd.de/fileadmin/Dokumente/Beschluesse/Programm/2025_SPD_Regierungsprogramm.pdf#page=8) ergeben keine jährliche Deckung.

## Öffentliche Eingaben und Gegenkonten

### Personal und Zuschüsse

Der [Bundeshaushaltsplan 2025, Soll, CSV](https://www.bundeshaushalt.de/static/daten/2025/soll/HH_2025.csv) liefert Ausgabenansätze, keine beobachteten Einsparungen. [35 Titel mit Kapitel, Seite und Ressort](titel.csv) enthalten Beträge in Tausend Euro. Der [Extraktor](titel.py) prüft den Dateistand per Prüfsumme. Mit der heruntergeladenen Datei ist ein separater Abgleich möglich.

```sh
python3 -B -m forschung.simulation.deckung.titel HH_2025.csv
```

* Für die Union zählen 1,784929 Mrd. € zivile Bezüge und Entgelte in Kapiteln mit der Bezeichnung Bundesministerium sowie 0,190099 Mrd. € in 0212. Titel 42201 und 42801, im Auswärtigen Amt nur Inland 42211 und 42811. Kanzleramt, Soldatenbezüge und nachgeordnete Behörden bleiben außen vor.
* Bei der FDP bleiben zusätzlich die Kapitel 0612 und 1412 sowie der Bundestag außen vor. Die enge Auswahl von 1,478763 Mrd. € vermeidet unsichere Sicherheitsbereiche und erfasst nur einen Teil der Bundesverwaltung.
* Modellpfad 2026–2029 mit 25, 50, 75 und 100 % des Zielabbaus. Die sofortige Umsetzung ist eine Gegenprobe. 60 % der entfallenden Bruttobezüge gehen als Nettoeinkommen verloren, angelehnt an den Lohnkanal. 40 % mindern den Steuer- und Beitragsrückfluss nach dessen Schlüsseln. Die Belastung wird proportional zu modellierten Löhnen verteilt, weil die Verwaltungstätigkeit fehlt. Das ist eine rechnerische Zuordnung. Sie misst weder die individuelle Entlassungswahrscheinlichkeit noch den Wert entfallender Leistungen. Im Ersatzarbeitstest übernimmt die private Wirtschaft die volle Lohnzahlung. Übergangskosten, Pensionen, Leistungsausfälle und zusätzliche Transferansprüche aus Jobverlust sind offen.

### Finanztransaktionen

Die [Deutsche Börse, Jahresstatistik 2025](https://www.deutsche-boerse.com/dbg-de/media/news-stories/media-releases/Deutsche-B-rse-Kassamarkt-Jahresstatistik-2025-und-Umsatzzahlen-Dezember-4881842) weist für Xetra und Frankfurt 1.755,67 Mrd. € aus, davon 1.377,73 Mrd. € Aktien. Handelsplatz und steuerlicher Wohnsitz sind verschiedene Abgrenzungen. Ab 2026 wird der Jahresumsatz konstant gehalten und einmal mit 0,1 % belastet. Die Einnahme wird für die Rechnung dem Bund zugeordnet. Marktverlagerung, Befreiungen, ein vorgezogener Handel und internationale Aufteilung können das Ergebnis erheblich verändern. Das ist weder eine Unter- noch eine Obergrenze des tatsächlichen Aufkommens.

Zunächst tragen Finanzdienstleister die volle Last. Im alternativen Fall wird sie nach positiven Kapitalerträgen auf Familien verteilt. Die Erträge ersetzen mangels Transaktionsdaten das unbekannte Handelsvolumen je Haushalt. Halber und geviertelter Umsatz sowie für BSW und SPD der halbe Satz werden getrennt geprüft. Das sind isolierte Sensitivitäten. Der zweite Test für die Linke nutzt den Parteiwert anstelle des Kassamarkts. Die Wahl der Inzidenz berührt den Saldo in dieser statischen Rechnung nicht.

## Rechenreihenfolge und Grenzen

1. Gleiche 5.243 Profile, Gewichte, Vermögenszuordnung und Ausgangsgruppen wie #102. Bei der neuen Steuervariante werden zusätzliche Bezugsschwellen in die gemeinsame Fallteilung aufgenommen. Der Vergleich prüft alle 2.912 alten Gruppenmittel sowie die öffentlichen Konten auf der neuen Teilung.
2. Zu jeder neuen Einnahme oder Ausgabenkürzung steht ein Gegenkonto bei Haushalten, Betrieben oder im Ausland. [konten.csv](ergebnisse/konten.csv) zeigt ausschließlich die Differenzen zu den [bisherigen Konten](../finanzierung/ergebnisse/konten.csv). Einnahmen und Ausgabensenkungen sind für den Staat positiv. Die fünf öffentlichen Teilkonten folgen Modellannahmen vor internem Ausgleich. Sie bestimmen keinen tatsächlichen föderalen Finanzausgleich.
3. Der Primärsaldo erhält genau einmal den zusätzlichen Nettobeitrag. Die Restlücke ist das Maximum aus null und Zins minus neuem Primärsaldo. Darauf greifen die vier Finanzierungswege aus #102 mit Kappung der individuellen Umlagen. Jahresüberschüsse mindern die Zusatzschuld oder bilden Guthaben. Zinsen folgen dem Vorjahresstand. Der Ausgangslauf und die neue Rechnung haben getrennte Schuldenpfade. Der umstrittene ifo-Abgrenzungsrest wird nicht als Einnahme verwendet.
4. Geldbeträge in Mrd. € auf den Sektorkonten, in Jahres-Euro bei Gruppenmitteln, konstante Modellpreise von 2025. In den Jahresdateien bezeichnet der Saldo den Zustand nach Umlage. Der Kreditweg lässt die Lücke stehen. Negative Schuld ist Guthaben. Weder eine allgemeine Umlage noch ein Kredit wird einer Partei als tatsächlicher Plan zugeschrieben.
5. Die Gegenprobe mit der historischen Inventur hält deren Werte fest und ersetzt nur die jüngere Vergleichsrechnung. Die Modellstände unterscheiden sich in mehreren Dimensionen. Die Zählung beantwortet eine Robustheitsfrage. Sie identifiziert keinen kausalen Effekt.

Ohne belastbare Zeitprofile und Verteilungsdaten bleibt offen, wie viel der modellierten Bruttobeträge verfügbar ist. Die Rechnung enthält weder eine verfassungsrechtliche Kreditprüfung noch dynamische Wachstumsgewinne, einen vollständigen Abgleich des Haushaltsrechts oder eine unabhängige fachliche Freigabe. Die frühere Haushaltskalibrierung und Q.4 bleiben eingefroren.
