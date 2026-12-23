# Verteilung der Finanzierung auf Haushalte, Betriebe und Kredit

[Ergebnisse](Finanzierung.md) · [Daten zur Versorgung](Versorgung.md) · [Finanzierung](finanzlast.py) · [Haushalte](haushaltslast.py) · [Auswertung](rueckwirkung.py)

## Welche Frage sich beantworten lässt

Die Rechnung isoliert den Effekt der Bezahlung von Rente und Pflege auf das Geld, das privaten Haushalten verbleibt, auf die Arbeitskosten privater Arbeitgeber und auf den öffentlichen Kreditbedarf. Sie hält den individuellen Erwerbsstatus und das Leistungsniveau beim Vergleich der Finanzierungswege fest. In den öffentlichen Konten sind die Auswirkungen der jeweiligen Programme auf Erwerbstätigkeit, Rentenzahlungen und Pflegeleistungen bereits enthalten. Wir wenden weder ein zweites Mal die Parteitarife von #81 noch die übrigen Programmwirkungen von #80 an.

Die gemessene Einkommensänderung ist **ein Teil** der Änderung des verfügbaren Einkommens. Für eine vollständige Haushaltsbilanz fehlen personenbezogene Zuordnungen von Pflegebedürftigkeit, Ersparnis bei Heimkosten, Ansprüchen aus der Erwerbsbiografie, privaten Vorsorgeverträgen und künftigen Steuer- und Transferregeln. Wir machen keine Annahme, dass zusätzliche Rentenansprüche wertlos wären. Die [gesonderte Bewertung der späteren Zahlungen](Langfrist.md) beantwortet eine andere Frage. Bei Selbstständigen geht es um das verfügbare Einkommen vor freiwilligem Sparen. Bei Betrieben geht es um den Preis einer gegebenen Lohnsumme ohne Beschäftigungs-, Produktivitäts- oder Absatzreaktion.

## Schritt 1 · Direkte Änderungen ohne erneute Finanzierung

Ausgangspunkt ist die [jährliche Konsolidierung](konsolidierung.py) von Rentenkasse, Pflegekasse und öffentlichen Arbeitgebern im Hauptlauf 2026–2070. Die finanzierungswirksame Primärlücke ist das Negative der Entlastung. Derselbe öffentliche Saldo gilt zunächst für alle Wege. Folgende Beträge sind darin schon enthalten und werden zusätzlich nur auf der privaten Gegenseite ausgewiesen.

