# Wie die Vermögensverteilung in die Jahrgangsrechnung eingeht

[Ergebnisse](Vermoegen.md) · [Jahrgangskonten](Generationen-Methode.md) · [Daten und Kalibrierung aus #81](../steuer/spitze/Methode.md) · [Schlüssel](vermoegensrang.py) · [Verteilung](vermoegen.py) · [Tests](../../test_vermoegensbilanz.py)

## Welche Information aus #81 lässt sich verwenden?

Die [Bundesbank zeigt im PHF 2023, Schaubild 2.13](https://publikationen.bundesbank.de/caas/v1/media/954594/referenceDoc/7c139d8007866d806837cd594f1c630e#page=64), wie sich Vermögen und Einkommen nach dem Alter der Referenzperson unterscheiden. Ein bundesweit einheitlicher Eurobetrag würde deshalb je nach Alter unterschiedliche Positionen beschreiben. Unsere Fragestellung betrifft die relative Position unter Gleichaltrigen.

Wir nehmen die [20.100 gewichteten synthetischen Profile](../steuer/spitze/README.md) aus dem Hauptlauf von #81 vor der Reform, einschließlich der dortigen Steuerfälle am oberen Rand, der PHF-Vermögenswerte von 2023 und der modellierten Leistungsinanspruchnahme. Die 16 Vermögenspunkte sind Gruppenmittel und Interpolationen. Die [Kontrollen](../steuer/spitze/ergebnisse/phf.csv) zeigen verbleibende Abweichungen. So beträgt das modellierte Brutto der unteren 20 Prozent der Einheiten rund 27.619 Euro gegenüber 35.500 im PHF. Oben sind es 147.596 gegenüber 161.200 Euro. Eine präzise Schätzung der Verteilung innerhalb einzelner Geburtsjahrgänge lässt sich daraus nicht ableiten.

Das Erwachsenenalter fehlt. Die Altersangaben zu Kindern dürfen nicht als Alter der Eltern dienen. Wir verwenden daher zwei Gruppen als Annäherung an die Erwerbs- und Ruhestandsphase. Jede erwachsene Person erhält das Gewicht ihrer Einheit und deren gemeinsamen Vermögensrang. Für den Rang zählen wir das gesamte Nettovermögen der Einheit. Für die Verteilung der allgemeinen Umlage teilen wir das positive verfügbare Jahresnetto der Einheit gleich auf die Erwachsenen auf. Bei gemischtem Rentenbezug können die Partner in unterschiedlichen Phasen liegen.

1. Wir sortieren Personen mit und ohne eigene Rente getrennt nach dem Nettovermögen ihrer Einheit. Dazu zählen auch negative Bestände. Innerhalb jedes Blocks gleicher Vermögen teilen wir alle Beträge und Personenzahlen proportional an den Ranggrenzen.
2. Die [Rangprofile](ergebnisse/rangprofile.csv) geben pro Phase sechs Gruppen mit 20, 20, 20, 20, 10 und 10 Prozent der Erwachsenen an. Das sind neue, personengewichtete Ränge. Für Personen ohne Rentenbezug beträgt das mittlere Nettovermögen ihrer Einheit unten rund −8.407 Euro und oben 1.877.178 Euro. Diese Werte beschreiben die Ausgangsprofile. Sie sind keine Vermögensgrenzen für bestimmte Jahrgänge.
3. Wir übertragen die relativen Unterschiede jeder Phase auf alle entsprechenden Altersjahre. Die Personen behalten im Hauptlauf ihren relativen Rang auch über den Ruhestand hinweg. Für Kinder und später Geborene beschreibt die Gruppe die angenommene spätere Position. Der Verlauf von Sparen, Erben, Haushaltsgründung und Vermögensverzehr bleibt offen.

## Wie verteilen wir einen Euro?

Für jeden Zahlungsstrom teilen wir den Gruppenmittelwert seiner Bemessungsgröße durch den mit den sechs Gruppenanteilen gewichteten Mittelwert. Das ergibt je Gruppe einen Faktor. Sein gewichteter Durchschnitt ist eins. Ein gleich verteilter Euro bleibt damit je Person ein Euro. Bei einem Faktor von zwei erhält oder trägt die Gruppe das Doppelte. Wir wenden die Faktoren innerhalb desselben Alters- und Kalenderjahrs auf die Differenzen gegenüber der Referenz an.

| Zahlungsstrom | Angenommene Verteilung |
|---|---|
| Höheres Rentenniveau, feste Erhöhung, Aufstockung | Nach eigener Ausgangsrente, gleich pro Person bzw. nach der positiven Lücke der Rente zu 1.400 Euro monatlich. Diese gemeinsame Hilfsgröße verteilt nur die schon berechneten Aufstockungen. Anspruch und Betrag im [Rentenmodell](rente.py) bleiben parteispezifisch. |
| Geänderter Rentenzugang und Verdienste | Beide nach Lohn ohne Rentenbezug bis 96.600 Euro im Jahr. Wie in der [Finanzierungsrechnung](haushaltslast.py) zählen Löhne über 6.672 Euro jährlich. |
| Zusätzliche Beiträge und Rentenrechte | Selbstständige nach Gewinn bis 96.600 Euro. Bei höherer Beitragsgrenze nach Lohnanteilen zwischen 96.600 und 193.200 Euro. Der jeweilige Schlüssel gilt auch bei Auszahlung der neuen Ansprüche. |
| Weitere Rentenrechte | Zusätzliche Beamtenansprüche nach Pensionsanrechnung sowie Rechte aus Pflege gleich verteilt mangels Zuordnung. Auszahlung für Weiterarbeit nach Lohn mit bestehender Rente. |
| Heim und ambulante Pflege | Gleicher erwarteter Geldvorteil je Altersjahr. Private Eigenanteile, Hilfebezug und Pflegebedarf können in Wirklichkeit vom Vermögen abhängen. |
| Private Pflegebeiträge | BSW nach halbem Lohn sowie vollen Gewinnen und Renten, je Basis bis 66.150 Euro. Grüne nach Kapitalerträgen. Linke nach Kapitalerträgen und Einkommen oberhalb dieser Grenze. Sonst nach verfügbarem Netto. |
| Lohnabgabe, Einkommensumlage und Schuldendienst | Lohnabgabe nach begrenztem Lohn, allgemeine Umlage und Zins samt Tilgung nach positivem Netto. Negative Lasten entlasten nach demselben Schlüssel. |

Bei gemischten Altersjahren verwenden die allgemeine Umlage, der Schuldendienst und die privaten Pflegebeiträge das Verhältnis von Erwerbsgewicht zu halbem Rentengewicht aus [#82](jahrgaenge.py). Unter 20 Jahren ist diese Finanzierung null. Die Differenzschuld bis 2070 wird wie im Hauptlauf von 2071 bis 2100 getilgt. Die Berufstätigen finanzieren weiterhin die direkte Arbeitnehmerseite. Es gibt keine zusätzliche Überwälzung der Arbeitgeberkosten. Wir übernehmen den gemeinsamen Altersverlauf und die gleiche Sterbetafel in allen Gruppen. Ungleiche Lebenserwartung könnte insbesondere den langfristigen Wert einer höheren Rente verändern.

## Wie liest man die Datei?

Die [Vermögensbilanz](ergebnisse/vermoegensbilanz.csv) enthält acht Läufe einschließlich Referenz, 186 Jahrgänge und sechs Gruppen. In jeder Zeile gilt bis auf Rundung

    saldo = rente + pflege + verdienst − direkt − laufend − schuldendienst
    abweichung = saldo − mittel

Der Saldo ist der erwartete Barwert in Euro von 2025 mit 2 Prozent realer Abzinsung auf Ende 2025 oder das spätere Geburtsjahr. Er umfasst nur die ab 2026 verbleibende Zeit und berücksichtigt bedingtes Überleben bis Alter 110. Die Spalte `dienst_mrd` ist dagegen die **gesamte** undiskontierte Zahlung der jeweiligen Gruppe in Milliarden Euro. Hier ist die Zahl der lebenden Personen schon in der jeweiligen Jahressumme enthalten. Die sechs Beträge direkt addieren. Alle sonstigen Geldkonten je Person mit `anteil` gewichten.

Für `prozent` teilen wir den Barwert des Saldos durch den Barwert des angesetzten verfügbaren Einkommens (`bezugsnetto`) und multiplizieren mit 100. Ab Alter 20 übernehmen wir die mittleren positiven Jahresnettos pro erwachsener Person nach Phase und Rang. Der Phasenmix ist derselbe wie bei der Umlage. Das Netto beider Phasen wächst vereinfachend mit dem realen Referenzlohn relativ zu 50.500 Euro und ab 2071 jährlich mit 1,03 / 1,02. Überleben und Abzinsung entsprechen dem Zähler. Die Quote vergleicht Gruppenmittel. Sie misst weder die individuelle Belastungsquote noch die Veränderung des Vermögensbestands.

## Zehn Einzelproben

Alle ändern nur die Verteilung innerhalb des Jahrgangs. Die Varianten sind keine Forderungen der Parteien. Sie halten die jeweiligen Budgets fest. Sie liefern keine statistischen Vertrauensintervalle. Die [15 Proben der Jahrgangsrechnung](Generationen-Methode.md) verändern dagegen zum Teil den gesamten Finanzierungspfad und werden hier nicht mit den zehn Verteilungsproben gekreuzt.

| Spalte mit alternativem Saldo | Änderung |
|---|---|
| locker, eng | Zwei vollständige Neugewichtungen aus #81. Die anfängliche Rangbindung von Einkommen und Vermögen beträgt 0,40 bzw. 0,75 statt 0,60. |
| beweglich | Ausgangspunkt ist Ende 2025 oder der 20. Geburtstag, falls er später liegt. Nach t Jahren wird die Abweichung jeder Zahlung vom Jahrgangsmittel mit 0,5^(t/20) multipliziert. Nach 20 Jahren verbleibt die Hälfte. Das ist eine angenommene Abschwächung der Vorhersagekraft des Ausgangsrangs. |
| pflege_unten, pflege_oben | Pflegevorteile nach den Faktoren 1,50 / 1,25 / 1 / 0,75 / 0,50 / 0,50 bzw. in Gegenrichtung 0,50 / 0,75 / 1 / 1,25 / 1,50 / 1,50. |
| dienst_kopf, dienst_bestand | Nur den Schuldendienst innerhalb des Jahrgangs gleich je Person bzw. nach positivem Nettovermögen je Erwachsenem verteilen. |
| umlage_kopf | Zusätzlich zum Schuldendienst auch die allgemeine Einkommensumlage gleich pro Kopf verteilen. Die Lohnabgabe bleibt lohnabhängig. |
| rechte_gleich | Als Gegenprobe die neuen Rentenrechte der Selbstständigen und oberhalb der alten Grenze gleich verteilen, ihre Beiträge weiter nach Gewinn und Lohn. |
| selbst_gleich | Beiträge und Rechte der Selbstständigen gemeinsam gleichmäßig verteilen. Damit entfällt der Zusammenhang zwischen Gewinn und Vermögen für diesen Teil. |

## Reproduzieren

Im Projektverzeichnis prüft `python3 -B -m forschung.simulation.alter.pruefen` alle 21 Ausgaben auf exakte Übereinstimmung. Mit `--schreiben` werden sie neu erstellt. `python3 -B -m unittest forschung.test_vermoegensbilanz` prüft unter anderem die sechs Berichtstabellen und den Anschluss der Gruppen an jedes Jahrgangskonto. Die technische Prüfung ersetzt keine unabhängige fachliche Prüfung der Rangzuordnung.
