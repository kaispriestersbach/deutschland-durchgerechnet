# Generationenrechnung für Rente und Pflege

[Bericht](Generationen.md) · [Jahrgänge und Rentenpunkte](jahrgaenge.py) · [Zahlungspläne](generationen.py) · [Prüfungen](../../test_generationen.py)

## Die Einheit des Vergleichs

Wir vergleichen die erfassten Regeln der Bundestagswahlprogramme 2025 mit derselben Referenz für alle Geburtsjahrgänge 1925–2110. Das Startjahr ist 2026. Für 2025 bereits Lebende zählen die Zahlungsunterschiede bis zum maximalen Alter 110, bedingt auf das bis Ende 2025 erreichte Alter. Für später Geborene beginnen sie mit Alter null. Die längste Tilgung endet 2130. Wer dann 20 ist, gehört zum Jahrgang 2110. Dessen restliche Lebenszeit erfordert eine **rechnerische Fortführung bis 2220**. Der Zeitraum der amtlichen Bevölkerungsdaten endet 2070.

Der Bericht unterscheidet zwei Arten von Ergebnissen.

1. **Durchschnitt je Person des Geburtsjahrgangs.** Für jedes Jahr und Alter wird die dem Altersjahr zugerechnete Differenz in Milliarden Euro durch die zugehörige Bevölkerung in Millionen geteilt und mit 1.000 multipliziert. Dieser Eurobetrag wird mit der bedingten Überlebensquote und dem Diskontfaktor gewichtet. Die Summe ist der erwartete Lebenssaldo zu Preisen von 2025. Bewertungszeitpunkt ist Ende 2025 bzw. bei späteren Geburten das Geburtsjahr. Ein zusätzlicher Wert diskontiert alle Ergebnisse auf 2025 zurück. Das Modell enthält keine Zu- oder Abwanderungsbiografien einer individuellen Person.
2. **Finanzierungsanteil eines ganzen Jahrgangs.** Für den Schuldendienst summieren wir die dem Jahrgang zugerechneten Zahlungen der jeweils anwesenden Bevölkerung in Milliarden Euro ohne Diskontierung. Überleben ist im Bestand bereits enthalten. Deshalb gibt es hier keine zweite Gewichtung mit der Sterbetafel. Diese Summen schließen den Schuldendienst einschließlich der später Hinzugekommenen. Ein Barwert je Person multipliziert mit der heutigen Jahrgangsstärke wäre dafür ungeeignet.

Es geht um relative Geldströme gegenüber der Referenz. Die Rechnung gibt keine vollständige Generationenbilanz des deutschen Staates oder einzelner Haushalte. Sie erfasst insbesondere weder den Nutzen freier Zeit noch die Verteilung innerhalb eines Geburtsjahrgangs. Auch bei einem negativen Durchschnitt können Einzelne gewinnen. Alter und Erwerbsbiografien der [5.243 Ausgangsprofile](Lebensverlauf.md) sind nicht gemeinsam beobachtet. Deshalb verwenden wir hier direkt die nach Altersjahren aufgeteilten Jahreskonten und erfinden keine Verknüpfung zwischen Geburtsjahr und Haushaltseinkommen.

## Daten und neue Zuordnungen

Die [amtliche 16. Bevölkerungsvorausberechnung](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Bevoelkerungsvorausberechnung/annahmen_ergebnisse_16te_kBv.html) liefert den Rahmen. Die [lokale Datengrundlage](Methode.md) enthält Variante 2 bis 2070. Die letzte offene Altersgruppe wird proportional zu den Überlebenden der [Sterbetafel](sterbetafel.csv) auf 100 bis 110 verteilt. Der [bisherige Finanzierungsweg](Finanzierung-Methode.md) liefert die Beträge, das [Versorgungsmodell](Versorgung.md) die Änderungen bei Rentenansprüchen und Pensionen. Alle Verteilungsschlüssel und Alternativszenarien in den folgenden Abschnitten sind **Modellannahmen**. Sie sind keine individuellen Parteiversprechen.

