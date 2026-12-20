# G7 · Wer wartet länger, wenn die Plätze gleich bleiben?

[Auftrag #45](https://github.com/kaispriestersbach/deutschland-durchgerechnet/issues/45) · [Plan](plan.json) · [Vergabe](modell.py) · [Prüfwerte](pruefwerte.json) · [Prüfer](pruefen.py) · [Gegenproben](../test_g7.py)

**G7.1 vom 20.12.2026.** In einem künstlichen Verbund warten die 20 Familien im Mittel 5,6 Monate bis zum Ende des zwölfmonatigen Beobachtungsfensters. Wer dafür einen Diensttausch braucht, wartet bei knappen Tauschmöglichkeiten je nach Regel im Mittel 10,4 oder 8,4 Monate. Die übrigen Haushalte warten entsprechend länger oder kürzer. Keine Variante ist empirisch validiert. Eine unabhängige fachliche Entscheidung steht aus.

## 1 · Technische Grundprobe

Der [P09-Vertrag](../../forschung/p09/vertrag.json) enthält 20 Zusagen für passende Betreuungsfenster. In der Basis bleibt der bisherige Platz von 7 bis 14 Uhr. Für den Bedarf von 8 bis 15 Uhr fehlen pro Kind an fünf Tagen jeweils 60 Minuten. Ein neues Fenster von 8 bis 15 Uhr schließt diese Lücke vollständig. Die Erweiterung kann frühestens bei Dienstantritt beginnen.

| Stichtage | Neue Dienstantritte im Ausbauort in Platzeinheiten | Nutzbare Plätze im Ort | Verbleibend im Nachbarort | Zuwachs im Verbund gegenüber Basis | Lücke im Ort je Kind und Woche |
|---|---:|---:|---:|---:|---:|
| Basis | 0 | 0 | 4 | 0 | 300 min |
| Januar 2026 | 8 | 8 | 4 | 8 | 180 min |
| Februar bis April 2026 | 0 | 8 | 4 | 8 | 180 min |
| Mai 2026 | 4 aus dem Nachbarort | 12 | 0 | 8 | 120 min |
| Juni 2026 bis Januar 2027 | 0 | 12 | 0 | 8 | 120 min |

Die Verlagerung hat vier Monate Vorlauf. Für die Zielwoche ab 06.07.2026 ergeben sich 12 × 300 = 3.600 gewonnene Kindminuten im Ort und 4 × 300 = 1.200 verlorene Kindminuten im Nachbarort. Damit bleiben **2.400 Kindminuten Entlastung pro Woche im Verbund**. Bei gleicher Nettoänderung verteilt sich die Betreuung anders als im Januar. Der Nenner des örtlichen K1-Mittels bleibt 20. Die Wochenwerte an den Monatsstichtagen dürfen nicht als Monatssummen addiert werden.

Für jeden Stichtag bekommt jedes Kind genau einen Zeitposten mit Ort und Kennung, einschließlich der unveränderten Kinder. Die unabhängige Mengenrechnung kontrolliert den Saldo. Doppelte Posten sperren den Lauf selbst dann, wenn ihr gemeinsamer Saldo zufällig null bleibt. Dieselbe Entlastung darf weder dem Betrieb nochmals gutgeschrieben noch in Arbeitszeit oder Freizeit umgedeutet werden.

## 2 · Modellbeschreibung nach ODD

Die sieben Elemente folgen [Grimm et al., Q41, Abbildung 1 und Abschnitt 1.4](https://www.jasss.org/23/2/7/7.pdf#page=2). Alle Regeln und Startwerte sind technische Festlegungen.

| Element | Festlegung |
|---|---|
| 1. Zweck und Prüfmuster | Eine einfache Warteschlange und eine interaktive Vergabe auf denselben Anmeldungen vergleichen. Keine Überbelegung, kein zweiter Platz pro Kind, gleicher externer Pfad, vollständige Zeitbilanz. Gesucht werden Unterschiede der tatsächlichen Zuteilung und Warteverteilung im Modell. |
| 2. Akteure, Zustand, Maßstab | Ein Haushalt je Kind 0–19, ein Betrieb mit Dienstplan, eine Vergabestelle und zwei Einrichtungen. Vier Kinder im Nachbarort verlieren gegebenenfalls ein Fenster. Monate T+0 bis T+12, wöchentliche Betreuungsminuten und ganze Plätze. Zustand sind Rang, Antrag, Tauschrecht, erstmalige Zuteilung und Bestände beider Orte. |
| 3. Ablauf | Zu Monatsbeginn Dienstantritte und Abgänge gemeinsam buchen. Bestehende Reservierungen erhalten. Noch offene Anträge in fester Reihenfolge anbieten. Betrieb entscheidet gegebenenfalls über Tausch. Haushalt nimmt bei passender Zeit und gesicherter Abholung an. Bei Ablehnung bleibt der Antrag offen und die Einrichtung bietet denselben Platz weiter an. |
| 4. Entscheidungslogik und Interaktion | Alle wünschen dasselbe Fenster. Familien 0–9 können direkt abholen. Familien 10–19 benötigen vorher eine betriebliche Freigabe zur Verlegung eines Dienstes. Der Betrieb kennt freie Tauschrechte und den aktuellen Antrag. Die Einrichtung kennt Kapazität, Rang und Annahme. Der Haushalt kennt seinen Bedarf und die Tauschzusage. Es gibt keine spätere Abwanderung, Preisreaktion, strategische Falschangabe oder Lernregel. Haushalte konkurrieren um zwei knappe Ressourcen. |
| 5. Initialisierung | Alle 20 Anträge liegen zu T vor. Die Kennung bezeichnet die angenommene Eingangsreihenfolge innerhalb desselben Monats. Kein neuer Platz ist reserviert. Die beiden P09-Arme und alle Regeln verwenden dieselbe Gruppe und denselben Kalender. Für die Losvarianten mischt ein lokaler Python-Zufallsgenerator mit Startwert 37 einmal vor T die Liste der gleich priorisierten Anträge. |
| 6. Eingaben | Aus [P09](../../forschung/p09/README.md) kommen Zusagen, Fenster, Bedarf und Dienstantritte. Der [G7-Plan](plan.json) enthält Gruppen, Tauschgrenzen und Startwerte. [G1](../g1/README.md) liefert W2 konstant und W2 mit Bruch. Für 2026 und 2027 sind die Außenwerte identisch. Der Bruch 2030 liegt außerhalb des Fensters. Keine wirtschaftliche Kopplung oder Hochrechnung. |
| 7. Teilregeln und Ende | Je Monat höchstens ein Angebot pro offenem Antrag. Ein Tauschrecht trägt dauerhaft genau einen Spätdiensthaushalt. Es endet keine Reservierung. Die Runde endet bei ausgeschöpfter Kapazität oder nach dem letzten Antrag. Nach T+12 bleibt der Zugang der noch Wartenden unbekannt. Die angebotenen Zeitfenster und Dienstentscheidungen sind Annahmen, die Teilnahme am Kitaalltag ist unbeobachtet. |

Der Bedarf bleibt bei einem Tausch unverändert. Damit isoliert die Probe, ob eine vorgesehene Abholung organisatorisch möglich ist. Sie modelliert weder die Arbeitszeit der Beschäftigten noch die Wirkung eines geänderten Arbeitsplans auf den Betreuungsbedarf. Für eine solche Rückkopplung wären neue Daten und eine gemeinsame Zeitbilanz erforderlich.

## 3 · Welche Regel macht den Unterschied?

In der Grundprobe reichen zehn Tauschrechte für alle zehn betroffenen Haushalte. Die Warteschlange bedient zuerst 0–7, ab Mai zusätzlich 8–11. Das Los bedient zuerst 13, 18, 0, 15, 9, 3, 5 und 6, ab Mai zusätzlich 4, 14, 10 und 17. Alle 13 Monatsstände stimmen einschließlich der Kennungen mit der einfachen bzw. der ODD-Variante aus P09 überein.

In der **Knappheitsprobe** sind drei Tauschrechte verfügbar. Familie, Betrieb und Einrichtung haben in allen Varianten dieselben Ausgangsdaten. Die Zuordnung der Rechte folgt der jeweiligen Regel.

| Regel | Reihenfolge und Betriebsentscheidung | Direkt bis T+6 | Tausch bis T+6 | Wartemonate direkt / Tausch |
|---|---|---:|---:|---:|
| Warteschlange | Eingangsfolge. Vorab feste Tauschrechte für 10–12. | 10/10 | 2/10 | 0,8 / 10,4 |
| Los mit festen Rechten | Los 37. Tauschrechte bleiben bei 10–12. | 9/10 | 3/10 | 2,4 / 8,8 |
| Agenten | Dasselbe Los. Betrieb vergibt das nächste freie Recht erst auf eine konkrete Platzanfrage. Hier profitieren 13, 18 und 15. | 9/10 | 3/10 | 2,8 / 8,4 |

Die Zwischenvariante trennt den Wechsel der Reihenfolge von der Reaktion des Betriebs. Bei diesem Startwert hängen von den zwei Monaten Unterschied in der Tauschgruppe schon 1,6 Monate an der Losreihenfolge. Weitere 0,4 Monate entstehen beim Wechsel von vorab reservierten zu anfrageabhängigen Rechten. Die Zuordnung der Gruppen zu den Kennungen begünstigt in der Warteschlange bewusst die direkt verfügbaren Familien. Daraus folgt keine reale Bevorzugung.

**Rechnung der Wartezeit.** Zuteilung zu T zählt null Monate, im Mai vier Monate. Acht Familien sind zu T+12 noch ohne passendes neues Fenster. Sie tragen jeweils zwölf beobachtete Wartemonate bei und bleiben als rechtszensiert markiert. Das ergibt (8 × 0 + 4 × 4 + 8 × 12) / 20 = 5,6 Monate bis zur festen Grenze. Der Median beträgt vier Monate. Liegt der Anteil mit Zuteilung zum Schluss unter der Hälfte, bleibt der Median offen. Eine zweite Rechnung summiert die offenen Anträge von T+0 bis T+11. Im letzten Moment zugeteilte und weiterhin offene Fälle unterscheiden sich im Endbestand.

**Grenzproben.** Bei null, einem, drei und zehn Tauschrechten lassen sich im Juli 10, 11, 12 und 12 Plätze nutzen. Nach vier verlorenen Nachbarplätzen bleiben 6, 7, 8 und 8 zusätzlich genutzte Plätze. Eine Verschiebung des zweiten Dienstbeginns auf T+7 verschiebt auch den Verlust im Nachbarort. Der Staatshaushalt und mögliche Folgekosten sind nicht Gegenstand dieses Variantenvergleichs.

**Streuung über Lose.** Unter identischen Startwerten 0–99 pro Losregel liegt die mittlere Wartezeit der Tauschgruppe mit festen Rechten je Lauf zwischen 8,4 und 10,4 Monaten, bei anfrageabhängigen Rechten zwischen 8,4 und 8,8 Monaten. Im ersten Fall erhalten sieben der zehn Tauschfamilien bei keinem dieser Lose einen Platz. Im zweiten Fall erhalten sie je nach Kennung in 20 bis 37 der 100 Läufe einen Platz. Diese Spannweiten beschreiben die konkrete Losprobe. Es handelt sich um keine statistischen Vertrauensgrenzen.

## 4 · Was lässt sich extern überprüfen?

**Künstlicher Kontrollverlauf.** Die [separate Datei](pruefwerte.json) wird nach den Modellläufen gelesen. Ihr Inhalt war bei der Entwicklung bekannt. Pro Stichtag und Ausgangsgruppe messen wir den Abstand der Anteile noch Wartender. Die Summe der absoluten Abstände von T bis T+11 hat die Einheit Monate. Zusätzlich werden der vorzeichenbehaftete Fehler der begrenzten mittleren Wartezeit und die Abweichung im offenen Endbestand gezeigt. Im Gesamtverlauf beträgt der Verteilungsabstand für alle drei Regeln null. Je Gruppe beträgt er 3,2 Monate für die Warteschlange, 1,6 für das Los mit festen Rechten und 1,2 für die Agenten. Diese konstruierten Unterschiede rechtfertigen keine Modellwahl.

**Öffentliche Vergleichsgröße.** [Wedel et al., ifo Bildungsbarometer 2026, Abbildung 2B und Frage 2](https://www.ifo.de/DocDL/sd-2026-11-zdg-wedel-etal-fruehkindliche-bildung.pdf#page=4) erfassen rückblickend die Zeit vom gewünschten bis zum tatsächlichen **ersten** Kitabesuch. Die Frage wurde nur Eltern gestellt, deren Kind eine Kita besucht. Die Abbildung trennt Monate vier bis sechs und sieben bis zwölf. Der Sammelanteil 15 % aus den letzten beiden Klassen bedeutet daher mindestens sieben Monate.

| Wartezeit | 0 | 1–3 | 4–6 | 7–12 | über 12 |
|---|---:|---:|---:|---:|---:|
| ifo, Anteile der befragten Nutzenden in % | 53 | 17 | 15 | 9 | 6 |
| G7, Zahl der bis T+12 angenommenen Erweiterungen je Regel | 8 | 0 | 4 | 0 | 0 |

Die acht noch offenen Anträge in G7 fehlen bewusst in der zweiten Tabellenzeile. Ihre endgültige Wartezeit ist unbekannt. Eine zusätzliche Stunde bei bestehender Betreuung ist ein anderer Vorgang als der erste Eintritt. Präferenzen für eine bestimmte Einrichtung und geplante Starttermine können die berichtete Wartezeit beeinflussen. Die Umfrage aus 2026 gehört nicht in eine historische Rechnung mit Informationsschluss 22.02.2025. Sie dient hier zur Abgrenzung. Ein externer Fehlerwert bleibt leer.

**Was für einen belastbaren Vergleich fehlt.** Vor Einsicht getrennte Vergabeverbünde und Zeiträume reservieren. Je Ausgangsantrag gewünschten Beginn, vorhandene Fenster, Priorität, Erreichbarkeit, tatsächliche Angebote, Ablehnungen, verbindliche Reservierungen, Eintritt, Rückzug und Beobachtungsende erfassen. Mehrfachanmeldungen zusammenführen. Betrieblich mögliche Tauschzeiten sowie Dienstantritte und Personalabgänge beider Orte unabhängig belegen. Bei Abwanderung vor T+12 konkurrierende Ereignisse und informative Ausfälle gesondert untersuchen. Ohne entsprechende Annahmen lässt sich die begrenzte Wartezeit aus dieser geschlossenen Modellgruppe nicht übertragen.

Die Verteilung betrieblicher Spielräume ist unbekannt. Wünsche, Betreuungsqualität und Bereitschaft zum Wechsel bleiben unbeobachtete Motive. Den Eintritt der Einrichtungen, die Tauschgrenze und das Verhalten deshalb nicht aus demselben Prüfverlauf kalibrieren. Für unabhängige Daten nach [P10](../../forschung/p10/README.md) je Gruppe und Horizont Fehlergrenzen, Mindestvorteil und Unsicherheit unter Abhängigkeit innerhalb des Vergabeverbundes vorab festlegen. Diese Grenzen sind noch unbestimmt.

**Vorlage für die Fachprüfung.** U dokumentiert vor der Einsicht Interessenerklärung, Versionsstand, gemeinsame Ausgangsbedingungen, Sollverteilung und Ausschlussregeln. Dann die drei Regeln verdeckt auf denselben reservierten Verbünden prüfen. Nur bei vorab begründetem Zusatznutzen ohne unvertretbare Abweichung bei Teilgruppen, belegter Betriebsregel und korrekter Zeitbilanz eine komplexere Regel erwägen. Andernfalls bleibt die einfache Warteschlange technische Referenz. Auch sie benötigt für eine reale Anwendung eine eigene Validierung. Votum mit Gegenstimmen, Ausschlüssen und Nachprüfung protokollieren. L entscheidet gesondert. [F5](../f5/README.md) und die Fachprüfung sind offen.

## Offline ausführen

Im Projektstamm mit Python ab 3.9 und Standardbibliothek.

```sh
python3 -B pilot/g7/pruefen.py
python3 -B pilot/g7/pruefen.py --json
python3 -B -m unittest discover -s pilot -p 'test_g7.py'
```

`from pilot.g7.pruefen import bericht, pruefe` und `d = pruefe(bericht())` liefern die gemeinsame Zeitachse in `monate`, den knappen Betriebsfall in `knapp`, Grenzfälle in `diensttauschprobe`, die 100 Startwerte je Losregel in `losprobe` und getrennt den `entwicklungstest` und die öffentliche `referenz`. Zusätzliche oder geänderte Felder scheitern bei der Neuberechnung.
