# Welche Haushalte gewinnen über ihre verbleibende Lebenszeit?

**#82 · [Welche Generation finanziert Rente und Pflege?](Generationen.md)** Die Jahrgänge 1925 bis 2110 im Vergleich mit früherer oder späterer Rückzahlung zusätzlicher Schulden.

**#82 · Arbeitsstand 23. Dezember 2026** · [Rechenweg und Grenzen](Lebensverlauf.md) · [21 Gruppen](ergebnisse/lebensbilanz.csv) · [Beispielfälle](ergebnisse/lebensfaelle.csv) · [Finanzierung](Finanzierung.md) · [Öffentliche Konten](Langfrist.md)

**Eine zusätzliche Einzahlung kann später eine höhere Rente auslösen. Ob sie sich für den Haushalt rechnet, hängt auch von seinem Alter und der übrigen Finanzierung ab.** Eine heute 40-jährige angestellte Person mit 50.500 Euro Jahreslohn gewinnt im BSW-Szenario im Mittel 14.591 Euro. Bei gleichem Einkommen aus Selbstständigkeit und angenommenen zehn früheren Versicherungsjahren beträgt der Saldo −6.270 Euro. Die Gruppe der Selbstständigen enthält in diesem Szenario sowohl Gewinner als auch Verlierer.

Alle Beträge sind **Barwerte für die gesamte verbleibende Lebenszeit**, gerechnet ab 2026 in Euro mit Kaufkraft von 2025. Wir gewichten Zahlungen mit der Chance, das jeweilige Alter zu erreichen, und diskontieren jährlich mit 2 %. Ein positives Vorzeichen bedeutet mehr Geld einschließlich ersparter Pflegeausgaben gegenüber demselben Haushalt in der Referenz. Verglichen werden die erfassten Regeln zu Rente und Pflege. Die Simulation kann individuelle Versicherungszeiten, Leistungsbezug und tatsächliche Pflegekosten bislang nur annehmen. Die Ergebnisse sind bedingte Modellrechnungen, keine Wahlprognose oder empirisch gemessenen Gewinneranteile.

## Sechs Haushalte im direkten Vergleich

| Partei | Angestellt | Paar mit Kindern | Hoher Lohn | Selbstständig | Kleine Rente | Hohe Rente |
|---|---:|---:|---:|---:|---:|---:|
| AfD | -2.640 | -4.032 | -6.120 | -1.238 | -206 | -404 |
| BSW | 14.591 | 59.968 | -4.726 | -6.270 | 53.238 | 30.709 |
| CDU/CSU | 0 | 0 | 0 | -9.891 | 0 | 0 |
| FDP | -3.705 | -5.655 | -8.586 | -1.719 | -275 | -539 |
| Grüne | 5.213 | 20.517 | 1.255 | -17.808 | 13.702 | 2.998 |
| Die Linke | 16.623 | 49.231 | -15.893 | -10.376 | 48.275 | 45.324 |
| SPD | 9.976 | 17.127 | 14.432 | -32.727 | 5.943 | 7.751 |

Die ersten vier Fälle starten mit 40 Jahren. Der erste Fall hat 50.500 Euro Bruttolohn und 40 Versicherungsjahre bis zum Rentenbeginn. Das Paar hat zusätzlich einen halben Durchschnittslohn, 30 Versicherungsjahre der zweiten Person und zwei Kinder. Bei hohem Lohn sind es 150.000 Euro zuzüglich 6.000 Euro Kapitalerträge. Der selbstständige Fall hat 50.500 Euro Gewinn. Die beiden Rentenfälle beginnen mit 75 Jahren und monatlich 900 bzw. 2.300 Euro Bruttorente. Die Beispiele enthalten keine vollständige Anrechnung auf andere Leistungen. Null bezeichnet eine unveränderte Bilanz im Modell.

## Was ändert sich durch die Finanzierung?

Beim ersten Fall ergeben sich folgende Einzelposten. Der Saldo ist die Summe der beiden Leistungsspalten abzüglich der Kosten. Rundungen erfolgen erst zum Schluss. Die letzten Spalten ändern jeweils **eine** Annahme.