- Die Erwerbsgewichte aus dem Bevölkerungsmodell betragen von 20–24 Jahren 0,55, von 25–59 Jahren 0,72, von 60–64 Jahren 0,53 und von 65–66 Jahren 0,19. Außerhalb dieser Gruppen sind sie null. Die Rentengewichte betragen von 60–64 Jahren 0,18, mit 65 und 66 Jahren 0,65 und danach 1. Frühere Jahrgänge beziehen im Modell anteilig schon Rente.
- Der Schlüssel für Einkommen ist Erwerbsgewicht plus halbes Rentengewicht. Er bildet einen pauschalen Einkommensunterschied ab. Wir multiplizieren jedes Gewicht mit der Zahl der Menschen im Altersjahr und teilen durch die Summe über alle Altersjahre. Aus diesem Schlüssel folgen allgemeine Umlage, altersbezogene Verteilung der privaten Pflegebeiträge und im Hauptlauf der Schuldendienst. Die Lohnabgabe folgt nur dem Erwerbsgewicht. Kapital, Erbschaften, Konsum und Steuertarife sind darin nicht altersgenau zugeordnet.
- Neue Selbstständigenbeiträge verteilen wir auf 25–66 Jahre, bei der Linken auf 25–64 Jahre. Die zusätzliche Beitragsbasis oberhalb der alten Grenze verteilen wir nach Erwerbsgewicht ab 35, ausgezahlte Arbeitgeberbeiträge auf 67–69 Jahre. Für Beamte gilt weiterhin der vollständige Eigenanteilausgleich. Zusätzliche gesetzliche Renten mindern die Vergleichspension im Umfang der bisherigen Anrechnung.
- Die zusätzlichen Rentenpunkte werden nach Beitragsart, Geburtsjahr und Zugangsalter geführt. Ein im Alter a erworbener Punkt wird im Zahlungsalter b mit dem Verhältnis der Überlebenden in b zu denen in a gewichtet. Das rekonstruiert die bisherigen [jährlichen Ansprüche](ansprueche.py) bis 2070. Abweichende Rentenzahlungen aus einer veränderten Zahl zugewanderter Menschen beeinflussen die öffentliche Finanzierung. Sie werden den Personen der gemeinsamen Referenzbevölkerung nicht als eigene Rentenverbesserung zugeschrieben.
- Änderungen von Rentenniveau, Mindestbeträgen und pauschalen Zuschlägen folgen den Rentengewichten. Für die Zugangsänderungen gelten die [bisherigen Anteile und Altersgrenzen](rente.py). Der Arbeitsverdienst folgt dem bisherigen öffentlichen Ansatz mit 80 % Erwerbschance und 85 % des Durchschnittsentgelts, davon 70 % netto. Anders als bei den einzelnen Lebensbeispielen fließen die Wechsel hier anteilig für jeden betroffenen Jahrgang ein. Für Rentendifferenzen bleiben nach pauschalem Sozialabzug 87,85 %.
- Zusätzliche ambulante Leistungen und Pflegegeld werden nach altersabhängiger ambulanter Pflegehäufigkeit verteilt, übernommene Heimeigenanteile nach stationärer Häufigkeit. Wie in der [Haushaltsrechnung](Lebensverlauf.md) gilt zunächst die volle private Ersparnis. Persönliche Steuer- und Transferänderungen und verdrängte Privatvorsorge bleiben offen.

## Welcher Haushalt wird wann ausgeglichen?

Bis 2070 wird die konsolidierte Primärlücke einschließlich öffentlicher Arbeitgeberkosten und Pensionen jährlich um den Realzins auf den vorjährigen Schuldenunterschied ergänzt. Der Hauptlauf finanziert bei positivem Bedarf 25 % aus Einkommen, 25 % über Arbeitnehmer und private Arbeitgeber sowie 50 % durch Kredite. Der öffentliche Arbeitgeberanteil ist ein interner Zahlungsstrom. Überschüsse verringern die Differenzschuld. Der Zinssatz beträgt real 1 %, der private Diskontsatz 2 %. Bis 2070 bereits finanzierte Zinsen werden nicht noch einmal zum Endbestand addiert.

Ab 2071 gelten zwei getrennte Rechnungen.

- **Laufendes Programm.** Der jährliche Primärbedarf wird vollständig über den Einkommensschlüssel gedeckt. Bei einem Überschuss sinkt die Abgabe. Es entstehen keine neuen Kredite. Die Altersverteilung bleibt im Hauptlauf auf dem Querschnitt von 2070. Dieser feste Querschnitt setzt eine entsprechende Erneuerung der Bevölkerung voraus. Wir führen die Primärlücke und die altersbezogenen Beträge mit dem realen Faktor 1,03 / 1,02 jährlich fort. Dabei wachsen auch die zusammengefassten Aufstockungen und Pflegezuschüsse mit. Die gesonderten Haushaltstests nutzen teilweise feste Eurogrenzen. Die Ergebnisse sind deshalb nicht direkt vergleichbar.
- **Schuld von 2070.** Pro Jahr wird ein Dreißigstel des Bestands zurückgezahlt, dazu 1 % des zu Jahresbeginn offenen Betrags. Die Zinsbasis fällt bis zur letzten Rate auf ein Dreißigstel. Insgesamt fallen 15,5 % des Anfangsbestands an Zinsen an. Die Verteilung erfolgt auf das jeweilige Einkommen. Bei geringerer Verschuldung nehmen wir spiegelbildlich eine zeitlich befristete Entlastung an. Andere Verwendungen dieser Spielräume können die Zuordnung vollständig verändern.

