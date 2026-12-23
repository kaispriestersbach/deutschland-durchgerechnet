# Verknüpfung von #81 und #82

[Ergebnisse](Lebenskonten.md) · [Steuerbrücke](steuerbruecke.py) · [Vermögensfortschreibung](kapitalpfad.py) · [Zusammenführung](lebenskonten.py) · [Prüfungen](../../test_lebenskonten.py)

## Umfang und Vergleich

Wir ergänzen die [Verteilung von Rente und Pflege](Vermoegen-Methode.md) um den vollständigen **direkten Programmlauf** aus [#81 mit 20.100 Profilen](../steuer/spitze/Methode.md) auf dem Stand von #104. Es gelten die [Regeln und Quellen](../steuer/Methode.md) und die [modellierte Leistungsinanspruchnahme](../steuer/bezug/Methode.md). Der separate vierte Steuerlauf in #110 und dessen abweichende Bevölkerung sind nicht eingemischt. Die gemeinsame Gesamtbilanz bleibt unverändert. Konsumsteuern, Preise, Unternehmenssteuern und sonstige Politikfelder aus anderen Simulationsteilen sind außerhalb dieser Rechnung.

Die Referenz hat dieselbe Ausgangsposition, dasselbe Erbe und dieselbe Rendite wie die jeweilige Reform. Geldströme sind reale Euro von 2025 pro Person, als Erwartungswerte ab 2026 bei einer jährlichen realen Diskontierung von 2 Prozent auf Ende 2025 bzw. das spätere Geburtsjahr. Überleben bis Alter 110 und die Projektion bis 2220 folgen der [Jahrgangsrechnung](Generationen-Methode.md). Die Ergebnisse für die Geburtsjahrgänge 1925–2110 werden mit jedem Jahr nach 2070 stärker durch eigene Fortschreibungen geprägt.

## Vom Steuerfall zur Person

Der [Steueranschluss](ergebnisse/steueranschluss.csv) enthält für sieben Parteien, zwei Phasen und sechs Ränge die gewichteten Mittel vor der Fortschreibung. Ausgangspunkt sind alle gemeinsamen Fälle vor der Reform. Die Berechnung integriert die Antragswahrscheinlichkeiten mit demselben Rang in beiden Rechtsständen. Die vollständige Veränderung der Einheit einschließlich Leistungen für Kinder wird gleich unter den Erwachsenen aufgeteilt. Die Kinder erhalten keinen zweiten Anteil. Wie im vorherigen Lauf werden gleiche Vermögenswerte proportional an Ranggrenzen geteilt.

| Posten im Lebenssaldo | Inhalt der jährlichen Rechnung |
|---|---|
| steuern | Einkommensteuer, Abgeltungsteuer, Solidaritätszuschlag und Steuergutschrift |
| transfers | Kindergeld, Unterhaltsvorschuss, Bürgergeld, Grundsicherung, Wohngeld, Kinderzuschlag und Rundfunkbeitrag |
| sv | Veränderung der persönlichen Sozialbeiträge vor Bereinigung |
| bereinigung | Rücknahme bereits in #82 behandelter Beiträge |
| rente_pflege | Bisheriger Saldo einschließlich geänderter Verdienste, laufender Finanzierung und Schuldendienst |
| rentenfolge | Zusätzliche Steuern und veränderte Ansprüche auf die Rentenänderung |
| erbschaft | Unterschied der Zahlungen einschließlich Ausgleich offener Ansprüche beim Tod |
| ertrag, kapitalfolge | Differenz der Bruttoerträge neuer Anlagen sowie der dadurch und durch neue Rücklagen ausgelösten Abgaben und Transfers |
| abgabe | Vermögensabgabe auf alten und neuen Bestand |
| finanzierung | Zusätzliche Umlage oder Rückgabe des jährlichen Überschusses |

Alle Posten haben das Vorzeichen aus Sicht des Haushalts. Ihre Summe ergibt den Saldo. Arbeitgeberbeiträge gehen separat in die Finanzierung ein. Die Kontrollrechnung multipliziert jedes Gruppenmittel mit seiner Personenzahl. Alle zwölf Felder und die Arbeitgeberbeiträge ergeben wieder die [Ausgangswerte von #81](../steuer/spitze/ergebnisse/vergleich.csv) bei Umrechnung auf die 49,108 Millionen Einheiten. Die Bestandsabgabe schließt gesondert an die [bisherigen Abgaben](../steuer/spitze/ergebnisse/abgabe.csv) an.

Beim Übergang in die Jahresrechnung gelten die beiden Profile mit und ohne Rentenbezug und der Phasenmix aus #82. Die Regeln gelten ab 20 Jahren. Die Beiträge für Kinder und Leistungen an Eltern sind daher über das Erwachsenenprofil gemittelt. Es fehlen beobachtete Geburten-, Partnerschafts- und Erwerbsverläufe. Unter 20 bleibt der bereits erfasste Anteil aus #82 erhalten. Die auf heutige Erwachsene geschätzten Effekte und Schwellen der laufenden Einkommen wachsen mit dem realen Referenzlohn ab einem Ausgangswert von 50.500 Euro, nach 2070 jährlich mit 1,03 / 1,02. Die Altersgewichte stammen aus #82. Deshalb weicht das Jahr 2026 von den statischen Kontrollsummen des Jahres 2025 ab.

### Sozialbeiträge und Renten

Der #81-Lauf enthält bei der Linken bereits die Verdoppelung der Rentenbeitragsgrenze und zusätzliche Pflegebeiträge auf hohe Einkommen und Kapital. Diese Teile behandelt #82 mit eigenen Ansprüchen und einer eigenen Finanzierung. Wir entfernen aus dem #81-Beitrag die 9,3 Prozent je Seite zwischen alter und doppelter Rentengrenze, auf Arbeitnehmerseite ohne Zuverdienst von Rentnern. Dazu kommt der Pflegeanteil auf die zusätzliche Basis über 66.150 Euro bzw. die neu einbezogenen Kapitalerträge. Bei freiwillig versicherten Selbstständigen ersetzen wir den gesamten Unterschied des Pflegeanteils aus der geänderten Grenze, einschließlich möglicher Absenkungen unter der bisherigen Mindestbasis. Der private Satz hängt unter anderem von Kindern und Rentenbezug ab. Kranken- und Arbeitslosenversicherung bleiben erhalten. Im Ausgangsquerschnitt sind das rund 31,55 Mrd. Euro privat und 17,54 Mrd. Euro auf Arbeitgeberseite.

Diese Trennung ist eine Modellentscheidung. Indirekte Änderungen von Vorsorgeabzug und Leistungsansprüchen aus der ursprünglichen Veranlagung bleiben erhalten. Änderungen des Beitragssatzes in #82 und Änderungen der Bemessungsgrundlage in #81 werden bei den übrigen Parteien als getrennt behandelt. Eine neue personengenaue Veranlagung aller Versicherungszweige fehlt. Die Verdienstdifferenz aus #82 ist bereits netto. Für die Rente rechnen wir den dortigen Pauschalabzug von 12,15 Prozent zur Ermittlung der Bruttoänderung zurück und übernehmen aus der erneuten Berechnung nur Steuern und Transfers.

## Sparen, Kapital und Erben

Das **neue Anlagekonto** beginnt 2026 oder beim späteren Erreichen von Alter 20 mit null. Es ergänzt die mit #81 angesetzten Ausgangsbestände. Die Erträge der Ausgangsanlagen sind schon im Ausgangsnetto und im Steuervergleich enthalten. Sie erhalten keine weitere pauschale Verzinsung. Die Zuordnung zum Ausgangsrang bleibt bestehen. Ein späterer Erbe wechselt daher die Vergleichsgruppe nicht.

| Rang | Sparquote bis einschließlich 66 | Wahrscheinlichkeit 50.000 € | Wahrscheinlichkeit 600.000 € |
|---|---:|---:|---:|
| 0–20 % | 1 % | 10 % | 0,5 % |
| 20–40 % | 4 % | 15 % | 1 % |
| 40–60 % | 7 % | 20 % | 2 % |
| 60–80 % | 10 % | 25 % | 4 % |
| 80–90 % | 13 % | 30 % | 8 % |
| 90–100 % | 18 % | 35 % | 15 % |

**Alle Quoten und das Erbalter 55 sind Annahmen.** Der [DIW-Wochenbericht auf SOEP-Basis](https://www.diw.de/de/diw_01.c.809938.de/erbschaften_machen_vor_allem_vermoegende_noch_reicher.html) motiviert eine Konzentration zugunsten Vermögender. Er belegt keine dieser konkreten Quoten. Der Rest je Zeile hat keinen neuen Erbfall. Für 1970 und früher Geborene liegt das Ereignis bereits vor Beginn der Rechnung. Ihre Erbspalten bleiben leer. Dasselbe gilt für bereits vergangene Bestandsstichtage. Es gibt keine zweite Erbschaft, keine Schenkung und keine Rückkopplung von einem konkreten Erblasser auf einen Empfänger.

- **Jahresanfang.** Das neue Guthaben bringt im Hauptlauf 2 Prozent reale Bruttorendite, alternativ 0 oder 4 Prozent. Wir rechnen Kapitalerträge, Einkommensteuer, Günstigerprüfung, Sozialbeiträge und Vermögensprüfung neu. Der private Anlageertrag hat keinen staatlichen Gegenposten. Nur die veränderten Abgaben und Ansprüche verändern die Finanzierung.
- **Bestandsabgabe.** Die [#81-Tarife](../steuer/spitze/abgabe.py) für BSW und Linke greifen auf den Bestand zu Jahresbeginn zu. In jeder Ranggruppe bleiben die 16 ursprünglichen Vermögenspunkte und die Mischung mit Betriebsvermögen erhalten. Das zusätzliche Guthaben je Erwachsenem wird mit der Zahl der Erwachsenen auf die Einheit umgerechnet, als Privatvermögen ergänzt und nach Anwendung des Tarifs wieder geteilt. Die Normierung auf 40,683 Mio. Haushalte bleibt bestehen. Für die anderen fünf Programme fehlt im Hauptlauf von #81 ein quantifizierter Bestandstarif. Null bedeutet hier keine angesetzte Abgabe.
- **Jahresende.** Wir sparen die angegebene Quote des laufenden Nettoeinkommens einschließlich neuer Erträge und nach Finanzierung. Ab Alter 67 wird der laufende Überschuss verbraucht. Fehlbeträge würden aus Rücklagen bezahlt. Ein ungedeckter Fehlbetrag bricht die Rechnung ab. Dazu kommt genau einmal das Bruttoerbe abzüglich der jeweils fälligen Steuer. Die Erträge daraus beginnen im Folgejahr. Der Bestand mit 67 oder 80 ist bedingt auf das Erreichen des Alters, in Euro von 2025 ohne Abzinsung und abzüglich offener Erbschaftsteuer. Das neue Guthaben ist kein zweiter Einkommenszufluss.
- **Tarife.** Die [R2-Erbtests](../../programmauftrag/r2/Methode.md) modellieren einen Erwerb durch ein Kind ohne frühere Übertragung. Die Referenz verwendet den [Freibetrag nach § 16 ErbStG](https://www.gesetze-im-internet.de/erbstg_1974/__16.html) und den [Tarif nach § 19](https://www.gesetze-im-internet.de/erbstg_1974/__19.html). Im gesonderten Betriebsfall wird die Begünstigung nach [§ 13a](https://www.gesetze-im-internet.de/erbstg_1974/__13a.html) vereinfacht angesetzt. Freibeträge und Bestandsgrenzen sind real konstant. Die 20 Raten der Linken beginnen sofort. Stirbt der Empfänger, gleicht der Nachlass die offene Forderung aus. Der erwartete Ausgleich wird nach der Sterbetafel gewichtet, der überlebende Pfad führt die Restschuld weiter.

## Näherung für wechselnde Ansprüche

Die Ausgangswerte beruhen auf allen Profilen. Für die jährlichen Zusatzwirkungen verwenden wir [Stützstellen](ergebnisse/zusatzkurven.csv). Je Phase und Vermögensgruppe wählen wir nach Brutto sortiert die Mittelpunkte von 48 gleich schweren Abschnitten aus. Bei diesen Fällen erhöhen wir den liquiden Bestand und den Kapitalertrag einer erwachsenen Person und rechnen mit den unveränderten #81-Funktionen erneut. Wir interpolieren die mittlere Abweichung vom jeweiligen Ausgangsfall zwischen 20 Beständen bis zehn Millionen Euro. Geänderte Bruttorenten werden mit elf Punkten auf Rentenfällen gesondert geprüft. Bei Rückgängen bleibt mindestens ein Cent Rente. Die Kurven für Kapital und Rente werden addiert. Wechselwirkungen beider gleichzeitiger Änderungen, individuelle Sprünge an Freigrenzen und die tatsächliche Streuung der Sparbeträge fehlen. Die Bestandsabgabe nutzt alle Ausgangsgewichte.

## Wer finanziert die Veränderung?

Der bisherige Finanzierungsmix für Rente und Pflege einschließlich der Tilgung ab 2071 bleibt erhalten. Der neue Block wird in jedem Kalenderjahr vollständig geschlossen. Für alle Altersjahre ab 20 einschließlich der für den Finanzierungskreis erforderlichen Geburten außerhalb der Berichtsspanne gilt in der [Jahrestabelle](ergebnisse/steuerfinanzierung.csv) bis auf Rundung

    umlage_mrd = haushalte_mrd − beitrag_ag_mrd

Das Haushaltskonto umfasst die zusätzlichen fiskalischen Vorteile vor Umlage, einschließlich der Rückwirkungen von Steuern, Transfers, Bestands- und Erbschaftsteuer. Private Bruttoerträge und die Erbsumme selbst fehlen darin bewusst. Ein höherer Arbeitgeberbeitrag senkt die Lücke. Wir verteilen sie proportional zum positiven Ausgangsnetto, alternativ gleich pro Kopf, und geben Überschüsse spiegelbildlich zurück. Die Spalte `satz` ist im Hauptlauf eine Quote und in der Kopfvariante ein Eurobetrag. Die Umlage beeinflusst die Ersparnis desselben Jahres und damit spätere Einnahmen. Die Rechnung unterstellt keine neuen Kredite für diesen Block, keine Kürzung anderer Ausgaben und keine Rückwirkung der Umlage auf aktuelle Transferansprüche. Geldpolitik, Preise, Verhaltensänderungen und Entlastungen über weitere Programmpunkte bleiben offen.

## Reproduktion

Aus dem Projektstamm in dieser Reihenfolge jeweils einzeln starten. Die ersten beiden Befehle kontrollieren die Voraussetzungen, die nächsten beiden die neue Rechnung. Alle Prüfungen laufen ohne Download.

```sh
python3 -B -m forschung.simulation.steuer.spitze.pruefen
python3 -B -m forschung.simulation.alter.pruefen
python3 -B -m forschung.simulation.alter.lebenskonten
python3 -B -m forschung.simulation.alter.stuetzprobe
python3 -B -m unittest forschung.test_lebenskonten
```

`--schreiben` erneuert die jeweiligen Tabellen. `lebenskonten --aus-tabellen` überspringt die Neuberechnung der Steuerfälle und nutzt die gespeicherten Gruppen und Kurven. Die [Stützprobe](ergebnisse/stuetzprobe.csv) verdoppelt für den Hauptlauf die Fallzahl auf 96 je Phase und Rang. Der Vergleich prüft numerische Empfindlichkeit. Die fachliche Validierung anhand verbundener Einkommens-, Vermögens-, Erbschafts- und Bezugsverläufe steht aus.