| Partei | Mehr Rente | Pflege | Kosten | Saldo | Saldo bei voller Einkommensumlage | Saldo bei 4 % Diskont |
|---|---:|---:|---:|---:|---:|---:|
| AfD | 0 | 0 | 2.640 | -2.640 | -5.546 | -1.978 |
| BSW | 9.980 | 11.842 | 7.231 | 14.591 | -5.153 | 4.796 |
| CDU/CSU | 0 | 0 | 0 | 0 | 0 | 0 |
| FDP | 0 | 0 | 3.705 | -3.705 | -7.909 | -2.739 |
| Grüne | 6.552 | 0 | 1.339 | 5.213 | 3.315 | 2.334 |
| Die Linke | 27.028 | 14.155 | 24.560 | 16.623 | -11.513 | 1.907 |
| SPD | 6.552 | 4.443 | 1.020 | 9.976 | 9.028 | 4.623 |

Der [gemeinsame Finanzierungsmix](Finanzierung-Methode.md) deckt den Rest nach den direkten Beiträgen zur Hälfte über Kredite, je ein Viertel über Löhne und positive Nettoeinkommen. Die Umlageprobe finanziert den Rest vollständig aus Nettoeinkommen. Sie ändert auch die späteren Zinsen. Dem einzelnen Haushalt wird keine fiktive spätere Tilgung aller Staatsschulden auferlegt. Gerade bei BSW und Linken zeigen die Vorzeichenwechsel, wie stark die Verteilung der Lasten auf heutige und spätere Haushalte das Ergebnis prägt.

## Wie unterscheiden sich die Gruppen?

Gewichtete Mittel pro Ausgangshaushalt einschließlich Alleinlebender. D1, D5 und D10 sind das erste, fünfte und zehnte Zehntel nach bedarfsgewichtetem Einkommen 2025. Die übrigen Gruppen überschneiden sich damit und teilweise untereinander.

| Partei | D1 | D5 | D10 | Paar mit 1–2 Kindern | Mit Selbstständigkeit | Mit Rentenbezug |
|---|---:|---:|---:|---:|---:|---:|
| AfD | -457 | -2.032 | -6.901 | -4.903 | -3.590 | -482 |
| BSW | 81.447 | 43.296 | -2.538 | 50.576 | -5.247 | 61.048 |
| CDU/CSU | -36 | -466 | -5.463 | -2.184 | -13.323 | 0 |
| FDP | -636 | -2.842 | -9.649 | -6.878 | -5.005 | -645 |
| Grüne | 17.001 | 6.612 | -9.973 | 3.565 | -29.239 | 13.164 |
| Die Linke | 61.028 | 38.145 | -46.325 | 25.989 | -53.621 | 59.788 |
| SPD | 7.514 | 9.383 | -4.696 | 9.416 | -42.426 | 8.918 |

- **AfD und FDP.** Bei festem Rentenbeginn kommen in diesen beiden Ausschnitten vor allem Finanzierungskosten an. Entlastete Pflegezeit ist zunächst kein Geldeingang. Bei 15 Euro je Stunde und vollständiger Zurechnung der Zeit an die Familie wechselt die Bilanz des kleinen Rentenfalls von −206 auf +787 Euro bzw. von −275 auf +387 Euro. Die Empfänger der Zeitersparnis können außerhalb des Haushalts leben. Beim FDP-Fonds fehlen individuell zugeteilte Auszahlungen.
- **BSW.** Der kleine Rentenfall gewinnt rund 36.941 Euro aus der Rente, 15.837 Euro aus der Pflege und 460 Euro durch die Finanzierung. Ohne Pflegebedarf bleiben 37.401 Euro. Bei Paaren mit ein bis zwei Kindern sinkt das Gruppenmittel unter voller Umlage von +50.576 auf −415 Euro.
- **CDU/CSU.** Im selbstständigen Beispiel stehen 22.310 Euro zusätzlichen Kosten 12.419 Euro neue Rentenzahlungen gegenüber. Bei bereits Versicherten ohne Änderung der Beiträge entfällt dieser Effekt. Die geringere Staatsschuld wird nicht als private Auszahlung verbucht.
- **Grüne.** Das Mittel der Familien mit ein bis zwei Kindern fällt bei voller Umlage von +3.565 auf −800 Euro. Im untersten Zehntel senken kürzere Versicherungszeiten den Vorteil von 17.001 auf 2.868 Euro. Entscheidend ist die angenommene Mindestversicherungszeit.
- **Die Linke.** Der erste Fall gewinnt 16.623 Euro. Ohne Pflegebedarf bleiben 2.468 Euro. Im obersten Zehntel liegt das Mittel bei −46.325 Euro, obwohl etwa 52 % des synthetischen Gewichts dort ein Plus haben. Einzelne sehr hohe Verluste ziehen das Mittel nach unten.
- **SPD.** Der hohe Lohnfall gewinnt 14.432 Euro. Die Gruppe im obersten Zehntel verliert durchschnittlich 4.696 Euro. Ein Teil der Haushalte dort ist selbstständig und trägt zusätzliche Beiträge. Beim selbstständigen Beispiel decken 52.699 Euro zusätzliche Rente und 4.443 Euro Pflegevorteile die 89.869 Euro Kosten nur teilweise.