- Für neu einbezogene Selbstständige gilt das modellierte Beitragsentgelt von 80 % des Durchschnittsentgelts mal neue Personen mal Beitragssatz. Wir setzen den vollen Beitrag bei den Selbstständigen an. Angerechnete private Beiträge bleiben offen. Beim Beamtenwechsel kompensiert der öffentliche Arbeitgeber im Hauptlauf den Arbeitnehmeranteil vollständig. Für Beamte beträgt die direkte Nettoänderung aus diesem Wechsel damit null. Die Gegenproben ohne Ausgleich finden sich im [vorgelagerten Modell](Langfrist.md).
- Bei der verdoppelten RV-Grenze der Linken zahlen Arbeitnehmer und Arbeitgeber je die Hälfte auf die zusätzliche Bemessungsgrundlage. Zehn Prozent der Arbeitgeberseite sind schon bei den Dienstherren gebucht. Die Auszahlung des Arbeitgeberbeitrags an weiterarbeitende Rentner bei SPD und Grünen erhöht ihr Einkommen bei unveränderten Arbeitgeberkosten.
- In der Pflege ziehen wir vom tatsächlichen Beitragsaufkommen im jeweiligen Lauf das Aufkommen ab, das auf identische Einkommen und Renten bei unveränderter Finanzierungsregel entfiele. Dadurch wird der Mengen- und Leistungseffekt isoliert. Der BSW-Steueranteil senkt die Beiträge. Auf private Arbeitgeber entfallen neun Zehntel der Arbeitgeberentlastung auf die fortgeschriebenen 43,21 Milliarden Euro Beiträge abhängig Beschäftigter aus der [SPV-Finanzstatistik 2025](https://www.bundesgesundheitsministerium.de/fileadmin/Dateien/3_Downloads/Statistiken/Pflegeversicherung/Finanzentwicklung/03-Finanzentwicklung-der-sozialen-Pflegeversicherung__2025.pdf#page=3). Die übrige Differenz wird Haushalten zugeordnet. Die Mehreinnahmen bei SPD, Grünen und Linken rechnen wir gemäß der bisherigen Nettoannahme der privaten Seite ohne zusätzlichen Arbeitgeberanteil zu. Gerade beim Ausgleich mit Privatversicherten ist ungewiss, welcher Teil tatsächlich die Prämien verändert.
- Bei AfD und FDP entsteht in dieser Auswahl kein direkter Beitragsunterschied bei gleichem Arbeitsplatz. Ein geringeres Beitragsaufkommen aufgrund von weniger Beschäftigten oder durch Umleitung in den Fonds beeinflusst den Restbedarf. Der gezahlte Beitrag eines unverändert Beschäftigten wird deshalb nicht ein zweites Mal erhöht.

## Schritt 2 · Wer deckt den Rest?

Die gemeinsame Finanzierung ist ein Vergleichsexperiment. Keine der nachfolgenden Quoten wird den Parteien als eigene Festlegung zugeschrieben. Das Modell unterscheidet den Zuschuss an die Sozialkasse von der anschließenden Beschaffung dieser Mittel beim Staat. Auch ein programmatischer Steuerzuschuss an die Pflegekasse kann daher im öffentlichen Gesamthaushalt zu zusätzlichem Kreditbedarf führen.

| Weg in den Dateien | Netto-Umlage | Lohnabgabe | Kredit | Abweichung vom Hauptlauf |
|---|---:|---:|---:|---|
| mix | 25 % | 25 % | 50 % | Gemeinsamer Vergleich |
| wie_80 | 50 % | 0 % | 50 % | Aufteilung wie bei #80 |
| umlage | 100 % | 0 % | 0 % | Nur auf positives Netto |
| lohn | 0 % | 100 % | 0 % | Nur bei Beschäftigung |
| kredit | 0 % | 0 % | 100 % | Vollständige Kreditfinanzierung der Lücke |
| halb_weiter | 25 % | 25 % | 50 % | Hälfte der betrieblichen Kostenänderung über Löhne |
| abzug | 25 % | 25 % | 50 % | Steuerliche Rückwirkung |
| zins_null | 25 % | 25 % | 50 % | 0 % Realzins |
| zins_drei | 25 % | 25 % | 50 % | 3 % Realzins |

Die Netto-Umlage ist eine proportionale Abgabe auf positives verfügbares Ausgangseinkommen. Die Lohnabgabe ist ein zweckgebundener Aufschlag ohne neue Rentenpunkte. Pro Euro Arbeitnehmerbeitrag kommen 90 Cent privater Arbeitgeberbeitrag und zehn Cent aus den öffentlichen Haushalten. Der letzte Posten ist intern. Für einen Euro Nettodeckung zahlen Arbeitnehmer daher 1/1,9 und private Arbeitgeber 0,9/1,9 Euro. Die paritätische Teilung ist eine Annahme für den Aufschlag. Individuelle Kinderstaffeln und Besonderheiten des [regulären Pflegebeitrags](https://www.bundesgesundheitsministerium.de/presse/pressemitteilungen/bundesrat-billigt-stabilisierung-der-pflegefinanzen) werden damit nicht neu berechnet.

Im Hauptlauf bleiben Bruttolöhne und die steuerliche Behandlung unverändert. Bei hälftiger Weitergabe ordnen wir die Hälfte der gesamten Änderung privater Arbeitgeberkosten spiegelbildlich den Arbeitnehmern zu. Bei Entlastung bedeutet dies höhere Löhne. Diese Probe setzt eine Eins-zu-eins-Wirkung auf den Auszahlungsbetrag voraus. In der separaten Steuerprobe mindern private Zusatzbeiträge die Steuereinnahmen pauschal um 20 %, betriebliche Zusatzkosten um 25 %. Bei einer Entlastung kehrt sich der Effekt um. Das sind angenommene effektive Sätze. Die allgemeine Umlage bleibt ohne Abzug. Wir lösen den zusätzlichen Finanzierungsbedarf und die Steuerwirkung gleichzeitig, denn auch die Lohnabgabe senkt in dieser Variante wieder das Steueraufkommen. Transfers werden nicht neu veranlagt.

## Schritt 3 · Wer ist im Haushalt betroffen?

Wir übernehmen die 5.243 [synthetischen Profile](../steuer/bestand.py) von #80. Die 7.079 Teilfälle ergeben sich ausschließlich aus den Referenzgrenzen für Bezug und Einkommen. Zusätzliche Trennungen für Vermögensteuern und Reformansprüche aus der [anderen Rechnung](../finanzierung/Methode.md) entfallen. Ausgangseinkommen, Haushaltsmerkmale und Dezilzuordnung nach bedarfsgewichtetem Einkommen beruhen auf dem unveränderten Referenzlauf. Ein Haushalt bezeichnet hier eine Kernfamilie oder eine alleinlebende Person.

Für 2035, 2045 und 2070 verändern wir die Gewichte derselben Familien gemeinsam für alle Parteien. Drei Randsummen werden iterativ angepasst. Die Personenzahl folgt der mittleren [Destatis-Vorausberechnung](https://service.destatis.de/bevoelkerungspyramide/), die Zahl der Lohn- oder Gewinnbeziehenden dem Erwerbsindex des Rentenmodells und die Zahl der Rentenbeziehenden der Veränderung der Bevölkerung ab 65. Das Ausgangsnetto wächst vereinfacht mit dem realen Durchschnittslohn. Die Dezile bleiben Gruppen des Jahres 2025. Sie enthalten nach Neugewichtung unterschiedlich viele Personen. Der Gegenwert im Feld `statisch` verwendet die Ausgangsgewichte unverändert. Wanderungsunterschiede ändern den Finanzbedarf, die Verteilung erfolgt auf derselben Bevölkerung. Die Fortschreibung ist kein Haushaltspanel.

Jede zu verteilende Milliarde wird gewichtet nach dem jeweiligen Merkmal aufgeteilt. Bewertet werden erwartete Gruppenlasten. Die ursprünglichen Profile kennzeichnen weder den bisherigen Versicherungsvertrag noch den öffentlichen Arbeitgeber. Die Schlüssel arbeiten mit [Grenzen des Basisjahres](https://www.bundesregierung.de/breg-de/aktuelles/beitragsgemessungsgrenzen-2386514) relativ zur Lohnskala. Diese Schlüssel legen die Verteilung fest, die Gesamtbeträge stammen aus den jeweiligen Jahreskonten.

| Zahlung | Verteilungsschlüssel |
|---|---|
| Allgemeine Umlage und zusätzlicher privater Pflegeausgleich SPD | Positives Ausgangsnetto |
| Lohnabgabe und entsprechende Weitergabe | Arbeitsentgelt über der Minijobgrenze, gedeckelt bei 96.600 Euro pro Person |
| Neue RV-Beiträge Selbstständiger | Gewinn bis 96.600 Euro pro Person |
| Anhebung der RV-Grenze | Lohnanteil zwischen 96.600 und 193.200 Euro |
| Auszahlung bei Weiterarbeit | Lohn über der Minijobgrenze bei gleichzeitigem Rentenbezug derselben Person |
| Pflegeentlastung BSW | Halbes berücksichtigtes Arbeitsentgelt sowie Gewinn und Rente, jeweils bis 66.150 Euro |
| Zusätzliche Pflegefinanzierung Grüne | Kapitalerträge |
| Zusätzliche Pflegefinanzierung Linke | Kapitalerträge sowie Lohn, Gewinn und Rente oberhalb von je 66.150 Euro |

Die Verteilung eines Gesamtbetrags auf eine Gruppe glättet Unterschiede zwischen neu erfassten und bereits versicherten Fällen. Das betrifft insbesondere Selbstständige. Die mittlere Belastung der Gruppe ist keine individuelle Beitragsrechnung. Bei den Arbeitskosten teilen wir durch 90 % der fortgeschriebenen Bruttolohnsumme des Basismodells von 2.032,072 Milliarden Euro. Die Kennzahl je 1.000 Euro ist ein Durchschnitt über die gesamte private Lohnsumme, kein Beitragssatz eines bestimmten Betriebs. Der unterstellte öffentliche Lohnanteil von 10 % ist bereits im [Arbeitgebervergleich](Versorgung.md) angelegt.

## Schritt 4 · Wie entsteht die Schuldenänderung?

Wir starten Ende 2025 mit null **Differenz** zur Referenz. Jedes Jahr kommen Primärlücke, Realzins auf den vorjährigen Unterschied und gegebenenfalls Steuerminderung zusammen. Nur eine positive Lücke wird aufgeteilt. Die Differenz nach Umlage und externen Lohnabgaben verändert die Schuld. Bei negativen Vorjahreswerten sinkt entsprechend der Zinsaufwand. Im Hauptlauf beträgt der reale Zins wie im [Basismodell](../modell.py) 1 %. Der Rechnungszins für Barwerte im vorigen Vergleich bleibt davon getrennt.

Die Schuldenreihe ist eine rechnerische Abweichung in konstanten Euro. Sie enthält weder den gesamtstaatlichen Referenzschuldenstand noch eine BIP-Prognose, eine Prüfung zulässiger Kreditgrenzen oder eine Bewertung zukünftiger Verbindlichkeiten als heutige Schulden. Zur Einordnung der Konsolidierung siehe [Bundesbank zur staatlichen Verschuldung](https://www.bundesbank.de/de/presse/pressemitteilungen/deutsche-staatsschulden-992718). Das Feld `abzueglich_fonds` ist eine separate Vermögensprobe bei voller Verfügbarkeit des Fonds und kein Maß der Bruttoschuld.

## Reproduktion

```sh
python3 -B -m forschung.simulation.alter.pruefen
python3 -B -m unittest forschung.test_finanzlast
```

Der erste Aufruf vergleicht 19 Ergebnistabellen einschließlich der [Generationenrechnung](Generationen-Methode.md) bytegenau. Mit `--schreiben` werden sie neu erstellt. Die [3.240 Jahreszeilen](ergebnisse/finanzwege.csv) enthalten alle Wege einschließlich der Referenz. `primaer`, `zins`, `bedarf`, `neu` und `schuld` sind Milliarden Euro. `netto` bezeichnet hier die gesamte private Einkommensänderung in Milliarden Euro, in den [504 Gruppenzeilen](ergebnisse/finanzgruppen.csv) den jährlichen Eurobetrag je Einheit. `mio` bezeichnet Millionen Einheiten. Die [216 Vergleichszeilen](ergebnisse/finanzvergleich.csv) enthalten beide Maße mit `mittel` als Eurobetrag. Positive Einkommenswerte bedeuten mehr verfügbares Geld, positive Firmen- und Schuldenwerte höhere Kosten und höhere Schulden. Die Prüfungen schließen alle Jahreskonten, Verteilungssummen und Tabellen des Berichts ein.
