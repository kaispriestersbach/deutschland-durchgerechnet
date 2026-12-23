# Wie öffentliche Investitionen die Lebenszeitkonten verändern

[Ergebnisse](Investitionen.md) · [Programmstellen](investregister.csv) · [Verzögerte Wirkungen](investition.py) · [Konten](investitionspfad.py) · [Vergleich](investvergleich.py) · [Tests](../../test_investitionen.py)

## Vergleich und Eingrenzung

Wir beginnen mit dem [Lebensbudget](Lebensbudget-Methode.md) einschließlich der in #80 modellierten Ausgaben und Gegenfinanzierungen und der geringeren Eigenzahlungen aus #84. Die Referenz bleibt unverändert. **Ohne Ertrag** bedeutet in diesem Vergleich, dass der Staat die Vorhaben bereits finanziert hat. Die bisherigen Zahlungen an Haushalte bleiben erhalten. Der Unterschied zum neuen Saldo misst ausschließlich die modellierten Folgewirkungen und deren Finanzierung. Ein einzelner Haushalt lässt sich daraus nicht prognostizieren.

Das [Register](investregister.csv) verbindet alle 21 Kombinationen aus Partei und Bereich sowie die drei bezifferten Forschungsansätze mit [Regel-IDs und PDF-Seiten](../../programmauftrag/r0/regeln.csv). Maßgeblich für die Volumina und Fristen bleiben die [Mittelansätze aus #80](../ausgaben/Methode.md) und die [Fortschreibung ab 2030](Lebensbudget-Methode.md). Ein Ziel ohne Zusatzvolumen bleibt offen. Seine Wirkung wird in der Rechnung mit den bereits finanzierten Maßnahmen nicht angesetzt. Das gilt auch für bloße Umschichtungen, Startkapital ohne Abrufpfad, Garantien und verändertes Baurecht. Für die AfD bleibt damit der ganze erfasste Investitionsblock offen. Das Ausgangsergebnis wird in diesem Fall unverändert reproduziert.

| Ausschnitt | Wohnungsbau | Bildung | Infrastruktur | Separat verfolgte Forschung |
|---|---|---|---|---|
| AfD | offen | Vorschule offen | Straßensanierung offen | – |
| BSW | kommunaler Bau offen | Sprachförderung | Netzausbau offen | Aufwuchs bis 2030 |
| CDU/CSU | offen | Sprachförderung und Digitalpakt | Teil der Sportförderung | Aufwuchs bis 2030 |
| FDP | offen | Sprachförderung und Digitalpakt | Straßenmittel offen | – |
| Grüne | offen | Schulgebäude offen | Schienen und Fonds offen | Aufwuchs bis 2030 |
| Die Linke | gemeinnütziger Bau | Bildungseinrichtungen und Lehrkräfte | Teile von Klimafonds und Sportförderung | – |
| SPD | offen | Digitalpakt | Abruf des Deutschlandfonds offen | – |

Für eine **getrennte Vergleichsrechnung** erhält jedes vierjährige Paket jeweils einmal 2026 eine zusätzliche Milliarde Euro für genau einen Bereich. Wir finanzieren sie vollständig im selben Jahr nach Referenznetto. Die drei Alternativen fördern gemeinnützige Mietwohnungen, Schulgebäude oder allgemeine Infrastruktur. Ihre Ergebnisse werden einzeln mit dem mittleren Verlauf derselben Partei verglichen. Sie sind keine Programmzusagen. Ein investierter Euro ist nicht mit einem Euro Kredit- oder Beteiligungsrahmen gleichzusetzen.

## Forschungsstand und eigene Setzungen

Die Studien begründen die untersuchten Mechanismen und geben Größenordnungen vor. Keine der folgenden Kombinationen ist als Gesamtheit für Deutschland geschätzt. Jede Spalte bündelt mehrere Veränderungen. Unterschiede zwischen den Spalten lassen sich daher nicht einer einzelnen Annahme zuschreiben.

| Modellparameter | Schwach | Mitte | Stark |
|---|---:|---:|---:|
| Anteil der Mittel mit zusätzlicher Wirkung | 40 % | 70 % | 100 % |
| Effektiver Zuschuss je gebundener Wohnung | 150.000 € | 100.000 € | 75.000 € |
| Monatlicher Mietvorteil je m² | 0,40 € | 1,00 € | 1,60 € |
| Gewicht des Mietvorteils nach inverser Einkommenshöhe, Exponent | 0 | 1 | 2 |
| Übertragener Anteil des US-Bildungszusammenhangs | 0 % | 15 % | 30 % |
| Zusätzliche Jahresproduktion je Euro wirksamen Infrastrukturkapitals | 0 ct | 6 ct | 12 ct |
| Zusätzliche Jahresproduktion je Euro wirksamen Forschungskapitals | 0 ct | 4 ct | 8 ct |
| Jährliche zusätzliche öffentliche Betriebskosten je Euro wirksamen Bau- und Gerätebestands | 2 ct | 1 ct | 0,5 ct |

Der Wirksamkeitsanteil fasst Mitnahme, Verdrängung, Kapazitätsgrenzen und Umsetzung zusammen. Der Staat trägt den ganzen gebuchten Aufwand. Er erhält für unwirksame Mittel keine Erstattung. Die schwache Variante lässt laufende Kosten auch bei ausbleibendem Produktivitätsgewinn zu. Der bisherige Stand ohne Folgeeffekte bleibt eine vierte Gegenprobe.

### Wohnungen

Nach drei Jahren stehen die rechnerisch geförderten Wohnungen 30 Jahre lang mit Mietbindung zur Verfügung. Die jährliche Mietdifferenz ergibt sich aus der Zahl aktiver Bindungen mal 60 m² mal zwölf Monatsdifferenzen. Ein Auslaufen des Programms beendet neue Zusagen. Schon finanzierte Jahrgänge werden fertiggestellt und ihre Bindungen laufen weiter.

- Eine [Auswertung der Mikrozensen 2018 und 2022](https://www.boeckler.de/fpdf/HBS-009541/p_fofoe_WP_434_2026.pdf#page=6) findet für öffentliche Wohnungen bereinigte Mietunterschiede im Bundesmittel von etwa 0,97 bis 1,07 € je m² mit großer regionaler Streuung. Die Studie vergleicht Bestände. Sie identifiziert keinen kausalen Effekt des nächsten Neubaus. Wir übertragen die Größenordnung gerundet auf reale Szenariowerte.
- Das [Bundesbauministerium](https://www.bmwsb.bund.de/DE/wohnen/foerderprogramme-bmwsb/foerderprogramme-wohnen/sozialer-wohnungsbau/kernergebnisse-swb-2024.pdf?__blob=publicationFile&v=2#page=4) meldet für 2024 Förderbewilligungen für 26.796 neue Mietwohnungen mit durchschnittlich rund 67 m². Die 60 m², effektiven Zuschüsse und Bindungsdauern sind eigene Annahmen. Der Zuschuss ist der öffentliche Finanzierungsanteil je Einheit, kein vollständiger Baupreis.
- Bei der Linken ergeben 16,5 Mrd. € pro Jahr nach dem Abzug aus #80 im mittleren Fall 115.500 zusätzliche Bindungen pro Förderjahr. Das sind mehr als viermal so viele wie die genannten Bewilligungen. Selbst der schwache Fall setzt 44.000 voraus. Die Förderkulissen sind nicht deckungsgleich. Boden, Personal, Genehmigungen und Kofinanzierung können das Volumen weiter begrenzen. Auch völliges Ausbleiben der Wirkung ist im Vergleich enthalten.

Wir unterstellen, dass 20 % der Mietdifferenz öffentliche Wohnkostenhilfen mindern. Die übrigen 80 % erweitern den Konsumspielraum analog zu #84, ohne Wiederanlage. Sie werden über alle Erwachsenen verteilt. Das Gewicht pro Person beträgt (durchschnittliches Netto im unteren Fünftel geteilt durch das jeweilige Gruppennetto) hoch dem Exponenten in der Tabelle. Wir verwenden dafür die [Nettoeinkommen vor Rentenbezug](ergebnisse/rangprofile.csv) als festen Rangindikator. Gewichtet mit der jeweiligen Bevölkerung wird die gesamte Entlastung genau einmal verteilt. Diese Näherung ersetzt weder eine beobachtete Mietquote noch eine Belegungsprüfung. Regionale Mieteffekte, Eigentumswerte, Finanzierung der Restbaukosten, Kosten und Einnahmen der Vermieter bleiben offen. Der Mietvorteil ist ein Preisvorteil gegenüber der Alternative und wird nicht zum Produktionszuwachs gerechnet.

### Bildung

[Jackson, Johnson und Persico](https://academic.oup.com/qje/article-abstract/131/1/157/2461148) finden bei US-Schulfinanzierungsreformen rund 7 % höhere Löhne nach zwölf Schuljahren mit jeweils 10 % höheren Ausgaben. [Jackson und Mackevicius](https://www.nber.org/papers/w28517) zeigen unter anderem verzögerte Effekte von Kapitalausgaben. Die Ergebnisse variieren nach [Art der Baumaßnahme](https://www.nber.org/papers/w32040). Auch das [ifo Institut](https://www.ifo.de/themen/bildungsvergleiche) betont die Bedeutung der institutionellen Ausgestaltung. Mehr Geräte allein garantieren keinen Lernerfolg.

Als Größenordnung dienen 10.000 € je Schülerjahr, gerundet in Anlehnung an die [9.800 € an öffentlichen Schulen 2023](https://www.destatis.de/DE/Presse/Pressemitteilungen/2025/03/PD25_111_217.html). Wir rechnen in festen Euro von 2025 mit einem angenommenen Vergleichswert, ohne exakte Preisfortschreibung der Studie. Der zusätzliche Lohnanteil eines Jahrgangs ist die Summe seiner jährlichen zusätzlichen Bildungsleistungen je Kopf geteilt durch diesen Vergleichswert, multipliziert mit 0,7 / 12 und dem Übertragungsanteil. Die 0,7 ergeben sich aus 7 % geteilt durch 10 %. Höchstens 5 % Lohnzuwachs insgesamt sind zugelassen.

- Sprachförderung wirkt auf die Fünfjährigen, bei der FDP zusätzlich auf Vierjährige. Die Summe ist bereits auf Förderbedarf eingegrenzt. Wir bilden den Erwartungswert über den jeweiligen Jahrgang.
- Schulbauten wirken ab dem dritten Folgejahr für 25 Jahre, digitale Ausstattung ab dem Folgejahr für fünf Jahre. Der wirksame Anschaffungswert wird gleichmäßig über die Nutzungsjahre und über die 6- bis 17-Jährigen verteilt. Der Abfluss für die Bildungseinrichtungen der Linken bleibt auf acht Jahre begrenzt. Die Zuordnung des gesamten Betrags zum Schulalter ist eine Näherung.
- Die Bruttolohnsumme zusätzlicher Berufsschullehrkräfte wird als Ressource für die 16- bis 19-Jährigen angesetzt. Deren Wirkung auf spätere Verdienste ist vom bereits finanzierten Nettogehalt der Lehrkräfte getrennt.
- Die Zusatzverdienste beginnen frühestens mit 20 und enden mit 66. Pro Person rechnen wir mit 50.500 € als festem realen Vergleichslohn, gewichtet mit der [Erwerbsbeteiligung nach Alter](basis.py) und dem relativen Bruttolohn der Vermögensgruppe ohne Rentenbezug. Die Kinder werden bei Erwachsenenalter auf dieselben sechs Ränge verteilt. Intergenerationale Mobilität, individuelle Bildungswege und die Korrelation von Förderbedarf und späterem Rang fehlen. Die älteren Jahrgänge profitieren allenfalls über geringere Umlagen und andere Kanäle.

### Infrastruktur und Forschung

Wir unterstellen, dass ein Viertel der zusätzlichen Klimafondsmittel und ein Fünftel der Sportmittel wie produktive öffentliche Infrastruktur wirken können. Die Anteile sind frei gewählt. Sie beschreiben keine belegte Aufteilung der jeweiligen Fonds. Der Wirkungsanteil aus der Tabelle kommt danach hinzu. Schulbau und Wohnungsbau werden nicht nochmals als Infrastruktur verbucht. Niedrigere Netzentgelte und günstigere Tickets mindern schon die Rechnungen aus #84. Ein Transfer für Steckersolargeräte wird hier nicht als öffentlicher Kapitalstock behandelt.

Der wirksame Bestand wächst vier Jahre nach Mittelabfluss und verliert jährlich 3 % des Vorjahreswertes. Bei Forschung gelten sechs Jahre Verzögerung und 10 % jährliche Abschreibung. Die Erträge beziehen sich auf den jeweiligen verbleibenden Bestand. Es gibt keinen zusätzlichen jährlichen Wachstumsaufschlag auf das gesamte BIP.

[Bom und Ligthart](https://onlinelibrary.wiley.com/doi/10.1111/joes.12037) berichten für zentralstaatliches Kapital kurzfristig 0,083 und langfristig 0,122 als Elastizität der Produktion. Die [Bundesbank, Dezember 2025, S. 22–23](https://publikationen.bundesbank.de/caas/v1/media/972182/referenceDoc/d70e8cdb2d630a96b850f13261ba44c5#page=23) verwendet im partiellen Ansatz 0,1 und diskutiert Bau- und Anlaufzeiten. Eine Elastizität misst prozentuale Änderungen beider Größen. Sie ist keine Rendite in Euro. Bei einem öffentlichen Nettoanlagevermögen von grob der Hälfte des BIP laut [Bundesbank, Januar 2026](https://publikationen.bundesbank.de/caas/v1/media/969030/referenceDoc/41e481a5e20d0dbc0b5479c4cf5d0ce9#page=101) ergäbe die lokale Ableitung 0,1 × BIP / Bestand grob 20 ct Jahresproduktion je zusätzlichem Euro. Für die hier unsicheren Teilprogramme setzen wir bewusst geringere Beträge an. Die konkrete Höhe ist unkalibriert.

Öffentliche Forschung bleibt separat sichtbar. [US-Evidenz zu öffentlicher Forschung](https://www.nber.org/books-and-chapters/entrepreneurship-and-innovation-policy-and-economy-volume-5/social-returns-public-rd) spricht für mögliche verzögerte Produktivitätseffekte. Die [OECD](https://www.oecd.org/content/dam/oecd/en/publications/reports/2004/03/understanding-economic-growth_g1gh3b20/9789264019331-en.pdf#page=32) diskutiert auch eine mögliche Verdrängung privater Forschung. Die Zuordnung eines inländischen Ertrags von null bis acht Cent bleibt ein Versuch. Es gibt keine automatische Gleichsetzung von Forschung, Schienen und Straßen.

## Verbuchung in den Lebenszeitkonten

Das Modell rechnet mit realen Jahreswerten und derselben [Bevölkerung](jahrgaenge.py) wie zuvor. Der Staat finanziert die [bisherigen Leistungen](ausgabenpfad.py) nur bis zum jeweiligen Programmende. Der neue [Folgepfad](investitionspfad.py) läuft unabhängig davon weiter. Die Finanzierung der Restlücke wird jedes Jahr neu bestimmt.

1. Von der zusätzlichen Produktion aus Infrastruktur und Forschung fließen angenommen 60 % als Bruttolohn an Erwerbstätige. Die übrigen 40 % sind separat ausgewiesen. Sie werden weder als privater Kapitalertrag noch als Steueraufkommen verteilt. Der Bildungslohn ist bereits eine Bruttolohnänderung. Seine Wirkung auf Unternehmenserträge bleibt offen.
2. Auf zusätzliche Bruttolöhne setzen wir pauschal 40 % öffentliche Rückflüsse an. Die restlichen 60 % gehen auf die Geldkonten. Beide 60-Prozent-Annahmen betreffen verschiedene Schritte. Der direkte öffentliche Saldo besteht aus Lohnabzügen und eingesparten Wohnkostenhilfen abzüglich neuer Betriebskosten und etwaiger Zusatzinvestition. Die normale Investitionsausgabe ist bereits bezahlt.
3. Das bisherige Modell interpretiert feste Geldzuflüsse zunächst als öffentlichen Aufwand. Wir buchen daher gleichzeitig den Nettolohn als privat erwirtschafteten Gegenposten und den direkten öffentlichen Saldo. So verändert sich die allgemeine Finanzierungslücke unmittelbar nur um das Negative des öffentlichen Saldos. Der Abgleich der Jahresbeträge mit der Bevölkerung und den Gegenkonten läuft bei jeder Berechnung.
4. Über [Sparen, Kapitalerträge, Steuern, Transfers und Kredite](kapitalpfad.py) verändern sich spätere Zahlungen. Die frühere Netto- bzw. Lohnbasis für die Verteilung der Umlage bleibt fest. Die ermäßigte Miete zählt einmal als zusätzlicher Konsumspielraum. Der Barwert eines Lebenssaldos berücksichtigt die Überlebenswahrscheinlichkeit und 2 % realen Diskont auf 2025 oder das spätere Geburtsjahr. Er umfasst ab 2026 höchstens die Zeit bis Alter 110. Die Bevölkerung wird nach 2070 konstant gehalten.
5. Die Gegenrechnung mit unverändertem Investitionsvolumen und ohne Rückwirkungen ist der bisherige Lebensbudgetlauf. Der mittlere Ansatz wiederholt alle 16 Finanzierungen für vier, acht und zwanzig Jahre oder dauerhafte Programme. Schwache und starke Wirkung sowie einmalige Zusatzinvestitionen werden nur mit Nettoumlage und bisherigem Finanzierungsmix geprüft. Bei den Zusatzinvestitionen gilt ausschließlich die vierjährige Laufzeit. Zusammen ergeben sich 525 neu berechnete Finanzierungsverläufe.

Für die Vergleichbarkeit halten wir die bisherigen Eigenzahlungen, die mittleren Ausgaben und die Belastung der Finanzdienstleister durch die Transaktionssteuer fest. Die zusätzlichen Varianten der [vorigen Prüfung](Lebensbudget.md) sind nicht vollständig mit diesem Modul gekreuzt. Das getrennte Renten- und Pflegekonto bleibt unverändert. Zusätzliche individuelle Beitragsansprüche, progressive Grenzabgaben auf den Lohnzuwachs, Transferentzug durch höhere Löhne, Lohnanpassung der Renten, Arbeitsangebot, Fachkräfteengpässe und kurzfristige Konjunkturwirkungen sind nicht eigens modelliert. Das pauschale öffentliche Aufkommen ist damit keine Schätzung frei verfügbarer Bundesmittel. Es gibt keine gesamtwirtschaftliche Gleichgewichtsrechnung.

## Die Tabellen lesen

- [Jahrespfade](ergebnisse/investjahre.csv) enthalten Beträge in Mrd. € von 2025. Abweichend davon zählen `wohnungen` aktive Wohnungsbindungen, `quote20` und `maximum` geben Lohnzuwächse als Dezimalanteile an. `bau` enthält schon die gewählten Teile von `ktf` und `sport`. `privat` bezeichnet private Nettozuflüsse vor Änderung der Restumlage. `staat` ist der direkte öffentliche Saldo einschließlich der Kosten einer möglichen Zusatzmilliarde. Positive Werte entlasten. Die Mietdifferenz ist ein Verteilungseffekt ohne vollständige Vermieterbilanz.
- [Staatskonten](ergebnisse/investkonten.csv) zeigen neun Stichtage für alle Varianten. Der Vergleich mit den [bisherigen Konten](ergebnisse/ausgabenkonten.csv) umfasst auch spätere Änderungen des Steueraufkommens aus Vermögen. Bei halb kreditfinanzierter allgemeiner Lücke wird wie im bisherigen Modell bis 2100 getilgt.
- [Barwertbilanz](ergebnisse/investbilanz.csv) summiert die Jahresflüsse mit 2 % realer Abzinsung auf 2025 bis einschließlich 2220. `kosten` enthält nur den betrachteten Teil der Programme vor Anwendung der Wirksamkeitsquote, mit Nettokosten der Lehrkräfte nach den Rückflüssen aus #80. Die Kennzahl `anteil_prozent` teilt den direkten öffentlichen Saldo nach Betriebskosten durch diesen Aufwand. Sie lässt spätere Vermögenssteuern, Schuldendienst und alle sonstigen Programmposten außen vor. Bei fehlenden Kosten bleibt sie leer. Für die dauerhafte Variante gibt es keinen Restwert nach 2220.
- [Lebenssalden](ergebnisse/investsalden.csv) zeigen Euro je Person. Die 16 Kombinationen beziehen sich auf die mittlere Wirkung. `vorher`, `schwach`, `stark` und die drei Impulse beziehen sich auf die Nettoumlage mit Finanzierungsmix. `netto_mix` entspricht `vorher` zuzüglich der vier privaten Komponenten und `folge`. Letztere umfasst die Änderung der Finanzierung und des Kapitalpfads. Die Impulsspalten sind vollständige Salden.
- [Paarvergleich](ergebnisse/investvergleich.csv) enthält die Änderungen durch die drei Impulse relativ zum mittleren Ansatz. Diese Impulse gehen nicht in die Robustheit der Programme ein. `wechsel` zählt Vorzeichenwechsel durch die mittleren Rückwirkungen bei gleicher Finanzierung. `gross` erfordert beidseits mehr als 1.000 €. `robust` prüft die Richtung im bisherigen und mittleren Lauf mit jeweils 16 Finanzierungswegen sowie im schwachen und starken Lauf mit je einem Weg. `dauer=alle` prüft damit 136 Bedingungen pro Gruppe. Die Nulltoleranz beträgt einen halben Cent. `robust1000` verlangt durchgehend Beträge jenseits der größeren Schwelle. Ein positiver Abstand „Oben minus unten“ bedeutet einen relativen Vorteil des oberen Zehntels.

## Reproduktion

Vom Repository-Stamm mit den gespeicherten Tabellen der vorigen Rechnung ausführen. Die ersten beiden Befehle vergleichen die neu erzeugten Tabellen mit der gespeicherten Fassung. Zum Aktualisieren jeweils `--schreiben` ergänzen. Der erste Lauf ist rechenintensiv und arbeitet seriell. Für die Offline-Ansicht genügt der letzte Befehl.

```sh
python3 -B -m forschung.simulation.alter.investitionspfad
python3 -B -m forschung.simulation.alter.investvergleich
python3 -B -m unittest forschung.test_investitionen
python3 -B -m forschung.simulation.alter.investansicht
```

Danach `output/forschung/investitionen-82/index.html` lokal öffnen.
