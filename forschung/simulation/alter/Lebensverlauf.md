# Wie die Lebensbilanz entsteht

[Ergebnisse](Lebensbilanz.md) · [Jahresrechnung je Person](lebenslauf.py) · [Haushalte und Gegenproben](lebensbilanz.py) · [Tests](../../test_lebensbilanz.py)

## Wer mit wem verglichen wird

Die sieben Programmausschnitte haben dieselbe [Referenz](Methode.md), dieselben [öffentlichen Jahreskonten](Versorgung.md) und dieselbe [Finanzierung](Finanzierung-Methode.md) wie bisher. Die Zuordnung zu den einzelnen Programmen steht in den [Regeln](regeln.csv) und [Belegen](ergebnisse/belege.csv). Die folgenden Festlegungen sind zusätzliche **Modellannahmen**. Sie sind weder Wahlversprechen noch gemessene Lebensläufe.

Wir vergleichen jeden Ausgangshaushalt einmal mit sich selbst unter der Referenz. Vor 2026 entstandene Unterschiede werden auf null gesetzt. Für jeden heute Erwachsenen summieren wir über die verbleibenden Altersjahre bis 110. Die Jahresdifferenz ist

> zusätzliche Rente nach pauschalem Sozialabzug + zusätzliches Pflegegeld + ersparte Eigenzahlungen + Änderung des Erwerbsnettos − zusätzliche private Beiträge − private Gegenfinanzierung + ausgezahlter Arbeitgeberbeitrag.

Jedes Jahr zählt mit der bedingten Überlebensquote bis zu diesem Alter und dem Faktor 1 / 1,02 hoch Jahre seit 2025. Die beiden Erwachsenen werden einzeln gewichtet. Wegen der additiven Zahlungsströme benötigen wir dafür keine Annahme über unabhängige Todesfälle. Die Rechnung erfasst keine Veränderungen von Partnerschaften, Hinterbliebenenansprüchen oder gemeinsamen Wohnkosten nach einem Todesfall. Pflege von Kindern zählt bis einschließlich Alter 17. Erwerbsleben und Renten der Kinder außerhalb des Ausgangshaushalts sind ausgeschlossen.

Die [Sterbetafel im Projekt](sterbetafel.csv) wird wie im bisherigen Modell geschlechtsgemittelt und nach Alter 100 mit der letzten beobachteten Abnahme verlängert. Die [Erläuterungen von Destatis](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Sterbefaelle-Lebenserwartung/Methoden/sterbetafeln-lebenserwartung.html) beschreiben die Grenzen von Periodentafeln. Wir unterstellen weder eine künftige Verbesserung der Lebenserwartung noch Unterschiede nach Einkommen oder Pflegezustand. Die Barwerte bilden den Erwartungswert von Geldzahlungen ab. Den zusätzlichen Wert einer Absicherung gegen seltene hohe Kosten erfassen sie nicht.

## Haushalte und Versicherungsverläufe

Die 5.243 [synthetischen Profile](../steuer/bestand.py) ergeben 7.079 gewichtete Teilfälle nach Leistungsbezug und Einkommensgrenzen. Die Ausgangsgewichte bleiben konstant. Das Alter der Erwachsenen fehlt. Wir legen zwei mögliche Alter auf die gleichen Erwerbsprofile, anstatt aus dem heutigen Einkommen einen Geburtsjahrgang abzuleiten. Der Hauptlauf setzt 40 Jahre bei Erwerbspersonen und sonstigen Erwachsenen ohne Rente, 75 bei Rentenbezug und 68 bei Rente mit Hinzuverdienst an. Bei gemischten Paaren startet der Partner ohne Rente mit 62. Das sind Vergleiche unter gleichen Ausgangsbedingungen. Die Gruppe Gesamt ist keine empirische deutsche Altersmischung.

| Ausgangsstatus | Versicherungsjahre bei Zugang oder im Bestand | Entgeltpunkte vor Reform |
|---|---:|---|
| Lohn über 6.672 Euro jährlich | 40 | Jahre × Lohn bis 96.600 Euro / 50.500 Euro |
| Selbstständigkeit | 10 | 8 aus früheren Versicherungszeiten |
| Kein regulärer Lohn, auch Minijob | 17 | 0,65 je angenommenem Versicherungsjahr |
| Rente | 35 | Jahresbrutto aus Profil geteilt durch jährlichen Punktwert 2026 |