Für die neuen Rentenrechte ersetzen wir den im fortgeschriebenen Primärbedarf enthaltenen Wert von 2070 durch die tatsächlich im jeweiligen Szenario fälligen Ansprüche. Wir führen dafür die Zugänge neuer Punkte aus dem Jahr 2070 jährlich fort, ohne neue Wanderungsdifferenzen hinzuzufügen. Die bis 2070 entstandenen Ansprüche laufen weiter. Für Kranken- und Pflegeversicherung und die Begrenzung der Pensionsanrechnung gelten die marginalen Faktoren des bisherigen Nachlaufs. Dieser Unterschied steht als `reifung` separat im Jahreskonto. Die Alternative `profil2070` schreibt auch die bisherigen Anwartschaftszahlungen starr fort. Andere Wirkungen des Jahres 2070 wie der verbleibende Finanzierungseffekt von Migration oder der weitere Beitrag zum FDP-Fonds bleiben im Sockel. Es fehlt eine langfristige Modellierung von Fondsverwendung, Personal, Arbeitsmarkt, Steuerreaktionen und Wanderung. Je später der Jahrgang, desto stärker prägen diese Setzungen den Saldo.

## Die 15 einzelnen Gegenproben

| Feld | Änderung gegenüber dem Hauptlauf |
|---|---|
| kurz, lang | Differenzschuld über 10 bzw. 60 Jahre ab 2071 ausgleichen |
| arbeit | Ab 2071 nur Erwerbstätige am Schuldendienst beteiligen |
| teuer | 3 % realer Kreditzins ab 2026, einschließlich eigener laufender Umlage und eigenem Schuldenstand |
| rollend | Bis 2070 jede neue Kreditaufnahme für 30 Jahre ab dem Folgejahr verzinsen und gleichmäßig tilgen. Zinsen unmittelbar über Einkommen bezahlen |
| sofort | Positive Primärlücke jährlich zu 75 % über Einkommen und zu 25 % über die bisherige Lohnabgabe schließen, Überschüsse sofort über Einkommen zurückgeben |
| demografie | Für den Schuldendienst ab 2071 feste Geburtenzahl von 2070, heutige Sterbetafel und keine Nettozuwanderung. Nur der Nenner der Pro-Kopf-Abgabe ändert sich |
| profil2070 | Konstante relative Altersprofile auch bei den neu erworbenen Ansprüchen |
| fonds | Extremfall vollständiger Verfügbarkeit des Fonds von 2070 zur Abzahlung bis zur Höhe der Differenzschuld. Keine weitere private Ausschüttung |
| ohne_lohn | Erwerbsänderung beim Rentenbeginn privat ausblenden |
| ohne_pflege | Kein privater Geldvorteil aus zusätzlicher Pflege |
| mit_firma | Hälfte der höheren oder niedrigeren privaten Arbeitgeberkosten über Löhne weitergeben |
| zeit | Erwartete entlastete Angehörigenzeit der versorgten Altersgruppe mit 15 Euro je Stunde bewerten |
| zins0, zins4 | Diskontsatz 0 % bzw. 4 % für die Lebensbilanz |

Bei rollender Tilgung beträgt die neue Tranche die Hälfte eines positiven Primärbedarfs oder den gesamten negativen Betrag. Der verbleibende positive Bedarf wird wie bisher je zur Hälfte aus Einkommen und Lohnabgabe erhoben. Frühere Überschüsse werden mit denselben Fristen als Entlastung verteilt. Das über die Jahre zurückgezahlte Kreditvolumen unterscheidet sich vom kumulierten Bestand des Hauptlaufs, da die Zinsen sofort bezahlt werden. Die Zahlungspläne dürfen nicht addiert werden.

## Daten und Reproduktion

- [jahrgaenge.csv](ergebnisse/jahrgaenge.csv) enthält 1.488 Zeilen einschließlich der Referenz. Die Geldfelder sind Euro je Person, die vier Felder mit Endung `_mrd` sind gesamte Zahlungen der Jahrgänge in Milliarden Euro. `saldo` ist Rente plus Pflege plus Verdienst abzüglich direkter Beiträge, laufender Finanzierung und Schuldendienst. `firma` ist separat. `nach2070` ist der Teil des Saldos ab 2071. `stabil` verlangt dasselbe Vorzeichen in allen 16 Rechnungen mit einer Toleranz von einem halben Cent. „Offen“ umfasst auch Nullfälle. Die Proben sind keine Konfidenzintervalle.
- [schuldendienst.csv](ergebnisse/schuldendienst.csv) enthält 1.880 Jahreszeilen der sechs Kreditpläne in Milliarden Euro. `erwachsene`, `kinder` und `spaeter` bezeichnen Geburten bis 2007, von 2008 bis 2025 und ab 2026. Der Sofortausgleich hat keinen Schuldendienst.
- [generationenkonten.csv](ergebnisse/generationenkonten.csv) enthält 1.560 Jahreszeilen in Milliarden Euro. Die Zahlungsanteile der vor 1925 Geborenen bei rollender Tilgung stehen gesondert in `vor1925_mrd`. Im Hauptlauf erreicht sie keine Rate.

Im Projektstamm ausführen.

```sh
python3 -B -m unittest forschung.test_generationen
python3 -B -m forschung.simulation.alter.pruefen
```

Der zweite Aufruf vergleicht 19 Tabellen bytegenau. Mit `--schreiben` werden sie neu erstellt. Die Tests prüfen unter anderem die Tilgungspläne, die Zinsformel, den Anschluss an die öffentlichen Konten, die Altersgrenzen, die Nullreferenz und die Tabellen im Ergebnisbericht.
