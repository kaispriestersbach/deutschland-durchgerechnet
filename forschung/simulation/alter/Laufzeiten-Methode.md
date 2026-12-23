# Wie endet ein Programm im Modell?

[Ergebnisse](Laufzeiten.md) · [Berechnung des Nachlaufs](auslauf.py) · [Vergleich](laufzeiten.py) · [Tests](../../test_laufzeiten.py)

## Vier Verläufe ab 2026

Alle vier Varianten starten mit dem Stand der [Lebenszeitkonten](Lebenskonten-Methode.md) aus #81 und #82. Die drei befristeten Varianten wenden die Maßnahmen bis einschließlich 2029, 2033 oder 2045 an. Ab dem folgenden Januar gelten die Regeln des Referenzpfads. Die Dauerrechnung setzt die bisherigen Modellregeln bis zum Ende der beobachteten Lebensläufe fort. Die Befristungen sind gemeinsame Annahmen für den Vergleich. Sie sind keine den Parteien zugeschriebenen Ausstiegspläne.

Pro Person zählen die erwarteten Geldflüsse gegenüber der Referenz bis Alter 110. Die Salden berücksichtigen Überlebenswahrscheinlichkeiten und 2 % reale Abzinsung auf 2025 oder bei später Geborenen auf das Geburtsjahr. Preisbasis ist 2025. Für alle Laufzeiten sind Vermögensränge, Erbwahrscheinlichkeiten, Sparquoten, Anteile der Arbeitgeber an der Finanzierung und Bevölkerungsgewichte identisch. Wir unterstellen keine vorgezogenen Übertragungen oder Verhaltensänderungen wegen eines erwarteten Endes.

## Was nach dem Stichtag weiterläuft

- **Abgaben und Transfers.** Alle zwölf laufenden Posten, die Beitragsbereinigung, die Bestandsabgabe und die zusätzlichen Arbeitgeberbeiträge aus #81 wechseln auf Referenzrecht. Die Steuern und bedürftigkeitsabhängigen Leistungen auf geänderte Renten und zusätzliche Anlagen werden jedes Jahr mit den Referenzkurven neu ermittelt. Die jährliche Nettoumlage deckt den verbleibenden Finanzierungsbedarf oder gibt einen Überschuss zurück.
- **Erben und Sparen.** Für eine Übertragung im Alter von 55 entscheidet das Kalenderjahr des Erwerbs. Wer im letzten aktiven Jahr erbt, zahlt auch ausstehende Raten nach diesem Recht. Beim Tod verbleibende Forderungen werden aus dem Nachlass beglichen. Die privaten Anlagekonten laufen mit 2 % Realertrag weiter. Ein Bestandsunterschied kann weiterhin Einkommen, Ansprüche und die gemeinsame Umlage ändern. Der Endbestand wird nicht noch einmal zum Saldo gezählt.
- **Rente und Pflege.** Niveauaufschläge, Mindestrenten, Pflegegeldzuschläge und zusätzliche Übernahmen von Eigenanteilen enden auch für bisherige Bezieher. Bereits erworbene zusätzliche Entgeltpunkte behalten ihr vorgesehenes Bezugsalter, werden aber zum Referenzrentenwert bezahlt. Die Anrechnung auf Pensionen bleibt bestehen. Wer bereits vorzeitig ausgeschieden ist oder den Rentenbeginn aufgeschoben hat, behält die Folgen für Verdienst und Rente. Maßgeblich sind die Betroffenen im letzten aktiven Jahr und deren Überlebenswahrscheinlichkeiten. Später vorgesehene Schritte, etwa eine Einbeziehung von Beamten ab 2036, greifen nur bei ausreichend langer Laufzeit.
- **Wanderung.** Ab dem Folgejahr gelten die Eintritts-, Status- und Erwerbsregeln der Referenz für den erreichten Bestand. Bis 2045 wird der Bestand fortgeschrieben. Danach altern die verbliebenen Unterschiede wie in #82 bis 2070 weiter. Bis dahin fließen Unterschiede bei Lohnbeiträgen, Pflegebedarf und daraus entstehenden Rentenrechten in den Kassenvergleich ein. Nach 2070 bleiben in den befristeten Varianten die ausstehenden Rentenansprüche und Zugangsfolgen. Weitere demografische Kosten- und Beitragsdifferenzen werden dann auf null gesetzt. Der Dauerlauf schreibt wie bisher das Profil 2070 mit reifenden Ansprüchen fort. Diese unterschiedliche Annahme begrenzt besonders die Aussagekraft für sehr junge Jahrgänge.
- **Finanzierung.** Bis 2070 gilt derselbe [Finanzierungsmix](Finanzierung.md) für Rente und Pflege, auch für den Restbedarf. Der Schuldenstand trägt 1 % Realzins. Neue positive Lücken einschließlich Zinsen werden zu je einem Viertel aus Netto- und Lohnumlage und zur Hälfte per Kredit geschlossen. Überschüsse senken die Differenzschuld. Von 2071 bis 2100 werden diese Schulden in gleichen realen Tilgungen plus Zinsen bedient, negative Differenzen spiegelbildlich gutgeschrieben. Neue Primärlücken ab 2071 werden sofort über die Nettoeinkommen verteilt. Wie im Hauptlauf wird ein öffentlicher Fondsbestand nicht automatisch gegen Schulden verrechnet und nicht privat ausgeschüttet. Ein Verkauf bei Programmende ist nicht modelliert.

