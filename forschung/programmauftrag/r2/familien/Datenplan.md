# Empirische Prüfung von Familienleistungen im Jahr 2024

**Antragsstand** · [Entwürfe für SOEP-Core v42eu und PASS SUF 0625 v1](../leistungen/Antraege.md). Für das Befragungsjahr 2024 müssen die unten aufgeführten Feldnamen und Gewichte vor dem Einsatz in neueren Lieferungen überprüft werden. [Gegenproben mit veröffentlichten Leistungsbeispielen](../leistungen/README.md) zeigen, welche Zusatzmerkmale für die Anspruchsprüfung erforderlich sind.

**Vorbereitung zu #81.** Es wurden öffentliche Erhebungsunterlagen ausgewertet. Für diese Prüfung wurden keine geschützten Einzeldaten verarbeitet oder beantragt. Die beiden Beispieldateien sind frei erfunden. Der Auswerter beginnt **nach** dem quellenspezifischen Zusammenführen und Harmonisieren der Daten. Die konkreten Lieferdateien, Filter und Schlüssel sind vor Ort zu bestätigen.

## Ziel und Reihenfolge

1. Im SOEP prüfen, wie gut die Berechnung im Ausgangsrecht die berichteten Zahlungen nach Familientyp trifft. Im PASS dieselbe Prüfung mit besonderem Augenmerk auf niedriges Einkommen, Bürgergeld und Unterhaltsvorschuss wiederholen. Getrennte Querschnitte mit eigenen Gewichten. Keine Personenverknüpfung zwischen Studien.
2. Modellversion, Ausschlüsse und Varianten vor Sichtung der Ergebnisse festhalten. Zuerst Merkmale und Abdeckung prüfen, dann Zielbeträge zuspielen. Änderungen nach dem SOEP-Lauf protokollieren und vor Öffnen der PASS-Ergebnisse einfrieren. Einen bereits zur Modellwahl benutzten Datensatz künftig als Kalibrierung kennzeichnen.
3. Zuerst den gemeinsamen Betrag aus Bürgergeld (BG), Wohngeld (WG) und Kinderzuschlag (KiZ) vergleichen, danach die drei Komponenten. Gemeinsame Über- oder Unterschätzung von einer Verschiebung zwischen Leistungen trennen. Bei Alleinerziehenden zusätzlich nach eindeutig beobachtetem Vorschuss und ohne Vorschuss auswerten. Unbekannte Zuordnung gesondert zählen. Bei Paaren Fälle nahe dem Wechsel zwischen BG und WG plus KiZ sowie Löhne um die Freibetragsgrenzen separat prüfen. Für diese Teilanalysen getrennte, vor dem Lauf definierte Eingabemengen bilden.
4. Eine Differenz zwischen rechnerischem Betrag und gemeldetem Bezug kann aus Nichtantrag, laufendem Bewilligungszeitraum, fehlendem Anspruch, Messfehler oder Modellfehler entstehen. Nur mit zusätzlichen Merkmalen zu Antrag, Bewilligung, Sanktionen und Zahlungszeitpunkt weiter zuordnen. Das Verfahren misst keine kausale Nichtinanspruchnahme und kann die hypothetischen Parteireformen nicht direkt beobachten.

## Lieferungen und Zuordnung