**Besonders offen ist der Transferbezug.** Rechnen wir als Extremfall jede zusätzliche Rente und jede ersparte Eigenzahlung bei heute unterstützten Haushalten vollständig auf andere Hilfen an, wird aus dem mittleren Plus bei BSW, Grünen und Linken ein Minus von 595, 1.113 und 2.034 Euro. Die tatsächliche Verrechnung braucht Anspruchsverläufe und Informationen darüber, wer bisher die Pflegekosten bezahlt.

## Wie stabil sind die Vorzeichen?

Wir prüfen jeden Teilfall unter [zwölf einzelnen Änderungen](Lebensverlauf.md) der Annahmen. Die Prozentwerte beziehen sich nur auf das gewichtete synthetische Ausgangsmaterial. Sie sind keine Bevölkerungsanteile.

- Bei **Haushalten mit Rentenbezug** ist ein Plus im BSW-Szenario bei 99,3 % des Modellgewichts in allen Proben zu sehen, bei der Linken bei 99,6 %, bei der SPD bei 100 % und bei den Grünen bei 88,6 %. Bei der Union bleibt die Gruppe unverändert. Bei AfD und FDP kann schon die Bewertung der entlasteten Pflegezeit die Richtung ändern.
- Bei **Paaren mit ein bis zwei Kindern** haben im Hauptlauf 86,2 % des Gewichts im Linke-Szenario ein Plus. Über alle Proben behalten es 23,8 %. Beim BSW sinkt der entsprechende Anteil von 91,3 % auf 44,1 %, bei den Grünen von 79,0 % auf 57,9 %. Bei der SPD bleiben es 86,3 %.
- Bei **Haushalten mit Selbstständigkeit** haben beim BSW 48,0 % im Hauptlauf ein Plus und 52,0 % ein Minus. Nur 5,8 % bleiben in allen Proben im Plus und 1,0 % durchgängig im Minus. Schon das Vorzeichen ist für diese Gruppe oft offen. Der tatsächliche bisherige Versicherungsstatus ist in keiner Probe beobachtet.

## Wenn der Rentenbeginn wechselt

Die Haupttabelle hält den Zugang mit 67 fest, weil die bisherigen Versicherungsmonate der Profile fehlen. Die [sechs Wechselbeispiele](ergebnisse/lebensfaelle.csv) vergleichen zusätzlich mit demselben 55-jährigen Modellfall unter demselben Programm bei unverändertem Zugang. Sie unterstellen eine Erwerbschance von 80 % und einen Nettoanteil von 70 % im zusätzlichen oder wegfallenden Arbeitsjahr.

- Ein Wechsel von 65 auf 63 verringert den Geldsaldo im AfD-Beispiel um 26.208 Euro und beim BSW um 23.473 Euro. Wer ohnehin keine weitere Erwerbsarbeit gehabt hätte, verliert diesen Lohn nicht.
- Ein zusätzliches Arbeitsjahr von 67 auf 68 verbessert den Geldsaldo im FDP-Beispiel um 25.982 Euro. Der Wert entgangener Freizeit ist offen.
- Bei der Linken verringert der Wechsel von 67 auf 65 den Saldo um 26.628 Euro. Der gesamte Saldo gegenüber der Referenz bleibt in diesem Beispiel mit 7.377 Euro positiv. Die beiden früheren Zugänge mit 60 zeigen deutlich größere Verdienstausfälle.

**Grenze des Vergleichs.** Die amtlichen Daten verankern Gesamtrechnungen, Sterblichkeit und Pflegehäufigkeiten. Sie zeigen nicht, wie Einkommen, Berufswechsel, Versicherungsstatus, Lebenserwartung, familiäre Pflege und private Vorsorge bei denselben Menschen zusammenhängen. Die angenommene Fortschreibung nach 2070, die Verfügbarkeit von Pflegeplätzen und spätere Steuer- und Transferregeln bleiben besonders unsicher. Für Aussagen über tatsächliche Gewinner in Deutschland fehlen verknüpfte Längsschnittdaten und eine unabhängige fachliche Prüfung.