## Auswertung und Grenzen

In [laufzeiten.csv](ergebnisse/laufzeiten.csv) stehen je Jahrgang sechs Gruppen, ihr mit 20/20/20/20/10/10 % gewichtetes Mittel und der Abstand „Oben minus unten“. Die vier Salden sind jeweils vollständige Lebenszeitbeträge. Die drei Spalten mit Präfix `nach_` enthalten den darin bereits enthaltenen Anteil aus den Jahren **nach** dem jeweiligen Programmende. Durch Subtraktion erhält man den Saldo bis zum Stichtag. Die Spalten mit Präfix `fein_` verwenden 96 statt 48 Stützfälle je Vermögensgruppe und Rentenphase für die zusätzlichen Steuer- und Transferreaktionen. Die ursprünglichen zwölf Posten bleiben unverändert.

- `richtung` vergleicht die vier Salden des Hauptlaufs. `beide` prüft alle acht Salden gemeinsam. Beträge bis einschließlich einem halben Cent zählen als null.
- `ab_1000` wiederholt die gemeinsame Prüfung mit einer frei gewählten Schwelle von 1.000 Euro je Lebenslauf. So werden kleine Restbeträge sichtbar. Die Schwelle ist kein statistisches Konfidenzmaß.
- `plus` und `minus` erfordern in jeder Variante einen Betrag jenseits der jeweiligen Schwelle in derselben Richtung. `wechsel` verlangt mindestens einen Betrag auf jeder Seite außerhalb der Schwelle. Alle übrigen Fälle sind `nullnah`.

Die [Jahreskonten](ergebnisse/laufzeitkonten.csv) zeigen in Milliarden Euro von 2025 die Primärlücke für Rente und Pflege, neue Bruttorenten aus zusätzlichen Punkten, Pensionsanrechnung, Differenzschuld am Jahresende und Schuldendienst. Die letzten drei Spalten zeigen die zusätzliche Haushaltswirkung mit staatlichem Gegenposten aus #81, die Arbeitgeberbeiträge und die zum Ausgleich erforderliche Umlage. Der private Bruttoertrag ist keine Staatsausgabe. Die Salden der beiden Finanzierungssysteme werden getrennt geschlossen.

Die sechs Ränge sind synthetische Gruppenmittel. Alter, Familienverlauf und Vermögensmobilität sind nur näherungsweise bekannt. Die Salden enthalten keinen Wert für Freizeit, Qualität der Versorgung oder gesamtwirtschaftliche Rückwirkungen. Stabilität gegenüber der Laufzeit und der Zahl der Stützfälle lässt keine Rückschlüsse auf andere Finanzierungswege, abweichenden Bestandsschutz oder tatsächliche Gewinneranteile zu.

## Reproduktion

Vom Repository-Stamm aus bauen die ersten beiden Aufrufe auf den versionierten [Eingangstabellen](Lebenskonten-Methode.md) auf. Der dritte prüft zusätzlich die gespeicherten Tabellen, Stichtage und die im Bericht gezeigten Ergebnisse.

```sh
python3 -B -m forschung.simulation.alter.stuetzprobe
python3 -B -m forschung.simulation.alter.laufzeiten
python3 -B -m unittest forschung.test_laufzeiten
```

Der zweite Aufruf berechnet die unbefristeten Hauptsalden erneut, prüft alle 8.928 Anschlüsse einschließlich Referenz mit einer Toleranz von zwei Millionstel Euro und übernimmt den unbefristeten Feinlauf aus der zuvor geprüften Stützprobe. Mit `--schreiben` werden die jeweiligen Ergebnistabellen erneuert.