**[SOEP-Core v41eu](https://www.diw.de/de/diw_01.c.997276.de/edition/soep-core_v41eu__daten_1984-2024__eu-edition.html).** [Zugangsvoraussetzungen beim DIW](https://www.diw.de/de/diw_01.c.601584.de/voraussetzungen.html) prüfen. Haushaltsinterview BOH für 2024 gemäß [Fragebogen, insbesondere Frage 63](https://www.diw.de/documents/publikationen/73/diw_01.c.1005584.de/diw_ssp1614.pdf#page=51). Mit dem Wellen-Haushaltsschlüssel auf hid und syear abbilden. Die Hochrechnung aus [HPATHL](https://www.diw.de/documents/publikationen/73/diw_01.c.1009399.de/diw_ssp1654.pdf#page=9) über hhrf zuspielen. Personen über pid und Jahr mit PPATHL und [PGEN](https://www.diw.de/documents/publikationen/73/diw_01.c.1009401.de/diw_ssp1655.pdf#page=14) verbinden, Kinder einschließlich nicht selbst Befragter erfassen. Vor dem Haushaltsjoin auf genau eine Zeile je Haushalt aggregieren.

**[PASS SUF 0624 v1, Welle 18](https://fdz.iab.de/pd_hd/panel-arbeitsmarkt-und-soziale-sicherung-pass-version-0624-v1/).** Eigenständiger Zugang über das FDZ der BA im IAB. Die [Korrespondenzliste](https://doku.iab.de/fdz/pass/Korrespondenzliste_SUF_Welle18.xlsx), den [Datenreport, u. a. Tabelle 68](https://doku.iab.de/fdz/reporte/2025/DR_10-25.pdf#page=142) und die [Gewichtungsdokumentation](https://doku.iab.de/fdz/reporte/2026/UserGuide/ch3.html) verwenden. HHENDDAT auf hnr × welle 18, hintjahr und hintmon prüfen. hweights.wqhh als gemeinsames Haushaltsquerschnittsgewicht verwenden. Personen und Episoden vor dem Join verdichten. Keine doppelte Gewichtung bei mehreren Personen oder Leistungsperioden.

| Merkmal | SOEP 2024 | PASS 18 |
|---|---|---|
| BG aktuell samt Unterkunft | boh_63_7 und boh_63_8 | alg2abez und Betrag AL20817 aus alg2_spells für die aktuelle Episode der Welle. AL20617 und AL20717a–o auf zugehörige Personen prüfen |
| WG aktuell | boh_63_15 und boh_63_16, Filter bei BG beachten | HW1800 und HW1900 |
| KiZ aktuell | boh_63_3 und boh_63_4 | HEK1630 und HEK1640 |
| Kindergeld als Kontrolle | boh_63_1 und boh_63_2_01 | HEK1500 und HEK1600 für Bezug und Kinderzahl |
| Unterhalt und Vorschuss | Getrennte Monatsbeträge und Zuordnung zum Kind in der Lieferung prüfen. Bei unklarer Zuordnung offenlassen | HEK1800 und HEK1810 für Vorschuss im Haushalt. Privaten Unterhalt gesondert prüfen. Nur eindeutig zuordenbare Beträge pro Kind übernehmen |
| Familie | Verwandtschaft, Kinder- und Elternverknüpfungen, Alter im Interviewmonat | hhtyp, KINDER mit hnr, welle, pnr, alter, zmhh, zvhh und PENDDAT ab 15 Jahren abgleichen. p_register.bgtyp zur Plausibilisierung |
| Lohn | pglabgro, pglabnet, Imputationsmerkmale wie pgimpgro gesondert ausweisen | brutto/netto bzw. brges/netges nach Abgrenzung prüfen, bio_spells ET2813 und ET3413 zur Kontrolle. Nebenjobs und Lücken prüfen |
| Miete | boh_31_01, boh_32 bis boh_37_01 mit Einschlussfiltern für Heizung, Strom und Umlagen | HW1200 und HW1300 bzw. HW1400, getrennte Heizkosten prüfen |

Weder die Vorjahresfrage 62 im SOEP noch die längeren PASS-Zeiträume HA0300 oder HEK1645 ersetzen aktuelle Zahlungen. Bei mehrdeutigen Episoden den Betrag offenlassen. Negative Fehlcodes, Antwortausfälle und übersprungene Fragen je Feld anhand des Fragebogens trennen. Der Adapter `zahlungen` erwartet Zeichenketten mit expliziten Ja/Nein-Codes je Leistung aus dem geprüften Release (im SOEP-Fragebogen 1 und 2). Nur eindeutiges Nein ergibt null. Ja ohne positiven Betrag bleibt für den Betragsvergleich fehlend. Die vier Bezugsgruppen beziehen sich auf bekannte Beträge. Status ohne Betrag zusätzlich bei der Datenaufbereitung zählen. Ein positiver Betrag trotz Nein stoppt den Adapter.

## Übergabe an [empirisch.py](empirisch.py)

UTF-8, Semikolon als Feldtrenner, Kopfzeile wie in [soep_probe.csv](soep_probe.csv) oder [pass_probe.csv](pass_probe.csv), Euro mit Dezimalpunkt. Je Studie eine Datei. Vor dem Join und danach Zeilenzahl, eindeutige Schlüssel, Gewichtsmasse, Ausfälle und Widersprüche protokollieren. Die folgenden Vorbedingungen sind im geschützten Datenraum zu prüfen.

| Felder | Festlegung |
|---|---|
| Studie, ID, Jahr, Monat, Gewicht | SOEP41 oder PASS18, lokale eindeutige Ersatz-ID, Interviewzeit, positives endliches Haushaltsgewicht. Januar bis November 2024 für die Annäherung an den Juli-Rechtsstand. Dezember mit geänderter Lohnabrechnung getrennt halten |
| Struktur, Erwachsene, Kinder, Alter | Nur „einfach“ bei einem gemeinsamen Leistungsverband in einer Mietwohnung. Eine erwachsene Person oder ein Paar, maximal drei minderjährige Kinder. Keine Mischhaushalte, geteilte Betreuung, unklaren Berechtigungen oder Sonderbedarfe. Alter je Kind in Jahren, getrennt durch das Zeichen `\|`. Andere Strukturen im Auswahlprotokoll behalten |
| Löhne, Brutto, Netto | Null oder ein regelmäßiger Lohn. Monatslohn vor und nach Abzügen ohne Sozialtransfers. Übereinstimmenden Zeitraum prüfen, bei Vormonatsangaben nur stabile Verhältnisse zulassen. Mini- und Midijobs, Selbstständigkeit und wechselnde Beschäftigung zunächst ausgrenzen. Imputierte Löhne separat auswerten |
| Kalt, Heizung, Stufe | Bruttokaltmiete ohne Haushaltsstrom, tatsächliche Heizung separat. Keine doppelte Addition enthaltener Kosten. Anerkennung der gesamten Warmmiete angenommen. [Mietstufen I–VII für 2024](https://www.buzer.de/gesetz/1058/al210741-0.htm) als 1–7 nur bei erlaubter eindeutiger Zuordnung übernehmen. Ohne geeignete regionale Angaben, etwa im PASS-SUF, leer lassen |
| Karenz, Geld | 1 innerhalb, 0 außerhalb der Karenzzeit anhand der Vorgeschichte. Verwertbares Vermögen des Haushalts in Euro nach Abgrenzung geschützter Bestände. Bei unpassendem Stichtag, grober Klasse oder fehlender Historie leer lassen. Keine Ableitung aus dem aktuellen Leistungsbetrag |
| Rest, Kindeseinkommen | Sonstige voll anrechenbare monatliche Einnahmen der Eltern ohne Lohn und Zielzahlungen, im ersten Lauf bevorzugt gesicherte Nullfälle. Kein Kapital- oder Rentenfall. Unterhalt einschließlich Vorschuss ohne Kindergeld je Kind in derselben Reihenfolge wie Alter. Auch bei zwei Nullbeträgen explizit `0\|0`. Bei fehlender Zuordnung ganzes Feld leer |
| BG, WG, KiZ | Berichtete laufende Haushaltsbeträge im Monat. Fehlend bleibt leer. Keine Ersetzung durch theoretischen Anspruch, keine Korrektur gleichzeitiger Meldungen nach der Leistungswahl des Modells |

Interviewmonat im SOEP, anrechenbares Vermögen, Karenzverlauf, individuelle Unterhaltszahlungen, Heizkostenaufteilung und zulässige Regionaltiefe bleiben Machbarkeitsfragen an die jeweilige Lieferung. Reicht die Information nicht, Ausschlussgewicht und fehlende Vergleichbarkeit melden. Keine nachträgliche Auswahl anhand der Höhe des Modellfehlers.

## Ausführung und Prüfung

Aus dem Verzeichnis `forschung` mit den zehn synthetischen Testhaushalten ausführen.

```sh
python3 -B -m programmauftrag.r2.familien.empirisch SOEP41 --grenzen < programmauftrag/r2/familien/soep_probe.csv
python3 -B -m programmauftrag.r2.familien.empirisch PASS18 < programmauftrag/r2/familien/pass_probe.csv
python3 -B -m unittest test_r2_familien
```

Der erste Ausgabeblock zählt Haushalte und Gewichte nach erstem Ausschlussgrund. Der zweite vergleicht Prognose und bekannte Zahlungen je Variante und Typ. AE12 und Paar12 umfassen ein oder zwei Kinder, AE3 und Paar3 drei Kinder. Für die Prognose verwenden wir den beobachteten Nettolohn bei BG und KiZ. Die Abzugsquote beim WG beruht weiter auf dem hochgerechneten Jahreslohn und modellierter Steuer. Unterstellt sind stabile Einkommen auch im KiZ-Bemessungszeitraum, voller Bezug und die [vereinfachte Leistungswahl](../abgleich/Methode.md).

- Fehlende Mietstufe ergibt drei getrennte Rechnungen mit I, III und VII. Nur die beobachtete Mietstufe geht in die Hauptgruppe ein. Bei fehlendem Vermögen oder Karenzstatus liefert `--grenzen` zusätzlich zwei getrennte Szenarien. Fehlendes Vermögen wird mit 0 bzw. 200.000 € angesetzt, fehlende Karenz mit ja bzw. nein. 200.000 € überschreiten alle hier verwendeten Vermögensgrenzen für höchstens fünf Personen. Das sind Belastungstests, keine geschätzten Werte. Bekannte Angaben bleiben erhalten. Varianten derselben Haushalte nie addieren.
- Betragsvergleich je Leistung mit bekanntem Ziel, Summe nur bei drei bekannten Beträgen. Gewichtsanteil bekannter Ziele, gewichtete Mittel, Differenz Modell minus Bezug, mittlerer absoluter Fehler in Euro je Monat und vier Anteile für positive Zahlung in beiden, einer oder keiner Rechnung. Effektive Fallzahl nach Kish als Quadrat der Gewichtssumme geteilt durch Summe der Gewichtsquadrate. Vor Inferenz Stichprobendesign, Schichten und Cluster berücksichtigen. Keine Konfidenzintervalle aus der effektiven Fallzahl ableiten.
- Bei gegensätzlichen Befunden zwischen Studien, fehlender Abdeckung oder starkem Wechsel durch Annahmen bleibt der jeweilige Mechanismus offen. Erst nach fachlicher Prüfung der Anspruchsregeln, der ausgewählten Population und der betrachteten Monate die Ausgangsrechnung ändern. Ein einzelner näherer Gesamtwert genügt dafür nicht.

**Datenschutz.** Nur freigegebene Projekte, berechtigte Personen und zugelassene Analyseumgebungen. Echtdaten und Schlüssel außerhalb des Repositorys halten. Auch die Standardausgabe enthält potenziell kleine Zellen und ist nur intern bestimmt. Vor einer Weitergabe sind Fallzahl-, Dominanz- und Differenzprüfungen nach den jeweiligen Nutzungsbedingungen und gegebenenfalls die Freigabe der Datenstelle erforderlich. Die Software enthält keine automatische Veröffentlichungsfreigabe.