Bei Kindern erhält der erste Erwachsene einmal drei zusätzliche Jahre und drei Punkte. Elternschaft vor dem Beobachtungszeitraum bleibt unbekannt. Das Einkommen hält seine Position zur Lohnskala. Die angesetzten gesamten Versicherungsjahre enthalten bereits die künftigen Jahre des Ausgangsverlaufs. Nur zusätzliche Beiträge erzeugen weitere Punkte. Bei Bestandsrenten sind die angenommenen Jahre allein für Anspruchsschwellen maßgeblich. Eine Person mit Rente und Lohn arbeitet längstens bis einschließlich 69 weiter.

Die [DRV beschreibt den Zusammenhang zwischen Entgelt und Punkten](https://www.deutsche-rentenversicherung.de/DRV/DE/Rente/Allgemeine-Informationen/Wie-wird-meine-Rente-berechnet/wie-wird-meine-rente-berechnet_node). Wir rechnen vereinfacht mit dem Jahreswert der Standardrente geteilt durch 45. Die Referenz und das Programm verwenden ihre jeweiligen Rentenniveaus. Der pauschale Abzug von 12,15 % folgt den [bisherigen Rentenfällen](rente.py). Individuelle Einkommensteuer und Transferneuberechnung bleiben offen.

**Neue Ansprüche.** Pro Beitragsjahr teilen wir zusätzliche Rentenbeiträge beider Seiten durch den Beitrag für ein Durchschnittsentgelt. Bei zusätzlicher Arbeitnehmerbelastung oberhalb der alten Grenze kommt der gleich hohe Arbeitgeberanteil hinzu. Selbstständige zahlen den ganzen Beitrag. Die Punkte werden erst ab Zugang ausgezahlt und zählen genau einmal. Wir ziehen die resultierende Rente bei der Berechnung von Mindestleistungen bereits heran. Die in #82 verwendeten Anteile von 50 % bei den Grünen und 35 % bei der Linken sind erwartete Bezugsanteile. Beim BSW greifen die gestaffelten Jahresgrenzen und die pauschalen 120 Euro.

Bei Selbstständigen verteilen wir die neuen Beiträge wie im Finanzierungsmodell über die ganze Gruppe. Für die nichtlineare Aufstockung trennen wir einen rechnerisch einbezogenen Anteil (Zielzahl der Partei / 3,664 Millionen) vom übrigen Teil. Der einbezogene Anteil erhält die entsprechend höheren Punkte und mit zehn Prozentpunkten jährlich anlaufende zusätzliche Versicherungszeiten. Die Anwendung der Mindestschwelle auf erwartete Jahre ist eine Näherung. Die Werte sind Gruppenmittel auch für den selbstständigen Beispielfall. Ob bisher freiwillige Vorsorge verdrängt wird und welche Leistungen dadurch entfallen, ist unbekannt. Beamte sind in diesen Haushaltsprofilen nicht erkennbar. Ihr Übergang wirkt über das [öffentliche Konto](Langfrist.md), ohne ihnen ein zweites Mal private Leistungen zuzuschreiben.

**Zugang.** Die Gruppenrechnung isoliert den Vergleich bei Zugang mit 67 für alle noch nicht Verrenteten. In den öffentlichen Summen bleiben die bisherigen Übergänge enthalten, auch der frühere Zugang neuer Selbstständiger bei der Linken. Die Zusatzbeispiele folgen den Zugangspaaren des Rentenmodells. Ein vorgezogenes Jahr kostet 0,8 Jahrespositionen an Rentenpunkten, beim Aufschub kommt der angenommene Zuschlag von 6 % auf den Ausgangsbestand hinzu. Der Erwerbsunterschied beträgt 80 % des jeweiligen Bruttolohns mal 70 % Nettoanteil. Die 55-jährigen Fälle nutzen je nach Wechsel 38, 40 oder 45 Vergleichsjahre und 0,8 oder einen Punkt pro Jahr. Bei sehr frühem Zugang sind diese Werte bewusst stilisierte Vergleichsbestände. Die Beispiele prüfen Geldwirkungen, keine individuelle Zugangsberechtigung.

## Pflege und Eigenzahlungen

Je Altersklasse teilen wir die [SPV-Bestände 2025](pflege.csv) nach Pflegegrad und Versorgung durch die jeweilige [Altersbevölkerung](alter.csv). Ab 90 gilt die letzte Gruppe. Die Anteile sind bedingte Häufigkeiten unter Lebenden. Sie werden jedes Jahr neu auf die Überlebenden angewandt. Sie beschreiben keine jährlichen Neueintritte. Ein Abgleich rekonstruiert aus den Anteilen die stationären und ambulanten Gesamtbestände. Die Datenquellen stehen in der [Ausgangsmethode](Methode.md).

Wir teilen die zusätzlichen Geldleistungen und ambulanten Sachleistungen der [Pflegerechnung](pflege.py) durch die Zahl der ambulant Versorgten, die Übernahme der pflegebedingten Eigenanteile durch die Zahl der stationär Versorgten. Nur im Umfang einer verdrängten privaten Zahlung ist die Ersparnis ein privater Vorteil. Im Hauptlauf setzen wir dafür 100 % an. Wer bereits Hilfe zur Pflege bezieht oder die Leistung neu nutzt, kann deutlich weniger sparen. Unterkunft, Verpflegung und Investitionskosten bleiben unverändert, siehe [BMG zur Pflegefinanzierung](https://www.bundesgesundheitsministerium.de/pflegesichern/faq-pflegefinanzierung). Die Zeitentlastung folgt den Stunden nach Pflegegrad und den Hilfsquoten. Sie wird getrennt ausgewiesen. Weder der Preis der Ersatzpflege noch ein daraus möglicherweise entstehender Lohn fließt zusätzlich in den Hauptsaldo.

## Anschluss an die Finanzierung

Die Verteilungsschlüssel werden für 2026–2070 jedes Jahr aus dem gemeinsamen demografisch gewichteten Querschnitt neu normiert. Jede Milliarde aus dem [Finanzierungspfad](ergebnisse/finanzwege.csv) wird durch die Summe ihres passenden Merkmals geteilt. Die resultierenden Sätze wenden wir auf die Personen im jeweiligen Erwerbs- oder Rentenstatus an. Das positive Ausgangsnetto teilen wir proportional zum persönlichen Brutto auf, ohne Brutto hälftig bei Paaren. Es bleibt bis zum Zugang relativ zum Lohnindex konstant, einschließlich anfänglicher Transfers. Danach dienen die Referenzpunkte zum jeweiligen Basisrentenwert nach Sozialabzug plus Kapitalerträge als Umlagebasis. Beim Bestand bleibt das zugeteilte Netto als Näherung bestehen. Die Lohnabgabe endet mit der Beschäftigung. Beitrag und Anspruch werden in derselben Person geführt.

Der Hauptlauf übernimmt die Mischfinanzierung samt 1 % Realzins auf den öffentlichen Schuldenunterschied. Die private Bewertung mit 2 % ist ein separater Parameter. Arbeitgeberkosten und spätere Tilgung sind keine nochmaligen privaten Abzüge. Die Umlageprobe nutzt den eigenen jährlichen Saldo einschließlich Zinsentwicklung. Es gibt keine Rückführung der hier angenommenen individuellen Leistungen auf den Staatshaushalt. Eine Summe über die heutigen Modellhaushalte kann den künftigen Staatshaushalt schon wegen nachrückender Jahrgänge nicht abbilden.

Nach 2070 werden relative Beitragssätze und die Belastung je Ausgangseuro auf dem letzten Stand fortgeführt. Punktwerte, Löhne, die Pflegezahlungen pro Fall und die effektive Pflegegrenze wachsen dann mit dem Faktor 1,03 / 1,02 pro Jahr. Die im Rentenmodell in realen Euro festgelegten Mindestbeträge und der BSW-Zuschlag bleiben konstant. Für 40-Jährige reicht die Fortschreibung bis 2095. Es gibt keinen eigenständigen Staatshaushalt nach 2070.

## Gegenproben und Dateien

[lebensbilanz.csv](ergebnisse/lebensbilanz.csv) enthält 21 Gruppen je Partei einschließlich gesonderter Referenz. Geldwerte sind gewichtete Eurobeträge, Stunden sind erwartete undiskontierte Stunden. Die Anteile mit Gewinn, Verlust oder ohne Änderung zählen die Vorzeichen der erwarteten Salden der Teilfälle mit ihren Ausgangsgewichten. Beträge bis zu einem halben Cent zählen als null. Die Anteile beschreiben keine Wahrscheinlichkeit eines realisierten individuellen Gewinns. Die Spalten `immer_plus` und `immer_minus` fordern bei demselben Teilfall ein durchgängig gleiches Vorzeichen über den Hauptlauf und zwölf einzelne Gegenproben. Weder Kombinationen der Annahmen noch Sonderfälle mit Zugangswahl sind darin enthalten.

| Feld | Änderung gegenüber dem Hauptlauf |
|---|---|
| ohne_pflege | Keine eigenen Pflegeleistungen, Finanzierung unverändert |
| heimjahre | Ausschließlich drei volle Heimjahre mit 85, 86 und 87 bei Überleben, monatlich 1.583, 1.303 und 931 Euro vor Reform mal Lohnindex |
| ohne_minimum | Kein persönlicher Aufstockungsanspruch |
| anrechnung | Nur die Hälfte der Rentenänderung und der ersparten Eigenzahlungen kommt an |
| umlage | Gesamter positiver Restbedarf über Einkommen |
| bis2070 | Zahlungsstrom Ende 2070 abgeschnitten |
| zins0, zins4 | Diskontsatz 0 % bzw. 4 % |
| alter | 55 statt 40 und 68 statt 75 Jahre |
| luecke | Zehn Versicherungsjahre weniger, mindestens fünf. Bestandsbetrag unverändert |
| transfer | Vollständige Verrechnung von Rentenänderung und ersparten Eigenzahlungen bei anfänglichem Bezug von Bürgergeld, Grundsicherung, Wohngeld oder Kinderzuschlag. Keine individuelle Rechtsberechnung |
| mit_zeit | 15 Euro je entlasteter Angehörigenstunde, dem Haushalt der gepflegten Person zugerechnet |

[lebensfaelle.csv](ergebnisse/lebensfaelle.csv) enthält sechs Muster je Programm und Referenz sowie sechs Zugangswechsel. Die angenommenen Jahresnettos sind 33.000 Euro für den Durchschnittslohn und den Gewinn, zusätzlich 19.000 Euro für den zweiten Verdienst, 90.000 Euro beim hohen Lohn und 12.000 bzw. 23.500 Euro bei Rentenbezug. Die Kinder im Paar sind sechs und zehn Jahre alt. In beiden Dateien ist `stamm` der Rentenunterschied auf Ausgangspunkte einschließlich Zugangsänderung, `neu` die Zahlung aus zusätzlichen Beiträgen, `plus` der pauschale Zuschlag, `minimum` die Aufstockung. Die Kosten umfassen `rv`, `pv` und `rest` abzüglich `rueck`. Im Fallvergleich kommen gegebenenfalls geänderte Verdienste hinzu.

## Reproduktion im Projektstamm

```sh
python3 -B -m unittest forschung.test_lebensbilanz
python3 -B -m forschung.simulation.alter.pruefen
```

Der zweite Aufruf vergleicht 19 Tabellen einschließlich der [Generationenrechnung](Generationen-Methode.md) bytegenau. Mit `--schreiben` werden sie neu erstellt. Die Tests prüfen unter anderem den Anschluss an die Verteilungsschlüssel, die Punktgutschrift, Zugang und Aufstockung, Pflegehäufigkeiten, Monats- und Jahresbeträge, die Referenz, alle Gruppensalden und die drei Ergebnistabellen im Bericht.
